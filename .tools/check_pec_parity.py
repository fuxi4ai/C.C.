#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PEC 判据/方法论 · 同版校验 · **v3**（只读 · 提示器级）

**v3（2026-12-03 · 承 Doctor 批 GAI Q30 · `GOTCHAS.md` `G-35` 追记）· 挂到 2026-10-07 判据更新后的新结构**
------------------------------------------------------------------------------------------------
2026-10-07 判据更新（PEC 提交 a5b8d02）改写系统件时删掉了声明指纹，并在 `系统 §二／§四` 写明：
「现行入口版本以本件 `criteria_version` 为准，取材子规范须同版；执行件与汇总件使用指针。
旧起手包指纹校验属于已退役的条文复述链」。本脚本自那时起每跑必红（找不到声明）、无人发现。
v3 据新结构改校验面：
  · **同版对改为 `系统` ↔ `候选面.md`（取材子规范）**；起手包（KIT）已退役、**移出校验面**（不再读它）。
  · 新增**版本一致**：两件 frontmatter `criteria_version` 必须存在且相等。
  · 被校块：`系统` §二 2.0 ／ §四 ／ §七 7.1（同 v2）＋ `候选面.md` 正文（frontmatter 之后全文）。
  · 声明指纹仍只在 `系统` 一处（§二 头「版本消费」注之后），在被校块之外。
  · `--self-test` 增攻击：删声明（即 10-07 的真实失效形态）／版本不一致 ／ 候选面抹关键串 ／ 改块不改声明。
以下 v2 说明中凡提「起手包」者，系 v2 时点记录，v3 起不适用；能力边界（不保证位置／不保证逐字同版／只做正向检查／不是闸）照旧成立。

（v2 原标题：PEC 判据/方法论 · 「规范落点 ↔ 现行执行件」同版校验 · v2）

为什么存在
----------
2026-09-29 批内**三次**出现「改了规范落点、没改执行件」：
  ① 差额口径三处不同版 ② 钟摆型订正未追到下游转述件 ③ 「每处引录另附一句「为何支撑」」进了 `系统 §四 4.5`、没进 `起手包 §三`
⇒ 该纪律此前只有一句要求、没有机械动作（同族 `G-X200`）。台账见 `Projects/PEC/GOTCHAS.md` **`G-35`**。

它保证什么 / 不保证什么（**2026-09-29 v2 重写 · 采纳对抗复验的结论**）
--------------------------------------------------------------------
**能保证**（前提：配置未被改动）
· 〔v2 原文 · v3 不适用：v3 只有 1 组同版对（系统 ↔ 候选面），见上 v3 节〕三组同版对的**关键串在整件层面同时存在**；某串从任一件**整体消失** ⇒ 红并点名。
· **声明指纹与实算指纹一致**（v2 新增回读）：件改了而文档里的指纹没改 ⇒ 红。
· 脚本**不改**被审件（`--self-test` 内含 sha256 前后断言）。

**⚠ 不能保证（v1 曾过度声称，v2 如实降级）**
· **不保证位置**：关键串可藏在**订正留痕／代码围栏／废止声明／无关小节**里而在册 ⇒ 判据是**全文子串**、无块作用域。
  ⇒ **纪律：加订正留痕时，不要把关键串逐字抄进留痕**（抄了就等于给它留后门）。本机制自身即因此被击穿过一次。
· **不保证逐字同版**：两侧体例本就不同（`系统` 用表格、`起手包` 用引述）；**同义改写会假红**，漏改措辞也会漏判。
· **指纹是「声明值 vs 实算值」的一致性检查，不是件的全量摘要**：它只覆盖**被校块**，别拿它当「文件没被改」的凭证。
· 〔v2 原文 · v3 不适用：v3 起声明指纹只在系统件 §二 头一处、且在被校块之外，本条所说「后两处在块内、改了不被发现」的情形已不存在；保留作 v2 时点记录 · 2026-12-05 G-37 剩余项对账补标〕**⚠ 三处声明只有第一处被回读**（2026-09-29 由未参与实施的独立审核者实核报出）：`FP_RE.search` 只取**首个**匹配，而三处声明里的**后两处**（`系统` §四 头 · `起手包` §三 头）**都在被哈希块内**、已被 `_norm_fp` 归一化 ⇒ **单独改这两处不会被发现**。⇒ 改指纹时**三处必须一起改**，别指望脚本替你抓。
· **只做正向检查**：它抓「**该有的没有**」（关键串缺席／指纹失配），**抓不住「不该有的还在」**——某事实的状态改了、旧状态的反向陈述（同义写法）还散在别处，本脚本**一律不报**（2026-09-29 `G-35` 追记的形态二即此）。
· **它不是闸**：绿 ＝「这些关键串找得到 ＋ 声明指纹对得上」，仅此而已。

