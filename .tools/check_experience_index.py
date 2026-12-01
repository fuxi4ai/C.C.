#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""经验索引新鲜度闸（2026-11-30 Doctor 批「丙：读写两侧都加」· 司南 ERR-20261130-003）。

做法：用生成器 --out 把索引预跑到临时目录，与正式的两件产物逐行比较（只忽略「> 生成：」时间行）。
不看文件修改时间，也不看编号日期——换机复原会改写修改时间（G-X303），同日登记和改状态按日期也判不出；
直接与生成器输出对拍，新登记、改状态、手改索引行都能查出来。

用法:
  python3 check_experience_index.py          # 只检查：0＝新鲜，1＝过期（列出差异条目），2＝出错
  python3 check_experience_index.py --fix    # 过期就正式重建，然后再检查一遍；重建后仍不一致退 1
  DOCS_DIR=/sessions/xxx/mnt/Documents python3 check_experience_index.py   # 沙箱（与生成器同一约定）
  GEN=<生成器路径>  只供测试替换生成器，日常不设。
不带 --fix 时不写任何正式文件；预跑目录用完即删。任何未预期的异常一律退 2，不会混进「过期」的退 1。
"""
import argparse, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.environ.get("GEN") or os.path.join(HERE, "build_experience_index.py")
FILES = ("经验索引.md", "_exchange_index.md")
STAMP = re.compile(r"^> 生成：")

ap = argparse.ArgumentParser(prog="check_experience_index.py", allow_abbrev=False,
                             description="经验索引新鲜度闸：与生成器预跑结果对拍，过期退 1；--fix 过期即正式重建。")
ap.add_argument("--fix", action="store_true", help="过期就正式重建并复查")
args = ap.parse_args()

DOCS = os.environ.get("DOCS_DIR") or os.path.expanduser("~/Documents")
PERM = os.path.join(DOCS, "Claude/brain/permanent")


def run_gen(extra):
    r = subprocess.run([sys.executable, "-I", "-B", GEN, *extra], env={**os.environ, "DOCS_DIR": DOCS},
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(f"⛔ 生成器退出码 {r.returncode}：{(r.stderr or r.stdout)[-400:]}")
        sys.exit(2)


def body(path):
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return [l for l in f.read().splitlines() if not STAMP.match(l)]


def compare():
    """返回差异描述列表；空＝新鲜。"""
    tmp = tempfile.mkdtemp(prefix="idxcheck.")
    try:
        run_gen(["--out", tmp])
        diffs = []
        for name in FILES:
            want, have = body(os.path.join(tmp, name)), body(os.path.join(PERM, name))
            if want is None:
                raise RuntimeError(f"生成器预跑没有产出 {name}")
            if have is None:
                diffs.append(f"{name}：正式文件不存在")
                continue
            if want == have:
                continue
            ws, hs = set(want), set(have)
            add = [l for l in want if l not in hs and l.startswith("- `")]
            rm = [l for l in have if l not in ws and l.startswith("- `")]
            diffs.append(f"{name}：与生成器输出不一致（应有未有 {len(add)} 条 · 多出或不同 {len(rm)} 条）")
            for l in add[:8]:
                diffs.append("  + " + l[:110])
            for l in rm[:8]:
                diffs.append("  - " + l[:110])
        return diffs
    finally:
        shutil.rmtree(tmp, ignore_errors=True)



def main():
    d = compare()
    if not d:
        print("经验索引新鲜：与生成器输出一致")
        return 0
    print("⚠ 经验索引过期：")
    print("\n".join(d))
    if not args.fix:
        return 1
    run_gen([])
    d2 = compare()
    if d2:
        print("⛔ 重建后仍不一致（可能有并发会话正在改来源）：")
        print("\n".join(d2))
        return 1
    print("✅ 已正式重建经验索引与对侧索引，复查一致（这两个文件需随本场一起提交）")
    return 0


try:
    sys.exit(main())
except SystemExit:
    raise
except Exception as e:  # 未预期的异常统一退 2，避免被读成「过期」
    print(f"⛔ 检查出错：{type(e).__name__}: {e}")
    sys.exit(2)
