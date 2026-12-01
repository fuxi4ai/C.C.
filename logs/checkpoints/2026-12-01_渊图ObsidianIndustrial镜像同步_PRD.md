---
title: PRD · 渊图 Obsidian Industrial 镜像同步
tags: [prd, acceptance, 渊图]
created: 2026-12-01 05:50
updated: 2026-12-01 06:40
status: delivered
task_authorization:
  state: verified
  source_type: 会话裁定
  source_ref: 2026-12-01 Code 标签会话（/resume 起手场）
  quote: "立 PRD 后实施"
  scope: 按方案 v0.2 实施——新增同步脚本与测试、fuxi 端辅助脚本、修改 scripts/rename_to_meeting_date.py、订正渊图 CLAUDE.md 等文档；建仓传输与真机实跑由 Doctor 终端执行。不含 commit/push、不含新增调度、不含删除或归档任何 raw 文件。
roles:
  implementers: ["C.C.（本场 Code 标签主会话）"]
  independent_reviewers: []
acceptance_authority:
  authority: Doctor
  designation_source_ref:
  designation_quote:
  designated_at:
open_decisions:
  - item: fuxi 端真机实跑（建仓、同步、PowerShell 辅助脚本）只能在 Doctor 终端做，本机沙箱连不上局域网也没有 PowerShell
    blocking: false
    blocks_requirement_ids: [R1, N3]
    decision_owner: Doctor
    status: resolved
    resolution_source: Doctor 终端 2026-12-01 06:08 建仓实跑通过；stage 与 rename 未真机运行一事随「PRD过」接受，后续验证挂 TODO
    resolved_at: 2026-12-01 06:40
type: prd
project: 渊图
template_version: v1.2
---

# PRD · 渊图 Obsidian Industrial 镜像同步

## §一 · 任务目标

帕米尔研究已迁到 fuxi-station（macOS 28 不再支持 Intel 应用），复制纪要这一步只能在 fuxi 上做。Doctor 裁：两边各维护一个相同的 Obsidian Industrial；fuxi 一侧是采集区、是真源，Mac 一侧退为镜像备份，入库流程与各班仍读本机镜像；两边都不改名。本任务把这套镜像关系做成可核验的工具与流程。

方案全文：`Database/行业研究/提案/帕米尔采集端迁fuxi与raw单向同步方案_2026-12-01.md`（v0.2）。

**Doctor 原始指令**（逐字引用，2026-12-01）：
> "帮我分析，将本机的Obsidian Industrial（渊图raw的Obsidian仓库）迁移到fuxi-station，然后本机的渊图raw读取fuxi-station上的文件如何？"
> "可以接受两边维护两个相同的Obsidian Industrial 底层逻辑上，Mac退为fuxi采集区的"镜像备份"，班从备份读取"
> "不需要改名字"
> "全按推荐"
> "订正。Notion已经在这个流程中退役了。"
> "E盘根目录，新建Financial/Yuantu/Obsidian Industrial"
> "立 PRD 后实施"

**任务规模估算**：
- 预计涉及文件数：新增 4（同步脚本、fuxi 端 ps1、测试、本 PRD）；修改 4–6（改名脚本、渊图 CLAUDE.md、README、brain 渊图系统概览与决策记录、渊图 GOTCHAS 视情况）
- 预计耗时：本场内完成代码与文档；真机实跑取决于 Doctor 终端
- 涉及项目：渊图

---

## §二 · 交付标准（验收主体＝功能/需求）

> 验收方法里的「模拟远端测试」指 `tests/test_sync_obsidian_industrial.py`，用本机临时目录扮演 fuxi，走与真机相同的决策代码；「真机回执」指 Doctor 终端实跑后 `logs/` 下的回执文件。

### A. 功能需求

