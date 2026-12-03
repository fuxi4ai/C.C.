#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""烛照九阴日报 发布瘦身拆分器（2026-11-12 立 · 配合 artifact_fragment.py 使用）。

原件 zhuzhao-jiuyin-daily.html 约 221 万字符，通用片段生成器按通读上限直接拒绝。
本工具只读原件（不改不动），先瘦身、再交给 artifact_fragment.build() 去壳：
  1. echarts 外置到 CDN：定位唯一的内联 echarts 库 <script> 块（以 Apache 许可注释开头），
     从库源码解析版本号，整块换成 cdnjs 上同版本的 echarts.min.js 外链。
  2. 大图外置：≥ 5 万字符的 data:image/…;base64 写成 assets/<sha256前16位>.<ext>，页面改相对路径；
     小的 data URI（如内嵌字体）保留内联。
  3. 回填校验：外置路径换回原 data URI、CDN 标签换回原库块后，必须与原件逐字节相同。
  4. 瘦身后的完整文档交 artifact_fragment.build() 产出片段（去外层标签、复位样式、补 lang、来源白名单检查）。
- 输出：brain/.tmp/artifact-publish/zhuzhao-jiuyin-daily/ 下的 artifact.html、manifest.json、assets/。
- 确定性：同一输入 → 同一输出（资源按内容寻址命名）。
- fail-closed（exit 1，不写任何产物）：echarts 库块不是恰好一个、解析不到唯一版本号、
  大图类型未知、回填校验不过、build() 拒绝、片段里外链/外置引用数量不符。所有检查都在第一次写盘之前做完。
- 不删任何文件；历史资源留在 assets/ 里，当期清单见 manifest.json。
- 本工具不联网核对 CDN 文件；要核对 cdnjs 那份与内联那份是否等价，在能上网的终端跑 --check-cdn（只读、不写产物）。
- 原件须是当期新生成（2026-12-03 · GOTCHAS ERR-20261112-001 同批已知风险①）：原件里的数据日（report-meta 行与 <title>
  各恰好一处且一致）必须等于期望日期；期望日期取 --expect-date，缺省为太平洋时间的今天（本班 cron 按太平洋时间
  周一至周五 10:00 跑，当日 A 股数据日＝该日）。不符、找不到或两处不一致即 exit 1、不写产物——上游没写新文件时
  不会把旧报重发成功。--check-cdn 模式不查。
用法：python3 artifact_split_zhuzhao.py [--src <原件.html>] [--max-chars 300000] [--expect-date YYYY-MM-DD]
     python3 artifact_split_zhuzhao.py --check-cdn      下载 CDN 文件与内联库源码比对，只打印结论
