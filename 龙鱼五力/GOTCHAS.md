---
title: 龙鱼五力 · GOTCHAS（已知坑）
tags: [龙鱼五力, gotchas]
created: 2026-05-14
updated: 2026-11-19
status: active
type: resource
project: 龙鱼五力
---

# 龙鱼五力 · GOTCHAS（已知坑）

> 排查超过一轮的问题都该记录在这里。CC 遇到报错并解决后**立即**回写，无需 Doctor 提示。
> 项目内实时日志已随 monorepo 并入 `Database/行业研究/consumers/龙鱼五力/`（原 `Projects/龙鱼五力/GOTCHAS.md` 路径 2026-08-20 核已不存在）；本文件即权威沉淀+索引。

## 格式

```
## [ERR-YYYYMMDD-NNN] 简要描述
**状态**: 🔄 待修复/已修待验 / ⚠️ 已知风险；✅ 已修复（**仅由 Doctor 或指定独立验收方落，实施者不得自标**）（⏳ 旧状态词 2026-08-26 迁移专场退役）
**优先级**: 🔴 高 / 🟡 中 / 🟢 低
**触发场景**:
**错误信息**:
**解决方案**:
**预防措施**:
```

---

<!-- 在下方追加新条目 -->

## [NOTE-20260625-001] 在 Cowork 沙箱端到端实跑龙鱼引擎 + DeepSeek 评分
**状态**: ✅ 已解决（实测德明利 001309.SZ 通）
**优先级**: 🟢 低（操作经验）
**触发场景**: 想在 Cowork 沙箱里直接跑 `five_forces_engine_v3.py` + `score_with_llm.py` 做连通性/打分实测，而非只贴命令给 Doctor 终端。
**关键点**:
- **白名单**：本会话沙箱已含 `api.tushare.pro` / `api.waditu.com` / `hq.smm.cn` / `api.deepseek.com`（先 `curl -s -o /dev/null -w '%{http_code}'` 自检：非 000/403 才继续；白名单是会话启动快照 = GOTCHA-022）。
- **Tushare token**：~~引擎 `_load_token()` **不读** `TUSHARE_TOKEN` 环境变量~~（※2026-06-27 更正：此条已过时——引擎现 `_load_token()` 顺序为 **① `TUSHARE_TOKEN` env（优先）→ ② macOS Keychain → ③ `FF_TOKEN_PATH` 文件**，**读 env**。沙箱最简：`export TUSHARE_TOKEN=$(grep '^TUSHARE_TOKEN=' /sessions/<id>/mnt/Database/.env | cut -d= -f2- | tr -d '"' | tr -d "'" | xargs)` 后直跑引擎，本会话冒烟 600118 实测通）。文件降级仍可用 `$HOME/.tushare/token` 或 `FF_TOKEN_PATH=Claude/Env/tushare.token`。
- **`~` 陷阱（叠加 GOTCHA-014）**：沙箱里 `~`/`$HOME` = `/sessions/<id>/`，**不是**挂载盘 `/sessions/<id>/mnt/Documents/`。`source ~/Documents/Database/.env` 会静默读空 → token 写空 → 报「找不到标的」（非代码错）。.env 必须用 mnt 绝对路径。引擎 `REPORT_DIR` 同理落到沙箱本地 home（产物不在挂载盘，实测无碍）。
- **DeepSeek key**：`score_with_llm.py` 的 `KEY_ENV_CANDIDATES` 首位 `KG_API_KEY`，`export KG_API_KEY=$(grep ... .env ...)` 后脚本自动命中，无需 `--api-key-env`。
- **45s 切分**：引擎 leg（~9s）与 DeepSeek leg（~22s，thinking:disabled）串起来可能逼近沙箱 bash 45s 上限 → 先 `engine --save --json-only` 落 JSON，再 `score_with_llm.py --engine-json <file>` 分两段跑。
**预防措施**: 沙箱实跑前先跑连通性 curl 自检 + 确认用 mnt 绝对路径读 .env；长链路拆 engine/score 两段。

> **补充（2026-06-28 · 联瑞/东威/盛和跑分案再实证）**：本条再次踩到——直跑 `batch_score.py 688300.SH` **首发即 `ENGINE_FAILED`**，直跑引擎暴露真因 `FileNotFoundError: ~/.tushare/token`，即**引擎没拿到 token**。根因＝`batch_score.py` docstring 和龙鱼系统概览那句「沙箱经 localhost:3128 + Database/.env token 实跑」**易误读为「自动读 .env」**，实则引擎只读 `TUSHARE_TOKEN` **环境变量**、不自动 source .env 文件。**正解一行**：`cd consumers/龙鱼五力 && set -a; . <mnt>/Database/.env; set +a; export HTTPS_PROXY=http://localhost:3128 HTTP_PROXY=http://localhost:3128 && python3 batch_score.py <codes>`。实证 688300/688700/600392 三连 OK。**判别信号**：batch 全 `ENGINE_FAILED` 且直跑引擎报 `~/.tushare/token` not found ＝ 没 export token，不是网络/积分问题。

---

## [NOTE-20260706-001] 引擎财务维对周期股「盈利能力」假阳性（GM 口径失真 + 跨周期 ROE 均值）
**状态**: 📌 常驻（依据：Doctor 2026-08-20 错题本消化裁「引擎口径修正无排期·人工 overlay 兜底常态有效」，改引擎须另立专项、本条无待修项；复核 2027-02-03）
**优先级**: 🟡 中（周期股/价差型标的必踩）
**触发场景**: 用引擎跑周期性行业（存储模组/面板/大宗加工）的价差型公司，财务维 `financial_score` 自动打分。
**现象**: 江波龙 301308.SZ（2026-07-06）引擎财务维把「盈利能力」子项打满 1.0/1，evidence＝「ROE 均值=23.0%>15% ✅；毛利率上升趋势(55.53%)↑」。但——
- **GM 55.53% 口径失真**：报表实际毛利率 2023=8.19%/2024=19.05%/2025Q3=18.92%，从无 55% 量级（疑 Tushare `grossprofit_margin` 口径异常或取值错期，同族 ERR-20260602-002 三费口径坑）。
- **ROE 均值 23% 含周期顶点**：15 期均值被 2026Q1 顶点（ROE 39.4%）拉高，掩盖 2023 下行 ROE −13.01%。
两者叠加让引擎把"周期顶点的 β"误判成"稳定的盈利能力"——引擎本身几乎落入**假定价权陷阱**。
**判别信号**: 周期性行业 + 财务维盈利能力满分 + 引擎 GM 远高于最近报表披露值（或明显不符行业常识）→ 别信 auto 分，人工核最近 4-8 季报表毛利率 + 看 ROE 是否穿越周期。
**解决方案（当前）**: 人工 overlay——按 EXP-20260706-003-P「毛利率穿越周期看」核实，江波龙人工六维修正为 47.5/回避（引擎 auto 会高估）。GM 落库时加 `gm_flag` 标注口径异常（见 records/301308.SZ_江波龙.json.engine_facts）。
**预防措施**: 引擎财务维「盈利能力」子项对周期股应改用「近 N 季报表 GM + 穿越周期 ROE（含最近一个完整下行）」而非跨期均值/单点趋势；口径修正前，跑周期股一律人工复核该子项。

---

