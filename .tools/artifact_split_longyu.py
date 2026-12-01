#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""龙鱼个股库看板 · 云端精简版拆分器（2026-11-30 立 · Doctor 选择窗裁「精简版上云」）。

原件 Database/龙鱼-标的分析库/_index/龙鱼个股库看板_暗.html 约 103 万字符（PAYLOAD 59 万＋背景图 35 万
＋持仓内嵌页 4.8 万＋外壳），远超发布前通读上限。本工具只读原件（不改不动），产出云端精简版片段：
  1. 背景图外置：唯一的大 data:image 写成 assets/<sha256前16位>.<ext>，CSS 改相对路径。
  2. 数据精简：去掉 K 线、定性研究全文（最近事件/计价/叙事/策略/风险/三问）、搜索键 _q；
     评分轨迹只留最后一条（原页面本就只显示最后一条）；触发器文字截到页面显示所需的 17 字；
     方法候选只留状态。六维、引擎实测、二级子项（含维度层）改紧凑数组，页面载入时由注入的脚本还原成原结构。
  3. 去掉「持仓」标签页（iframe 托管页通读与片段工具都不支持）。
  4. 页头加一行「云端精简版」说明；研究区的六段全文换成一句说明。
  5. 自检：紧凑数据按页面同一规则还原后，与精简前逐项相等（六维/引擎实测/子项/研究摘要的显示结果）。
  6. 交 artifact_fragment.build() 去壳、复位样式、来源白名单检查；片段超过上限即失败。
- 输出：brain/.tmp/artifact-publish/longyu-stock-library/ 下 artifact.html、manifest.json、assets/。
- 确定性：同一输入 → 同一输出。
- fail-closed（exit 1，不写任何产物）：任何一处文本替换不是恰好一处、PAYLOAD 行不是恰好一行、
  大图不是恰好一张、还原自检不过、build() 拒绝、片段超限。所有检查在第一次写盘之前做完。
