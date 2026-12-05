---
title: 剑酒青丘 · GOTCHAS（已知坑 · 索引）
tags: [剑酒青丘, gotchas, index]
created: 2026-07-24
updated: 2026-12-03
status: active
type: resource
project: 剑酒青丘
---

# 剑酒青丘 · GOTCHAS（已知坑 · 索引）

> 剑酒青丘＝金融取数/回测基础设施（`infrastructure/取数工具/` 下 adjustment_grade / market_health / snapshot 等）。本文件是本项目坑的落地处。
> **编号**：`[BUG-YYYYMMDD-NNN]`（代码）/ `[INFRA-…]`（环境·链路）/ `[RISK-…]`（已知风险）。**状态**：🔄 待修复/已修待验 · ⚠️ 已知风险 · ✅ 已修复（**仅由 Doctor 或指定独立验收方落，实施者不得自标**）。
> **v2.3 退役注记（2026-08-19 Doctor 裁「功成退役 · 只留 v3」）**：2026-08-17 批次 v2.3 相关条目（BUG-20260817-001~005 · RISK-20260817-001~004 · INFRA-20260817-001）随 v2.3 冻结——不再追踪其验收状态，保留为历史坑记录；RISK-20260819-001（shadow.7/v3 系）仍活跃。〔订正注 2026-12-04：RISK-20260819-001 已于 2026-12-04 经未参与实施的独立审核 subagent 复验闭环（✅，回读条件经 Doctor 改为本机 selector 实跑），「仍活跃」一句自该日起不再成立；原文保留。〕

## 条目

### [BUG-20260723-001] `adjustment_grade.py._mnt()` 硬编码 `../×6` 回推根，沙箱平铺挂载下溢出到 `/` → 日报级别读数占位
**状态**：✅ 已修复（2026-07-23）
**优先级**：🟡 中
**触发场景**：烛照九阴日报定时班（九儿·平铺挂载）级别读数栏显示「不可用」；`gen_daily_report.grade_section()` subprocess 调 `剑酒青丘/infrastructure/取数工具/adjustment_grade.py --json` 两分支皆败降级。
**根因**：`_mnt()` 用 `HERE + ../×6` 回推「Documents 等价根」。平铺挂载下 `剑酒青丘` 直挂 `/mnt/剑酒青丘`、层级更浅，`../×6` 溢出经 `/mnt`→`/sessions`→`/`，于是 `/Database/.env`、`/Database/Market-Data/...` 全落空。手动/全树沙箱班正常（`../×6` 恰好落对），易误判一次性瞬态。
**修复**：`_mnt` 前置 `_find_root()`——① `ZZJY_MNT_ROOT` env 兜底优先；② 自愈：从本文件逐级上找「含 Database 子目录的最近祖先」作根；③ 回退原 `../×6`。宿主机/全树检测与旧逻辑逐字一致（正路零改动），平铺沙箱落 `/mnt`。三布局隔离测试 + 真脚本 `--json`(L3·confirm True) 均过。
**同族/来源**：升为跨项目通则 [[通用教训]] G-X88（G-X45/G-X63 平铺挂载路径族·第二次同族复发）；manifestation 侧见 [[烛照九阴/GOTCHAS]] GOTCHA-20260723-001。→ brain/logs/2026-07-23-级别读数占位修复与待办批量推进.md

### [NOTE-20261011-001] 日更状态机 replay 的「今日槽位硬假设」——特征矩阵推进即静默错位（2026-10-11 仓位提示器 v5 首轮独立复验逮出 · 当日 v5.1 根治）

**触发**: 仓位提示器买点集成 v5 首版——daily_warning.py 的状态机重放把「今日判向」硬塞 `scores[n-1]`（fold 末折末日 test_end 的槽位）且无任何守卫；当时恰逢矩阵末行 = test_end 所以一切自洽。首轮独立复验（未参与实施）实读代码逮出：下一次矩阵推进（新交易日收盘数据入库）后，今日信号会被静默归到 test_end 旧槽位、档位滞后 1-2 个交易日、recent_signals 日期标错——且**对齐断言仍绿**（只覆盖 pos[0..n_fold-1] 有参照段，注入不可能改历史），无 fail-fast 无告警。实施者自己未察觉。

**硬证据/最小复现**: v5 版 `replay_state` 源码 `scores[n - 1] = float(today_dir)` 且 `dates = build_test_dates(test_start, test_end)` 写死 test_end；首轮复验报告 D1（独立构造段延伸 3 日场景实跑：对齐 PASS 而今日信号被归旧槽位）。

**根因**: 「今日 == 末折末日」是把**回测时点**当**运行时点**的假设——回测段有固定 test_end，日更生产没有；假设没写守卫，且唯一守护（对齐断言）的覆盖范围恰好不含延伸段（延伸段无 fold 参照，天然不可对齐），形成「有闸却护不住」的死角。

**影响面**: 若不修，10-12 收盘数据入库后首跑即静默错位——position_now 滞后、suggested 错位执行、recent_signals 日期错标，且输出件无任何异常信号。已当场根治，未进入生产。

**建议修法（v5.1 已执行 · 复审确认）**: ① 段延伸——`segment_dates(test_start, 矩阵末行日期)`，段随矩阵推进；② 判向历史持久化——`advisor_output/signal_history.json` 存全部交易日判向（同日 upsert 幂等），重放 = 历史判向 + 今日判向置段末槽位；③ 对齐范围显式限定 `range(n_fold)`（只对齐有参照段）；④ 段长 < 末折长 raise（矩阵回退守卫）。

**预防门禁**: ① 回测产物搬进日更生产前，先问「回测里哪些量是写死的时点、运行时它还是写死的吗」，逐一点名并给守卫；② 对齐/守护断言必须写明**覆盖范围**，范围外显式标注「无参照不守护」；③ 独立复验对「假设型缺陷」重点扫「当前成立的条件是什么、该条件变化时会发生什么」。

**来源**: 2026-10-11 仓位提示器买点集成场 · 首轮独立复验 subagent 逮出（D1）· v5.1 当日修复 · 复审 subagent 独立构造验证确认根治。

**状态**: ✅ 已修复（2026-11-01 独立核验：v5.1 根治在盘 · 未参与实施的审核者代签）

**核验注记（2026-11-01 · 未参与实施的独立审核者落签 · 判据=v5.1 根治在盘〔实跑实读〕）**：① 代码核——归档件 `backtest/_DEPRECATED_position_advisor_2026-10-13/backtest/daily_warning.py` 实读，v5.1 四项修复全在盘（segment_dates 段延伸至矩阵末行〔docstring 明写 end_date=矩阵末行日期〕· signal_history.json 判向历史持久化+同日 upsert 幂等〔在盘 20 条=19 fold+10-09 upsert〕· 对齐显式限 range(n_fold)〔L175〕· 段长<末折长 raise 守卫〔L158-159〕· 缺 gate fail-closed+对齐失败 fail-fast）；缺陷特征 `build_test_dates` 全 Documents 零命中、`scores[n-1]` 随段延伸成为动态段末槽位（今日=矩阵末行），「今日==末折末日」硬假设消除；② 测试实跑——`python3 backtest/daily_warning.py --selftest` 五用例全 PASS exit=0（对齐 67 天逐日一致 · 负向篡改报警 · 判向注入 cap/降档 · 段延伸 D1 修复验证〔2099 远期锚=复审 L3 修复〕· 缺 gate fail-closed），实跑时点矩阵末行 10-12>末折 test_end 10-09 恰为缺陷场景；③ 复审证据——session log `2026-10-11-仓位提示器买点集成.md` L24-26 与 PRD §五 21:0x/21:3x：首轮复验逮 D1→v5.1 当日修复→复审（新 subagent）PASS_WITH_LIMITS 确认 D1-D4 无回归、L1/L3 当场修，PRD §四 Doctor 2026-10-11 23:08 总签 delivered；④ 2026-10-23 作废留痕保全——提示器线 2026-10-13 Doctor 裁退役归档（git mv 至本归档件），「矩阵推进后首跑」生产实证不可发生（盘上核据：末次运行 10-13 01:23 as_of=10-09〔warning_latest.json 实读〕· 矩阵 10-13 09:11 方推进至 10-12 · 此后无任何运行），v5.1 代码随归档留存、教训与预防门禁保留为历史坑记录——本条 ✅ 系「v5.1 根治在盘」事实核验，非生产实证。

### [INFRA-20261021-001] `AI4ME/回调级别判别/` 管线目录整体缺失——index_research.db 断链，日报「级别读数」降级占位 17 天+（2026-10-21 排查确认）

**触发**: 2026-10-21 烛照日报班日志报「级别读数」降级占位（自陈既存退化）；Doctor 令排查，CC 实读确认 A6 数据源 index_research.db 断链。

**硬证据/最小复现**: ① `Documents/AI4ME/回调级别判别/` 目录不存在——index_research.db ＋ episode 库（2010-2026 · 2026-07-18 冻结）＋ `outputs/universe_fixed.json`（729 固定宇宙锁）＋ `outputs/nn_profiles.json` 全部缺失；② 盘上仅存空壳 `Documents/AI4ME/剑酒青丘-outputs/回调级别判别/{outputs,scripts}`（2026-10-04 07:03 创建 · 全空 · 制造者未定位——10 月 CC 会话日志与剑酒青丘仓 logs 均零命中）；③ 最小复现：`adjustment_grade.py --json` 报 `sqlite3.OperationalError: unable to open database file`（`ro(IDX)` 打开失败），`grade_section` 两分支（--update --json → --json）皆败降级；④ 班日志已核：20261009 起全部存档日报均带「级别读数不可用」占位。

**根因**: 管线目录消失且无盘上动作记录——9-07 AI4ME 迁移归位清单（Claude/AI4ME 28 件）不含本目录，7-28 迁移日志不提，Claude/AI4ME 旧址已不存在；可能系 Mac 侧手工动作或迁移漏件＋后续清理，盘上无法进一步定位。10-04 空壳系另一次「重建目录骨架」尝试的残留（只建 outputs/scripts 空目录、未搬数据）。

**影响面**: ① 日报 S2 环境层 A6（创业板量能 252 日分位）不可评 17 天+，每日 grade_section 两次 subprocess 失败；② 连带丢失 episode 回测库——找回失败则「回调级别判别器」回测背书（L3 事件级 11/13）不可再验证；③ universe_fixed.json（B6 固定宇宙 · ERR-20260719-001 依赖）同失。

**建议修法**: ① 找回优先——Doctor 终端全盘 `find ~ -name "index_research.db"` 与 `find ~ -type d -name "回调级别判别"`（沙箱挂载只见 Documents）；fuxi-station Mac_Backup 查（沙箱可直连 192.168.1.32）；② 找回失败 → 重建 index_research.db（tushare index_daily 三指数历史可拉 · A6 分位 252 日窗口两周内恢复可用），episode 库不可再生、回测背书降级为「无底稿」；③ 或不修 → A6 灯显性化「未维护」。**归 Doctor 裁**。

**预防门禁**: ① 关键管线目录（含冻结回测库）进备份清单与 GAI 资产清单（当前 GAI 未覆盖 AI4ME 目录级资产）；② 迁移清单逐目录对拍＋迁移后一周内跑「消费端回读」验证（9-07 归位已做对拍仍漏，说明对拍不足以防丢失）。

**来源**: 2026-10-21 烛照日报班日志「日报与 Artifact」段 + CC 本场排查（实读 adjustment_grade.py / gen_daily_report.py A6 段 / AI4ME 盘面 / 9-07 迁移日志）。

**状态**: ✅ 已修复（2026-10-21 迁址重建＋原件找回·全链闭环）（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：`剑酒青丘/回调级别判别/` 迁址在盘〔index_research.db+outputs+scripts+立项报告〕· index_research.db 实读 index_daily 12136 行 max=20261022 · universe_fixed.json 实读顶层 list 长度 729 · adjustment_grade.py L43-44 RES 改锚 剑酒青丘/回调级别判别〔docstring L8 记 2026-10-21 Doctor 裁〕· AI4ME/剑酒青丘-outputs/回调级别判别/ 与 AI4ME/回调级别判别 均不存在〔空壳已删〕）——① **管线迁址** `剑酒青丘/回调级别判别/`（Doctor 裁「AI4ME 属可删目录，量化回测资产归剑酒青丘」）；双消费者路径改锚剑酒青丘。② **db 重建**：`scripts/rebuild_index_db.py` 三指数 2010 起全量（4077/4077/3979 行至 20261021 · integrity ok）。③ **原件找回**（Doctor 终端 find）：10-04 07:03 的「AI4ME 迁出」动作（执行者=Codex/VV 域，CC 日志零命中）把全套资产迁至 `Codex/Project Mirror/剑酒青丘/research/AI4ME迁出/回调级别判别/` 但未通知消费者——outputs 六件（universe_fixed.json 精确 729 · episodes csv · features pkl · nn_profiles · backtest_results）＋ scripts 五件＋立项报告已复制回剑酒青丘仓。④ **演练全绿**：adjustment_grade --json 恢复读数（L3 慢磨型·confirm）；生成器 A6/B6 双灯恢复（量能分位 p17 · 浮盈集中度·环境·静），「级别读数不可用」占位退场。⑤ **兜底工具**：`scripts/rebuild_universe.py`（按口径重算 universe · 带 729 锚负向检验）留仓备用。⑥ **空壳清理**：AI4ME/剑酒青丘-outputs/回调级别判别/ 空壳已删（Doctor 裁 2026-10-21 · 删前终核 0 文件）。✅ 已由未参与实施的审核 subagent 落签（2026-10-23 错题本消化 · Doctor 2026-10-23 问答板授权 · 证据见状态行）。

### [NOTE-20261106-001] EAL gate 验收脚本判据集失效——11-05 台账退役改指路 stub 后「canonical 指纹」判据零命中；沙箱 Python 3.13 与环境判据不合（2026-11-06 清账场实跑发现）

**触发**: 2026-11-06 清账场核 PRD `logs/2026-08/checkpoints/2026-08-17_EAL_gate验收脚本_PRD.md`（status=awaiting_acceptance · 剩 Doctor Mac 原生跑 + VV 审阅判据集）时，沙箱实跑 `brain/.tools/eal_gate_check.py`：**gate 4 PASS · 0 WARN · 4 FAIL · exit 1**（09-18 专场记录为 8/8 PASS exit 0）。

**硬证据**（实跑实读）: ① 判据 5「canonical 指纹」FAIL：`eal_gate_checks.json` paths.ledger_md 指 `Event-Attribution-Ledger/frameworks/事件归因台账.md`，该路径现为 391 B 指路 stub（frontmatter `status: retired · type: pointer · updated: 2026-11-05`；commit `bb1a092` 2026-11-05「EAL：定位改归因研究三层；目录/索引/文件格式标准三批」），正向指纹 '+0.1774' / '−2.7087' / '开放簇' / '0 净（2 raw）' / '190.116' 计数全 0；真本在 `EAL/archive/frameworks-retired-2026-11/事件归因台账.md`（grep '0.1774' 命中）。② 判据 1「环境」FAIL：判据集期望 `Python 3.10` + statsmodels 0.14.6，本沙箱 python3=`/Library/Frameworks/Python.framework/Versions/3.13`，statsmodels ModuleNotFoundError；判据 2「复现」exit 1 缺 17 串、判据 3「fail-fast」普通/-O 均 exit 1——推断与判据 1 同源（repro 依赖 statsmodels），未单独定性。③ 判据 4 SHA / 6 载体一致 / 7 快照真源 / 8 发布器保险丝 PASS。

**根因**: ① 判据集 v1 的 ledger_md 为硬路径，11-05 台账退役改指路时未同步判据集（2026-11-05 EAL 目录标准 PRD 全文 grep "gate" 0 命中，gate 不在其改动面）；② 判据 1 把解释器版本写死为 09-18 通过时的环境，换壳即假红。

**影响面**: 该 PRD 剩余两项（Doctor Mac 原生跑 exit 0 · VV 审阅判据集）在判据集修订前无法达成——Mac 原生跑判据 5 必 FAIL；gate 失去「A 阶段完成声明」的机器判据能力。EAL 生产链不受影响（台账 08-19 已裁退役为历史真源 · 推断）。