- [✓] **R1** · 建仓后，fuxi 的 `E:\Financial\Yuantu\Obsidian Industrial` 与本机 `raw/Obsidian Industrial/` 的受管文件一一对应，逐件 SHA-256 相同。
  - 验收方法：真机回执——`status` 报「一致」件数等于本机受管文件数，新稿、fuxi 改动、fuxi 已删、本机漂移、本机独有均为 0。
  - 证据栏：真机回执（Doctor 终端 2026-12-01 06:08 实跑，输出贴回会话）：`push --apply` 报 IMPORTED 705；`init --apply` 报本机受管 705、fuxi 705、一致 705，基线已写 705 件；随后 `status` 只有「一致：705」。C.C. 回读：`logs/oi_sync_push_2026-12-01_060830.json`（sha256 2a36ff68…）result 为 IMPORTED 705；`logs/oi_sync_init_2026-12-01_060831.json`（sha256 c22006ac…）counts 仅 same=705、其余 0；基线 `raw/_sync_state/obsidian_industrial.json` 705 件，与本机现扫逐件哈希一致。限项：fuxi 端哈希由 oi_sync.ps1 的 manifest 动作算出，C.C. 未另行登录 fuxi 目视。
- [✓] **R2** · fuxi 新增的稿件：演练模式列出且本机无变化；带 `--apply` 后落位到本机镜像；再跑一次报 0 篇新稿。
  - 验收方法：模拟远端测试（3 篇新稿用例）＋ 真机回执。
  - 证据栏：tests/test_sync_obsidian_industrial.py::test_r2_new_files 通过（实跑 2026-12-01 06:05，33/33）。真机回执待补。
- [✓] **R3** · fuxi 上改动的旧稿：本机镜像更新为 fuxi 版本；该篇若在 `index.json` 已标入库，输出与回执里出现「已入库篇目内容变更」告警并列出文件名。
  - 验收方法：模拟远端测试（已入库与未入库各一用例）。
  - 证据栏：test_r3_remote_changed_warns_when_processed、test_r3_remote_changed_unprocessed_no_warning 通过（实跑）。
- [✓] **R4** · 本机镜像被改动（相对上次同步的基线）时，同步以非零退出码停下并列出文件，不覆盖本机文件，也不落位同批其他文件。
  - 验收方法：模拟远端测试——改动一篇后跑 `--apply`，断言退出码、本机文件字节未变、同批新稿未落位。
  - 证据栏：test_r4_local_drift_stops_batch、test_r4_local_deleted_is_drift、test_conflict_stops_batch 通过（实跑）。
- [✓] **R5** · fuxi 上删除的文件：本机保留，回执列出。
  - 验收方法：模拟远端测试。
  - 证据栏：test_r5_remote_deleted_keeps_local 通过；审查指出的大小写边界例外已修，test_case_only_rename_with_new_content_is_conflict 通过（实跑）。
- [✓] **R6** · fuxi 连不上时，脚本报错并以非零退出码退出，本机镜像与基线无任何变化。
  - 验收方法：模拟远端测试（远端调用抛连接错误）——比对运行前后镜像目录与基线文件的哈希。
  - 证据栏：test_r6_remote_down_changes_nothing（清单阶段）、test_fetch_failure_writes_nothing_to_mirror（取件阶段）通过（实跑）。取件阶段失败时镜像不变，但基线文件的更新时间与回执会写入。
- [✓] **R7** · fuxi 上的改名（一处消失、另一处出现且内容哈希相同）被识别为「疑似改名」：不落位新名文件，回执列出新旧名对。
  - 验收方法：模拟远端测试——断言新名文件未出现在本机、回执含该名对。
  - 证据栏：test_r7_rename_suspect_held 通过（实跑）。
- [✓] **R8** · 本机独有的新文件可经上行子命令送到 fuxi；fuxi 已有同名文件时，内容相同则跳过，内容不同则拒绝且不覆盖。
  - 验收方法：模拟远端测试（新文件、同名同文、同名异文三用例）。
  - 证据栏：test_r8_push_new_file、test_r8_push_same_content_skipped、test_r8_push_never_overwrites 通过（实跑）。fuxi 端「不覆盖」由 oi_sync.ps1 import 保证，仅静态审过。
