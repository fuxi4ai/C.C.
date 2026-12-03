#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""artifact_fragment.brain_root() 的 BRAIN_ROOT 守卫测试（2026-12-03 立 · 风险日报 GOTCHAS ERR-20261116-012 ③）。

只在子进程里 import 同目录的 artifact_fragment 调 brain_root()，不跑任何拆分器，不写任何文件（除系统临时目录里的空目录）。
- BRAIN_ROOT 已设但不合格（缺 .tools / 不存在 / 空串 / 指向文件）→ exit≠0，报错点名 BRAIN_ROOT，且不打印任何路径；
- BRAIN_ROOT 指向带 .tools 的目录 → 原样返回该目录；
- BRAIN_ROOT 未设 → 行为不变：返回一个带 .tools 的候选目录。
用法：python3 test_artifact_fragment_brain_root.py     全过 exit 0，否则 exit 1
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = "import sys; sys.path.insert(0, %r); import artifact_fragment as a; print('ROOT=' + a.brain_root())" % HERE
fails = []


def probe(env_value):
    env = dict(os.environ)
    env.pop("BRAIN_ROOT", None)
    if env_value is not None:
        env["BRAIN_ROOT"] = env_value
    return subprocess.run([sys.executable, "-B", "-c", PROBE], env=env, capture_output=True, text=True)


def check(name, ok, r):
    tail = (r.stderr or r.stdout).strip().splitlines()
    print("%s %-30s exit=%d  %s" % ("PASS" if ok else "FAIL", name, r.returncode, tail[-1][:100] if tail else ""))
    if not ok:
        fails.append(name)


def bad(name, value):
    r = probe(value)
    check(name, r.returncode != 0 and "ROOT=" not in r.stdout and "BRAIN_ROOT" in r.stderr, r)


tmp = tempfile.mkdtemp(prefix="brainroot_")
try:
    no_tools = os.path.join(tmp, "fake_no_tools")
    os.makedirs(os.path.join(no_tools, ".tmp", "artifact-publish"))  # 复刻 11-16 / 11-26 两次事故的假 brain：有 .tmp、没 .tools
    bad("BRAIN_ROOT 缺 .tools", no_tools)
    bad("BRAIN_ROOT 不存在", os.path.join(tmp, "nope"))
    bad("BRAIN_ROOT 空串", "")
    f = os.path.join(tmp, "a_file")
    open(f, "w").close()
    bad("BRAIN_ROOT 指向文件", f)
    tools_is_file = os.path.join(tmp, "fake_tools_file")
    os.makedirs(tools_is_file)
    open(os.path.join(tools_is_file, ".tools"), "w").close()
    bad("BRAIN_ROOT 的 .tools 是文件", tools_is_file)

    good = os.path.join(tmp, "fake_ok")
    os.makedirs(os.path.join(good, ".tools"))
    r = probe(good)
    check("BRAIN_ROOT 合格", r.returncode == 0 and r.stdout.strip() == "ROOT=" + good, r)

    r = probe(None)
    out = r.stdout.strip()
    check("BRAIN_ROOT 未设（行为不变）", r.returncode == 0 and out.startswith("ROOT=")
          and os.path.isdir(os.path.join(out[5:], ".tools")) and not out[5:].startswith(tmp), r)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print("—— %d 项失败" % len(fails) if fails else "—— 全部通过")
sys.exit(1 if fails else 0)