"""
import argparse, base64, datetime, hashlib, json, os, re, sys

sys.dont_write_bytecode = True  # import 同目录模块时不往 .tools/__pycache__ 里添文件
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artifact_fragment  # noqa: E402

BOARD_ID = "zhuzhao-jiuyin-daily"
DEFAULT_SRC = "Claude/Projects/Financial/烛照九阴/outputs/artifact/zhuzhao-jiuyin-daily.html"  # 相对 Documents 根
CDN_FMT = "https://cdnjs.cloudflare.com/ajax/libs/echarts/%s/echarts.min.js"
BIG_URI_CHARS = 50000   # 整个 data URI 达到这个字符数才外置
LIB_MIN_CHARS = 200000  # echarts 库块的下限，防止把别的带许可注释的小脚本认成库
# 钉死「哪个版本的内联库源码长什么样」（2026-11-12 独立复验发现缺口 · Doctor 裁「修」· GOTCHAS ERR-20261112-001）：
# 只认版本串不够——版本串被改、或库体被改而版本串不变，都会静默改用 CDN 上的另一份代码。
# 值＝内联库源码（<script> 标签内文本，UTF-8）的 sha256；该份已用 --check-cdn 核过与 cdnjs 同版本文件逐字节相同。
# 生成器换 echarts 版本时：先跑 --check-cdn（该模式不查本名单）核对新版本，通过后在这里加一行。
PINNED_LIB_SHA256 = {"5.6.0": "bf4a223524e40b77c304bec67e1222cf551f14880cf42c69dc046558e11c07b1"}
CHECK_PIN = True        # --check-cdn 模式下置 False：核对新版本时还没有登记
MIN_ASSETS = 1          # 日报固定带一张题图；一张大图都没有＝上游缺图，不发无图页
EXT = {"image/jpeg": "jpg", "image/png": "png", "image/gif": "gif", "image/webp": "webp", "image/svg+xml": "svg"}
URI = re.compile(r"data:(image/[a-z0-9.+-]+);base64,([A-Za-z0-9+/]+={0,2})")
SCRIPT = re.compile(r"<script\b([^>]*)>(.*?)</script>", re.S | re.I)
# echarts 的 UMD 尾部导出形如 t.version="5.6.0"；库里内含的 zrender 写的是对象键 version:"5.6.1"，不会被这条匹配
VERSION = re.compile(r"""[A-Za-z_$][\w$]*\.version\s*=\s*["'](\d+\.\d+\.\d+)["']""")


META_DAY = re.compile(r'<div class="report-meta">数据日 (\d{4}-\d{2}-\d{2}) ｜')
TITLE_DAY = re.compile(r"<title>烛照九阴日报 · (\d{4}-\d{2}-\d{2})</title>")
DEFAULT_TZ = "America/Los_Angeles"


def die(msg):
    sys.exit("split FAIL（fail-closed，未写出产物）：" + msg)


def default_src(brain):
    # brain 根是 <Documents>/Claude/brain，原件在 <Documents>/Claude/Projects/Financial/烛照九阴/outputs/… 下（2026-11-23 迁出 AI4ME）
    return os.path.join(os.path.dirname(os.path.dirname(brain)), DEFAULT_SRC)


def expected_day(arg):
    """--expect-date（YYYY-MM-DD 或 YYYYMMDD）→ 'YYYY-MM-DD'；缺省取太平洋时间的今天。"""
    if arg:
        a = arg.strip()
        for fmt in ("%Y-%m-%d", "%Y%m%d"):
            try:
                return datetime.datetime.strptime(a, fmt).date().isoformat()
            except ValueError:
                pass
        die("--expect-date 不是日期：%s" % arg)
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo(DEFAULT_TZ)).date().isoformat()
    except Exception as ex:  # 没有时区库时不猜，要求显式给日期
        die("取不到太平洋时间的今天（%s）；请用 --expect-date 显式给期望数据日" % ex)


def source_data_day(html):
    """原件里的数据日：report-meta 行与 <title> 各恰好一处且一致，否则 fail-closed。"""
    meta, title = META_DAY.findall(html), TITLE_DAY.findall(html)
    if len(meta) != 1 or len(title) != 1:
        die("原件里的数据日标记不是各恰好一处（report-meta %d 处、title %d 处）" % (len(meta), len(title)))
    if meta[0] != title[0]:
        die("原件里的数据日前后不一致：report-meta %s ≠ title %s" % (meta[0], title[0]))
    return meta[0]