## [ERR-20260710-001] 引擎增长指标喂单季触底 YoY → 误导 deepseek 盲打、系统性打低「触底→转正」拐点标的
**状态**: ✅ 已根治（2026-07-11 小改实装+验证）——引擎新增 `growth_period`/`growth_period_is_interim`/`tr_yoy_annual`/`netprofit_yoy_annual`（取最近 1231 年报期，不改既有 tr_yoy/netprofit_yoy 向后兼容）；score_subitems 打分提示加「增长口径铁律」优先年度、单季仅参考；`_facts` 补 np_yoy/annual/period 入库（今后可精确回扫）。**振华 000733.SZ 验证**：引擎单季 netprofit_yoy=−72.81%(20260331·interim) → 新增年度 netprofit_yoy_annual=**+5.69%**/tr_yoy_annual=+10.26%(20251231)，与 raw#4 FY25 +10%/+6% 吻合。根因＝`fetch_financial_indicators` 取 fina_indicator_vip 最新 end_date 累计 YoY，最新期为单季(Q1)时即窄口径。
**优先级**: 🟡 中（拐点/周期反转标的必踩 · NOTE-20260706-001 族系）
**触发场景**: 双 scorer 制度里 deepseek 自下而上盲打，引擎 `engine_facts.rev_yoy/np_yoy` 作为「供需兑现 / 增长-估值匹配」的关键锚。
**现象**: 振华科技 000733（2026-07-05 deepseek）引擎喂 `rev_yoy=-7.86% / np_yoy=-72.81%`，deepseek 据此判「负增长、需求疲软、未见兑现」→ 供需端 8/35、估值增长匹配 1/15 → 总分 43/回避。但 raw#4 第九节 **P0 实测 FY2025 营收 +10%/归母 +6% 已确认拐点**（2025Q3 单季 +15.78%/净利 +38.68%）。引擎那个 -72.81% 精确匹配 2025Q1 单季触底（全年最差季），是滞后/单季口径、与全年转正相反。
**影响**: 凡「触底季→全年转正」的拐点标的，供需维 + 估值增长匹配维被系统性打低；claude 用拐点叙事(72观察) vs deepseek 用触底数(43回避) → 29 分假分歧，其中约 −10(供需) + −5 的一半(估值) 属**数据口径错误、非视角**。
**判别信号**: 双 scorer 分歧巨大(>20) + deepseek evidence 出现「负增长/需求疲软」且引擎 np_yoy 深负、但最新年报 P0 为正增长 → 引擎增长口径取了单季/滞后期。
**解决方案（当前）**: 人工「错误校正」层——只弥合数据口径错误维(供需/估值增长匹配)、保留视角差异(竞争/新赛道)；振华校正后 deepseek 51/谨慎、claude 67/谨慎，收敛中枢 ~59。落 `records/000733.SZ_振华科技.json` 新增 `research-CC·错误校正` 条（**不覆盖原始盲打**）。**不手改 deepseek 盲打分以保独立盲打制度**。
**根治待办**: ① Doctor 终端核 `five_forces_engine_v3` 的 rev_yoy/np_yoy 取数 period（应取最新年报/TTM 且标注 period，非滞后单季）；② engine_facts 加 `growth_period` 字段显式标口径；③ batch 回扫同批航天 universe 拐点标的（凡 FY25 转正但引擎 np_yoy 深负者）是否同样被误伤。
**预防措施**: deepseek 盲打前引擎增长指标须与最新年报 P0 对齐并标 period；分歧归因先查「负增长前提」是否成立（核最新年报）再判视角 vs 错误。属 NOTE-20260706-001（引擎财务口径失真）族系。

---

## [NOTE-20260714-001] save_holdings 守恒校验挡增删 → 加/删标的须直改 holdings.json 源
**状态**: ✅ 已知（设计如此·非 bug）
**优先级**: 🟢 低（每次加删持仓标的会遇）
**触发场景**: 想通过看板 MCP `save_holdings` 或编辑面板增/删持仓标的。
**现象/根因**: `save_holdings` 带守恒校验「只数须与现有一致，防误覆盖」——它是给看板内联改股数/成本用的，**改只数（加/删标的，如 11→12 或 12→11）会被挡下**。
**解决方案**: 加/删标的**直接改源文件** `龙鱼-标的分析库/holdings.json`（唯一维护点·"变动只改此文件"），用主机 Read/Write/Edit，不走 save_holdings。看板 `get_board_payload` 实时读，改完即显。
**预防**: 常驻「编辑股数→0 自动删」若要落，需改 MCP（加 delete_holding / 放宽守恒校验）+ 重启 Desktop。

## [NOTE-20260714-002] 看板 seg/plate 来自 `_index/细分环节.json`（非 record 的 track）→ 新标的入库须补这张表
**状态**: ✅ 已知
**优先级**: 🟢 低（每次新标的入 records 会遇）
**触发场景**: 新标的写进 records 后，看板仍显示 seg=未归类。
**现象/根因**: `board_data.py` 的 seg/plate 从 `龙鱼-标的分析库/_index/细分环节.json` 的 `map[ts_code]` 取（`{板块,环节,label,name}`），**不读 record 的 `track` 字段**（track 只作展示文本）。record 有六维但缺这张表的映射 → 落「未归类」。
**解决方案**: 新标的入库时一并补 `_index/细分环节.json` 的 `map` 一条（如光库 300620.SZ → `{"板块":"AI硬件","环节":"光通信","label":"AI硬件｜光通信","name":"光库科技"}`）。
**预防**: 把「补 seg 映射」纳入入库 playbook 常规步（与 record_writer + build_index 并列）。


## [NOTE-20260810-001] 龙鱼引擎在 Cowork 沙箱直连 Tushare——勿设代理 env
**状态**: ✅ 已解决
**优先级**: 🟡 中
**触发场景**: 在本 Cowork（桌面 local-agent）沙箱跑 `five_forces_engine_v3.py` 实跑打分。
**问题**: 旧记「需 localhost:3128 代理」在本沙箱不通（curl 返回 000）；若写死 `export HTTPS_PROXY=localhost:3128`，首只标的会报误导性的「找不到标的」（实为代理 connection refused）。
**解决方案**: 本沙箱**直连** `api.tushare.pro` 即通（HTTP 200）——`unset https_proxy HTTPS_PROXY http_proxy HTTP_PROXY` 后跑；引擎代码检测到代理 env 才走 CONNECT 隧道，不设则直连。token：`set -a; . Database/.env; set +a` 注入 `TUSHARE_TOKEN`（沙箱无 Keychain）。已实测长鑫688825/南亚688519 跑通。
**预防措施**: 代理一律探测化（curl 试探再决定是否 export），勿写死。localhost:3128 是 gateway/CLI 等别的环境的配置，勿当成通用心智。

---

## [NOTE-20260810-002] 持仓无价标的手录维护：港股 px_hkd ×2 + ETF px_manual ×1
**状态**: ✅ 已知设计（长期维护·2026-08-20 复盘回写——原「长期维护条」状态词不在 conch 计数闭集被误计积压）
**优先级**: 🟢 低
**内容**: 胜宏科技H(02476.HK)/智谱(02513.HK) 走 `px_hkd` 手录；半导体设备ETF国泰(159516) 走 `px_manual` 手录（2026-08-10 机制落地：board_data 节点加 px_manual、前端 computeDerived 回退、编辑器显示「当日价/净值」输入）。三者无本地自动行情，**价靠 Doctor 日常手录维护、不自动日更**。任何未来「无本地行情」的非港股标的通用 px_manual 道。
**来源** → logs/2026-08-10-龙鱼持仓板并入个股库与持仓迭代.md

