#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_experience_index.py 的回归测试（含负向）。只在临时夹具里跑，不碰真实 brain。
用法: python3 test_check_experience_index.py
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHK = os.environ.get("CHK") or os.path.join(HERE, "check_experience_index.py")   # CHK=<变异体> 可做负向验证
GEN = os.path.join(HERE, "build_experience_index.py")
G = "Claude/brain/司南/GOTCHAS.md"
IDX = "Claude/brain/permanent/经验索引.md"
ENTRY = "\n## [ERR-20990101-00{n}] 夹具条目 {n}\n**状态**: 🔄 待修复\n**来源**: 夹具\n"


def write(root, rel, text, mode="w"):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, mode, encoding="utf-8") as f:
        f.write(text)


TMPD = tempfile.mkdtemp(prefix="idxtest_tmp.")   # 检查器的预跑目录都落这里，便于断言不残留

# 假生成器：每次写出的条目行都不同，用来走「重建后仍不一致」路径；ONLY_IDX=1 时只写经验索引、不写对侧索引
FAKE_GEN = """import os, sys, time
out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(os.environ['DOCS_DIR'], 'Claude/brain/permanent')
open(os.path.join(out, '经验索引.md'), 'w', encoding='utf-8').write('- `X-%d` 变动\\n' % time.time_ns())
if not os.environ.get('ONLY_IDX'):
    open(os.path.join(out, '_exchange_index.md'), 'w', encoding='utf-8').write('固定\\n')
"""


def run(docs, *a, script=CHK, env=None):
    return subprocess.run([sys.executable, "-I", "-B", script, *a],
                          env={**os.environ, "DOCS_DIR": docs, "TMPDIR": TMPD, **(env or {})},
                          capture_output=True, text=True)


def main():
    fails = []

    def check(name, ok, out=""):
        print(("PASS " if ok else "FAIL ") + name)
        if not ok:
            fails.append(name)
            print("     " + out[-300:].replace("\n", "\n     "))

    with tempfile.TemporaryDirectory() as docs:
        write(docs, G, "# 司南 · GOTCHAS\n" + ENTRY.format(n=1))
        write(docs, "Claude/brain/permanent/通用教训.md", "# 通用教训\n")
        write(docs, "Claude/brain/permanent/经验库.md", "# 经验库\n")

        r = run(docs)
        check("正式索引不存在 → 退 1", r.returncode == 1 and "不存在" in r.stdout, r.stdout + r.stderr)
        run(docs, script=GEN)
        r = run(docs)
        check("刚生成 → 退 0", r.returncode == 0, r.stdout + r.stderr)

        # 新登记，且把来源文件修改时间拨回很早以前：闸不能依赖 mtime
        write(docs, G, ENTRY.format(n=2), mode="a")
        os.utime(os.path.join(docs, G), (0, 0))
        r = run(docs)
        check("新登记（mtime 拨旧）→ 退 1 且列出新编号",
              r.returncode == 1 and "ERR-20990101-002" in r.stdout, r.stdout + r.stderr)
        before = open(os.path.join(docs, IDX), encoding="utf-8").read()
        check("只检查不写正式索引", "ERR-20990101-002" not in before)

        r = run(docs, "--fix")
        check("--fix → 重建后退 0", r.returncode == 0 and "已正式重建" in r.stdout, r.stdout + r.stderr)
        check("--fix 后索引含新编号", "ERR-20990101-002" in open(os.path.join(docs, IDX), encoding="utf-8").read())
        check("--fix 后复查退 0", run(docs).returncode == 0)

        # 改状态（同日、编号不变）
        p = os.path.join(docs, G)
        t = open(p, encoding="utf-8").read().replace("**状态**: 🔄 待修复\n**来源**: 夹具\n", "**状态**: ✅ 已修复\n**来源**: 夹具\n", 1)
        write(docs, G, t)
        check("改状态 → 退 1", run(docs).returncode == 1)
        run(docs, script=GEN)

        # 手改索引行
        i = open(os.path.join(docs, IDX), encoding="utf-8").read()
        write(docs, IDX, i.replace("夹具条目 2", "夹具条目 2（手改）", 1))
        r = run(docs)
        check("手改索引行 → 退 1", r.returncode == 1, r.stdout + r.stderr)

        # 只改生成时间行不算过期
        run(docs, script=GEN)
        i = open(os.path.join(docs, IDX), encoding="utf-8").read().splitlines()
        i = ["> 生成：2000-01-01 00:00 · 夹具" if l.startswith("> 生成：") else l for l in i]
        write(docs, IDX, "\n".join(i) + "\n")
        check("只差生成时间 → 退 0", run(docs).returncode == 0)

        check("未知参数 → 退 2", run(docs, "--fx").returncode == 2)

        # 只改对侧索引的一行（非时间行）
        run(docs, script=GEN)
        X = "Claude/brain/permanent/_exchange_index.md"
        x = open(os.path.join(docs, X), encoding="utf-8").read()
        write(docs, X, x.replace("## 摘要", "## 摘要（手改）", 1))
        check("只改对侧索引 → 退 1", run(docs).returncode == 1)

        # 调换两条条目行的顺序（集合不变）
        run(docs, script=GEN)
        lines = open(os.path.join(docs, IDX), encoding="utf-8").read().splitlines()
        ks = [k for k, l in enumerate(lines) if l.startswith("- `ERR-2099")]
        check("夹具有两条条目可调换", len(ks) == 2)
        if len(ks) == 2:
            lines[ks[0]], lines[ks[1]] = lines[ks[1]], lines[ks[0]]
            write(docs, IDX, "\n".join(lines) + "\n")
            check("调换条目顺序 → 退 1", run(docs).returncode == 1)

        # 改非条目行（总览表头）
        run(docs, script=GEN)
        i = open(os.path.join(docs, IDX), encoding="utf-8").read()
        write(docs, IDX, i.replace("## 总览", "## 总览（手改）", 1))
        check("改非条目行 → 退 1", run(docs).returncode == 1)

        # 改头部「>」说明行（非时间行）：忽略规则只能放过「> 生成：」
        run(docs, script=GEN)
        hl = open(os.path.join(docs, IDX), encoding="utf-8").read().splitlines()
        k = next((j for j, l in enumerate(hl) if l.startswith("> ") and not l.startswith("> 生成：")), None)
        check("夹具索引有非时间的「>」行", k is not None)
        if k is not None:
            hl[k] = hl[k] + "（手改）"
            write(docs, IDX, "\n".join(hl) + "\n")
            check("改头部说明行 → 退 1", run(docs).returncode == 1)

        # 「重建后仍不一致」路径：假生成器每次输出不同
        fg = os.path.join(docs, "fake_gen.py")
        write(docs, "fake_gen.py", FAKE_GEN)
        r = run(docs, "--fix", env={"GEN": fg})
        check("重建后仍不一致 → 退 1 并说明", r.returncode == 1 and "重建后仍不一致" in r.stdout, r.stdout + r.stderr)

        # 生成器预跑缺对侧索引 → 退 2（不得混进退 1）
        r = run(docs, env={"GEN": fg, "ONLY_IDX": "1"})
        check("预跑缺产物 → 退 2", r.returncode == 2 and "检查出错" in r.stdout, r.stdout + r.stderr)

    left = [n for n in os.listdir(TMPD) if n.startswith("idxcheck.")]
    check("预跑目录不残留", not left, str(left))
    shutil.rmtree(TMPD, ignore_errors=True)   # 断言之后再清，变异体留下的也一并清掉

    print(f"\n{'全部通过' if not fails else f'失败 {len(fails)} 项'}")
    sys.exit(1 if fails else 0)


main()
