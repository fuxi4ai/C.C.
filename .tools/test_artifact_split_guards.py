#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""两个看板拆分器的守卫负向测试（2026-11-12 立 · GOTCHAS 烛照九阴 ERR-20261112-001 / 风险日报 ERR-20261112-001、-003）。

在临时 BRAIN_ROOT 里跑，不碰盘上产物。每个坏输入必须 exit≠0 且不写出任何 artifact.html；好输入必须 exit 0。
用法：python3 test_artifact_split_guards.py     全过 exit 0，否则 exit 1
"""
import datetime, glob, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BRAIN = os.path.dirname(HERE)
DOCS = os.path.dirname(os.path.dirname(BRAIN))
ZZ_SRC = os.path.join(DOCS, "Claude/Projects/Financial/烛照九阴/outputs/artifact/zhuzhao-jiuyin-daily.html")
RD_SRC = os.path.join(DOCS, "Claude/Projects/Financial/风险日报/dashboard/risk-daily.html")
fails = []


def run(tool, html, want_ok, name, extra=()):
    tmp = tempfile.mkdtemp(prefix="splitguard_")
    try:
        os.makedirs(os.path.join(tmp, ".tmp", "artifact-publish"))
        os.makedirs(os.path.join(tmp, ".tools"))  # brain_root() 认「含 .tools 的目录」
        shutil.copy(os.path.join(BRAIN, ".tmp/artifact-publish/hosted-pages.json"), os.path.join(tmp, ".tmp/artifact-publish/"))
        src = os.path.join(tmp, "src.html")
        open(src, "w", encoding="utf-8").write(html)
        r = subprocess.run([sys.executable, os.path.join(HERE, tool), "--src", src, *extra], env=dict(os.environ, BRAIN_ROOT=tmp),
                           capture_output=True, text=True)
        wrote = glob.glob(os.path.join(tmp, ".tmp/artifact-publish/*/artifact.html"))
        ok = (r.returncode == 0 and wrote) if want_ok else (r.returncode != 0 and not wrote)
        print("%s %-34s exit=%d 产物=%d  %s" % ("PASS" if ok else "FAIL", name, r.returncode, len(wrote),
                                               (r.stderr or r.stdout).strip().splitlines()[-1][:90] if (r.stderr or r.stdout).strip() else ""))
        if not ok:
            fails.append(name)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def sub1(pat, rep, s, what):
    out, n = re.subn(pat, rep, s, count=1)
    if n != 1:
        sys.exit("测试夹具失效：%s 在原件里找不到，先更新本测试" % what)
    return out


zz = open(ZZ_SRC, encoding="utf-8").read()
T = "artifact_split_zhuzhao.py"
# 当期新生成把关（2026-12-03 · ERR-20261112-001 同批①）：期望日取原件自己的数据日，其余用例只测各自那道守卫
_m = re.search(r'<div class="report-meta">数据日 (\d{4}-\d{2}-\d{2}) ｜', zz)
if not _m:
    sys.exit("测试夹具失效：原件里找不到 report-meta 数据日，先更新本测试")
DD = _m.group(1)
EX = ("--expect-date", DD)
_prev = (datetime.date.fromisoformat(DD) - datetime.timedelta(days=1)).isoformat()
run(T, zz, True, "烛照·原件", EX)
run(T, zz, True, "烛照·原件（期望日写 YYYYMMDD）", ("--expect-date", DD.replace("-", "")))
run(T, sub1(r'(\.version\s*=\s*["\'])5\.6\.0(["\'])', r"\g<1>9.9.9\2", zz, "版本串"), False, "烛照·版本串改 9.9.9", EX)
i = zz.index("Apache Software Foundation")
j = zz.index(";", i + 5000)
run(T, zz[:j] + "; " + zz[j + 1:], False, "烛照·库体被改而版本不变", EX)
run(T, re.sub(r"data:image/[a-z0-9.+-]+;base64,[A-Za-z0-9+/]{50000,}={0,2}", "data:image/png;base64,AAAA", zz), False, "烛照·题图缺失", EX)
run(T, zz, False, "烛照·原件是前一期（期望日晚一天）", ("--expect-date", (datetime.date.fromisoformat(DD) + datetime.timedelta(days=1)).isoformat()))
run(T, sub1(r'<div class="report-meta">数据日 \d{4}-\d{2}-\d{2} ｜', '<div class="report-meta">｜', zz, "report-meta 数据日"), False, "烛照·数据日标记缺失", EX)
run(T, sub1(r"<title>烛照九阴日报 · \d{4}-\d{2}-\d{2}</title>", "<title>烛照九阴日报 · %s</title>" % _prev, zz, "title 数据日"), False, "烛照·title 与数据日不一致", EX)

rd = open(RD_SRC, encoding="utf-8").read()
T = "artifact_split_risk_daily.py"
run(T, rd, True, "风险日报·原件")
run(T, sub1(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">', "", rd, "主页字体 preconnect"), False, "风险日报·字体 link 少一条")
run(T, sub1(r'getElementById\(\\"lnk-desk\\"\)', r'getElementById(\\"lnk-desk2\\")', rd, "AI 页 lnk-desk"), False, "风险日报·AI 页入口改名")
# EAL 事件星空页 2026-12-02 退役：原「EAL 研究台链接改址」夹具随页消失，改测退役守卫——原件再带 EAL 标签页痕迹即 fail-closed
run(T, rd.replace("</body>", "<div id=\"pane-eal\"></div></body>", 1), False, "风险日报·EAL 退役标签页重现")

print("—— %d 项失败" % len(fails) if fails else "—— 全部通过")
sys.exit(1 if fails else 0)