---

## [NOTE-20260813-001] five_forces_engine_v3 REPORT_DIR 沙箱路径错位
**状态**: 📌 常驻（依据：沙箱使用纪律——2026-08-20 错题本消化定引擎不动、沙箱走 `FF_REPORT_DIR`/`LYW_*` env 覆盖；追记所挂「SKILL 缺沙箱 bootstrap」已于 2026-10-04 问答板 5A 裁定写入（TODO 归档 L82），11-04 周更班 bootstrap 一次成功；复核 2027-02-03）
**优先级**: 🟡 中
**内容**: 引擎 `REPORT_DIR` 用 `os.path.expanduser('~/Documents/...')`，在 Cowork 沙箱里 `~` = `/sessions/{id}`，数据包落到沙箱本地 `/sessions/{id}/Documents/...`（会话结束即丢），而非挂载盘 `/sessions/{id}/mnt/Documents/...`。2026-08-13 重跑天孚/仕佳时踩到，靠手动 cp 落库补救。
**修复方向**: 跑引擎时显式 `export FF_REPORT_DIR=<挂载盘路径>`，或引擎 REPORT_DIR 改用挂载盘探测（同 G-X88 平铺挂载族）。
**来源** → logs/2026-08-13-大活专项清理马拉松.md

> **追记（2026-10-03 · 周更班第 4 次同根复发）**：`score_subitems.py --write` 落库同款错位——`LIB = os.environ.get("LYW_LIB") or os.path.expanduser("~/Documents/.../records")` 在沙箱解析为 `/sessions/<id>/Documents/...`（不存在）→ 首只 300476 落库 `FileNotFoundError`（fail-fast，未污染数据，重跑即修复）。本轮修法：`ln -s <mnt>/Documents ~/Documents` 一次性桥接 + 每条 bash 显式 `export LYW_LIB/LYW_TREND_DIR/LYW_COMPARE_DIR/CHANGGENG_JSON`（制度文档 §四 载明的 env 覆盖，本轮验证有效）。**根因不变**：本班 SKILL.md 环境段仍按 Mac 家目录习惯写 `~/Documents`；SKILL.md 缺沙箱 bootstrap 待 Doctor 裁（09-26 已挂 TODO）。来源 → logs/2026-10-03-龙鱼双scorer周更.md

---

## [NOTE-20260819-001] ds 腿引用未证实/错链数字（第二例）——应升格通用教训
**状态**: ✅ 已修复（✅ 2026-11-06 未参与实施的审核 subagent 实跑实读落签 · 证据：check_ds_evidence.py 三档检测在盘〔2026-08-31 立〕+ 2026-11-06 接入 run_dual_scorer_batch.py 末尾调用〔只告警不阻断·输出进批跑日志 · git diff 33 插入〔复验订正：rc 小改后 37 插入/0 删除〕/0 删除〕+ test_run_dual_scorer_batch_check.py 4/4 PASS exit 0 + test_check_ds_evidence.py 5/5 PASS exit 0 + 审核者补探 rc=3/超时两分支均只告警返回 None · 与 NOTE-20260830-001 L147「检测机制实装」口径对齐 · 限制：周更班 SKILL 走逐只 score_subitems 不经批跑脚本，班内接入待 Doctor 终端 SHA 往返〔TODO L152 残余 ①〕）——原：🔄 待修复（2026-08-20 错题本消化拆两子项：① 升格通用教训——**已落盘** `permanent/通用教训.md` G-X153〔Doctor 裁起草·「龙鱼批」落〕；② 检测机制 TODO 已补挂〔brain/TODO.md「ds 腿引用数字检测机制」条〕· 待闭环）
**优先级**: 🟡 中
**触发**: 2026-08-19 校正队列销账场对海光 688041 复核：ds 腿供需端 16 分依据「中芯产能排期满至 2027 年」——canonical 全图检索零命中，且中芯为华为链，海光 x86 代工为三星（concept_SamsungFoundryCPUConstraint2026 在案），属错链引用。同族第一例：08-15 华工 ds 腿把 P3「2万样机」当事实（Doctor 裁校正 63.5）。
**根因**: ds 腿自下而上判分时引用训练记忆/外部印象中的具体数字，未对 canonical stage/P 级做存在性校验；检测机制尚未实装（08-15 渊图场已挂 TODO）。
**影响面**: 供需端/技术端等子项分可能被未证实或错链数字抬/压；本例方向为抬分（修掉后海光 Δ 反而变宽），单点未扭曲总分结论（销账裁定成立），但属系统性可靠性风险。
**建议修法**: ds evidence 中的具体数字（产能/订单/营收额/市占率）必须能在 canonical 或 engine_facts 找到同源，找不到则标 P3 降权或不采；机制化 = 08-15 挂的「ds 引用未证实数字检测」TODO。
**预防门禁**: 校正/销账审计对 ds 腿 evidence 逐句对 canonical；同族第二例已现，按合同登记「应升格通用教训」，升格由 Doctor 裁。
**⇒ 2026-08-30 第三次复发（实读实据）**: 08-29 周更班海光 688041 ds 腿供需端 evidence 再现「中芯代工产能排满至 2027 年显示供给约束下的强需求兑现」——同标的、同句。**⇒ 2026-08-30 复核推翻「错链」定性（同场实读 canonical）**：该引用在 canonical **有锚**——`rel_Haiguang_SMIC_South`（company_Haiguang → company_SMIC_South · requires · 帕米尔 2026-04-29 · P1）desc 原文「海光CPU产能依赖中芯国际代工，产能排期已满至2027年，供应紧张」与 ds 引用逐字吻合。故 ds 非凭空编造，是引用了 canonical 内**未退役的旧锚**；同主题更新叙事已在库（concept_SamsungFoundryCPUConstraint2026「海光CPU 2026年三星代工产能受限·从台积电转三星·良率不佳」· 05-16 建 · 07-21/08-16 追源）但旧边未标时效/未退役——canonical 内部时序冲突是根因之一。08-19 本条目「canonical 全图检索零命中、中芯为华为链」的裁定基础需复核（结论「海光双分共存销账」不受影响，归因「错链锚为抬分」不成立）。同族第一例（08-15 华工「2万样机」）是否同型旧锚待查。**同族第二次实质复发→应升格——已升格 G-X163（2026-08-31 /save 场 Doctor 勾选落盘 · permanent/通用教训.md）**，08-19 裁定复核与 canonical 旧边处置仍归 Doctor 裁。
**⇒ 2026-11-06 接入批跑（CC 实施 · 审核 subagent 核验）**：run_dual_scorer_batch.py 末尾一次性调 check_ds_evidence.py（--date 当日；指定标的时逐只 --ts），⚠ 清单原样进批跑 stdout；rc≠0/1、异常、超时只告警不阻断。自测 4 例（全库日/指定标的/无条目日回退最新/脚本缺失）。
**来源**: logs/2026-08-15-渊图15篇入库与光通信龙鱼重打分.md（第一例）+ 2026-08-19 专项校正场（第二例·销账留痕）+ 2026-08-29 周更班 records 实读（第三次）

---