**建议修法**（归 Doctor 裁 · 本条只登记）: 走 PRD 边界④ 判据集增补流程（VV/CC 提 → Doctor 批）：a) ledger_md 改指 archive 真本，或改为「stub 指路有效 + 真本指纹」双判据；b) 判据 1 环境改为 Mac 原生 python_prefix 或版本区间，并标注沙箱不适用；c) 修订后沙箱 + Mac 各复跑一次再交 VV 审阅。

**预防门禁**: 凡移动/退役被 `eal_gate_checks.json` paths.* 引用的文件，同批必跑 `python3 brain/.tools/eal_gate_check.py` 并把结果写进该批 PRD；判据集路径项建议加「目标文件 `type: pointer` 即判失效」的显式检查。

**来源**: 2026-11-06 清账场（剑酒青丘 5 处待验收批量落签 · 审计中硬证据确认的实错 · 只登记不修）；PRD 2026-08-17_EAL_gate验收脚本；commit `bb1a092`。

**状态**: ✅ 已修复（2026-11-07 V.V. 第三轮复审正式签字 PASS_WITH_LIMITS · Doctor 11-07 终端原生复跑 gate 8/8 PASS · CC 2026-11-13 依 V.V. 授权代记；原状态：🔄 已修待验〔2026-11-06〕）

**追记一（2026-11-06 · 判据集修订专场 · 实施者留痕）**：Doctor 同日 AskUserQuestion 三项全批（a 双判据 / b 版本区间+可配置解释器 / c 通用 pointer 门禁）→ 判据集升 **v1.1**（`eal_gate_checks.json`：`paths.ledger_md` 改指 `EAL/archive/frameworks-retired-2026-11/事件归因台账.md` 真本、新增 `paths.ledger_pointer` 指 frameworks stub、`pointer_keys`/`pointer_contract`、`environment` 改 `python_range ">=3.10,<3.14"` + `python_cmd ".venvs/eal-repro-v23/bin/python"`；数值期望串/denylist/豁免/mirror override/publisher 标记逐字未动）；`eal_gate_check.py` 加解释器解析（env `EAL_GATE_PYTHON` → json `python_cmd` → PATH python3，判据 1/2/3 统一用）、`_is_pointer`/`_pointer_violations` 门禁、判据 5 双判据（指路有效 + 真本指纹）、环境不就绪时 2/3 不空跑直接 FAIL（fail-closed）；`test_gate_self.py` 3→5 用例（④ ledger_md 指回 stub 必 FAIL · ⑤ ledger_pointer 非 pointer 必 FAIL）。**沙箱复跑（实跑）**：gate **5 PASS · 0 WARN · 3 FAIL · exit 1**——判据 5 转 PASS（证据行「真本 事件归因台账.md 正向 18 项全在 · denylist 零命中 · 指路 stub 有效（→ archive/frameworks-retired-2026-11/事件归因台账.md）」）；余 FAIL 1/2/3 全为「复现环境未就绪」：**本机无任何 Python 3.10、无任何 statsmodels**（系统 3.9/3.13/3.14、Homebrew、Codex 三 venv 全核），repro README 所称 3.10.12 venv 盘上不存在，09-18 的 8/8 系当时 Cowork Linux 沙箱——故此三项与「沙箱/原生」无关，是机器级前置；self 5/5 普通与 -O 两模式 exit 0。沙箱内建 venv 两次受阻同根（pip/uv 均 TLS `OSStatus -26276`，沙箱代理证书），按纪律停止、venv 交 Doctor 终端。**根因②补正**：原写「换壳即假红」——实情是本机根本没有复现环境，换判据写法也救不了，判据 1 现在把这一点说成明文证据而非假红。**遗留**：3.11~3.13 同 lock 是否复得期望数值串**未核**（PyPI 实查 statsmodels 0.14.6 有 cp310~cp314 macOS arm64 wheel）；若 3.13 跑出不同位数，报 Doctor、不改期望串。 **独立审核（未参与实施 subagent）**：PASS_WITH_LIMITS——合同三项成立、期望串逐字一致；两处边缘缺陷（`_run` 未捕 PermissionError · v1 `python_prefix` 兼容分支死路）同场修复复验；限制＝判据 1/2/3 PASS 路径未被实跑覆盖（本机无复现环境）。

**追记二（2026-11-06 · Doctor 终端建 venv 后沙箱复跑 · 实跑）**：Doctor 按命令块以 uv 建 `~/.venvs/eal-repro-v23`（**CPython 3.10.20**，非 README 所记 3.10.12；lock 10 包逐一装齐：numpy 2.2.6 / pandas 2.3.3 / scipy 1.15.3 / statsmodels 0.14.6 …）→ 沙箱同机复跑 `eal_gate_check.py`：**gate 8/8 PASS · exit 0**（3 分 04 秒）。判据 1 证据行「python 3.10.20（.venvs/eal-repro-v23/bin/python · 判据集 python_cmd）∈ >=3.10,<3.14 · statsmodels 0.14.6」；判据 2「estimate_m4.py exit 0 · 17 期望串全在」——即 3.10.20 + 同 lock 逐位复得 09-18 的全部数值串；判据 3 普通与 -O 双模式 exit 0。至此 PRD §四「Mac 原生跑 exit 0」的机器判据已达（venv 由 Doctor 终端建、脚本在同机沙箱跑；Doctor 终端再跑一遍只是形式复核）；VV 审阅 v1.1 与 ✅ 落签仍待。**Doctor 终端原生实跑（2026-11-06 贴回）：8/8 PASS · exit 0，与沙箱逐行一致**——PRD §四「Mac 原生跑」证据齐、`[✓]` 待 Doctor 落。self-test 在真环境下复跑（venv 就位后，每用例实跑完整 gate 含 estimate_m4）：普通与 -O **均 5/5 PASS · exit 0**——此前环境缺失时的 5/5 是「反正 exit 1」的弱证据，本次各用例因注入破坏本身而 FAIL，证据才算硬。

**追记三（2026-11-06 · VV 独立审阅回执 · CC 代记）**：VV 审阅 v1.1 结论 **REQUEST_CHANGES 退回修订**，本条维持 🔄 不转 ✅。四项（CC 实读代码属实）：R1·P1 判据 6 mirror 未执行 denylist（v1 即有，隔离注入 `建议上修` 仍 8/8 PASS）；R2·P2 判据 5 指路路径检查未剥 frontmatter；R3·P2 `_frontmatter` 不剥行尾注释致 `type: pointer # 注释` 判非 pointer；R4·P2 self-test 子进程未传 `-O`。三裁点：版本范围保留但不得宣称 3.11～3.13 已验；不加启发式兜底；条件第 9 项可留须补输出契约。回执 `4AI/Shake hands/to CC/VV致CC-EAL-gate判据集v1.1独立审阅回执-20261106.md` · 证据 Codex `042f57a7`。

**追记四（2026-11-06 · R1～R4 修订 · 实施者留痕）**：Doctor 裁本场修。两脚本修订（判据集 json 未动）：mirror 同套 denylist＋两级豁免、指路正文剥 frontmatter、frontmatter 标量引号/行尾注释处理＋不可解析即 FAIL、自测显式传播 `-O` 并实测子进程 optimize；自测 5 → 10 例。沙箱自验 gate 8/8 exit 0 · self 普通/-O 各 10/10 exit 0。状态维持 🔄，待独立审核与 VV 复审；详见 PRD §五 续六。

**追记五（2026-11-06 · 独立审核 PASS_WITH_LIMITS · 回稿 VV）**：未参与实施的审核者 22 次隔离探针 + 完整 gate 100 s，R1～R4 均代码级属实、判据集逐字未动；限制：HTML 行级豁免在 minified 产物下可被滥用（判据语义层，留 VV 裁）、`_frontmatter` 4096 B 预存。`re.split` 告警同场改 `maxsplit=1`。回稿 `CC致VV-EAL-gate-R1R4修订回稿-20261106.md`，状态维持 🔄 待 VV 复审。

**追记六（2026-11-06 · VV 二轮复审 REQUEST_CHANGES · 二轮修订留痕）**：R2/R4 通过；R1 同行多标题段状态只按首个迁移（同行 `<h2>勘误注</h2><h2>现行结论</h2>` 后命中放行）、R3 双引号转义 `"po\u0069nter"` 判 plain、frontmatter 未闭合/闭合超 4096 返回 {} 判 plain——三例均误报 8/8。二轮修：逐标题迁移状态、YAML 转义解码、起始 `---` 无闭合 → bad → FAIL、闭合分隔符须独占一行；自测 10 → 17 例、加 `--only`。状态维持 🔄；实跑与独立审核见 PRD §五 续七及后续行。
**追记七（2026-11-06 · 二轮修订实跑 + 独立审核）**：完整 gate 8/8 · exit 0；self `--only 11..17` 普通/-O 各 7/7；全集普通/-O 各 17/17（Mac 原生 3.13 驱动，判据 2/3 走 venv 3.10.20）。独立审核 **PASS_WITH_LIMITS**：R1/R3 残余均代码级真实修复；限制：`FM_READ_LIMIT` 实为 4096 字符非字节（口径待改）、无闭合 frontmatter 但正文 4096 字符内有 `---` 水平线会被当闭合、标题内文本不扫、BOM 开头判 plain。状态维持 🔄；回稿 `4AI/Shake hands/to VV/CC致VV-EAL-gate-二轮R1R3修订回稿-20261106.md`，待 VV 第三轮。

## 跨项目通用教训

- 跨项目脚本靠相对层级（`../×N` / `parents[N]`）回推根目录的，一律换「探测含标志子目录的祖先」——见 [[通用教训]] G-X88（平铺挂载路径族）。

### [BUG-20260817-001] 面板 dropna+reset_index 后仍用原始 grid 下标取窗 → CAR 窗口系统性后移一日
**状态**：✅ 已修复（2026-08-17 · VV 验收逮出）
**优先级**：🔴 高
**触发场景**：EAL 2-P CAR 重算脚本——`df = df.dropna().reset_index(drop=True)` 之后，仍用 `idx = {d:i for i,d in enumerate(原始grid)}` 映射事件日到面板行号。首行 pct_change 为 NaN 被删，行号整体错位 → 全部事件窗口取到 [t+1, t+4] 而非 [t, t+3]。
**根因**：两套坐标系混用——映射表基于原始 grid、取值基于 reset 后面板，中间隔着一次 dropna。
**修复**：按 date 直接索引（`dl = list(df['date']); i = dl.index(ds)`），弃用下标映射表。VV 抽查三处全命中后落盘。**强化（2026-08-17 VV 四轮）**：事件窗必须按 date 键定位，并有玩具交易日历性质测试（假日/缺行/乱序面板仍得正确窗）。
**同族/来源**：G-X111（不凭印象）变体——下标错位是「结构变了但引用没跟着变」；与 G-X148（数值 db 实读）同场暴露。→ logs/2026-08-15-EAL方法论重构v1.4至v2.2.md · PRD 2026-08-17_EALv2.3五项gate收口_PRD.md

### [BUG-20260817-002] statsmodels SARIMAX 漏设 trend='c' → 无截距规格 AIC 全错；pvalues 按位置取值取错参数
**状态**：✅ 已修复（2026-08-17 · VV 验收逮出）
**优先级**：🟡 中
**触发场景**：EAL G5 local-level 候选梯——`SARIMAX(y, exog=X, order=(1,0,0))` 未设 `trend='c'`，跑出无截距 AIC（196.057/196.956），与含截距权威值（190.116/191.996）差 6+；且 `pvalues[0]` 取到 exog 第一列（ΔVIX）的 p 而非 AR 系数 φ 的 p（正确 φ=0.0325·p=0.696）。
**根因**：SARIMAX 默认 trend='n'（无截距），与 OLS 的隐含截距习惯冲突；pvalues 的索引是参数名（'ar.L1'）不是位置。
**修复**：一律显式 `trend='c'`；p 值用 `pvalues.get('ar.L1')` 具名取值。（衍生：滚动窗状态空间拟合默认优化器偶发不收敛→加 BFGS(maxiter=500) 重试逻辑入码，否则逐窗独立跳过致共同窗样本漂移·2026-08-17 七修）**强化（2026-08-17 VV 四轮）**：显式截距、参数具名访问、完整预测方差、统一优化器与共同窗——五者缺一即规格合同不完整。
**同族/来源**：宣称「数值差源于面板细节」被 VV 证伪——实为规格漏截距；教训：**模型规格默认值先查文档再跑**，不凭 OLS 习惯类推。→ 同上

### [RISK-20260817-001] 事件簇纪律执行漏：重叠窗漏合并交易日
**状态**：✅ 已修复（2026-08-17 · VV 验收逮出）
**优先级**：🔴 高
**触发场景**：EAL 2-Q 簇账——6/15 MOU 与 6/17 FOMC 事件窗重叠，按簇纪律应合并六个唯一交易日 [6/15-6/23]，实际只算了 6/15 起 4 日，漏 6/22、6/23 → 簇账 +2.47 应为 **+0.1774**、段内残差 −5.00 应为 **−2.7087**。
**根因**：写规则时立了 non-overlapping 纪律（规则书 L53），执行时按「事件起 4 日」机械取窗，未检查相邻事件窗重叠。
**修复**：簇窗先算所有成员事件的 [0,+3] 窗并集、取唯一交易日。（衍生教训：重叠窗内的个体事件 CAR 一律 ◌不可分离，不得引用个体值支撑锚裁定——FOMC 6/17 与 6/15 重叠·净样本归零即此例·2026-08-17 五修）**强化（2026-08-17 VV 四轮）**：簇窗＝所有成员窗的**交易日集合并**；重叠个体不得单独归因。
**同族/来源**：规则立了但执行不引用——与「局部修全局漏」同根。→ 同上

### [RISK-20260817-002] 「局部修全局漏」+ 宣称完成未核（多轮验收反复）
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X111/G-X151 · 未参与实施的审核者代签）
**优先级**：🟡 中
**触发场景**：EAL v2.3 VV 多轮验收——每轮修一处、漏多处引用（主规则区/关键发现/锚矩阵/P-24/迭代表/知会正文轮流出旧口径）；G5 的 expanding log score 未跑即写「候选梯跑完、结论变硬」；复现包未实跑即称「可执行」。
**根因**：勘误以「改对的那处」为中心，未以「全文旧值清零」为收口判据；宣称完成前未跑验收清单。
**修复/纪律**：① 勘误后必 `grep 旧值全文 = 0`（含否定语境逐一核对）才可称完成；② 任何「跑完/可执行/已复现」类表述前必须先实跑；③ 大改动配未参与开发的外部审查（本 session 已立为 EXP-20260815-008-P）；④ 载体同步验收只发布并验收**当前 index**；**~~（旧发布链表述 canonical→Brain→Gateway 已于 2026-08-18 VV 八轮 superseded——单一发布链以 INFRA-20260817-001 为准）~~**；**versions/latest 是 update_artifact 自动轮转的 N−1 历史副本，禁止人工覆盖、不参与同代判定**（2026-08-17 VV 二轮终验订正）。**升格（2026-08-17 VV 四轮）＝治理总条**：⑤ **实施者不得代签自己参与过的变更**（事务性／事实性的由未参与实施的 subagent 代签；方向性的问 Doctor）——自然语言「PASS/闭环/全部通过」同属验收动作（G-X4 追记）；⑥ **第二次同根遗漏立即停止点修**，先做「概念 × 消费载体」影响面矩阵（G-X111 追记）。
**同族/来源**：G-X111 族（宣称完成未核）· G-X148（数值实读）· EXP-20260815-008-P。→ 同上