- [✓] **R9** · `scripts/rename_to_meeting_date.py --apply` 先在 fuxi 执行改名；fuxi 改名失败或连不上时，本机五个数据面（raw 文件、`index.json`、图谱、价格层、wiki）全部不动。
  - 验收方法：模拟远端测试——注入 fuxi 改名失败，比对五面运行前后哈希；成功路径下两边文件名一致且基线已更新。
  - 证据栏：test_r9_rename_fuxi_failure_leaves_five_faces_untouched、test_r9_rename_success_keeps_both_sides_in_step、test_r9_rename_dry_run_does_not_touch_fuxi、test_r9_rename_rerun_after_fuxi_already_renamed 通过（实跑）。已知窗口：fuxi 改成后本机五面中途失败须手工恢复（GOTCHAS NOTE-20261201-002）。
- [✓] **R10** · 同步落位的新稿能被入库流程认作待处理：其文件名不在 `index.json` 的已入库集合里，且位于 `kg_ingest.py --batch` 扫描的目录。
  - 验收方法：模拟远端测试断言落位路径；真机同步后用一行命令列出「在镜像、不在 index 已入库集合」的文件，应包含新稿。
  - 证据栏：test_r10_landed_file_is_pending_for_ingest 通过（实跑）；审查员实读 kg_ingest.py 1740–1750 行确认只扫 Obsidian Industrial 顶层 md。真机一行命令核对待补。
- [✓] **R11** · 渊图 `CLAUDE.md` 对 Obsidian Industrial 的说明与现行流程一致：写明真源在 fuxi、本机是镜像、入库前先同步；不再把 Notion 写成现行步骤。
  - 验收方法：读 `CLAUDE.md`——涉及 MD 通道来源的各处均为新说法；`grep -n Notion` 的剩余命中只出现在标明历史的语句里。
  - 证据栏：`grep -n Notion CLAUDE.md` 仅 1 处，在「Notion 已从这条流程退役」句内（实跑）；审查员实读确认新增一节与代码一致。审查后又加了「停批后怎么办」「已知限制」两条，未再送审。

### B. 非功能需求

- [✓] **N1** · 数据完整性：每个落位文件落位后回读 SHA-256，与 fuxi 清单一致；回执逐件记录文件名与哈希。
  - 验收方法：模拟远端测试——注入一件传输损坏，断言该件不进镜像、退出码非零、回执标明。
  - 证据栏：test_n1_corrupt_transfer_not_landed、test_land_never_leaves_bad_bytes、test_landing_failure_midway_keeps_baseline_consistent 通过（实跑）。
- [✓] **N2** · 可靠性：生产校验不用 `assert`；退出码区分四种结局——0 成功，1 成功但有告警或待处理项，2 因本机漂移或冲突停批，3 出错。
  - 验收方法：`grep -n "assert " scripts/sync_obsidian_industrial.py` 无命中；模拟远端测试覆盖四种退出码。
  - 证据栏：test_n2_no_assert_in_production_script、test_unexpected_exception_exits_3、test_bad_baseline_shape_exits_3、test_usage_error_exits_3_not_2 通过；退出码 0/1/2/3 均有用例（实跑）。
- [✓] **N3** · 兼容性：fuxi 端辅助脚本只含 ASCII 字符、可在 PowerShell 5.1 运行；中文文件名只出现在 UTF-8 清单文件里，不经命令行参数与 ssh 传递，传输载荷用哈希值命名。
  - 验收方法：本机检查 ps1 无非 ASCII 字节；读代码确认 ssh/scp 命令行里没有来自文件名的参数；真机回执证明含全角冒号的中文文件名两边一致。
  - 证据栏：本机部分：test_n3_ps1_is_ascii_only 通过；ssh 命令行只带动作名、scp 远端名全为固定名（审查员实读）。真机部分（2026-12-01 06:0x Doctor 终端）：deploy、manifest、prepare、import 四个动作已在 fuxi 跑通；705 个文件名（含全角冒号 429 个、含 # 或空格 113 个、子目录件 151 个）经清单往返后两边按名逐件哈希一致。需验收方判断的点：ps1 的 stage（取新稿时才用）与 rename（改名时才用，且审查后改过）两个动作尚未在真机运行；fuxi 的 PowerShell 版本号未读。