用法
----
    python3 ~/Documents/Claude/brain/.tools/check_pec_parity.py               # 校验
    python3 ~/Documents/Claude/brain/.tools/check_pec_parity.py --print       # 只打印实算指纹（不改退出码语义）
    python3 ~/Documents/Claude/brain/.tools/check_pec_parity.py --self-test   # 负向自检

退出码：0 ＝ 全过 · 1 ＝ 有缺口/指纹失配 · 2 ＝ 配置或路径错误
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile

D = "Documents/Claude/"
HOST = "/Users/lunarabbit/" + D

SYS = "Projects/PEC/文明基因/判据/文明基因系统.md"
CAND = "Projects/PEC/文明基因/判据/候选面.md"
# ⚠ v3（2026-12-03）：KIT（起手包）已按 2026-10-07 系统件明文退役，**不再进入任何 PAIRS／BLOCKS／CONDITIONAL**；
#   常量保留仅作历史对照，脚本不读它。
# ⚠ 2026-10-01 订正：路径原为 `brain/logs/checkpoints/…`——**日志月折后（meditation 折进 `logs/YYYY-MM/`）该路径失效**，
#   本脚本自 2026-09-30 前后起**静默 exit 1**，「改一边必改另一边」的机械动作**实际已断**。
#   由第七轮独立复验者实跑逮出（判据侧系统↔起手包漂移即因此长期无人发现）。
KIT = "brain/logs/2026-09/checkpoints/2026-09-26_D4重跑起手包.md"

# 被校块（用于指纹）：anchor → (start_pat, end_pat)
BLOCKS = {
    SYS: [("### 2.0 条文", "### 2.1 名册"), ("## §四 方法论层", "## §五 沿革层"),
          # ⚠ 2026-10-01 新增（承第九轮独立复验者 E5(a) ＋ Doctor 同日裁「纳入」）：
          #   此前 **§七 7.1 不在任何被校块内** ⇒ 本批第 1 号改动（撤「外生条件」档 —— 一条 Doctor 令）
          #   在**系统侧零机械覆盖**。直证（第九轮变异实测）：把 7.1 表体增一字，**指纹纹丝不动**；
          #   把 2.0（五）／2.0（六）／起手包 §三 表体各增一字，指纹**都变**。
          #   纳入后它与其余两块同受指纹盯：改它而不更新声明 ⇒ 红。
          ("### 7.1 入场表单", "## §八")],
    # v3：候选面正文（frontmatter 之后全文）；起手包块已随退役移除
    CAND: [("# 候选面 · 取材", "\x00<EOF>")],
}

PAIRS = [
    # v3（2026-12-03）：同版对＝系统件 ↔ 取材子规范 `候选面.md`（2026-10-07.1 起「取材子规范须同版」）。
    #   关键串取两件都写着的 `S4` 候选池两门现行口径（2026-09-26 换轴 · 2026-09-29 订正）与取材规格名。
    {
        "name": "取材子规范（系统 §二 2.1／2.2 ↔ 候选面.md）",
        "files": [SYS, CAND],
        "canaries": ["两门并列", "不要求教学主体", "两者并列", "五类材料", "三段通道", "晋升面"],
    },
]

# v3：两件 frontmatter 的 criteria_version 必须存在且相等
VERSION_FILES = [SYS, CAND]
VER_RE = re.compile(r"^criteria_version:\s*(\S+)\s*$", re.M)

# 只在被点名的件里要求出现（本体不在规范落点，不能进上面的「每件都要有」清单）
CONDITIONAL = [
    # v3（2026-12-03）：原两条 `file: KIT` 条件项（B1 四列表复述 · 2.0（五）二值表复述）随起手包退役移除；
    #   其历史见 `_bak/check_pec_parity.py.bak_2026-12-03_rehang-1007` 与 `GOTCHAS.md` `G-35` 追记。
    {"file": SYS, "canaries": ["其余情形 ⇒ 见"],
     "why": "`2.0（二）` 规则三的**现行措辞**（系统侧）"},
]