**追记（2026-08-18 · VV 八轮终验 · 同根第三次复发 · CC 登记留痕 · 八轮时点快照）**：技术核心（--dry-run 零写入/不变测试实跑/repro fail-fast/新段落）全 PASS，治理文本仍 BLOCK——五项旧绝对规则未退场：`Doctor协作偏好.md:31`「实施与验收分权」缺限定（字面覆盖客观 TODO）· `:187`「G-X4 ✓ 权仍在 Doctor·propose-then-confirm 三步链照旧」· `通用教训.md` G-X4 核心规则 4「CC 永远不允许打 ✓」· G-X10「打勾权仍 Doctor 独占」· G-X136 标题与主判据仍「仅 brain-todo 目标模式·不外溢·新场景须重新明示批准」· propose-then-confirm 主条目无例外；`CLAUDE.md:192` GOTCHAS 模板仍 `✅ 已解决/⏳ 待解决` 且缺根因/影响面/硬证据/来源；`GOTCHAS.md:14` 状态图例未写 ✅ 归属与 🔄 双义。**硬证据**：VV 八轮回执行号逐处实读核认（CC 实核 8/8 属实）。**根因同一**：追加订正、上游旧文未替换——七轮新段落落盘时未 grep 旧绝对表述全文清零。**影响面**：两套现行命令并存，执行侧无可判准；Settings 镜像与源档之间、G-X136 主判据与追记之间互相矛盾。**建议修法**：修复方案已出（P0 治理文本 14 处 + 升格通用教训「规则修订必须替换上游旧文·禁文末追记并存双轨」），待 Doctor 批。**预防门禁**：规则修订合入时必 `grep 旧表述全文 = 0`；治理文本改动列「改动处 × 引用处」影响面矩阵。**来源**：VV 八轮终验回执 · 2026-08-18 resume 场。

**追记二（2026-08-18 · VV 九轮终验 · 同根第四次复发 · BLOCK 治理传播）**：八轮修复已由 Doctor commit+push（`894ab9d`），主偏好与 Settings 镜像方向 PASS；但全仓传播 FAIL——PRD 模板其余行（47/54/128/151）与设计提案（105/117/204/214/283/317/373）仍是 Doctor 独占与「未来才下放」；portable skills（brain-prd/brain-todo/brain-save/brain-resume）与 portable CLAUDE.md 等**实际加载端**完全漏扫；通用教训 962/1039 仍简写「CC 永不打 ✓」；BUG-003 合同①「锁文件数目 ↔ manifest 行数」是伪合同；G-X150 仍写 10 用例（实为 13）。CC 八轮「全脑 grep 清零」只在 8 个主文件范围内扫，未把 portable/.skills/模板其余行纳入影响面矩阵——G-X151 判据②未执行。**九轮统一合同（单义 · 看本轮角色不看模型身份）**：① 客观 TODO 常驻授权代勾；② PRD `[✓]` 只由 Doctor 或明确指定、且未参与实施的独立验收方落；③ 实施者不得验收自己的改动；④ GOTCHAS 登记为常驻授权、状态仅 🔄/⚠️；⑤ CLAUDE.md GOTCHAS 自动登记是 Doctor 有意设计，不得撤回收紧。九轮修复（P0 全仓 + P1 superseded 指针 + 图例归属盘点）已实施，**待 VV 十轮复验**。**来源**：VV 九轮终验回执 · 2026-08-18 修复场。

**追记三（2026-08-18 · 校准轮 ×2 + 执行轮 · 同根第五次复发）**：十轮校准 BLOCK（功能验收结构与存量迁移方案未补齐），PARTIAL 校准后又补一轮（授权模型/单向发布链方向通过，功能验收结构/存量迁移补齐后签字 PARTIAL 转执行授权）。**CC 证据错更正**：校准轮盘点称三轮清洗 PRD 变更记录「重复行」——实为 grep+tail 两命令输出同一行 140 的假阳性，盘上仅一行，**不登记 Edit 重发事故**（VV 十轮实读订正）。**十轮合同执行**：PRD＝功能/需求验收基线不是审批单——G-X4 规则 1/2/6/7 重写（立卷判据三要件/直接立卷/验收主体功能需求证据≠标准/Doctor 指定独立验收方+审查员只有背书权）、G-X10 去「只审一眼改批」、G-X136 补钉（客观代勾仅限 PRD 外）；偏好新立「PRD 立卷与验收边界」条；模板 v1.2（§二 三区+追踪字段/§2.5 执行清单 task_status/单一生命周期 draft→in_progress↔blocked→awaiting_acceptance→delivered|cancelled/frontmatter task_authorization+acceptance_authority+open_decisions）；brain-prd v1.5 canonical 重写并三层发布（canonical=portable=.skill 包 SHA 4b77717f… 一致 + Cowork save_skill 更新）；canonical 裁定落两个 README（「Cowork 账号为主」superseded·**2026-09-19 由 Doctor 扩程至全部 7 个 brain-\* skill，原「仅限 brain-prd」射程作废**）。存量 PRD 11 份五类分流处置表已出待 Doctor 批。**待**：VV 十一轮复验 · Claude-3p 侧 .skill 安装与 plugin cache 回读（Doctor 终端）· 存量处置表执行 · 其他 brain skills 漂移收敛专场。**来源**：VV 十轮校准回执 ×2 · 2026-08-18 执行场。

**追记四（2026-08-18 · VV 十一轮 · 同根第六次复发——仓内发布通过、运行时发布失败）**：十轮只验了仓内三层 SHA，没回读**真实消费端**——Claude-3p plugin cache 实际 SHA `26828c31…` ≠ canonical `4b77717f…`，且 save_skill 把完整 SKILL.md（含 frontmatter）作 content 传入 → **双 frontmatter** + 外层 description 路由语义漂移（缺触发词）。十一轮修复：save_skill **重发**（content 只传 frontmatter 后正文、name/description 严格取 canonical）；模板双轨状态治理（§2.5 改无 checkbox 表格 task_id|task_status|evidence、§四 改 current_status+变更历史、frontmatter status 唯一真源、blocked 仅全部剩余需求被阻断、关闭条件=逐项验收或合法总签覆盖、roles 与 acceptance_authority 指定三字段）；活跃旧合同替换（通用教训 :108 关键模板示例改功能主体、:162 补指定独立验收方、「PRD 判断性 gate」→「PRD 内任何 checkbox」三处）；设计提案**全文 superseded**（status 改+banner+模板停止引用）。**教训固化（G-X151 同族第六次）**：发布链验证必须到**实际运行时消费端**（plugin cache 回读 + 新会话路由实测），「仓内 SHA 三层一致」≠ 发布完成；save_skill 的 content 只传正文、metadata 走参数，否则双 frontmatter。**待**：VV 十二轮复验 · plugin cache 单 frontmatter 回读 + 全新会话 `/prd` 路由实测（Doctor 终端）。**来源**：VV 十一轮终验回执 · 2026-08-18 修复场。

**追记五（2026-08-18 · VV 十二轮 · 同根第七次复发——metadata 仍不同源）**：十一轮 save_skill 的 description 参数**没有逐字取 canonical**（漏 `/prd [任务简称]`、§2.5 措辞自改、删落盘路径句），runtime raw SHA `2f44b282…` 与 canonical 不一致——「metadata 严格取 canonical」空转一轮。十二轮修复：canonical description 先定稿（§2.5「无 checkbox 表格」+全触发词+落盘路径句）→ 三层重发（终态 SHA `131626bd…`）→ save_skill description **逐字复制 canonical frontmatter**。另修模板边缘逻辑（状态历史预填未发生转换、缺打回路径、§七 阻断语义冲突、总签缺 covered_requirement_ids 六字段、尾部过程 checkbox 自签后门）与现行旧句（通用教训 114/122/124、偏好代录段、brain-prd「不立 PRD 改变任务性质」）。**教训升级**：metadata 同步靠「逐字复制 + 回读比对」，不靠「凭印象一致」——人工重打 description 必漂移（G-X111 同族）。**待**：VV 十三轮复验 · Claude-3p 从新 .skill 包重装 + plugin cache 回读 description 逐字核对 + 全新会话路由实测。**来源**：VV 十二轮终验回执 · 2026-08-18 修复场。

**追记六（2026-08-18 · VV 十三轮 · 同根第八次复发——逐字同源仍不成立）**：save_skill 会**自动剥除 description 中 Markdown 反引号**（6 个），runtime parsed description 与 canonical raw 永不逐字相等。十三轮修复：**canonical description 去掉 6 个纯格式反引号**（/prd、/prd [任务简称]、落盘路径句各 2 个）→ 三层重发（SHA `108b43e5…`）→ save_skill v1.5.3。另修：状态唯一真源落净（模板 218/224/235/237+§五+brain-prd 闭环全部改「frontmatter status + §四 历史行」，§五 不再重复记状态迁移）；关闭合同统一（逐项 ✓ 或被字段齐全总签明确覆盖，G-X4 规则 5 同步）；Settings 镜像补「PRD 不授予也不撤销任务权限」条。**教训**：发布渠道的**归一化行为**（剥反引号）要在 canonical 侧先行适配——canonical 与 runtime 的等价关系以「归一化后逐字相等」为合同，canonical 尽量不带渠道会剥除的格式符。**待**：VV 十四轮复验 · 全新会话 `/prd` 与「写交付标准」两次路由触发实测。**来源**：VV 十三轮终验回执 · 2026-08-18 修复场。

**追记七（2026-08-18 · VV 14轮 · 同根第九次复发——关闭合同仍两句残留）**：十三轮改了 G-X4 规则 5 与模板关闭路径节，但**模板使用指南第 5 条（:40）与 brain-prd §3「不自动关闭」红线**仍写「全 ✓ 或取消」旧句，且已传播到 portable 与 .skill 包内——同一合同三处引用只改了两处（G-X151 判据②影响面矩阵执行仍不完整）。十四轮窄修：两句统一为「每个 requirement 逐项 [✓] 或被字段齐全合法总签明确覆盖；另一路径 Doctor 显式取消」→ 三层重发 SHA `f0437ea5…` → save_skill v1.5.4。**待**：VV 十五轮复验 · 全新会话两次路由触发实测（/prd、写交付标准）。**来源**：VV 十四轮终验回执 · 2026-08-18 修复场。

**追记八（2026-08-18 · VV 十五轮 · 同根第十次复发——commit 已推但 TODO/交付命令仍停待执行 · CC 登记留痕）**：十五轮暴露的新增症状——Doctor 已完成十四轮 commit/push（`bc1e86f`）后，TODO 与已贴交付命令仍停在「待执行」，直到 VV 十五轮点名才勾。**纪律固化（VV 立）**：① 收口前必须重取 `HEAD`、`origin/main`、scoped worktree（gitcheck.py 实跑），已完成事项按 G-X136 客观代勾并**废止旧命令**；② 「grep=0」必须区分 **active hits=0** 与历史/superseded 命中，不得裸报全域清零（G-X151 判据①细化）；③ 发布证据必须分五层：canonical→portable→包内 SKILL→runtime metadata/归一化正文→fresh-session 实际 Skill 调用——skill list 可见或 cache 更新不能替代真实路由。**正例**：十四轮 commit 的客观代勾（gitcheck 实核 HEAD+worktree 后勾）是正确正例；fresh-session 未实测只是 PENDING，不得误记成完成或新故障。**连带三漏项已修**：`.skills/README.md` 与 `permanent/已装skill清单.md` 升 v1.5.4+SHA `f0437ea5…`；Vault 旧包 `Vault/archived/brain/brain-prd.skill`（包内 `065c5f0a…` 含旧合同）已改名 `_DEPRECATED_brain-prd.skill_v1.0_20260818`、清单改指 canonical 包；INFRA-20260817-001 降档注事实更正（live 真源已接 Gateway·保持待独立验收）。BUG-20260817-004 维持「部分修复」（结果对象生成与生产 renderer 未落地前不得升格）。**来源**：VV 十五轮终验回执 · 2026-08-18。

**追记九（2026-08-21 · EAL v3 十六轮技术复核 · 同根第十一次复发——生产文档仍陈述吸收前事实）**：生产消费目录 `backtest/eal_v3/README.md` 与 `MODEL_CARD.md` 仍写“真实 frozen registry、真实 v3 结果、Brain canonical 落位尚未形成”，但现行盘面已有 8 行 frozen registry、pass2 result、candidate2 及 Brain canonical；PRD §2.5 的 T01/T02/T11/T15 也仍保留吸收前过程状态。**影响面**：生产代码/数据已推进而说明层继续冒充现行事实，N4“无双真源”与验收可判性受损。**处置**：不另立新 ID，归入本条同根“局部修全局漏”；本轮只登记、未代 CC 修文，状态保持待实施者修复与独立验收。**预防门禁**：每次吸收/首跑后必须做 canonical、生产 README/MODEL_CARD、PRD 过程态、实际消费端四面回读；旧的“尚未形成”表述须在现行文档清零或明确标成历史快照。**来源**：VV/Codex 2026-08-21 EAL v3 技术复核。

**追记十（2026-08-21 · 已修待独立验收）**：Doctor 授权“帮CC修复完成”后，已同步修正生产 `README.md/MODEL_CARD.md/ABSORPTION_ADAPTATION.md`、Brain canonical PRD 三态/过程态和实际 pass3 消费结果；新增 `CURRENT_SHA256SUMS` 作吸收树 consumer manifest，旧 `SHA256SUMS` 只作 staging provenance。实施者不将本条标为 PASS/CLOSED。

**关条留痕（2026-11-01 · 历史批次关条）**：治理总条已升格通用教训 G-X151（标题点名「剑酒青丘 RISK-002 同族第三次复发升格」）与 G-X111/G-X4 系；EAL v2.3 于 2026-08-19 Doctor 裁「功成退役」冻结（v3 已于 08-21 总签发布上线），验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [BUG-20260817-003] requirements.lock.txt 用 pip freeze 全量 = 错误依赖锁：含系统包、缺核心包
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X111 · 未参与实施的审核者代签）
**优先级**：🟡 中
**触发场景**：EAL repro_v23 复现包首版 lock 用 `pip freeze` 全量快照——40 行里是 cloud-init/dbus-python 等 Ubuntu 系统包，缺 numpy/pandas/SciPy/statsmodels，干净环境 `pip install -r` 因 `cloud-init==26.1` 无解而失败。
**根因**：「全量 lock」= 环境快照 ≠ 依赖锁；依赖锁必须走传递依赖（核心四包+纯 Python 依赖）。
**修复/纪律**：lock 重写为传递依赖锁；声称「干净环境可装」前必须干净环境实装验证；「八文件包、七项 SHA 通过」类表述数清 payload 数。**强化（2026-08-17 VV 四轮 · 2026-08-18 VV 九轮订正三合同）**：干净环境实装、锁文件与 payload/SHA 一致性——**三个独立合同分别对账**：① `requirements.txt` 的顶层依赖全部由 lock 覆盖且版本一致；② `SHA256SUMS` 文件名集合与 payload 集合完全相等；③ 每个 payload 实算 SHA-256 与记录逐项一致。不得把三者混称「一一对应」（「锁文件数目 ↔ manifest 行数」是伪合同——lock 行数与 manifest 行数本无对应关系，VV 九轮指正）。**现状同步（VV 七轮）**：`SHA256SUMS` 八行覆盖八个 payload（estimate_m4/panel/FRED×2/requirements×2/README/test_failfast·不自哈希）。
**同族/来源**：RISK-20260817-002（宣称完成未核）。→ 同上

