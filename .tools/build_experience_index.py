#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""经验索引生成器 v2——从 GOTCHAS/通用教训/经验库 扫描生成薄索引（非事实源 · 可重建 · 幂等）。
v2（2026-09-03 独立审查修复）：①覆盖 4 种条目格式（H2/H3/列表粗体/表格）；②纳入经验库 EXP 条目；③字段扩至 9 项。
用法:
  python3 build_experience_index.py          # Mac 终端（DOCS_DIR 默认 ~/Documents）
  DOCS_DIR=/sessions/xxx/mnt/Documents python3 build_experience_index.py   # 沙箱
产物: brain/permanent/经验索引.md + brain/permanent/_exchange_index.md
  （2026-11-13 加：环境变量 EXP_INDEX_OUT / EXP_EXCH_OUT 可把两件产物改写到别处——验证用，不覆盖正式索引；默认不变）
参数（2026-11-24 加 · 通用教训 G-X236 同根第三次复发后 Doctor 批）：
  python3 build_experience_index.py --help          # 只打印用法，不扫描、不写盘
  python3 build_experience_index.py --out 目录       # 预跑：两件产物写进该目录（须已存在、不得是正式 permanent/），正式索引不动
  任何未知参数都直接报错退出（退出码 2），不写盘；不带参数时行为不变。--out 优先于两个环境变量。
PEC 副本对账（2026-12-05 加 · Doctor 批 G-37 P3「经验索引加对账检查即可、不改读源」）：PEC 条目仍从 brain/PEC/GOTCHAS.md
  （表格式副本索引）读；另比对其编号集合与真源 Projects/PEC/GOTCHAS.md 标题里的 G 号集合，不等＝索引头 ⛔ 行 + stderr，
  产物照写，作为脚本运行时退出码 1（被 import 时不退出）。表格行有「状态」列时按该列判状态（此前一律「未标」）。
同条订正（2026-11-13 加 · TODO「经验索引生成器不识别同条订正」）：条目正文若有 `**⚠ … 同条订正（NOTE-…）…**：…` 追记，
  索引行标「已订正→指向 <NOTE 编号>」，标题显示订正句首句（原标题括注于后），状态取订正段可判定的状态、判不出则沿用原判。