- [✓] **N4** · 镜像不改写内容：落位字节与 fuxi 原件相同；回车换行、BOM、空文件、文件名不合规只报告，不修改。
  - 验收方法：模拟远端测试——含 CRLF 与 BOM 的稿件落位后哈希与远端相同，回执的体检栏列出该件。
  - 证据栏：test_n4_bytes_untouched_and_health_reported 通过（实跑）。
- [✓] **N5** · 各机自有目录不参与同步：`.obsidian/`、`.claude/`、`.trash/`、`.DS_Store` 不出现在清单、不被传输、不被判为漂移。
  - 验收方法：模拟远端测试。
  - 证据栏：test_n5_machine_local_dirs_ignored 通过，含 .obsidian、.claude、.trash、.DS_Store 与落位临时件（实跑）。

### C. 任务专属

（无）

### 分轨签核

- 客观轨总签：
  - covered_requirement_ids: [R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, N1, N2, N3, N4, N5]
  - authority: Doctor
  - designation_source_ref: 不适用（Doctor 本人验收）
  - signed_at: 2026-12-01 06:40 PT
  - result: 通过
  - reviewer_evidence_ref: 下方「审查员背书记录」
  - 转录说明: 各条 `[✓]` 与本总签系 Doctor 2026-12-01「PRD过」· C.C. 转录，非实施者自签。验收时 N3 为 `[~]`，其待判断点（fuxi 端 ps1 的 stage 与 rename 两个动作未在真机运行）已如实列在证据栏，Doctor 在此前提下判过；这两条路径的真机验证继续挂在 `TODO.md`「渊图 · Obsidian Industrial 镜像同步收尾」。
- 原则轨：0 条（各项裁定均已在开发前由 Doctor 拍板，见 §五）

**审查员背书记录**（2026-12-01 · 审查员＝未参与实施的 general-purpose subagent，本场由 C.C. 派出；只有背书权，未落任何勾）：
- 判定 PASS_WITH_LIMITS。验证动作：自跑 `tests/test_sync_obsidian_industrial.py`（当时 25/25）与 `tests/run_all.py`（25/25 个文件）；在 `$TMPDIR` 写一次性探测脚本复用 FakeRemote 构造十余个边界反例；静态审 `oi_sync.ps1` 与 ssh/scp 命令拼接；实读 `kg_ingest.py` 扫描段、`CLAUDE.md` 与 brain 两处条目。
- 背书范围：R2–R11、N1、N2、N4、N5 所述行为成立；R1 未核；N3 仅本机部分。
- 指出实错 3 条（2 条实跑确认、1 条静态推断），已登记 `渊图/GOTCHAS.md` NOTE-20261201-002。
- **背书不覆盖**：实施者在审查之后所做的修复（同步脚本多处、ps1 rename 段、8 个新测试、CLAUDE.md 两条补充）未经复审。

---

## §2.5 · 执行与交付清单（过程项 · 不参与功能交付关闭判定）