## [ERR-20260822-001] 看板重推误用 08-06 老生成链（build_html.py），覆盖 08-11 定稿星空范式
**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：新链 `_index/build_dark_board.py` + `board_template.html` 在盘〔Database/龙鱼-标的分析库/_index/ · board_template 393668B〕· 退役改名件在盘〔`_DEPRECATED_龙鱼标的库_20260822.html` · `_index/_DEPRECATED_build_html_20260822.py`〕· 条目内注明：README 改版子项未办 · 待 Doctor 批（2026-10-23 拆出））
**优先级**: 🟡 中
**触发场景**: 2026-08-22 Doctor 令「常更标的加曦智 + 现在推」——CC 未查看板生成链档案，凭目录里 README 老文档指引跑了 `build_index.py` + `build_html.py`（08-06 玻璃拟态老链）并 update_artifact，看板视觉范式回退（深色玻璃拟态·无星空背景/无 14 组配色），Doctor 目验发现「视觉范式不一样了」。
**根因**: 龙鱼看板生成链 08-11 已换代（星空背景定稿场：模板 `_index/board_template.html` + 生成器 `_index/build_dark_board.py`），但 ① README.md（06-28 版）仍指向老链命令；② CC 未读 08-11 定稿日志与 memory「龙鱼看板背景定稿」就动手重建。信息沉淀在日志/memory 而执行时未加载 = 单一真源与发布链纪律违规（派生产物必须从 canonical 经正式生成与发布链写入）。
**影响面**: 看板短暂回退旧范式约 1 小时（无数据损坏——两链均只读 records 生成产物）；曦智常更/分组两真源改动不受影响。
**解决方案**: 切回正确链 `python3 _index/build_dark_board.py` → 产物 `_index/龙鱼个股库看板_暗.html` → update_artifact。已当场执行并回读验证。
**预防措施**: ① 看板类「重建/推送」动手前必读 `brain/龙鱼五力/GOTCHAS.md` + 最新龙鱼场次日志确认生成链（本条目即路标）；② README.md 生成链段落待改版（指向 build_dark_board.py 并标注 build_html.py 已退役）——改版属既有资产修改，待 Doctor 批；③ 同族对照：X-Board 有 gen_xboard_artifact.py 单生成器无此坑，龙鱼是双链并存遗留。**⇒ 2026-08-22 执行留痕**：老链产物 `龙鱼标的库.html` 已按 Doctor 裁改名 `_DEPRECATED_龙鱼标的库_20260822.html`（不删·可回退）；老链生成器 `_index/build_html.py` 已按 Doctor 裁「退役直接归档」改名 `_index/_DEPRECATED_build_html_20260822.py`。README.md 生成链段落改版仍待 Doctor 批。
**来源**: 2026-08-22 本会话（曦智加常更→重推→Doctor 目验发现→修复）；定稿链依据 `logs/2026-08-11-龙鱼看板星空背景定稿.md` L22/L27

---

## [NOTE-20260830-001] ds 供需端维度正交污染 + 产能受限方向判反（08-29 周更班 4 只边际分歧簇诊断）
**状态**: ✅ **已验收（2026-09-04 Doctor 落签）**——2026-08-30 裁定场 Doctor 三题全批推荐 → 实施完成：ANCHORS 四补 + 全 23 只重跑覆写 08-29 同日条目 + 检测机制实装 → 2026-09-03 独立验收出报告：PASS_WITH_LIMITS（未参与实施的 subagent 实跑实读 · 核心声称全部验证通过 · 两条限制不阻断：⚠67→70 系 canonical 图谱 09-01 入库后的环境漂移·光库 v3 技术端毛利率串维残留属范围外观察）→ 2026-09-04 Doctor「落签」批准 ✅（CC 代笔留痕 · 同场销 TODO 条）
**优先级**: 🟡 中
**触发**: 2026-08-29 周更班 4 只边际分歧簇（仕佳 Δ-14/源杰 Δ-14/光库 Δ-13/海光 Δ-11 · 全同期 0 天 · 最大分歧维均=技术供需）子项级诊断——三只供需端 evidence 含锚点违反，一只干净。
**硬证据**（records 08-29 ds 条目实读）:
- 仕佳 688313：技术端已扣「EML 良率 40%+ 低于海外 60-65%、CW 仅样品验证」，供需端再以「EML/CW 尚未批量出货·新品类兑现度不足」压至 14（部分兑现带）——同事实双维扣分，违反「负面只在一维扣」（维度正交铁律）。
- 光库 300620：供需端以「OCS 代工毛利率低、高端 FAU 产能受限」压至 14——①毛利率属议价/盈利能力指标，串维扣供需；②「产能受限」按 Doctor 07-06 制度（制度 §兑现折扣例外 + ANCHORS v2 白纸黑字「供给约束的低增速=需求强兑现→给高供需 16-23 不打折扣」）是需求强证据，被**判反方向扣分**。
- 海光 688041：供需端混入「DCU 算力落后寒武纪 690」——「落后」属技术/竞争判据；同条 evidence 再现中芯错链锚（NOTE-20260819-001 第三次复发）。
- 源杰 688498：供需端 evidence 干净（17 分·理由全为公司自身兑现证据），分歧主因在技术端尺度（「与头部差距显著」）——**不属本族**，诚实标注。
**根因**: ANCHORS 供需端锚点对「新品类进度归位」「盈利能力指标归位」「产能受限方向」无显式禁止/钉死条款；ds 未严格执行既有条文（07-06 制度）。供需端 23 分为最大权重子项，污染系统性压低「高兑现+新品类待放量」标的。
**影响面**: 本周 23 只常更至少 3 只 ds 总分被污染压低；光通信组 ds 运营Δ连续两周下行（08-25 观察条：华工 -11/盛合 -7/旭创 -6/新易盛 -6）疑似同源（未证实·下周 ds 腿复看）；双腿 Δ 系统性偏向「claude 高估」假象。
**建议修法**: ANCHORS 供需端锚点四补——①兑现=公司级营收/订单/份额落地即算；②新品类进度（验证/良率/批量出货）只归技术端/新赛道，供需端禁二次引用；③盈利能力指标（毛利率等）逐出供需端判据；④产能受限方向再钉（供给约束=需求强→16-23）。
**预防门禁**: 校正/销账审计对 ds 供需端 evidence 逐句比对 ANCHORS 条文；evidence 出现「产能受限」即自查方向是否判反。
**⇒ 2026-08-30 实施留痕（Doctor 裁「四补全修+全23只重跑+检测同批实装」）**: ① ANCHORS 四补（铁律行+毛利率归位；供需端=公司级兑现/新品类归位/盈利指标归位/产能方向）· caliber 升 v3·score_subitems CLI +`--asof`；② 备份 `artifact_backups/records_backup_20260830_pre_v3.tar.gz`（122 文件）→ rerun_ds_v3.py 23/23 实跑覆写 08-29 同日 ds 条目（claude 条目零动·同日数据口径）；③ 对比重建：四只 Δ 收窄 仕佳-14→-9/源杰-14→-11/海光-11→-8/光库-13→-14（光库主因转技术端尺度）·队列 0；④ 趋势脚本 v3 口径支持（同口径≥2点才可信·序列标 [v3] 跳变可见）；⑤ 看板重建+update_artifact 已推（updatedAt 08-31T06:32Z）；⑥ 检测机制 check_ds_evidence.py 三档（无锚/P3当事实/旧锚）+ 持久化负向测试 5/5 PASS + 实跑 08-29 ds 条目 ⚠67 条（提示级·含旧锚真信号：海光中芯锚 04-29 旧边/盛合 125 天旧锚等+泛短语噪声·附锚出处可人核）；⑦ 下周班自然继承新锚点与脚本。
**来源**: 2026-08-30 裁定场（records 四只实读 · 对比校正/全库_对比_20260829.md · ANCHORS v2 原文）