# 声明指纹的读取位置（v2 新增回读）：在系统件里声明，须与实算一致
DECLARED_IN = SYS
FP_RE = re.compile(r"(?:同版|声明)指纹\s*`([0-9a-f]{12})`")


def resolve(rel: str) -> str | None:
    c = os.path.join(HOST, rel)
    if os.path.exists(c):
        return c
    import glob
    for p in sorted(glob.glob("/sessions/*/mnt/" + D + rel)):
        if os.path.exists(p):
            return p
    return None


def _norm_fp(text: str) -> str:
    """把「同版指纹 `<12hex>`」的值替换为占位符 —— 否则**声明行自身在被哈希的块里**，
    改声明就改指纹、改指纹又要改声明，成循环。只占位**值**，行内其余文字仍参与哈希。"""
    return re.sub(r"((?:同版|声明)指纹\s*`)[0-9a-f]{12}(`)", r"\1FP\2", text)


def _blocks_of(text: str, anchors) -> str:
    out = []
    for a, b in anchors:
        i = text.find(a)
        if i < 0:
            out.append(f"<MISSING-BLOCK:{a}>")
            continue
        j = text.find(b, i + len(a))
        out.append(_norm_fp(text[i: j if j > 0 else len(text)]))
    return "\n".join(out)


def fingerprint(texts: dict) -> str:
    """**v2**：由**被校块的实际内容**求出——件改了它就变（v1 只由配置求出，与件无关）。"""
    canon = json.dumps([_blocks_of(texts[r], BLOCKS[r]) for r in sorted(BLOCKS)],
                       ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:12]


def _read(rel: str, base: str | None) -> str:
    if base is None:
        p = resolve(rel)
        if p is None:
            raise FileNotFoundError(rel)
    else:
        p = os.path.join(base, os.path.basename(rel))
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def check(base: str | None = None) -> tuple[int, list, str, list]:
    rels = sorted({r for pr in PAIRS for r in pr["files"]} | {c["file"] for c in CONDITIONAL}
                  | set(VERSION_FILES) | set(BLOCKS))
    texts, bad = {}, []
    for rel in rels:
        try:
            texts[rel] = _read(rel, base)
        except FileNotFoundError:
            bad.append(f"路径不存在（两个候选根都探过）：{rel}")
    if not texts:
        return 2, bad, "-", []

    for pr in PAIRS:
        for rel in pr["files"]:
            if rel not in texts:
                continue
            for can in pr["canaries"]:
                if can not in texts[rel]:
                    bad.append(f"[{pr['name']}] {rel} —— 缺关键串：「{can}」")
    vers = {}
    for rel in VERSION_FILES:
        if rel in texts:
            m = VER_RE.search(texts[rel])
            vers[rel] = m.group(1) if m else None
            if m is None:
                bad.append(f"[版本一致] {rel} —— frontmatter 缺 `criteria_version`")
    got = {v for v in vers.values() if v}
    if len(got) > 1:
        bad.append("[版本一致] criteria_version 不一致：" + " · ".join(f"{r}={v}" for r, v in sorted(vers.items())))
    warns = []
    for cd in CONDITIONAL:
        if cd["file"] in texts:
            for can in cd["canaries"]:
                n = texts[cd["file"]].count(can)
                if n == 0:
                    bad.append(f"[{cd['why']}] {cd['file']} —— 缺关键串：「{can}」")
                elif n > 1:
                    # ⚠ 2026-10-04 承 Doctor 裁「(c) 报黄自检」：canary 在目标件出现 >1 次
                    #   ⇒ 可能被留痕里的逐字复述留了后门（在册而不在岗）——只报黄、不改 rc。
                    warns.append(f"⚠ 报黄：canary「{can}」在 {cd['file']} 出现 {n} 次（>1 ⇒ 可能被留痕复述留了后门，在册而不在岗）")

    fp = fingerprint(texts) if len(texts) == len(rels) else "-"
    # v2 回读：声明值 vs 实算值
    if fp != "-" and DECLARED_IN in texts:
        m = FP_RE.search(texts[DECLARED_IN])
        if m is None:
            bad.append(f"未在 {DECLARED_IN} 找到声明的同版指纹（格式：`同版指纹 `<12位小写十六进制>``）")
        elif m.group(1) != fp:
            bad.append(f"**同版指纹失配**：声明 `{m.group(1)}` ≠ 实算 `{fp}` "
                       f"⇒ 件被改过而声明未更新。修法：把 `系统 §二` 头的声明改成 `{fp}` 并留痕（v3 只此一处声明）。")
    return (1 if bad else 0), bad, fp, warns