原则: 索引只含指针与状态摘要，正文真源=各项目 GOTCHAS.md / 通用教训.md / 经验库.md；索引可随时重建。
"""
import os, re, sys, hashlib, datetime, json, argparse

# 参数解析必须排在一切扫描与写盘之前：--help、未知参数都在这里退出，不碰任何文件。
_ap = argparse.ArgumentParser(
    prog="build_experience_index.py", allow_abbrev=False,
    description="经验索引生成器 v2：扫描 GOTCHAS／通用教训／经验库，重写 brain/permanent/经验索引.md 与 _exchange_index.md。"
                "不带参数＝写正式索引。")
_ap.add_argument("--out", metavar="目录",
                 help="预跑：两件产物写进该目录（须已存在，不得是正式 permanent/），正式索引不动")
_args = _ap.parse_args()

DOCS = os.environ.get("DOCS_DIR") or os.path.expanduser("~/Documents")
BRAIN = os.path.join(DOCS, "Claude/brain")
PERM = os.path.join(BRAIN, "permanent")
OUT = os.environ.get("EXP_INDEX_OUT") or os.path.join(PERM, "经验索引.md")
EXCH = os.environ.get("EXP_EXCH_OUT") or os.path.join(PERM, "_exchange_index.md")
if _args.out is not None:
    if not os.path.isdir(_args.out):
        _ap.error(f"--out 目录不存在：{_args.out}")
    # 用 samefile 比（按文件系统身份，不按路径字符串）：大小写不分的 APFS 上 PERMANENT、尾斜杠、相对路径、
    # 符号链接都指向同一目录。另把真实 brain 的 permanent 也列进去：DOCS_DIR 指向夹具时，--out 也不能写进真实索引。
    # （2026-11-24 独立验收限①②）
    _guard = {PERM, os.path.join(os.path.expanduser("~/Documents"), "Claude/brain/permanent")}
    if any(os.path.isdir(g) and os.path.samefile(_args.out, g) for g in _guard):
        _ap.error("--out 不得指向正式 permanent/ 目录；要写正式索引请不带参数运行")
    OUT = os.path.join(_args.out, "经验索引.md")
    EXCH = os.path.join(_args.out, "_exchange_index.md")

MACHINE_GATES = [
    "Database/行业研究/rules/kg_promote.py",
    "Database/行业研究/rules/check_desc_shrink.py",
    "Database/行业研究/rules/bare_alias_check.py",
    "Database/行业研究/rules/check_id_consistency.py",
    "Database/行业研究/rules/name_code_consistency_check.py",
    "Database/行业研究/consumers/龙鱼五力/check_ds_evidence.py",
    "Database/行业研究/consumers/龙鱼五力/test_check_ds_evidence.py",
]

TYPE_MAP = [("ERR", "故障"), ("BUG", "缺陷"), ("RISK", "风险"), ("INFRA", "设施"),
            ("FIX", "修复"), ("NOTE", "观察"), ("NAMING", "命名"), ("GOTCHA", "坑"),
            ("EXP", "经验"), ("G-", "教训"), ("G-X", "教训")]

def sha256(p):
    try:
        return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
    except Exception:
        return "MISSING"

# 2026-11-24 G-X296（Doctor 裁「取最后一条」）：条目内有多条状态行时以最后一条为准，追记式复发/复核/落签才能反映到索引。
# 只认两种位置，避免误抓正文：① 行首（可带 `-`/`*`/`|` 前缀）的状态行；② 任意行里以「 · 状态：」引出的行内状态
# （本意为复核行，如 `- **独立复核（日期）**: … · 状态：✅ · …`，实际不限复核行）。两者按出现位置取最后一条，不按日期。
# 行中间的 `**状态**`（含反引号、「」引用）与句中「。状态：」不算（后者是已知漏判，见 G-X296 独立验收限①）。
def last_status(body, line_pat):
    cands = [(m.start(), m.group(1)) for m in re.finditer(r"^\s*(?:[-*|]\s*)*" + line_pat, body, re.M)]
    cands += [(m.start(), m.group(1)) for m in re.finditer(r" · 状态\s*[:：]\s*([^\n]+)", body)]
    return max(cands)[1] if cands else None

def status_of(body, title=""):
    """状态行 → 标题内嵌（白泽等格式·🔄 在 ✅ 前按出现序） → 正文头部窗口。"""
    pat = r"\*\*状态[:：]?\*\*\s*[:：]?\s*([^\n*]+)"  # 2026-11-05：兼容 `**状态：**`（DVA 6 条曾落 —）
    s = last_status(body, pat)
    if s is None:  # ①②都没有（状态写在行中间的旧格式）：沿用原判法，取全文第一处
        m = re.search(pat, body)
        s = m.group(1) if m else None
    if s is not None:
        pass
    elif title:
        s = title
    else:
        s = body[:600]
    # 2026-11-07 Doctor 裁 1A（司南 NOTE-20261105-001）：先切掉「← 原 / 原：/（原：」之后的旧状态词，再按首个 mark 判——
    # 使「✅ 已修复（原：🔄 待验）」判 ✅、「🔄 已修待验（…✅ 归 Doctor）」仍判 🔄。mark 优先序不变。
    s = re.split(r"[←（(]\s*原[:：]?|←\s*原|原[:：]", s)[0]
    for mark in ("🔄", "⚠", "✅", "⏳", "📌"):  # 2026-11-05 Doctor 裁 9A：📌 常驻 入闭集，与「—未标」区分
        if mark in s:
            return mark
    return "—"

# Projects/ 来源专用（brain 来源仍走 status_of，旧条目判定不变）。
# 同一行既有开放词又有闭合词时判开放：宁可多报，不低报（海螺 GOTCHA-20260819-001 同类教训）。
OPEN_TOKENS = (("🔄", "🔄"), ("⚠", "⚠"), ("⏳", "⏳"), ("📌", "📌"), ("已知风险", "⚠"), ("已修待验", "🔄"), ("待修复", "🔄"),
               ("未修复", "🔄"), ("待执行", "🔄"), ("待核", "🔄"), ("待裁", "🔄"), ("待老师", "🔄"), ("待验", "🔄"))
CLOSED_TOKENS = ("✅", "已解决", "已修复", "已修", "已裁", "已定性", "已登记", "已验证", "已复核", "并修复")

def project_status(body, title=""):
    """覆盖 `**状态**:`、`**状态：**`、`| **状态** | x |`、`状态: x`、`- 状态：x`；无状态行则看标题。"""
    s = last_status(body, r"(?:\*\*)?状态(?:\*\*)?\s*[:：|]?\s*(?:\*\*)?\s*[:：|]?\s*(.+)$")
    if s is None:
        s = title
    for token, mark in OPEN_TOKENS:
        if token in s:
            return mark
    return "✅" if any(token in s for token in CLOSED_TOKENS) else "—"

def type_of(eid):
    for pre, t in TYPE_MAP:
        if eid.startswith(pre):
            return t
    return "其他"

def date_of(eid):
    m = re.search(r"(20\d{2})[.-]?(\d{2})[.-]?(\d{2})", eid)
    return m.group(1) + "-" + m.group(2) + "-" + m.group(3) if m else "—"

def machine_hint(body):
    return bool(re.search(r"(check_desc_shrink|bare_alias_check|kg_promote|kg_merge_safe|check_ds_evidence|第1[0-9]项|负向测试|断言|校验脚本|门禁|守卫|guard)", body))

entries = []

SEEN_IDS = {}
SOURCE_WARNINGS = []
# 同条订正追记：`**⚠ 2026-11-01 同条订正（NOTE-20261101-001 · 追记不新建）**：订正正文…`
CORR_RE = re.compile(r"^\*\*⚠[^*\n]*?同条订正\s*[（(]\s*(NOTE-\d{8}-\d{3})[^*\n]*\*\*\s*[:：]?\s*(.*)$", re.M)


def correction_of(body):
    """返回 (NOTE 编号, 订正首句, 订正段状态) 或 None。订正首句＝订正正文到第一个「——」或「。」为止，去 ** 与反引号。"""
    m = CORR_RE.search(body or "")
    if not m:
        return None
    rest = m.group(2)
    head = re.split(r"——|。", rest, maxsplit=1)[0]
    head = re.sub(r"\*\*|`", "", head).strip()
    return m.group(1), head, status_of(rest)


def add(proj, eid, title, body, fname, status=None):
    if "YYYYMMDD" in eid or "NNN" in eid:
        return
    # 2026-11-05 审计：同来源同 ID 不再双计（PEC 表格+列表双写 14 条、通用教训「G-X2 补」追记、烛照撞号曾被静默双计）；标题不同才告警
    # 2026-11-07 Doctor 裁 2A：去重键＝「来源节 + ID」复合键——仅同来源同 ID 才算重复；跨来源撞号（如 ERR-20260907-001 在 EAL / 烛照九阴 各一条）各自入索引、不互相覆盖
    key = (proj, eid)
    if key in SEEN_IDS:
        if SEEN_IDS[key] != title:
            SOURCE_WARNINGS.append(f"编号重复（同来源 · 保留先出现者）：{proj}/{eid} @ {fname}")
        return
    SEEN_IDS[key] = title
    st = status or status_of(body, title)
    corr = correction_of(body)
    if corr:
        note, head, cst = corr
        if head:
            title = f"{head}（原：{title}）"
        if cst != "—":
            st = cst
    entries.append({
        "proj": proj, "id": eid, "title": title.replace("|", "｜")[:64],
        "corr": corr[0] if corr else "",
        "type": type_of(eid), "date": date_of(eid), "status": st,
        "mach": "✓" if machine_hint(body) else "-",
        "ptr": fname, "xside": "-", "body": body,
        "trig": trigger_of(body),
    })

TRIG_PRI = ["警报信号", "判据", "做法", "强制询问", "强制问询", "避坑", "预防门禁", "触发条件", "修法", "处置"]

def trigger_of(body):
    """**触发条件**（2026-09-29 加 · 承 Doctor 批）：从条目**自带的、被加粗的字段名行**里抽**一行**——
    **不改任何正文，只改「索引抽什么」**。
    为什么需要：原索引只抽标题，而「万能概念陷阱」这类标题**判不出「此刻该不该把它调出来」**。
    收严口径（首版放到「任意含关键词的行」，实测抽到的是标题装饰 `（★★★ 关键 · …）` ⇒ 已收紧）：
      ① 只认**被 `**…**` 包住的字段名行**（或紧邻其下的正文行）；
      ② 值须 ≥6 字且**不以括号开头**（滤掉 `（★★★ 关键 · 2026-05-20 立）` 这类装饰）；
      ③ 按 `TRIG_PRI` **优先级**取第一个命中（判据／做法 先于 修法／处置）；
      ④ 抽不到 ⇒ `—`（如实标，不编）。
    ⚠ 已知缺：**老格式条目**（标题写作 `**G-Xn 标题**（★★★…）`、下设无加粗字段名）抽不到 ⇒ `—`。"""
    lines = (body or "").splitlines()
    for name in TRIG_PRI:
        pat = re.compile(rf"^\s*(?:>\s*)?(?:[-*]\s*)?\*\*\s*{re.escape(name)}[^*]*\*\*\s*[:：]?\s*(.*)$")
        for i, l in enumerate(lines):
            m = pat.match(l)
            if not m:
                continue
            seg = m.group(1).strip()
            if not seg:
                for nxt in lines[i + 1:i + 4]:
                    if nxt.strip():
                        seg = nxt.strip()
                        break
            seg = re.sub(r"^[-*>\s]+", "", seg)
            seg = re.sub(r"\*\*|`", "", seg).strip()
            if len(seg) >= 6 and not seg.startswith(("（", "(")):
                return f"[{name}] {seg[:54]}"
    return "—"


def seg_until(txt, start, marker):
    body = txt[start:]
    nxt = re.search(marker, body, re.M)
    return body[:nxt.start()] if nxt else body

def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def table_status(txt, pos):
    """表格行的状态列（2026-12-05）：表头＝该行之上连续 `|` 行中的最上一行；表头无「状态」列返回 None（交 add 照旧判）。
    行内单元格多于表头时，状态列若是末列则把多出的单元格并回（状态文字里含 `|` 的情形）。"""
    before = txt[:pos].split("\n")[:-1]
    hdr = None
    for ln in reversed(before):
        if not ln.lstrip().startswith("|"):
            break
        hdr = ln
    if hdr is None:
        return None
    cols = _cells(hdr)
    if "状态" not in cols:
        return None
    i = cols.index("状态")
    row = _cells(txt[pos:].split("\n", 1)[0])
    if i >= len(row):
        return "—"
    cell = " | ".join(row[i:]) if i == len(cols) - 1 else row[i]
    return status_of(cell)

# PEC 副本 ↔ 真源 编号对账（2026-12-05 · G-37 P3 · Doctor 批「加对账检查即可」）
#   副本＝brain/PEC/GOTCHAS.md 表格行首的 G 号（含 `G-15.a/b`、`**G-08 …**` 这类变体，取数字）；
#   真源＝Projects/PEC/GOTCHAS.md 二至四级标题里出现的 G 号（`### G-01：`、`## 四十二、…（G-48 · …）`、`## G-28 · …` 等）。
#   已知限：标题里顺带提到的别条 G 号也计入真源集合（被提到的都是已有条目，不会造成假红）；HTML 注释内的不计。
PEC_COPY = os.path.join(BRAIN, "PEC", "GOTCHAS.md")
PEC_CANON = os.path.join(DOCS, "Claude", "Projects", "PEC", "GOTCHAS.md")
PARITY_ERRORS = []

def pec_copy_ids(txt):
    txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    return {int(n) for n in re.findall(r"^\|\s*(?:\*\*)?\s*G-(\d+)", txt, re.M)}

def pec_canon_ids(txt):
    txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    ids = set()
    for h in re.findall(r"^#{2,4} (.*)$", txt, re.M):
        ids |= {int(n) for n in re.findall(r"(?<![A-Za-z0-9-])G-(\d+)(?!\d)", h)}
    return ids

def check_pec_parity():
    has_copy, has_canon = os.path.isfile(PEC_COPY), os.path.isfile(PEC_CANON)
    if not has_copy and not has_canon:
        return  # 夹具/无 PEC 的环境：不适用
    if not (has_copy and has_canon):
        PARITY_ERRORS.append("PEC 对账无法进行：" + ("真源 Projects/PEC/GOTCHAS.md 缺失" if has_copy else "副本 brain/PEC/GOTCHAS.md 缺失"))
        return
    a = pec_copy_ids(open(PEC_COPY, encoding="utf-8").read())
    b = pec_canon_ids(open(PEC_CANON, encoding="utf-8").read())
    fmt = lambda xs: "、".join(f"G-{n:02d}" for n in sorted(xs)) or "无"
    if not b:
        PARITY_ERRORS.append("PEC 对账：真源解析出 0 个 G 号（格式变了？）")
    elif a != b:
        PARITY_ERRORS.append(f"PEC 副本与真源编号不一致：真源有、副本缺 {fmt(b - a)}；副本有、真源无 {fmt(a - b)}"
                             "（副本 brain/PEC/GOTCHAS.md 须补行，或核真源）")

check_pec_parity()

# 无方括号的编号标题（2026-11-30 Doctor 批「改生成器解析」· 司南 ERR-20261130-003 影响面：烛照九阴
#   `### ERR-20261125-001 · 标题`）。GOTCHA-NNN / G-NN 另有分支，这里排除；模板占位（YYYYMMDD/NNN）不算条目。
NB_HEAD = r"^#{2,3} (?!\[)(?!(?:GOTCHA|G)-\d+\s*[:：·—-])([A-Z][A-Z0-9]*(?:-[A-Za-z0-9]+)+)\s*[:：·—-]+\s*(.*)$"
ID_TOKEN = re.compile(r"\b[A-Z][A-Z0-9]*-[A-Za-z]*\d")
# brain 分支的告警单独存：下面 Projects 分支会重置 SOURCE_WARNINGS（该重置的去留不在本次范围）
BRAIN_WARNINGS = []

# 1) 各项目 GOTCHAS：H2 格式（渊图/烛照九阴/龙鱼五力/风险日报等）
for d in sorted(os.listdir(BRAIN)):
    p = os.path.join(BRAIN, d, "GOTCHAS.md")
    if not os.path.isfile(p):
        continue
    txt = open(p, encoding="utf-8").read()
    parsed = set()  # 已解析成条目的标题起点，用于下面的未解析告警
    # 方括号条目的正文也在无方括号编号标题处截断，否则前一条会吞掉后一条的状态行（2026-11-30）
    for m in re.finditer(r"^## \[([^\]]+)\]\s*(.*)$", txt, re.M):
        parsed.add(m.start())
        add(d, m.group(1), m.group(2).strip(), seg_until(txt, m.end(), r"^## \[|" + NB_HEAD), f"{d}/GOTCHAS.md")
    # H3 格式（剑酒青丘）
    for m in re.finditer(r"^### \[([^\]]+)\]\s*(.*)$", txt, re.M):
        parsed.add(m.start())
        add(d, m.group(1), m.group(2).strip(), seg_until(txt, m.end(), r"^### \[|^## \[|^## |" + NB_HEAD), f"{d}/GOTCHAS.md")
    # 无方括号编号标题（烛照九阴 `### ERR-… · 标题`）：brain 来源，状态照 status_of 判
    for m in re.finditer(NB_HEAD, txt, re.M):
        if "YYYYMMDD" in m.group(1) or "NNN" in m.group(1):
            continue
        parsed.add(m.start())
        add(d, m.group(1), m.group(2).strip(), seg_until(txt, m.end(), r"^#{1,3} "), f"{d}/GOTCHAS.md")
    # 无方括号 H2/H3 格式（2026-11-05 并入：白泽大宗 `### GOTCHA-NNN: 标题`、星空 `### G-NN · 标题`；照 Projects 分支写法）
    for m in re.finditer(r"^#{2,3} ((?:GOTCHA|G)-\d+)\s*[:：·—-]+\s*(.*)$", txt, re.M):
        parsed.add(m.start())
        body = seg_until(txt, m.end(), r"^#{2,3} ")
        # 这两种格式只经并入进 brain，状态多为表格行/文字开放词（如「待老师核订」），沿用并入前 Projects 分支的 project_status 判法，不改判
        add(d, m.group(1), m.group(2).strip(), body, f"{d}/GOTCHAS.md", status=project_status(body, m.group(2).strip()))
    # 列表粗体格式（白泽大宗 G-01 等）
    for m in re.finditer(r"^- \*\*(G-\d+)\s+(.*?)\*\*", txt, re.M):
        add(d, m.group(1), m.group(2).strip(), seg_until(txt, m.end(), r"^- \*\*G-\d+|^## |^# "), f"{d}/GOTCHAS.md")
    # 表格索引格式（PEC G-01~G-14 全表索引行 + G-15+ 候选区索引行）
    # 2026-12-05：表头有「状态」列的表（PEC G-15+ 候选区），按该列判状态；无该列的表（G-01~G-14 全表）照旧走 status_of(标题)
    for m in re.finditer(r"^\|\s*(G-\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|", txt, re.M):
        add(d, m.group(1), m.group(2).strip(), "", f"{d}/GOTCHAS.md 全表索引（正文在 Projects/PEC/GOTCHAS.md）",
            status=table_status(txt, m.start()))
    # 带编号、带状态行却没被解析成条目的标题 → 索引头告警（2026-11-30：防同类格式再静默漏收）
    heads = list(re.finditer(r"^#{2,3} (.*)$", txt, re.M))
    missed = [h.group(1)[:30] for j, h in enumerate(heads) if h.start() not in parsed
              and ID_TOKEN.search(h.group(1)) and "YYYYMMDD" not in h.group(1) and "NNN" not in h.group(1)
              and re.search(r"^\s*(?:[-*]\s*)?(?:\*\*)?状态", txt[h.end():heads[j + 1].start() if j + 1 < len(heads) else len(txt)], re.M)]
    if missed:
        BRAIN_WARNINGS.append(f"未解析标题 {len(missed)} 个（带编号与状态行，未进索引）：{d}/GOTCHAS.md：" + "；".join(missed))

# 1b) canonical 落在 Projects/ 的 GOTCHAS（2026-11-04 Doctor 批「修生成器」· ERR-20261104-004）
#     显式白名单，不递归扫：DVA 为历史副本（权威在 Codex 镜像仓）、烛照九阴为退役指针，都不进来。
#     条目格式：`[ID]` 标题、`GOTCHA-NNN:`／`G-NNN —` 标题、`- **EAL-M001 · …**` 列表。
#     `### [ ] 待办勾选` 不算条目；带状态行却解析不了的标题会写进索引头，不静默跳过。
PROJECT_SOURCES = [
    ("白泽观星", "Projects/Financial/白泽观星/GOTCHAS.md"),
    ("海螺姑娘", "Projects/海螺姑娘/GOTCHAS.md"),
    ("EAL", "Projects/Financial/Event-Attribution-Ledger/GOTCHAS.md"),
    ("渊图·DB实时坑库", "../Database/行业研究/渊图_GOTCHAS.md"),  # 2026-11-05 Doctor 裁 10A：渊图实时坑库（28 条，19 条 brain 无）
]
# 2026-11-05 Doctor 裁 1A：白泽大宗 / 风险日报 / 星空 三项目 Projects 侧 GOTCHAS 已逐字并入 brain 侧「自 Projects 侧并入」节，
#     Projects 侧退为指针，故从白名单移除（brain 分支已补 `### GOTCHA-NNN:` / `### G-NN ·` 无方括号标题解析以守恒条数）。
NOT_COVERED = ("Projects/DVA（含 yt-dlp；历史副本，真源在 Codex 镜像仓）、Projects/Financial/烛照九阴（退役指针，含 news）、"
               "Projects/{风险日报,星空,Financial/白泽大宗}（2026-11-05 已并入 brain 侧 canonical）、"
               "Projects/PEC（brain 已有全表索引；编号集合与真源逐次对账，不等即报 ⛔）、Projects/O MY HTML 与 Projects/Financial/剑酒青丘/*（无编号格式）、"
               "EAL/backtest/eal_v3（只读保留件）")
PROJECT_ENTRY_RES = [
    re.compile(r"^#{2,3} \[([A-Z][A-Z0-9]*(?:-[A-Za-z0-9]+)+)\]\s*(.*)$", re.M),
    re.compile(r"^#{2,3} ((?:GOTCHA|G)-\d+)\s*[:：·—-]+\s*(.*)$", re.M),
    re.compile(r"^- \*\*([A-Z]+-[A-Z]*\d+)\s*·\s*(.*?)\*\*", re.M),
]
SOURCE_WARNINGS = []
for proj, rel in PROJECT_SOURCES:
    p = os.path.join(DOCS, "Claude", rel)
    if not os.path.isfile(p):
        SOURCE_WARNINGS.append(f"来源缺失：{rel}")
        continue
    txt = re.sub(r"<!--.*?-->", "", open(p, encoding="utf-8").read(), flags=re.S)
    ptr = "../" + rel  # 证据指针统一相对 brain/
    matches = sorted((m for r in PROJECT_ENTRY_RES for m in r.finditer(txt)), key=lambda m: m.start())
    matches = [m for m in matches if "YYYYMMDD" not in m.group(1) and "NNN" not in m.group(1)]
    starts = {m.start() for m in matches}
    seen = {e["id"] for e in entries if e["proj"] == proj}
    for i, m in enumerate(matches):
        if m.group(1) in seen:  # seen 按来源分键（proj 内），跨来源撞号不在此拦
            SOURCE_WARNINGS.append(f"编号重复（同来源 · 保留先出现者）：{proj}/{m.group(1)} @ {rel}")
            continue
        seen.add(m.group(1))
        end = matches[i + 1].start() if i + 1 < len(matches) else len(txt)
        body = txt[m.end():end]
        sect = re.search(r"^## ", body, re.M)
        body = body[:sect.start()] if sect else body
        title = m.group(2).strip()
        add(proj, m.group(1), title, body, ptr, status=project_status(body, title))
    if not matches:
        SOURCE_WARNINGS.append(f"来源解析为 0 条：{rel}")
    # 带状态行却没被解析成条目的标题
    heads = list(re.finditer(r"^#{2,3} (.*)$", txt, re.M))
    missed = [h.group(1)[:30] for j, h in enumerate(heads) if h.start() not in starts
              and re.search(r"^\s*(?:[-*]\s*|\|\s*\*\*)*(?:\*\*)?状态", txt[h.end():heads[j + 1].start() if j + 1 < len(heads) else len(txt)], re.M)]
    if missed:
        SOURCE_WARNINGS.append(f"未解析标题 {len(missed)} 个（带状态行，未进索引）：{rel}：" + "；".join(missed))

# 2) 通用教训（粗体 G-X 行）
gl = os.path.join(PERM, "通用教训.md")
if os.path.isfile(gl):
    gl_txt = open(gl, encoding="utf-8").read()
    for m in re.finditer(r"^\*\*(G-X\d+)\s+(.*?)\*\*", gl_txt, re.M):
        add("通用教训", m.group(1), m.group(2).strip(), gl_txt[m.end():m.end()+1500], "permanent/通用教训.md")
    for m in re.finditer(r"^## \[(G-X\d+)\]\s*(.*)$", gl_txt, re.M):
        add("通用教训", m.group(1), m.group(2).strip(), seg_until(gl_txt, m.end(), r"^## \[|^## "), "permanent/通用教训.md")

# 3) 经验库 EXP（H3 · cases/patterns 分节）
exp = os.path.join(PERM, "经验库.md")
if os.path.isfile(exp):
    exp_txt = open(exp, encoding="utf-8").read()
    cur_sect = "经验库"
    for m in re.finditer(r"^## (cases|patterns)[^\n]*|^### \[(EXP-[^\]]+)\]\s*(.*)$", exp_txt, re.M):
        if m.group(1):
            cur_sect = m.group(1)
        else:
            add(f"经验库·{cur_sect}", m.group(2), m.group(3).strip(),
                seg_until(exp_txt, m.end(), r"^### \[|^## "), "permanent/经验库.md")

by_proj = {}
for e in entries:
    by_proj.setdefault(e["proj"], []).append(e)

# 对侧状态 sidecar（手写回填不被重建冲掉 · 2026-09-03 立）：permanent/_exchange_status.jsonl
# 行 schema: {"proj": "...", "id": "...", "xside": "⚑已预警|✓已复验", "ts": "...", "evidence": "..."}
XSIDE = {}
xpath = os.path.join(PERM, "_exchange_status.jsonl")
if os.path.isfile(xpath):
    for line in open(xpath, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
            XSIDE[(d["proj"], d["id"])] = d
        except Exception:
            pass
for e in entries:
    d = XSIDE.get((e["proj"], e["id"]))
    if d:
        e["xside"] = f"{d['xside']}@{d['ts'][:10]}"

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
lines = [
    "# 经验索引（薄索引 · 非事实源 · 可重建 · v2）",
    "",
    f"> 生成：{now} · 生成器 brain/.tools/build_experience_index.py（v2）· 重跑幂等",
    "> 字段 10 项（**2026-09-29 加第 10 项「触发条件」** · 承 Doctor 批）：条目ID · 类型 · 日期 · 状态 · 机器化 · 标题 · 证据指针 · 来源主体（节头） · 对侧状态（- 未见 / 👁已扫描未命中 / ⚑已预警 / ✓已复验）。",
    "> 状态闭集：✅已修复/已沉淀 · 🔄待修复/已修待验 · ⚠已知风险 · ⏳旧状态词 · 📌常驻（长期有效的提醒，不计开放也不计未标 · 2026-11-05 Doctor 裁 9A）· —未标。**触发条件＝从条目自带的「警报信号／判据／做法／强制问询／预防门禁」抽一行**（2026-09-29 起；原为「＝标题摘要」，已取代）；正文按指针取。",
    "> 覆盖：brain 各项目 GOTCHAS（H2/H3/列表粗体/表格四格式 + 无方括号编号标题）+ Projects/ 下白名单 GOTCHAS（" + "、".join(n for n, _ in PROJECT_SOURCES) + "）+ 通用教训 + 经验库 EXP。Projects 来源的证据指针相对 brain/。**去重键＝来源节＋条目ID**（2026-11-07 Doctor 裁 2A）：仅同来源同 ID 才合并，跨来源撞号各自成条（引用须带来源）。",
    "> 未纳入：" + NOT_COVERED + "。**「开放 0」只表示已入索引的条目中无开放项；「未标」＝条目无可判定状态，不等于已闭。**",
    *[f"> ⛔ {w}" for w in PARITY_ERRORS],
    *[f"> ⚠ {w}" for w in BRAIN_WARNINGS + SOURCE_WARNINGS],
    "",
    f"## 总览（{len(entries)} 条 · {len(by_proj)} 个来源）",
    "",
]
for proj in sorted(by_proj):
    es = by_proj[proj]
    n_open = sum(1 for e in es if e["status"] in ("🔄", "⚠", "⏳"))
    n_unmarked = sum(1 for e in es if e["status"] == "—")
    n_pin = sum(1 for e in es if e["status"] == "📌")
    lines.append(f"- {proj}: {len(es)} 条（开放 {n_open} · 未标 {n_unmarked}" + (f" · 常驻 {n_pin}" if n_pin else "") + "）")
for proj in sorted(by_proj):
    lines.append(f"\n## {proj}")
    for e in by_proj[proj]:
        lines.append(f"- `{e['id']}` · {e['type']} · {e['date']} · {e['status']} · 闸{e['mach']} · {('已订正→指向 ' + e['corr'] + ' · ') if e.get('corr') else ''}{e['title'][:56]} · **触发**：{e['trig']} · → {e['ptr']} · 对侧{e['xside']}")
open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")

GATES_META = {
    "Database/行业研究/rules/kg_promote.py": {
        "replay": "python3 rules/kg_promote.py <candidate> <base>（参数以 --help 为准）",
        "expect": "一键门全过：丢失 0/第 12 项 0%/双空 0/边 schema PASS/三元组 0",
        "last_run": "2026-09-01 渊图入库场（日志实据·全绿）", "note": "用法未在本场实跑·复验方首跑时核 --help"},
    "Database/行业研究/rules/check_desc_shrink.py": {
        "replay": "python3 rules/check_desc_shrink.py <base> <candidate>（参数以 --help 为准）",
        "expect": "exit 0 = 无 desc 缩减；对未修 _v2 报出 15 处、对 canonical 报 0",
        "last_run": "2026-09-01 渊图 QA 场（日志实据）", "note": "用法未在本场实跑"},
    "Database/行业研究/rules/bare_alias_check.py": {
        "replay": "python3 rules/bare_alias_check.py（参数以 --help 为准）",
        "expect": "大小写重复/裸简称/近名兄弟簇清单；无新增违例",
        "last_run": "2026-08 渊图入库 QA（日志实据）", "note": "用法未在本场实跑"},
    "Database/行业研究/rules/check_id_consistency.py": {
        "replay": "python3 rules/check_id_consistency.py（参数以 --help 为准）",
        "expect": "id 一致性 exit 0（187 条年份警告系存量噪音）",
        "last_run": "2026-08-25 渊图批（日志实据）", "note": "用法未在本场实跑"},
    "Database/行业研究/rules/name_code_consistency_check.py": {
        "replay": "python3 rules/name_code_consistency_check.py（参数以 --help 为准）",
        "expect": "name↔code 无告警",
        "last_run": "2026-09-01 渊图批（日志实据）", "note": "用法未在本场实跑"},
    "Database/行业研究/consumers/龙鱼五力/check_ds_evidence.py": {
        "replay": "python3 check_ds_evidence.py --date 2026-08-29",
        "expect": "有 ⚠ 即 exit 1（设计）；输出三档计数+锚出处",
        "last_run": "2026-09-03 本场实跑（109 只 · ⚠69）"},
    "Database/行业研究/consumers/龙鱼五力/test_check_ds_evidence.py": {
        "replay": "python3 test_check_ds_evidence.py",
        "expect": "5/5 PASS · exit 0",
        "last_run": "2026-09-03 本场 subagent 独立验收实跑（5/5 PASS）"},
}

ex = [
    "# CC 侧经验对侧索引（薄 · 供 VV 只读 · 可重建 · 非事实源）",
    "",
    f"> 生成：{now} · 生成器 brain/.tools/build_experience_index.py（v2）",
    "> 正文真源在 CC 侧 canonical（brain/ 各项目 GOTCHAS.md + Projects/ 下白名单 GOTCHAS + permanent/通用教训.md + permanent/经验库.md），本文件只含定位指针，供跨系统预警与复验。",
    "",
    f"## 摘要（{len(entries)} 条）",
    "结构与 permanent/经验索引.md 相同（对侧对 brain 只读可直取）。",
    "",
    "## 机器闸清单（六字段：路径/SHA/可见性/重放命令/预期通过/最近运行）",
    "",
    "> 可见性统一为「Doctor 侧路径 · VV 可见范围外」——复验需经 Doctor 转达或受控镜像（正文不复制，保持 canonical 唯一）。",
    "",
]
for g in GATES_META:
    m = GATES_META[g]
    ex.append(f"- {g}")
    ex.append(f"  - sha256[:16]={sha256(os.path.join(DOCS, g))}")
    ex.append(f"  - 可见性: Doctor 侧路径 · VV 可见范围外")
    ex.append(f"  - 重放: {m['replay']}")
    ex.append(f"  - 预期通过: {m['expect']}")
    ex.append(f"  - 最近运行: {m['last_run']}" + (f" · ⚠{m['note']}" if m.get("note") else ""))
ex += [
    "",
    "## 对侧状态约定",
    "- 未见（默认 -） / 👁已扫描未命中 / ⚑已预警 / ✓已复验（复验=实读或实跑该条目内容本身，扫描索引不算复验）",
    "- 复验须带：命令 + 关键输出摘录 + 复验日期，回填至本地索引对应条目行（对侧列）。",
    "",
    "## 对侧消费记录（sidecar permanent/_exchange_status.jsonl · 手写不被重建冲掉）",
    "",
]
for line in open(xpath, encoding="utf-8") if os.path.isfile(xpath) else []:
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
        ex.append(f"- {d['ts']} · {d['proj']}/{d['id']} · {d['xside']} · {d['evidence']}")
    except Exception:
        pass
open(EXCH, "w", encoding="utf-8").write("\n".join(ex) + "\n")

print(f"本地索引：{OUT}（{len(entries)} 条）")
print(f"对侧索引：{EXCH}")

if PARITY_ERRORS:
    for w in PARITY_ERRORS:
        print(f"⛔ {w}", file=sys.stderr)
    if __name__ == "__main__":  # 被 gotchas_baseline 等 import 时不退出
        sys.exit(1)