---

## [NOTE-20260911-001] claude 腿 engine_facts 丢失——已提取 pack 结构不匹配（09-10 周更 23 份）（2026-09-11 VV 独立审计发现 · CC 实读定位）
**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：write_claude_score.py `_facts_from_pack` 已按 VV 修法分流三支〔docstring 载 NOTE-20260911-001〕+ records 23 条含 engine_facts_backfill 标记 + 抽样 300308.SZ 19/19 键非空 pe_ttm=51.26 与 _packs_claude 原包吻合 + 备份 records_backup_20260912_pre_backfill.tar.gz 23 文件）
**优先级**: 🟡 中（事实快照丢失·不改变判分结论——engine_facts 是证据快照层，claude 腿维度级判分不依赖它；但看板「引擎实测」侧栏与事实锚校验链缺了 claude 腿一侧）
**触发**: 2026-09-10 手动周更场 write_claude_score.py 落库 23 条，engine_facts 19 键全空（records 实读：688630.SH/300308.SZ 等）；09-11 全金融审计（CC 报告十大#5）+ VV 交叉复核「龙鱼事实包缺失」确认。**精确表述（VV 验收更正·2026-09-11）**：原函数体对真实 pack（`_packs_claude/000063.SZ.json` 17 键 17 非空）重放得 19 键 = **18 个 None + 1 个 `fin_score="None/5"`（字符串）**；「19 键全 None」不准确，缺包分支才返回 `{}`。
**根因（2026-09-11 VV 第三轮更正 · CC 实读坐实）**: **pack 存在且含有效 engine_facts，但结构不匹配被丢数**——`_packs_claude/*.json` 顶层键实读为 `{ts_code, name, …, engine_facts{pe_ttm/pb/…}, kg_context, _blind, _extracted_at}`（engine_facts 已提取且非空）；`write_claude_score.py` `_facts_from_pack` L39 却把**整个 pack** 传给 `score_subitems._facts(pkg)`，而 `_facts` 期待**原始引擎包结构**（`valuation_data.latest` / `financial_score.key_metrics` / `financial_data`）——pack 无这些键 → 返回 19 键全 None 的 dict 被写入 records（09-10 claude 条目实读全 None）。空 pack 返回 `{}`（L37）只是另一条防御路径，**不是本次根因**；只加空包检查修不好这条路径。
**影响面**: ① 看板「引擎实测」侧栏（FACT_KEYS 读 engine_facts）对 claude 腿条目全空——读者误以为「无引擎数据」；② 不构成评分错误——claude 腿判分不依赖 engine_facts 数值（维度级整体判分）；③ 与 NOTE-20260819-001 检测机制无关（claude 腿无 evidence 字段）。
**建议修法**: ① `_facts_from_pack` 改读 `pack['engine_facts']`（已提取结构）或给 `_ss._facts` 加 pack 结构适配分支——**修接口、不修版本号**（VV 共识：不按版本号强行统一两腿评分）；② 09-10 批次 23 条用当周 pack 的 engine_facts 回填（同源同刻）；③ caliber 差异（claude v2 / ds v4）保留，趋势层显式标注即可。
**预防门禁**: 写库器对「可选但应存在」的字段加存在性断言；周更班收尾核对 engine_facts 填充率。
**来源**: 2026-09-11 VV 独立审计 · CC 实读 write_claude_score.py L31-39 + records 23 条实读

**2026-09-12 实施（Doctor 问答板批「VV 建议修法」）**：`_facts_from_pack` 已改 pack 结构分流——①顶层含 engine_facts（已提取包）→ 直取并保留合法空值（0/""/False）；②无 engine_facts 但有原始引擎段 → 委托 `_ss._facts`；③未知结构 → raise 拒绝（不静默写全 None）。冒烟 5/5 实跑通过（已提取包取真值 / 原始包 fin_score=3.2/5 / 未知结构 raise / 不存在包 {} / 非对象 raise）。**09-10 批次 23 条回填**：同股同刻原包绑定（`_packs_claude/{ts}.json`·`_extracted_at=2026-09-10`）23/23 成功 · 备份 `records_backup_20260912_pre_backfill.tar.gz`（23 文件）· 复验 broken 残留 0 · 抽样 300308 pe_ttm=51.26 全 19 键非空 + `_meta.engine_facts_backfill` 标记。回填脚本 `outputs/cc_backfill_engine_facts_20260912.py`（fail-closed：路径错/空扫即拒）。状态 🔄 已修待验（实施者不自标 ✅）· 独立验收归未参与实施的 subagent/Doctor。

## [ERR-20261105-001] `TushareClient` 过带账号的代理时不发认证头 → 407，引擎全部取数失败
**状态**: ✅ 已闭（2026-11-05 · 未参与实施的审核者独立核验 PASS_WITH_LIMITS）
**优先级**: 🟡 中
**触发场景**: 2026-11-04 夜 Code 标签沙箱验证 G-X244，真实调用引擎。
**硬证据/最小复现**: `client.call` 返回「Tunnel connection failed: 407 Proxy Authentication Required」；`HTTPS_PROXY` 带用户名和密码（只核了有无，未读值）。
**根因**: `_connect` 只取代理的 host/port，`set_tunnel` 没带 `Proxy-Authorization`；旧注释假设代理无账号。
**影响面**: 代理带账号的环境（Code 沙箱已确认）。无代理变量时走直连，读代码判断不受影响；云端班未核。
**修复/建议修法**: 代理 URL 带用户名时发 Basic 认证头。修后真实调用成功。commit `50c3ffd9`。无持久化回归测试。
**预防门禁**: 暂无；若复发，先核代理 URL 是否带账号。
**来源**: 2026-11-04 Code 标签会话。
**追记（2026-11-05 · GAI 错题本积压场 · 补持久化回归测试）**: 新增 `test_tushare_proxy_auth.py`（纯离线·不建连）8 项：带账号发 `Proxy-Authorization` / 隧道目标为 Tushare / 对端为代理 / 百分号转义账号解码 / 无账号不发头 / 无账号仍走隧道 / 无代理直连 / 无代理无隧道——实跑 8/8 PASS rc=0；故障注入（临时树删认证头行＝旧行为）→ 2 项 FAIL rc=1。修复代码本身未动。✅ 仍待未参与实施的审核者落签。
**✅ 落签（2026-11-05 · 未参与实施的审核者 · 独立核验后自主落签）**: PASS_WITH_LIMITS —— `diff five_forces_engine_v3.py <.bak_2026-11-04_updateflag>` 认证相关仅 `import base64` ＋ `_connect` 内 headers 段（其余 hunk 为 G-X244 update_flag 改动）；逻辑核对：仅 `p.username` 非空才发头、`unquote` 解码、隧道目标 Tushare、对端为代理、无代理走直连。`python3 test_tushare_proxy_auth.py` **8/8 rc=0**。临时副本故障注入 3 种：去掉 `headers=`（旧行为）→ 2 FAIL rc=1；去掉 `unquote` → 1 FAIL rc=1；无账号也发头 → 异常 rc=1，均被抓。限制：纯离线，未经真实带账号代理做 407→200 往返（以实施方「修后真实调用成功」为准，本审核未复现）；测试读 CPython 私有属性 `_tunnel_headers`/`_tunnel_host`；小写 `https_proxy` 优先于大写的分支未覆盖；commit `50c3ffd9` 未核（不跑 git）。