用法：python3 artifact_split_longyu.py [--src <原件.html>] [--max-chars 200000]
上限依据：风险日报主页片段 21.8 万字符由独立发布班读完发出（published.json 2026-12-01），本页取 20 万。
"""
import argparse, base64, hashlib, json, os, re, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artifact_fragment  # noqa: E402

BOARD_ID = "longyu-stock-library"
DEFAULT_SRC = "Database/龙鱼-标的分析库/_index/龙鱼个股库看板_暗.html"  # 相对 Documents 根
BIG_URI_CHARS = 50000
EXT = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}
URI = re.compile(r"data:(image/[a-z0-9.+-]+);base64,([A-Za-z0-9+/]+={0,2})")
DIMS = ['政策与监管(5)', '技术变革与供需(35)', '竞争格局与产业链(25)',
        '新赛道与未来预期(15)', '估值与安全边际(15)', '财务健康与风险(5)']
FACT_KEYS = ['pe_ttm', 'pb', 'ps_ttm', 'roe_avg', 'gm', 'debt_ratio', 'np_yoy',
             'rev_yoy', 'fin_score', 'total_mv_bn', 'pe_pct_3y', 'rd_rate']
RES_KEEP = ('as_of', 'action', 'cond', 'watch')
DROP = ('kline', '_q')
NOTE = ('云端精简版 · 数据生成 %s · 不含近 20 日 K 线、定性研究全文与持仓页；'
        '完整版是本地原件 Database/龙鱼-标的分析库/_index/龙鱼个股库看板_暗.html')

HYDRATE = r"""
/* 云端精简版：数据以紧凑数组存放，载入时还原成原件结构（artifact_split_longyu.py 注入，勿手改） */
(function(){const C=PAYLOAD.compact; if(!C) return;
  const obj=(keys,arr)=>{const o={}; keys.forEach((k,i)=>{if(arr[i]!=null) o[k]=arr[i];}); return o;};
  DATA.forEach(d=>{
    if(Array.isArray(d.six)) d.six=obj(C.six,d.six);
    if(Array.isArray(d.facts)) d.facts=obj(C.facts,d.facts);
    if(Array.isArray(d.sub)) d.sub=obj(C.six,d.sub);
    if(d.sub) Object.keys(d.sub).forEach(k=>{const r=d.sub[k];
      if(Array.isArray(r)&&r.length&&!Array.isArray(r[0])) d.sub[k]=C.sub[k].map((it,i)=>r[i]==null?null:[it[0],r[i],it[1]]).filter(x=>x);});
    if(d._q==null) d._q=(String(d.name||'')+d.ts+(d.seglabel||'')+(d.track||'')+(d.industry||'')).toLowerCase();
  });
})();"""

RES_OLD = ("det('最近事件与边际增量',res.recent||'—')+det('市场已计价什么',res.pricing||'—')+"
           "det('当前叙事状态',res.narrative||'—')+det('执行策略与备选排序',res.strategy||'—')+"
           "det('带概率的反向风险',res.risks||'—')+det('三问 · 核过/隐患/进化',res.three_q||'—')")
RES_NEW = ("'<div class=\"subcap\">云端精简版不含研究全文（最近事件、市场计价、叙事、策略、反向风险、三问），"
           "完整内容见本地原件。</div>'")


def die(msg):
    sys.exit("split FAIL（fail-closed，未写出产物）：" + msg)


def once(doc, old, new, what):
    n = doc.count(old)
    if n != 1:
        die("%s：应恰好 1 处，实际 %d 处" % (what, n))
    return doc.replace(old, new)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def compact_records(records):
    """返回 (紧凑 records, compact 定义)。"""
    subdef = {}
    for r in records:
        for dim, rows in (r.get('sub') or {}).items():
            for it, sc, mx in rows:
                subdef.setdefault(dim, {})
                if it in subdef[dim] and subdef[dim][it] != mx:
                    subdef[dim][it] = None          # 同一子项满分不一致（rubric 外的子项）→ 该子项不压缩
                else:
                    subdef[dim].setdefault(it, mx)
    sub_order = {dim: sorted([(it, mx) for it, mx in d.items() if mx is not None],
                             key=lambda t: (-(t[1] or 0), t[0])) for dim, d in subdef.items()}
    out = []
    for r in records:
        o = {k: v for k, v in r.items() if k not in DROP}
        o['six'] = [(r.get('six') or {}).get(k) for k in DIMS]
        if set((r.get('six') or {})) - set(DIMS):
            die("六维出现未知键：%s · %s" % (r.get('ts'), set(r['six']) - set(DIMS)))
        o['facts'] = [(r.get('facts') or {}).get(k) for k in FACT_KEYS]
        if set((r.get('facts') or {})) - set(FACT_KEYS):
            die("引擎实测出现未知键：%s" % r.get('ts'))
        sub = {}
        for dim, rows in (r.get('sub') or {}).items():
            order = sub_order.get(dim, [])
            idx = {it: i for i, (it, _) in enumerate(order)}
            if all(it in idx and order[idx[it]][1] == mx for it, _, mx in rows):
                arr = [None] * len(order)
                for it, sc, _ in rows:
                    arr[idx[it]] = sc
                while arr and arr[-1] is None:
                    arr.pop()
                sub[dim] = arr if arr else rows
            else:
                sub[dim] = rows                     # 原样保留（还原脚本见到二维数组即不动）
        if set(sub) - set(DIMS):
            die("子项出现未知维度：%s" % r.get('ts'))
        o['sub'] = [sub.get(k) for k in DIMS]       # 维度按 DIMS 顺序成数组，缺维为 null
        o['hist'] = (r.get('hist') or [])[-1:]
        res = r.get('research')
        if res:
            s = {k: res.get(k) for k in RES_KEEP if res.get(k) is not None}
            if res.get('triggers'):
                s['triggers'] = [{'text': (t.get('text') or '')[:17], 'verdict': t.get('verdict')}
                                 for t in res['triggers']]
            if res.get('evolution'):
                s['evolution'] = [{'status': c.get('status')} for c in res['evolution']]
            o['research'] = s
        out.append(o)
    compact = {'six': DIMS, 'facts': FACT_KEYS, 'sub': {d: [[it, mx] for it, mx in v] for d, v in sub_order.items()}}
    return out, compact


def hydrate_py(o, compact):
    """按注入脚本同一规则还原（自检用）。"""
    six = {k: v for k, v in zip(compact['six'], o['six']) if v is not None}
    facts = {k: v for k, v in zip(compact['facts'], o['facts']) if v is not None}
    sub = {}
    for dim, r in ((k, v) for k, v in zip(compact['six'], o['sub']) if v is not None):
        if r and not isinstance(r[0], list):
            sub[dim] = [[it, r[i], mx] for i, (it, mx) in enumerate(compact['sub'][dim]) if i < len(r) and r[i] is not None]
        else:
            sub[dim] = r
    return six, facts, sub


def view_research(res):
    """页面实际显示的研究摘要（不含六段全文）。"""
    if not res:
        return None
    trig = [((t.get('text') or '')[:16] + ('…' if len(t.get('text') or '') > 16 else ''), t.get('verdict') or '')
            for t in res.get('triggers') or []]
    evo = [c.get('status') or 'candidate' for c in res.get('evolution') or []]
    return [res.get('as_of') or '', res.get('action') or '', res.get('cond') or '', res.get('watch') or '', trig, evo]


def slim(html):
    # ── 1. 背景大图外置 ──
    bigs = [m for m in URI.finditer(html) if len(m.group(0)) >= BIG_URI_CHARS]
    if len(bigs) != 1:
        die("可外置的大图应恰好 1 张（背景图），实际 %d 张" % len(bigs))
    m = bigs[0]
    mime = m.group(1)
    if mime not in EXT:
        die("背景图类型未知：%s" % mime)
    data = base64.b64decode(m.group(2), validate=True)
    rel = "assets/%s.%s" % (hashlib.sha256(data).hexdigest()[:16], EXT[mime])
    doc = html[:m.start()] + rel + html[m.end():]
    if doc.replace(rel, m.group(0), 1) != html:
        die("背景图回填校验不过")

    # ── 2. PAYLOAD 精简 ──
    lines = doc.split('\n')
    pidx = [i for i, l in enumerate(lines) if l.lstrip().startswith('const PAYLOAD')]
    if len(pidx) != 1:
        die("const PAYLOAD 行应恰好 1 行，实际 %d 行" % len(pidx))
    raw = lines[pidx[0]].split('=', 1)[1].strip()
    if not raw.endswith(';'):
        die("PAYLOAD 行不以分号结尾")
    payload = json.loads(raw[:-1])
    recs = payload.get('records') or []
    if not recs:
        die("PAYLOAD 里没有 records")
    srecs, compact = compact_records(recs)
    # 自检：还原后与原数据的显示结果一致
    for a, b in zip(recs, srecs):
        six, facts, sub = hydrate_py(b, compact)
        if six != {k: v for k, v in (a.get('six') or {}).items() if v is not None}:
            die("六维还原不一致：%s" % a.get('ts'))
        if facts != {k: v for k, v in (a.get('facts') or {}).items() if v is not None}:
            die("引擎实测还原不一致：%s" % a.get('ts'))
        if sub != (a.get('sub') or {}):
            die("子项还原不一致：%s" % a.get('ts'))
        if view_research(b.get('research')) != view_research(a.get('research')):
            die("研究摘要显示不一致：%s" % a.get('ts'))
        if b['hist'] != (a.get('hist') or [])[-1:]:
            die("评分轨迹末条不一致：%s" % a.get('ts'))
    sp = {k: v for k, v in payload.items() if k != 'records'}
    sp['records'] = srecs
    sp['compact'] = compact
    pj = json.dumps(sp, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    lines[pidx[0]] = 'const PAYLOAD = ' + pj + ';'
    # 持仓内嵌页清空
    hidx = [i for i, l in enumerate(lines) if l.lstrip().startswith('const HOLDINGS_HTML')]
    if len(hidx) != 1:
        die("const HOLDINGS_HTML 行应恰好 1 行，实际 %d 行" % len(hidx))
    lines[hidx[0]] = 'const HOLDINGS_HTML = "";'
    doc = '\n'.join(lines)

    # ── 3. 版式补丁（每处恰好一次）──
    doc = once(doc, 'const DATA = PAYLOAD.records;', 'const DATA = PAYLOAD.records;' + HYDRATE, "DATA 定义行")
    doc = once(doc, '<button class="tab-btn" data-tab="hold">持仓</button>', '', "持仓标签按钮")
    doc = re.sub(r'<iframe id="holdframe"[^>]*></iframe>', '', doc, count=0) if doc.count('<iframe id="holdframe"') == 1 \
        else die("持仓 iframe 应恰好 1 处，实际 %d 处" % doc.count('<iframe id="holdframe"'))
    doc = once(doc, RES_OLD, RES_NEW, "研究全文六段")
    note = '<div class="sub" style="margin-top:14px;color:var(--amber)">%s</div>' % esc(NOTE % payload.get('generated', ''))
    doc = once(doc, '<div class="kpi" id="kpi"></div>', '<div class="kpi" id="kpi"></div>\n    ' + note, "KPI 容器")
    info = {"records": len(recs), "generated": payload.get('generated'), "payload_chars_src": len(raw),
            "payload_chars_slim": len(pj)}
    return doc, rel, data, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src")
    ap.add_argument("--max-chars", type=int, default=200000)
    a = ap.parse_args()
    brain = artifact_fragment.brain_root()
    src = os.path.expanduser(a.src) if a.src else os.path.join(os.path.dirname(os.path.dirname(brain)), DEFAULT_SRC)
    if not os.path.isfile(src):
        die("原件不存在：%s" % src)
    raw = open(src, "rb").read()
    doc, rel, data, info = slim(raw.decode("utf-8"))
    try:
        frag = artifact_fragment.build(doc, a.max_chars)
    except SystemExit as e:
        die("build() 拒绝：%s" % e)
    if frag.count(rel) != 1:
        die("片段里背景图引用应恰好 1 处，实际 %d 处" % frag.count(rel))
    if "data:image" in frag and any(len(x.group(0)) >= BIG_URI_CHARS for x in URI.finditer(frag)):
        die("片段里仍有大图")
    out = os.path.join(brain, ".tmp", "artifact-publish", BOARD_ID)
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    ap_ = os.path.join(out, rel)
    if not os.path.exists(ap_):
        open(ap_, "wb").write(data)
    open(os.path.join(out, "artifact.html"), "w", encoding="utf-8").write(frag)
    man = {"id": BOARD_ID, "source": src, "source_sha256": hashlib.sha256(raw).hexdigest(),
           "artifact_sha256": hashlib.sha256(frag.encode("utf-8")).hexdigest(), "artifact_chars": len(frag),
           "assets": {rel: hashlib.sha256(data).hexdigest()}, "assets_bytes": {rel: len(data)}, **info}
    open(os.path.join(out, "manifest.json"), "w", encoding="utf-8").write(json.dumps(man, ensure_ascii=False, indent=1) + "\n")
    print("split ok · %s · artifact %d chars sha %s · records %d · payload %d→%d chars · asset %s · source sha %s" % (
        BOARD_ID, len(frag), man["artifact_sha256"][:8], info["records"], info["payload_chars_src"],
        info["payload_chars_slim"], rel, man["source_sha256"][:8]))


if __name__ == "__main__":
    main()