def find_echarts(html):
    """返回 (整块起点, 整块终点, 库源码, 版本号)。不是恰好一个库块或解析不到唯一版本号即 fail-closed。"""
    hits = []
    for m in SCRIPT.finditer(html):
        attrs, body = m.group(1), m.group(2)
        if re.search(r"\bsrc\s*=", attrs, re.I) or len(body) < LIB_MIN_CHARS:
            continue
        lead = body.lstrip()[:1500]
        if lead.startswith("/*") and "Apache Software Foundation" in lead and "echarts" in body:
            hits.append(m)
    if len(hits) != 1:
        die("内联 echarts 库脚本块应恰好一个，实际 %d 个" % len(hits))
    m = hits[0]
    vers = sorted(set(VERSION.findall(m.group(2))))
    if len(vers) != 1:
        die("从 echarts 库源码里解析不到唯一版本号（找到：%s）" % (", ".join(vers) or "无"))
    ver, lib = vers[0], m.group(2)
    if not CHECK_PIN:
        return m.start(), m.end(), lib, ver
    if ver not in PINNED_LIB_SHA256:
        die("内联 echarts 版本 %s 不在已核对名单（%s）；先跑 --check-cdn 核对后再登记" % (ver, ", ".join(sorted(PINNED_LIB_SHA256))))
    got = hashlib.sha256(lib.encode("utf-8")).hexdigest()
    if got != PINNED_LIB_SHA256[ver]:
        die("内联 echarts %s 的源码指纹 %s 与已核对的 %s 不符（库体被改或不是官方构建）" % (ver, got[:16], PINNED_LIB_SHA256[ver][:16]))
    return m.start(), m.end(), lib, ver


def slim_doc(html):
    """完整原件 -> (瘦身后的完整文档, echarts 信息, {相对路径: (原 data URI, 字节)})。"""
    s, e, lib, ver = find_echarts(html)
    block = html[s:e]
    cdn = CDN_FMT % ver
    tag = '<script src="%s"></script>' % cdn
    if tag in html or cdn in html:
        die("原件里已出现同一个 CDN 地址，回填无法保证唯一")
    doc = html[:s] + tag + html[e:]
    assets = {}

    def repl(m):
        if len(m.group(0)) < BIG_URI_CHARS:
            return m.group(0)
        mime = m.group(1)
        if mime not in EXT:
            die("未知的大图类型：%s" % mime)
        try:
            data = base64.b64decode(m.group(2), validate=True)
        except Exception as ex:
            die("大图 base64 解码失败：%s" % ex)
        rel = "assets/%s.%s" % (hashlib.sha256(data).hexdigest()[:16], EXT[mime])
        if rel in html:
            die("外置路径与原件已有文本相撞：%s" % rel)
        if rel in assets and assets[rel][0] != m.group(0):
            die("同一内容的大图出现了两种写法，回填不唯一：%s" % rel)
        assets[rel] = (m.group(0), data)
        return rel

    doc = URI.sub(repl, doc)
    # 回填校验：外置路径换回原 data URI、CDN 标签换回原库块，必须与原件一致
    back = doc
    for rel, (uri, _) in assets.items():
        back = back.replace(rel, uri)
    if back.count(tag) != 1:
        die("瘦身后的文档里 CDN 标签不是恰好一处")
    back = back.replace(tag, block)
    if back != html:
        die("回填校验失败：拆分不可逆")
    info = {"version": ver, "cdn_url": cdn, "inline_block_sha256": hashlib.sha256(block.encode("utf-8")).hexdigest(),
            "inline_block_chars": len(block), "inline_source_sha256": hashlib.sha256(lib.encode("utf-8")).hexdigest(),
            "inline_source_chars": len(lib)}
    return doc, info, assets, lib