## [ERR-20261105-002] `test_check_ds_evidence.py` 正向用例「谷歌长协锁产能」失败，疑因锚点过期
**状态**: ✅ 已闭（2026-11-05 · 未参与实施的审核者独立核验 PASS_WITH_LIMITS）
**优先级**: 🟢 低
**触发场景**: 2026-11-04 夜回归引擎修改时顺带跑。
**硬证据/最小复现**: `[FAIL] 正向-谷歌长协锁产能: kinds=['旧锚'] (期望含 [])`。2026-11-05 实跑复现（`Database/行业研究/consumers/龙鱼五力/`）；只替换 `date.today()` 的探针：10-19 → `[]`，10-20 → `['旧锚']`，11-05 → `['旧锚']`。五个用例在 10-19 全过，在 11-05 和 2030-01-01 都只有这一项失败。
**根因**: 已确认（2026-11-05，原假设成立）。用例唯一的最高分锚是 `concept_OpticalModuleLongTermSupplyAgreement`（共现 13，`created_at` 2026-08-20），11-05 时 77 天，超过 `OLD_DAYS = 60`。`anchor_age_days` 用 `date.today()` 计龄，所以用例从 2026-10-20 起必然失败，检测逻辑本身没有回归。
**影响面**: 只影响这项测试的可信度；`check_ds_evidence.py` 不引用五力引擎，与 G-X244 修复无关。另有一项同源观察：实跑全库 rc=1，115 只报 79 条（旧锚 51 · 无锚引用 22 · P3当事实 6）；改按各条目 `analysis_date` 计龄，旧锚仍有 45 条，所以固定测试日期不会减少生产告警。锚龄只读 `created_at`，后续补料不会刷新锚龄（读码所得，未逐节点统计）。该脚本在 `references/scheduled-live-mirror` 零命中，云端 prompt 未核。
**修复/建议修法**: 测试内固定判定日期（2026-10-19 已验证五项全过），用例仍依赖实时 `mapping/latest.json`，这一点未解决。生产侧旧锚判据和 rc=1 语义是否调整，属方向性事项，归 Doctor。
**预防门禁**: 涉及新鲜度的测试不依赖当前日期。
**来源**: 2026-11-04 Code 标签会话；2026-11-05 同标签 `/brain-resume` 后定因。
**追记（2026-11-05 · GAI 错题本积压场 · 根因确证＋已修待验）**: 根因由假设转实读确证——`check_ds_evidence.py` `anchor_age_days` 以 `datetime.date.today()` 计龄、`OLD_DAYS=60`；用例锚 `concept_OpticalModuleLongTermSupplyAgreement` 08-20 建，至 11-05 已 77 天 → 判旧锚。修法：检测器加 `REF_DATE = None` 钩子（None=今天·生产行为不变），测试固定 `ce.REF_DATE = date(2026, 8, 31)`（立卷日）。改前实跑 1 FAIL rc=1 → 改后 5/5 PASS rc=0（`HOME` 桥到挂载盘跑）。备份 `check_ds_evidence.py.bak_2026-11-05_refdate` / `test_check_ds_evidence.py.bak_2026-11-05_refdate`。**隐患（不在本修范围）**：`--date` 回放历史 ds 条目时旧锚仍以今天计龄——回放 60 天前条目会整片报旧锚；是否把基准日改为 analysis_date 属检测语义变更，归 Doctor。✅ 待未参与实施的审核者落签。
**✅ 落签（2026-11-05 · 未参与实施的审核者 · 独立核验后自主落签）**: PASS_WITH_LIMITS —— 与 `*.bak_2026-11-05_refdate` 对 diff：检测器仅加 `REF_DATE = None` 一行 ＋ `anchor_age_days` 一行改为 `(REF_DATE or today)`；测试仅加 `import datetime` ＋ 注释 ＋ `ce.REF_DATE = date(2026, 8, 31)`。实跑（HOME 桥到挂载盘）：新测试 **5/5 rc=0**；旧测试＋旧检测器、旧测试＋新检测器均 1 FAIL（正向-谷歌长协锁产能 kinds=['旧锚']）rc=1。生产等价：旧／新检测器全库实跑 stdout 逐字节相同（sha256 `0519a33b…`），均为 115 只 · 79 条（旧锚 51 · 无锚引用 22 · P3当事实 6）rc=1。根因实证：该句最高共现锚唯一为 `concept_OpticalModuleLongTermSupplyAgreement`（分 13，`created_at` 2026-08-20，`OLD_DAYS=60`），REF_DATE 10-19 → []、10-20 → ['旧锚']、11-05 → ['旧锚']（77 天）。限制：用例仍读实时 `mapping/latest.json`，图谱后续改动仍可能改变判定；`--date` 回放仍以今天计龄（实施方已列，归 Doctor）。