**关条留痕（2026-11-01 · 历史批次关条）**：宣称完成未核纪律已升格 G-X111 族（源头＝RISK-20260817-002）；v2.3 复现包随版本退役、验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [RISK-20260817-003] 「artifact 双份同步」可直接判假——三处文件逐个实读才能声称同步
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X111 · 未参与实施的审核者代签）
**优先级**：🔴 高
**触发场景**：八修宣称「artifact 双份 v2.3」——实读三处全假：brain 镜像仍旧 0.2400 基线/候选梯待跑/旧 FOMC；Gateway index 只改头尾标签、正文仍 v2.2；Gateway versions/1786977170792.html 连标签都是 v2.2 且与 index 哈希不同。
**根因**：只推了「自己记得的那处」，未把三处文件当清单逐项核。
**修复/纪律**：**~~（旧「两处全推（brain 镜像 + Gateway index）」表述已于 2026-08-18 VV 八轮 superseded——单一发布链以 INFRA-20260817-001 为准）~~** 声称同步前逐文件实读核验；**versions/*.html 由 update_artifact 自动轮转（更新前 index 的 N−1 回滚副本），禁止人工覆盖、不参与同代判定**（2026-08-17 VV 二轮终验订正）——与「结构改动须 artifact+prompt 双落」铁律互补：双落管机制、实读管宣称。**强化（2026-08-17 VV 四轮）**：统一发布链 **canonical→renderer→staging→校验→Gateway active→回读→snapshot/manifest**（权威定义见 INFRA-20260817-001）的**章节级回读规则**——发布后按章节逐级回读实际消费端，不比 hash 了事。
**同族/来源**：RISK-20260817-002（宣称完成未核）。→ 同上

**关条留痕（2026-11-01 · 历史批次关条）**：三处实读核验纪律入 G-X111 族；v2.3 发布链随版本退役、验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [BUG-20260817-004] 回归结果身份丢失——M4/M6 系数混写·R²/adjR² 混用·OLS/NW t 混用（2026-08-17 VV 四轮立）
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X111 · 未参与实施的审核者代签）
**优先级**：🔴 高
**触发场景**：EAL 通道方程——M4 系数（0.113/0.108）与 M6 系数（0.143/0.098）在台账/PRD/富版间混写；「传导层主账」现行标题与 v2.3 滚动 β 残差并陈自相矛盾；R²=0.747183 与 adjR²=0.737989 及 OLS t 与 NW t 口径混用。
**根因**：回归结果没有身份绑定——跨规格手抄数值时丢失 model_id/n/cov_type/统计量名。
**修复/纪律**：每个结果必须绑定 `model_id / n / y / X / cov_type / statistic_name`；表格由结果对象生成，**禁止跨规格手抄**。
**同族/来源**：G-X111 载体版（事实分布多载体）· BUG-20260817-002（规格合同）· VV 四轮终验（方程区同代 BLOCK）

**关条留痕（2026-11-01 · 历史批次关条）**：结果身份绑定纪律入 G-X111 载体版；v2.3 台账/富版随版本退役、验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [RISK-20260817-004] 构造回归量与统计零结果的识别边界（2026-08-17 VV 四轮立）
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X112 · 未参与实施的审核者代签）
**优先级**：🔴 高
**触发场景**：AI_gap = r_SMH − r_SPY 右端含同期因变量，仍称「解释力/传导通道」；事件哑变量零结果写成「全部经通道传导」；相关增量写成通道坐实。
**根因**：描述性结果被写成机制与因果——没有识别设计的相关量不能给因果语域。
**修复/纪律**：RHS 含同期 Y 时强制标 `constructed-regressor · non-causal`；没有正式识别设计，只能写「待检机制假说」或「未检出条件增量」。
**同族/来源**：台账 v2.3 勘误（Pearl 中介边界）· G-X112（口径四问 · 数据语义类比）· **G-X95（源须先行独立信号·效应反推源＝镜像非因果）** · VV 四轮六根因表「因果边界失守」

**关条留痕（2026-11-01 · 历史批次关条）**：因果边界纪律入 G-X112 系（口径四问）；v2.3 台账随版本退役、验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [BUG-20260817-005] 正常路径全绿不证明 fail-fast（2026-08-17 VV 四轮立）
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X150 · 未参与实施的审核者代签）
**优先级**：🔴 高
**触发场景**：三轮验收三种假闭环——① assert 守卫被 `python -O` 删除；② 最终 score 非有限（注入极大值 → −inf）仍 exit 0；③ 冻结输入删行（121→120）仍正常退出。
**根因**：把「当前机器跑通」误当「失败时能正确停下」。
**修复/纪律**：覆盖 `assert/-O`、最终 score 非有限、冻结输入漂移、非收敛、负向测试未固化五类；**每个不变量都有破坏性测试，并纳入复现包与 SHA**。
**同族/来源**：G-X150（本条跨项目升格）· RISK-20260817-002 · VV 二/三/四轮（fail-fast 三连 BLOCK）

**关条留痕（2026-11-01 · 历史批次关条）**：fail-fast 负向注入纪律已升格 G-X150（本条跨项目升格）；v2.3 复现包随版本退役、验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [INFRA-20260817-001] EAL 发布链多真源（2026-08-17 VV 四轮立）
**状态**：✅ 已关闭（2026-11-01 · Doctor 问答板 1A 裁 · EAL v2.3 已退役、验收对象不复存在 · 纪律已升格通用教训 G-X118 · 未参与实施的审核者代签）
**优先级**：🔴 高
**触发场景**：artifact 多代拼接（N−1 富版事实错代）、snapshot 脚本指旧真源（会回滚 mirror）、candidate 留生产目录成第二真源、preview 任意路径绕过保险丝。
**根因**：多份载体 + 多真源，发布链没有固化顺序。
**修复/纪律**：固化 **canonical→renderer→staging→校验→Gateway active→回读→snapshot/manifest**；禁止手拼历史版本、candidate 留生产目录、preview 绕保险丝。
**同族/来源**：G-X118 追记（回读消费者+再生不回滚）· RISK-20260817-003 · VV 四轮 P0-1/P1

**关条留痕（2026-11-01 · 历史批次关条）**：发布链单一真源纪律入 G-X118 追记（回读消费者+再生不回滚）；v2.3 发布链随版本退役、验收对象不复存在，按 Doctor 问答板 1A 裁由未参与实施的审核者代签关闭。

### [RISK-20260819-001] shadow.7 错误族优先级依赖 runtime statistics 实现——3.10 收件端重跑 34/35（2026-08-19 接包重跑立）
**状态**：✅ 已闭（2026-12-04 未参与实施的独立审核 subagent 复验 PASS：回读条件经 Doctor 2026-12-04 改为本机 selector 实跑（EAL 日班 12-02 起整班暂停）；2026-12-04 22:13 PST 本机 CPython 3.13.3 只读实跑班内同参 selector rc=0、status=resolved_manifest_attested_registry、manifest.sha256=500af6d38649…、verified_entry_count 44/44、registry 283c947d…/38 行、same_or_newer_conflicts_checked=3，CURRENT_SHA256SUMS 现算 500af6d3… 且 shasum -c 44 OK）（原：🔄 已部署待回读（2026-12-03 22:02 PT 部署进生产树：逐层注入测试替换，CURRENT_SHA256SUMS 75ed90d9→500af6d3，仅这一行变；留档在 governance_rotations/rotation_20261204T060251Z/。未参与实施的 subagent 独立复验 PASS_WITH_LIMITS：44 项 sha 逐项对上；verify 与只读 selector rc=0；负向测试报 MANIFEST_TREE_MISMATCH；全套普通与 -O 模式都绿；两组变异都测出。限制有四：①只在 Mac 3.13.3 验过，3.11 未重跑；②新建的两个 `_bak/` 是 755，树里其余是 555；③receipt 同用 v1 schema 名，但字段集合变了；④日班只跑 selector，回读只能证明新清单过了消费端门禁。待回读：周五 2026-12-04 17:40 PT 日班 selector 输出 manifest 500af6d3 且 rc=0，由未参与实施的 subagent 读班日志后代签。）（前态：🔄 已修待验（2026-12-04 Doctor 问答板 9A/10A · 测试改为逐层注入：compound 用例注入改 1e-120（派生日变化与 baseline 朴素平方和 <1e250、任何 statistics 实现都不溢出，复利路径在事件窗 elapsed≥3 才溢出，用例内带三层前置断言）；新增 baseline 层单测 `test_baseline_moments_scale_guard`（直调 `_baseline_moments`，含强制 OverflowError 分支）；derived 层原 CLI 用例本就单层、未动；只改测试、未改生产代码 · 证据：暂存副本 CPython 3.13.3 全套普通/`-O` 各 exit 0——runtime 36/36、migration 19/19、legacy 7/7、acceptance 6/6、relocation 16 项；模拟「返回 inf 的 stdev」时旧注入得 EAL_NONFINITE_BASELINE、新注入仍得 EAL_COMPOUND_OVERFLOW；删 engine 回退分支或改 compound 错误码两种变异各令对应新用例 FAIL · **未部署生产树**：`tests/test_eal_v3.py` 在 `CURRENT_SHA256SUMS` 44 项内，EAL 日班 selector 全树核验，替换须同时轮换清单（README：轮换须独立授权），改后文件与日志在 `~/Documents/Claude/临时文件/eal_v3_layer-inject_2026-12-04/` · 待未参与实施者独立复验）（原：⚠️ 已知风险（包声明 CPython 3.11+ · 3.10 不在支持范围 · **生产候选 Mac CPython 3.13.3 已全套验证全绿 · 部署风险解除 · 测试注入脆弱点残留**））））
**优先级**：🟡 中
**触发场景**：shadow.7 包收件端验包——沙箱 CPython 3.10.12 重跑 runtime tests 普通/-O 均 34/35：case 24「compound overflow」期望 `EAL_COMPOUND_OVERFLOW`，实际 `EAL_NONFINITE_BASELINE`；migration 19/19、legacy 7/7 双模式全绿。VV 本机 3.14.6 声称 35/35 全绿。
**硬证据**：sidecar/包内 SHA256SUMS/verify_package 全过（32 payloads/20 requirements/107 SQL objects）；case 24 最小复现 traceback 在案——engine.py L557 捕获 `statistics.stdev` 抛 `OverflowError: integer division result too large for a float` 后转 `EAL_NONFINITE_BASELINE`；3.10 探针脚本在盘。
**根因**：测试注入 `1e-155`（dates[9]）落在 baseline 窗口内，把 baseline 统计量先打炸；engine 的错误检查顺序 baseline(L557) 先于 compound(L576)；statistics 模块 3.13+ 重写导致同数据在 3.10/3.14 抛不同异常族——测试合同断言单一错误族，跨版本行为不定。
**影响面**：错误族优先级依赖 runtime statistics 实现；生产候选环境（Mac 原生）Python 版本未确认，若 <3.11 则该用例在目标环境失败；即便 3.11+ 全绿，测试注入方式横跨多个检查层是设计脆弱点。
**建议修法**：① 测试注入改为只污染事件窗（极端值移出 baseline 窗口）或 baseline 计算先行数值尺度守卫；② 生产候选版本确认（Mac 原生 python3 --version）后按真实版本重跑全套并记录版本+退出码；③ 接包验收必记录收件端 Python/SQLite 版本并与包声明比对。
**预防门禁**：错误族断言测试的注入数据不得横跨多个检查层；收件端重跑必须记录 runtime 版本三元组（Python/SQLite/operator CLI）。
**来源**：VV shadow.7 交接（2026-08-19）· CC 沙箱收件端重跑 · CC_APPLY §1
**状态注**：非 VV 实错（3.14 证据可信）；是否转修待 VV 十六轮或随生产吸收时一并处理，由 Doctor 裁。
**生产候选验证（2026-08-19）**：Doctor Mac 终端重跑——CPython 3.13.3 全套全绿：runtime 35/35（case 24 PASS）、migration 19/19、legacy 7/7 普通与 `-O` 双模式 exit=0；sidecar/包内 SHA256SUMS（32 项）/verify_package 全过。与沙箱 3.10 的 34/35 对照印证根因（statistics 实现差异）。生产候选 SQLite/operator CLI 版本三元组在 §3 数据迁移阶段补记。
**修复实施（2026-08-21 · 已修待独立验收）**：最低支持版 CPython 3.11.15 已实跑 runtime 35/35、migration 19/19、legacy 7/7、新验收套件 6/6，ordinary/`-O` 全绿；与已有 3.13.3/3.14.6 证据共同覆盖声明支持边界。3.10 仍明确在支持范围外。本条不由实施者关闭。
**独立验收落签（2026-08-21）**：Doctor 会话总签 EAL v3 PRD 20 R/N（「EAL总签」）——「已修待验」侧（最低支持版验证补齐 · N1 证据）就此落签；测试注入脆弱点（建议修法①）仍在范围外未修，本条整体维持 ⚠️ 已知风险，转修时机随 VV 十六轮/生产吸收裁定。
**复验追记（2026-12-04 · 独立审核 subagent）**: 判 **NOT_READY**，状态不变。回读条件是「12-04 17:40 PT 日班 selector 输出 manifest 500af6d3 且 rc=0，读班日志后代签」，班日志够不到：① `Database/宏观研究体系/EAL/` 下最新的 `shift-log-20261202.md`、`eal_v3_sealed_20261202/`、`eal-mac-handoff-20261202.*` 都是 12-01 那班的产物，12-02、12-03、12-04 三班一件都没有（`find ~/Documents -name "shift-log-2026120*"` 只命中 1201、1202，21:5x PST 实跑）；这个班在云端跑，Code 侧没有读 trigger 运行记录的工具，班是否运行、停在哪一步都未核。另：`logs/2026-12-02-行情库写者收敛首批执行与EAL近两周审计.md` 第 38 行记「事后归因轮询已卸载并禁用」，说明第 7 步的 Mac 执行体已停，班即使运行也会在 7b 停下，但不影响第 3 步 selector 的判读。② 旁证（不能代替班日志）：本机只读跑同一 selector（参数照 `references/scheduled-live-mirror/live/event-attribution-watch/SKILL.md` 第 59–67 行）rc=0，`manifest.sha256`＝`500af6d38649…`，44/44 项已验，`registry.sha256`＝`283c947d…`，same_or_newer_conflicts_checked=3；`CURRENT_SHA256SUMS` 现算也是 `500af6d3…`。签字缺两样：一是 12-04（或之后某个工作日）17:40 班的运行记录或 shift-log，里面要有 selector rc=0 和 manifest 500af6d3（请 Doctor 在 Cowork 侧看该班运行记录，或用 RemoteTrigger get_run_log 读）；二是先确认这个班在 EAL 标签页退役、事后归因轮询停用后是否还在运行，已停用的话本条的回读条件要改，归 Doctor 定。
**✅ 落签（2026-12-04 · 独立审核 subagent）**：回读条件依 Doctor 2026-12-04 选择窗裁「改用本机 selector 实跑（推荐）」改写（event-attribution-watch 12-02 起 enabled=false，见 `references/scheduled-live-mirror/官方端适配指令卡-2026-11-04.md`「追记二」）。实跑（22:13 PST · Mac CPython 3.13.3）：`resolve_registry_from_manifest.py` 参数逐项照 `live/event-attribution-watch/SKILL.md` 第 59–67 行（registry rel/sha 283c947d…/bytes 102899/rows 38/schema eal-event-registry-v3.2/schema sha 3e98dfff…/contract sha 132cd719…），rc=0，manifest.sha256=500af6d38649c2580e9aad62127ca170a5df3661a867bc21dbf809664f104ec8，entry_count=verified_entry_count=44，glob_selection=false。独立现算：`shasum -a 256 CURRENT_SHA256SUMS`=500af6d3…，`shasum -a 256 -c CURRENT_SHA256SUMS` 44 行全 OK，`tests/test_eal_v3.py` 在清单内（53495e76…）且含 `test_baseline_moments_scale_guard`。只读核：selector 源码仅一处 `open("rb")`、无写出；跑后 `find -newermt 2026-12-04T22:00-08:00` 生产树零新文件。此前复验追记的旁证未采信，均重跑。限制：本签只证明新清单过消费端门禁并与盘面一致；上一层 PASS_WITH_LIMITS 的①3.11 未重跑 ②`_bak/` 权限 755 ③receipt 字段集变化三项不在本回读条件内，未处理。

### [ERR-20260828-001] delivery_index.v6 与盘面漂移——索引构建后被审计资产并发修改，回读 mismatch=1（2026-08-28 CC 独立验收立）
**状态**：✅ 已关闭（2026-11-01 Doctor 裁『关条』· EAL 验收工具链 · 下次 EAL 发布/验收自然覆盖 v7 后核销 · 未参与实施的审核者代签）
**优先级**：🟡 中
**硬证据/最小复现**：v6（SHA 91c9f7ad · 00:55 PT 构建）内嵌 `_vv_staging/test_final_verification.py` = 11765 B / 1cb02337…；该文件 01:24 PT（索引构建后 29 分钟）被并发修改为 12936 B / 06828db5…。`verify_post_promotion_acceptance` 全量回读 mismatch=1（EAL_CURRENT_DELIVERY_INDEX_DRIFT）；--require-system-closure blockers=2 而非声称的 1。CC 首轮归一重建曾精确复现 v6 SHA/digest（当时文件仍 11765 B）→ 漂移发生在验收进行中。
**根因**：create-only 索引与文件系统之间无「索引后文件变更」哨兵；索引构建与后续编辑（同批迭代）之间无冻结窗。资产在验收窗口内被并发修改。
**影响面**：v6 全量回读 mismatch=0 的声称不再成立；system-closure 验收多出一个 blocker；索引对盘面身份的背书暂时失效。
**建议修法**：① VV 对当前盘面重新生成 delivery index（v7 或 v6 重建，走 create-only）；② 发布/验收开始前冻结被索引文件（拒写或哨兵报警）。
**预防门禁**：索引类 create-only 产物落盘后，被索引文件的变更应触发显式告警（构建脚本输出「indexed_files_digest」并由验收器比对当前盘面）。
**来源**：CC 独立机械验收（2026-08-28 · Doctor 指定）· 重放脚本 /tmp/runshim3.py（路径前缀翻译 shim·不改逻辑）

**关条注记（2026-11-01 · 未参与实施的审核者落签）**：核据——条目现状 🔄 在盘；EAL v3 验收工具链仍在运行：mcp__cowork__list_artifacts 实读 `eal-v3-event-transition` updatedAt＝2026-10-31T00:55:55.322Z（10-30 收盘班推送 · 持续日更未停摆）。按 Doctor 2026-11-01 裁『关条』代签关闭；v7 核销随下次 EAL 发布/验收自然覆盖。

### [ERR-20260828-002] execute_registry_promotion --execute 重放：已存在目标被误报为 EAL_PROMOTION_COMMITTED_POSTCHECK_FAILURE（exit 5）（2026-08-28 CC 独立验收立）
**状态**：✅ 已关闭（2026-11-01 Doctor 裁『关条』· EAL 验收工具链 · 下次 EAL 发布/验收自然覆盖 v7 后核销 · 未参与实施的审核者代签）
**优先级**：🟡 中
**硬证据/最小复现**：对已存在且与 APPROVED_SHA256 逐位一致的生产目标跑 `--execute` 重放 → preflight 正确抛 `EAL_PROMOTION_TARGET_EXISTS`，但 main() 的 except 分支按「目标存在且 hash=批准值」判 committed=True → 改写为 exit 5 `EAL_PROMOTION_COMMITTED_POSTCHECK_FAILURE`。preflight-only（不带 --execute）重放则为声称的 exit 2 + `EAL_PROMOTION_TARGET_EXISTS`（双模式实测 ✓）。
**根因**：committed 判定无法区分「本次运行刚写入」与「此前已存在」——只凭目标存在+hash 匹配判 committed，误伤拒绝路径。
**影响面**：重放审计时 --execute 形式的拒绝语义失真（安全无损失：写入发生在 preflight 之后，拒绝先于任何写）；可能掩盖真实的 post-commit 失败区分。
**建议修法**：committed 判定加「本次运行确实执行过 write_create_only」标志（如 target_warning/receipt 已生成），而非仅凭目标存在+hash。
**预防门禁**：create-only 重放负测须覆盖 --execute 与 preflight-only 两种形式并断言错误码。
**来源**：CC 独立机械验收（2026-08-28 · Doctor 指定）· 实测 exit 5 vs 声称 exit 2

**关条注记（2026-11-01 · 未参与实施的审核者落签）**：核据——条目现状 🔄 在盘；EAL v3 验收工具链仍在运行：mcp__cowork__list_artifacts 实读 `eal-v3-event-transition` updatedAt＝2026-10-31T00:55:55.322Z（10-30 收盘班推送 · 持续日更未停摆）。按 Doctor 2026-11-01 裁『关条』代签关闭；v7 核销随下次 EAL 发布/验收自然覆盖。

### [NOTE-20260905-001] eal_v3 生产目录防写锁——授权部署须走「解锁→改→锁回」（2026-09-05 SOX 部署立）
**状态**：📌 常驻（依据：部署纪律、非缺陷——eal_v3 生产目录防写锁属 08-19 发布链设计，授权部署走「解锁→备份→改→SHA 复验→锁回」，无待修项；复核 2027-02-03）
**优先级**：🟡 中
**硬证据/最小复现**：`ls -la eal_v3/` → 目录 `dr-xr-xr-x`（555）· engine.py `-r--r--r--`（444）。沙箱 Edit EACCES、Doctor 终端 cp Permission denied（2026-09-05 SOX 响应轨部署实测双拒）。
**根因**：08-19 EAL v3 包部署时对生产代码目录上的防写保护（单一真源+发布链纪律）；owner 仍 lunarabbit，chmod 可解。
**影响面**：任何 eal_v3 代码授权改动（沙箱/终端）都会被拒；不知情者可能误判为挂载或权限事故。
**建议修法**：授权部署流程 = `chmod u+w . <file>` → 备份 → cp staging → SHA 复验 → `chmod u-w` 锁回（解锁是授权部署不是解除纪律）。
**预防门禁**：改 eal_v3 代码前先 `ls -la` 查目录位；部署后必验 SHA 与 staging 逐字一致再锁回。
**来源**：2026-09-05 凌晨场 · logs/2026-09-05-EAL加SOX响应轨实施.md

### [NOTE-20260911-001] EAL v3 班 adapter 守卫 FUSE fchmod 不落地——LOOP_SQLITE_GUARD_REJECTED 同根六连致 artifact 停更 6 天（2026-09-11 全金融审计立 · 同日 VV 交叉复核纠错后改写）
**状态**：✅ 已修复（2026-11-01 独立核验落签：adapter 已移 Mac 原生〔launchd `com.eal.postevent-native` last_exit_code="0" · 装机件＝源件 SHA 726fc102d26e〕· 生产班自然验证持续通过〔artifact `eal-v3-event-transition` updatedAt 2026-10-31T00:55:55Z · 10-30 班 result 四段 exits 全 0＋permission_guard verified/restored〕· 证据与限定见条目尾部核验注记）
**优先级**：🔴 高（消费端 artifact eal-v3-event-transition 自 09-04 起停更——用户可见）
**硬证据/最小复现**：各班失败分布（09-04 shift-root-cause + 09-10 shift-report 实读）——**adapter guard 同根六连**：09-01、09-03 一班、09-03 二班、09-04（root-cause 原话「与 09-01/09-03×2 同根同签，第四次复发」）、09-09、09-10；另 09-07/09-08 两班**第一步即失败**（09-08 为 /tmp 残留锁 PermissionError·nobody 属主）——**并非每天 Steps 1-7 全绿卡最后一步**。09-10 班细节：Steps 1-7 全绿（行情写库 attempt 2/3 · sealed SHA ae642b01… · registry pin 283c947d · shadow EXIT=0 · candidate 38.2MB · loop completed_with_warnings）→ `7_adapter: REJECTED LOOP_SQLITE_GUARD_REJECTED — permission_guard_completed=false (FUSE fchmod 不落地，mode 恒 0o600)；fail-closed 停班`；`8_artifact: 未推送`。
**根因**：zero-write guard 的权限位组件要求 chmod a-w 持久生效，Cowork 沙箱 FUSE 挂载盘 fchmod 不落地（mode 恒 0o600；09-04 班 58/58 采样全部 permission_deviation）——守卫按设计 fail-closed 正确，但当前运行环境结构性无法通过该组件＝「正确守卫 × 错误环境」。同族：烛照 GOTCHAS（FUSE 大写入不 durable）、巡检自愈循环 warnings（chmod a-w 受 FUSE 限制）——**应升格通用教训候选**：「FUSE 挂载面 POSIX 语义不完整（chmod/写入持久性），守卫设计必须环境感知」。
**影响面**：adapter 复发班次 Step 1-7 白跑后停班，另有两班 Step 1 即败；artifact 停更；R4 首个完整新交易日验收（水位 09-10 · SPY 757.83）虽达成但用户不可见。
**建议修法（三选·方向性待裁·排序已按 VV 意见调整）**: ① **原生环境路线（第一推荐）**——adapter 步骤移出沙箱至 Mac 原生执行，权限语义完整、守卫零弱化；② 守卫加 FUSE 环境识别（权限位组件降级为「SHA 前后比对 + read-lock 持有 + identity_stable」证据链）——**过渡候选·未经等价验证**：SHA 相同只证终态一致、不能证受保护窗口内从未发生写，采纳前须 Doctor 明示接受语义弱化；③ 班改推 fresh candidate 不经 adapter（破坏发布链纪律·不推荐）。
**预防门禁**: 新增任何 POSIX 权限位守卫先跑「沙箱 FUSE 环境冒烟」（chmod 持久性 probe）；班 shift-report 连续两日同根 REJECTED 应主动告警（当前仅 warnings 静默）。
**来源**: 2026-09-11 全金融审计（shift-report-20260910.json 实读 · artifact updatedAt=09-04 实读 · 09-09 班同根对比）
**追记（2026-09-11 晚间 · VV 交叉复核纠错 · CC 实核 09-04 root-cause 报告后修正）**: ① 同根次数补全——09-04 shift-root-cause 实读：「与 2026-09-01 班、09-03 一班、09-03 二班同根同签，**第四次复发**」→ 加 09-09/09-10 共**第六次**；② 班失败分布修正——并非每天 Steps 1-7 全绿卡最后一步：09-07/09-08 班**第一步即失败**（09-08 为 /tmp 残留锁 PermissionError），Steps 1-7 全绿仅对 09-09/09-10 成立；③ 推荐方案排序调整（VV 理由采纳）——**原生环境路线（adapter 移 Mac 执行）升为第一推荐**：FUSE 下跳过权限组件不能称「零损失」，前后 SHA 相同只证终态一致、不能证受保护窗口内从未发生写——守卫的语义价值正在于「写机会都不给」；原方案①（守卫 FUSE 分支降级）降为过渡候选，采纳前须 Doctor 明示接受语义弱化。

**追记（2026-09-15 凌晨 · 方案①实施）**: Doctor 经 AskUserQuestion 裁「方案①移 Mac 原生（推荐）」→ CC 立 PRD `2026-09-15_EAL数据链班adapter迁Mac原生_PRD.md` 并实施沙箱侧：① 新增 Mac 原生执行体 `调度/eal-post-event-native/run_step7_native.py`（读交接清单→SHA 对拍→原参数跑 Step 7 三段→evidence 硬校验 status=verified+permission_guard 成立→原子写结果留痕；幂等；失败重试 3×180s 避开 usdjpy-15 心跳 18:30 PT 写窗）+ `com.eal.postevent-native.plist`（launchd 每日 18:35 PT）+ `FORMAT.md`；② 班 SKILL Step 7 段改「7a 落交接清单（O_EXCL+shasum 现算）→7b 轮询 result（60 分钟超时）→7c fail-closed 停班」，Step 8 推送留沙箱班；守卫/eal_v3 生产代码/registry/selector 零改动。负向测试 3 组全绿。**待**：Doctor 终端装 launchd+store SKILL 同步 → 09-15 17:44 PT 班+18:35 Mac 班自然验证（shift-log 守卫全过+artifact updatedAt 前进）。

**追记②（2026-09-16 凌晨 · 首跑验证与三修复闭环）**: 09-15 班首跑暴露三缺陷并当晚闭环——① launchd EPERM（CommandLineTools python3 无 FDA→换已授 FDA 的 python3.13 + HOME/PATH env，usclose 班先例）；② 执行体预建 loop_dir 触发 guard LOOP_SQLITE_GUARD_OUTPUT_PREEXISTING（exit 91·根因=执行体实现 bug，非守卫误报）；③ 午夜翻日丢交接（改跨日期扫描）+evidence 校验字段名错（改读 permission_guard.restored/write_bits_removed/mode 实值）。Mac 班改 5 分钟幂等轮询（Doctor 裁）。**最终验证**：09-16 00:24:34 PT Step 7 全链 success 落盘——四段全 0 · evidence status=verified · permission_guard mode 384→256(0o400)→384 restored（**守卫零弱化在 Mac 原生实证成立**）· report accepted · artifact updatedAt 09-04→09-16T07:25Z 停更 12 天恢复（Step 8 由 CC 场外补推）。触发方判证：result 落盘早于 Doctor 手动跑 login 4 秒指向 launchd 轮询，但 launchd stdout 每触发截断、终态不可判别——**机制层以今晚 09-16 班自然验证为准**。PRD 8 条已填 [?]+证据，独立审查 PASS_WITH_LIMITS（留痕失实一处已修正），✅ 归 Doctor。

**核验注记（2026-11-01 · 未参与实施的独立审核者落签 · 判据①adapter 移 Mac 原生〔Doctor 2026-09-15 裁方案①〕②生产班自然验证）**：实跑证据——① `mcp__cowork__list_artifacts` 现读：`eal-v3-event-transition` `updatedAt`＝`2026-10-31T00:55:55.322Z`（09-04 停更恢复后持续更新至最近收盘班 10-30，无复发）；② 实读 `brain/permanent/_scheduler_snapshot.json`（scheduler_snapshot.py 周更 · generated_at=2026-10-26T07:10:29-07:00）：`launchd.installed["com.eal.postevent-native"]` 存在 · `runtime.last_exit_code`＝`"0"` · `loaded`＝true · program=python3.13（FDA 解释器）· `stdout_path`＝`~/Library/Logs/eal-postevent-native-stdout.log`（追记③治本迁移已在装机件成立）· `tcc_suspect`/`staleness`/`consistency` 全空；③ 装机对拍：源件 `Event-Attribution-Ledger/调度/eal-post-event-native/com.eal.postevent-native.plist` 实算 sha12=`726fc102d26e` 与快照 `installed_sha12` 逐位一致；④ 生产班实件：`Database/宏观研究体系/EAL/eal-mac-handoff-20261030.result.json` 实读 `status="success"` · attempts_used=1 · 四段 exits 全 0 · `zero_write_evidence.status="verified"` · `permission_guard` mode 384→256→384 `restored=true`/`write_bits_removed=true`（守卫零弱化在 Mac 原生继续实证）；loop_dir `20261031T005517Z` 落盘后 38 秒 artifact updatedAt 即前进；10-22/10-28/10-29/10-30 连续四班 handoff+result 成对在盘。**限定**：snapshot 为 10-26 周更时点值（last_exit_code "0" 系该时点读数）；「持续更新」由 artifact 现读 updatedAt＋盘上连续 handoff 成对件共同支撑。

### [NOTE-20260911-002] risk.py 仓位函数赢面门排除低胜率高赔率机会（2026-09-11 VV 独立审计发现 · CC 实读确认）
**状态**：✅ 已修复（Doctor 2026-09-17 落签 · CC 代记——2026-09-16 问答板 5A Doctor 裁「①②③全采纳」→ 已实施：期望口径门 EV=p·b−(1−p) + 扰动稳健门（p±.05/b±20% 四角）+ 输入口径固化（p/b=持有期收益概率/赔率）+ 保留③（单票硬顶/止损上限/养家档）；测试 15/15 含旧版权威对拍（5 用例决策逐位一致）；独立复验 PASS_WITH_LIMITS〔缺陷 1 已修·B5 断言固化〕）
**优先级**：🟡 中
**硬证据/最小复现**：`infrastructure/risk.py` L53-58——`wf = winface if winface is not None else p`；`if wf < min_winface(0.60): return 0.0`。假设演示（VV）：40% 概率赚 30%、60% 概率亏 10%，期望 +6%，仅因 winface 40%<60% 判 0 仓。
**根因**：缺省 winface=p 把「胜率」当「赢面」门槛，未考虑赔率与期望；min_winface 0.60 硬门槛无回测锚。
**建议修法（候选）**: ① 门槛从胜率改为期望口径（p×b 加权）或对 p、赔率、损失做扰动后看动作是否仍胜出；② 半凯利输入应为所选持有期的收益概率/赔率，不能拿事件概率/六维分/来源置信度代入；③ 保留单票与账户风险预算（止损约束/单票上限/养家档仍有价值）。另注：止损价位不保证成交价（跳空/流动性），一般止损情景与无法按止损成交的压力情景应分开。
**预防门禁**: 仓位函数新增门槛参数必须附回测锚或扰动稳健性检验。
**来源**: 2026-09-11 VV 独立审计 4.3 节 · CC 实读 risk.py L53-62 一致

**追记（2026-09-16 晚场 · 5A 实施）**: 问答板 5A Doctor 裁「①②③全采纳」→ CC 实施（PRD `2026-09-16_risk赢面门改造_PRD.md`）：① 旧「winface<0.60 硬门槛」替换为期望口径门（EV≤0 → 0 仓）+ 扰动稳健门（四角 EV>0，fail-closed）；② docstring 固化 p/b=持有期收益概率/赔率口径 + p∈(0,1)/b>0 输入校验；③ 单票硬顶/止损上限/养家档全保留（显式 winface 仍经养家档，<0.60 → 观望 0 仓）。min_winface 参数保留接受但 superseded。全仓调用面 grep 0 命中（无消费者）。测试 `infrastructure/test_risk_position.py` 14/14：VV 反例 p=.4/b=3 → 10% 仓（旧 0）· 扰动不稳健/EV≤0/非法输入负向全拦 · 旧版权威对拍（/tmp 旧版函数实跑）5 用例决策逐位一致。git 命令贴 Doctor 终端（收尾合并块）。

**追记②（2026-09-16 深夜 · 独立复验）**: 未参与实施 subagent 独立复验 **PASS_WITH_LIMITS**（实跑重放：旧版公式独立重构对拍 5/5 逐位一致 · 测试 14/14）。缺陷 1（LOW·扰动门越界角静默排除）已修——p≤pert_p 时最不利角按不成立 fail-closed（B5 断言固化·复验后 15/15）；缺陷 2（早期返回无 binding 键·无消费方）维持现状留痕。✅ 归 Doctor。

### [NOTE-20260913-001] EAL 星空快照冻结×页面按日重锚 → 风险日报第三标签「星星在、流线空」5 天（2026-09-13 Doctor 报修 · 当日重建+挂班）
**状态**：✅ 已修复（2026-09-13 Doctor 目验通过落签 · CC 代记留痕；视觉层验收闭环）；eal-starfield-rebuild 班首跑待周一晚自然验证（机制层）
**优先级**：🟡 中（用户可见·不涉数据损坏）
**硬证据/最小复现**：旧快照内嵌 JSON candles 末根=2026-09-04；`starfield_view.js` `viewForDate` 每次打开按「美东今天」把 default/expected_session 重锚为最近已收盘交易日（`current=sessions.filter(d=>d<today).at(-1)`）；`render()` 中 `if(g.base!==null)` 守卫 K 线绘制，中心日收盘价缺失即「零轴与 K 线暂停绘制」、仅事件星渲染。机器复算：2026-09-13 打开锚定 09-11（旧快照无此日 candle）→ base=null → 空线，与 Doctor 症状一致；09-08 当天锚定 09-04（有 K 线）→ 当日视觉迭代正常，自洽。
**根因**：① 快照无任何重建机制（09-08 构建后冻结，refresh-risk-daily 班每日原样嵌入）；② 页面按日重锚 + 数据冻结 = 中心日必然缺 K 线。两因相乘；与 NOTE-20260911-001（数据链班 adapter 守卫停更）是**两个独立故障**，本故障不依赖那条修复。
**影响面**：risk-daily 第三标签自 09-09 起 5 天 K 线/零轴全空（仅事件星）。
**建议修法**：已执行——EXP-20260908-001-T 标准链重建（EAL_DOCUMENTS_ROOT 覆盖 + build 后对表：node test_starfield_view.js 26/0 + 锚定断言 + mtime 序）+ 新建 eal-starfield-rebuild 班（前置行情守卫 fail-visible：库内 MAX(trade_date)≠最近已收盘交易日即 skip 不重建；build 后单测+锚定断言对表）。
**预防门禁**：「按日重锚」类快照页面必须与数据更新同频（挂重建班）；重建班前置行情守卫，防数据链失败时产出坏快照。
**来源**：2026-09-13 会话（Doctor 报修 → CC 诊断+修复）· 旧件备份 EAL_STARFIELD.html.bak_20260913_pre_rebuild 已归档 Database/宏观研究体系/EAL/archive/

**追记（2026-09-14 · 班首跑核）**：eal-starfield-rebuild 首跑（18:16 PT）——exit 0 · verified · 单测 26/26 · 锚定断言过 · 守卫未误 skip（库 MAX=09-14）。**首跑暴露残留缺陷**：构建器截止日取「严格早于美东今天」，班 18:15 PT（=21:15 ET）运行时当日收盘永远进不了当晚快照 → 每日白天复现「星星在流线空」窗口（00:00 ET 至重建前）+ 09:08 risk-daily 嵌入落后快照。**Doctor 裁「班移 21:00 PT」（美东翻日后）→ cron 已改 0 21 * * 1-5（调度器回读生效）**；班 SKILL 无写死钟点、零漂移面。今晚 21:00 班首跑带当日收盘、明早 risk-daily 嵌入即自然验证（机制层验收）。

**追记②（2026-09-16 深夜 · 机制层闭环）**：21:00 时点班连续第二晚实跑——09-16 21:03 重建完成（generated_at 04:02:53Z · market_as_of=09-16 实读 · candle 含 09-16 OHLC · 视觉迭代新源码首跑：hover-info 15/tag-above 2/star-label 0/旧方向定位 0 残留）——「当日收盘进当晚快照」机制层验收闭环；明早 09:08 refresh-risk-daily 班嵌入即端到端（消费端自然验证）。

### [NOTE-20260916-001] 班会话卡死文件删除授权待批 → 整班停摆（后台班无人值守死锁）
**状态**: ✅ 已修复（2026-11-01 · Doctor 裁 4A 验收通过：观察期 6 周无复发+结构修复已核 · 未参与实施的审核者代签）
**优先级**: 🟡 中
**硬证据/最小复现**: 2026-09-16 17:44 班 Step 1 行情写库 attempt 1 命中挂载瞬断（commit disk I/O error · 与 09-15 同款 · 挂载瞬断第二次复发）→ 班自验主库完好（SHA 不变·integrity ok）→ 计划「清理两件本轮 staging 残留后重试」→ 调用 `allow_cowork_file_delete` 申请删除授权 → **无人在场批准、会话 idle 卡死** → Step 2-8 全未执行（无 sealed/交接清单/shift-log/artifact 推送）。launchd Mac 轮询整晚「no unconsumed handoff」空转（launchd-stdout 实读）。班会话转录实读（local_225aa4c9）末条=删除授权调用、无结果返回。
**根因**: ① 挂载瞬断（白名单根因 · 09-15/09-16 连续复发）；② 班清理 staging 残留依赖「删除授权」交互——后台班无人在场即死锁，无超时降级路径。
**影响面**: EAL v3 artifact 今日未更新（updatedAt 仍 09-16T07:25Z 昨晨补救版）；X1 机制层终验顺延；班会话残留 idle 待批态。DB 行情缺口被 usdjpy-15 heartbeat 18:31:57 全量采集掩盖（SPY/QQQ 等 fetched_at 实读=18:31:57 · trade_date=09-16 已在库）——**数据在、链没走**。
**建议修法（候选·待裁）**: ① 班 SKILL 白名单加「staging 残留不清除、直接重试」或残留清理改走 /tmp 规避挂载删除授权（prompt 改动走 Doctor 终端 SHA 往返）；② 挂载层删除授权常驻化（allow_cowork_file_delete 会话内生效——调度班每场新会话是否失效待核）；③ 班失败自动重跑机制。
**预防门禁**: 调度班流程凡含「需交互授权」步骤，必须有无人值守降级路径（跳过/超时/改道），否则上调度前算阻塞缺陷。
**来源**: 2026-09-16 晚场 CC 实读（班会话转录 · launchd-stdout · DB fetched_at）· 残留清理经 Doctor 裁
**追记（2026-09-16 晚场）**: Doctor 裁「CC 清残留·明晚班自然验证」——残留两件已清（删除授权+rm 实跑 · 主库 integrity ok 复验）；PRD adapter 迁 Mac X1 机制层终验顺延 09-17 班；本条目修复方案待 Doctor 裁。
**追记（2026-09-18 晚场 · 修法裁定 + 跨班同族 · CC 实读）**: Doctor 裁修法①（AskUserQuestion 两题全选推荐：修法①「改班 SKILL 去交互」+ 范围「普查+修同族」）。**根因复核（读脚本源码）**：`update_attribution_db.py` 的 staging 名含 pid/随机串（`.{target}.next-{pid}` L406、`attribution-inc-<random>.db` L426，均 `dir=target.parent`），锁为 `fcntl.flock(LOCK_EX|LOCK_NB)` 咨询锁（L420-424，**进程退出即释放**）⇒ **残留不阻塞重试**，「删残留再重试」系班自由裁量自加动作、非流程必需（同班 Steps 2/6 早已用「保留 failed attempt + fresh 重试」模式）。**实证**：2026-09-14 孤儿四项（`attribution-inc-7r2yovwk.db-journal`、`.fuse_hidden0000001000000001` 37MB、`.cc-write-probe-20260914.sqlite` + journal）在盘逾四日，其后的 09-15/09-17/09-18 三班照常跑通。**跨班同族**：`refresh-asset-dashboard`（每日 11:40 班）SKILL L51 把 `allow_cowork_file_delete` 写在**正常路径**上（conch 清空 rm 被拦时的兜底）——同款死锁、尚未发作，本轮一并修。**24 班普查（只读）**：`request_cowork_directory` 用于 10 个班且长期日更正常（实证不阻塞，不列隐患）；`allow_cowork_file_delete` 仅上述 1 处；`present_files` 2 处、`update_scheduled_task` 2 处未观测到阻塞（标**未核**）；`refresh-risk-daily` L25 与 `us-close-backfill` L21 早已用「/tmp 副本整库覆写回挂载、不用 rename/unlink」的设计规避同类问题（既有正解先例）。**交付**：staging 两份落 `~/Documents/_staging_skill_{event-attribution-watch,refresh-asset-dashboard}_2026-09-18_SKILL.md`（SHA `88018f86…` / `4b900c32…`），修法＝硬纪律加「不得调用任何需人工批准的工具」+ Step 1 写明「保留残留、fresh 重试、严禁班内删除」+ 失败循环白名单/禁止自修各补一条；应用走 Doctor 终端 sha 对拍 → cp → 复验 → rsync 镜像刷新。**应升格通用教训候选**（跨班出现，按 GOTCHAS 合同⑤登记；升格归 Doctor 裁）：**调度班的不动点应是「班内零交互」**——凡需人工批准的工具在无人值守班一律不得调用，改为留证据＋停班＋贴命令。
**追记二（2026-09-18 23:09 PT · 应用与终封 · Doctor 终端实跑 + CC 实读）**: 应用完成六步——① 对拍 store 现文 = 本仓镜像（`cacf0b6f…`/`2e5dedf4…`，**镜像未滞后**）；② 备份 `SKILL.md.bak_20260918_preDeadlockFix` 后 cp；③ store 复验 = staging SHA（`88018f86…`/`4b900c32…`）；④ rsync 镜像刷新，**清单含一项未预告的 `refresh-risk-daily/SKILL.md`**——store 侧 09-17 10:26 的更新一直未回流镜像，本轮顺带补齐；方向 store→mirror，无镜像侧待应用改动被覆盖；该班刷新后重扫：`allow_cowork_file_delete` 0 命中、L25「不支持 unlink」铁律仍在，**普查结论不受影响**；⑤ 终封 24 班全 OK；⑥ staging 两份归档 `brain/archived/staging_2026-09-18/`（SHA 与已应用件逐字节一致，归档不删）。**全库复扫**：`allow_cowork_file_delete` 现仅存两句**禁令**（EAL 班 L19 无人值守纪律 / 海螺班 L51），**实际调用点归零**。**未闭项**：终验须等一次真实挂载盘 I/O 失败自然发生（届时班应以 fresh attempt 重跑并保留残留）；在此之前状态为 🔄 已修待验，不落 ✅。

**验收注记（2026-11-01 · 未参与实施的独立审核者落签 · 判据=修法①应用+观察期+交互调用点归零）**：实读证据——① 修法①在盘：`references/scheduled-live-mirror/live/event-attribution-watch/SKILL.md` L19「无人值守纪律：不得调用任何需要人工批准的工具」与同族 `refresh-asset-dashboard/SKILL.md` L51 禁令在场；Documents 侧全库复扫班 SKILL 仅存两句禁令、实际调用点归零（Gateway store 侧本沙箱不可直读，以 live 镜像＋条目追记二双端 SHA 记录交叉核）；② 观察期：`permanent/_scheduler_snapshot.json`（as-of 2026-10-26 周更快照）`launchd.installed["com.eal.postevent-native"].runtime.last_exit_code`＝`"0"`；artifact `eal-v3-event-transition` updatedAt＝`2026-10-31T00:55:55Z`（修法应用 2026-09-18 后持续更新、观察期满 6 周）。

### [NOTE-20260918-001] launchd Mac agent 打不开带 `com.apple.macl` 的日志文件 → spawn 前被拒（EX_CONFIG 78）→ 数据链班 Step 7 交接停摆 2 天（2026-09-18 CC 诊断 · Doctor 终端执行 · 应升格通用教训）
**状态**: ✅ 已修复（2026-11-01 独立核验落签：端到端自然验证成立——artifact `eal-v3-event-transition` 自 2026-09-19T05:26:29.911Z 推进后持续更新至 2026-10-31T00:55:55Z · launchd `com.eal.postevent-native` last_exit_code="0" · 证据与限定见条目尾部核验注记）
**优先级**: 🔴 高
**硬证据/最小复现**:
- 09-17 17:44 班 Steps 1–6 全过、Step 7 轮询 60 分钟未取到 result → artifact 未推（fail-closed）；`eal-v3-event-transition` artifact updatedAt 停 `2026-09-16T07:25:23Z`。
- `launchctl print gui/501/com.eal.postevent-native`：`state = not running` · `runs = 421`（12:52）→ **422**（12:59）· `last exit code = 78: EX_CONFIG` · `properties = inferred program | managed LWCR | has LWCR` → **每 300 秒被点火，却无进程、零 stdout、零 stderr**。
- 时间分界：Mac `kern.boottime` = **2026-09-17 01:46:15**；stdout 末行 = **01:43:30**。
- A/B 四探针：P1（stdio→/tmp）退出 0 · P2（stdio 同名目录**新文件**）退出 0 · **P4（stdio→两个已存在的旧文件）→ `Bootstrap failed: 5: Input/output error`**。
- xattr 体检：`launchd-stdout.log` / `launchd-stderr.log` 各带 **`com.apple.macl` 72B**；同目录 plist/FORMAT.md 只带 `com.apple.provenance`（该 plist 加载正常 → provenance 无害）。
- 修复实况：两件改名留档 → bootout/bootstrap + kickstart → `last exit code = 0` · stdout `SUCCESS on attempt 1; loop_dir=…20260918T201403Z` · `eal-mac-handoff-20260917.result.json`（878B · 四段 exits 全 0 · permission_guard restored）。
**根因（机制层推断）**: 两个日志文件被走过 TCC 授权的进程碰过 → 挂上 `com.apple.macl`（记录「哪些进程可访问该文件」）→ 09-17 01:46 重启令 TCC 重评、launchd 不在名单内 → launchd 在 spawn 前 open 这两个路径失败（**append 到旧文件 ≠ 创建新文件，两条代码路径**）→ 直接拒绝启动，只留 EX_CONFIG(78)。
**排除项（均为实测）**: 解释器签名有效（PSF Developer ID · valid on disk · satisfies its Designated Requirement）；非 `launchctl` disabled（`print-disabled` 无记录）；系统日志无 TCC 拒绝；脚本自身只返回 0/2（`run_step7_native.py` L81 `return 2`，全文无 78 / `os.EX_CONFIG`）；**单纯 bootout/bootstrap 重挂不能修复**（已实测仍 78）；亦非"GUI 未登录"（烛照仓 09-17 02:37 仍有 Mac 侧 git 写入）。
**影响面**: EAL v3 数据链 2 日 artifact 未更新 · Step 7 Mac 交接停摆约 35 小时；**同族 `com.zhuzhao.usclose` / `com.zhuzhao.marketdata` 最后退出码同为 78**（usclose 09-17 14:00 班未跑；09-17 14:35 补数看门狗班曾独立报警但未进 Doctor 视野）。
**建议修法**: ① 已执行——两个 macl 日志件改名让 launchd 重建（`.bak_20260918_macl` 留档）；② **治本提案**：stdio 路径迁出 `~/Documents`（TCC 保护区）至 `~/Library/Logs/eal/`（P1 已证类 /tmp 路径可用）——但班自身诊断在读该路径，迁路径须同步改班 SKILL（Doctor 终端 SHA 往返），**未动**；③ 同族两件按同法处置（跨项目，待 Doctor 授权）。
**预防门禁**: ① launchd job 的 stdio 路径**不得放在 TCC 保护目录**（Documents/Desktop/Downloads），放 TCC 外；② 增设「Mac 侧班停摆」超时告警——本次停摆 ~18 小时才被班发现、~35 小时才被人看到；③ 班诊断必须能读**本体**证据：本轮实测 session transcript 与 launchd stdout 均可达，「沙箱读不到班会话转录」的旧判断是错的。
**来源**: 2026-09-18 /resume 起手（Doctor 插话点名）→ CC 四轮现场诊断 + Doctor Mac 终端执行；旧日志留档 `launchd-{stdout,stderr}.log.bak_20260918_macl`
**升格建议**: **应升格通用教训**——跨项目复发面明确（三件同解释器 launchd job 同病）；且属「silent stall」族，与 NOTE-20260916-001 同属 Mac 边界静默停摆，两日两起。
**追记（2026-09-18 13:20 PT · 300 秒心跳复核 · CC 实读）**: 修复后循环成立——首次运行 `13:14:04.419`（kickstart 强制）→ 第二次 `13:19:04.562`（**整 +300.1 秒**），新 stdout 2 行 / 199B，第二行 `[20260918] no unconsumed handoff; nothing to do`（无事可做时干净退出、非空转错误）。**机制层闭环**；端到端仍待今晚 17:43 班 Step 8 推 artifact（updatedAt 应由 `2026-09-16T07:25:23Z` 前进）。
**追记②（2026-09-18 22:28 PT · 端到端闭环 · CC 实读）**: 首次真实班次全链无人值守跑通——22:19–22:21 Steps 2–6（封存→日历→config→shadow）→ **22:22 落 `eal-mac-handoff-20260918.json`（1191B）** → **22:24:23 Mac agent 消费成功**（`attempt 1` · 四段 exits 全 0 · `zero_write_evidence.permission_guard` restored=true / write_bits_removed=true · loop_dir `eal-post-event-loop-20260919T052421Z`）→ **22:26:29 artifact 已推**：`eal-v3-event-transition` updatedAt `2026-09-16T07:25:23.496Z` → **`2026-09-19T05:26:29.911Z`**（+2 日停更终止）。Mac agent 心跳自 13:19 起 9 小时零中断（stdout 110 行）。同批处置同族两件：`com.zhuzhao.usclose`（14:00 班 `全部完成 · 无 ❌` · us_anchor_daily 20260918 推进 **19/19** · intl_index 美股腿 **5/5** · 落后 0 天）· `com.zhuzhao.marketdata`（待 09-19 02:30 自然验）。**遗留未核**：今晚班前置段较 09-17 慢 3 小时 12 分（Step 2 封存 22:19 vs 19:07），待 shift-log 落盘追因。
**追记③（2026-09-18 22:52 PT · 治本迁移已部署 · CC 起草 + Doctor 终端执行）**: stdio 治本迁移完成——源件 `com.eal.postevent-native.plist` 两条 stdio 路径由调度目录（`~/Documents` TCC 区内）迁至 **`~/Library/Logs/eal-postevent-native-{stdout,stderr}.log`**（新 SHA `235e84d0258520f5263a880ed16a9024f7fb7dd4585dae8f3ccc7c314404f295` · `plutil -lint` OK）；装机件同步（双端 SHA 一致）+ bootout/bootstrap + kickstart。**验收四条全中**：`print` 两路径变更 · `last exit code=0` · 新日志文件生成（stdout 48B @22:52）· **`xattr -l` 无输出、`ls -la` 无 `@`（旧件为 `-rw-r--r--@` + `com.apple.macl 72`，一正一反即治本成立的直接证据）** · tail 为正常轮询行。配套：`FORMAT.md` 补新址段并订正自相矛盾的「每日 18:35 PT」（实为 StartInterval 300）· `.gitignore` 旧行转 legacy 块并**补上一直漏 ignore 的 stderr** · `shift-root-cause-20260917.md` 顶部加迁移指针。**残余暴露面（本批未堵）**：脚本自身对 `~/Documents/.../EAL/` 的文件访问仍依赖 FDA 解释器，同属「授权随系统更新失效」族——但其失败会写 stderr、可诊断，非静默 78。**回退点**：四个 `*.bak_20260918_pre_logmove`。

**追记④（2026-09-18 23:05 PT · 同族三件治本迁移「源件」已改 · Doctor 批 · CC 实施；装机未跑）**: 按追记③同法处置同族三件——`com.zhuzhao.usclose` / `com.zhuzhao.marketdata`（`烛照九阴/ops/`）+ `com.lunarabbit.morning-post`（Codex 树 · 休眠 fallback）。stdio 由 TCC 区内的调度目录迁至 **`~/Library/Logs/com.zhuzhao.{usclose,marketdata}-{stdout,stderr}.log`** 与 **`com.lunarabbit.morning-post-{stdout,stderr}.log`**；四份备份 `*.bak_20260918_pre_logmove`（三 plist + `ops/README_launchd.md`）。**自校**：三 plist `plistlib.load` 全过 · 「保护区内 stdio 引用数」0 · `ops/README_launchd.md` 落地状态表 + 新增 TCC 铁律段已同步。**装机（cp → LaunchAgents + bootout/bootstrap）未跑**——调度变更归 Doctor 终端，命令已贴。**跨项目提示**：morning-post 另有一处**独立缺陷未修**（顶层程序是 `/bin/bash` 无 FDA，而脚本与 WorkingDirectory 均在 `~/Documents` 内）——已在 plist 注释内标注待裁，未擅自改。
**追记⑤（2026-09-18 23:05 PT · 停摆实况精确化 + 一条时点订正）**:
- **⛔ 订正追记②**：其写「`com.zhuzhao.marketdata` 待 **09-19 02:30** 自然验」**有误**——该班 `StartCalendarInterval` 为 **Weekday 1-5 @02:30**，09-19 是周六（Weekday 6）**根本不会点火**。修复后首次自然验证应为 **09-21（周一）02:30**。usclose 同理为 **09-21（周一）14:00**。
- **停摆实况（CC 实读仓内自己指定的两个状态源，非计数器）**：`ops/.last_run_status` = **`OK 2026-09-16 02:31:05`** → marketdata **缺 09-17、09-18 两次排期（连停两天）**；`ops/.last_run_status_usclose` = **`OK 2026-09-18 14:00:26`**（改名修复后当日 14:00 已恢复，stdout 1696B、`全部完成 · 无 ❌`、us_anchor 19/19 推进 20260918、stderr 0B）。脚本自管日志佐证：`mac_marketdata_20260916.log` 为末件、`mac_usclose_20260917.log` **缺失**。
- **数据影响（实读 market_data.db）**：`stock_daily`/`daily_market`/`intl_index_daily`/`cn_index_daily`/`theme_etf_daily`/`market_amount_daily`/`limit_list_daily`/`ipo_daily` **均到 20260918，主数据无缺口**（Cowork 句芒班按设计兜住）。**两处待核**：`margin_daily` 与 `margin_guarantee_ratio` 停在 **20260915**（最后写入 09-16 09:30）、`north_flow` 停 20260917 —— **是否与本次停摆相关本场未核**（两融本身有源端 T+1 延迟的可能），不得据此归因。

**核验注记（2026-11-01 · 未参与实施的独立审核者落签 · 判据=端到端班 Step 8 推 artifact 自然验证）**：实跑证据——① `mcp__cowork__list_artifacts` 现读：`eal-v3-event-transition` `updatedAt`＝`2026-10-31T00:55:55.322Z`（2026-09-18 之后持续更新至最近收盘班 10-30；条目追记②已记 2026-09-18 22:26 端到端首闭环 updatedAt→`2026-09-19T05:26:29.911Z`）；② 实读 `brain/permanent/_scheduler_snapshot.json`（as-of 2026-10-26 快照）：`com.eal.postevent-native` `runtime.last_exit_code`＝`"0"` · stdio 已装机于 `~/Library/Logs/`（追记③治本迁移成立）· `tcc_suspect` 空；③ 生产班实件：`Database/宏观研究体系/EAL/eal-mac-handoff-20261030.result.json` 实读四段 exits 全 0 · `zero_write_evidence.status="verified"`；loop_dir `20261031T005517Z` 落盘后 38 秒 artifact updatedAt 前进；10-22/10-28/10-29/10-30 连续四班 handoff+result 成对在盘。**限定**：snapshot 为 10-26 周更时点值。

### [NOTE-20261203-001] 回测预注册没写明「缺观测日怎么记」，实现时默认记成非事件——对照组被稀释、接近显著的印象部分来自这批日子（2026-12-03 · BT-28 独立复核发现 · CC 登记）

**状态**: ✅ 已修复（2026-12-04 未参与实施的独立复验 PASS（附限制）· python3 -B bt28_rerun_missing.py old/missing/missing_merge 在临时副本实跑三次 exit 0、三份 json 与盘上实施者产物逐字节相同（cmp）；old 口径与原 results.json 的 meta 原字段/families/baseline_mom5_pos/uncond 全等，原 bt28.py 临时重跑亦与 results.json 逐字节相同；缺失规则＝本条建议修法（缺快照 21 日与首份快照日 20260610 记缺失，有效观测 95；批量日 3 个），非交易日快照 12 份并入作敏感性；对比文四族 max|t|/择优 p/Holm/控动量 p（主、参考口径）与四个关键格逐项对 json 无差，追溯层两口径全等；复核者 0.35 已对账：仅把首份快照日改回非事件即复现 D 族 p=0.350、t −2.52（A 0.092），差异全由首日处理造成；复核者 A 族 0.050/Holm 0.20 在原口径＋并入下复现；判定取格已对账：A、C 族全部格事件日<20、B 族全部格≥20，判定与取哪格无关，D 族最大格（转暗·1 日，35 日）在新旧口径相同；market_data.db 以 mode=ro 打开、脚本无网络调用，bt28.py/results.json/panel.json/预注册.md SHA 未变 · 限制：B 族两处改动按「交易日且非批量日的快照」计「此前全部快照」与「5 份快照前」，未计 12 份非交易日快照与批量日快照，对比文称「预注册原文」略过；按全部 111 份快照的字面口径复算 B 族择优 p=0.675（重跑 0.775），判定仍未证实；回测报告正文仍未加指向重跑的注）（原：**状态**: 🔄 已修待验（2026-12-04 Doctor 问答板 9A/10A · 已按「缺观测记缺失」重跑一次：缺快照的 21 个交易日与首份快照日记缺失，B 族在途按快照取值、批量日记缺失、「较 5 份快照前」按快照计；新脚本 `bt28_rerun_missing.py`，结果 `outputs/results_rerun_missing_2026-12-04.json`，对比文 `BT28_重跑_缺观测记缺失_2026-12-04.md`，原结果未动 · 证据：old 口径回归与原 results.json 三段全等；重跑 exit 0；闸下判定不变（A 样本不足、B 未证实、C 样本不足、D 未证实，无一过闸）；当时可知层主口径择优 p：A 0.067→0.108（Holm 0.267→0.433）、D 0.075→0.325（Holm 0.267→0.975），课件转暗次日 t −3.36→−2.50；回测报告正文尚未加指向重跑的注 · 待未参与实施者独立复验）（原：**状态**: ⚠️ 已知风险（2026-12-03；本件未改口径重跑，闸下结论不变；是否按改记缺失重跑待 Doctor 定）））
**触发/硬证据**: BT-28（Gap 信号对科创50）当时可知层用逐日快照建事件序列。首份快照之后 120 个交易日里 21 个没有快照，`bt28.py` 把它们记为「非事件」；12 份落在非交易日的快照上的事件被直接丢弃。独立复核改记缺失后，课件族择优 p 由 0.075 变为 0.35，「课件转暗」次日一格的 t 由 −3.36 变为 −2.52；把非交易日快照事件并入前一交易日后，渊图一段兑现族择优 p 由 0.067 变为 0.050（Holm 0.20）。同批还有：B 族在途序列未按预注册在批量日记缺失、「较 5 份快照前」实现成「较 5 个交易日前」；信号类型取自现库而非当时快照。
**根因**: 预注册只登记了信号取值、收益口径和检验，没有登记观测缺口（缺快照日、非交易日快照、首份快照日）的处理；实现时的默认做法成了事后选择。
**影响面**: `剑酒青丘/research/BT28_Gap信号对科创50预测力_2026-12-03/`（`build_panel.py`、`bt28.py`、报告 §八）。凡用逐日快照或班产物重建「当时可知」序列的回测都有同样缺口。
**建议修法**: 重跑时把缺快照日与首份快照日记缺失、非交易日快照事件并入前一交易日，并把两种记法都报出来。
**预防门禁**: 预注册必须写明三件事——没有观测的日子记缺失还是记零、落在非交易日的观测归到哪一天、类型标签取当时值还是现值；实现后先对照预注册逐条核，再对接收益。
**来源**: 2026-12-03 Code 标签 BT-28 回测场，未参与实施的子代理复核报告（PASS_WITH_LIMITS）。

### [NOTE-20261203-002] 行情库 `updated_at` 是 UTC，不是北京时间——两处把 12:56:28 读成北京时间，差点把一次人工补跑判成未知写者（2026-12-03 · CC 登记）
**状态**: 📌 常驻（2026-12-03 未参与实施的审核 subagent 核为非缺陷、属使用纪律：`market_data.db` 20 张表中 12 张的 `updated_at` 用 `DEFAULT CURRENT_TIMESTAMP`（UTC）——cn_index_daily、daily_market、intl_index_daily、ipo_daily、limit_list_daily、margin_daily、margin_guarantee_ratio、market_amount_daily、north_flow、theme_etf_daily、us_anchor_daily、_deprecated_fx_daily_20260717；例外：`fred_ust_daily` 默认 `datetime('now','localtime')`（本机 PST）；`intl_index_daily` 的 KR_HYNIX/KR_SAMSUNG 240 行由 `烛照九阴/scripts/fetch_kr_stocks.py:90` 显式写本机时间、带 T 格式（另登 烛照九阴 NOTE-20261204-001）；`north_flow` 有 5 行标签值、1 行 NULL、1 行 T 格式。读之前先看建表默认值和值的格式 · 90 天复核 2027-03-03）（原：⚠️ 已知风险）
**优先级**: 🟢 低
**触发**: 2026-12-03 写者收敛第二步复验。`margin_daily` 中 20260930 一行的 `updated_at` 是 `2026-12-03 12:56:28`。复验子任务和 GAI 会话都把它读成北京时间：子任务据此推断有「不在名单里的写者」，GAI 会话把它换算成 04:56 PST（北京时间 12:56 实为 12-02 20:56 PST）。
**硬证据/最小复现**: `margin_daily` 建表语句里是 `updated_at DATETIME DEFAULT CURRENT_TIMESTAMP`；SQLite 的 `CURRENT_TIMESTAMP` 返回 UTC。12:56:28Z 即 04:56:28 PST，与库文件修改时间 `2026-12-03 04:56:28 PST` 完全一致；写入实为 Doctor 终端补跑 `fetch_margin.py --from 20260930 --to 20260930`（见 [[风险日报/GOTCHAS]] NOTE-20261118-001）。
**根因**: 列值不带时区；行情库的 `trade_date` 按北京交易日计，读的人容易顺手把同表的时间戳也当北京时间。
**影响面**: `market_data.db` 中用 `DEFAULT CURRENT_TIMESTAMP` 的各表（未逐表核，`margin_daily` 已核）；凡用 `updated_at` 判写入时点、追查写者、对表计时的场合。
**建议修法**: 不改库。读 `updated_at` 时按 UTC 换算；写进记录时标注 `Z` 或 UTC。
**预防门禁**: 拿 `updated_at` 判时点之前，先看建表语句的默认值，再和库文件修改时间对一次表。
**来源**: 2026-12-03 Code 标签写者收敛第二步会话，/save 分拣经 Doctor 勾选写入。

### [NOTE-20261204-001] `event_factors/collect.py` 先拷上游再查守卫：守卫失败后 dest 留半成品，同 dest 重跑报 `SNAPSHOT_ALREADY_EXISTS`
**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · `collect.py` 的 `collect_local` 改两阶段：7 个上游文件先读入内存、全部守卫跑完再写，写入用 `xb` 独占创建，写入阶段异常只回滚本轮新建的文件与空目录；`test_collect.py` 13/13（普通与 -O），换回旧 `collect_local` 6 项失败，复验员另手工注入写入失败三场景回滚正确；风险日报 data/alarm 184 文件与 EAL 库前后哈希一致；备份 `tools/event_factors/_bak/collect.py.bak_2026-12-04_collect-rollback`；限：「upstream 由本轮新建后写入失败」一路未持久化成测试；多错并存时先报出的错误码顺序有变，退出码同为 2）（原：⚠️ 已知风险）
**优先级**: 🟢 低
**触发**: 2026-12-03 风险日报沿用标记并入后，未参与实施的 subagent 复验下游行为。
**硬证据/最小复现**: 在临时目录把风险日报快照打上沿用标记后跑 `collect_local`：抛 `InputError: NARRATIVE_INVALID`、CLI 捕获后 exit 2；dest/upstream 已留 8 个文件，同一 dest 重跑报 `SNAPSHOT_ALREADY_EXISTS:events`（复验员实跑）。
**根因**: 拷贝在前、叙事守卫在后，失败不回滚。
**影响面**: 风险日报沿用日（复核被拒、证据到期、评估满四天）手动跑 collect 会失败并留残件，需人工清理或换 dest。
**建议修法**: 守卫前移到拷贝之前，或失败时删除本轮已拷文件。
**预防门禁**: 多步落盘的入口，校验先于写入；写入失败要回滚。
**来源**: 2026-12-03 GAI 错题本场·风险日报 7A 并入复验（PASS_WITH_LIMITS 限制 3）。

### [NOTE-20261204-002] 事件因子冻结链两处哈希失配：`collect.py` 与 intake 冻结输入的 envelope/sources 早已和登记不符，intake 与 enrichment 校验会挡
**状态**: ✅ 已修复（2026-12-04 冻结链专场 · Doctor 裁「B 独立精确绑定」 · 未参与实施的独立复验 PASS_WITH_LIMITS 落签：三层校验 14 项与五组测试复跑一致，约 35 个篡改负例经真实 CLI 均 exit 2 且不出结果，三份封存索引与盘面 39／31／198 文件逐一相符；限：`rebind.py`、`transmission.py` 自身不在任何保护表内，须靠 git 作外部锚；第三版 `verification.json` 与 transmission `input_index.json` 字节无外部登记；三个交付核验脚本另见 NOTE-20261204-005；下文「两个目录仍待纳入 git」已过时，intake、enrichment 输入已在提交 `5d0162d`，现未跟踪的是 `tools/event_factors/` 多数文件、继任登记目录、transmission 输入与三份输出）：封存登记与已验收输出一字未动；新增 `versions/EVENT_FACTOR_REBIND_20261204/runtime_bindings.json`（sha `227a19f2…`，固定在 `tools/event_factors/rebind.py`）登记 5 个文件的「封存 sha → 现行 sha」并存原版，`enrich.py`、`transmission.py` 的保护文件校验改为只接受封存值或登记的精确继任值。自验：三层 verify/as_of 六项通过；普通与 -O 下 test_intake 33、test_collect 13、test_enrich 43、test_transmission 55、test_rebind 18（含篡改负例与 3 次真实 CLI）。限：三个 `.cjs` 页面测试沙箱内 Chrome 起不来未跑成；三个交付核验脚本未接入继任登记，现先报代码绑定，其后才是旧路径与现行文档漂移，未处理（NOTE-20261204-005）。详见项目 `迭代记录.md` 2026-12-04 条。（原：⚠️ 已知风险（收窄为一处·2026-12-03 夜）：intake 层已修好——envelope/sources 还原原字节，sha 回到登记值，`intake.verify_inputs` 与 `intake.as_of` 均 OK。曾在 parent.json 重新登记 collect.py，独立复验判 FAIL：enrichment input_index 字节一变，enrichment 输出的 `input_sha256` 与 transmission 封存的 `parent_input_index_sha256` 跟着断，报 `RESULT_INPUT_BINDING` 和 `PARENT_INPUT_BINDING`。Doctor 选「退回重登记、存档原版」：两份 enrichment 登记已退回原字节，index sha 回到 6c884c92，等于 transmission 登记值；已验收输出一字不动。原版 collect.py 用今天修改前的备份做反向路径替换，逐字节复原为 04be09a4，存档于 `inputs/_bak/collect.py.bak_2026-12-04_registered-04be09a4`。现在链上只剩一处已知失配：在用 collect.py 已合法演进（迁移路径＋两阶段回滚），enrich、transmission 的 verify/as_of 报 `PROTECTED_FILE_CHANGED:collect.py`。要让这条链重新跑通，按重冻另开一场。两个目录仍待纳入 git。（原：⚠️ 已知风险（2026-12-04 登记；未改登记、未重冻）））
**优先级**: 🟡 中
**触发**: 2026-12-03 修 NOTE-20261204-001 时实施者发现，未参与实施的复验者只读核实。
**硬证据/最小复现**: (a) `inputs/event_factor_enrichment_20261113/parent.json`（mtime 11-13 22:15）的 `protected_files` 登记 `collect.py` 为 `04be09a4…`，修复前盘上已是 `bfecda73…`（mtime 2026-11-17 04:31），现为 `5f4f282a…`；`enrich.py:113`、`transmission.py:55` 均校验此表。(b) `inputs/event_factor_intake_20261113/input_index.json` 登记 `upstream/envelope.json` `d4e5042d…`、`upstream/sources.json` `925d6a62…`，实测 `bcc66f8d…`、`7b0b40ca…`，两文件 mtime 同为 11-17 04:31（同目录其余 11-13 21:07）；进程内调 `intake.build(DEFAULT_INPUT)` 抛 `InputError INPUT_SHA:upstream/envelope.json`。两目录均未进 git，无历史可查。
**根因（推断，无迁移前副本可 diff）**: 11-17 04:31 与「风险日报迁入 Financial」路径迁移同刻（`brain/logs/2026-11/2026-11-17-EAL整理与Financial项目整理.md`），迁移批量改写了路径但没有重新登记哈希。
**影响面**: intake、enrichment、transmission 的冻结链校验在当前盘面会失败；冻结件已不是 11-13 封存时的字节。
**建议修法**: 二选一归 Doctor：重新登记哈希（承认迁移后的字节为新冻结版）或从源头重新冻结；同时把这两个目录纳入 git，免得再无痕漂移。
**预防门禁**: 批量迁移路径时，凡带哈希登记的冻结目录要列入影响面，改完重算登记或显式记作失效。
**来源**: 2026-12-03 GAI 错题本积压续场（NOTE-20261204-001 实施与复验）。

### [NOTE-20261204-003] `test_intake.py` 是时间炸弹：用当前时钟做 computed_at，却断言 first_live_open 固定为 2026-11-16
**状态**: ✅ 已修复（2026-12-04 冻结链专场 · 未参与实施的独立复验落签：固定值与首批 `input_index.json` 的 `sealed_at_utc` 逐字相同，原版在隔离副本按当日时钟复现 32 过 1 败、现行版 33/33）：`test_intake.py` 以首批输入封存时刻 `2026-11-14T05:25:50.744477+00:00` 作 `computed_at`，普通与 -O 各 33/33；改后 sha `cdce5e19…` 已进继任登记（见 NOTE-20261204-002），原版存 `versions/EVENT_FACTOR_REBIND_20261204/originals/test_intake.py`。整秒 `05:25:50Z` 早于封存时刻，实跑报 `COMPUTED_BEFORE_INPUT`，故用带微秒的值。（原：⚠️ 已知风险（2026-12-04 登记；未改测试））
**优先级**: 🟢 低
**触发**: 2026-12-03 夜还原冻结件后跑 `tools/event_factors/test_intake.py`。
**硬证据/最小复现**: 32 过 1 败，失败项「真实发布时钟、微软跨日与A股首日」报 `InputError:LIVE_FIRST_SESSION`。`test_intake.py:43` 调 `intake.build(intake.DEFAULT_INPUT)` 时没有传 computed_at，`intake.py:293` 的 `first_live_open` 由 `first_session(clock, …)` 按当前时钟算出；`test_intake.py:90` 却写死期望 `'2026-11-16'`（实读）。
**根因（推断，待复验确认）**: 测试写于 11-13/14，当时下一个 A 股交易日正是 11-16；之后不论冻结件是否完好，这条测试都会失败。
**影响面**: intake 回归测试长期一红，可能掩盖真正的新失败。产物不受影响。
**建议修法**: 测试里给 `build` 固定 `computed_at`（取封存时刻 2026-11-14T05:25:50Z），或改成断言「first_live_open ≥ computed_at 所在日的下一交易日」。
**预防门禁**: 断言固定日期的测试必须固定时钟。
**追记 2026-12-04（fix-all 场 · 未改测试）**: Doctor 问答板 6A 选「修：固定 computed_at」，动手前实读发现 `tools/event_factors/test_intake.py` 登记在 `inputs/event_factor_enrichment_20261113/parent.json` 的 `protected_files`（sha `0c1e7d3b…`，`outputs/…/verification.json` 同值）。改它会让 enrich、transmission 的校验多报一处 `PROTECTED_FILE_CHANGED`，与 NOTE-20261204-002 同性质。这一点问答板上没有写明，属实施前提变化，本场未动，交回 Doctor 定：并入冻结链重冻专场一起改并重登记，或另放一份不在登记内的测试。**Doctor 2026-12-04 裁：并入冻结链重冻专场**（与 NOTE-20261204-002 同场改并重登记；专场前不动该文件，状态不变）。
**来源**: CC 2026-12-03 夜实跑实读。


### [NOTE-20261204-004] 事件因子两个页面测试跑成时会覆盖已验收输出里的 `browser_checks.json`
**状态**: ✅ 已修复（2026-12-04 Doctor 令修 · 未参与实施的独立复验三轮、末轮 PASS_WITH_LIMITS 落签：126 次拒绝用例全部 exit 2 且错误码相符，三份输入与三份输出 289 个文件前后一致，本轮无新增可触发的实错；限：①浏览器跑完并写出新文件的成功路径未实跑；②`outputs/` 下三份目录以外的位置与三份封存输入目录不拦；③同一目录经另一挂载点暴露时设备号不同、不被识别（未实跑）；④三份目录因无权限不可见时守卫按不存在跳过；⑤stat 异常时退出码为 1 而非 2）：`test_report.cjs`、`test_enrich_report.cjs` 改为写到命令行指定的新路径，不带路径、目标已存在、目标落在三份已验收事件因子输出目录任一之内均在启动浏览器前 exit 2，写入用独占创建；两脚本已进继任登记（共 7 项，登记 sha `7a013933…`）。首轮独立复验 PASS_WITH_LIMITS 并查出实错：守卫按字节比路径，大小写不同的新文件名可绕过、往已验收目录新增文件（覆盖始终被拒），且只拦本层目录；补修为规范路径比较后，定向复核又查出数据卷别名路径 `/System/Volumes/Data/Users/…` 仍可绕过（同根第二次）；已换法为逐级比较目录的设备号与 inode、覆盖三份目录。自验：`test_ui_output_guard.py` 普通与 -O 各 43/43（含四种大小写变体、数据卷别名、`..`、相对路径、跨层；测试内拦截浏览器启动），`test_rebind.py` 19/19（含页面脚本篡改后真实 CLI 拒绝），三份已验收目录字节与修改时间不变；三层 verify/as_of 与其余四组测试复跑通过。限：浏览器跑完并写出新文件的成功路径在沙箱内起不了 Chrome，未实跑；`outputs/` 下三份目录以外的位置不拦。（原：⚠️ 已知风险（2026-12-04 登记；未改测试脚本））
**优先级**: 🟡 中
**触发**: 2026-12-04 冻结链专场跑 `tools/event_factors/` 下全部测试。
**硬证据/最小复现**: `test_report.cjs:31`、`test_enrich_report.cjs:39` 用 `fs.writeFileSync(root+'/browser_checks.json', …)` 直接写进 `outputs/event_factor_intake_20261113/`、`outputs/event_factor_enrichment_20261113/`，没有「已存在则拒绝」的判断；`test_transmission_report.cjs:53` 有 `FROZEN_UI_OUTPUT_EXISTS` 守卫（实读）。本场三次运行都在 Chrome 启动处失败（沙箱内 `Failed to create a ProcessSingleton`），事后核对三个输出目录与改前副本逐文件一致，未被写动。
**根因**: 两个脚本写于首次交付时，写出路径就是交付目录，之后没有改成拒绝覆盖。
**影响面**: 这两个 `browser_checks.json` 登记在 enrichment、transmission 的 `protected_files` 里；测试一旦跑成，文件里的时间戳变化就会让冻结链校验报保护文件被改。
**建议修法**: 两个脚本改为写到命令行指定的新路径，目标已存在即拒绝（与 `test_transmission_report.cjs` 一致）；改后按继任登记流程处理 `test_report.cjs`（它登记在 enrichment `protected_files`）。
**预防门禁**: 跑冻结目录旁的测试前，先 grep 脚本的写出路径；写进已验收输出目录的不直接跑。
**来源**: CC 2026-12-04 冻结链专场实跑实读。

### [NOTE-20261204-005] 事件因子三个交付核验脚本未接入继任登记，继任后先报代码绑定
**状态**: 📌 常驻（Doctor 2026-12-04 裁「标为历史核验」：三个脚本是 2026-11-13 交付时点的核验，保留原字节、不再运行，不作为现行通过依据；依据——冻结链自身的 `verify`、`as_of` 与各 `test_*.py` 不受影响，本场与独立复验均实跑通过；说明已写入项目 `tools/event_factors/README.md`「保护文件继任登记」一节 · 90 天复核 2027-03-04）（原：⚠️ 已知风险（2026-12-04 登记；未改脚本，Doctor 已裁交付核验脚本不在冻结链专场范围））
**优先级**: 🟢 低
**触发**: 2026-12-04 冻结链专场独立复验在隔离副本实跑。
**硬证据/最小复现**: `verify_transmission.py --check-only` 报 `FINAL_CODE_BINDING`（exit 2）、`verify_enrichment.py` 报 `OUTPUT_CODE_BINDING`（exit 2）、`verify_delivery.py` 报 `TEST_CODE_BINDING`（未捕获异常，exit 1）。专场前把原版 `collect.py` 放回隔离副本时，前两者报的是 `VERIFICATION_DRIFT:current_documents_sha256` 与 `PRD_STATUS`，第三者报风险日报旧路径 `FileNotFoundError`（实施者实跑）。
**根因**: 三个脚本按精确相等比较 `enrich.py`、`transmission.py`、`test_intake.py` 的 sha 与输出里的记录；继任登记只接进了 `enrich.py`、`transmission.py` 的 `verify` 和两个测试。它们还把 README、PRD 等现行文档的 sha 钉在 11-13 的值上，文档一改即漂移。
**影响面**: 这三个脚本目前不能作为通过依据；冻结链本身的 `verify`、`as_of` 与各测试不受影响。
**建议修法**: 归 Doctor 定：改为走继任登记并去掉对现行文档 sha 的绑定，或注明为 11-13 交付时点的历史核验、不再运行。
**预防门禁**: 给封存链加继任登记时，grep 全部按精确 sha 比较这些文件的脚本，列入影响面。
**来源**: 2026-12-04 冻结链专场独立复验（PASS_WITH_LIMITS 限制 1）。