| task_id | 过程项 | task_status | 证据 |
|---|---|---|---|
| T1 | 同步脚本 `scripts/sync_obsidian_industrial.py` 已建 | done | 已建；审查后修过三处实错 |
| T2 | fuxi 端辅助脚本 `scripts/oi_sync.ps1` 已建 | done | 已建，纯 ASCII；本机无法运行 |
| T3 | 测试 `tests/test_sync_obsidian_industrial.py` 已建并跑通；`tests/run_all.py` 无新增失败 | done | 33/33 通过；tests/run_all.py 25/25 个文件通过（2026-12-01 06:05 实跑） |
| T4 | `scripts/rename_to_meeting_date.py` 已改 | done | 已改，原件备份在 scripts/_bak/ |
| T5 | 渊图 `CLAUDE.md`、`README.md` 已订正 | done | CLAUDE.md、README.md 已订正，CLAUDE.md 原件备份在 _bak/ |
| T6 | brain 渊图系统概览、决策记录已加条 | done | 系统概览、决策记录已加条；GOTCHAS NOTE-20261201-002 已登记 |
| T7 | 建仓与首次同步命令已贴给 Doctor 终端 | done | 见会话回复 |
| T8 | 独立审查（未参与实施的 subagent）已完成并背书 | done | 未参与实施的 subagent，PASS_WITH_LIMITS，见下方背书记录 |
| T9 | 提交命令已贴给 Doctor（渊图仓、brain 仓） | done | 2026-12-01 建仓通过后贴出，见会话回复 |

---

## §三 · 非交付项

- 不包含：网络挂载、双向同步、本机流程直接读 fuxi。
- 不包含：定时任务或任何新增调度（Doctor 裁入库前手动同步）。
- 不包含：因 fuxi 删除而删除或归档本机文件。
- 不包含：改动 `kg_ingest.py`、promote 门禁、价格层或任何入库逻辑。
- 不包含：让 N.N. 代做帕米尔的复制粘贴。
- 不包含：`raw/` 其余目录的备份安排。
- 不包含：两边目录改名。

---

## §四 · 状态

**状态变更历史**：
| 时间 | 从 → 到 | 谁 | 依据 |
|---|---|---|---|
| 2026-12-01 05:50 | draft → in_progress | C.C. | Doctor「立 PRD 后实施」；任务已授权、无阻断性歧义，立卷即实施 |
| 2026-12-01 06:40 | in_progress → delivered | Doctor（C.C. 转录） | Doctor 原话「PRD过」；16 条由总签覆盖。实施者未经 awaiting_acceptance 一步，系 Doctor 在 in_progress 时直接验收 |

---

## §五 · 变更记录

- 2026-12-01 05:50 CC：立 PRD · 16 条交付标准（R1–R11、N1–N5）· task_authorization 已记录。
- 开发前已由 Doctor 拍板、不列原则轨的裁定（2026-12-01，原话见 §一）：镜像口径；两边不改名；入库前终端手动同步；fuxi 已删的本机只列出不删；本机生成的料走上行子命令；改名先在 fuxi 执行；Notion 说法订正；fuxi 路径 `E:\Financial\Yuantu\Obsidian Industrial`。
- 2026-12-01 05:57 CC：代码、测试、文档落盘；自跑 25/25。
- 2026-12-01 06:0x 独立审查员：PASS_WITH_LIMITS，实错 3 条、改进建议若干。
- 2026-12-01 06:08 CC：三处实错已修并补 8 个用例（33/33）；R2–R11、N1、N2、N4、N5 填 `[?]`，N3 填 `[~]`，R1 留 `[ ]` 待真机。状态保持 in_progress（R1 与 N3 真机部分未做）。
- 2026-12-01 06:12 CC：Doctor 终端建仓通过（deploy → push --apply → init --apply → status），R1 填 `[?]` 并附回执；N3 保持 `[~]`，待判断点收窄为 stage 与 rename 两个动作未真机运行。状态保持 in_progress：首次真实新稿同步（走 stage）尚未发生。
- 2026-12-01 06:40 Doctor：「PRD过」——16 条全部通过（C.C. 转录逐项 ✓ 与总签）。frontmatter status → delivered，见 §四。
- 2026-12-01 08:03 CC：验收后情况变化留痕（不改交付标准与签核）——§三「不包含：让 N.N. 代做帕米尔的复制粘贴」已被 Doctor 同日的新安排取代（N.N. 按 V.V. 规程在 fuxi 收录，见渊图决策记录 2026-12-01「MD 与 PDF 入库解耦」条）；§三「不包含：改动 kg_ingest.py」仅就本 PRD 而言，同日另一项授权（MD 与 PDF 解耦）改了该文件的批量候选发现。