## [ERR-20261119-001] 龙鱼标的库目录里出现 0 字节的 `market_data.db`（项目内不该有行情库）
**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · 按 Doctor 问答板 38A「复现条件已不存在」关闭：`find ~/Documents/Database/龙鱼-标的分析库 -name 'market_data.db*'` 零命中（含 -size 0 计数 0）；防复发教训 `通用教训.md` [G-X286]（第 4412 行）在盘；生成方未定位，按裁定不再追）（原：🔄 待签关闭（2026-12-03 Doctor 问答板 38A：按「复现条件已不存在」关闭——0 字节 market_data.db 已不在盘上（find 零命中）、两周未复发，生成方不再追；防复发移交通用教训 G-X286；待未参与实施的审核者核后落 ✅）（原：🔄 待修复（生成方未定位）））
**优先级**: 🟡 中
**触发场景**: 2026-11-19 `/conch database` 审查，复查子代理在 `Database/龙鱼-标的分析库/` 未跟踪件里发现。
**硬证据/最小复现**: `ls -la Database/龙鱼-标的分析库/market_data.db` → 0 字节，mtime 2026-11-18 11:05；`file` 判为 empty；git 未跟踪。同目录 `cockpit.db` mtime 同为 2026-11-18 11:05（cockpit-snapshot 班最后一次运行）。
**根因**: 未核。推断：某脚本以相对路径或拼错的路径打开 `market_data.db`，sqlite 在当前目录自动建出空库。现行几个脚本（`board_data.py:21`、`build_holdings_board.py:21`、`cockpit_data.py:45`）都按 `../Market-Data/market_data.db` 拼路径、走 `mode=ro` URI，按理不会建库；与 cockpit-snapshot 班同一分钟出现只是时间吻合，不能单独证明是它。撤回条件：找到真正的生成方。
**影响面**: 若有消费方按相对路径读到这个空库，会静默得到「无数据」；也违反「项目目录内不再新立行情库」（brain `CLAUDE.md` 文件落点规则）。cockpit-snapshot 班 2026-11-19 已停，复发概率下降。
**修复/建议修法**: ① 查 2026-11-18 11:05 前后运行的班与脚本（cockpit-snapshot 的云端运行日志、龙鱼库其他入口）哪一处以非 URI 方式连了 `market_data.db`；② 定位后改为 `file:...?mode=ro` URI 并 `uri=True`；③ 删除该空文件经 Doctor 同意后走回收站。
**预防门禁**: 只读连接一律 `sqlite3.connect("file:<绝对路径>?mode=ro", uri=True)`；漏写 `uri=True` 时会把 `?mode=ro` 当文件名建出空库（同族见 `Database/宏观研究体系/EAL/eal_v3_sealed_20261015/sealed-attribution-20261015.sqlite?mode=ro`、`Database/Market-Data/_archive/_DEPRECATED_错题残留_20260714/market_data.db?mode=ro`）。
**来源**: 2026-11-19 `/conch database`（`logs/2026-11-19-Database-conch审查与收尾.md`）。
**追记（2026-11-19 晚 · 生成方线索收窄，仍未证）**：Doctor 指出它「像公共数据库」——同名于 `Market-Data/market_data.db`，但只有 0 字节、不是副本。① 机制实测：Python `sqlite3.connect('不存在的路径/market_data.db')` 后查一个不存在的表报 `no such table`，留下 0 字节文件；`sqlite3` 命令行 `select 1` 同样留下 0 字节文件（`$TMPDIR` 实跑）。② 龙鱼库现行代码与班说明里没有不带 `../Market-Data/` 的写法（grep 实读，含 `scheduled-live-mirror`），代码本身不会建它。③ cockpit-snapshot 班说明第 1 步是先 `cd` 到挂载的 `Database/龙鱼-标的分析库` 再跑脚本，并要求「输出简报：锚定日…累计行数」；空文件 mtime 11:05:17，比 `cockpit.db` 末次写入 11:05:10 晚 7 秒，落在该班运行时段。推断：班里的代理在出简报时，以当前目录下的裸文件名 `market_data.db` 临时查锚定日，建出了空库。撤回条件：该班 11-18 那次运行记录里查不到这类命令。该班 2026-11-19 已停，复发面主要在别的「先 cd 再临时查库」的班。建议预防：班说明里凡要临时查库的，写明绝对路径或 `../Market-Data/market_data.db`，并用 `file:…?mode=ro` 加 `uri=True`。空文件无消费方（grep 无人按该路径读）；2026-11-19 Doctor 定「给命令删掉」，终端按「是文件且 0 字节」守卫删除，回读 `No such file or directory`。生成方仍未坐实，状态不变。同族跨项目，已升格 `permanent/通用教训.md` G-X286（2026-11-19 /save Doctor 勾选）。

## [ERR-20261122-001] `record_writer.upsert_analysis` 同日覆盖只按日期不看 scorer：后到的 deepseek 批跑抹掉当日 claude 腿条目
**状态**: ✅ 已修复（2026-12-03 · 未参与实施的独立复验 subagent 代签：record_writer 去重键为 (analysis_date, scorer)，tests/test_record_writer_keys.py 3/3、备份版 1/3（同日 claude 被 deepseek 抹掉复现）；调用方 score_with_llm 传 scorer=deepseek、write_aerospace 缺省归 claude，无依赖旧行为者；11-22 丢失 5 只 claude 条目是否回补另归 Doctor；原：2026-11-22 登记，12-03 CC 实施）
**优先级**: 🔴 高（金融评分数据静默丢失；周更日志称「27/27 落库」但现盘 22/27）
**触发场景**: 2026-11-22 周更班 06:12 UTC 写入 27 只 A 股双 scorer；09:06–09:08 UTC 另一场 deepseek 批跑（`Database/行业研究/consumers/龙鱼五力/reports/llm_score_*_20261122_0908xx` 30 只、`batch_out/batch_20261122_0906xx–0907xx`）重写 records，与常更重叠的 300308/300502/002463/002916/600183 五只 11-22 claude 条目被删。
**硬证据/最小复现**: ① 五只 records mtime 09:08:03–09:08:31 UTC，其余 22 只 06:12:42–06:12:56；② 五只 11-22 仅剩 deepseek 条目，`report_path` 指向 `…_20261122_0908xx.json`；③ `对比校正/全库_对比_20261122.md`（mtime 06:13）仍含五只 claude 11-22 分（如 中际旭创 88.0/92.0），证明覆盖前存在；④ `record_writer.py` L83–86：`rec["analyses"] = [a for a in … if a.get("analysis_date") != analysis_date]`——不区分 scorer。
**根因**: 去重键只有 `analysis_date`，两腿同日条目共用一个键；任何一腿同日重写都会删另一腿。
**影响面**: 常更标的 claude 腿时间序列出缺口 → 趋势（运营Δ）、对比校正、看板读数偏；周更日志「落库」声称失真。同根疑似：2026-11-15 同五只缺 claude（11-15 deepseek report 亦为 `…_20261115_090837`，推断未证）；2026-10-26 周更日志隐患①「同日覆盖使今晨他批维度级条目被替换」（`logs/2026-10/2026-10-26-龙鱼双scorer周更.md` L46）已见同族现象 ⇒ 至少第 2 次出现，应升格通用教训候选。
**建议修法**: 去重键改为 `(analysis_date, scorer)`（scorer 缺失时按 source/reviewer 归类）；补持久化负向测试「同日 claude 后写 deepseek，claude 条目仍在」；查明 09:08 批跑的来源班与是否应写常更标的；已丢的 5 只 11-22 claude 条目可从周更班产物/对比文件回补（须 Doctor 定是否回补）。
**预防门禁**: record_writer 写后断言「同日其他 scorer 条目数不减」；周更班落库回读改在班末与次日各核一次。
**来源**: brain-dream 2026-11-22 核对 `logs/2026-11-22-龙鱼双scorer周更.md`（盘上实读 + 未参与实施的 subagent 独立复核）；报告 `logs/dream/2026-11-22-dream.md`。
**升格**: 2026-11-23 与同族条目合并升格通用教训 [G-X291]（多写方共用记录的去重键须含全部区分维度 · Doctor 批 DRM-20261122-1231-02）
**回补核查（2026-12-03 · Doctor 批「查原始日志或备份，能还原原值就回补，否则登记缺失」）**: 结论＝**五只均未回补，登记缺失**——盘上找不到任何一只 11-22 claude 条目的完整原值（六维＋thesis＋engine_facts＋_meta），只剩总分与「相对 deepseek 的维度差」。逐处检索【实读】：① `龙鱼-标的分析库` 是 git 仓，五只 records 的提交历史为 10-27 `5f13c0a` 之后直接到 11-30 `c37b245`，后者在 11-22 09:08 UTC 覆盖之后，不含该五条；② 库内 `_bak/`（仅 688818/688322 两件 12-01 备份）、`archived/`（两件孤儿）、`artifact_backups/`（最新 09-12 tar）均无 11-22 内容；③ `对比校正/全库_对比_20261122.md`（06:13）有五只 claude 总分（中际 88.0、新易盛 84.0、沪电 82.5、深南 74.5、生益 83.5）与「deepseek−claude」逐维差，但没有 claude 六维原值，且当时的 deepseek 条目已在 09:08 被重写，逐维反推不可靠（亦属禁止的重算）；④ `趋势/常更标的_分数趋势_20261122.md` 与 `c37b245:_index/龙鱼个股库看板_暗.html` 的 hist 只有 (日期, 总分, scorer)；⑤ `行业研究/consumers/龙鱼五力/{batch_out,reports}` 11-22 文件全是 09:06–09:08 deepseek 批跑产物；⑥ brain `logs/2026-11/2026-11-22-龙鱼双scorer周更.md`、`logs/dream/2026-11-22-dream.md`、`龙鱼五力/_bak` 只有叙述与总分。claude 腿由云端周更班写入，其会话输入不在本机。影响：五只 claude 腿 11-15、11-22 两期断档（11-08 → 12-01），趋势与对比按缺期处理，不补数。