def main(argv: list) -> int:
    if "--self-test" in argv:
        rc0, bad0, fp0, _ = check()
        print(f"[自检 0] 正路径：退出码 {rc0}（应 0）· 实算指纹 {fp0}")
        if rc0 != 0:
            for b in bad0:
                print("   ", b)
            return 2
        rels = sorted({r for pr in PAIRS for r in pr["files"]} | {c["file"] for c in CONDITIONAL}
                      | set(VERSION_FILES) | set(BLOCKS))
        before = {rel: hashlib.sha256(open(resolve(rel), "rb").read()).hexdigest() for rel in rels}

        def attack(label, rel, old, new, expect_sub):
            with tempfile.TemporaryDirectory() as td:
                for r in rels:
                    shutil.copy2(resolve(r), os.path.join(td, os.path.basename(r)))
                t = os.path.join(td, os.path.basename(rel))
                txt = open(t, encoding="utf-8").read()
                if old not in txt:
                    print(f"[{label}] ✗ 攻击前提不成立：未找到「{old[:30]}」")
                    return False
                open(t, "w", encoding="utf-8").write(txt.replace(old, new, 1))
                rc, bad, _, _ = check(base=td)
                hit = rc == 1 and any(expect_sub in b for b in bad)
                print(f"[{label}] 退出码 {rc}（应 1）· 命中「{expect_sub}」={hit}")
                for b in bad:
                    print("   ", b)
                return hit

        sys_txt = open(resolve(SYS), encoding="utf-8").read()
        mdecl = FP_RE.search(sys_txt)
        ok = [
            attack("自检 1 · 候选面抹「两门并列」", CAND, "两门并列", "已抹", "两门并列"),
            attack("自检 2 · 改系统 2.0 块不改声明", SYS, "政权数 ≥2", "政权数≥2", "同版指纹失配"),
            attack("自检 3 · 候选面 criteria_version 改值", CAND, "criteria_version: ", "criteria_version: X", "criteria_version 不一致"),
            attack("自检 4 · 删声明指纹（2026-10-07 真实失效形态）", SYS,
                   mdecl.group(0) if mdecl else "<无声明>", "已删", "未在"),
            attack("自检 5 · 改候选面正文不改声明", CAND, "候选面是「取材」", "候选面是「取 材」", "同版指纹失配"),
        ]
        for rel in rels:
            if hashlib.sha256(open(resolve(rel), "rb").read()).hexdigest() != before[rel]:
                print(f"[自检 6] ✗ 原文件被改动：{rel}")
                return 2
        print("[自检 6] 原文件未被改动 ✓")
        allok = all(ok)
        print(f"[自检 7] 负向断言={'通过 ✓' if allok else '失败 ✗'}")
        return 0 if allok else 2

    rc, bad, fp, warns = check()
    if "--print" in argv:
        print(fp)
        return rc
    print(f"同版指纹（实算）{fp} · 对 {len(PAIRS)} 组 ＋ 条件项 {len(CONDITIONAL)} 组 ＋ 版本一致 {len(VERSION_FILES)} 件")
    for w in warns:
        print("   ", w)
    if rc == 0:
        print("✓ 关键串齐备 ＋ 声明指纹一致（⚠ 提示器级：位置与逐字同版均不保证，见 docstring）")
    else:
        print(f"✗ 发现 {len(bad)} 处：")
        for b in bad:
            print("   ", b)
        print("\n修法（v3）：改 `系统` 被校块或 `候选面.md` 后，两件 `criteria_version` 须同值、关键串两边都在；"
              "改完把 `系统 §二` 头的声明指纹更新为上面的实算值，重跑本脚本，并在 `GOTCHAS.md` `G-35` 留痕。")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