def check_cdn(lib, info):
    """联网核对：CDN 文件与内联库源码（去首尾空白后）是否逐字节相同。只打印，不写产物。"""
    import urllib.request
    try:
        got = urllib.request.urlopen(info["cdn_url"], timeout=60).read()
    except Exception as ex:
        sys.exit("check-cdn FAIL：下载不到 %s（%s）" % (info["cdn_url"], ex))
    a, b = got.strip(), lib.encode("utf-8").strip()
    sa, sb = hashlib.sha256(a).hexdigest(), hashlib.sha256(b).hexdigest()
    if a == b:
        print("check-cdn ok · echarts %s · CDN 与内联逐字节相同（去首尾空白后）· %d 字节 · sha %s" % (
            info["version"], len(a), sa[:16]))
        return
    va = sorted(set(VERSION.findall(got.decode("utf-8", "replace"))))
    sys.exit("check-cdn DIFF：CDN %d 字节 sha %s（版本 %s）≠ 内联 %d 字节 sha %s（版本 %s）。"
             "不相同不等于不能用，但需人工确认是否同一构建" % (
                 len(a), sa[:16], ",".join(va) or "?", len(b), sb[:16], info["version"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src")
    ap.add_argument("--max-chars", type=int, default=300000)
    ap.add_argument("--check-cdn", action="store_true")
    ap.add_argument("--expect-date", help="期望的原件数据日 YYYY-MM-DD；缺省＝太平洋时间的今天")
    a = ap.parse_args()
    brain = artifact_fragment.brain_root()
    src = os.path.expanduser(a.src) if a.src else default_src(brain)
    if not os.path.isfile(src):
        die("原件不存在：%s" % src)
    raw = open(src, "rb").read()
    try:
        html = raw.decode("utf-8")
    except UnicodeDecodeError as ex:
        die("原件不是 UTF-8：%s" % ex)
    if a.check_cdn:
        global CHECK_PIN
        CHECK_PIN = False
    else:
        want, got = expected_day(a.expect_date), source_data_day(html)
        if got != want:
            die("原件数据日 %s ≠ 期望 %s（上游可能没生成当期日报；不重发旧报）" % (got, want))
    doc, info, assets, lib = slim_doc(html)
    if a.check_cdn:
        check_cdn(lib, info)
        return
    # 去壳。build() 结构不符时自己 fail-closed 退出；此时尚未写过任何文件
    frag = artifact_fragment.build(doc, a.max_chars)
    # 片段自检：外链只应有那一个 CDN 脚本；每张外置图恰好被引用；不残留大号 data URI
    srcs = re.findall(r'<script\b[^>]*\bsrc=["\']([^"\']+)', frag, re.I)
    if srcs != [info["cdn_url"]]:
        die("片段里的外链脚本不是恰好一个 echarts CDN：%s" % srcs)
    if len(assets) < MIN_ASSETS:
        die("原件里没有可外置的大图（题图缺失）：应至少 %d 张，实际 %d 张" % (MIN_ASSETS, len(assets)))
    for rel in assets:
        if frag.count(rel) < 1:
            die("片段里找不到外置图引用：%s" % rel)
    if any(len(m.group(0)) >= BIG_URI_CHARS for m in URI.finditer(frag)):
        die("片段里仍残留大号 data:image")
    if frag.encode("utf-8").decode("utf-8") != frag:
        die("片段无法按 UTF-8 写出")
    # —— 以下才开始写盘 ——
    out = os.path.join(brain, ".tmp", "artifact-publish", BOARD_ID)
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    for rel, (_, data) in sorted(assets.items()):
        p = os.path.join(out, rel)
        if not (os.path.exists(p) and open(p, "rb").read() == data):
            open(p, "wb").write(data)
    open(os.path.join(out, "artifact.html"), "w", encoding="utf-8").write(frag)
    man = {"id": BOARD_ID, "source": a.src or src, "source_sha256": hashlib.sha256(raw).hexdigest(),
           "artifact_sha256": hashlib.sha256(frag.encode("utf-8")).hexdigest(), "artifact_chars": len(frag),
           "echarts": info,
           "assets": {rel: hashlib.sha256(d).hexdigest() for rel, (_, d) in sorted(assets.items())},
           "assets_bytes": {rel: len(d) for rel, (_, d) in sorted(assets.items())}}
    open(os.path.join(out, "manifest.json"), "w", encoding="utf-8").write(
        json.dumps(man, ensure_ascii=False, indent=1) + "\n")
    print("split ok · %s · artifact %d chars sha %s · echarts %s → CDN（内联块 %d chars sha %s）· assets %d · source sha %s" % (
        BOARD_ID, len(frag), man["artifact_sha256"][:8], info["version"], info["inline_block_chars"],
        info["inline_block_sha256"][:8], len(assets), man["source_sha256"][:8]))


if __name__ == "__main__":
    main()
