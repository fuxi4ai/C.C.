#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_experience_index.py 的 PEC 副本↔真源编号对账 负向测试（2026-12-05 · G-37 P3 · Doctor 批「加对账检查即可」）。
只在临时目录里造夹具并运行生成器，不碰真实 brain。
用法:
  python3 test_build_experience_index_pec_parity.py
  GEN=<旧版生成器路径> python3 test_build_experience_index_pec_parity.py   # 负向验证：旧版应失败
"""
import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.environ.get("GEN") or os.path.join(HERE, "build_experience_index.py")

COPY = ("# PEC · GOTCHAS\n\n| 编号 | 名称 | 类别 | 一句话本质 |\n|------|------|------|-----------|\n"
        "| G-01 | 甲 | 概念 | 本质句 |\n\n<!-- 在下方追加 G-15+ 索引行 -->\n\n"
        "| 编号 | 名称 | 类别 | 状态 |\n|------|------|------|------|\n"
        "| G-02 | 乙 | 方法论 | 🔄 待修复（2026-12-01） |\n"
        "| G-03 | 丙 | 工程 | ✅ 已修复（2026-12-03）（原：⚠ 已知风险） |\n")
CANON = ("# PEC GOTCHAS\n\n## 一、概念层\n\n### G-01：甲\n正文\n\n"
         "## 二、乙（G-02 · 2026-12-01）\n### G-02：乙\n\n## G-03 · 丙\n正文\n")
NEW_G = "\n## 四、新坑（G-04 · 2026-12-05）\n### G-04：新坑\n正文\n"


def write(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def run(docs, args=()):
    r = subprocess.run([sys.executable, "-I", "-B", GEN, *args], env={**os.environ, "DOCS_DIR": docs},
                       capture_output=True, text=True)
    idx_p = os.path.join(docs, "Claude/brain/permanent/经验索引.md")
    idx = open(idx_p, encoding="utf-8").read() if os.path.exists(idx_p) else ""
    return r, idx


def main():
    fails = []

    def check(name, ok):
        print(("PASS " if ok else "FAIL ") + name)
        if not ok:
            fails.append(name)

    with tempfile.TemporaryDirectory() as docs:
        os.makedirs(os.path.join(docs, "Claude/brain/permanent"))
        write(docs, "Claude/brain/PEC/GOTCHAS.md", COPY)
        write(docs, "Claude/Projects/PEC/GOTCHAS.md", CANON)

        r, idx = run(docs)
        check("对齐：退出码 0", r.returncode == 0)
        check("对齐：索引头无 ⛔ 对账行", "PEC 副本与真源编号不一致" not in idx)
        check("状态列：G-02 判 🔄", "- `G-02` · 教训 · — · 🔄 ·" in idx)
        check("状态列：G-03 判 ✅（切掉「原：」旧状态）", "- `G-03` · 教训 · — · ✅ ·" in idx)
        check("无状态列的表照旧：G-01 判 —", "- `G-01` · 教训 · — · — ·" in idx)

        # 负向：真源多一个 G 号而副本不动 ⇒ 必须红
        write(docs, "Claude/Projects/PEC/GOTCHAS.md", CANON + NEW_G)
        r, idx = run(docs)
        check("真源多 G-04、副本不动：退出码非 0", r.returncode != 0)
        check("真源多 G-04：索引头 ⛔ 行点名 G-04", "> ⛔ PEC 副本与真源编号不一致：真源有、副本缺 G-04" in idx)
        check("真源多 G-04：stderr 点名 G-04", "G-04" in r.stderr)
        check("报红仍照写产物", "- `G-02`" in idx)

        # 被 import 时不因报红退出（gotchas_baseline 走 import）
        ri = subprocess.run([sys.executable, "-I", "-B", "-c",
                             "import sys; sys.argv=['x']; sys.path.insert(0, %r); "
                             "import build_experience_index as b; print('ERRS', len(b.PARITY_ERRORS))" % os.path.dirname(GEN)],
                            env={**os.environ, "DOCS_DIR": docs}, capture_output=True, text=True)
        check("被 import 时不退出、PARITY_ERRORS 可读", ri.returncode == 0 and "ERRS 1" in ri.stdout)

        # 负向：副本多出真源没有的号 ⇒ 红
        write(docs, "Claude/Projects/PEC/GOTCHAS.md", CANON)
        write(docs, "Claude/brain/PEC/GOTCHAS.md", COPY + "| G-09 | 幽灵 | 方法论 | 候选 |\n")
        r, idx = run(docs)
        check("副本多 G-09：退出码非 0 且点名", r.returncode != 0 and "副本有、真源无 G-09" in idx)

        # 负向：真源缺失 ⇒ 红
        os.remove(os.path.join(docs, "Claude/Projects/PEC/GOTCHAS.md"))
        r, idx = run(docs)
        check("真源缺失：退出码非 0", r.returncode != 0 and "真源 Projects/PEC/GOTCHAS.md 缺失" in idx)

    print(f"\n{'全部通过' if not fails else f'{len(fails)} 项失败'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