## [ERR-20261201-001] `score_subitems.write_lib` 按「ts_code_当日简称」拼记录路径：简称漂移（除息 XD 前缀 / -W 后缀）另起孤儿文件
**状态**: ✅ 已修复（2026-12-03 · 未参与实施的独立复验 subagent 代签：record_writer._record_path 按 ts_code 前缀定位，test_name_drift_writes_back_to_existing_file 新版过、备份版失败（另起 688818.SH_XD电科蓝.json）；records/ 132 件无同 ts_code 重复文件；write_lib 侧 12-01 已验收 PASS；原：write_lib 12-01 修复并验收，record_writer 同根子项 12-03 CC 补修）
**优先级**: 🔴 高（金融评分时间序列静默断裂；写库日志照样打印 written）
**触发场景**: 2026-12-01 龙鱼双 scorer 周更（11-28 漏跑补跑），deepseek 腿 27 只全部打印 `written`，但 688818.SH 写到 `records/688818.SH_XD电科蓝.json`、688322.SH 写到 `records/688322.SH_奥比中光-W.json`（各 1 条），正本 `688818.SH_电科蓝天.json` / `688322.SH_奥比中光.json`（48 条）没有 12-01 条目。
**硬证据/最小复现**: ① `ls records/688818* records/688322*` 各 2 个文件，孤儿 mtime 2026-12-01 07:09/07:11、正本 11-22；② `score_subitems.py` 原 `write_lib`：`path = os.path.join(LIB, f"{ts}_{name}.json")`，`name` 取 pack `stock.name`（tushare 当日简称）；③ 姊妹脚本 `write_claude_score.py` 按 `startswith(ts+"_")` 找既有记录，不受影响。
**根因**: 记录主键实际是 ts_code，但 deepseek 写库器用会漂移的简称拼文件名。
**影响面**: 下游 `build_dual_compare` / `score_trend` / `build_dark_board` 按文件读，会出现同代码两条记录、ds 腿序列断档；不止常更标的，凡 tushare 简称临时变化（除权除息日 XD/XR/DR、-W、ST 帽子）的标的都会中招。
**修法（已做）**: ① `score_subitems.write_lib` 改为先按 `ts_code_` 前缀找既有记录，找不到才按简称新建（备份 `龙鱼五力/_bak/score_subitems.py.bak_2026-12-01_name-drift-path`）；② 两个孤儿的 12-01 deepseek 条目并回正本（正本备份 `龙鱼-标的分析库/_bak/*.bak_2026-12-01_pre-orphan-merge`），孤儿移入 `龙鱼-标的分析库/archived/*.archived_2026-12-01`（未删）；③ 负向自测：临时库放 `000001.SZ_旧名.json`，以简称 `XD新名` 调 `write_lib`，结果写回旧名文件、未新建文件【实跑】。
**预防门禁**: 写库器一律以 ts_code 前缀定位记录；周更班落库回读加「每代码恰 1 个 records 文件」断言。`record_writer._record_path` 同样按简称拼路径（未改，属同族隐患，另见 ERR-20261122-001 同文件）。
**来源**: 2026-12-01 longyu-weekly-dualscorer 补跑班（`logs/2026-12-01-龙鱼双scorer周更.md`）。
**同族**: 与 ERR-20261122-001 同属「多写方共用记录、主键/去重键不全」族（G-X291）——本条为同族第二次复发，应并入 G-X291 追记。
**独立验收（2026-12-01 · 未参与实施的审核 subagent）**: PASS — 备份↔现行 diff 仅 ts_code 前缀定位改动，负向复测（临时库 000001.SZ_旧名.json + 简称 XD新名）写回旧名文件且未新建；27 只常更 A 股各恰 1 个 records 文件、12-01 deepseek/claude 各恰 1 条；两正本 48→50 条无丢失（11-22 条目在），孤儿已入 archived 且其 12-01 deepseek 条目与正本完全相等；三份产出 mtime 12-01 且不含孤儿简称。

## [NOTE-20261203-001] `build_dark_board.py` 写完本地原件后仍去覆盖已退役的桌面侧栏旧版：Code 标签沙箱里以 PermissionError 退出，退出码非零掩盖「原件已生成」
**状态**: ✅ 2026-12-04 未参与实施的审核者独立复验 PASS_WITH_LIMITS · 证据：与备份 diff 仅一处（撤 `open(artifact,'w')` 一段），加写入拦截、把原件输出指到临时目录实跑，退出码 0、对 artifact 路径零读零写（旧版同法跑在第 313 行被拦，作对照），侧栏文件与本地原件 md5 前后未变；限制：文件头说明、`main()` 说明、第 26 行与第 297 行注释仍写「就地刷新／覆盖 artifact」「喂 update_artifact」，与现行为不符，未改；未在生产路径上原样实跑（原：🔄 已修待验（2026-12-04 Doctor 问答板 5A：`_index/build_dark_board.py` 去掉覆盖侧栏旧版一步，artifact 路径只在无模板时用于一次性 bootstrap（只读）；备份 `_index/_bak/build_dark_board.py.bak_2026-12-04_no-sidebar-overwrite`；实施者只做了语法检查，待未参与实施的审核者复验）（原：⚠️ 已知风险（未修 · 是否去掉覆盖侧栏旧版一步待 Doctor 定））
**优先级**: 🟡 低（本地原件完整；只影响退出码与日志观感）
**触发场景**: 2026-12-03 Code 标签本机手动跑龙鱼双评分器周更第 6 步 `python3 _index/build_dark_board.py`。
**硬证据/最小复现**: 输出 `PermissionError: [Errno 1] Operation not permitted: "/Users/lunarabbit/Claude's workspace/Artifacts/longyu-stock-library/index.html"`（脚本第 313 行 `open(artifact, 'w')`）；同时 `_index/龙鱼个股库看板_暗.html` mtime 已前进到 2026-12-03 22:52、1,383,091 字节——第 309 行写本地原件在前，已成功。
**根因**: 脚本第 30 行仍把桌面侧栏旧版路径列为候选 artifact，路径存在即覆盖；该路径在 Code 标签沙箱可读不可写。2026-11-30 Doctor 已裁「桌面侧栏旧版不再更新」，脚本没跟着改。
**影响面**: 仅 Code 标签本机执行。云端班够不到该路径，走的是「无 artifact」分支，不受影响。调用方若按退出码判成败，会把成功的原件生成误判为失败。
**建议修法**: 去掉覆盖侧栏旧版一步，或把它包进 try 并改成告警（退出码仍为 0）；模板 bootstrap 是否还依赖从该路径读，改前先核。
**预防门禁**: 本机跑第 6 步后以本地原件的 mtime 与 `const PAYLOAD` 是否含当日数据为准，不以退出码为准。
**来源**: 2026-12-03 Code 标签 /resume 场手动周更（本条登记时未改脚本）。
