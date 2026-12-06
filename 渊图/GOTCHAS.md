---
title: 渊图 · GOTCHAS（已知坑）
tags: [渊图, gotchas]
created: 2026-05-14
updated: 2026-12-03
status: active
type: resource
project: 渊图
---

# 渊图 · GOTCHAS（已知坑）

<!-- 2026-06-24 错题本积压复盘：3 条 ⏳ 已消化 →
     ERR-20260614-002 relation 死字段 ✅ 已净化（P2）；
     ERR-20260608-003 provenance 🟧 第①步已修+单测，第②步另立 PRD（P1）；
     ERR-20260614-001 TPU ✅ 已结案（谱系理顺单脉 + 伞节点 Doctor 定为保留世代锚）。
     当前开放 ⏳ = 0；待 Doctor 决策 = 1（ERR-003 第②步 kg_ingest 覆盖率根治 PRD 是否启动）。
     2026-06-24（二轮）：manifest `brain.gotchas` 3→1 回写（上轮只改本注释、漏回写 manifest 致看板仍显 3）；
     口径＝🟧/⏳/⬜ 未闭环计数，apply 后 =1（仅 ERR-003 第②步待PRD）。BACKLOG-20260624-001 方案就绪待 apply；派工健康埋点 ✅ 已做。
     2026-06-25：ERR-003 第②步 forward 已实装（Route A·非 PRD）→ ✅；BACKLOG-20260624-001 已 apply commit 9e9a259 → ✅。当前开放 🟧/⏳ = 0；唯一 followup = ERR-003 历史 207 孤儿回填（数据卫生·非坑）。看板 brain.gotchas 应随之 1→0（待重建 asset-dashboard.html）。
     2026-08-08 错题本复盘（GAI 计数 14 开放逐条现核）：真开放仅 1 条＝ERR-20260801-001（🟥 11 节点被吞待 Doctor 专场还原，TODO 段首在挂）；
     12 条 NOTE/认知类实质已闭、因缺标准 **状态** 行（或状态写在「类型」行/关键词不在闭集）被计数误开 → 逐条补状态行（✅ 已沉淀/已根治/已知约束），条目留档不迁；
     NOTE-20260718-002 重号拆分——「重指边去重」改号 NOTE-20260718-004（「研报数字回原报告」保留原号：决策记录×3、日志×3、核实札记×2 共 8 处引用零断链）。
     当前开放 🟥 = 1（ERR-20260801-001）。计数口径提醒：本文件计数器按 `## [` 切块、认行首 `**状态**` 行的 ✅ 系关键词——新条目务必按模板写状态行。
     2026-08-15 畸形收口：ERR-20260801-001 已还原+核验闭环（08-13 还原 · 08-15 收口）→ 当前开放 🟥/⏳ = 0。
     2026-08-20 错题本积压复盘（Doctor「审查并修复」批全案 · 看板口径 gotchas=3）：三条消化——
     NOTE-20260819-002（🔄 已修·CC 独立复核背书·✅ 待 Doctor 落签——第 13 项门禁在盘）；
     NOTE-20260819-001（✅ 已销账——Doctor 批全案确认 · description 空=0 实读）；
     NOTE-20260816-002（状态词「已固化流程」不在计数闭集被误开 → 回写 ✅）。
     另 FIX-20260626-001「待 apply」过时尾巴摘除（canonical _meta 留痕在盘）。当前开放 = 0（NOTE-002 待落签算 1 条待 Doctor 动作）。
     2026-09-14 错题本积压复盘（Doctor「审查并修复」批全案 · 积压口径 3 条=真待修复/待裁）：三条仍开——
     NOTE-20260911-001（价格层 as_of 畸形日期 · 🔄 待修复 · 防再犯已提炼 CLAUDE.md）、
     NOTE-20260911-002（yuantu_scoring 参与结构评分 · 🔄 待修复·方向性归 Doctor 裁 · 防再犯已提炼）、
     NOTE-20260826-001（结构瑕疵三观察 · ⚠️ 待裁 · 检查清单已提炼）。
     另 5 条已修待验（ERR-20260820-001/NOTE-20260901-002/NOTE-20260828-001/NOTE-20260901-001/NOTE-20260910-001）
     证据实读核过（边完整性/OISA/胜宏 props/find_latest_kg/wiki 2285 卡差集+prop_table 映射）· ✅ 落签归 Doctor；
     NOTE-20260816-001 状态词归一 ⚠️。消化后计数：仍开 🟥/⏳ = 0 · 🔄 待修复 = 2 · ⚠️ 待裁 = 2 · ✅ 2026-09-14 晚 Doctor 批「批准收取」→ 5 条已落签（CC 代记）。
     2026-09-15 错题本消化（Doctor 批「批 P1 三项执行」· conch scan 6555 文件 0 obsolete）：积压 3 条——
     NOTE-20260826-001 → 🔄 已修待验（观察① 2 节点自然销账·第 17 项门禁实装·负向测试 4/4·②③维持）；
     NOTE-20260911-001 → 🔄 已修待验（price_query 归一+校验+_stale fail-closed+存量 1 行归正·latest 重建 0 残留）；
     NOTE-20260911-002 → 维持 🔄 待修复（方向性归 Doctor 裁·P2 挂账）。
     消化后计数：✅ 59（含 2 条独立审核代签）· 🔄 待修复 1（NOTE-20260911-002 方向性归 Doctor 裁）· ⚠️ 待裁 3 · ⏳ 0。 -->


> 排查超过一轮的问题都该记录在这里。CC 遇到报错并解决后**立即**回写，无需 Doctor 提示。
> 实时操作日志写在 `Database/行业研究/渊图_GOTCHAS.md`（原写 `Projects/渊图/GOTCHAS.md`，该目录不存在 · 2026-11-05 审计订正）；这里是沉淀+索引。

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

## [NOTE-20261015-001] desc 合并幂等判据前缀太短——「【2026-10-1」误命中存量旧批注戳，4 节点增量漏合并

**状态**: ✅ 已修复（2026-10-15 独立验收 PASS_WITH_LIMITS · 代签者=未参与实施的审核 subagent · 授权=Doctor 2026-09-01 常设授权「事实性修复由未参与实施的 subagent 独立验收后代签」· 证据：见本场验收报告）
**优先级**: 🟡 中
**触发**: 2026-10-15 帕米尔十篇批收口场——desc 合并脚本（`outputs/cc_desc_merge_20261015.py`）幂等判据 `inc[:10] in cur or inc[:12] in cur`；`inc[:10]`＝「【2026-10-1」，与存量 desc 中 10-10 批旧戳「【2026-10-10 帕米尔四篇批增量」共享前 9 字符 → 4 个节点（`concept_USContentThreshold65_BOM`/`company_Coherent`/`company_Mitsui`/`company_Lumentum`）被误判「已应用」而跳过，实跑输出「应用 28/跳过 4」，但 4 节点 desc 中并无本批戳（实读 find 全 -1）。
**根因**: 幂等判据用固定短前缀子串，与目标语义（「本批戳是否已在」）不匹配——判据应问完整批注戳是否存在，而非任意近似前缀是否出现；短前缀与历史批次戳共享前缀即误命中。
**影响面**: 4 节点 desc 增量漏合并（props 已由 promote 正常并入，仅 desc 层缺失）；第一次 commit 的 canonical 缺 4 段 desc 增量。
**修复**: `outputs/cc_desc_merge_fix4_20261015.py`——按完整戳（「帕米尔十篇批增量」in cur）幂等重放 4 段增量；备份 `backups/bak_pre_descfix4_20261015`；复读验证 4/4 在盘；计数守恒 7159/7760。
**预防措施**: desc 合并/增量回放类脚本的幂等判据一律用**完整批注戳**（含批次标识词的 ≥12 字串或 `STAMP in cur`），禁用纯日期短前缀子串匹配；与 NOTE-20260926-001「判据复用检测器本体、禁自写正则」同族（判据设计缺陷族）。
**来源**: 2026-10-15 帕米尔十篇批收口场（会话内实读逮出 · 修复脚本+备份在盘）

**验收（2026-10-15 · 独立审核者）**: PASS_WITH_LIMITS —— V1-V6 全过：4 节点增量在盘且与 DESC_DUMPS 逐字一致、其余 28 节点无损、7159/7760 守恒、备份↔当前 diff 恰为 4 段 description、幂等重放 4/4 跳过 0 应用；唯一限额＝验收书预期全图戳计数 32 与实际 29 不符（3 个 DESC_DUMPS 条目用异形戳「公开证实增量/观察/WMO 官方通报」不含本批戳词，属验收书计数笔误、非修复缺陷）。

## [NOTE-20260819-002] 今日帕米尔批 QA 漏跑「半空节点」检查——3 个 desc+props 双空节点过门入图

**状态**: ✅ 已修复（Doctor 2026-08-26 /todo 问答板落签「③落签✅销账」· CC 代记留痕 · 证据：`rules/kg_promote.py` L32-42 第 13 项实读在盘 · 自测 5/5 记录核 · canonical 零误动）＋ **预防门禁第 13 项已实装**（2026-08-19 Doctor 批 · `kg_promote.py` 新节点 description/props 双空断言 · 自测 5/5：双空硬拦×2 / 半空提示不拦 / 正常通过 / 悬挂回归 · canonical 零误动）
**优先级**: 🟡 中
**触发**: 2026-08-19 帕米尔 3 篇 batch QA 场——CC 沙箱 QA 跑了结构 8 项/数组元素/desc 缩减/span 缺失率，**漏跑第 10 项「半空节点」检查**；今日批 3 个新节点（`concept_SixAxisForceSensorPriceRange`/`concept_MetalStrainGaugeTechRoute`/`concept_MEMSSixAxisForceSensor`）desc 与 props 双空仍通过 promote 门（kg_promote 门本身不含半空检查——半空属 CC 沙箱 QA 清单职责）。
**根因**: ① kg_promote 一键门与 CC 沙箱 QA 清单职责边界不清——门内 12 项无半空检查，半空检查靠 CC 每次手工记得跑；② CC 本场漏跑（QA 清单执行无 checklist 强制）。
**影响面**: 3 个空壳节点入 canonical（数据在 raw 源文件中不丢，图谱侧 desc/props 层缺失）。
**修复**: 2026-08-19 具身手术内补 desc/props（源=帕米尔 08-19 六维力纪要实读）。**追记（审查员留痕①）**: 补壳首版误写非 schema 键 `desc`——节点描述字段是 **`description`**（消费端读此键），且术前 3 节点 description 已非空（仅 props 空，「双空」判定本身有误）；独立审查发现后已合并补丁（新内容并入 description、删 desc 键，全图 desc 键残留 0）。**教训**: 图谱节点字段名以 schema 为准（description 非 desc），改前先读一个存量节点样例。
**预防门禁**: 建议 kg_promote 门内加第 13 项「新节点 desc/props 双空断言」（与第 12 项 span 同位置）——候选，待 Doctor 批；或 CC QA 清单固化为脚本一条命令（qa 脚本化）。
**同族/来源**: NOTE-20260819-001（desc 空挂账）· Boss老白 P2「空壳节点补全」同族。→ 2026-08-19 具身智能线手术场。

## [NOTE-20260819-001] Boss老白 P2 存量 4 节点 desc 空——本批撞 id 转 update 暴露

**状态**: ✅ 已销账（2026-08-20 Doctor 批全案确认 · 证据：canonical 实读 4977 节点 description 空 = 0，4 节点均已非空——自然回填完成）
**优先级**: 🟢 低
**触发**: 2026-08-19 帕米尔 3 篇入库，胜宏 PCB 篇 LLM 把 4 个存量节点当「新节点」输出（`concept_RubinSwitchTrayMaterialShare` / `product_NvidiaVR200` / `concept_SupernodeSwitchTrayCompetition2026` / `concept_MSAPYieldGapTechnologicalAccumulation`），kg_ingest span 校验警告「缺失 4」→ 合并时 id 撞 canonical 存量转 update（存量豁免，第 12 项实算 0/36 过）。
**根因**: 4 节点为 Boss老白 P2 批（08-16）产出，desc 层为空（props 有料 2~12 键——信息未丢，仅缺 desc 叙述层）；08-16 批「空壳节点补全」未覆盖 desc 空形态。
**影响面**: 4 节点 desc 为空；不影响结构校验与查询（props/边完整）。
**建议修法**: 下批 LLM 触及或手工 patch 时补 desc；或并入未来「desc 空节点全图扫描」专项（与 NOTE-20260815-001 desc 质量族同族）。
**预防门禁**: 第 10 项「半空节点」检查若扩为全图存量扫描可提前暴露；当前只查本批新增。
**来源**: 2026-08-19 帕米尔 3 篇入库 QA 场。

## [NOTE-20260815-001] batch LLM 缩写覆盖既有富 desc——QA 第 11 项已固化（`rules/check_desc_shrink.py`）

**状态**: ✅ 已修 + 已配检测脚本（2026-08-15 · 15 节点恢复/合并；`rules/check_desc_shrink.py` 落仓并自测通过——对未修 _v2 报出 15 处、对 canonical 报 0）**优先级**: 🟡 中

**触发**: 08-15 帕米尔 15 篇 batch 后沙箱 QA，抽查沃尔德篇「更新节点 120」（异常大）时发现 `company_Apple` desc 228→23 字。全量扫出 **15 个节点** desc 被缩写覆盖（阈值：缩短 >10% 且 >30 字），最重的几个：`company_Apple`（韬定律 N2 客户身份/UALink 创始全丢）、`concept_HumanoidRobotVisionPerception`（三条技术路线细节丢）、`concept_TauLawHardwareImplementation`（器件/封装/系统三层体系丢成一句话）。另有 `concept_AIInfraHardwareDemandPeak2027` 的 props 被清空成 {}。

**真因**: LLM 对 update 节点写缩写 desc，`kg_merge` 的顶层 description 是整替换（NOTE-20260626-001 的深合并只保护 properties/_meta）；**8+1 项校验（悬挂/自环/重复/非法 type/大小写/半空/超集/数组元素）没有一项查 desc 缩减**——半空检查只查「desc 为空」，不查「变短」。

**处置**: 12 个纯退化恢复 base desc；3 个新 desc 带增量信息合并保留（三星天津 2026 底 +20% 产能、三环工程能力/成本良率、MLCC 转换比 4 倍→迭代后 5-6 倍）；props 恢复 1。

**预防**:
- **已固化**：`rules/check_desc_shrink.py`（QA 第 11 项「desc 不缩减断言」）——对比 base 与 candidate，`len(desc) < 90% × base 且差额 >30 字` 即报，退出码 1（2026-08-15 自测：对未修 _v2 准确报出本批 15 处、对 canonical 报 0）；
- 编号注记：质检门第 10 项已被 08-15 三轮专场占用（file 存在性断言），本条检测为第 11 项；
- 或 kg_merge 对 description 做「patch 短于 base 则保 base」保护——触入库主链，另议；
- 与 ERR-20260719-001 同族：LLM 逐节点自由裁量、部分对部分错，混合污染难查。本批沃尔德篇 120 个 update 里只有少数出问题，若无阈值扫描极易整批漏过。

**追记 2026-09-05（同族第 4 次复发 · 六篇批 · 形态升级：整段替换而非缩写）**: 98 个 update 中 **16 个 desc 被 LLM 整段重写**（15 处需合并 + 1 处语义等价）——如 `company_Yingliu` 身份句（西门子 H 级叶片中国独家/卡脖子补位）被「更新：…」数据句整段顶掉；`concept_LuxshareGoogleOpticalCooperation` 旧口径（2026 入 AVL·LPO 独家·月 12 万只）与新口径（审厂验证中·2027Q2 批量）并存才完整。**`check_desc_shrink.py` 只命中 1/16**——它只查「变短」（<90%×base 且 >30 字），不查「替换且变长」。CC 以「base/v2 互含审计」（互不为子串即列）全量扫出，base 主+增量合并修复（`outputs/cc_qa_fix_20260905.py`）。**预防门禁候选**：check_desc_shrink 增「整段替换检测」模式（互不含即报·人工甄别增量追加），属工具功能新增——待 Doctor 批。**应升格**：同族第 4 次（08-15/08-27/08-30/09-05），按合同登记「应升格通用教训」（LLM 对 update 节点逐节点自由重写事实载体族），升格由 Doctor 裁。**来源**：2026-09-05 帕米尔六篇批入库 QA 场。

**追记 2026-09-09（同族第 5 次复发 · Boss老白 16 条转写批 · merge_safe 路径）**: 262 个 update 中 **6 个 desc 缩写覆盖**——`concept_CXL4_0` 361→92、`concept_PCBFundamentalLogic` 228→24 最重，另有 SKHynix/NVLinkBandwidthEvolution/HBM4/YMTC。extract 单篇模式 + `kg_merge_safe` 增量合并同样触发（非 batch 特有）——LLM 对 update 节点写缩写 desc 是跨路径系统性行为。base 主+增量合并修复（`outputs/cc_qa_desc_restore_bb_20260909.py` · 备份 bak_cc_desc_restore_20260909）。**同族第 5 次 · 升格通用教训候补已 2 连**。**来源**：2026-09-09 Boss老白 16 条转录批 QA 场。

**追记 2026-09-11（同族第 6 次复发 · 帕米尔 5 篇批 · batch 路径）**: 68 个 update 中 **4 个 desc 缩写覆盖**——`company_Innolight` 66→18（旭创核心公司！）、`company_QingheJingyuan` 177→53、`concept_TIM2GapPad` 202→61、`concept_TIM1PhaseChange` 216→85。base 主+增量合并恢复（`outputs/cc_qa_fix_20260911.py` · 带「2026-09-11 帕米尔批增量」批次戳）。**同族第 6 次 · 升格通用教训候补已 3 连**——check_desc_shrink 的「整段替换检测」模式（09-05 提案）仍未实装，本次 4 例均为纯缩写、被第 11 项命中 4/4（形态未升级）。**来源**：2026-09-11 帕米尔 5 篇批入库 QA 场。

**追记 2026-10-26（同族第 7 次复发 · 帕米尔 10 篇批 · batch 路径）**: 304 个 update 中 **1 个 desc 缩写覆盖**——`company_GaokaiTechnology` 160→35（2026-10-02 治理注记段「口径·独立来源限定」全丢；本批增量仅「北方华创外部零部件供应商之一」）。**形态新点**：本批 ingest 已带「存量 desc 保护闸」（日志自陈「整体覆盖、已合并而非覆盖」），仍拦不住 LLM **重写型缩短**（非整段复制覆盖型）——保护闸只拦整段替换，短写型照过。第 11 项 check_desc_shrink 命中 1/1（检测链正常），base 主＋增量合并恢复（`surgery_merge_20261026_pamir10.py` 内）。**同族第 7 次 · 升格通用教训候补已 4 连**（08-15/08-27/08-30/09-05/09-09/09-11/10-26）· 整段替换检测模式仍未实装。**来源**：2026-10-26 帕米尔 10 篇批入库 QA 场。

## [NOTE-20260814-001] 手工 patch update_nodes 的 `updated_at` 必须放条目顶层（放 properties 里会被静默 kept_base）

**状态**: ✅ 已实证修复 **优先级**: 🟡 中

**触发**: 2026-08-14 NV CPO 量产 patch 首跑 promote，Merge Diff 报 `Nodes Updated (2) (kept_base)`——props 一条没落地、仅 data_sources 追加，且脚本零报错。复读 canonical 才发现 props 未变。

**真因**: `kg_merge._merge_node` 的时戳闸读 `patch_node.get("updated_at")`（**顶层**字段）。DUV 旧样例（`_v3_20260728_国产DUV量产_manual.json`）把 `updated_at` 放进了 properties → 顶层解析为空 → patch_ts=datetime.min < base_ts → 静默走 kept_base 分支。当时无人复读 props，该 patch 的 update 实际从未生效（历史副作用未知，属 ERR-20260718-002 族「宣称完成未核」）。

**规则**:
- 手工 patch 的 update_nodes 条目：`updated_at` 放**顶层**（与 id 同级），properties 只放事实 props。
- patch 落盘前用真函数预检：`from kg_merge import _merge_node; _merge_node(base, u)[1]` 必须 == `"took_patch"`；或 promote 后看 Merge Diff 的 `(kept_base/took_patch)` 标注，kept_base 即未生效。
- 首跑 kept_base 不丢数据（data_sources 已并、边已入、边幂等），修 patch 后二跑即补齐，无需回滚；`_merge_data_sources` 按 (file, reference) 去重，重跑无重复追加。

## [NOTE-20260926-001] 口径辅助注释键禁含 `_caliber_` 子串——QA 第 18 项按子串判，注释键会撞七闭集闸

**状态**: ✅ 已闭（2026-11-05 · 未参与实施的审核者独立核验 PASS_WITH_LIMITS · 两条正式写盘链已机器强制；手术直写脚本仍属使用纪律） **优先级**: 🟡 中

**触发**: 2026-09-26 HBM4 口径标注 patch（`mapping/_v3_2026-09-26_HBM4口径标注_manual.json`）给 `product_HBM4ForVR200` 加了两把键——正经锚键 `cost_per_rack_caliber_industry_2026e_usd`（`industry` ∈ 七闭集，合法）＋ 一把**辅助注释键** `cost_per_rack_caliber_note`。QA 第 18 项当场报 `🔴 未知 scope: 'note' 不在七闭集` → **结论 FAIL**。

**机制**: `rules/check_caliber_conflicts.py` 的 `ANCHOR_ANY = re.compile(r"_caliber_([a-z_]+)")` 是**子串匹配**——键名里只要出现 `_caliber_`，其后那段词就必须落在七闭集，**与它是不是「锚键」无关**。设计如此且正确：口径锚命名空间被独占，辅助键不得挤进来。

**规则**:
- 口径锚键**只**用 `{指标}_caliber_{scope}_{时点}`，`scope` 必须落在七闭集（self_reported / industry / official / market_rumor / qualification / actual / forecast）。
- **辅助注释/说明键一个字都不能带 `_caliber_`**——本场改名 `cost_per_rack_bom_row_note` 后通过。同理避开 `_scope_`（存量 `service_scope` / `product_scope` 已占该语义）。
- **门禁 FAIL 时 canonical 已写**：`kg_merge_safe` 先写盘，第 18 项**不在其写盘链上**。**⚠ 订正（2026-09-26 · 第二轮独立复验方实测）**：本条初稿写「第 18 项是**事后**跑」，**不准确**——`grep -rn "check_caliber_conflicts"`（排除 `__pycache__`/`backups/`）全仓仅 4 处命中：脚本自身 · 负向测试 · 本场手术脚本 · `CLAUDE.md` 两行。`rules/kg_promote.py` 的门禁**只到第 17 项**；`kg_merge_safe.py` 是第 9/10/14 项 ＋ 同三元组闸，随后即备份 → 写 canonical。⇒ **第 18 项无任何自动调用点，只在有人手工跑时才存在**。本场之所以能验到 exit 0，纯因实施者手工跑了它。CLAUDE.md 质检清单把口径检测写成体系内一员，与实装不符。⇒ 落盘前**必须手工**跑 `python3 rules/check_caliber_conflicts.py`（建议挂进写盘链，归 Doctor 裁）。
- **props 删键只能走专门脚本**：`kg_merge._deep_merge_dict_fields` 明写「无法再通过 patch 删除某个子键（本库 props 为累加事实，可接受；如需删走专门脚本）」——本场即写 `outputs/cc_fix_hbm4_caliber_key_20260926.py`（备份 ＋ 断言 ＋ fail-closed）。**⚠ 写这类守卫脚本时，判据正则必须 import 检测器本体复用，禁自写**：本场首版守卫用 `group(1).split("_")[0]` 把 `self_reported` 切成 `self`，误报 `concept_LinktelAOCGrossMargin` 的**合法**锚键；fail-closed 拦下了（没写盘），但方向差点被带偏。

**来源**: 2026-09-26 场（Doctor 裁「两条都批」之①执行中自伤 ＋ 自修 · 手术脚本 `outputs/cc_fix_hbm4_caliber_key_20260926.py` · QA 复跑 exit=0 · 锚键 4 · 未知 scope 0）

**追记同日（接线已修 · Doctor 2026-09-26 批「挂进写盘链」）**: 本条登记的根因（**该闸无自动调用点**）**已修**——两条写盘链各补一道「第 18 项」，均卡在**任何写盘动作之前**：`rules/kg_promote.py`（原先门禁只到第 17 项）与 `kg_merge_safe.py`（原先只跑第 9/10/14 项 + 同三元组闸）。两条链**复用检测器本体**（`import check_caliber_conflicts`），不自带 scope 字面量，杜绝双处漂移。持久化回归测试 `rules/test_gate18_wiring.py` **6/6 PASS**（每条链各跑正/负两向：负向要求「非零退出 ＋ 含第18项 ＋ 目标 canonical 逐字节未变」；正向要求不误拦；另含接线同源检查），全程在 tempdir 隔离树内跑、**不触碰真 canonical**。
**⚠ 顺带修掉一处连带空转（同场实测发现）**：`kg_merge_safe` 原写 `merge(base, patch, dry_run=args.dry_run)`，而 `merge(dry_run=True)` **不返回已应用图**（`if not dry_run:` 跳过 append，L169/178/193/202；该函数 `deepcopy(base)` 起手，不改 base、不写盘）⇒ 干跑模式下 `merged` 实为**未应用的 base**，令下游的**同三元组检测**与我新增的口径闸**双双空转**（实测：干净图 + 非法锚键的干跑里，口径闸数到「锚键 0」、非法键零报警）。已改为恒以 `dry_run=False` 在内存应用，不写盘由下方 `if args.dry_run: return` 保证。**⇒ 这同时是一条存量旧账：同三元组闸在干跑下此前一直没在查。** 备份 `kg_merge_safe.py.bak_20260926_pre_gate18` · `rules/kg_promote.py.bak_20260926_pre_gate18`（可回退）。
**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：独立核验 21 次实跑全过 —— `python3 rules/test_gate18_wiring.py` 实跑 **6/6 PASS（exit=0）**；另在 `/tmp` 隔离树**自造** 5 类违规（未知 scope ／ 七闭集词尾缀变体 `industryy` ／ 同 base 同 scope 多值真冲突 ／ 缺 scope 段 ／ 多锚）× 两条链 = 15 次负向实跑，`kg_merge_safe.py`（`--dry-run` 与实写两态）与 `rules/kg_promote.py` **全部 exit=1、输出含「第18项未过」、真 canonical sha256 前后均 `99e9d579…` 逐字节未变**，且被拦的运行**连 `backups/` 都未创建**（＝闸在任何写盘/备份动作之前的硬证明）；6 次正向（干净图 ＋「同 base 同 scope 同值」对照）全部放行、零误拦；变更面受控 —— `diff kg_merge_safe.py <其 pre_gate18 备份>` 仅 2 处 hunk（`dry_run` 恒 False 订正 ＋ 第 18 项）、`diff rules/kg_promote.py <其 pre_gate18 备份>` 仅 1 处 hunk（第 18 项），两条链均 `import check_caliber_conflicts` 不含 scope 字面量。附注（不改本次判据）：锚键若挂在**边 `properties` ／ 节点顶层字段名 ／ `properties` 内嵌 dict** 三处位置则不在扫描面，两条链均不拦；canonical 现零实例。
**✅ 落签（同日第二次 · 未参与实施的审核者 · 独立核验后自主落签）**：「扩面」独立核验 —— ① **三处旧绕过均已堵**：`check()` 经 `_iter_keys` 递归产出 nodes／edges **各自顶层键 ＋ 其内任意层级 dict／list 的键名**，`_scan` 对节点与边同款调用；本审核者**自造**夹具（非法键 `zzz_caliber_bogusword_2026`，不复用被测方夹具）逐类实跑 —— 边 `properties` ／ 节点自身顶层字段名 ／ `properties` 内嵌一层，检测器各报 1 处（旧版 `check_caliber_conflicts.py.bak_20260926_pre_broaden` 同夹具三处 **viol 全 0**），经 `kg_merge_safe.py` **实写态（不传 `--dry-run`）** 全部 **exit=1 ＋ 输出含「第 18 项未过」＋ 真 canonical sha256 `4e54c9ca…` 前后逐字节未变 ＋ `backups/` 零新增**。② **第四处**：节点／边**之内**未找到（边自身顶层字段名 ／ 属性嵌三层 ／ list 内 dict ／ list 套 list ／ `data_sources[]` 元素键 ／ `_meta` 嵌套 ／「缺 scope 段」落在内嵌层 —— 7 类自造夹具全部拦下）；**但节点／边之外仍余一处**：`rules/kg_promote.py` 用 `shutil.copy(batch, CANON)` **整文件覆盖**，图根层（如 `metadata` 内）的 `_caliber_` 违规键**不进 `check()` 扫描面** ⇒ 隔离树实测**过闸落盘**（`kg_merge_safe` 侧不可达 —— `merge()` 只读四数组、patch 图根键不落图，已实测）。③ 测试：`python3 rules/test_gate18_wiring.py` **12/12 PASS（exit=0）** · `python3 rules/test_check_caliber_conflicts.py` **8/8（exit=0）**。④ 遗留（不改本次判据）：冲突**成组**仍只在 `properties` 顶层下探，同 base 同 scope 分处不同嵌套层不报（docstring 已声明为设计）；上方原「附注（不改本次判据）…三处位置则不在扫描面」**自本轮起作废** —— 三处已堵，仅余图根层一处。
**✅ 落签（2026-11-05 · 未参与实施的审核者 · 独立核验后自主落签）**: PASS_WITH_LIMITS —— ① 上轮遗留「图根层绕过」已堵：`rules/kg_promote.py` 第 18 项现同时跑 `check()` ＋ `check_graph_root(b)`，均在备份／`shutil.copy` 之前；`kg_merge_safe` 侧 patch 图根键不落盘（自造 M1 夹具实写后 canonical 不含 `caliber`）。② 实跑 `rules/test_gate18_wiring.py` **16/16 rc=0** · `rules/test_check_caliber_conflicts.py` **8/8 rc=0** · canonical 实跑 `check_caliber_conflicts.py` 锚键 22／违规 0 rc=0 · canonical 图根 `check_graph_root` 0 处。③ 自造 /tmp 隔离树违规夹具 9 类（promote：根层直挂键／metadata 内 list 套 dict／根层缺 scope 段／根层多锚／properties 内 list 套 dict／同 base 同 scope 异值／复数尾缀 actuals；merge_safe 干跑＋实写：update_nodes 嵌套 list／边自身顶层字段）全部 rc=1 ＋「第18项未过」＋ 隔离 canonical 逐字节未变 ＋ 零备份；合法根层锚对照放行。真 canonical sha256 `f0e7c4ea…` 前后一致。④ 限制（未闭，仍靠纪律）：`mapping/`、根目录、`outputs/` 下 09-26 之后的手术直写脚本（如 `surgery3_20261027_huafer_caliber.py`、`outputs/surgery_shellstrip_20261101.py`）直接 `json.dump`/`write_text` canonical，均不调第 18 项；`check_caliber_conflicts.py` 命令行 `main()` 不扫图根层；CLAUDE.md 质检清单表未列第 16–18 项、L141 仍写负向测试「7 项」（实为 8）。

**追记（2026-11-13 · 同根复发）**：帕米尔六篇批 InP 主口径裁定，`outputs/surgery4_20261113_inp_maincaliber.py` 初稿给 4 个节点加说明键 `main_caliber_note`，被独立核验指出会撞第 18 项七闭集闸（scope 读成 `note`），落盘前改名 `main_basis_note_20261113` 后 `kg_promote` exit 0。本条规则未失效，是实施者起草时没回读本条。做法补一句：写任何说明类 props 键前先 grep 键名是否含 `_caliber_` / `_scope_`。状态 🔄。来源：brain/logs/2026-11-13-渊图帕米尔六篇入库与口径裁定.md

## [NOTE-20260926-002] 干跑（`--dry-run`）若不覆盖主流程，给的是**虚假通过信号**——本场两度咬人

**状态**: ✅ 已沉淀（使用纪律 · 已被两处实测坐实 · ✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：kg_merge_safe.py L222-228 干跑恒 dry_run=False 内存应用实读在盘〔两处实例均已修〕） **优先级**: 🟡 中

**触发（同一场两次，同一根因）**：
① `kg_merge_safe.py` 原写 `merge(base, patch, dry_run=args.dry_run)`，而 `merge(dry_run=True)` **不返回已应用图**
   （`if not dry_run:` 跳过 append）⇒ 干跑里下游的「同三元组检测」与新增的口径闸**双双空转**
   （实测：干净图 + 非法锚键的干跑里，闸数到「锚键 0」、非法键零报警）。详见同场 `NOTE-20260926-001`。
② `outputs/surgery_lasttwo_stopped_20260926.py` 首版把 `if DRY: return` 放在**合并循环之前** ⇒ 干跑只跑预检、
   **从未跑过合并期的 props 冲突检查**；正式跑才在合并步炸（`company_ShinEtsuChemical` 的 `region` 冲突，
   因豁免表漏了 `region`）。**干跑当时报的是「通过」。**

**规则**：
- **干跑必须跑完整条主流程**，只在「写盘」这一步分叉；**不得**在主流程中途 return。
- 实现手法（本场采用，可照抄）：干跑前先 `copy.deepcopy()` 一份，在**副本上完整预演**（含合并/边处理/复校），
  有炸就当场报「预演即炸，正式必炸」，再把副本丢掉、不写盘。
- **反面判据**：如果一个 `--dry-run` 的返回点早于任何有副作用的计算，那它**证明不了任何事** ——
  它只证明「预检能过」。

**判别动作（可直接照用）**：写干跑分支时自问一句 —— **「把主流程里某个必然失败的条件故意造出来，干跑会不会报？」**
不会报 ⇒ 干跑的覆盖面有洞。本场复验方正是用这一手（还原旧豁免表 + 干跑）复现了盲区。

**来源**: 2026-09-26 场（`NOTE-20260926-001` 的 `dry_run` 订正 ＋ `surgery_lasttwo_stopped_20260926.py` 首跑自伤 · 两者均由未参与实施的审核者独立复现）

## [NOTE-20260801-001] 接入 Kimi K3 作审查腿：四个坑与一条真相源（`/v1/models` ＞ 任何文档）

**状态**: ✅ 已沉淀（2026-08-08 复盘补标 · 原标 🟢 已跑通 2026-08-01 · 凭证在 `Database/.env` 的 `KIMI_*`）
- **可用配置（实测）**：`KIMI_BASE_URL=https://api.moonshot.ai/anthropic` · `KIMI_MODEL=kimi-k3` · 认证 **`auth_token=` 与 `api_key=` 两种都收**（官方文档只提 `ANTHROPIC_AUTH_TOKEN`，实测 `x-api-key` 也通）。可直接复用 `anthropic` SDK，**无需适配层**。
- **坑 1 · 模型名带 `[1m]` 是 Claude Code 客户端语法，API 层不认**。官方 `guide/claude-code-kimi` 页给的是 `kimi-k3[1m]`（`/status` 显示的那个名），直接打 API 会 404。**API 真名是裸 `kimi-k3`**。⇒ 文档没错，是**把 CLI 场景的值用到了 API 场景**。
- **坑 2 · `404 ≠ 认证失败`**。Moonshot 用**同一条消息**表示两种原因：`Not found the model X or Permission denied`。看到 404 别急着怀疑 key——它恰恰说明**认证已过**（key 错会 401）。
- **坑 3 · 两个端点模型名不同**。OpenAI 端点 `/v1` 用 `kimi-k3`；Claude Code 文档的 Anthropic 端点写 `kimi-k3[1m]`。照 Quickstart 抄名字去打 `/anthropic` 会踩坑。
- **坑 4 · thinking 关不掉**。`/v1/models` 返回 `supports_thinking_type: "only"`、`reasoning_efforts.default_effort: "max"`。实测 content blocks = `['thinking','text']`，**一个四字回答消耗 output 130 token、其中 thinking 112（约 86%）**。⇒ 按 `$15/M` 输出计价时**必须把 thinking 算进去**；`valid_efforts` 含 `low`，降本可从这里入手（怎么在 anthropic 端点传该参数**未测**）。
- **✅ 真相源**：`curl https://api.moonshot.ai/v1/models -H "Authorization: Bearer $KEY"` 返回**该账号此刻**的模型列表 ＋ `context_length` ＋ `think_efforts` ＋ `supports_thinking_type`。**比任何文档权威**——本次四个坑里有三个是靠它一次定案的。⇒ **接任何新模型的第一步都该是列模型，而不是读文档抄配置。**
- **顺带实测**：缓存命中 `cache_read_input_tokens` 生效（$0.30/M vs $3/M ＝ 1/10 价）⇒ 审查腿应把 system prompt 与 canonical 子图固定在前缀复用。
- **同族**：[[通用教训]] `G-X111`（二手名单/数字）——本条是它在「官方文档」上的变体：**文档是一手的，但「文档写的场景」和「我要用的场景」是两回事**。

## [ERR-20260801-001] LLM 写坏 JSON：11 个完整节点被吞进另一节点的 `aliases` 数组，静默丢失 26 天，连过四批 QA

**状态**: ✅ 已还原+收口闭环（2026-08-13 大活专场还原 · 双 subagent 审查通过；2026-08-15 收口场核验四件）

**结案（2026-08-15 收口）**：① 08-13 已还原——11 节点入图（10 独立 + `device_Delphilaser_TGV` 并入 `company_DRLaser`，旧 id 入 aliases 可逆留痕）+ 15 边 + 6 update + host 字段恢复（`_restored_by: restore_swallowed_nodes_2026_08_13` 留痕 11 节点）。② 08-15 收口四件：QA 六项全绿 + 全图畸形扫描 0；6 个度 0 孤儿补边问答板 10 题 9 批 1 不批（`concept_XinsenOpticalMSAPOrderStatus` 留自然回填）；被困 14 条价格入价格层（817→831）+ host 清 5 个 patch 残留键；provenance 归正 27 处（07.05→07.01 · 会议日期改名批）。canonical **4069/4587**（+9 边）。PRD `logs/checkpoints/2026-08-15_渊图畸形节点还原场_PRD.md`。下方为原始诊断，留档。
- **优先级**：高——**不是数据错误，是数据不存在**；且暴露的 QA 盲区会让同类事故继续无人发现
- **触发场景**：2026-08-01 帕米尔 9 篇入库做沙箱 QA 时，「半空节点」检查揪出 `concept_XinsenBTSubstrateCustomerShare` 顶层 `description=None`，展开才发现病灶。
- **病灶**：该节点 `aliases` 是 **15 元素数组，其中 12 个是 dict**——
  - `[0][1][2]` 是字符串，但 `[1]` = `"兴森BT客户],\n      "`（被截断 ＋ 字面换行）、`[2]` = `"category\": \"场景"`（本该是 key 的文本）
  - `[3]` 是**该节点自己的** `description` / `properties` / `data_sources`（故顶层 description 为空）
  - `[4]~[14]` 是 **11 个完整节点**：`concept_XinsenS3BTExpansionCXMTSamsungLocked` · `concept_XinsenOpticalMSAPOrderStatus` · `concept_XinsenABFSubstrateOrderMix` · `metric_XinsenABFSubstrateRevenue2027E` · `metric_XinsenBTSubstrateRevenue2027E` · `concept_ABFSubstrateDomesticFilmSubstitution` · `company_HongchangElectronics` · `product_XinsenGlassCoreSubstrate` · `concept_BTSubstrateMarginUpsideScenario` · `concept_ABFSubstrateMarginUpsideScenario` · `device_Delphilaser_TGV`
- **实测**：① 这 11 个 id 在 canonical 里**一个都不存在**（丢失 11/11）；② 被吞节点 `created_at` 全为 `2026-07-06`、来源 `2026.07.05-帕米尔研究：封装载板…` ⇒ **07-06 那批入库时就坏了**；③ **全图仅此一例**；④ **07-13 / 07-18 / 07-21 / 07-28 四批 QA 全部漏过**。
- **为何四批 QA 全漏**：8 项校验查的是**悬挂边 / 自环 / 重复边 / 非法边 type / 非法点 type / 大小写重复 / 半空 / 超集断言**——**没有一项查 JSON 结构合法性**。畸形节点在结构校验眼里是「一个 type/name 齐全、只是 description 为空」的正常节点。
- **连带**：`device_Delphilaser_TGV` 正是 `brain/渊图/architecture/系统概览.md`「前缀治理 · 未决：待帝尔激光命名治理批」指向的节点——**它根本不在图里**，那条待办一个月来指向一个不存在的实体（且 `type=company` 而前缀 `device_`，还原时一并归正）。
- **解决方案（未执行）**：把 `aliases[3]` 的字段提回顶层；`aliases[4]~[14]` 还原为独立节点；`aliases` 只留两个真别名。**还原前必须先判**：canonical 悬挂=0 暗示指向这 11 个的边也一并丢失 ⇒ 大概率是 **11 个孤儿节点（度 0）**，补边需逐个对原文，是内容工作非机械还原。
- **预防措施（该做但未做）**：**给沙箱 QA 加第 9 项——数组字段元素类型断言**。`aliases` 的元素必须是 `str`；`data_sources` 的元素必须是规定形状的 dict。出现「整节点」立即报。一行 assert 的事，却是这 26 天里唯一能发现它的方式。
- **同族**：`ERR-20260721-002`（LLM 造孤儿边/非法 type 复发）——同为「LLM 产出畸形、靠 QA 兜」，但那些 8 项查得到，本条查不到。与 [[通用教训]] `G-X118`（静默成功）同构：**改动写进了一个真实存在、看起来正常、却没人读的位置**。

## [NOTE-20260728-001] 贴出的入库命令＝已启动的开关——贴命令后不得再穿插会改 canonical 的手工 patch 流程
**状态**: ✅ 已沉淀（规则已立 2026-07-28 · 2026-08-08 复盘补标）
**类型**: 📝 流程教训（CC 协作·并行基线）**优先级**: 🟡 中

**触发**: 2026-07-28 CC 上一轮把 6 篇 batch 命令贴给 Doctor 后，本轮又与 Doctor 走「DUV 追新闻→手工 patch→promote」流程，且指令写「先 patch 后 batch 串行」。实际 Doctor 已按前一轮贴的命令起跑 batch（03:02 出 _v2·基线 3474），DUV patch 03:06 才落 canonical（→3476）——_v2 不含 DUV，直接 promote 会丢 +2 节点/+5 边。**07-06 CoWoS 并行基线坑的复现**，只是这次两个动作都出自 CC 自己贴的命令。

**处置**: CC 沙箱把 DUV patch 叠合到 _v2 之上生成 final，断言 final ⊇ canonical（零丢失）+ 8 项 QA 后才放行 promote。另：kg_merge_safe 被双跑（多行粘贴/重复粘贴），幂等 Δ+0 无害——幂等性再次兜底（NOTE-20260617-001 族系），但不能指望每个脚本都幂等。

**规则**:
- **命令一经贴出，就当它已被执行**——之后若要插入任何会改 canonical 的手工 patch，必须先与 Doctor 确认前一条命令是否已跑/正在跑，或改为把 patch 排到 batch 收口之后；
- 凡「手工 patch 与 batch 同日并行」，promote 前必做**三方计数对账**：pre-batch 基线 vs _v2 vs 当前 canonical——canonical ≠ _v2 的 base 即触发叠合流程（patch 合到 _v2 之上 + 超集断言），沿 07-06 CoWoS 先例；
- 时序判定用**磁盘证据**（backups 时间戳、_v2 文件名时间、index mtime），不靠会话记忆推断（NOTE-20260719-001 同源）。

## [ERR-20260721-001] promote 门无 `set -e` → 结构断言失败仍 `cp` 覆盖，脏图被放行到生产
**状态**: ✅ 已解决（2026-07-21·修门 + 按备份链回退重跑）**优先级**: 🔴 高

**触发**: 帕米尔 8 篇入库的 promote 环节，结构断言已判定不通过，但脚本仍继续执行到 `cp` 覆盖 canonical，把未过校验的脏图放行到生产图谱。

**真因**: promote 脚本未 `set -e`（或关键断言未 `exit 1`）——断言失败只打印告警不中断流程，后续 `cp` 无条件执行。**「校验通过」与「cp 覆盖 canonical」之间没有硬闸**，校验形同虚设。

**处置**: 按备份链回退（`bak_pre_promote_20260721_093535`），修 promote 门（断言失败即中断、绝不触达 cp），重跑至 8 项结构 QA 全绿再落盘。

**预防**:
- promote / 合并 / 覆盖类**破坏性脚本一律 `set -euo pipefail`**，关键断言失败显式 `exit 1`；
- 在「校验」与「cp 覆盖」之间加**硬闸**：断言不过绝不触达落盘命令；
- 同族教训——烛照九阴 S2 ERR-20260721-001（zhuzhao grade_section 静默吞噬）同为「**失败必须 fail-loud、不得静默继续**」，跨项目同一天两次栽在静默失败上，值得作为通用戒律。

## [ERR-20260721-002] LLM 造孤儿目标边 / 啰嗦公司 id / 非法边 type + 非法点 type 复发 → 沙箱 8 项 QA 拦下
**状态**: ✅ 已解决（2026-07-21·沙箱 8 项 QA 定点修 5 边 / 3 点）**优先级**: 🟡 中

**触发**: 帕米尔 8 篇入库后跑沙箱 8 项结构 QA，逮到入库 LLM 复发的多类结构缺陷。

**症状**:
- **孤儿目标边**——边指向未建的节点；
- **啰嗦 / 不规范公司 id**——富信电子 id 归正（股票代码 688662）；
- **非法边 type + 非法点 type**——超出 schema v3 允许集。

**处置**: 沙箱 8 项 QA 全部拦在 promote 之前，定点修 **5 边 / 3 点**后再放行；点 type 归正、结构 8 项全 0。

**预防**:
- 这是 **ERR-20260624-001 族系（LLM 结构缺陷）的又一次复发**——沙箱 8 项 QA 是 promote 前最后一道拦网，**不可跳过**；
- 与 ERR-20260721-001 **配套才闭环**：QA 拦得住的前提，是 promote 门真的会因断言失败而中断——门若漏（ERR-001），QA 逮到也白逮。

**追记 2026-09-05（同族复发 · 六篇批 · 三型全犯）**: ① **孤儿目标边 6 条**——4 条 id 错形（`company_TFC`→`company_TFCOptical` · `company_Mellanox`→`company_NvidiaMellanox` · `concept_1p6TOpticalModulePowerRange` 误造×2→`product_1dot6TOpticalModule`）+ 2 条引用未建节点（`company_AAOI` 被 3 条边引用却未建节点→QA 补建公司节点）；② **方向反置 3 条（新形态）**——「A 委托 B 代工」被写成 A -supplies-> B（Coherent→天孚、AAOI→汇绿、AAOI→德科立 全反），**desc 里写着正确关系、8 项结构 QA 查不出**，须语义核（本场凭 desc-方向矛盾逮到）；③ 半成品节点 1 个（`concept_NvidiaRubinOrthogonalBackplane` type/name 双空·无 span·与存量 `concept_NVOrthogonalBackplane` 重复·NOTE-20260826-001 同族）→ 删节点+事实并入存量。全部拦在 promote 前修复。**预防门禁候选**：supplies 边 desc 含「委托/代工/下达订单」时校验 desc 主语==source（方向语义核并入 QA 清单）——待 Doctor 批。**来源**：2026-09-05 帕米尔六篇批入库 QA 场。

**追记 2026-09-07（同族复发 · 三篇帕米尔批后读盘 QA · 08-25 批带入 · 连过三场）**: canonical 读盘逮 **2 个 type/name/created_at 全 None 空壳**——`concept_AlibabaCloudMaaSBusinessModel`（08-24 阿里云篇 · 与既有 `concept_AlibabaMaaSBusinessModel` 同名重复 · 1 边 part_of 重指 · props 7 键迁入 · 旧 id 入 aliases）+ `concept_HuaweiAscend`（08-24 超节点篇 · 与既有 `company_HuaweiAscend` 撞车 · 0 边 · shipment_2026e/2027e props 迁入）。修补 `outputs/cc_qa_fix_20260907.py`（备份 `bak_cc_qa_20260907` + 墓碑 `_tombstones/2026-09-07_qa_typefix_merge.json`）→ **5411/6033 → 5409/6033**（-2 节点 · 边守恒 · 复检 type None=0）。**根因（实读坐实）**：`kg_promote.py` L21 只校验**边** type（`e.get("type") not in VALID`），**无节点 type 断言**——type=None 节点畅通无阻，08-25/09-01/09-05 三场门全绿放行。**预防门禁候选**：kg_promote 加节点 type 断言（None 或非法值硬拦 · 与 QA 第 8 项「非法点 type」对齐）——待 Doctor 批。**来源**：2026-09-07 三篇帕米尔批入库 QA 场。

**追记 2026-10-19（同族复发 · 帕米尔五篇批 · evolves_from 方向反置）**: 电科思仪篇产出 `rel_67GHzVNA_120GHzVNA` 写 67GHzVNA --evolves_from--> 120GHzVNA，而 desc 明写「纯主机120G方案演进自67G」——方向反置，且边 id 与 desc 方向矛盾（self-矛盾型，desc 里就有正确答案，比 09-05 的 supplies 反置更易逮）。另同批 `rel_CompanyCesiyi_67GHzVNA` 边 id 名不副实（实际 source=company_DingyangTech）。QA 已修（对调 + 改 id）。**形态登记**：这是本族**第 3 种反置**（09-05 supplies 委托方向 · 本条 evolves_from 演进方向）——「方向反置」族已复发 3 次（09-05 / 10-19 两批），按合同应升格通用教训（升格由 Doctor 裁，本条不自升）。**来源**：2026-10-19 帕米尔五篇批入库 QA 场。

## [ERR-20260719-001] 二次生成摘要的相对年份系统性偏移 → 入库 LLM 不做统一裁决、逐节点各自猜 → 同篇内**混合污染**
**状态**: ✅ 已归正（2026-07-19，7 节点 / 3 边，canonical 3384/3903 守恒）**优先级**: 🔴 高

**触发**: Doctor 阅读 `2026.07.18-国泰海通：超节点产业化突破与技术演进.md`（P2）时发现「大量混入 25 年时间节点，同时使用未来/预期，弄不清是过时信息还是笔误」。

**真因（两层，缺一不可）**:
1. **raw 层**——该篇 §1-9 摘要为二次生成，把专家原话的「今年 / 明年 / 去年」系统性映射为 **2025 / 2026 / 2024**，**整体倒退一年**。16 段 A 答案正文**零个绝对年份**（全为相对表述），所有绝对年份都是摘要层自己加的。
2. **入库层**——`kg_ingest` 面对「摘要说 2025 / 文件名 2026.07.18」这一矛盾，**没有做统一裁决**，而是逐节点各自猜：产出了错的 `concept_SupernodeMarketScaleChina2025`，同时又产出了对的 `metric_B300ServerPrice.price_2026h1`。

**★ 危险点：混合污染比全错更难查**。全错会显得突兀，混合污染里对的那部分反而给错的那部分背书，肉眼扫一遍容易判「大体没问题」。与 ERR-20260718-001「分裂型幽灵」同族——**同一篇里部分对、部分错，是渊图目前最难自动发现的一类**。

**核实方法（可复用）**: 用**外部硬锚**反推相对年份基准，四项一致才采信——① 昇腾 950PR 2026-Q1 推出、2026-04 量产（文中「已小批量供货」）；② 950DT 原定 2026-Q4、现确定 8 月上线（文中「8 月拿商用片、9 月末–10 月中下旬批量交付」）；③ 智谱 GLM-5.2 于 2026-06 发布（文中「下半年若出现 GLM 5.2 级别爆点」）；④ x86 CPU 2026 年两轮涨价累计 40%-50%（文中「今年已涨价两轮」）。→ 确认 **今年=2026 / 明年=2027 / 去年=2025**。
另有**内部自证**：摘要 §6 写「2026 年行业最大问题在供给侧」，其对应 Q10 原话是「**明年**行业最大的问题…」，在「今年=2025」假设下二者不可能同真。
另有**同批语料旁证**：`2026.07.12-超节点交换机`篇同样用今年/明年，入库时被正确解读为 2026。

**处置**: raw 摘要层 13 处 +1 年归正 + 顶部加校勘头（Q&A 段未动）；图谱走 `mapping/fix_guotai_year_20260719.py`——4 节点改 id（旧 id 入 aliases）+ 3 边端点同步（边 id 留旧）+ 7 节点 1 边 name/desc/props 归正 + `_meta.年份归正_20260719` 审计留痕。守恒 3384/3903、旧 id 零残留、非目标对象逐字节守恒。

**预防**:
- ① **凡 raw 是「二次生成摘要」而非逐字纪要，入库前必先做相对年份基准校验**——判据：正文出现绝对年份但同篇 Q&A/正文用相对词，即为高危；
- ② **凡节点 id 带年份，入库后比对该年份与来源文件名年份**，差值 ≠ 0 即人工复核（本例四个节点差值分别为 −1/−1/−1/−1，机器一扫即出）；
- ③ 入库 LLM 遇到「文档内年份」与「文件名年份」冲突时**不应逐节点自由裁量**——考虑在 prompt 里显式给出文件日期并要求统一基准，或后处理告警（沿 ERR-20260718-001「prompt 是请求、后处理是保证」的结论）；
- ④ 高时效判断先看**外部硬锚**（产品路线图 / 发布时间 / 涨价周期），别只靠文内自洽。

**Q10 标题特例（Doctor 2026-07-19 裁定改）**: Q&A 段唯一的绝对年份出现在 **Q10 标题**「是否会卡住 2026 年的交付」，而 A10 答的是「**明年**…」。值得留意的是，这处**表面上是支持「今年=2025」的反向证据**（若今年=2025，问 2026 而答「明年」恰好自洽）。判为偏移残留的理由：① 四项外部锚是硬事实，Q10 标题是软推断，不能用软的推翻硬的；② Q 标题带脚注编号、系二次归纳而非专家原话；③ 16 段 A 正文一个绝对年份都没有，唯独 Q 标题冒出一个，形态上更像转换产物。**已改为 2027 年**。
**方法论留痕**: 遇到与主结论相冲的单点证据，**先分清它是硬锚还是软推断**再决定权重，不要因为「有反例」就动摇整条证据链，也不要因为结论已定就把反例藏起来不报。

**追记 2026-09-11（同根复发 · 价格层形态）**: TIM 界面材料篇价格钩子产出「Rubin用石墨烯垫片TIM」价格点 **as_of=2025-09-09**（文件日期 2026-09-09）——年份偏移从图谱节点蔓延到**价格层 as_of**（batch 日志哨兵已亮「as_of 漂移 1 种 ['2025-09-09']」）。已归正 1 条（备份 `commodity_prices.jsonl.bak_pre_qafix_20260911`）。预防 ②（id 带年份比对文件名年份）对价格层条目同样适用：**价格点 as_of 与文件名年份差 ≠ 0 即复核**。

## [NOTE-20260719-001] 档案把「已完成」记成「未决」——待办清单的过时方向与 ERR-20260718-002 相反，同样危险
**状态**: ✅ 已沉淀（规则已立 2026-07-19 · 2026-08-08 复盘补标）
**类型**: 📝 流程教训（档案卫生）**优先级**: 🟡 中

**触发**: 2026-07-19 Doctor 说「都做」，CC 准备执行挂在档案里的「会议日期改名批（32/276 篇待对齐）」。跑 dry-run 得到 **「没有需要改名的文件」**。

**真相**: 该批 **07-18 当天 11:48 / 11:59 已两次 `--apply` 执行完毕**，`backups/` 里躺着 `行业知识图谱_完整数据库.json` / `index.json` / `commodity_prices.jsonl` 三面各两份 `bak_pre_rename_meeting.20260718_*` 为证。实测 276 篇 md 中 32 篇正文带会议日期、**与文件名 100% 一致（不一致 = 0）**，正是改名后的应有状态。档案记的「32/276 篇**待对齐**」是把「32 篇带会议日期」误写成「32 篇不一致」，且做完后没回写状态。

**为何值得单独记**: ERR-20260718-002 记的是「**做了的事被并发会话回退**」；本条是它的**镜像**——「**做完了但档案还写着未决**」。两者方向相反，危害却同构：前者让人以为做了其实没做，后者让人以为没做其实做了。后者若不先核实就照做，轻则空跑，**重则对已处理数据二次施加同一变换**（改名批若真有匹配项，二次跑会把已对齐的日期再挪一次）。本次是脚本的幂等性（检测到 0 命中即退出）兜住了，不能指望每个脚本都这么写。

**规则**:
- **执行任何挂在档案里的待办前，先跑 dry-run / 先查 `backups/` 有无同名 tag**，用**磁盘证据**确认状态，不信档案的文字描述。
- **破坏性批处理脚本必须幂等**：先检测再动手，0 命中即干净退出，不做无条件变换。
- 档案里的数字型待办（「N 篇待处理」）**写清楚 N 的口径**——本例「32」实为「带会议日期的总数」，被读成「不一致的数量」，一字之差。
- 批次做完**当天回写档案状态**，与「入库后自动同步档案」（2026-06-24 Doctor 定）同等对待。

**附带查法留痕（可复用）**: 判断某篇 provenance 缺失是不是本次操作造成的，**比对操作前后两版图谱**——「操作前无、操作后也无」＝ 历史孤儿（ERR-20260608-003 族系），与本次无关；「操作前有、操作后无」＝ 本次漏同步。本例 5 篇缺口经此法确认全属前者，改名批五面同步无遗漏。

**追记 2026-08-22（第四实例 · 渊图 08-19 具身智能线手术）**: 手术分两阶段执行——stage1 移出 119 节点/147 边 → 4964/5542；embodied2 patch 续按门禁移启元族 4 节点/3 边 → 终态 **4960/5539**。档案（系统概览/决策记录）只回写 stage1 数字，直到 08-20 调研情报局场实测 base 4960/5539 才暴露 −4/−3。证据链：commit `a58e35c` message 自证「canonical 4960/5539 · 墓碑123节点150边」+ 墓碑文件实测 removed_nodes=123/removed_edges=150 + 双快照（`bak_pre_patch_embodied2_20260819_070307`=4964/5542 vs `bak_pre_gsprops_20260819_084355`=4960/5539）差集恰为启元族 4 节点 3 边。**教训增量**：多阶段手术/批次的档案回写必须以**最终 commit 的计数**为准，不得以中途快照数字回写；commit message 里的计数是自证锚。

## [ERR-20260709-001] kg_ingest 自动 base 查找不扫 mapping/ → 新终端未设 KG_BASE_JSON 即失败
**状态**: ✅ 已解决（绕过）**优先级**: 🟡 中
**要点**: 新登录 shell `python3 kg_ingest.py --batch` 报「未找到知识图谱 JSON」。根因 `find_latest_kg` 只扫 `~/Downloads`+行业研究根、**不扫 `mapping/`**，而 canonical 在 mapping/ 下；历史靠 profile 里 export `KG_BASE_JSON` 才隐性跑通。修：命令默认带 `--base mapping/行业知识图谱_完整数据库.json`（不依赖环境变量）。**详**: `Database/行业研究/渊图_GOTCHAS.md` [ERR-20260709-001]

## [NOTE-20260709-001] CC 拼既有工具命令别从源码 grep 臆造参数——先查历史日志实敲命令
**状态**: ✅ 已沉淀（规则已立 2026-07-09 · 2026-08-08 复盘补标）
**类型**: 📝 流程教训（CC 协作）**优先级**: 🟡 中
**要点**: CC 拼渊图入库命令两次臆测两次错（文件列表式命令 vs 真实 `--batch` 扫目录；`DEEPSEEK_API_KEY` vs 真实 `KG_API_KEY`），根因都是从散落/过时源码 grep 拼参数、没核 main() 也没照历史实敲命令。取信序＝历史 logs 实敲命令 > `--help`/main() 现行 argparse > 源码推断。附元教训：落盘类动作宣称完成前必 grep/stat 复核（本坑上轮曾假完成）。**详**: `Database/行业研究/渊图_GOTCHAS.md` [NOTE-20260709-001]

## [NOTE-20260702-002] 渊图BT基板产业链A股缺口——供应商节点全为台股
**状态**: ✅ 已知约束（缺口如实登记 2026-07-02 · 待国产 BT 标的语料补上时回填升级为有解 · 2026-08-08 复盘补标）
**类型**: 📝 数据缺口（如实记录）**优先级**: 🟡 中
**现象**: 查"BT基板对应公司"时，图谱里 BT基板的直接 supplies 节点（欣兴电子 Unimicron、南亚电路板、景硕科技）全是台湾上市公司，**没有任何一家纯正 A 股 BT基板标的**。
**处理**: A股这条线只能靠兴森科技（长鑫是其BT载板第一大客户，锁定S3工厂一半产能）和深南电路（存储相关BT基板需求助力广州基板厂盈亏平衡）的BT关联业务间接覆盖，不是独立一批公司。按数据真实性铁律**如实告知缺口，不强行拉一家不精确的A股标的凑数**。
**预防**: 未来做"BT基板对应A股公司"一类检索时，直接引用本条，不必重新 search 一遍才发现缺口；若后续帕米尔/研报语料补上国产BT基板玩家（如兴森/深南以外的独立标的），及时回填本条并升级为有解状态。

## [NOTE-20260702-001] ABF载板三套梯队口径易混淆，须分开引用
**状态**: ✅ 已沉淀（口径澄清 2026-07-02 · 2026-08-08 复盘补标）
**类型**: 📝 认知澄清（非错误）**优先级**: 🟡 中
**现象**: "ABF载板第一梯队"这个问法背后其实挂着图谱里三套不同维度的梯队节点，容易被误当成同一件事引用：
1. **全球ABF载板第一梯队**（技术/产能双料龙头）：揖斐电 Ibiden（"全球领先ABF基板供应商"）、新光电气 Shinko Electric（节点原话"属于全球第一梯队"）、欣兴电子 Unimicron（属性直接标 `market_position: 第一梯队`）。
2. **国产ABF载板厂商竞争格局**（华为海思供应链内部口径，节点 `国产ABF载板厂商竞争格局`）：`hisilicon_tier1_supplier`=兴森科技（24层/系统良率85%）、`tier2`=深南电路（20层/良率82%）、`tier3`=迪景半导体（珠海越亚）。节点原文明确"与国际一线大厂在良率和层数上仍有约一至两年的差距"——国产Tier1不等于全球第一梯队。
3. **mSAP光模块PCB竞争格局**（节点 `光模块PCB竞争格局（mSAP）`，服务1.6T光模块而非CPU/GPU封装载板）：Tier1=鹏鼎、深南电路、欣兴/景硕；Tier2=方正科技、胜宏科技、生益科技、景旺电子。深南电路和欣兴电子在这条线上也是Tier1，但产品和客户群与ABF封装载板不同。
**预防**: 引用"ABF载板梯队"前先确认问的是哪一套口径（全球 vs 华为供应链内部 vs mSAP光模块PCB），三者节点独立、不能互相替代引用，尤其"国产Tier1"不能直接等同"全球第一梯队"。

## [NOTE-20260628-001] update_nodes/update_edges 改 properties 必带 updated_at，否则深合并不生效
**状态**: ✅ 已沉淀（合并语义规则已立 2026-06-28 · 2026-08-08 复盘补标）
**类型**: 📝 数据卫生（合并语义坑）**优先级**: 🟡 中
**触发**: 2026-06-28 央视华工入库 patch，A·`concept_COUPEGen2Production` update_node 只写 id+properties+data_sources（未写 `updated_at`）。kg_merge_safe dry-run 报 7 改、看似成功，但 in-memory 读盘核验发现 COUPE 新 props **没合进去**（仍 4 个），仅 data_sources 并了（1→2）。
**真因**: `kg_merge._merge_node` 按 `updated_at` 判新旧——patch 无 updated_at → `_parse_ts("")` 视为极早 < base_ts → 走 **kept_base** 分支（只 append data_sources、**不调 `_deep_merge_dict_fields`**）。NOTE-20260626-001 的深合并只接在 **took_patch** 分支。同批 `company_HGTech` 因 base 本身无 updated_at（两边都空、不满足 patch_ts<base_ts）才侥幸走 took_patch、props 正常合并——纯属巧合。
**解决**: 给两个 update_node 补 `updated_at=2026-06-28`（≥base）→ 强制走 took_patch → COUPE props 4→8 正确深合并、描述/其余字段不动、HGTech 旧 props 全保留。
**预防**: ① **凡 update_nodes/update_edges 改 properties/_meta，patch 必带 `updated_at` 且 ≥ base 的 updated_at**，否则深合并静默失效；② 落盘前别只信 kg_merge_safe 的 diff 动作标签（kept_base/took_patch），必 **in-memory 跑 merge(dry_run=False) 读盘核验目标子键真在**（注意 `merge(dry_run=True)` 只算 diff、不返回已应用图，核验要用 dry_run=False 的内存结果，不写盘）。属 NOTE-20260626-001 族系。

## [FIX-20260625-001] 中兴微张冠李戴：误记「中科曙光旗下」实为中兴通讯子公司（ERR-20260602-001 族系）
**状态**: ✅ 已 apply 落盘（2026-06-25，canonical 2700/3248，读盘核验全绿：错边 target=company_ZTECorp、desc 已改中兴通讯、0 重复 0 悬挂）**优先级**: 🟡 中
**触发**: F9000 入库 kb 查重时撞见——`company_ZTEMicro`（中兴微）description 写「中科曙光旗下交换芯片公司」+ 错边 `rel_ZTEMicro_Dawning`（中兴微 --part_of--> 曙光；_meta relabel_2026_05_16 还以 0.95 置信"误确认"该隶属）。
**核查/解决**: 2026-06-25 联网坐实 中兴微（Sanechips，深圳市中兴微电子）= 中兴通讯（ZTE，000063）控股子公司，前身 1996 年中兴 IC 设计部，与曙光无隶属。图谱已有 `company_ZTECorp`（中兴通讯）作正确锚。错源 = 2026-05-03 国产交换芯片研报把集采名单「中兴/华为/盛科」的"中兴"误并曙光。id/name/aliases 本就对，错的仅 description 与边 target。patch `mapping/_v3_20260625_ZTEMicro_fix.json`：update_nodes 修 description + 补 parent/stock_code；update_edges 把 `rel_ZTEMicro_Dawning` 的 target 改指 `company_ZTECorp`、desc/evidence 同步、_meta 记 supersedes；边 id 留旧（Doctor 定·仅内部标签）。Δ +0/+0，dry-run took_patch✅。
**预防**: 入库后跑 `name_code_consistency_check`；研报里集采/名单类多公司并列（中兴/华为/盛科）易被 ingest 误并到相邻实体——建公司隶属（part_of）边前核 evidence 原文 + 联网坐实母子关系。

## [FIX-20260623-001] 张冠李戴修正须 name/aliases/边/desc 全字段同改（非只改 description）
**状态**: ✅ 已立规 **优先级**: 🟡 中
**触发**: `metric_ShengyiElectronicsRevenueForecast` 06-18 修张冠李戴时只改了 description（胜宏→生益电子）+ _meta，但 name「胜宏科技收入预测」、aliases[胜宏/VG/300476]、`measured_by` 边 source=`company_VictoryGiant`(胜宏) 全未改 → name_code_consistency_check 每次 recheck 持续报 2 条告警，入库 batch 也带出告警。
**核查/解决**: 2026-06-23 联网坐实 Shengyi Electronics=生益电子 688183（纯 PCB 厂·Nomura BUY/TP RMB90·上调 2026E）、胜宏=Victory Giant 300476；归位：id 本就 `ShengyiElectronics` 语义正确**不动**，只归正 name/aliases + `measured_by` 边 source→`company_Shengyidianzi` + 两边 desc 胜宏→生益电子 + _meta 审计。告警清零。
**预防**: 修近名/张冠李戴节点时，**name + aliases + 引用边(source/target/desc) + description + properties.stock_code 全字段一并核改**，不能只改 description；改完必跑 `name_code_consistency_check` 确认清零。属 ERR-20260602-001 / FIX-20260619-001 族系。

## [FIX-20260619-001] 公司实体辨识坑：近名/英文名张冠李戴 + 母子混挂（ERR-20260602-001 族系总条）
**状态**: ✅ 已批量清（dedup 54 簇审阅 commit `1e55bee`）**优先级**: 🔴 高
**触发**: V4 Pro 入库时按英文名/拼音建公司节点，常把**另一家公司的英文名**当 id 或 name，或把母子/同集团公司事实混挂到一个节点。本轮深度审阅查实多例：
- **id 英文名指向另一家公司**（张冠李戴）：`company_Eoptolink` name 标"中际旭创"实为**新易盛(300502)**（Eoptolink=新易盛）；`company_IluvatarCoreX` name 标"燧原科技"实为**天数智芯**（Iluvatar CoreX=天数智芯，8 条边错记到燧原账上）；`company_NewPhotonics` name 标"光迅科技"实为**以色列硅光初创**（与光迅 Accelink 002281 无关）；`company_Taiyo` 的 alias"Taiyo"实为**太阳诱电**（节点本体是台光电材 EMC 2383）；`company_TongfangPhotonics` id"同方"误导（本体是光库科技 300620）。
- **母子/同集团混挂**：`company_Shengyi`（生益电子 688183）历史混挂 8 条**胜宏科技(300476)**边 + 3 条**生益科技(600183)**边——胜宏当时无独立节点。
- **错 alias**：`company_Xinxing` 挂"景硕"（景硕=Kinsus 3189 是另一家）；`company_BoqianNewMaterials` 描述串"铂科新材"（铂科 300811≠博迁 605376）。
**核查/解决**: 张冠李戴**禁按边数自动选 survivor**（会把对的边并进错实体）；必**逐边读边描述定归属 + 联网坐实英文名↔实体**，再决定改名/拆/并。本轮：Eoptolink→新易盛＋拆易飞扬建 Gigalight＋1017 布归旭创；IluvatarCoreX 8 边并入既有 `company_Tianshu`、伟测 FT 归燧原；生益电子拆出胜宏 `company_VictoryGiant`。
**预防**: ① 建公司节点前 kb 查重（同实体异 id）；② 入库后跑 `name_code_consistency_check`；③ 易混中文公司 id 用「4 字简称全拼」（见通用教训 G-X22）；④ 登记易混英文名对照表（Eoptolink=新易盛 / IluvatarCoreX=天数智芯 / Enflame=燧原 / NewPhotonics=以色列 / Taiyo=太阳诱电 / 光库=Advanced Fiber Resources / 光迅=Accelink）。

**追记 2026-08-28（景旺↔鹏鼎混标 · 同族第 N 次复发 · C 档手术修复）**: 3 条边 `rel_Jingwang_*` id 带景旺、source 却挂 `company_Pengding`（鹏鼎）、desc 全系景旺（08-20 景旺调研真源）——LLM 把景旺信息挂到另一 PCB 厂鹏鼎节点上；连带 `rel_Jingwang_RubinMidplane` 把 Rubin Midplane 挂到人形机器人 `product_Midplane`（同名歧义）。C 档手术已修（重指+歧义重指+去重合并+删 2 污染边，墓碑可逆）。同族复发已满足升格条件（海光/海思/生益/胜宏/光迅/鹏鼎-景旺…），**✅ 2026-08-28 Doctor 裁「升格通用教训」→ 已登记 [[通用教训]] G-X161（CC 执行留痕）**。

## [NOTE-20260617-001] kg_merge_safe --apply 日志"Δ+0/skipped"是幂等噪音，须读盘核验
**状态**: ✅ 已沉淀（认知澄清 2026-06-17 · 2026-08-08 复盘补标）
**类型**: 📝 认知澄清（非错误）**优先级**: 🟡 中
**现象**: 跑 `kg_merge_safe.py <patch>`（非 dry-run）落盘第二批时，日志同时报"Nodes Skipped (3): ID 已存在→改为 update""Edges Updated/Skipped""Δ +0 节点/+0 边"，又报"合并后 canonical: 2383/2882"——自相矛盾。
**真相**: 实际落盘**正确**（2380/2876 → 2383/2882，+3/+6）。日志的 skipped/Δ+0 是 merge 报告逻辑的幂等性噪音（疑似对已合并的中间态又比了一次），**不代表没写入**。
**规则**: 落盘后**别信合并日志的增量数**，一律**读盘核验**——`json.load` canonical 数实际节点/边数 + 断言新节点/新边在库 + 0 悬挂/0 重复/边 id 唯一。三批均按此核验通过。
**预防**: promote 工作流固定加"读盘核验"步（见 [[经验库]] EXP-20260617-004-P）。

**追记 2026-09-01（知芯批 · 幂等兜底救命实例）**: 知芯小批入库命令块被重复执行——01:05 完整跑过（promote+commit `07a8bccd` 成功）、02:19 又贴一遍；第二遍 kg_merge_safe 全部走「ID 已存在→改为 update」幂等路径，Δ+0/+0、canonical 等价、三元组重复 0、备份 `bak.20260901_021950` 冗余无害。证据=reflog 时间戳+双备份件。警示不变：幂等兜底救了场，但「命令块重复执行」模式本身有风险——换不幂等的脚本就是另一回事（与 NOTE-20260728-001「贴出的命令=已启动的开关」同族）。

## [FIX-20260617-001] raw/ 被 .gitignore 忽略 → 视角层提炼成品须放 wiki/(tracked)
**状态**: ✅ 已处理 **优先级**: 🟡 中
**触发**: 投知君君视角层先把"产业逻辑 raw 摘录 + 反共识纠偏录"放 `raw/视角/投知君君/`；Doctor 第一批 commit 时 git 提示 `raw` 被 .gitignore（第16行 `raw/`）忽略——提炼成品没进版本控制、只在本地。
**核查**: raw/ 全局 ignore 是设计（原始字幕/暂存料不入 git，老石谈芯 raw 同样不跟踪）；但**提炼成品价值高于原始料**，不该随 raw/ 被忽略。手工 patch json（mapping/_v3_*manual.json）同样被 ignore，属预期（canonical 为已提交真相）。
**解决**: 提炼成品（`_产业逻辑raw.md` / `_反共识纠偏录.md`）`mv` 进 `wiki/视角/投知君君/`（wiki/ tracked），卡片 source/INDEX 引用同步改向；raw/视角/投知君君/ 仅留 README 指针。
**预防**: 视角层"提炼成品进 wiki/（tracked）、原始料留 raw/（ignored）"作为归位铁律。

**追记 2026-09-18（同根复发 · 第 2 次 · 形态升级：CC 主动把 ignore 路径写进 commit 命令）**：/save 场 CC 给了 `行业研究` 仓的 commit 命令，把 `raw/核实/2026-09-18-高盛中国半导体调研核实札记.md` 与 `outputs/gs/{px_raw.json,px_hk.json}` 列进 `git add`。Doctor 终端实跑 → **git 直接拒绝**（`The following paths are ignored...: outputs / raw`）→ 该仓 commit **未生成**、push 空转（`Everything up-to-date`）；三件至今未入版本控制。**硬证据**：Doctor 终端回执原文（git hint 逐字）· 本仓 `.gitignore` 两处显式条目（`raw/` 注「研报源文件（版权敏感 + 体积大）」· `outputs/`）· `行业研究/CLAUDE.md` L207 明文「⚠ outputs/ 整目录被 gitignore——…**别列进 add 清单**」· `.git/index` 实测 `raw/` 与 `outputs/` 命中数 **0/0**（从未被跟踪）。**根因**：不是不知道坑，是**规矩停在「文档 + 人脑」两层**——FIX-20260617-001 已立、CLAUDE.md 已写，但 CC 起草命令时**既不读目标仓 `.gitignore`，也不回读该仓 CLAUDE.md 的 git 段**；`brain-save` Step 5 的 v2.9 只规定「只加本次范围内文件」，未规定「加之前先判该路径是否被 ignore」。**影响面**：本次零损失（未误加、未误 commit）；但形态比第 1 次更重——**第 1 次是自动流程撞墙，这次是人（CC）主动把 ignore 路径写成命令**，说明「文档层规矩」对生成式下游不生效。**建议修法（候选 · 待 Doctor 裁）**：① `brain-save` Step 5 增硬闸——列 `add` 清单前先 `git check-ignore -v <paths>`（或用 `find`/读 `.gitignore` 手判），命中即从清单剔除并改报「该产物按仓规 local-only」；② 各仓 `CLAUDE.md` 的 git 段前置于文件头部（现 L207 埋在示例注释里，起草时不会翻到）。**预防门禁**：凡 CC 代拟的 commit 命令，**清单里每个路径都必须先过一遍目标仓的 ignore 判据**——这不是「要不要严谨」的取舍，是命令生成前的必过步。**状态**：✅ 已实装（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：brain-save SKILL.md v3.5 实读——Step 5 「2. ★ ignore 前置探测」硬闸在位〔早于生成 add 清单 · 读目标仓 .gitignore/.git/info/exclude＋该仓 CLAUDE.md/README git 段手判 · 命中即从清单剔除＋Step 6 回报明写「按本仓规 local-only」· 禁 -f 强带〕）。**来源**：2026-09-18 晚场 /save（Doctor 终端回执）· logs/2026-09-18-高盛半导体调研核实与股价归因.md

## [ERR-20260614-002] relation 旧字段历史遗留（schema v3 称已删实未净）
**状态**: ✅ 已净化（2026-06-24，一次性脚本删 2755 条，type 逐边断言不变）**优先级**: 🟢 低
**结案（2026-06-24 复盘 P2）**: 删 relation 死字段 2755→0；节点/边数不变 3263 条、type 字段 100% 覆盖且逐边比对未动、边 id 顺序不变。备份 `backups/…bak_pre_relclean.20260624_142719`。下方为原始诊断，留档。
**触发**: 2026-06-14 帕米尔7篇入库做全图 8 项校验时，发现 2862 条边里 2777 条仍带 `relation` 旧字段（值如 relates_to/evolves_from/used_in）
**核查**: canonical=2777 / _v2=2777 → **本批 0 新增**；属 canonical 既有遗留。schema v3 决策记录称"relation 字段删除 1155 条"，但实际仅删了"同时有 type+relation 的那批"，大量边的 relation 字段从未清。权威字段 `type` 全图干净（0 非法 type、11 种 schema 内），下游 wiki/kb 均读 type，故不影响分析正确性
**绕过**: 入库 QA 只校验 type 字段；relation 视为死字段忽略
**根治待办**: 若要彻底净化，写一次性脚本 `del e['relation']`（全图扫，注意先备份+断言 type 不动），与 schema v3 决策对齐。非紧急
**详**: 本批未动，留待专门 pass

## [NOTE-20260614-001] kg_ingest --batch 的 _v2 输出是全量图，非增量 patch
**状态**: ✅ 已沉淀（认知澄清 2026-06-14 · 2026-08-08 复盘补标）
**类型**: 📝 认知澄清（非错误）**优先级**: 🟢 低
**要点**: `kg_ingest.py --batch --base <canonical>` 的输出 `mapping/_v2_<ts>_N篇.json` 已是 base+增量**滚动合并后的全量图**（含全部 canonical 节点/边 + 新增），不是 add_nodes 式增量 patch。因此：① 所谓"merge 入 canonical"实为**带备份的 promote**（断言全量图 ⊇ canonical 后覆盖）；`kg_merge_safe` 的 patch 格式闸（要 add_nodes 四键）**不适用**于全量图；② QA 时 delta = `_v2 − canonical`（集合差算新增），8 项校验直接跑全量图。
**实例**: 2026-06-14 帕米尔7篇，_v2=2365/2862 = canonical 2286/2786 + 79/76；CC 修补后 promote 到 2367/2860。下次 batch 别再把 _v2 当增量 patch 喂 kg_merge_safe。

## [ERR-20260531-002] kg_merge 默认不回写 canonical，多 patch 必须链式
**状态**: ✅ 已解决 **优先级**: 🔴 高
**触发场景**: 同日多 patch 各自以原始 canonical 为 base 分别 merge → 后者不含前者节点，merge 报"新建/更新 0"，节点丢失
**解决方案**: 链式 merge（前者 `--output` 临时文件当后者 base，末条 `--output` 回写 canonical），merge 后核对节点/边数等于预算值
**预防措施**: 报告"Doctor 操作"节给链式命令+预期数字；"新建/更新 0"视为告警
**详**: Database/行业研究/渊图_GOTCHAS.md

## [ERR-20260531-003] kg_ingest max_retries=0 致端点抖动时整批全跳过
**状态**: ✅ 已解决 **优先级**: 🔴 高
**触发**: batch 21篇 PDF 每篇~10s Connection error, 0 patch
**真因**: 端点瞬时抖动 + max_retries=0 不重试(非key/PDF/参数问题, 已 curl+诊断脚本 C1-C4 排除)
**解决**: client 加 max_retries=4(KG_MAX_RETRIES可覆盖)+timeout=120; 幂等安全(失败篇未标kg_processed,可重跑)
**预防**: LLM客户端永不 max_retries=0; 整批0 patch=基础设施故障先测端点
**详**: Database/行业研究/渊图_GOTCHAS.md

## [ERR-20260602-001] 生益/胜宏近名张冠李戴(3处)+名↔代码校验脚本
**状态**: ✅ 全闭环（2修+拆分落地+建校验；原「Shengyi_PCB 提案待apply」子项 2026-06-25 核 canonical 确认已并/拆净）**优先级**: 🔴 高
**触发**: ingest混淆 生益(Shengyi)/胜宏(Shenghong)拼音 + 生益科技600183(母CCL)/生益电子688183(子PCB)母子公司
**3错节点**: ShengyiElectronics·Shengyi_PCB→均已并/拆净（2026-06-25 核 canonical：两旧 id 皆不在；现 company_Shengyidianzi 生益电子 + company_VictoryGiant 胜宏 独立并存，FIX-20260619-001 拆分落地）;真胜宏Shenghong(300476)独立
**解决**: 建 rules/name_code_consistency_check.py(代码↔name+拼音↔name自洽校验);入库后跑作delta gate
**预防**: 易混公司登记校验表;修正走dry-run+防误伤断言(禁动生益科技/真胜宏)
**详**: Database/行业研究/渊图_GOTCHAS.md

**⇒ 2026-08-31 同族新实例追记（CC 实读 canonical · Doctor 中微提问场）——中微公司三节点并存**：`company_Zhongwei`（度 9 · 04-03 建 · aliases AMEC/688012.SH · 富节点）/ `company_AMEC`（**度 0 孤岛** · 08-16 建 · desc「国产半导体设备龙头，受益于长鑫扩产」）/ `company_AMEC_TSV`（度 1 · 08-16 建 · HBM TSV 深硅刻蚀语境）——三节点 name 同为「中微公司」、aliases 均含 AMEC、无墓碑无合并记录。**根因**：08-16 Boss老白 198 篇批入库时 LLM 建公司节点前查重不充分（同批已有 HBF 伪公司 5 节点、长江存储双胞胎先例，均已并入本体）。**影响面**：中微的边分散三 id（9+0+1），kb 检索/聚合/wik 卡按 id 漏记；度 0 孤岛节点零引用。**建议修法**：并三为一（度高者 company_Zhongwei 主 · desc 并入 · 旧 id 入 aliases · 边重指 · 墓碑）——沿 08-28 C 档手术范式，手术动作归 Doctor 令。**预防门禁候选**：kg_ingest 新建公司节点时 aliases ∩ 存量 aliases 非空即判撞存量转 update（现仅 LLM 自行查重，AMEC 对 Zhongwei 未认出）。**⇒ 2026-09-01 /todo Doctor 裁「中微手术现在做」→ 已执行**：并 company_AMEC（度0）+company_AMEC_TSV（度1）入 company_Zhongwei（度 9→10）· desc/aliases/data_sources 并集（aliases 增「中微半导体」）· 1 边重指（rel_company_AMEC_TSV_process_HBM_TSV source→Zhongwei）· 墓碑 `_tombstones/2026-09-01_zhongwei_merge.json` · 手术记录 `mapping/_v3_20260901_中微三节点合并_手术记录.json` · 备份 bak_surgery_zhongwei_20260901_034342 · props 并集断言逮 _region_src 冲突（治理元键·保主节点 code）· 复检全绿（5191/5823·悬挂0/自环0/非法type0/旧id零残留）。状态：🔄 已修待验（实施者不自标 ✅）。

**⇒ 2026-09-24 同族追记（上市代码校对批 · **7 例台湾公司名张冠李戴** · 已随批订正）**：以 **TWSE 官方名录（`t187ap03_L` 1095 家）** 逐条核对，图内 **7 个台湾公司节点的 `name` 实为「另一家公司」的名字**——`company_Scientech`「精技电脑」（真身**辛耘企業** 3583；精技電腦 Unitech 实为 2414）· `company_HonPrecision`「鸿准精密」（真身**鴻勁精密** 7769；鸿准＝鴻準 2354）· `company_MPI`「精測電子」（真身**旺矽科技** 6223；中華精測 CHPT 实为 6510）· `company_WinWay`「威宇科技」（真身**穎崴科技** 6515）· `company_AVC`「奇宏科技」（真身**奇鋐科技** 3017）· `company_Wiwynn`「纬湾科技」（真身**緯穎** 6669）· `company_Yageo`「国巨电子」（登记名「**國巨**股份有限公司」，无「電子」二字）。同批另 1 例非台湾：`company_WanrunIntelligence`「万润智能」实为**润泽科技**（300442），原名系误译且与台股上櫃萬潤科技 6187 构成近名陷阱。
**根因**：入库时按「业务描述 + 近似中文名」建节点，**从未回交易所登记名**；且其中鴻勁/旺矽/穎崴三家在**同一篇大摩报告语境**下被并列（图内目标价与业务描述与该报告完全对应、唯独名字错位），说明是**报告阅读期的名对错位**而非入库幻觉——即 LLM 认对了实体、写错了名字。
**处置**：已随「上市代码补录与校对批」按 TWSE/TPEx 登记名订正（`name` 字段 + `_code_correction_20260924` 留痕，顶层 `_` 键不上 wiki 卡）；**独立复验对 16 条改名逐条回源，无一条改错**（5 条重点抽查全部系正确的张冠李戴纠正）。
**预防门禁候选**：入库 QA 增「**台/港公司节点 name 须与交易所登记名一致**」断言——对 `region ∈ (台,港)` 的 company 节点核 name 是否命中官方名录，未命中即报；与「别名须与实体同指」（ERR-20260823-001 族）互为补充。**同族计数**：本条为 ERR-20260602-001 / FIX-20260619-001 族在**「名字层」**的新形态（此前各例多为 id 层、边归属层、别名层）。
**来源**：2026-09-24 上市代码补录与校对批（6 并行核实员 · TWSE/TPEx 官方名录 · 独立复验 PASS_WITH_LIMITS）
**状态**：🔄 已修待验（2026-11-24 补行首状态行，照录 2026-08-31 中微三节点追记句中所写状态，之后未见验收记录；2026-09-24 台湾名追记已随批订正并经独立复验。依 G-X296 写作约定，供经验索引识别）

## [ERR-20260608-001] 价格层并发写竞态：price_extract 与 kg_ingest 钩子不可同时跑
**状态**: ✅ 已知约束 **优先级**: 🔴 高
**触发**: 两者都向 `prices/commodity_prices.jsonl` append；并发时各自读 pre-state 再写 → 撞键/丢点（本次 kg_ingest 价格钩子与源码编辑赶在一起，致 53 条混入 + 部分预测点被吞）
**解决**: 顺序跑、不并发；价格层唯一写入口 `price_query.append_prices()`（去重+重建快照）
**预防**: 回填期间不跑新文档 kg_ingest；分工 kg_ingest 管新文档、price_extract 只做一次性回填

## [ERR-20260608-002] 价格去重键漏 horizon → 现价/预测同日撞键误并
**状态**: ✅ 已解决 **优先级**: 🔴 高
**触发**: 去重键 (commodity,grade,price_type,as_of,source_file) 不含 horizon → 同篇同商品同类型同日的"现价/历史对比"与"预测"被判重复，后者被丢（典型：MLCC基粉 涨跌幅 历史+10% vs 预测+10%）
**解决**: 去重键 / 快照键(rebuild_latest) / _price_id 全部加入 horizon；price_query + price_extract 同步修；已污染数据清层重建（重置种子 21 条→Doctor 重跑回填）
**预防**: 价格 schema 凡区分时态（现价/预测/历史对比）的维度都须进去重键
**升格**: 2026-11-23 与同族条目合并升格通用教训 [G-X291]（多写方共用记录的去重键须含全部区分维度 · Doctor 批 DRM-20261122-1231-02）

## [ERR-20260608-003] kg_merge 去重并入已有节点时不 union provenance → 已处理研报"零来源"
**状态**: ✅ 根治闭环（2026-06-25）——第①步 _merge_data_sources 复合键 (file,reference)；第②步 forward cite 指纹走 Route A（kg_ingest 加 cite_nodes 槽 + _cite_nodes_to_updates 纯函数 + 零足迹告警，单测 3/3、第①步回归 4/4），原拟「另立高风险 PRD」由更轻的 Route A 取代。残留仅历史 207 孤儿回填，降级为数据卫生 followup（forward-only 观察期）**优先级**: 🟡 中
**进展（2026-06-24 复盘 P1）**: 第①步落地——`kg_merge._merge_data_sources` 去重键 `reference` → `(file, reference)` 复合键，根治「同 reference 不同 file 被吞」；加 `tests/test_kg_merge_provenance.py` 4 测全过（含旧逻辑复现 ERR-003 对照）。**残留第②步**：某报告仅「提到」已存在实体、未改属性时 kg_ingest 不把它写进 patch → merge 层无源可 union，需改 kg_ingest patch 生成 + provenance 覆盖率门槛告警，触及入库主链、风险高，**另立 PRD**。下方为原始诊断。
**触发**: 建生料关系图时发现 37 篇已 `kg_processed=true` 的研报在 canonical 里无任何节点/边 `data_sources.file` 记到 → 抽样核对其实体（碳化硅/华工/800G/电子布等）都已在图谱、但来源记的是别篇
**真因**: kg_merge 合并时实体若已存在→并进已有节点，却**不把本篇 file union 进 data_sources**；报告"处理过"却查不到当过来源
**影响**: 按 file 反查溯源的下游全漏记（生料图谱/信源覆盖/研报审计）；低估热门实体来源广度；误判已入库为未入库
**绕过**: 生料图侧加"内容回链"（扫正文匹配枢纽名补连，弱连接），覆盖 114→154/169，非根治
**根治**: kg_merge 去重并入时 union data_sources（按 file+reference 去重，注意置信度/vintage 合并、防膨胀）；加单测+provenance 覆盖率门槛
**详**: Database/行业研究/渊图_GOTCHAS.md [ERR-20260608-003]
**追记（2026-11-07 Doctor 裁 25A/25C · ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：`kg_promote.py:187` 在 `_v22` 硬拦之后、备份写盘之前调用 `warn_index_coverage`，返回值不参与 exit；gate22 测试 C1/C2 过，实跑 index 789 篇无 single_patch 指针、147 篇未引用只告警））**: 25A `rules/kg_promote.py` 接入 `kg_gates.warn_index_coverage`——index 已处理 file 须被 canonical data_sources 引用 ≥1 次，**只告警不拦**，打印未引用篇数与前 10 个文件名（本次实跑：789 篇已处理、**147 篇未引用**）；最小单测 `tests/test_gate22_numeric_caliber.py` C1/C2。**25C · 2026-11-07 Doctor 裁：147 篇历史欠记不回填，用生料图内容回链兜底。**

## [ERR-20260609-001] 龙鱼六维:技术供需维把赛道β/嘴炮指引当公司兑现致虚高
**状态**: ✅校准 **优先级**: 🔴高
**触发**: 德科立72虚高(Doctor质疑嘴炮型)→校准62/谨慎
**根因**: 技术供需维用"赛道需求大"代替"公司自身订单/份额已兑现",把未落地期权当现实
**解决**: 三维(技术供需/竞争/新赛道)打"兑现折扣",分β(行业)vs α(公司),只为已兑现给高分;先过降级核查法(EXP-20260609-003-P)
**预防**: regime零容忍业绩下,ROE极低+靠guidance的设上限;同分段横向校验
**详**: Database/行业研究/渊图_GOTCHAS.md

## [ERR-20260611-merge] kg_merge 漏 --output 致 canonical 未更新 → kg_merge_safe.py 固化
**状态**: ✅修正（2026-06-11 卡点修复批次）**优先级**: 🔴高
**触发**: Doctor 跑 kg_merge 漏 `--output`，4 次默认输出时间戳文件、canonical 未动；commit 信息(2279/2777)与实际提交图谱(2227/2718)错位
**解决**: 新建 `Database/行业研究/kg_merge_safe.py`——输出强制指向 canonical（无漏写可能）+ merge 前自动备份 backups/ + patch 格式闸（缺 add_nodes 等四键拒绝合并，防错文件静默合 0 条）+ merge 后重读盘校验节点/边只增不减 + 打印与实际图谱强一致的 commit 命令。**今后合并一律用 safe 包装，不再裸跑 kg_merge.py**
**详**: kg_merge_safe.py 头注释；自测三关（合并/拒错/真库 dry-run）通过

## [ERR-20260614-001] TPU 在 evolves_from 裂成两分量 + 重复节点，待 dedup
**状态**: ✅ 已结案（2026-06-24）**优先级**: 🟢 低
**复盘核验+收口（2026-06-24）**: ① **重复节点已清**——codename_map 列的 6 个旧重复/张冠李戴节点（GoogleTPUv10Humufish / TPUV8AX / TPUV8X / GoogleTPUv8Zebrafish / GoogleTPUv7Ironwood / GoogleTPUv7eSunfish）逐一核对均已不在 canonical，06-19 dedup 已落地。② **「大小写两套」非重复而是两层粒度**：`TPUV6/V8/V9`=世代锚、`GoogleTPUv7/v8i/v8t/v10`=型号变体，图中 `v8t/v8i --part_of--> TPUV8` 结构本就对，不机械合并（ERR-001 自身铁律：张冠李戴禁自动选 survivor）。③ **谱系已理顺单脉**：删 3 条冗余/隔代 `evolves_from`（TPUV9→{GoogleTPUv7, v8t, v8i}）+ v10 改承 v9，世代脊成单线 `V6←v7←V8←V9←v10`，v8t/v8i 降生自 v7 + part_of V8；边 3263→3260，备份 `bak_pre_tpulineage.20260624_143139`。④ **伞节点框架决策（Doctor 2026-06-24 定）**：`TPUV8` **保留为 v8 世代锚**（维持 v8t/v8i part_of），不并入 v8i。下方为原始诊断。
**触发**: 建技术先进度 family 时发现 谷歌TPU 在 evolves_from 子图里裂成两个连通分量——小写 `product_GoogleTPUv7/v8i/v8t/v9_Pumafish…` 与大写 `product_TPUV6/V7/V8/V9`；且 `product_TPUv8t` 与 `product_GoogleTPUv8t` 名称同为「谷歌TPU v8t（训练版）」疑似重复节点
**影响**: 同一代际被拆成两套 id；按 family 聚合/溯源会低估关联；先进度对齐时需手工合并为一条 family（已在 tech_eras.json `family_google_tpu` 合并处理，不受影响）
**根治待办**: 跑 dedup 把大小写两套 TPU 节点按代际对齐合并、删重复 v8t（注意 union data_sources，见 ERR-20260608-003）
**详**: Database/行业研究/mapping/tech_eras.json review_notes

## [ERR-20260609-001b] α折扣串维重复扣分→维度正交修正
**状态**: ✅修正 **优先级**: 🔴高
**触发**: ERR-001把"利润未兑现"同时扣技术+竞争+财务三维(扣三次);Doctor纠:财务问题只扣财务,技术好不扣技术,订单好不扣竞争,扩产对齐供需是好事
**解决**: 维度正交归因——负面信息先归一个维只在该维扣;扩产/重资产爬坡默认中性偏正;但竞争维真问题(源杰单客户/联讯链内循环)仍保留
**详**: Database/行业研究/渊图_GOTCHAS.md

## [FIX-20260615-001] 三环集团 id 拼音误植 Sanhua→Sanhuan（系统性近名坑）
**状态**: ✅ 已修复 **优先级**: 🟡 中
**触发**: 跑龙鱼五力时发现三环集团节点 id 为 `company_SanhuaGroup`——"Sanhua" 是三花（智控,002050,制冷/汽车热管理/机器人执行器）的拼音，三环应为 Sanhuan。属 ERR-20260602-001 同类近名坑。
**核查**: name「三环集团」正确、内容(MLCC/离型膜/洁美/南充德阳)确系三环、图谱内**无三花智控节点**故零碰撞——错的仅 id 串与 alias「Sanhua Group」。误植系统性：连带 4 个 concept/metric 节点 id 同误。
**方案B(彻底·Doctor 批)**: 5 个 id 全 Sanhua→Sanhuan + 9 边/12 端点同步 + alias 修正并补真别名(潮州三环/CCTC/300408) + 加 properties.stock_code 与 disambiguation 防混 + wiki 卡 sanhuagroup.md→sanhuangroup.md。
**安全纪律**: 备份 backups/…preSanhuanRename + 断言节点2367/边2860守恒+无残留+无悬挂+body仅公司节点改。沙箱删不了旧 wiki，交 Doctor `git rm`。
**预防**: 入库后跑 rules/name_code_consistency_check.py；易混公司(三环Sanhuan/三花Sanhua)登记防误。

## [FIX-20260616-001] 盛科重复节点 company_Centec / company_CenturyCore（ERR-20260602-001 同类）
**状态**: ✅ 已落盘核验（2026-06-25 核 canonical：company_CenturyCore 已不在、company_Centec 保留并挂全 10 节点边系，去重生效）**优先级**: 🟡 中
**触发**: 入交换芯片结构增量时发现盛科通信有两个节点——`company_Centec`（挂集采/SwitchTray 边）与 `company_CenturyCore`（挂 supplies Switch256T/512T、competes 博通/中兴微、enables from DualVendorPolicy 边），同实体重复。
**核查**: 两节点 aliases 都含「盛科」；CenturyCore 的 competes_with 博通边与 Centec 既有 `rel_Centec_BroadcomCompete` 重叠。零代码碰撞（非近名拼音错，是纯重复实体）。
**方案(Doctor 批 · 保 Centec)**: `mapping/dedup_centec_20260616.py`——重指 5 边(CenturyCore→Centec)、与既有同向同型边去重合并 data_sources、合并 props/aliases/data_sources(补真别名盛科通信/Centec Communications/688702)、删 CenturyCore 节点。备份 backups/…dedupCentec + 守恒断言(节点 -1 / 无残留 CenturyCore / 无悬挂 / 无重复边 / 无关节点逐字节守恒)。
**预防**: 公司入库前先 kb 查重（同实体异 id）；入库后跑 name_code_consistency_check。

## [派工·非坑] ⚡ 更新健康埋点（派工v1 · 2026-06-24）
**状态**: ✅ 已做（2026-06-24）**优先级**: 🟡 中
**落地**: 写 `scripts/write_health.py`（可复用 stamp，跑结构校验→写 `mapping/_health.json`：updated_at=canonical mtime、update_ok=全绿则 true）+ 已生成首版 `_health.json`（全绿 2713/3260）；`asset_manifest.json` 渊图KG 节点补 `health_file`。看板「渊图KG」卡即点亮「更新时刻 +（无错误/报错）」。固化建议：把 write_health() 接进 kg_merge_safe 落盘成功分支，未来每跑自动刷新（未做，留待动既有码时一并）。
**详**: `Claude/Projects/海螺姑娘/dashboard/UPDATE_HEALTH_派工_v1.md`（任务卡 ⑤）；原待办见 git 历史。

## [BACKLOG-20260624-001] 非规范前缀节点 + 剂泰科技/METiS 生物子图串入（2026-06-24 复盘：实况比记录严重，脚本就绪待 apply）
**状态**: ✅ 已 apply 落盘（2026-06-25，commit 9e9a259）——节点 2713→2699、边 3260→3246，MITMediaLab 保留+剥离、equipment_ 纳入允许集、milestone_×3→event_/market_×1→concept_ **优先级**: 🟡 中（原记 🟢，复盘上调）
**复盘订正实况（2026-06-24）**: 记录原写「6 前缀 + 2 疑串入」，实测**非规范前缀 18 个**、**生物串入为整篇`剂泰科技：全球独家AI纳米递送平台`报告的 15 节点子图**（远超记录）。
- **前缀 18 拆分**：`equipment_`×12（制造设备类·type=equipment·成体系）→ Doctor 裁定**纳入允许集**（已改 `kg_ingest.py` known_prefixes/KNOWN_PREFIXES 加 equipment，不动图）；`milestone_`×3（OCS认证/量产订单/盈利兑现）→ `event_`；`market_`×1（OpticalChipTestEquipment）→ `concept_`；`technology_`×2（LipidBert/高通量LNP）属下方 bio 子图，随删。
- **bio 串入子图 15 节点**（剂泰/睿正/科拓/菁童/MITMediaLab + 陈红敏/赖才达 + MTS004/108 + LipidBert/高通量LNP + 非肝靶向/心肌靶向/双轮模式/LNP专利）：全溯源同一篇剂泰科技研报，属生物医药/mRNA递送，非渊图 AI 硬件域。
**裁定（Doctor 2026-06-24）**: ① equipment_ 纳入允许集；② 边界点 `company_MITMediaLab` **保留+剥离**剂泰 data_source/bio 边（保住手工补的「电液纤维肌肉」合法关联），其余 14 节点删；③ `TFLNPhotonicChip`(薄膜铌酸锂光子芯片) 是正当光子内容**勿误删**（仅 substring 撞 LNP）。
**落地**: `mapping/cleanup_yuantu_bio_prefix_20260624.py`（归档子图→archived/ + 备份 + 守恒断言 + 删14+改4前缀）dry-run 全过：节点 2713→2699、边 3260→3246、MITMediaLab 仍连电液纤维肌肉、前缀改名同步 16 边端点。**待 Doctor 终端 `--apply` + git**。
**预防**: kg_ingest 已校 type↔id 前缀∈允许集（本次把 equipment 纳入唯一真相集）；建公司/技术节点前先 kb 查重 + 核 data_source 主题域，防跨项目（生物/AI硬件）串入。属 ERR-20260602-001 族系的「跨域串入」变体。

## [FIX-20260626-001] 盛合 CoWoS-L 口径矛盾：节点 prop 与 supplies 边冲突（粒度+时效错配，非真矛盾）
**状态**: ✅ 已 apply（2026-08-20 读盘复核：canonical `concept_DomesticCoWoSLPackagingLandscape` `_meta.校对_盛合CoWoSL粒度时效_2026_06_26` 留痕在盘——原「待 Doctor 终端 apply」尾巴为过时状态）**优先级**: 🟡 中
**触发**: Doctor 追问「盛合也部分上混合键合了么」→ CC 核图谱发现 `concept_DomesticCoWoSLPackagingLandscape` prop「盛合承接 CoWoS-S，不涉及 950/960 CoWoS-L」与 `rel_Shenghejingwei_supplies_HiSilicon`（含 950PR）/ `rel_Shenghejingwei_Supplies_Ascend950PR`（封测）冲突。
**核查**: 非真矛盾。旧口径 P1 = 帕米尔 2025-05-31（一年前·prop 标 undated）；新口径 P1 = 帕米尔 2026-04-27 / 2026-06-22。**950PR = 入门级小尺寸 CoWoS ≠ 950/960 旗舰大尺寸 CoWoS-L**——盛合承接 950PR 入门级，旗舰大尺寸归华为自有产线（Tier1 领先约 3 个月）。混合键合方面：盛合唯一连接是麒麟2026 一单（P2 华泰，2026 秋季未上市），确凿量产仍是 2.5D micro-bump 20μm。
**解决**: 精修 prop 为分粒度口径 + 加 `_meta.校对_盛合CoWoSL粒度时效_2026_06_26`，保留全部边。patch `mapping/_v3_20260626_盛合校对_manual.json`，纯 update 计数 2702/3254 不变。
**预防**: prop 带时态/粒度（入门级 vs 旗舰）须显式 as_of；近名/口径冲突先比 data_vintage 再判、新覆旧；同实体多批次入库做交叉口径核对。属 ERR-20260602-001 族系。

## [NOTE-20260626-001] kg_ingest 后续薄 patch 把既有公司节点「瘦身」：desc 精简 + props 清空成 {}
**状态**: ✅ 已根治（2026-06-26 深合并实装+单测 4/4 · 2026-08-08 复盘补标）
**类型**: 📝 数据卫生（回归）→ ✅ 已根治（2026-06-26 深合并实装）**优先级**: 🟡 中
**根治（2026-06-26）**: `kg_merge._deep_merge_dict_fields` 对 `properties`/`_meta` 改子键并集深合并（patch 子键胜出、base 独有保留），took_patch 分支节点+边均接入。薄/空 props patch 不再冲掉富 props。单测 `tests/test_kg_merge_deepmerge.py` 4/4（含空 props、子键覆盖、_meta 并集、富 props 不丢）；provenance 既有单测 4/4 回归通过。代价：无法再经 patch 删子键（本库 props 累加事实，可接受；删走专门脚本）。下方为原始诊断，留档。
**现象**: `company_Shenghejingwei` 在 2026-06-22「950 产能」批次后 updated_at=2026-06-24，desc 仅剩 3 句、`properties={}`；而 wiki 卡（2026-06-23 快照）仍存 46 条 props——**卡比节点全**。
**真因**: kg_merge `_merge_node` 在 patch 胜出时 `merged=deepcopy(patch_node)` 后只保留 base 中 patch **未提供**的顶层 key；若本批 LLM 产出薄 patch **带了** `properties`（哪怕是 {} 或少量），整块替换掉旧富 props（top-level 替换、非深合并）。
**绕过/解决**: 从 wiki 06-23 快照回填 desc + 46 props（本次已做，保留 06-24 新增的「2025 管理问题」事实）。
**预防**: ① 入库后抽查热门节点 props 是否被薄 patch 冲淡；② 富节点 props 以 wiki 卡为快照备份源；③ 治本选项：kg_merge `properties`/`_meta` 改深合并（patch 缺的子 key 保留 base）——触及入库主链，另议立项。

## [NAMING-20260628-001] 命名规范铁律：禁裸拼音简称 id + 三路审计对账法（ERR-20260602-001 族系总治理）
**状态**: ✅ 已立律 + 配检测脚本 + 12 组真重复合并落地（2026-06-28，canonical 2767/3337）**优先级**: 🔴 高
**触发**: Doctor「不允许再出现 company_xiandao/company_tongmei 这种简写节点名」。裸拼音简称 id 光看无法唯一定位实体（先导有微电子/集团/基电/智能多家；通美有 AXT/北京通美/金瑞佳业），是张冠李戴温床。
**核查法（Doctor 定）**: 开 **3 个独立 subagent 同任务核查、互不喂结论**，CC 对照三方结论差异 → 对分歧点做二次重点核查（联网+desc）。本次成效：三路共识 9 组真重复 + 二次核查坐实 3 组（天弘=Celestica/长光华芯幽灵节点/铟杰=英杰），并**驳回 1 个误并**（利森诺克 Lisenoke ≠ 力森诺科 Lisennock=Resonac——靠 Showa「为利森诺克供铜箔」的矛盾识破，单路会误并）。
**落地**: ① 合并 12 组（海光/海思/Meta/台光三合一/中兴微/鼎泰高科/通美/新凯来/鑫耀=新耀/天弘=Celestica/长光华芯/铟杰=英杰）；② 改名纠错（升腾删 Enflame 别名归华为昇腾·910C 实为昇腾；GUC 正名创意电子·清「世界先进/世芯」错挂）；③ 立**命名规范铁律**写进 `Database/行业研究/CLAUDE.md`（禁裸简称 id/上市带 code/大小写唯一/外企用全称）；④ 配检测脚本 `rules/bare_alias_check.py`（[1] 大小写重复必修·[2] 裸简称清单·[3] 近名兄弟簇），接 batch 后跑。治理后 [1]=0、33 组近名兄弟人工扫均为合理母子/不同实体。
**遗留**: 利森诺克真身（独立 CCL 厂·联网未坐实）；宝德 PowerLeader 液冷描述疑张冠李戴（待回研报）；222 单义裸简称登记黑名单渐进改；先锐科技英文待核。
**预防**: 新建 company 节点遵铁律；batch 后强制跑 bare_alias_check.py；易混/族系实体（先导/通美/住友/三菱/鼎泰/海光/海思/台光/中兴微/生益…）建节点前 kb 查重 + 联网坐实英文名↔实体。属 ERR-20260602-001 / FIX-20260619-001 族系总治理条。

## [ERR-20260718-001] LLM 把正文首行「XX-学习材料（MMDD）」当文件名写进 data_sources.file → provenance 静默失配
**状态**: ✅ **已根治闭环（2026-07-18 当日）** **优先级**: 🔴 高
**根治落地**: `kg_ingest._enforce_source_filename(patch, filename)` —— patch 解析后、cite/价格钩子/merge **之前**，强制把所有 `data_sources.file` 覆写为真实文件名，**不采信 LLM 输出**。LLM 编造的原值留痕在 `ds['_file_llm_said']`，改写数 >0 即打 WARNING，作为长期监控指标（本次 15 篇里 3 篇跑偏，非偶发）。
**为何选后处理而非改 prompt**：prompt 是请求、后处理是保证；且同文件的 cite 路径（`_cite_ds`）一直是代码直写 filename，从未产生幽灵，可作对照佐证。
**安全性论证**：一个 patch 只对应一篇文档，filename 唯一，不存在「合法引用其他文档」情形（LLM 只看得到这一篇）；跨文档 data_sources union 发生在 kg_merge 阶段，不受影响。
**测试**: `tests/test_enforce_source_filename.py` 18/18（含分裂型真假混杂、标题型/日期型两种篡改、6 类边界）；既有 provenance 4/4 + deepmerge 4/4 回归通过。
**历史数据清理**: 本批归正 86 处 + 绿的谐波 49 处 + 历史幽灵 A/B/D1 共 2116 处；幽灵总量 371 种/4487 处 → **287 种/2371 处**。剩余多为已归档 PDF、`web:` 网页源、以及归一化后有多候选的歧义项（机器分不出，**宁可不修**）。
<!-- 以下为原始诊断，留档 -->
**原状态**: 🟧 本批已归正（86处），根治待立项
**触发**: 2026-07-18 帕米尔15篇 batch，六氟丁二烯篇报「provenance 零足迹」。查证发现节点确已抽出（6节点/6边），但 `data_sources.file` 写的是 LLM 自造的名字，按 file 反查匹配不上。
**真因**: `kg_ingest` 让 LLM 自行产出 `data_sources.file` 字段，而 LLM **不知道真实文件名**，于是拿文档正文首行的「XX-学习材料（MMDD）」或**处理当天日期**去编。本批 3 篇中招 86 处：
- 六氟丁二烯 14 处**全错**（用了处理当天 `2026.07.18`，真实文件 `07.12`）
- 磷化铟 41 处幽灵 / 16 处真名 —— **分裂**
- 超节点交换机 31 处幽灵 / 26 处真名 —— **分裂**
**★ 告警盲区**: `provenance 零足迹` 告警只在**该篇一处都没记对**时触发。磷化铟/交换机因为有部分节点记对了，**告警不响、静默漏过** —— 这是比坑本身更危险的部分。
**波及历史**: 上一批（2026-07-13）绿的谐波篇同样中招，幽灵 `2026.07.12-帕米尔研究：减速器学习材料：绿的谐波人形订单超30万台.md` 49 处**已进 canonical**。全图另有 373 个对不上磁盘的 file 名，但多数应属文件移动/归档/Notion hash 清理，**不可一概算篡改**，需专项审计逐个配对。
**影响**: 不伤图谱结构正确性（节点/边/type 全对），只污染按 file 反查的溯源链——正是 ERR-20260608-003 当初要根治的伤害，从另一个口子漏回来。
**本批处置**: `mapping/fix_batch15_20260718.py` [7] 按显式映射归正 86 处，加 `_file_corrected_by` 审计字段。
**根治方向（待立项）**: `data_sources.file` **改由代码强制写入传入的真实文件名，不让 LLM 产出该字段**——LLM 本来就无从知道文件名，没有任何理由让它自由发挥。触及入库主链，单独立项。
**关键澄清（Doctor 2026-07-18）**: 正文（MMDD）**不是 LLM 编造**，是文档标注的**会议日期**；文件名日期是**纪要发布/获取日期**（Doctor 无法参加所有会议，会议与纪要之间有 1-7 天延迟）。语义上会议日期更准 → 另立「会议日期改名批」对齐 32 篇。**但改名修不了本坑**：LLM 连标题一起重写成「XX-学习材料」，日期对上标题仍对不上，两件事必须解耦。
**预防**: ① batch 后除看零足迹告警外，**必须主动扫「幽灵 file」**（`data_sources.file` ∉ 磁盘真实文件 ∪ index）——告警抓不到分裂型；② 逐篇核对「本篇真实文件名被记为来源的次数」，为 0 或异常偏低即中招。

## [NOTE-20260718-003] raw/ 混着「老石谈芯」视频转录，与帕米尔纪要**日期常撞车**——按日期配对文件必错配
**状态**: ✅ 已沉淀（配对规则已立 2026-07-18 · 2026-08-08 复盘补标）
**类型**: 📝 数据事实（配对陷阱）**优先级**: 🔴 高
**触发**: 2026-07-18 修历史幽灵 file 时，想用「幽灵名的日期段 + 该日磁盘文件唯一」来自动配对。实测直接错配：
- `2025.05.31-帕米尔研究：先进封装：学习材料.md` → 配到 `2025.05.31-老石谈芯-宝马竟然想靠这个技术弯道超车…`
- `2026.06.15-帕米尔研究：玻璃基板学习材料.md` → 配到 `2026.06.15-老石谈芯-中国市场，对于遥遥领先的英伟达…`
- `2026.06.08-帕米尔研究：碳化硅衬底-学习材料.md` → 同日只有老石谈芯转录
**真因**: `raw/视角/老石谈芯/` 下有大量视频转录，文件名同样是 `YYYY.MM.DD-` 前缀，**与帕米尔纪要共用日期命名空间**且数量可观，「该日唯一文件」这个条件经常由老石谈芯的篇目满足。
**正确做法**: 配对**必须日期 + 主题双重校验**——从两侧文件名剥掉停用词（帕米尔研究/学习材料/调研/纪要…）后算字符重合率，要求 ≥60% **且显著领先次优**（≥+0.25）才采信。实测该规则把 8-9 种错配全部拦下，只放行 10 种主题 100% 重合的。
**附带坑**: 主题词切分若用 `len>=2` 过滤，会把**单字主题**（「钨」「膜」）滤成空集、误判为零重合——`2026.06.15-帕米尔研究：钨-学习材料.md` 一度被判无匹配，实际对应 `钨价企稳反弹`。改用字符级重合后正确。
**预防**: 凡在 `raw/` 下做「按文件名/日期自动配对」的操作，先确认候选集里有没有老石谈芯（及其他视角类转录）。属 FIX-20260619-001「张冠李戴禁自动配对，必逐边核」在**文件层**的同构表现。

## [NOTE-20260718-004] 重指边去重必须只作用于被重指的边，否则误伤显式声明的重复边组（原号 NOTE-20260718-002 · 2026-08-08 复盘重号拆分改此号）
**状态**: ✅ 已沉淀（规则已立 2026-07-18 · 2026-08-08 复盘补标）
**类型**: 📝 流程教训（CC 自查）**优先级**: 🟡 中
**触发**: 写 `fix_batch15_20260718.py` 时，TPU 合并段的去重循环遍历了**全部**边（用一个 `seen_keys` 累积），结果把 [3] 段本该显式处理、且要**把 description 并入 properties** 的两组重复边提前**裸删**，信息丢失。dry-run 计数 `tpu_edge_deduped: 4`（预期 2）暴露了它。
**解决**: 拆成两步——重指阶段**只重指不去重**；去重统一推迟到 [3b]，且 survivor 优先取「未被本脚本重指」的既有边，被撞边的 `description` 存进 `keep.properties`、`data_sources` 并集合并。
**预防**: ① 凡「合并节点后重指边」的脚本，去重范围**必须限定在 touched 集合内**；② dry-run 的计数与预期不符**即视为 bug**，别放过（本次正是靠 4≠2 逮到）；③ 去重一律「保留最丰富 + 信息并入 + data_sources 并集」，不裸删（沿 2026-05-23 完整性清理立的规矩）。

## [NOTE-20260712-001] kg_merge_safe.py 不吃 `--base`（与 kg_ingest.py 参数面正相反）——贴错旗标 argparse 直接报错、merge 空转
**状态**: ✅ 已澄清 **优先级**: 🟢 低
**触发场景**: 2026-07-12 特斯拉 patch promote，CC 给 Doctor 构造终端命令时写成 `python3 kg_merge_safe.py <patch> --base mapping/行业知识图谱_完整数据库.json`。两条 merge 命令（dry-run + 正式）argparse 均报 `error: unrecognized arguments: --base …`、**未执行**（无害：canonical 早已在本会话 promote 到 3125/3683，读盘核验 + git tree clean 佐证）。
**根因**: 两脚本参数面**相反**、极易交叉记混——`kg_merge_safe.py` 签名仅 `[-h] [--dry-run] patch`，base=canonical **已内建强制指向**（见 ERR-20260611-merge：safe 包装就是为「输出强制指向 canonical 无漏写」而生），**不接 --base**；而 `kg_ingest.py --batch` 反而**必须**带 `--base mapping/行业知识图谱_完整数据库.json`（见 ERR-20260709-001：find_latest_kg 不扫 mapping/）。
**预防**: 构造命令前认准脚本——**promote/merge** 走 `kg_merge_safe.py <patch> [--dry-run]`（无 --base）；**ingest 批处理**才带 --base。贴 Doctor 终端前对一眼 usage，避免整轮终端往返空转。

## [NOTE-20260718-002] 研报数字必回原报告看信源标注——转述链最先丢的是时间限定词
**状态**: ✅ 已沉淀（信源定级规则已立 2026-07-18 · 2026-08-08 复盘补标 · 原重号拆分：本条保留原号，「重指边去重」改 NOTE-20260718-004）
**类型**: 📝 数据卫生（信源定级）**优先级**: 🟡 中
**触发**: 2026-07-18 核实比亚迪电子光模块，「800G 月产能 5 万只」这一广泛流传的数字，追到底是开源证券 2025-09 研报原文「2025 **年内**产能 5 万**片**/月」经东财财富号「股问观值」转述后的变形。所有二次传播均可回溯至同一句话。
**三处损耗**（按危害排序）：
① **时间限定词丢失**——「年内」消失后，**年度目标伪装成既成现状**。最隐蔽、危害最大。
② 量词漂移——「片」→「只」。
③ 单源伪装共识——一句话经自媒体扩散后被引为「市场普遍认为」。
**规则**:
- 引用研报数字前，**必须回到原报告看它自己的信源标注**（据公司交流 / 据公司公告 / 券商测算），据此定级：管理层口径→P1；券商自行测算→P3。拿不到原文的，一律标「**P2·单源转述·信源类型未知**」，不得升级。
- 转述文本里凡出现「年内」「有望」「预计」「目标」等限定词，**入库时必须原样保留**，不得压缩成陈述句。CC 本轮初稿即因删「年内」二字把目标写成现状。
- 同一数字若所有二次传播都能回溯到同一篇，即为**单源**，**不因传播广度升级**。
**配套**: 与「高时效数据不入 canonical」铁律配套——高时效数字即便只入 props 注记，**限定词与信源类型也须一并写入**。
**同批次副产**: 同一核实还撞出**分部口径矛盾**——2025H1 分部「新型智能产品」72.09 亿（其中数据中心相关 10 亿）vs FY2025 年报分部「AI 算力基础设施」9.43 亿，H1 已 10 亿而全年 9.43 亿，必非同口径。教训：**跨期引用分部数据前先确认分部划分未变**，公司常在年报重划分部。属 FIX-20260626-001（粒度/时效错配）族系。
**详**: `Database/行业研究/raw/archived/光通信_20260813/核实/2026-07-18-比亚迪杀入光模块传闻核实札记.md`

**追记（2026-09-19 · 同根复发第 2 例 → 按合同⑤登记「应升格通用教训」，不由实施者闭环）**
**触发**: Doctor 提交一张网传「大摩 Nvidia NVL72 Bill of Materials（Exhibit 3）」图，问大摩近期研报是否真有此表。核实本体结论：**表为真**（摩根士丹利 2026-05-20 研报《亚太大中华科技硬件：Rubin机架物料清单、组件含量及ODM附加值分析》·17 页 · Exhibit 3），**最早公开出现 2026-05-21**（wccftech `datePublished 2026-05-21T05:15:16Z`）。8 月下旬至 9 月中旬的「大摩近期研报」二次流传，触发点＝彭博 2026-08-22 报道英伟达通知客户 2027 年初出货机型涨价 >15%，各家转载一律写「此前估算」。
**复发点（本库侧）**: `product_NvidiaVR200Rack` / `product_NvidiaGB300Rack` / `product_HBM4ForVR200` 三个节点的 `data_sources` 记的是**转述源日期**——`reference: "Research, 2026-08-16"` · `data_vintage: 2026-08-16` · `file: 2026.08.16-Boss老白-英伟达涨一倍_…md`（抖音转录）。**底层报告的时点（2026-05-20）在整个 provenance 里不存在**。下游若按 `data_vintage` 判新鲜度，会把 5 月口径读成 8 月新料——这与全网那次误读是**同一个坑，只是换在 canonical 自己的字段上**。
**同链第二处损耗（量词/精度）**: 转述把精确值抹成概数——$7,803,148→7,800,000 · $3,994,551→3,990,000 · $2,001,600→2,000,000 · $373,939→370,000 · $116,730→117,000 · $72,080→72,000 · $2,520,000→2,500,000。原表 12 行 Diff% 与两列合计**内部自洽**（重算：GB300 3,994,551 / VR200 7,803,148 / 总 +95.34%），概数化后仍自洽，故**不触发任何既有 QA 闸**。
**复发形态归纳**: 第 1 例丢的是**正文限定词**（「年内」），本例丢的是 **provenance 层的原报告时点**——同一根因「转述链不携带时点」，换了载体即绕过了既有信源定级规则（该规则只管正文，不管 `data_sources` 字段）。
**待议（方向性·归 Doctor）**: ① `data_vintage` 语义是否应在「源文件 vintage」之外增记「底层报告日期」字段（改动触及 schema 与全库回填，非实施者自决）；② 三个节点是否按 MS 2026-05-20 原文回填精确值 + 补原报告 provenance。
**证据**: `Database/行业研究/raw/核实/2026-09-19-大摩VR200机柜BOM核实札记.md` · 节点 props 实读（canonical 6401/7031）· 未参与实施的 subagent 独立复核（PASS_WITH_LIMITS，推翻本场一处行方误标：Rubin Ultra $21M 系美银 BofA 非大摩）。

**验收（2026-09-19 · 独立审核者 A）**: PASS —— 独立实读 canonical 逐字段核：声称 10 处值全中、三节点各 +1 条 provenance（摩根士丹利, 2026-05-20 · P2 · cite · vintage 2026-05-20）；备份件 SHA-256 复算 = 回填前值 `64d725da…` 逐字节相符（真回滚点），备份↔现文件全树 deep-diff 变更集合**恰为**该 10 处（另仅 `metadata.updated_at` + 三节点 `updated_at` 时间戳、三处 `data_sources` 长度 +1，无其他差异）；nodes/edges 6401/7031 不变；补丁无 `_audit` 夹带、props 与 canonical 现值全等；`_health.json` overall=ok；commit `5829b3f3`（2026-09-19 03:32:54 -0700）于 `.git/logs/HEAD` 实读在场。本签仅对事实性回填落签；段落内「待议（方向性·归 Doctor）」所列各项未裁、不在本次落签范围。

**追记 2026-10-16（同根复发第 2 次 · 新形态：时态限定词被核实链压平 · 应升格通用教训）**：Doctor 抓出——生益科技 10-08 e 互动董秘原话「公司**有开发**对标味之素系列增层胶膜的产品」，两处核实链均将其压平为「**已开发**」：① 2026-10-09 场（`brain/TODO.md` 生益 SIF 条「官方 10-08 互动平台『已开发·对标味之素·与 BT 载板协同』」）；② 2026-10-16 场 subagent 核实报告「官方证据链只支撑到『SIF 系列增层胶膜**已开发**』」＋ CC 周报沿用。**形态差异**：本条原记「转述链丢**时间**限定词（年内/预计）」，本次丢的是**时态**限定词（有开发≠已开发）且发生在**核实链内部**（核实员自己的结论句）——比外部转述更隐蔽：核对结论本身默认可信、不回原文。**判据可复用**：① 公司互动/公告原话凡用「有开发/已布局/推进中」等无完成态动词，引用时**不得**换成「已开发/已完成」；② 对照同一主体在同类问题上用完成态的措辞（本场：生益 8-25 业绩会讲封装基板材料用「已大批量应用」、讲 SIF 系列却用「有开发」——措辞差即披露水位差）；③ 「请关注定期报告」收尾＋平台标签「回避敏感问题」是回避信号。**同族计数**：第 2 次（09-19 时间限定词 / 10-16 时态限定词）——按合同登记「**应升格通用教训**」（升格由 Doctor 裁，本条不自升）。**来源**：2026-10-16 生益类ABF跟进场（Doctor 提问时态 → CC web_fetch 逐字核原文）。

**追记 2026-12-03（同根复发 · 新形态：新闻转述里把「几个信源说了哪句」合并上收 · 已追记通用教训 G-X112（Doctor 2026-12-03 点选），本条不闭环）**：追踪路透 12-02 独家（腾讯/阿里/字节把 Nvidia 预算转向国产芯片）时，CC 首版增量块 U-20261203-01 被未参与实施的审核者判 **FAIL**。**硬证据**：①信源数上收——原文「四位知情人」只撑总体转向，「腾讯一半预算」「阿里加码平头哥」各两位、「华为仍为最大国产供应商」仅一位，产能受限只写 the sources 无数目，SMIC 扩产受限是路透自述，首版统写成「四位信源称」；②出处串门——「东南亚」一句出自路透，首版归给 DW；③管理层公开口径（Lau 约 11-18、Wu 11-19 的 20 GW）被漏，J-08 判词因此失据；④「首个」属推断却写成陈述。**根因同本条**：转述链最先丢限定——本例丢的是**归属限定**（信源数与说话人），和第 1 例丢时间限定词、第 2 例丢原报告时点同一路数。**修法（已做）**：只追加不改的修正块 U-20261203-02 逐句重标信源数与出处，复审 **PASS_WITH_LIMITS**。**预防门禁（建议）**：新闻类增量块凡写「N 位信源」，逐句对应原文那句话的信源数；一句一归属，不跨句合并；推断词（首个/最大/首次）无原文支撑即标「推断」。**证据**：`Database/行业研究/美国AI政策与产业追踪-民主党执政预期.md` U-20261203-01/02 两块（行业研究仓 `eafeb2bb`）。**状态**：🔄 已修待验（修正块已复审；本追记的门禁未落任何流程）。

## [ERR-20260718-002] 并发会话覆盖：CC 改 brain 文件后被另一会话的 git 提交无痕回退
**状态**: ✅ 已复现并定位 **优先级**: 🔴 高
**触发**: 2026-07-18 本会话用 Edit 工具改 `渊图/GOTCHAS.md`（加 NOTE）+ `渊图/architecture/决策记录.md`（加决策条）+ 两处 frontmatter `updated`，工具均报成功。Doctor 终端 `git add/commit` 却报 **`nothing to commit, working tree clean`**。
**核查**: 沙箱 grep 确认两处改动**盘上根本不存在**（NOTE 计数 0、决策条计数 0、frontmatter 仍为旧值 2026-07-09 / 2026-05-14）。git 报 clean 是**正确的**，错的是 CC。
**真因**: 同日另有会话在动渊图（提交 `d5aa9d6 session: 渊图帕米尔15篇入库与provenance根治 2026-07-18`），该提交**包含 `渊图/GOTCHAS.md`**，把本会话的编辑覆盖/回退。会话中途 CC 曾收到「文件被外部修改」提示（frontmatter 从 2026-07-18 变回 2026-07-09），**当时未察觉那就是回退信号**。
**连带**: 同一并发会话把 canonical 从 **3207/3746 promote 到 3384/3903**，导致本会话三份文档记录的 `canonical_at_time: 3207/3746` 与 patch 的 `_base` 断言集体过期。
**规则**:
- **落盘类动作宣称完成前必 grep/stat 复核**（NOTE-20260709-001 元教训的再次实证，本轮 CC 连犯两次：说「已落」两次均未核）。
- 收到「文件被外部修改」提示时，**必须立即 diff 确认自己的改动是否还在**，不可默认「外部改动与我无关」。
- 动 brain tracked 文件前先 `git log --oneline -3 -- <file>` 看当日是否有并发会话触碰；写完到 Doctor commit 之间若跨越较长时间，commit 前重新核验。
- 引用 canonical 计数前**当场读盘**，不沿用会话早期读到的值——并发 promote 会让它在会话中途改变。
**预防**: 长会话中 brain 文件的「改 → 报告 → Doctor 提交」链条越长，被并发覆盖的窗口越大；高价值改动应**改完立刻请 Doctor 提交**，不要攒到会话末尾。

**追加（同日 · CC 二次踩坑 · 铁律边界订正）**: 铁律「不在沙箱跑 git 写命令」的边界被 CC 划错——以为只禁写命令，于是跑了 `git status --short` 做落盘核验。**`git status` 会刷新索引并创建 `.git/index.lock`，而沙箱无权删除**（输出末尾已有 `warning: unable to unlink '.git/index.lock': Operation not permitted`，CC 当时未理会），残留 0 字节孤儿锁，导致 Doctor 终端 commit 报 `Another git process seems to be running`。
- **订正后的铁律：沙箱内不跑任何 git 子命令，包括 `status`/`diff`/`log` 等看似只读的**。
- 需核验落盘一律用 `grep` / `stat` / `ls`；需看仓库状态则构造命令交 Doctor 终端。
- 残留锁处理：确认无真 git 进程后 `rm -f .git/index.lock`（本次锁为 0 字节、ps 无 git 进程，安全删除）。

**追加二（同日 · 交付格式教训）**: CC 把「拟写入文件的 Markdown 正文」放进代码块给 Doctor 过目，Doctor 误当命令粘进终端，触发一串 `command not found`（无副作用）。**规则：代码块只放可执行命令；给 Doctor 审阅的文档正文用引用块或普通段落呈现，并显式标注「这是文件内容，不是命令」。** 更根本的是——**文件内容应由 CC 自己写入，不该让 Doctor 手工搬运**。

## [ERR-20260814-001] xlsx recalc.py 沙箱超时 → soffice convert 等效重算绕过
**状态**: ✅ 已解决 **优先级**: 🟡 中
**触发**: xlsx skill 生成带公式工作簿（CPO 评分表 v2，52 公式）后，沙箱跑 recalc.py 验证公式缓存——profile 创建环节反复超时（29s/119s/100s/180s 四次全断），pkill soffice 无效，重建 xlsx 后复现。LibreOffice 首次启动 profile 初始化在沙箱里卡死。
**解决方案**: 绕过 recalc.py——`soffice --headless --convert-to 'xlsx:Calc MS Excel 2007 XML' 目标.xlsx`（LibreOffice 加载时自动重算公式并写缓存，等效重算）；python openpyxl data_only 读缓存与手算对照，全对后 cp 覆盖原文件；再 openpyxl 双视图扫描确认 52 公式保留、0 错误值。
**预防措施**: ①沙箱验证带公式 xlsx 优先走 soffice convert 路径，recalc.py 只作备选；②convert 写回会**去掉无空格 sheet 名的引号**（='附注'!$B$2 → =附注!$B$2），跨表公式完整性检测勿用精确前缀匹配（会误报「跨表公式=0」），直接抽查公式单元格内容即可。

## [NOTE-20260816-001] kg_promote 丢失检查不豁免改名——改名批绕一键门直改 canonical
**状态**: 📌 常驻（依据：设计边界＋使用纪律、非缺陷——`Database/行业研究/rules/kg_promote.py` L18 lost 检查按设计不豁免 aliases，改名批走「直改 canonical」范式（如 `mapping/_rename_nazhen_20260924.py` 已按此执行），`--allow-renames` 仅为可选增强、无待修项；复核 2027-02-03） **优先级**: 🟡 中
**触发**: Boss老白批 QA 把 7 个非规范前缀节点（device_×4 / eqpt_×3）改名 equipment_ 后走 kg_promote——被「丢失旧内容=7」拦下：旧 id 只入 aliases 不出现在节点 id 集合，kg_promote 的 `lost = canonical_ids - batch_ids` 检查无 aliases 豁免。
**真相/裁定**: kg_promote 的丢失检查设计目标=防合并丢内容，改名不在其语义内。改名批（id 变更 + 边端点同步 + aliases 留旧）的正确路径 = 单进程直改 canonical + 先 cp 备份 + 同进程复检（悬挂/自环/非法 type/节点 id 重复）+ 写回复校 + wiki regen，不走一键门。
**预防/可选根治**: 若日后改名批频繁，可给 kg_promote 加 `--allow-renames` 参数（lost 检查时对出现在任意节点 aliases 里的旧 id 豁免）；当前按直改路径走，不改门。

**追记（2026-11-05 · 帕米尔 25 篇批 · 同根）**: 批内新节点被合并或改名时，丢失检查同样拦下，因为第一次 promote 后这些 id 已进 canonical。本批没有直改：先把 canonical 回到入库前版本（校验 sha 后），再让修复后的候选件走完整 `kg_promote`，所有新节点都过第 12–18 项。仅适用于入库后到提交前这个窗口，且期间不能有别的写入；已有并行写入时不可用。

## [NOTE-20260816-002] 转录语料断言准确率仅 61%——四类高发错误谱系（普查实证）
**状态**: ✅ 已固化闭环（2026-08-20 复盘回写 · 117 处订正落图 + CLAUDE.md「转录语料断言核查」节固化在盘 · 原状态词「已固化流程」不在 conch 计数闭集被误计为积压）**优先级**: 🟡 中
**触发**: Boss老白 131 篇视频转录（972 新节点）全量普查：459 条断言 ✓280（61%）✗65 △114。结构校验（悬挂/自环/type/重复）全部查不出这些——语义层污染。
**四类错误谱系**（按频率）:
1. **谐音名转写**（ASR 专有名词系统性弱项）：沛顿/睿力/王宁国/芯源微/盛美/是德/橙科微/哈默纳科/博睿康/北脑一号/鸿擎/星科/富临/舛冈富士雄——30+ 条，占 ✗ 近半
2. **机构张冠李戴**：HBF 联盟「美光」实为闪迪；ATI→ADI；豫资→豫信电科；SpaceX 卫星→Starcloud；ETS→BEST；GLM 取证方 OpenAI→Hugging Face
3. **方向反转**（最危险）：USPTO「驳回长存挑战」被写成「获正面回复」；JX 金属扩产 7-10 倍被写成「仅 20%」；「已发射 100 颗」实为 1 颗演示星；高盛看多被写成担心毛利见顶（庆桂铉观点张冠李戴）
4. **数字偏差**：美光涨幅 20%→60%/85%；133Tb/s→TB/s；16GB→Gb；份额 70%→55-58%；灵巧手成本占比 50%→15-25%；钽电容 200G→μF 级
**预防**: 已固化进 CLAUDE.md「转录语料断言核查」节——extract 后、promote 前对断言性节点核查（普查：分 8 组 subagent 并行；抽样：8-10 条可覆盖全部四类模式）。参数型数据（带宽/容量/时间表）准确率高，断言型表述错误率高——抽样时优先挑断言句。
**审计留痕**: 117 处订正落图（properties.verify_fix_20260816）；报告 raw/核实/2026-08-16-Boss老白普查核查报告.md；订正清单 outputs/bb_verify/fix_X.json + fix_D.json。

**分层归因（2026-08-16 回源比对实证 · Doctor 认可）**: 三层各有系统性贡献——① **ASR 层 ~35-40%**：专有名词谐音错字（9+ 个全命中转录原文）+ 英文缩写（RRAM→RDM、HBC→HPC、Tb/TB），特征=词表外词系统性同音错；② **语料层 ~30-35%**：转录忠实但主播口播即错——USPTO 方向反转、Starcloud「大约一百」（实 1 颗）、JX「只扩 20%」（官方 7-10 倍）、钽电容「两百G」，特征=方向反转+独家数字与官宣矛盾；③ **LLM 层 ~20-25%**：转录正确被 LLM 改错——闪迪→美光（刻板印象替换）、RDM→RDRAM（熟悉化修正，ASR+LLM 复合放大）、SK 份额 70%（源文无此表述，泛化知识混入）。**治理三路**：ASR 靠专有名词热词表；LLM 靠「忠实优先、禁知识补全」prompt 约束；**语料层的错修不掉，只能靠独立核查层兜底**（「promote 前断言核查」流程存在的根本理由）。

**追记 2026-08-22（德科立「谷歌300台」案例 · 同族新变体：调研测算语境→「已交付」事实）**：帕米尔 2026-06-24 硅光波导 OCS 调研 L59「德科立主攻硅光波导OCS，32端口产品**已交付谷歌300台**」被 research-帕米尔 2026-06-28 按事实入库（`metric_DekeliOCS32PortOrders2026` props google=300/delivered=300 + `company_Dekeli` desc），并与图内 `event_OCSVolumeOrder`（2026-06-09·「谷歌10台样品+英伟达10台」口径）**图内互斥**。Doctor 专项核查三步：① **时间窗比对**——官方 2026-04-03 异动公告（「样品交付与客户验证阶段·尚未取得批量订单」）与 2026-08-21 投资者关系记录（「尚未直接向谷歌供货·通过合作伙伴推进验证及未来小批量供应·2027 年内才可能有部分收入」）两次澄清均与「已交付300台」冲突，官方最新口径晚于纪要两个月仍持否认立场，**非时序窗口、属正面冲突**；② **原文追溯**——raw 原文确有此句、非入库转译变形，但位于「谷歌2026年采购量测算」段落（与 Lumentum 4000台/Coherent 1400台并列的**分配测算语境**），且该段测算与谷歌特邀报告口径（约1.5万台总量·自研系9000-12000台·外购约3000台）整体对不上；③ **交叉信源**——全部外部信源仅见「谷歌10台样机」（雪球/韭研公社多帖），300台无任何独立印证。**判定**：300台＝单一调研纪要的测算语境数字，与官方公告正面冲突，图谱侧应标存疑待修（修复方案待 Doctor 裁：A 修正为10台样品口径 / B 保留原文并标注调研口径未证实 / C 该篇纪要整体降级）。**当前状态**：🔄 图谱节点未动（被审资产只读），本追记为治理留痕。**变体要点（2026-08-22 Doctor 纠错订正）**：原文即「已交付」陈述句、入库忠实无变形——**错在语料层，不是入库层**：纪要撰写者把「测算/分配语境」写成「已发生事实」陈述（本条第②层「语料层的错修不掉」的新案例：非主播口播错，系纪要原文错）。入库层无从识别（原文无时态标记可辨），唯一可拦防线＝断言级数字与法定披露交叉核查（本次靠官方两次公告对撞发现）。原「信源定级缺『语境时态』校验维度」表述收回——语境在原文中不可辨识，该建议不可落地。

## [ERR-20260820-001] 光纤场 2 条边非标准格式直写 canonical——缺 id 阻塞后续一切 merge
**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-08-21 Doctor 裁「补字段随本 patch 一起入」→ `fix_dirty_edges_20260820.py` 已执行：备份 `bak_pre_fixdirty_20260821_001249` · 复检缺 id=0/id 重复=0/悬挂=0 · 随 commit `1a0fff4` 一并提交。**预防门禁已实装（2026-08-21 当场闭环）**：`kg_merge_safe.check_edge_schema` 第 14 项（merge 前 fail-fast）+ `rules/kg_promote.py` 第 14 项同款 + 单测 4/4（test_kg_merge_guards.py 追加·沙箱内联等效执行）+ 事故备份负测精确复现 2 条 + CLAUDE.md 质检表 14 项同步。整体 ✅ 待独立验收，实施者不自签 · 2026-09-14 复盘：canonical 边完整性复检 6893 边缺id=0/重复=0/悬挂=0 ✓ · ✅ 已落签）
**优先级**: 🟡 中（阻塞面=全库后续 merge/promote）
**触发**: 2026-08-21 机构调研日记入库场：`kg_merge_safe.py --dry-run mapping/_v3_20260820_机构调研日记视频_manual.json` 报 `KeyError: 'id'`（kg_merge.py L149 `edge_index = {e["id"]: ...}` 构建时炸）——canonical 有 2 条边缺 id 字段。
**硬证据/最小复现**: `g['edges']` 扫描缺 id 边 = 2 条，均 created_by=research-CC、created_at=2026-08-20、source_file=「2026-08-20-光纤产业信号型号辨析札记.md」：① `concept_FiberProductLinePriceDivergence -constrains-> concept_FiberPricingUpside`；② `concept_HengtongNewPreformCapacity2027E -constrains-> concept_FiberPricingUpside`。字段用非标准 `desc`（非 description）+ `source_file`，缺 id/direction/weight/evidence/updated_at/data_sources。最小复现 = 任跑一次 kg_merge_safe --dry-run 即炸。
**根因**: 08-20 光纤札记场写 canonical 未走 kg_merge_safe 标准链路（无对应 `mapping/_v3_20260820_光纤*` patch 文件；backups 有 `bak_pre_promote_20260820_060826` 说明有 promote 动作；brain/logs 无该场日志——写入与留痕均缺失）。结构校验（悬挂/自环/type/重复）不查 id 存在性，脏边静默通过。
**影响面**: 阻塞后续一切 kg_merge/kg_promote（edge_index 按 id 构建）；按 08-20 概览 4977/5554 vs 实测 4978/5556 对账，光纤场贡献 +1 节点/+2 边（概念节点正常、仅边脏）。
**建议修法**: ① 2 条边补标准字段（id 按 `rel_source_type_target` 规则 · desc→description · 补 direction/weight/evidence/updated_at/data_sources，内容不动），随下一 patch 一起 promote；② 或该场重新走标准 patch 链路重建 2 边。①②均待 Doctor 裁（改别场产物+canonical 数据）。
**预防门禁**: kg_merge_safe/kg_promote 增「边 id 存在性 + 必填字段断言」（第 10 项之后）；直改 canonical 必须先过 merge_safe 校验；场次结束不留痕（无日志无 patch）应触发哨兵。**⇒ 2026-08-21 已落地（当场闭环）**：`kg_merge_safe.check_edge_schema`（L145 · merge 前 fail-fast）+ `kg_promote.py` 第 14 项同款 + CLAUDE.md 质检清单 14 项同步（commit `cb46d6948d`）。**未落地（仍开）**：「无日志无 patch 哨兵」未实装；第 14 项负向单测仅沙箱内联等效执行——tests/ 无持久化用例，待持久化（证据可重放门）。
**来源**: 2026-08-21 机构调研日记入库场 dry-run 阻塞（KeyError + 2 边 dump 硬证据）


## [ERR-20260823-001] 光迅双节点 + 「HiSilicon Optical」编造别名错并
**状态**: ✅ 已验收（2026-08-23 Doctor 裁方案 A「并入 Accelink」→ 手术脚本 `surgery_merge_guangxun_20260823.py` 已执行：删 `company_Guangxun` · 4 边迁入 `company_AccelinkTechnologies`（id 同步改）· 别名合并剔除「HiSilicon Optical」· desc 增量 + 帕米尔两条信源迁入 · 备份 `bak_surgery_guangxun_20260823_010203` · QA 全绿 · wiki 旧卡 `_DEPRECATED_guangxun_20260823.md` 改名。**✅ 2026-08-26 Doctor 终签**：四批打包独立验收（Doctor 裁「四批打包+独立 agent 复核」）——机器层十项九过 · 墓碑缺失异议 → Doctor 裁「补墓碑再销账」→ `mapping/_tombstones/2026-08-23_guangxun_merge.json` 已补〔dropped_node 提取自术前备份 · 4 边 id_map 留档〕· 判断层三问全部认可 · CC 代记留痕）
**优先级**: 🟡 中（检索/问答歧义 + 华为链「光迅」归属一度存疑）
**触发**: 2026-08-23 华为 OCS 链入库场：挂「光迅独家光交换模块」边前核 canonical，发现同公司双节点——`company_Guangxun`（2025-10-30 建 · aliases 含「HiSilicon Optical」）与 `company_AccelinkTechnologies`（2026-08-16 建）并存。
**硬证据/最小复现**: 实读两节点 aliases/desc/created 字段（上文摘录在案）；`grep -r "HiSilicon Optical" raw/` 全树零命中——唯一命中为我方 08-23 札记，即该别名无原文出处（疑 LLM 入库编造或错并）；海思光电子（HiSilicon Optoelectronics，华为海思旗下）≠ 光迅科技（Accelink，中国信科旗下），canonical 无海思光电子独立节点。
**根因**: 2025-10 帕米尔 OCS 解读篇入库时 LLM 把华为链另一实体名混入光迅 aliases；同公司双节点因两批（2025-10 帕米尔 / 2026-08 Boss老白）各自建节点、无「同名实体查重」门禁而未撞见。
**影响面**: 同实体信息分裂两处（Guangxun desc 薄 vs Accelink desc 富）；华为链「光迅」边归属悬而未决直至本场核实；下游 wiki/问答按 id 检索会漏一侧。
**建议修法**: 已按 Doctor 裁方案 A 执行（见状态行）。备选未用：方案 B 并入 Guangxun（id 非官方英文名·desc 薄）；方案 C 仅剔别名不合并（分裂状态残留）。
**预防门禁**: ① 入库 QA 增「同名实体检测」：company 节点按 name/别名交叉比对，同实体内外文名变体（Accelink/ACCELINK/光迅）归一；② aliases 元素须与节点实体同指（「X Optical」类公司名混入别家公司 aliases 即报）——现有 QA 无此项；③ 与 FIX-20260625-001（张冠李戴·误记归属）族域相近（实体错配）但形态不同（编造别名 vs 误记归属）——若实体错配族第三次出现，按合同升格通用教训（升格由 Doctor 裁，本条不自升）。
**来源**: 2026-08-23 本会话（华为 OCS 链入库 → 光迅边归属核实 → Doctor 令修正 → 方案 A 执行）
**追记 2026-09-01（同根复发 · 第 2 次 · 帕米尔 9 篇批）**: 同族再发 3 例——LLM 新建重复公司 `company_Jingzhida`（精智达 vs 存量 `company_JingZhiDa`）/`company_WeiceTechnology`（伟测 vs 存量 `company_Microtest`）/`company_LuxsharePrecision`（立讯 vs 存量 `company_Luxshare`）。**形态差异**：非编造别名，而是 node_reference 主题过滤窗口（120/5195）漏掉既有公司 → LLM 当新实体建节点。批内 QA 已并（边重指 11 · desc/props/aliases 并集 · dup 删除 · 备份 `.bak_ccfix_20260901` · 脚本 `outputs/cc_qa_fix_20260901.py`）→ promote 落盘 5298/5919 · 读盘核验 keeper 度 2/20/11 · 重复零残留。**预防门禁强化建议**：批内 QA「同名实体检测」此前仅靠 CC 手工（本次 3 例即手工逮到）——候选=固化进 QA 脚本（新 company 节点 name/aliases ∩ 存量 name/aliases 非空即报），与 ERR-20260602-001「aliases∩存量非空即判撞存量」门禁候选合并推进。**应升格通用教训**：实体错配族第三次出现（06-25 张冠李戴 / 08-23 编造别名 / 09-01 重复建节点）——按合同登记「应升格通用教训」（升格由 Doctor 裁，本条不自升）。
**追记 2026-09-01 深夜（同根复发 · 第 4 例 · 存量产品双节点 · 51.2T 问答场实读逮到）**: `product_Centec51dot2T`（2026-07-16 建 · 帕米尔 07-16 源 · 三星流片·双25.6T拼合·阿里 Q3/Q4 测试·2027Q1 应用）与 `product_Shengke51p2TSwitchChip`（2026-08-07 建 · 西部证券 08-07 源 · 2026-06 tapeout·双25.6T拼合·阿里 Q3/Q4 测试·2027Q1E 商用）为**同一产品（盛科 51.2T 双拼合方案）双节点**——硬证据：architecture 字段同为「双25.6T拼合」+ 测试/商用时间线三处一致 + desc 指同一实体。两批不同来源（帕米尔/西部证券）各自建节点未撞。**形态**：与批内 3 例同族（LLM 未查重新建），但发生在存量（07-16/08-07 两批），跨度 22 天未被任何 QA 发现。**处置**：本追记登记（预授权治理留痕）；合并手术归 Doctor 令（沿 08-28 C 档手术范式：度高者主·desc 并入·旧 id 入 aliases·边重指·墓碑）。**⇒ 2026-09-01 深夜整合手术已执行（Doctor 令）**：`product_Centec51dot2T` 并入 `product_Shengke51p2TSwitchChip`（边重指 6·三元组冲突 0·desc 合并 382 字含「双 25.6T 拼合 ≠ TH5 Ultra 原生 scale-up 单芯片」disambiguation + 回片时间线双口径注记·墓碑 `_tombstones/2026-09-01_centec51dot2t_merge.json`·备份+手术记录在盘·复检全绿 5297/5920）· 状态：🔄 已修待验（实施者不自标 ✅）。**关联**：两节点 desc 的口径差异（三星流片 vs 2026-06 tapeout；PFC 流控 vs OSA 生态定位）也是「拼合方案 vs 原生 scale-up 单芯片」概念混淆的图内表现——合并 desc 已写清 disambiguation。
**追记 2026-09-05（同根复发 · 第 5/6 例 · 六篇批）**: LLM 新建重复公司 2 例——`company_XiamenJinlu`（厦门金鹭 vs 存量 `company_XiamenGoldenEgret`）/`company_DingtaiGaoke`（鼎泰高科 vs 存量 `company_Dingtai`）。批内 QA 已并（各 1 边重指 · DingtaiGaoke 产能/结构 props 迁入 keeper · dup 删除 · 同批未 promote 无需墓碑）。另 `company_ZhongwuGaoxin`（中钨高新·株硬/金洲打包建节点）归正为株硬主体：金洲产能 props+50 倍供给边迁至存量 `company_JinzhouPrecision`，补 part_of 边（金洲精工→中钨高新）。修复脚本 `outputs/cc_qa_fix_20260905.py` · promote 落盘 5375/5996 · 复检全绿。**预防门禁**：批内 QA「新 company 节点 name/aliases ∩ 存量 name/aliases 非空即报」仍靠 CC 手工（09-01 已登记候选·本次再实证）——固化进 QA 脚本待 Doctor 批（与 ERR-20260602-001 候选合并推进）。**来源**：2026-09-05 帕米尔六篇批入库 QA 场。

**追记 2026-09-09（同根复发 · 第 7 例 · Boss老白 16 条转写批）**: LLM 新建重复公司 `company_HuafengTestControl`（华峰测控 vs 存量 `company_HuaFeng`——同 name「华峰测控」逐字一致、aliases 含「华峰测控」变体，仍被当新实体建节点）。**硬证据**：两节点 name 完全相同、desc 均为华峰测控业务（SOC 测试机 8600 系列 vs 模拟光/CPO 测试布局——实为同一公司两个业务面）。形态与 09-01 批 3 例同型：extract 的 node_reference 主题过滤窗口漏掉存量公司 → LLM 当新实体建。**处置**：合并手术 `outputs/cc_qa_merge_huafeng_20260909.py`——desc 增量并入（CPO 测试布局句入 keeper）· aliases 补「Huafeng Test Control」· 1 边重指（competes_with Advantest → company_HuaFeng）· 墓碑 `_tombstones/2026-09-09_huafeng_merge.json` · 备份 bak_cc_huafeng_merge_20260909 → **5537/6151 → 5536/6151**（-1 节点 · 边守恒 · 复检全绿）。**第 7 例 · 预防门禁候选已 3 连**（同名实体检测固化进 QA 脚本）——按合同应升格，归 Doctor 裁。**来源**：2026-09-09 Boss老白 16 条转录批 QA 场。

**追记 2026-09-11（同根复发 · 第 8 例 · 帕米尔 5 篇批 · 单批 6 组新高）**: LLM 新建重复公司 **6 组**——`company_ThreeCircle`（潮州三环 vs 存量 `company_Sanhuanjituan`）/`company_XinqinWeizhuang`（芯碁微装 vs `company_Xinjimi`）/`company_HuazhengNewMaterial`（华正新材 vs `company_Huazheng`）/`company_NYFS`（纽菲斯 vs `company_Newforce`）/`company_ShengyiTechnology`（生益科技 vs `company_Shengyikeji` · **0 边空壳**）/`company_JinanJingzheng`（济南晶正 vs `company_JinanJingzhengElectronics`）。批内 QA 已并（`outputs/cc_qa_fix_20260911.py`——边重指 13 · 重指后 2 组同三元组 dup 删新留旧（晶正→TFLNWafer、纽菲斯→国产ABF膜替代·沿「留先入者」判例 desc 并入 properties）· desc/props/aliases 并集 · 墓碑 `_tombstones/2026-09-11_5pian_merge.json`）→ 5582/6212 · promote 待 Doctor · 复检全绿。**第 8 例 · 预防门禁候选已 4 连**（同名实体检测固化进 QA 脚本，与 ERR-20260602-001 候选合并推进）——按合同应升格，归 Doctor 裁。**来源**：2026-09-11 帕米尔 5 篇批入库 QA 场。

**追记 2026-09-12（同根复发 · 第 9 例 · 存量双节点 · Doctor 批「同意」合并手术）**: `company_Lanqi`（澜起科技·度1·desc 薄「国信证券推荐」·估值 props 5 键：net_profit_2026e 28.84 亿/pe_2026e 54/market_cap_2026apr 1555 亿）与 `company_MontageTechnology`（澜起科技·度5·desc 富 DDR RCD 龙头）为同一公司双节点——两批不同来源各自建节点未撞（形态同 09-01 第 4 例存量双节点）。**处置**：合并手术 `outputs/surgery_lanqi_merge_20260912.py`（Doctor 批）——度高者主 · props 5 键迁入（冲突 0）· aliases 并入「688008.SH」+旧 id · desc 增量句并入 · 1 边重指（concept_AnalogChipCycleUpturn2026 → survivor · 边 id 留旧）· 墓碑 `_tombstones/2026-09-12_lanqi_merge.json` · 备份 `bak_surgery_lanqi_20260912_203905` · 手术记录 `_v3_20260912_澜起双节点合并_手术记录.json` → **5584/6220 → 5583/6220** · QA 全闸绿（悬挂0/自环0/非法type0/同三元组0/双id重复0/双空0）+ 独立读盘复验（survivor 度 6·props 13 键·aliases 8）· 状态 🔄 已修待验（实施者不自标 ✅）。**第 9 例 · 预防门禁候选已 5 连**（同名实体检测固化进 QA 脚本）——按合同应升格，归 Doctor 裁。**来源**：2026-09-12 resume 场（四件批执行）。

**追记 2026-09-12 深夜（第 9 例处置同日 · Doctor 问答板批「固化进 QA」）**：预防门禁第 16 项实装——`rules/kg_promote.py` 增「同名实体检测」闸：新 company 节点 name/aliases ∩ 存量 name/aliases（大小写/空白归一·精确整串匹配）非空即拦，批内新节点互撞同拦；只查 company 类（product/概念类跨公司通用名多、误报风险高，不纳入）；存量豁免（与第 12/13 项同口径）。持久化负向测试 `rules/test_kg_promote_gate16.py` **8/8 PASS**（撞存量 name / 撞存量 aliases 归一 / 批内互撞 / 唯一名过闸并在临时沙箱 canonical promote 成功 · 全程断言真实 canonical SHA 不变）。状态 🔄 已修待验（实施者不自标 ✅）· 独立验收归未参与实施的 subagent/Doctor。**注**：实体错配族「应升格通用教训」已 3 次登记，升格仍归 Doctor 裁。

**追记 2026-09-18（独立验收 · subagent 实跑实读）**：未参与实施的独立验收员出具 **PASS**——代码实读（函数+两调用点）/单测 5/5 实跑/mutation 负向验证（桩死检测器→回归测试立即炸·fail-fast 成立）/canonical+批前备份双 base 全量回放 3/3 命中+0 误报/py_compile exit 0/治理留痕核对无夸大。轻微发现 4 条（装饰性 docstring 已修/字面歧义注记/_nrm 冗余字符无害/变异测试顺序巧合 fail-fast）均不构成 FAIL。✅ 已落签（2026-09-18 · 独立验收 PASS · 代签者=独立验收 subagent · authority=Doctor 明示『不需要我核了吧』）

**追记 2026-09-18（同根复发 · 第 10 例批次 · 帕米尔 7 篇批 · 3 例）**: LLM 新建重复公司 3 例——`company_AisenSemiconductor`/`company_SJMicroelectronics`（盛合晶微）/`company_TongfuMicroelectronics`（通富微电）。**漏拦根因**：本批 promote 用自写硬闸断言块（超集/悬挂/自环/三元组）**未走 `rules/kg_promote.py` 一键门**，第 16 项同名实体检测闸被绕过——撞名在 batch 日志零报警、靠 QA 人工撞见。**根修已实装（Doctor 2026-09-18 批「同意根修」）**：① `kg_ingest.py` 增管道内确定性撞名闸 `check_new_node_collisions`（新节点 name/aliases 归一与**全量**存量精确匹配·batch 当场红字逐条+末行汇总计数——比第 16 项 promote 闸更早反馈）；② 持久化负向测试 `tests/test_kg_ingest_collision.py` **5/5 PASS**（本批 3 例回归金丝雀 3/3 命中·真新公司 0 误报·裸别名不误报·归一化命中·自身豁免）+ canonical 全量回放 3/3 命中/0 误报；③ **promote 纪律修正**：batch promote 必走 `rules/kg_promote.py` 一键门（第 12-16 项全查），自写断言块不得绕过。本批 3 例已 QA 合并（墓碑 `_tombstones/2026-09-18_7pian_company_merges.json`）→ 6401/7031 干净落盘。状态 ✅（2026-09-18 独立验收 PASS · subagent 代签 · authority=Doctor 明示免核）**第 10 例批次 · 应升格通用教训已多次登记**——升格仍归 Doctor 裁。

**追记 2026-09-24（同根复发 · 第 11 例 · **形态升级：伪实体名 + 归属/因果双错** · 存量节点）**: `company_Guangku`（光库科技）的 desc 与 props 记「收购**铌奥普**切入OCS整机代工」——**「铌奥普」全语料零命中**（`grep -rl 铌奥普 raw/` 排除我方札记 = **0 件**），真名为「**铌奥光电**」，且图内**另有独立节点** `company_NiaoOptoelectronics`（独立第三方，深度服务中际旭创/海思）。**三重错**：① 伪实体名；② 把独立第三方说成被光库收购；③ 因果错配——帕米尔 2026-09-10 原文写的是「**光库科技通过收购 Lumentum 薄膜铌酸锂芯片业务板块，顺利切入相干光市场**」，而光库获得 **OCS 整机代工**能力的真实路径是 **2025 年收购武汉捷普**（捷普科技（武汉）有限公司 · P0 公告 2025-040/048/060）。
**扩散面（实测）**：`mapping/` **23 件**（canonical + `行业知识图谱_v3_20260924_QAfinal.json` + 19 个 backups + 墓碑 1 件）；派生层 `wiki/guangku.md` **2 行**；最早可见于 **2026-09-13** 批产物——即该错**已存在 11 天、跨 4 个批次未被发现**。
**发现路径（本条的警示价值所在）**：Doctor 令「核实1」本为核武汉捷普体系归属，**独立复验员在核不相干事项时顺带查出**。说明现有 QA 层对「节点 desc/props 内嵌实体名真伪」**无任何校验**——desc 缩减（第 11 项）只看长度、整段替换检测（09-05 加）只看互含，都不查实体名是否存在。
**处置**：patch `_v3_20260924_武汉捷普归属补录_manual.json` 订正 desc + props（含 `_meta.correction_20260924` 留痕：记录被修正的错误原文，供审计）——随该 patch 经 `kg_merge_safe` promote。
**预防门禁候选**：① QA 增「**节点 desc/props 内嵌实体名断言**」——把 desc/props 里出现的所有 `company_*` 型 token 与疑似实体名，与全图节点 id/name/aliases 及 `raw/` 语料做存在性核，**语料零命中的实体名即报**；② 与「预防门禁第 16 项（同名实体检测）」互为**反向**：第 16 项只见「新节点撞存量」，不见「存量 desc 提到不存在的实体」。两项应成对。
**状态**：✅ 已验收（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：company_Guangku desc 已改「武汉捷普/铌奥光电」口径·canonical「铌奥普」仅存于顶层 `_correction_20260924` 留痕·patch `mapping/_v3_20260924_武汉捷普归属补录_manual.json` 在盘）。**第 11 例 · 应升格通用教训**——已于 2026-09-26 Doctor 裁升格 → [[通用教训]] `G-X198`。
**来源**：2026-09-24 场（Doctor 令「核实1」→ 独立复验 PASS_WITH_LIMITS 查出 → 札记 `raw/核实/2026-09-24-武汉捷普归属核实札记.md` §五）

**追记 2026-09-26（同根复发 · 第 12 例 · **新形态：存量 × 存量同名 · 第 16 项结构性盲区**）**:
**硬证据（脚本实跑）**：对 canonical 全量 company 节点做 name/aliases 归一交叉扫描，**跨节点同名 72 组**。
**盲区机制（本条的核心）**：`rules/kg_promote.py` 第 16 项同名实体检测（2026-09-12 固化）的循环是
`for _n in _new:`——**只遍历本批新增节点**，存量与存量之间的撞名**结构上不在扫描面内**。
与 09-24 第 11 例登记的「第 16 项只见新节点撞存量、不见存量 desc 提到不存在的实体」互为**第三向盲区**：
「存量 × 存量」这一格无人看。`kg_ingest.check_new_node_collisions`（09-18 加）同为「新节点 vs 全量」，不覆盖。
**本场具体案例（发现路径：做「长芯博创 desc 补强」时撞见）**：
① **同一法人三节点**——`company_ChangXinBoChuang`（name 长芯博创 · 1 边 · 05-16 建）、
`company_Changxincheng`（name 长芯盛 · **aliases 含「长芯博创」** · 2 边 · 08-25 建）、
`company_BochuangTech`（name「长芯博创（长芯博创科技股份有限公司）」· **stock_code 300548.SZ** · **0 边空壳** · 09-13 建 RES）；
② 其中「长芯博创」同时是 A 节点的 name 与 B 节点的 alias，而 B 的 name「长芯盛」按 09-25 核源实为 **A 的 60.45% 控股子公司**——
**别名与节点实体不同指**（正对 ERR-20260823-001 ②「aliases 元素须与节点实体同指」）。
**⚠ 不要把 72 当 72 个错**：粗扫结果**混合**——里面既有真错（长芯博创/长芯盛 · 曙光 `company_Dawning`/`company_Sugon` · 中芯国际 `company_SMIC`/`company_NanjingSMIC`），
也有**设计内的业务线子节点**（`company_AppliedMaterials` 与 `_HBM`/`_IonImplanter` · `company_LamResearch` 与 `_HBM_TSV` 等）
与**历史并购别名**（`company_Coherent`/`company_Finisar`）。**分类未做**，须专项批逐组裁。
**⚠ 且 72 这一档是有口径的（独立复验方实测）**：`A_raw`（原样匹配）/`B_strip`/`C_nopunct`/`D_lower_nopunct` **四档同为 72**，
`E_suffix_strip`→**75**、`F_noparen`→**79**。⇒ **`company_BochuangTech`（name 带括号后缀）不落在 72 里，只有去括号归一才落进来**——
专项批按 72 名单点会**漏掉它**，而它恰恰是那一组里唯一带 `stock_code: 300548.SZ` 的（即最可能是「同一上市主体」的正主）。
**建议同批带 `stock_code` 维度**：全图 stock_code 撞车仅 2 组（`1802.TW` Taibo/TaiwanGlass · `688825.SH` CXMT/CXMT_Storage），
两组同时在 72 名单内——可作「真重复节点」的正向标尺。
**处置**：**未修**——本场授权范围仅「HBM4 口径标注 + 长芯博创 desc 补强」，合并/去别名属存量资产结构性改动，越授权边界；
`company_ChangXinBoChuang` 的 desc 补强亦**因此暂缓**（三节点并存时往任一个写富 desc 会加重分裂）。**归 Doctor 裁**。
**预防门禁候选**：第 16 项增加「**存量回扫模式**」（`--scan-existing`：跳过 `_new` 过滤，全量 name/aliases 交叉扫），
**输出必须分档**（真错 / 子节点拆分白名单 / 并购别名白名单）——直接照 72 组全判会制造 72 个假阳性。
**状态**：✅ 已验收（2026-09-26 当日多批处置全量执行·多轮未参与实施的审核者独立落签 PASS_WITH_LIMITS · 残余仅 Coherent/Finisar 并购别名有意共享保留）。**⚠ 2026-09-26 订正**：本行原写「已登记未修」——**字面已陈旧**：第 12 例点名的**长芯博创簇已合并**、且同日另处置**高置信三组**（台玻/沃尔德/胜宏），**同类违例只减不增**（承落签审核者独立复算）；**余 45 簇待裁**，故当时判 ⚠️ 而非 ✅。**第 12 例 · 应升格通用教训已 4 次登记**——**2026-09-26 Doctor 已裁「升格」→ 见 [[通用教训]] `G-X198`**。（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：canonical 实读——第 12 例被并 id 全零残留〔BochuangTech/TaiwanGlass/Worldia/MuxiCo/NanjingSMIC/FirstRareMaterials/GuangdongFirstRare/XiaSi/XiamenXiazhi〕·幸存方 stock_code/region 在盘·6 张 orphan wiki 卡已 `_DEPRECATED_20260926`）
**来源**：2026-09-26 场（渊图两条 promote 执行中撞见 · 脚本 `outputs/` 内联粗扫 · 扫描时点 canonical sha `6983ea52…`＝**改前**态；对应 TODО 已发布的 72 组数字）
**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：独立复现「手术变更面受控 ＋ 墓碑整节点在场」两项 —— ① 变更面：`backups/行业知识图谱_完整数据库.json.bak_surgery_changxinbochuang_20260926_042626` ↔ canonical 逐节点/逐边 dict diff ＝ **删 1 节点**（`company_BochuangTech`）· **改 2 节点**（`company_ChangXinBoChuang` ＋ `company_Changxincheng`）· **增 1 边**（`rel_company_Changxincheng_company_ChangXinBoChuang` · `part_of`），**删边 0 ／ 改边 0**，其余 6481 节点与 7109 边**逐 dict 全等**（6484/7109 → 6483/7110，`metadata` 两计数与数组实测一致）；`stock_code 300548.SZ` 确已迁至主节点，长芯盛 `aliases` 去「长芯博创」后为 `["长芯盛"]`。② 墓碑：`mapping/_tombstones/2026-09-26_changxinbochuang_merge.json` 的 `deleted_node_full` 与术前备份该节点 **16 字段逐字段 dict 全等**（含 `source_span`/`_code_correction_20260924`），**可单独复原**。③ 附带：收尾 followup 只挪 `metadata.total_nodes/total_edges` 两计数，节点与边数组逐字节无差；`rules/check_desc_shrink.py <该术前备份> <canonical>` **exit=0**（desc 缩减 0 处）。

**追记 2026-09-26 晚（本条三项更新 · 承同日三方复验）**:
**① 计数口径订正（76 组 → 真实簇数）**：粗扫命中的 **72 是「token 命中数」不是「重复簇数」**——同一对节点会因多个 token 反复出现（如 `dawning`/`sugon`/`中科曙光`/`曙光` 指的是**同一对**）。按连通分量合并后 **真实重复簇 = 46 簇 / 覆盖 103 个 company 节点**。另：该档有归一化口径依赖（`A_raw`＝`B_strip`＝`C_nopunct`＝`D_lower_nopunct` 同为 72；`E_suffix_strip`→75、`F_noparen`→79）。**分类清单已落** `raw/核实/2026-09-26-存量同名实体分类清单.md`（四类：真错 21 / 子节点·母子 12 / 假簇 8 / 伪 token 2 ＋ 混合 3），**只分类未动手**，待 Doctor 裁。
**② 「处置：未修」已成旧文**：本条第 12 例点名的那一簇（**长芯博创**）**已于同日执行合并手术**——主节点 `company_ChangXinBoChuang` 并入 0 边空壳 `company_BochuangTech`（含 `stock_code 300548.SZ`）· 长芯盛 `company_Changxincheng` 移除错挂别名「长芯博创」· 新增 `part_of` 边。脚本 `outputs/surgery_changxinbochuang_merge_20260926.py` · 术前备份 `backups/行业知识图谱_完整数据库.json.bak_surgery_changxinbochuang_20260926_042626` · **墓碑 `mapping/_tombstones/2026-09-26_changxinbochuang_merge.json`**（含整节点原文，可单独复原）· 收尾补正 `outputs/cc_fix_changxinbochuang_followups_20260926.py`（metadata 计数 ＋ 印章 ＋ 墓碑落点）。**6484/7109 → 6483/7110**。**⚠ 同日共三轮独立复验**（① HBM4 批次 ② 三项修复复验 ③ 手术＋门禁接线复验），**三轮均判 PASS_WITH_LIMITS、无 FAIL**；三轮所逮问题已全部当轮修复。**✅ 落签按分轨：事务性／事实性的由未参与实施的 subagent 代签；方向性的问 Doctor。**
**③ 别名卫生侧证（复验方实测）**：「alias 元素等于另一节点 name」型违例 **60 → 59**，差集**恰好**为本簇 ⇒ 手术目标达成、零副作用；**存量仍余 59 处**，属本盲区未清部分。**【口径补注 2026-09-26 · 承落签审核者】**本行原**未声明数位口径**——该数**只有把「alias 含中文」作附加条件才成立**（6484 时 60 / 6483 时 59 / 6481 时 58）；**不限语种**为 69→68→67，**去重 (holder,alias)** 为 47…49 档、**company 限定**为 21/20/19。差集结论（只减不增、无新增）在各口径下均成立；但「60」这个数**不可脱离口径引用**——**正是 `G-X197`／本条自身第 ④ 条要防的那种失准**，留此为戒。
**④ 门禁覆盖面的限定（复验方 N4）**：同日补的第 18 项口径闸挂的是**两条声明链**（`kg_merge_safe` / `rules/kg_promote`），**不是全库**——`grep "行业知识图谱_完整数据库"` 命中约 30 个直写/引用 canonical 的脚本（`mapping/fix_*.py`、`mapping/_surgery_*.py`、`outputs/surgery_*.py` 等），**手术类脚本不跑任何 `rules/` QA**。本轮手术未引入 `_caliber_` 违规键故无实害，但「已挂进写盘链」应读作**两条链**。
**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：独立复现「手术变更面受控 ＋ 墓碑整节点在场 ＋ 同类违例只减不增」三项 —— ① 变更面：`backups/行业知识图谱_完整数据库.json.bak_surgery_samename_20260926_044624` ↔ canonical 逐节点／逐边 dict diff ＝ **删 2 节点**（`company_TaiwanGlass` ／ `company_Worldia`）· **改 3 节点**（`company_Taibo` ／ `company_WorldDiamond` ／ `company_VictoryGiant`）· **改 2 边**（两条 `rel_Worldia_supplies_*`：`source` 重指、**边 id 留旧**、其余字段全等）· **增边／删边均 0** · 顶层键与 `report_meta` 无夹带；两被并节点 props **逐键一致**并入（含 G2 `stock_code 688028.SH` 迁至 survivor）、aliases **全 token 覆盖**（判据：出现于 survivor.aliases **或** 等于 survivor.name）、desc 子串并入 ／ data_sources 全在场；G3 胜宏 aliases 去 `Shenghong`，**盛弘 `company_Shenghonggufen` 逐字段未动**；结构不变量（重复 id ／ 悬挂 ／ 自环 ／ 非法 type ／ 同三元组 ／ 边 id 重复）**全 0**；`metadata.total_nodes/total_edges` ＝ **6481/7110 与实测一致**，`_meta_surgery_samename_20260926` 在场且其 backup／tombstone 两路径实存。② 墓碑：`mapping/_tombstones/2026-09-26_same_name_highconf_merges.json` 两被删节点**整节点原文**（对拍术前备份**逐字节等价**，G2 含 `_meta.公司品格典范_2026_05_28`）＋ `edges_retargeted` 2 条 ＋ `alias_removed.before` 七元列表（与术前一致）—— **可单独复原**。③ 只减不增（本审核者自写脚本复算）：「alias 等于另一节点 name」**68 → 67**（差集**恰好**为 `company_Worldia` 1 对，零新增）· 同名 token 组（name＋aliases）**337 → 333**（消失组恰为 `台玻`／`沃尔德`／`688028.sh`／`shenghong`，零新增）· company 限定同名组 **71 → 67**；`rules/check_caliber_conflicts.py` **exit=0** · `rules/bare_alias_check.py` **exit=0** · `rules/check_desc_shrink.py <术前备份> <canonical>` **exit=0（0 处）**。④ 附注（不改本次判据）：被并节点 `company_Worldia._meta`（公司品格典范条目）**未并入 survivor**（survivor 无 `_meta`），而并入的 desc 仍写「（详见 _meta）」⇒ 图内该指针悬空，原文仅存墓碑（可复原）；另本条 ③ 的「60 → 59」与 [[通用教训]] `G-X198` 的「60 处」本审核者**仅在全 CJK 别名口径下复现**（同态 6484／6483 为 60／59；不限 CJK 则 69／68／67），该数位口径未写明。

**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：同名实体三批处置独立核验 **PASS**（P1–P9 逐条成立，边界见末）—— ① **终态与基线**：canonical 实测 **6456 节点 / 7118 边**，`metadata.total_nodes/total_edges` 与两数组实测逐数相等，`last_op=surgery_batch3c_lasttwo_20260926`，五条 `_meta_surgery_*`（batch1／batch2／batch3／batch3b／batch3c）记账全在场；**开工前基线以内容判定**（不采文件名时间戳——`shutil.copy2` 保源 mtime 致错位，实测批1备份 mtime 04:52 而文件名戳 05:43）＝ `backups/…bak_surgery_batch1_20260926_054320` 的 **6481 / 7110**（其 `metadata.last_op=surgery_samename_highconf_20260926`）⇒ 全程 **−25 节点 / +8 边**。② **逐批变更面**（逐节点／逐边 dict diff ＋ 本审核者独立重实现五批算法正向回放，均与实测后态**零差异、边序亦同**）：批1 **删18／改18 节点 · 19 条边原地重指（id 留旧）· 边数不变**；批2 **节点数不变／改20 · +9 条 `part_of`**（C/D 去错挂别名 9 处 · Coherent↔Finisar 只标注）；批3 **删7／改8 · 删1 边**（18 条重指 ＋ `rel_company_CXMT_Storage_concept_CXMTIDMModel` 撞同三元组按判例删新，旧边 `rel_CXMTIDM_Model` 在场）；批3b／批3c **各改3 · 增删各 0**；**零夹带**（顶层键集 · `report_meta` · 节点相对序 · 边序全未动）。③ **字段保全**：批1 的 18 个与批3 的 7 个被并节点**全部顶层键**按去向并入（`properties`／`_meta` 合并路径实跑通过）。**【⚠ 2026-09-26 深夜订正 · 承接手场复验】** 本句「**全部顶层键**」经复算**与实测不符**：09 月墓碑 **33 条**「有 survivor ＋ 整节点」记录中 **7 条有缺口**，且全在 09-26 当日批次——**含批 1 的 4 条**：`company_AOI` 缺 `created_by` · `company_DiscoCorporation`／`company_Risonoko` 缺 `enrichment_source` · `company_SumitomoElectric` 缺 `source_span`；另批 3 的 `company_ShengmeiShanghai` 缺 `enrichment_source` · 高置信组的 `company_Worldia` 缺 `trend` · 先导件的 `company_GuangdongFirstRare` 缺 `source_span` ＋ `enrichment_source`。宜读作「**properties／desc／aliases／data_sources 四路并入，其余顶层键按需、有缺口**」。**⚠ 定性＝文档措辞失准，非数据丢失**——被并节点**整节点原文全在墓碑**（本条早前落签已复验逐字段全等），可逐字复原；**Doctor 2026-09-26 裁「只登记＋订正措辞、不从墓碑追补」**（理由：值未丢、追补要二次动已过评审的生产图、收益是字段完整性非信息完整性）。详见本条末尾「**追记 2026-09-26 深夜**」。；**全库「desc 写『详见 _meta』而 `_meta` 不在」＝ 0 处**（唯一提及者 `company_WorldDiamond` 带 `_meta`——早前 Worldia 悬空指针事故**已修复**）。④ **墓碑**：批1／批3 墓碑内 **25 个被删节点整节点原文与术前备份逐字段全等** ⇒ **节点层可单独复原**。⑤ **剩余簇**：自写连通分量复算 company 域 **恰好 5 簇**——先导系(4) · 厦芝(3) · Coherent/Finisar · 中芯国际 · 信越化学，与预期一致、**无多出簇**。⑥ **停手项**：`company_NanjingSMIC`／`company_ShinEtsuChemical` 与术前**逐字段全等**、`region` 仍「中」、`updated_at` 未动、未进任何 merged 名单（仅在 `stopped_on_prop_conflict`）。⑦ **改名留痕**：5 个改 `name` 节点全带 `_meta.name_before_20260926` 且其值＝实读改前名。⑧ **新工具** `rules/scan_existing_name_collisions.py` **只报不拦三项 exit 0**（无参／`--only A`／`--only D`）· 跑前后 canonical **sha256 不变**（`0dea7fca…`）· **A/B/C/D 四档强制分档且每簇带理由** · 本审核者自造含已知 A 类碰撞的临时图**实判 A 档**。⑨ **QA 四件真实 exit code 全 0**（`check_caliber_conflicts` · `bare_alias_check` · `check_desc_shrink <批1术前备份> <canonical>`「0 处」· `test_gate18_wiring` 16/16）＋ 自算不变量**全 0**（悬挂／自环／非法 type／同三元组／边 id 重复／节点 id 重复）。**边界（不构成 FAIL · 供后手）**：(a) `edges_retargeted` 仅存**边 id**、批3 那条「撞三元组删」的边其 `description`／`weight`／`evidence` **只存 backups** ⇒「不依赖 backups 复原」在**节点层成立、边层不成立**；(b) 批3b／批3c **未落墓碑文件**（`before` 值记于 canonical 的 `_meta_surgery_batch3b/3c`，仍可复原）；(c) 新工具 A 档「共享 `stock_code`」判据**只对已共享 token 的节点对可达**——同码异名且不共享 token 者**不进候选**（今日全库重复 code 实测 **0 组**，无实害）；(d) **派生层未刷**：6 张 orphan wiki 卡（`changchuan`／`changfeifiber`／`changxinstorage`／`shenmeishanghai`／`cxmt_storage`／`sumitomoelectric`）其 `图谱ID` 指向已删 id，survivor 卡同时在。

**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：三批处置收尾复议三项独立核验（＋ canonical 零触碰）—— ① **F1 成立**：`wiki/worldia.md` 弃用改名——原名已消／新名在场（`shutil.copy2`+`unlink`，**保源 mtime** 故「文件日期」不可作改名时点证据）· **内容逐字节一致**（基线＝本审核者自读 `.git/objects`（pack 解析＋自校 sha1）取 HEAD 提交内 `wiki/worldia.md` blob `b3760d8d…`，实读 sha256 `bfa83bf4…` 两侧相等 **`cmp` 零差异字节**；**局限**：无 `.bak`，该基线只证「＝最后提交版」——supplement：index 内该条目 stat（size 2516／mtime 09-11 04:26:45Z）与现名文件实测逐项相同 ⇒ 提交后至改名前无中间态）· 幸存 `worlddiamond.md` 在盘 · **重跑悬空扫描：活跃卡悬空 0**（上一轮的 1 已消；把该卡按活跃计重建 ⇒ **复现上轮那 1**，口径吻合）；② **F2 成立**：两条不实解释**已撤**（全文仅于撤回声明内以引文出现并标「不实」；其支撑事实「A 段无 #06／四段 44 簇号零重复／#06#24 不在 A、C 段」本审核者自数复核成立）·「表体互异 44 个簇号恰缺 #17/#35」自数成立 · 基线「6484/7109 · company 913 · sha `266946a6…`」与 `backups/…bak_surgery_changxinbochuang_20260926_042626` 实测**逐数全等** ·「本件写于复分类之前」有表体旁证（#14 长芯博创仍记待处置，而该簇 04:26 已合并；`surgery_batch1` docstring 记板上 A 列 **20** 簇 vs 本件 A 表 **21** 行）·「**42 无独立于实施方的出处**」成立 ·「44/46/42 未闭合」成立（修订记录 `21+12+8+2+3＝46` 与表体 `21/12/9/2＝44` 互斥、且 A 表 21 行不含 #08 而修订记录称 A「实为 21」）；③ **F3 成立**：`norm_code()` 四测——异形后缀同码·零共享 token **落 A 档**（同一合成图在**还原旧逻辑的对照版下 0 簇** ⇒ 盲区确已合上）· 占位符 `-`／`N/A`／`—`／空串**不并簇** · 错码同码对**确会落 A**（假阳性风险已如实标）· 真图 **6 簇 A3／B1／C1／D1**，多出那簇 `company_MetaX`／`company_MuxiCo` 经 name（沐曦／沐曦集成 vs 沐曦股份）＋aliases＋props＋desc（同为国产 GPU 四小龙·CUDA 兼容 6000+ 应用）＋ data_sources ＋ 09-24 代码底稿（`company_MuxiCo: 688802.SH`）核实为**同一上市主体 688802**，非仅凭 code 相等 · 无参／`--only A`／`--only D` 三形态 **exit 0 且 canonical sha256 不变**；④ **F4 成立**：canonical **6456/7118** 与 `metadata` 两计数一致、全程 sha256 `0dea7fca…` **不变**，`check_caliber_conflicts`／`bare_alias_check`／`test_gate18_wiring` **真实 exit 0**（真冲突 0 组／0／16 项全过）。**边界（不构成 FAIL · 供后手）**：(a)「42 只见于…两处」按「本件之外」口径成立（问答板 `outputs/问答板_2026-09-26-0525.html` ＋ `rules/scan_existing_name_collisions.py`，均自产），**计入本件自身则为三处**、宜加限定；(b) 工具 docstring「重复 code **0 组**（零实害）」系归一前**原样口径**，按新语义实测 **1 组**＝本修复命中的那一簇；(c) 印刷标签「token 命中组 N」现把 code 分组一并计入（真图实为 token 组 7＋code 组 1）；(d) 首版节标题「20/10/9/2 簇」**盘上无基线可核 ＝ 未核**（A＝20 有修订记录旁证，B＝10 无旁证）；(e) 新 A 档簇 `MetaX`／`MuxiCo` 系本工具**新暴露、不在 42／46 簇授权面内**，且 props `region` 冲突（「其他」vs「中」）触批1「冲突即停手」判例 ⇒ 处置权仍归 Doctor。

**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：末批三簇（沐曦／信越／中芯）与词表补录独立核验 **PASS_WITH_LIMITS**（P1–P9 逐条成立；边界见末，不构成 FAIL）—— ① **术前态以内容判定**（`copy2` 保源 mtime ⇒ 文件名戳不可作序）：沐曦术前＝`backups/…bak_surgery_muxi_20260926_062452`（`metadata.last_op=surgery_batch3c_lasttwo_20260926`·6456/7118）· 信越/中芯术前＝`…bak_surgery_lasttwo_20260926_062657`（`last_op=surgery_muxi_merge_20260926`·6455/7118）；且 **062619 与 062657 逐字节相同** ⇒ 首跑确未写盘（只余孤儿备份）。② **逐簇 dict diff 零夹带**：沐曦 删 1（`company_MuxiCo`）／改 1（`company_MetaX`）／改 2 边（两 `rel_*MuxiCo*` 重指·id 留旧）；信越+中芯 删 2（`company_ShinEtsuChemical`／`company_NanjingSMIC`）／改 2（`company_ShinEtsu`／`company_SMIC`）／改 2 边／删 1 边；顶层键集·节点与边**相对序**·`report_meta` 全未动，`metadata` 只动 `last_op`／两计数／两条 `_meta_surgery`。③ **region 三项语义正确**：`company_MetaX`＝**中**／`manual_20260926`（非 kw/en）· `company_ShinEtsu`＝**其他**／`kw/en`（并入方占位「中/默认」**未覆盖**）· `company_SMIC` `港/code`→**中/`manual_20260926`** 且 `stock_code=688981.SH` 确已补（术前该键缺，实测）。④ **边**：三簇共**重指 4**／**删 1**；被删 `rel_NataOpto_Supplies_SMIC` 重指后三元组 `(company_NataOpto, company_SMIC, supplies)` 与幸存方既有 `rel_NataOpto_SMIC_ArFsupply` **确同**，整边原文与术前备份**逐字节等价**入墓碑 `dropped_edge_full`。⑤ **墓碑可单独复原**：三被删节点整节点原文与术前**逐字段全等** ＋ region 前后值（`region_changed`／`region_rulings`）⇒ 节点层与删边层不依赖 backups；重指边原端侧可由「后态恰一端＝幸存方且无自环」唯一推定。⑥ **词表补录**：`FX_KW` 实含「信越」「Shin-Etsu」，与 `.bak_pre_shinetsu_20260926_062657` 差异**恰为该一行**；自造节点（name 信越化学／aliases `['Shin-Etsu Chemical','信越']`／无 code）**补录后 `('其他','kw/en')`、还原旧词表 `('中','默认')`**；**旁伤 0**——882 个 company 节点新旧词表逐点对判**零变化**。⑦ **终态簇**：自写连通分量（token 归一 ∪ code 归一）复算**恰好 3 簇**＝先导系(4)／厦芝(3)／Coherent·Finisar，**A 档「真错」＝0 簇**（与工具自报同数）。⑧ **不变量与记账**：悬挂／自环／非法 type／同三元组／边 id 重复／节点 id 重复**全 0**；`metadata.total_nodes/total_edges`＝**6453/7117** 与实算一致；`_meta_surgery_*` 共 **10** 条（前轮 7 条全在＋末批 `muxi`／`lasttwo_stopped`＋旧 `lanqi_20260912`），各 `backup`／`tombstone` 路径实存；「desc 写『详见 _meta』而 `_meta` 不在」**0 处**。⑨ **真实 exit code**：`check_caliber_conflicts`／`bare_alias_check`／`check_desc_shrink <末批两术前备份>`（0 处）／`test_gate18_wiring`（16/16）**全 0**；`scan_existing_name_collisions` 三形态（无参／`--only A`／`--only D`）**全 0**，9 次运行前后 `mapping`／`rules`／`outputs`／`backups` **零文件变化**、canonical sha256 **`bb93652d…` 不变**。⑩ **自伤留痕如实**（`/tmp` 沙箱内还原首版 `PROP_NO_CONFLICT={"…_region_src"}` 实测）：正式跑**复现**「`❌ company_ShinEtsuChemical 的 properties.region 冲突——已备份，未写盘。`」＝脚本注「合并步才炸」逐字吻合；**修正版干跑会报**（exit 1·「预演即炸」）、干净图干跑 exit 0 ⇒ 干跑确已覆盖合并循环。**边界（不构成 FAIL · 供后手）**：(a) **沐曦件的干跑仍不覆盖合并循环**——沙箱实测：去掉其「A · region 先订正」后干跑 **exit 0 放行**、正式跑才炸（同类盲区本次只修 `lasttwo` 一件；本场无实害，该件跑通）；(b) 该首跑自伤**只见于脚本注释**，`GOTCHAS` 与 canonical 记账均未登记；(c) `metadata['nodes']/['edges']＝5375/5996` 系**末批之前即已陈旧**的旧式计数（与 `total_*` 并存，末批未动）；(d) 被删边 evidence 句（「南大光电28nm光刻胶导入中芯国际产线」）与幸存边不同 ⇒ 该句只存墓碑。

**追记 2026-09-26 深夜（接手场 · 厦芝／先导两件合并的独立重放 ＋ 三项实错登记）**:

**A · 两件合并的事实（独立重放 · 可重放脚本已入仓 · 不采信转述）**：`surgery_xiazhi_merge_20260926`（06:39）与
`surgery_xiandao_merge_20260926`（06:41）已落盘，**6453/7117 → 6451/7117 → 6449/7118**。
接手方（未参与实施）以术前备份逐节点／逐边 dict diff 重放：**变更面与脚本声明逐条一致、零夹带**
（顶层键集 · `report_meta` · 节点与边相对序全未动）；**4 个被并节点墓碑整节点原文 vs 术前备份逐字段全等** ⇒ 节点层可单独复原；
结构不变量（重复 id／悬挂／自环／同三元组／边 id 重复／空 type）**全 0**；`metadata.total_*` 与数组实测一致；
12 条 `_meta_surgery_*` 的 backup／tombstone 路径**全部实存**；`data_sources` 并集**无漏**；region 与幸存方**无冲突、无静默丢失**；
**company 域连通分量复算余 1 簇 ＝ `Coherent`／`Finisar`（有意的并购别名）⇒ A 档「真错」＝ 0 簇**。
QA 四件真实 exit 0（`check_caliber_conflicts`／`bare_alias_check`／`scan_existing_name_collisions`／`test_gate18_wiring` 16/16）。
**复验脚本 `outputs/verify_xiazhi_xiandao_replay_20260926.py`（只读·仓根直接可跑）——接手方首跑 26 项硬检查 24 过 / 2 败（败者即下文 B② B③）；三件修完后为 30 项全过 · exit 0。
⚠ 可重放的**前提是同仓本地有三件备份**（`backups/…bak_surgery_xiazhi_20260926_063930` ／ `…bak_surgery_xiandao_20260926_064103` ／ `…bak_fmtfix_20260926_070450`）——而 `backups/` 与 `outputs/` **均在 `.gitignore` 内**（本仓设计如此：本地维护目录不入版本）。⇒ **脚本与备份都只在本机，克隆仓库拿不到**；异地复现须先取得这三件备份。**登记在案，不粉饰。**

**B · 三项实错（均由本件引入 · 接手方独立复现）**：
① 🔄 **已修待验** — **`wiki/firstrarematerials.md` 活跃悬空卡**：其 `图谱ID=company_FirstRareMaterials` 已被 06:41 并入，卡未随弃用。
**硬证据**：全库「图谱ID 指向不存在节点」**39 张，其中 38 张在本件处置前已弃用改名、唯此一张仍活跃**；且 `wiki_autogen.py`
只写缺失卡、**从不清理 stale** ⇒ **不自愈**（同 `worldia.md` 判例）。**【⚠ 措辞订正 2026-09-26 接力 · 承未参与实施的核验者边界 (b) 与接手场自算】** 本句原写「38 张已 `_DEPRECATED_*_20260926.md`」——**过宽**：40 张 `_DEPRECATED_` 卡按各自处置日后缀实为 **`_20260910`×28 ／ `_20260926`×9 ／ `_20260823`×1 ／ `_20260828`×1**，**通配 `*_20260926.md` 只对 9 张成立**；且其来源非「早前三件收尾脚本」一处（其中 28 张系更早批次 09-10 留存）。**事实核心（39 悬空／38 已弃用／1 活跃、不自愈）不受影响。**
**根因**：先导件漏做「删节点即弃用同名 wiki 卡」收尾步
（该步当日已在 `cc_fix_batch_wrapup_20260926.py` 6 张 ＋ `cc_fix_wrapup2_20260926.py` 1 张上固化）。**已修**：
`outputs/cc_fix_firstrare_wiki_deprecate_20260926.py`（改名不删 · 内容逐字节一致 913 B · 幸存方卡 `xiandaogroup.md` 在场）；
修后全量重扫 **活跃悬空 = 0**。**签字按分轨：事务性／事实性的由未参与实施的 subagent 代签；方向性的问 Doctor（接手场为实施方，故由未参与实施的 subagent 代签）。**
② 🔄 **已修待验** — **`company_Xiazhi.high_ar_drill_monthly_output_2026_07_highAR` 的值含 markdown `**`**
（`"数万-十几万支（**高长径比「长刃」细分**口径；当时仍在认证 · 源 2026-07-08）"`）。**硬证据**：全库 6449 节点中
**props 值含 `**` 的节点数 ＝ 1**（仅此一个），而同场 **48 个节点的 `**` 全部只在 `description` 里** ⇒
本库口径是「desc 允许 markdown、props 值不允许」，本件越界。**根因**：`surgery_xiazhi_merge_20260926.py` 的 `PROP_REMAP`
把口径括注与展示层加粗一并写进了数据字段。**已修（Doctor 2026-09-26 裁「两项都修」）**：
`outputs/cc_fix_xiazhi_xiandao_format_20260926.py` —— 值内 `**` 去壳、**文字一字不减**（长度 −4 ＝ 恰删两对星号）；
修后全库「props 值含 `**`」＝ **0**，`region` 键值与 props 键集均未动。**（接手场为实施方）签字按分轨：事务性／事实性的由未参与实施的 subagent 代签；方向性的问 Doctor。**
③ 🔄 **已修待验** — **`company_XiandaoGroup.description` 结尾带一个半角空格**。**硬证据**：全库 desc 结尾带空格的节点数 ＝ 1（仅此一个）；
术前备份该项结尾为「…全产业链。」无空格 ⇒ **本件引入**。**根因**：`surgery_xiandao_merge_20260926.py` 的 `DESC_ADD` 字面量以「。 」收尾。
**已修（同批同脚本）**：`rstrip()`，长度 527 → 526（恰少一个半角空格）；修后全库「desc 结尾带空格」＝ **0**。**签字按分轨：事务性／事实性的由未参与实施的 subagent 代签；方向性的问 Doctor。**

**C · 两项边界（本场批量性 · 非末件独有 · 供后手）**：
④ ⚠️ **边的字段残缺是「存量性不一致」，非本场引入**（**接手方初判为「本场 11 条新边缺字段」，二轮复算后自我纠偏**）：本场新挂的 **11 条 `part_of` 边**
（批 2 的 9 条 ＋ 长芯博创 1 条 ＋ 先导 1 条）字段为整齐 7 个（id／source／target／type／description／data_sources／updated_at）。**但同型边缘在全库早已存在**：
`created_at` 全库缺 **82** 条（含 `part_of` 类 6 条）、`evidence` 缺 23 条 `part_of`（新边仅占 11）· `weight` 缺 13 条 `part_of`（新边占 11）· `created_by` 缺 17 条（新边占 11）·
`direction` 缺 16 条（新边占 11，存量取值为 `directed` 731/749）。⇒ **本场 11 条只是加入存量少数派**，宜按「全库边字段归一」统一处置，**不宜只补这 11 条**。
（下游实读：`wiki_autogen.py` 依 `e.get("weight")` 排序与展示 ⇒ 缺 `weight` 会使该边在卡内排序垫底、权重列空；`consumers/龙鱼五力/check_ds_evidence.py` 读 `e.get("evidence")`。）
**未处置——待裁。**
⑤ ⚠️ **被并节点顶层键并入不全，且早前批次亦有**：09 月墓碑 **33 条**「有 survivor ＋ 整节点」记录中 **7 条有缺口**
（`source_span`×2／`enrichment_source`×4／`created_by`×1／`trend`×1），其中 **批 1 已占 4 条**
（`company_AOI` 缺 `created_by` · `company_DiscoCorporation` ／ `company_Risonoko` 缺 `enrichment_source` · `company_SumitomoElectric` 缺 `source_span`）。
⇒ 本文件早前落签句中「批 1 的 18 个与批 3 的 7 个被并节点**全部顶层键**按去向并入」**与实测不符**，
宜读作「properties／desc／aliases／data_sources 四路并入，**其余顶层键按需、有缺口**」。**已处置（Doctor 2026-09-26 裁「只登记＋订正 GOTCHAS 措辞、不从墓碑追补」）**：本文件早前落签句已**就地加 ⚠ 订正块**；**canonical 未动**（值未丢，整节点原文全在墓碑）。

**D · 陈旧计数订正**：本条第 12 例正文「**余 45 簇待裁**」**已陈旧**——同日各批后 **company 域残余重复簇 ＝ 1**
（`Coherent`／`Finisar`，有意共享），**A 档真错 ＝ 0**；接手方以自写连通分量（token 归一 ∪ code 归一）独立复算，与 `scan_existing_name_collisions.py` 自报同数（A＝0／D＝0）。
**另**：接手场**无法读取**前一会话（会话名「todo处理」· `local_2d73f575`）的上下文——该会话因超 1M token 上限每轮 `400` 中断，
其独立复验所报「**三项不成立**」的**原文未能取得**。**本追记 B 组三项系接手方自行重放后独立得出，与那三项是否同一批无从核对**——如实登记，不冒充复原。

**E · 状态**：✅ 已验收（PASS_WITH_LIMITS · 落签者＝未参与实施的独立核验 subagent · authority＝Doctor 2026-09-26「事务性的/事实性的 subagent 代签」）（B① B② B③ 三件均已修；C④⑤ 按 Doctor 2026-09-26 裁定**只登记不追补**，C⑤ 的文件措辞已就地订正）。
**收口判据（机器可复核 · 可重放）**：`outputs/verify_xiazhi_xiandao_replay_20260926.py` **30 项硬检查全过 · exit 0**（修前 24/26 · exit 1）。
**✅ 落签按分轨：事务性／事实性的由未参与实施的 subagent 代签；方向性的问 Doctor（接手场为实施方，故由未参与实施的 subagent 代签）。**
**来源**：2026-09-26 接手场（`local_2d73f575` 超限后接手）· 复验脚本 `outputs/verify_xiazhi_xiandao_replay_20260926.py` ·
格式归正 `outputs/cc_fix_xiazhi_xiandao_format_20260926.py`（备份 `backups/…bak_fmtfix_20260926_070450`）·
wiki 弃用 `outputs/cc_fix_firstrare_wiki_deprecate_20260926.py` ·
术前备份 `backups/…bak_surgery_xiazhi_20260926_063930` ／ `…bak_surgery_xiandao_20260926_064103`

**✅ 落签（未参与实施的审核者 · 独立核验后自主落签）**：厦芝／先导两件 ＋ 格式归正 ＋ wiki 弃用独立核验 **PASS_WITH_LIMITS**（A1–A12 逐条成立；边界见末，不构成 FAIL）。**纪律**：不采信任何转述／脚本注释／任务书描述，全部以自读自跑为准；未运行任何 git 子命令；除本段与状态行外未写盘（落签后回核：仓内 7477 文件 mtime／size 指纹与核验前逐行相同）。① **A1 成立**：P1（`…bak_surgery_xiazhi_20260926_063930`，自读 `metadata.last_op=surgery_lasttwo_stopped_20260926`）↔ P2（`…bak_surgery_xiandao_20260926_064103`，`last_op=surgery_xiazhi_merge_20260926`）自写逐节点／逐边 dict diff ＝ **删 2**（`company_XiaSi`／`company_XiamenXiazhi`）· **改 1**（`company_Xiazhi`：aliases＋data_sources＋description＋properties＋updated_at）· **边与边序零变化**；增节点／增边／删边／改边**均 0**；顶层键集 · `report_meta` · 节点与边相对序全未动（`metadata` 仅增 `_meta_surgery_xiazhi_20260926` 与 `last_op`／`total_nodes` 记账）⇒ **零夹带**。② **A2 成立**：P2↔P3（`…bak_fmtfix_20260926_070450`，`last_op=surgery_xiandao_merge_20260926`）＝ **删 2**（`company_FirstRareMaterials`／`company_GuangdongFirstRare`）· **改 2**（`company_Xiandao` 仅 aliases＋updated_at；`company_XiandaoGroup` 五字段）· **增 1 边**（`rel_company_Xiandao_part_of_company_XiandaoGroup`，落于边序末）· **改 3 边**且自写字段级 diff 逐条打印改前后值，**仅 `source`＋`updated_at` 变动、边 id 留旧、其余字段全等**（3 条 id 与墓碑 `edges_retargeted` 逐条对应）。③ **A3 成立**：两件墓碑 4 个 `absorbed_full_nodes` 整节点（11／11／12／14 键）与**对应术前备份逐字段全等且键集全等** ⇒ 节点层可单独复原；墓碑 id 集＝图中实际被删 id 集（两侧相等）；两 `backup` 字段所指文件实存。④ **A4 成立**：canonical **6449／7118**；自算重复节点 id／悬挂边／自环／边 id 重复／同三元组／空 type（**节点与边两侧**）／缺 id **全 0**；`metadata.total_nodes/total_edges` 与数组实测逐数相等；**13** 条 `_meta_surgery_*` 的 backup／tombstone 路径**逐条实存**。⑤ **A5 成立（其中「原名」一项以重建证成）**：原名卡已消、`wiki/_DEPRECATED_firstrarematerials_20260926.md` 在场（913 B，`图谱ID=company_FirstRareMaterials`，`mtime` 08-22 01:46:13 而 `ctime` 09-26 07:01:58 ⇒ **内容当日未被重写、仅元数据变动**）；该 id **canonical 无／P2 有**；幸存方卡 `wiki/xiandaogroup.md` 在场（`ctime=mtime=08-22`，未被触碰）。**原名证法**：本审核者以 `wiki_autogen.render_card()` 对 **P2 图**该节点重跑，产物与盘上弃用卡**仅差页脚生成日期一行**（08-22 vs 今）⇒ 该卡确由 `wiki_autogen.py` 生成，而该脚本落盘名恒为 `slug(id).md`＝`firstrarematerials.md`；另全库 **39 张带 `图谱ID` 的 `_DEPRECATED_*` 卡 39/39 满足 stem＝slug(图谱ID)**。⑥ **A6 成立（源码＋实跑双证）**：`wiki_autogen.py` 仅 `dest = WIKI_DIR / f"{slug(nid)}.md"` ＋ `if dest.exists() and not force: skip`，全文无删除／改名 stale 分支；把 `WIKI_DIR` 重定向到 `/tmp` 后预置一张同名 stale 卡跑全量 regen —— **新建 981 张、该 stale 卡原样留存（字节全同）**，真 `wiki/` 2302 张零变化 ⇒ **不自愈**实证。⑦ **A7／A8 成立（口径＝紧邻格式归正之前的 P3 态）**：P3 全库 **props 值含 `**` 的节点恰 1**＝`company_Xiazhi.high_ar_drill_monthly_output_2026_07_highAR`（含嵌套／非字符串值扫描＝0 越界），同态 `description` 含 `**` 者 **48** 个（远多于 1，合法惯例）；P3 **desc 结尾带半角空格者恰 1**＝`company_XiandaoGroup`。**补口径**：上溯至厦芝术前的 P1，此两项**均为 0** ⇒ 两项确系 06:39／06:41 两件引入，与本件根因声明一致。⑧ **A9 成立**：P3↔canonical 逐 dict diff ＝ **恰 2 个节点字段**（`company_Xiazhi.properties`／`company_XiandaoGroup.description`）· 增删节点 0 · **边零改动** · 计数未变；值内 `**` 去壳后**长度 47→43**（恰少两对星号；去壳后字符串全等 ⇒ **文字一字未改**），desc **527→526** 且 `desc_new == desc_old.rstrip()`；`company_Xiazhi` 的 **props 键集（14 键）与 `region`＝「中」均未动**。⑨ **A10 成立**：`outputs/verify_xiazhi_xiandao_replay_20260926.py` 本审核者实跑 **exit 0 · 硬检查 30/30 全过**；**只读性两重实证**——跑前后 canonical `sha256=6bb3cd6d…` 与 `_health.json` sha256 不变，且**全仓 7477 个文件的 mtime／size 指纹跑前跑后逐行相同**（其 4 件 QA 子进程的写只落 `/tmp/myg18_*`）。**防篡改旁证**：P1 的 `sha256=bb93652d…` 与更早一轮审核者当时记于本文件的 canonical `bb93652d…` **同值** ⇒ 三件备份非事后编造物（另核：`lasttwo` 的 062619／062657 两备份逐字节相同，与本条早前陈述吻合）。⑩ **A11 成立**：`_health.json` `updated_at=2026-09-26T07:04:53-07:00` ≡ canonical `mtime` 07:04:53.299（该字段由 `scripts/write_health.py` 从 mtime 构造、逐秒截断，故属构造性一致而非巧合）；`overall=ok`／`fails`／`warns` 空；counts `nodes=6449`／`edges=7118` 与实测一致。⑪ **A12 成立**：canonical「props 值含 `**`」＝**0**、「desc 结尾带空格」＝**0**，而 `desc` 含 `**` 仍 **48** 个（合法口径未误伤）。⑫ **断言外追加自算**：**别名卫生本场净改善**——全库「同一别名被多节点持有」190→189→**187**，**零新增**，`厦芝`／`先导`／`先导稀材` 由多主归一为主（先导系唯 `company_XiandaoGroup` 持 `先导`）；**下游扫描**：`wiki_autogen.py` 仅以 slug 匹配文件名、不比对字段值；`consumers/龙鱼五力/five_forces_engine_v3.py` 对 props 值／desc 只做小写**子串**检索（删 `**` 只会增配不会减配）；`check_ds_evidence.py` 用中文／数字短语共现；`rules/check_desc_shrink.py` 判阈「缩 >10% 且 >30 字」远大于 1 字；全仓 grep 该旧值字面 **仅见于 backups 与该修复脚本自身** ⇒ **未发现对这两处改动的字面／精确匹配消费端**。**边界（不构成 FAIL · 供后手）**：(a) **A5 的「原名恰为 `firstrarematerials.md`」无保留的改前目录清单可直接观测**（无 `.bak`；本审核者按约束未用 git）——现以「逐字节重建＋39/39 命名约定＋mtime/ctime 分离」三项**合证**，属强推断而非直接观测，标为**未完全核**。(b) **文档措辞过宽（须订正，本审核者未擅改正文）**：`outputs/cc_fix_firstrare_wiki_deprecate_20260926.py` docstring 与本块 B① 句「38 张已改名 `_DEPRECATED_*_20260926.md`」——实测该 38 张按日期后缀为 **`_20260910`×28 ／ `_20260926`×8 ／ `_20260823`×1 ／ `_20260828`×1**，通配 `*_20260926.md` **只对其中 8 张成立**；其事实核心（39 悬空／38 已弃用／1 活跃、`wiki_autogen` 不自愈）经全量重扫**逐数成立**，故定性同本条 ⑤ 例＝**文档措辞失准、非数据错误**。(c) **派生层未刷**：`wiki/xiazhi.md`（生成 09-24）／`wiki/xiandaogroup.md`（生成 08-22）内容仍为合并前版本，去壳后新值**未出现在任何 wiki 卡**——系 `wiki_autogen` 惯常 skip 行为（本场未引入），且验收口径「活跃悬空＝0」不覆盖「卡内容陈旧」；如需一致须 `--force` 重生成（归 Doctor 裁）。(d) **复验脚本打印层折叠**：`verify_…replay_20260926.py` §1 把**新增边**并入「改边」行打印，故显示「改字段＝[id, source, target, type, description, data_sources, updated_at]」——**仅显示折叠，其硬检查该项判为「增边」正确**，不影响判定。(e) **可重放前提在同机备份**：本审核者实读 `.gitignore` 确认 `backups/`／`outputs/` 均在忽略内 ⇒ 异地复现须先取三件备份；B 段该登记**维持**。(f) **本审核者未核**：`surgery_*` 两脚本的内部实现与干跑覆盖（只核其产物变更面、墓碑与备份三态）、`mapping/` 下历史旁支（`_badrun_*`／`_quarantine_*`／`_proposed_*` 等）、以及 `desc` 内 `**` 在其他渲染端的表现（本场该数 48 既未增也未减）。

**口径补注 2026-09-26（接手场复核 · 承接手场对上一落签段的自算）**：上段落签 ⑫ 报「同一别名被多节点持有 **190→189→187**（中文 61）」，**未声明口径**。接手场以「token 原样去空白 → 持该 token 的节点 id 集合 > 1」在同一四态（P1／P2／P3／canonical）重算，得 **250 → 249 → 247 → 247（中文 117→116→114→114）**——**逐段差值与 190→189→187 完全一致（−1／−2／0），仅绝对水位整体高 60**，差源＝对方口径中某项未声明的收窄过滤。⇒ 落签 ⑫ 的结论（**本场净改善、零新增**）在两种口径下**同向成立**，由接手场独立复算确认；但**绝对数不可脱离口径引用**（正是本条追记 ③ 与 `G-X197` 要防的失准）。
**同段另注**：其边界 (b) 报弃用卡后缀分布 `_20260910`×28 ／ `_20260926`×**8** ／ `_20260823`×1 ／ `_20260828`×1（合 38）；接手场实算为 ×28 ／ ×**9** ／ ×1 ／ ×1（合 39）——**差 1 张同在 `_20260926` 桶**，差源未明（可能对方把本件新增那 1 张从该桶剔除）。**两数并存，以本场实算 28/9/1/1 为接手场口径**；B① 句与本件脚本 docstring 已就地订正。

## [NOTE-20260901-002] 「OSA」系 OISA 之误——西部证券笔误被图内继承（1 节点 + 2 边 desc）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-01 整合手术已执行：`concept_ScaleUpSwitchProtocolOSA` → `concept_ScaleUpSwitchProtocolOISA`（旧 id 入 aliases·name/desc 重写·边端点同步·边 id 留旧）+ `product_Shengke51p2TSwitchChip` desc「OSA→OISA」· 备份 `bak_surgery_centec_oisa_20260901_*` · 手术记录 `mapping/_v3_20260901_盛科曦智OISA整合_手术记录.json` · 复检全绿·实施者不自标 ✅ · 2026-09-14 复盘：OISA 新节点在盘/旧 id 已消/aliases 保留 ✓ · ✅ 已落签）

**优先级**: 🟡 中（术语错误→按「OSA」检索/对齐漏掉 OISA 官宣与生态信息；下游消费端引用会传播错误术语）

**触发**: Doctor 裁「西部证券（郑宏达）为 P2 信源·独立核实」→ 核实发现中国移动协议实名 **OISA（智算开放互联协议）**；西部证券原文写「OSA」；图内 `concept_ScaleUpSwitchProtocolOSA` 节点（id/name/desc）+ 2 条边 desc（OSA 生态边×2）+ `product_Shengke51p2TSwitchChip` desc「基于 OSA 协议」均继承笔误。

**硬证据**: 中国移动 2025-08-25 中国算力大会 OISA 2.0 发布官宣 + 生态共建签约名单（盛科/燧原/壁仞/摩尔线程/昆仑芯/浪潮 · P1）+ 2026 移动云大会 OISA 卡间互联原型验证平台（C114 · P1）；西部证券 raw 原文在盘（2026.08.07 行 19/32/76 均写「OSA」）。核实札记 `raw/核实/2026-09-01-盛科51.2T与超节点交换芯片独立核实札记.md`。

**影响面**: 术语层失真——实体存在（OISA 协议真实），但按错误名检索会漏官宣信息；与盛科 51.2T 回片时间线冲突（西部证券「Q3 回片」vs 主流纪要「年底回片·2027H2 收入」）同源同场，札记 §四已列修复项。

**建议修法**: 节点 id 改 `concept_ScaleUpSwitchProtocolOISA`（旧 id 入 aliases · 沿 FIX-20260625-001）+ name/desc 同步 + 2 边 desc 同步 + `product_Shengke51p2TSwitchChip` desc「OSA→OISA」；与盛科双节点合并手术（ERR-20260823-001 第 4 例）打包成一个手术批，归 Doctor 令。

**来源**: 2026-09-01 盛科 51.2T 独立核实场（Doctor 裁 P2 核实 → 札记落盘 → 本条目登记）。


## [ERR-20260825-001] 帕米尔 08-25 批入库产生同三元组重复边——kg_promote 通道无「同三元组」闸
**状态**: ✅ 已验收（2026-08-25 Doctor 裁「删旧留新+补闸」→ 删边+补闸已执行，见下。**✅ 2026-08-26 Doctor 终签**：四批打包独立验收（机器层九项过 · 第 15 项闸源文在盘实读 · 判断层三问全部认可 · CC 代记留痕））
**优先级**: 🟡 中（重复边阻塞后续一切 kg_merge_safe 入库）
**触发**: 2026-08-25 Vera Rubin 实测入库场：`kg_merge_safe.py --dry-run mapping/_v3_20260825_VeraRubin实测_manual.json` 报「合并后全图存在 1 组同三元组重复边」——`constrains concept_InPSingleCrystalFurnaceBottleneck -> concept_InPCapacityExpansion` ×2。
**硬证据/最小复现**: 两条边 dump 在案——旧边 `rel_InPSingleCrystalFurnaceBottleneck_InPCapacityExpansion`（07-18 建·P2 帕米尔 07-14 源）；新边 `rel_EquipmentShortage_ExpansionBottleneck`（**2026-08-25 建**·P1 帕米尔 08-24 源·created_by=research-帕米尔）——即 08-25 帕米尔 6 篇批入库时 kg_ingest/kg_promote 生成了与 07-18 存量同三元组的重复边。最小复现 = 对 canonical 跑 `check_triple_duplicates` 即见 1 组。
**根因**: 同三元组检测（check_triple_duplicates·2026-08-15 三轮清洗专场立）只实装在 kg_merge_safe（merge 前全图计数）；**kg_promote 通道（rules/kg_promote.py）没有此闸**——batch 入库走 promote 不经 merge_safe，重复边静默入 canonical。
**影响面**: 存量清零断言被破坏；后续一切 kg_merge_safe 入库被拦（本场 Rubin patch 即被阻塞）；重复边进入下游 wiki/检索造成双答案。
**建议修法**: ① 删旧留新（新边 P1 源新·证据全）——Doctor 已裁；② kg_promote.py 补同三元组闸（与第 14 项 check_edge_schema 并列）——已执行。
**预防门禁**: promote 闸集与 merge_safe 闸集保持一致（至少同三元组+边 schema 两项）；batch 入库后跑一次全图 check_triple_duplicates 冒烟。
**追记 2026-08-27（同根复发 · 五篇批）**: 东材科技→台光电材 supplies 同三元组再发（旧边 07-18 PPO 树脂篇 vs 新边 08-26 覆铜板树脂篇）。第 15 项闸本次**拦住并成功预防**（promote 首跑被拒·canonical 未动）。新流程教训：**promote 门语义＝只增不改**（lost 检查管删），批内 QA 带「删边」语义时门必拒——两条路（还原旧边→第 15 项拦 / 删旧边→lost 拦）都走不通。正确路径＝删边手术脚本**前置**（备份 + 手术记录留档 + 补偿校验：candidate 新边带 merged_from 注记+ds 并集才放行删除），promote 纯增量两闸全过。处置：bak_surgery_dedup_20260827_233904 + `mapping/_v3_20260827_重复边去重_手术记录.json`。
**来源**: 2026-08-25 本会话（Vera Rubin 实测入库 → dry-run 阻塞 → 重复边 dump → Doctor 裁删旧留新+补闸）

## [NOTE-20260826-001] 独立复核发现结构瑕疵三观察（08-26 四批验收附知 · 非四批引入）
**状态**: ✅ 已修（2026-09-15 · 未参与实施 subagent 独立审核代签〔报告 4/4 PASS · 第 17 项 8/8 用例 · 真 canonical SHA 全程一致 93801108…〕· 观察① 2 节点自然销账 · 预防门禁第 17 项已实装 · 观察②③维持既有裁定）
**优先级**: 🟢 低（不影响结构完整性——QA 八项全绿；影响面=下游过滤/检索/治理精度）
**触发**: 2026-08-26 渊图四批独立验收（Doctor 裁「四批打包+独立 agent 复核」）机器层 C 项全图 QA 时附报。
**硬证据/最小复现**: canonical 实读（复现命令见下）——① 全图 2 节点缺 type 且缺 created_at：`concept_HuaweiAscend`、`concept_AlibabaCloudMaaSBusinessModel`（独立复核按备份链差集定位为 08-25 promote 批产物）；② 5 个 `hospital_` 前缀节点 type=concept、created_at=2026-08-16（Boss老白批存量）：hospital_Huashan/Xuanwu/Xiangya/JiangxiProvincial/WannanTiantan——id 前缀语义与 type 字段双轨不齐；③ 存量边 `rel_NorthAmerica_SOE_Constrains_Guangxun`（2026-06-08 建 · concept_NorthAmericaSOEBackgroundBarrier -constrains-> company_NewPhotonics）id 残留「Guangxun」字样，source/target 均与 Guangxun 无关。
**根因**: ① 08-25 promote 批 2 节点 type/created_at 字段漏填（kg_promote 门禁无「type 必填」断言）；② 08-16 批节点 id 前缀与 type 命名双轨（前缀治理归 id、type 归 schema，两套规范未对齐）；③ 08-23 光迅手术脚本断言只拦「company_Guangxun」子串，未覆盖其他 id 形态中的 Guangxun 字样（该边先于手术存在且无需改动，属断言覆盖面观察非手术漏改）。
**影响面**: ① 下游按 type 过滤会漏读 2 节点；② hospital_ 前缀语义漂移影响按前缀治理的准确性；③ 边 id 语义残留致按 Guangxun 检索时误命中无关边。
**建议修法**: ① 2 节点补 type=concept + created_at（事务性 · 走 kg_merge_safe update 或一次性小 patch）；② 5 节点归入既有「畸形节点 id/name 注记」挂账（TODO 渊图挂账批发④）不动；③ 边 id 不动（id 不可改 · 可逆性优先），手术脚本断言由子串改 id 全集比对。
**预防门禁**: kg_promote 增「节点 type 必填」断言（第 16 项候选，与第 15 项同三元组闸同款）；手术脚本删除断言用 id 全集而非子串。
**追记 2026-08-27（同根复发 · 第 2 次 · 五篇批）**: 同型再发 2 例且更重——LLM 把新建节点误放 **update 槽**，产出 `concept_400mWCPOExternalLaser`/`concept_NvidiaCPOSwitchVendorLandscape` **name/type/created_at/aliases/span 五字段全缺**（仅 desc+props+ds 有料）。批内 QA 当场补全（原文定位 span 实句）。观察①存量 2 节点（HuaweiAscend/AlibabaCloudMaaS）修复方案仍待 Doctor 裁。**预防门禁第 16 项候选（kg_promote 节点 name/type/created_at 必填断言）仍未实装**——同族第二次复发，按 GOTCHAS 合同应登记「应升格通用教训」（升格由 Doctor 裁，本条不自升）。
**追记 2026-09-11（同根复发 · 第 3 次 · 帕米尔 5 篇批）**: 再发 1 例且为**空壳**——`product_HenkelHiFlowTHF5000UT` type/name 双空 + **0 边 + 原文无据**（TIM 篇全文 grep 汉高/Henkel 零命中·原文相变材料代表是霍尼韦尔 PM7950）。形态升级：不再是「有料缺字段」可补全，而是 LLM 幻觉造节点——批内 QA **删除**（canonical 未 promote 无需墓碑 · 修补脚本 `outputs/cc_qa_fix_20260911.py` 留痕）。**第 16 项候选（name/type/created_at 必填断言）仍缺 3 连**——若实装，空壳会在 promote 前被拦。**来源**：2026-09-11 帕米尔 5 篇批入库 QA 场。
**来源**: 独立复核 agent 报告（2026-08-26 · 四批验收 C 项附报）+ CC 独立复验（type/created_at/前缀/边四类实读全部坐实）

**追记 2026-09-15（P1 消化 · Doctor 批「批 P1 三项执行」）**: ① 观察①销账——canonical 实读（6314/6958）：`concept_HuaweiAscend` 已并入 `company_HuaweiAscend`（旧 id 收进 aliases · type/created_at 齐全）、`concept_AlibabaCloudMaaSBusinessModel` 已归正为 `concept_AlibabaMaaSBusinessModel`（type=concept · created_at=2026-07-09 已补），2 节点缺字段问题自然销账，无需 patch；② 预防门禁实装——kg_promote 第 17 项「新节点 name/type/created_at 必填断言」（原「第 16 项候选」编号已被同名实体检测占用）· 负向测试 4/4（缺 type/缺 created_at/空 name 均拦 · 字段齐全过 · 真 canonical SHA 全程未动）；③ 观察②③维持既有裁定（TODO 挂账④ + id 不可改）。同族三连（08-25/08-27/09-11）→ 已登记升格通用教训候选。

## [NOTE-20260828-001] 胜宏双节点合并手术漏迁 props——Shenghong 6 业务键随节点删除丢失（已从墓碑当场回填）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-08-28 当场修复：propsfix 脚本从墓碑 dropped_node 回填 6 业务键入 VictoryGiant + 补 `h1_2026_claim_verification_note` · 读盘核验 22 props 键·计数守恒 5174/5796 · 备份 `bak_shenghong_propsfix_20260828_002902` · 实施者不自签 · 2026-09-14 复盘：company_VictoryGiant properties 22 键复读 ✓ · ✅ 已落签）

**优先级**: 🟡 中（数据层静默丢失——结构 QA 全绿查不出 props 缺失，desc/边/别名均正常迁移，只有并集对比能发现）

**触发**: 2026-08-28 胜宏双节点手术（Doctor 裁「现在并」）——主手术脚本迁移了 8 边/aliases/desc，**漏迁源节点 6 个业务 props**（rubin_compute_tray_share_2026_pct=75 等）；读盘核验步对比 wiki 旧卡发现缺失。

**根因**: 手术脚本模板缺「props 并集断言」——历次手术惯例（08-15 dedup「props 取并集」/08-23 光迅「desc 增量+信源迁入」）未固化为模板断言，本轮手写脚本遗漏。

**影响面**: 若未发现：Rubin 份额/谷歌 TPUv8 份额/产能 props 永久丢失（仅存于 wiki 旧卡与墓碑），下游份额查询失真。

**修复**: 墓碑回填（墓碑含完整 dropped_node——可逆性设计兜底生效）；补丁键名撞名断言 fail-fast。

**预防门禁**: 手术脚本模板固定三步：① aliases 并集 ② desc 合并 ③ **props 并集断言**（源节点业务键全部迁入·撞名即 exit 1）；术后读盘核验清单加「props 键数 = 术前两节点并集数」。

**来源**: 2026-08-28 胜宏双节点合并手术场（outputs/surgery_merge_shenghong_20260828.py + propsfix 脚本）

**追记 2026-09-01（中微三节点并一手术 · 新变体实例）**: props 并集断言实弹逮住**治理元键冲突**——company_AMEC 的 `_region_src`="默认" vs 主节点 company_Zhongwei 的 `_region_src`="code"（同值不同源）。处置判据（新增）：**键名属治理元键（`_region_src` 等 `_` 前缀治理键）→ 保主节点值不覆盖；业务键冲突 → 仍 exit 1**。手术模板判据从「同值跳过」升级为「同值跳过 / 治理元键保主 / 业务键冲突拦死」三级。

## [NOTE-20260901-001] kg_ingest --batch 自动发现图谱失败——find_latest_kg 只扫根目录，canonical 在 mapping/ 子目录

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-01 当场修复：`find_latest_kg` 增加 `d/mapping` 级 glob（kg_ingest.py L1185-1192）· py_compile OK · 独立复刻测试 2/2 PASS〔mapping 级发现+canonical 优先压过 _v2 历史件 / 根级发现回归〕· 实施者不自标 ✅ · 2026-09-14 复盘：find_latest_kg d/mapping glob 实读在盘（L1189-1191）✓ · ✅ 已落签）

**优先级**: 🟡 中（batch 起跑即挂·零数据影响·但新 shell 必踩）

**触发**: 2026-09-01 21:48+ 渊图 9 篇帕米尔 batch 场——Doctor 终端 `python3 kg_ingest.py --batch`（无 --base/KG_BASE_JSON）→ exit「未找到知识图谱 JSON，请用 --base 指定路径」。

**错误信息**: 未找到知识图谱 JSON，请用 --base 指定路径

**根因**: `find_latest_kg` 只 glob 搜索目录**根级**的 `行业知识图谱_*.json`（~/Downloads + ~/Documents/Database/行业研究 根）；canonical 现居 `mapping/行业知识图谱_完整数据库.json` 子目录、根级无副本 → 发现失败。此前 batch 能跑，推测当时根级/Downloads 有历史副本（后被清理——机制依赖的隐性前置条件消失）。

**影响面**: batch 起跑即挂（本次显式 --base 绕过+代码修复双保险）；若 Downloads 有陈旧副本，自动发现会静默挑错 base（Downloads 目录本轮未核，风险仍开）。

**修复**: `find_latest_kg` 每个搜索目录加 `d/"mapping"` 级 glob；排序保证「完整数据库」压过 `_v2` 历史件（「完」>「v」lexicographic）。

**预防门禁**: 本轮已修代码；Downloads 陈旧副本检查（`ls ~/Downloads/行业知识图谱_*.json`）待 Doctor 顺手核——有则移走/归档。

**来源**: 2026-09-01 渊图 9 篇帕米尔 batch 场（CC 实读 kg_ingest.py L1185-1190/L1221-1233 定位根因）。

**追记 2026-09-01 22:18（同根第二次 · v1 修复排序假设翻车）**: v1 修复（mapping 级 glob）生效后首次真实 batch 仍选错 base——「空」(U+7A7A) 码点 >「完」(U+5B8C)，`行业知识图谱_空白模板.json` 字典序压过 canonical，batch 以 **15 节点模板**为 base 跑完全批 9 篇（node_reference 仅 0-17/15·LLM 查重失效·_v2 产物 125 节点不含 canonical 存量）。**处置**：canonical 零触碰（mtime/counts 5195/5829 不变·实核）；副作用已回滚（prices 截断 990→964〔断言行 964＝px_BT树脂_08-26 末行〕·price_processed 9 标记移除·index kg_processed 9 篇回退 false·latest.json 重建 947 条·三备份 `*.bak_pre_rerun_20260901` 在盘）；v2 修复＝显式排除模板＋显式优先「完整数据库」＋mtime 兜底（py_compile OK·测试 3/3 PASS 含真目录）；run1 两个 _v2 文件（`221406_5篇`/`221842_9篇`）**废弃·勿 promote**。**应升格通用教训候选**：字典序/隐式排序不得承载业务语义——与「日期格式先归一」（YYYYMMDD vs YYYY-MM-DD 整年错位）同族，本坑为该族第三次变体。

## [NOTE-20260910-001] wiki 层落后于主图——合并/清理手术不联动 wiki 卡 · 生成器只增不删 + props 键名直出

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-10 Doctor 令「检查并修复」· 修复已执行：859 卡 --force 重生成 + 29 旧卡改名 `_DEPRECATED_{slug}_20260910.md` 归档 + wiki_autogen.prop_table 键名→中文标签映射〔product_* 五键〕+ 5 张写通道失效卡经 Edit 工具补改 · 终扫 图谱ID 落后 0 / 键名残留 0 · 实施者不自标 ✅ · 2026-09-14 复盘：wiki 2285 卡图谱ID 落后复检=0 + prop_table 中文标签映射实读在盘 ✓ · ✅ 已落签）

**优先级**: 🟡 中（不影响主图与消费端 · 但 wiki 层 42 文件 67 处引用悬空 2 个月无人察觉）

**触发**: 2026-09-10 Doctor 令「渊图存在 wiki 落后于主图、旧节点已合并的情况，检查并修复」——差集扫描（wiki 卡图谱ID vs canonical 合法 id 集）：67 处落后（42 文件）。

**根因（三层）**: ① **手术不联动 wiki**——08-12 深南/08-15 宇树/08-19 具身智能线清理/08-23 光迅/08-28 胜宏+胜宏漏迁/09-01 中微+盛科 51.2T/09-09 华峰 等历次合并与清理，只动主图+墓碑，wiki 卡原地滞留（id 改名类 13 张 + 整线清理孤儿 15 张 + 旧 slug 冗余 1 张）；② **生成器只增不删**——wiki_autogen 无 orphan 清理，slug 由旧 id 派生、新 id 生成新 slug 卡，旧卡永不消失；③ **props 键名直出**——canonical 产品线键名不统一（product_undated/current/line/lines/pillars 五种），prop_table 把内部键名当属性名渲染进卡（8 卡）。

**影响面**: wiki 层读者（人类/AI 检索）看到旧 id 卡与主图矛盾；合并后的实体在 wiki 里同时存在新旧两张卡。

**修复**: ① `wiki_autogen.py --force` 重生成 859 卡（mtime 抽查 6/6 更新）；② 29 张旧卡改名 `_DEPRECATED_{slug}_20260910.md`（可逆优先不删 · 同 08-23/08-28 先例）；③ `prop_table` 加 key_labels 映射（product_* → 产品线类中文标签）；④ 5 张 per-文件写通道失效卡（caikang/lanfeiwei/qianyuanchipdiamond/worldia/product_huaweidc908 · mtime 停 08-22 未受 --force 覆盖）经 Edit 工具通道补改。

**预防门禁候选**: ① 主图合并/清理手术清单加「wiki 差集扫描」一步（脚本化：canonical ids vs wiki 卡图谱ID）；② wiki_autogen 加 orphan 清理（--prune 或自动 _DEPRECATED_）；③ 批量写卡后 per-文件 mtime 验证（同 08-22 wiki 写卡静默失效族）。①②③ 均待 Doctor 裁。

**来源**: 2026-09-10 wiki 落后修复场 · 差集扫描脚本（bash 内联）· logs/2026-09-10-DVA发布链洞第6次修复与曦智放量深挖.md

## [NOTE-20260911-001] 价格层 as_of 畸形日期「2028年」/「20280101」——ingest 端无日期格式校验，已渗入 latest.json 消费快照

**状态**: ✅ 已修（2026-09-15 · 未参与实施 subagent 独立审核代签〔报告 4/4 PASS · 校验链 7/7 用例 · 存量清洗 0 残留〕· price_query 归一+校验+_stale fail-closed+存量 1 行归正）

**优先级**: 🟡 中（白泽消费端有 horizon≠预测 过滤暂未污染弹性；但 latest.json 快照本身含畸形行，未过滤消费者会踩）

**触发**: 2026-09-11 审计 grep `commodity_prices.jsonl`——L595 `as_of="2028年"`（玻璃基 Interposer 报价·帕米尔 07-08·horizon=预测）、L815 `as_of="20280101"`（2.4T 轻相干批量单价·horizon=预测）；`latest.json` 快照 grep「2028年」命中 2 处。

**根因**: kg_ingest 价格层入库无 as_of 日期格式校验（第 14/15 项门禁查 schema/三元组，不查日期格式）；预测点本身合法（horizon=预测），但 as_of 应为合规日期字符串，LLM 生成的「2028年」直接入库。

**影响面**: 快照层数据质量；白泽按 price-coupling-v1 过滤暂不受影响——但契约只防「预测混入」不防「格式畸形」，直接读快照的消费者会拿畸形日期做排序/时点判断。

**修法候选（待 Doctor 裁）**: ① kg_ingest 价格层入库加日期格式校验门禁（regex `\d{4}-\d{2}-\d{2}`，畸形即拒/回 LLM 改）；② 存量 2 行清洗（「2028年」→「2028-01-01」或按 note 语义修正）。

**预防门禁**: 价格层 ingest 门禁加「as_of 日期格式」断言；入库后 grep `"as_of":"[^0-9]` 抽检。

**来源**: 2026-09-11 全金融审计（jsonl L595/L815 实读 · latest.json grep 实跑）
**追记 2026-09-15（P1 修复 · Doctor 批「批 P1 三项执行」）**: 已实施——① `price_query.append_prices`（价格层唯一写入口）加 `_normalize_asof`：`YYYY年`→`YYYY-01-01`、`YYYYMMDD`→`YYYY-MM-DD` 归一，其余畸形拒收+warn（fail-closed 不落盘）；② `_stale` 解析失败 fail-open(False)→fail-closed(True)；③ 存量清洗实读：L815「20280101」已为合规「2028-01-01」（09-11 场已修），仅剩 1 行「2028年」（玻璃基 Interposer·horizon=预测）→ 归正「2028-01-01」+id 同步+note 注记；④ latest.json 重建 1052 条·jsonl/latest 畸形 as_of 残留 0。负向测试：归一 3/3（2026年→2026-01-01 · 20260915→2026-09-15 · 垃圾日期拒收）· _stale 畸形→True 合规→False。备份 `commodity_prices.jsonl.bak_pre_asanfix_20260915` 在盘。VV 补充②的 price_query._stale fail-open 一并修复 ✓。✅ 落签归 Doctor/独立审核代签。
**追记（2026-09-11 晚间 · VV 交叉复核补充 · CC 实核确认）**: ① 消费侧现状补充——两条畸形点均 horizon=预测，白泽 `fetch_yuantu_prices.py` 对 horizon=预测 与 `_parse_asof=None` 均直接 continue（实读 L79-95），**白泽消费已排除、未污染弹性**（原判「渗入快照」指 latest.json 快照层含畸形行，非指消费端受影响）；② 真实缺陷补充——渊图通用接口 `price_query._stale` L33-34 `except Exception: return False`：**无法解析的日期返回「不陈旧」**，fail-open；通用接口消费者（非白泽定制脚本）会踩。修法在原 kg_ingest 日期格式门禁之外，②补 price_query 解析失败返回「陈旧/unknown」而非 False。

## [NOTE-20260911-002] yuantu_scoring 无向化+度+一次性缓存参与公司结构评分——研究覆盖可反哺投资排序（2026-09-11 VV 独立审计发现 · CC 实读确认）

**状态**: ✅ 已修复（Doctor 2026-09-17 落签 · CC 代记——2026-09-16 问答板 4A Doctor 裁「按候选改」→ 已实施：economic_transmission 经济传导维度〔受益方向/下游采用方为正·约束/兑现门槛/替代压力为负·只让有经济含义的有向路径影响受益判断〕+ 验证用例固化〔新增同义词不跳变〕+ 缓存键含文件指纹〔realpath+mtime+size〕；测试 9 断言全过含真图 13 家回归；独立复验 PASS〔未参与实施 subagent·R1-R5/N1/X1 七条全绿〕）

**优先级**: 🟡 中

**触发**: `yuantu_scoring.py` L29-44——所有边无向化（adj 双向 add），以到 TAU_ANCHORS 的图距离与节点度参与评分；`_GRAPH_CACHE` 只加载一次（L31），图谱版本更新后缓存不失效。评分经 KGClient.company_score 进入龙鱼数据包（five_forces_engine_v3.py:1309）。

**根因**: 图距离/连接数能发现关联与覆盖度，不能证明受益强弱；不按关系方向、正负经济含义或边的证据等级区分。新增研究链接可能改变分数，即使企业现金流前景无变化。本轮未回放证明六维总分或操作建议因此改变（VV 边界声明）。

**建议修法（候选）**: 保留相关度/覆盖分；另给经济传导路径（受益方向/收入利润暴露/客户验证/替代路线/兑现时间），只让有经济含义的有向路径影响受益判断；验证用例「新增同义词/引用但无经济新事实时，经济排名不应跳变」；常驻进程随图谱版本失效缓存。

**预防门禁**: 图谱类评分上线前必答「这条边为什么改变受益」；缓存键必含输入文件版本/哈希。

**来源**: 2026-09-11 VV 独立审计 2.3 节 · CC 实读 yuantu_scoring.py L29-44 一致

**追记（2026-09-16 晚场 · 4A 实施）**: 问答板 4A Doctor 裁「按候选改」→ CC 实施（PRD `2026-09-16_yuantu经济传导评分_PRD.md`）：① 保留相关度/覆盖六维（逐位不变·真图 13 家回归锚）；② 新增 `economic_transmission`（0-10）：正项=受益方向（supplies 2.0/used_in 1.5/enables 1.5/part_of 1.0/causes 1.0 加权有向出边）+下游采用方（supplies/used_in 出边去重目标×1.5 cap3）；负项=外部约束（constrains 入边）/兑现门槛（constrains 出边→event_）/替代压力（competes_with 去重）；归一 log2(1+pos)×2.5−负项·clamp[0,10]·无经济信号=0；③ 验证用例固化（新增非经济边 ET 不跳变 6.3 vs 6.3 · 新增经济边 6.3→7.1）；④ 缓存键改文件指纹（realpath+mtime_ns+size·改写即失效）。weighted_total += ET×1.0 · scoring_version v1.2 · 消费端（five_forces_engine_v3 L1309）只读 total/tier/wuli 加法零破坏。测试 9 断言全过（2 处测试预期订正：单槽缓存按设计顶替/下游采用方含技术路线目标）。git 命令贴 Doctor 终端（收尾合并块）。

**追记②（2026-09-16 深夜 · 独立复验）**: 未参与实施 subagent 独立复验 **PASS**（R1-R5/N1/X1 七条全绿 · competes_with 双向去重疑点排除〔双边=1 实跑〕· 真图 3 家 total 差=ET 精确 · 缓存失效/验证用例实跑重放）。建议项两条评估：C4 上限由真图英维克 ET=10.0 实证补齐；海光 node 不在图谱属存量数据缺口。✅ 归 Doctor。

## [NOTE-20260915-001] 节点 desc 新旧结论并存致消费者误读——Feynman 外层 OCS 被 09 月调研「全 CPO」推翻，只读节点名/首段拿到过时结论（G-X163 同族二次·应升格）

**状态**: ✅ 已修（2026-09-15 标签批+二修 promote 落地 · 未参与实施 subagent 独立审核代签 · desc 时效分层已生效；SiPhOCS/WaveguideOCS 拆节点方向仍归 Doctor 裁）
**代签证据（独立审核）**: canonical 实读六处二修全部落地 · 计数 6314/6958 · 悬挂 0 · 备份 bak.20260915_115449 · raw 三原文逐字核对一致（09-14 OCS 调研 / 09-03 光互联调研 / 06-28 华工札记）

**优先级**: 🟡 中

**触发**: 2026-09-15 AI 景气度报告场——德科立评分把「波导 OCS 被英伟达 Feynman 采用」当证据（引用 `concept_NvidiaFeynmanOCSCPOArchitecture` 节点名「内层 CPO+外层 OCS 双层」+首段），Doctor 两连追问「今天结论不是大概率不走波导么」。实读 desc 全文：**节点尾部 2026-09 帕米尔调研段写「Feynman 架构下 Scale-up 与 Scale-out 都将使用 CPO，CPO 延后至 2028 年随 Feynman 正式落地」**——外层 OCS 的位置被 CPO 挤压。另有 `event_OCSVolumeOrder`（波导 64 端口良率 <30% 量产门+德科立样品级 10+10 台）、`concept_SiPhOCS`（插损 5dB 需 SOA 补偿）、谷歌/华为双主线锁 MEMS（Palomar 136×136 已量产 · OCS800 256 口）——合成结论=波导大概率不走。

**根因**: ① 节点 desc 是「旧文+【批增量】」叠加式结构，最新结论在尾部，节点名与 props 仍保留旧结论（本节点名「OCS+CPO 双层」即旧结论）；② 消费侧截断读取（提取脚本 desc[:110-150]）恰停在旧结论上；③ 需求侧约束（波导 6ns 唯一满足推理时延·`concept_OCSInferenceLatencyConstraint`）被误读为采用信号——**达标≠采用**，采用看量产门+主线锁定+架构演进（`concept_OCSArchitecture`：训练场景毫秒级即够=MEMS 满足，ns 级约束只绑定未来推理/动态路由）。

**影响面**: 下游引用方向反转（本场评分把路线期权当主线敞口·德科立 77→62）；本场 33 家评分均用截断 desc，同类误读风险不限于本节点。

**建议修法（待 Doctor 裁）**: ① 本节点 desc 首句改最新结论+旧结论标 vintage，或拆「Feynman OCS 双层（旧）」/「Feynman 全 CPO（2026-09 调研）」两节点；② 消费纪律已写入 AI 景气度报告 §5.6（引用前必读全 desc 至尾部批增量段）。

**预防门禁**: 提取/摘要脚本对 desc 截断须显式标注「截断读取·结论以全 desc 为准」；评估口径加「达标路线≠采用路线」。

**同族**: [[通用教训]] G-X163（旧叙事锚不标时效——下游引用被判「编造」）**同族二次复发·应升格通用教训**（消费端误读实锤第二例）。

**来源**: 2026-09-15 AI 景气度报告场 · canonical 实读（五节点 desc 全文+props）· 报告 §7 变更记录

**追记（2026-09-15 · Doctor 令「修正渊图潜在错误+标签更新」）**: 修复已实施（未 promote）——patch `mapping/_v3_20260915_产业逻辑标签_manual.json`：本节点 desc 时效分层（最新 09 调研结论前置+旧案标 vintage）+ 29 节点客观标签（interconnect_role/ocs_route/inference_latency_fit/mass_production/main_adopter/cpo_ocs_relation）；沙箱干跑 29/29 took_patch·desc 只增不减。promote 命令已贴 Doctor，落地回读+✅ 归 Doctor。
**追记②（2026-09-15 11:30）**: promote 已落地（Doctor 终端 · 备份 bak.20260915_113008）· CC 消费端回读：本节点 desc 最新结论前置 ✓ · 全图标签覆盖 interconnect_role 23/ocs_route 16/inference_latency_fit 8/mass_production 17/main_adopter 8/cpo_ocs_relation 4 · 计数 6314/6958 不变 · 悬挂 0 重复 0。✅ 落签归 Doctor。
**追记③（2026-09-15 · 独立审核二修）**: 未参与实施 subagent 独立审核标签批 PASS_WITH_LIMITS——五异议中两条坐实本批实错：①Feynman desc「外层 OCS 被全 CPO 替代」系过度推断——09-14 帕米尔 OCS 调研原文「英伟达 scale-up 将采用 CPO 加 OCS 组合·机柜内并存·大流量走 OCS」推翻替代说；②LCoS 量产状态「测试研发」与图内 P1 订单节点（Coherent→谷歌 3000 台）相悖。二修 patch `_v3_20260915_产业逻辑标签_二修_manual.json`（6 节点·脚本 --dry-run 全绿）已贴 Doctor，promote 后复审代签。教训：本条目首修由同一实施者自查通过后仍带 2 处实错——**实施者自验不可替代独立审核**（EXP-20260613-001-P 再证）。

## [NOTE-20260915-002] 生益电子 desc 首句「高端高频覆铜板供应商」系拆分残留张冠李戴——归正随标签批 + 华工 800G 同比转述丢限定词

**状态**: ✅ 已修（2026-09-15 标签批+二修 promote 落地 · 未参与实施 subagent 独立审核代签 2026-09-15 · 回读证据：desc 归正 0 残留+华工注记 2026-06-28 口径在盘）
**代签证据（独立审核）**: canonical 实读六处二修全部落地 · 计数 6314/6958 · 悬挂 0 · 备份 bak.20260915_115449 · raw 三原文逐字核对一致（09-14 OCS 调研 / 09-03 光互联调研 / 06-28 华工札记）

**优先级**: 🟡 中

**触发**: 2026-09-15 AI 景气度报告场——给 33 家公司评分时发现 company_Shengyidianzi desc 首句「高端高频覆铜板供应商，产品接近 M6/M7」与主业口径冲突（公司同时有「客户覆盖国内主流服务器和 PCB 厂商」的 PCB 口吻）。

**根因**: 06-19「生益电子拆胜宏」手术把 CCL 边归了生益科技，但 desc 的覆铜板表述残留未清（拆分残留）；web 多源坐实：生益电子（688183）=PCB 厂商（A拆A 上市·生益科技持股 62.5%·上下游不同业竞争），生益科技=CCL 厂商。

**影响面**: 下游消费者把 PCB 厂当 CCL 厂引用（本次评分已规避并标疑）。

**建议修法**: desc 首句归正为 PCB 表述（patch 已含·prop `desc_corrected_20260915` 留痕）。同批另修：company_HGTech 增 prop `note_800g_yoy_base`（+13974% 口径=销售额·无绝对值·基数近零畸高——原转述丢限定词，NOTE-20260718-002 族）。

**预防门禁**: 拆分/合并手术清单加「desc 表述归正」检查项（手术迁移边时同步核 desc 主体口吻）。

**来源**: 2026-09-15 AI 景气度报告场 · WebSearch 多源坐实 · patch `mapping/_v3_20260915_产业逻辑标签_manual.json`

## [NOTE-20260915-003] SiPhOCS 与 WaveguideOCS 同路线双节点并存——合并待 Doctor 裁
**状态**: ✅ 已修复（Doctor 2026-09-17 落签 · CC 代记——2026-09-16 22:23 Doctor 终端 promote 已执行 · CC 沙箱实读复核：canonical 6313/6956 · loser 移除 · aliases/props 并集 · same_route_dup_ref 清 · 悬挂 0 自环 0 · 墓碑+备份在盘 · latest.json 软链直指 canonical · siphocs 卡 18 度）

**优先级**: 🟡 中

**触发**: 2026-09-15 标签批发现：concept_SiPhOCS（硅光子型）与 concept_WaveguideOCS（波导型）描述同一路线（硅光波导 OCS），关键事实重叠（64 端口成熟、6ns 时延、德科立小批量），两节点间无边（is_a/evolves_from 均无）。

**根因**: 不同批次不同语料各自建节点（SiPhOCS 源自 OCS 行业交流纪要 2026-05-03；WaveguideOCS 源自内部学习材料 2026-03-29），入库时未做路线级 dedup（ERR-20260614-001 TPU 双分量同族）。

**影响面**: 路线级检索/评分双源计数；消费者引用任一节点都可能漏另一半事实（如 SiPhOCS 无良率数据、WaveguideOCS 无 SOA 补偿表述）。

**建议修法**: 合并（度高者主 + 墓碑 + props 并集）或建 is_a/同义边——归 Doctor 裁；未裁前两节点已互挂 `same_route_dup_ref` 标签。

**预防门禁**: 路线/技术类节点入库前按「技术路线归一表」查重。

**追记（2026-09-16 晚场 · 6A 实施备好）**: 问答板 6A Doctor 裁合并 → CC 手术脚本 `mapping/_merge_ocs_route_20260916.py`（度高者主=SiPhOCS 11:9 运行时断言 · props 并集冲突键幸存者优先 · aliases/data_sources 并集去重 · 7 边重定向 · 2 边同三元组折叠描述〔rel_WaveguideOCS_Dekeli→rel_Dekeli_SiPhOCS · rel_ocsgate_04→rel_ocsgate_11〕 · loser 节点移除 · 墓碑 `mapping/_tombstones/2026-09-16_ocs_route_merge.json` · 自动备份+前置/后置计数断言+QA 同 promote 门口径）。**沙箱复刻验证全绿**（6313/6956 · 悬挂/自环/三元组重复 0 · 折叠与重定向逐条实读）——promote 命令已贴 Doctor 终端（脚本+wiki 刷新+git 三件）。promote 后 canonical 实读复核+✅ 落签归 Doctor。

**追记②（2026-09-16 深夜 · 独立复验）**: 未参与实施 subagent 在 /tmp 复刻目录实跑复验 **PASS_WITH_LIMITS**——exit 0 · 6313/6956 精确 · 备份 sha256 与原 canonical 字节一致（回滚可靠）· 防重跑四层前置断言实证（已合并后重跑 exit 1 拦）· QA 独立自跑 0 违例。限度项已修：写回 indent 1→2（与 canonical 现行格式一致·git diff 可审）。真实 canonical 维持 6314/6958 未动，执行归 Doctor 终端。

**追记③（2026-09-16 深夜 · promote 已执行）**: Doctor 终端 22:23:40 跑 `_merge_ocs_route_20260916.py` + `wiki_autogen.py --force`——备份 `bak_pre_ocs_route_merge_20260916_222340` 落盘 · 合并 6313/6956（-1/-2）· 墓碑 `_tombstones/2026-09-16_ocs_route_merge.json` 落盘 · wiki 961 卡重建（siphocs 18 度）。CC 沙箱实读复核全绿（上列状态行证据）。孤儿卡 `wiki/waveguideocs.md`（图谱 ID 已消失）git rm 命令已贴。git commit 命令已贴（canonical+墓碑+siphocs 卡）。

**来源**: 2026-09-15 标签批实读 · canonical 两节点 desc/props/边

## [NOTE-20260919-001] kg_merge 的 add 分支返回图与 patch 共享 node 对象（aliasing）——事后改 patch 会改到图里

**状态**: ✅ 已修复（✅ 2026-10-23 修复批验收 · 未参与实施的审核 subagent 落签 · Doctor 问答板批 · 证据：kg_merge.py L170-171 实读 `result["nodes"].append(deepcopy(node))` 一行修复＋NOTE-20260919-001 注释在位 · /tmp 副本进程内 aliasing 探针 5/5 全绿（返回图 node 与 patch node 非同一对象·嵌套 dict 亦非同一对象·diff nodes_added 不变·改返回图嵌套值 patch 侧不变·改 patch 返回图不变——双向解耦））
**优先级**: 🟡 中
**触发**: 2026-09-19 大摩 VR200 机柜 BOM 扩键场——复验者 C 在核「合并语义」时顺带扫出（非本场踩到）。
**硬证据（最小复现，脚本在 /tmp，未动真文件）**: `kg_merge.merge(base, patch, dry_run=False)` 走 add 分支时执行 `result["nodes"].append(node)`（L169-171）——**`node` 未经 deepcopy**，故返回图里那个节点与传入 `patch` 里的是**同一对象**（`is` 为 True）。复现输出：`返回图 node is patch node ? True`；随后在 `patch` 侧改一个键，返回图读到即已变（`{'x': 999}`）。
**对照（无此问题）**: update 分支走 `_merge_node`——`kept_base` 用 `deepcopy(base_node)`、`took_patch` 用 `deepcopy(patch_node)`、props 走深合并，均产生新对象。
**现状影响面**: canonical promote 走 `kg_merge_safe.py`，调用序列是 `merge()` → `save_json()` 一次落盘，**中间不再改 patch**，故当前生产路径安全。风险在**复用**：任何「merge 完再改 patch 对象」或「拿返回图当长期句柄」的新调用方会踩。
**建议修法（待裁）**: ① add 分支补 `deepcopy(node)`（一行）；或 ② 至少在 `merge()` docstring 明写「add 分支返回图与入参 patch 共享对象，调用方不得复用 patch」。
**同族**: 与 `EXP-20260919-001-T` 所记「`merge()` 就地改写传入 patch（`type.lower()` 在 dry_run 判断之前）」是**同一枚硬币的两面**——都是 `merge()` 入参/出参的别名问题。
**来源**: 2026-09-19 大摩 BOM 回填场 · 复验者 C 独立实读 + 最小复现 · 日志 `logs/2026-09-19-大摩VR200机柜BOM核实与回填.md`

## [NOTE-20260919-002] SNAPSHOT-INFO.md 不随回流刷新更新——Stage 1a「刷新于」主判据会系统性误报陈旧（第二次复发）

**状态**: ✅ 已修复（✅ 2026-10-23 修复批验收 · 未参与实施的审核 subagent 落签 · Doctor 问答板批 · 证据：SNAPSHOT-INFO.md 头部停用标注实读在盘——首行「# DVA 快照时点（已停用·以 .dva-fuxi-mirror.json 为准·2026-10-23 标注·NOTE-20260919-002）」＋「回流自 2026-09-18 起改 Codex automation dva-mac 每日增量通道」说明 · 停用前最后一次 bundle 快照历史行（刷新于 20260907T132708Z / bundle sha / 文件数/字节 / 旧版保留）逐字保全〔修法②〕）
**优先级**: 🟡 中
**触发**: 2026-09-19 定时班 `touzhijunjun-perspective-refresh` Stage 1a——`Database/Douyin/SNAPSHOT-INFO.md` 标「刷新于 20260907T132708Z」（距当日 12 天，超 3 天阈值），字面判据应报「镜像陈旧·未回流」；但实读 `.dva-fuxi-mirror.json` receipt 显示 2026-09-18T19:16Z 回流成功、`indexes/watchlist.json` updatedAt=2026-09-18T09:13Z、全账号字幕 mtime=09-18。
**硬证据（实读）**: ① SNAPSHOT-INFO.md 文件 mtime=2026-09-07 06:27——09-16 与 09-18 两次回流（receipt run_id 在盘）均未触碰它；② 文件首行自称「回流刷新自动维护」，与实况不符；③ 09-16 班 `_last_run_note` 已记录同一滞后（「SNAPSHOT-INFO.md 标 20260907（滞后 9 天）」），本班为**第二次复发**。
**根因**: 现行回流路径（dva-refresh / FAILED_PARENT_RECOVERED 自愈链）不更新 SNAPSHOT-INFO.md；该文件最后一次真实刷新停在 09-07 bundle。
**影响面**: 每周定时班 Stage 1a 主判据失真——照字面会把「实际新鲜镜像」误判为「镜像陈旧·未回流」，误导 Doctor 重跑 `dva-refresh.sh`。可靠时点须三源交叉：`.dva-fuxi-mirror.json`（receipt published_at）+ `indexes/watchlist.json`（updatedAt / 各作者 lastUpdatedAt）+ `dy_downloader.db`（aweme create_time/download_time）。
**建议修法（待裁）**: ① 回流脚本补写 SNAPSHOT-INFO.md；或 ② 若该文件已弃用，头部加「已停用·以 .dva-fuxi-mirror.json 为准」标注；或 ③ 班次 Stage 1a 判据改为「SNAPSHOT-INFO.md 与 .dva-fuxi-mirror.json 不一致时以 receipt 为准」。
**同族**: [[通用教训]] G-X110（文档时效两陷阱：文件新不代表内容新）· G-X104（枚举空先当路径错再当无新增——同属「单一判据信不得」族）。**第二次复发 → 应升格通用教训**（升格动作待 Doctor 批）。
**来源**: 2026-09-19 投知君君周更定时班 · 实读 SNAPSHOT-INFO.md / .dva-fuxi-mirror.json / watchlist.json / dy_downloader.db

## [NOTE-20260929-001] `_ASR_MISNAMES` 的**全局字面替换无语境限定**——同一缩写在另一语境是合法术语时被误改（HPC↔HBC）

**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权「修法③已实装」· 证据：kg_ingest.py 实读——`_ASR_MISNAMES` 只留专名型、`_ASR_AMBIGUOUS` 收歧义型〔L588-594 · 新增条目默认入 AMBIGUOUS〕· `_fix_asr_misnames` 歧义型**只告警不改写**、两类都不再写 aliases〔L620-647 · L668「只报不改」〕· canonical 实读 concept_InfiniBand desc 已回「专为严苛高性能计算（HPC）而生」〔节点/边 7211/7809 时点〕）
**优先级**: 🟡 中（写出错值、非静默丢失；但污染的是 canonical 文本层，且**下游消费者读 desc**）
**触发**: 2026-09-29 帕米尔 3 篇批入库，`kg_ingest` 报「ASR 错名闸: 『HPC』→『HBC』」2 处。逐条对源文核——**源文写的是 HPC**（沃格篇：蓝思「重点押注 HPC/算力芯片载板」、京东方「半导体端 HPC、CPO/NPO 光模块同步推进」），产出的 desc 被改成 HBC。
**硬证据（实读）**: ① 机制在 `kg_ingest.py:589` —— `_ASR_MISNAMES = {…, "RDM": "RRAM", "HPC": "HBC", …}`，执行体 `_fix_asr_misnames()`（L602-611）对**整个 `description` 与 `name` 做 `str.replace`**，并把被替换词**追加进 aliases**；② 本批后果 2 处：`concept_LensTechnologyTGVProgress`、`concept_BOETGVDualTrack` 的 desc 被改 + 各自多出一个 alias `HPC`；③ **二阶后果**：该 alias 随即被「撞名闸」当命中键，把这两个节点与 `concept_InfiniBand` 判成「疑似同名」——**错值又被下游闸当成信号**；④ **canonical 存量 1 处**：`concept_InfiniBand` desc 现为「专为严苛高性能计算（HBC）而生」，InfiniBand 对应的应是 HPC（High Performance Computing）——**成因未逐批回溯**（本批未改该节点 desc，只被别名字段牵出）。
**根因**: 判据**本身有出处**——本条同族既有条目（本文件 L631「分层归因」）记的 ASR 层错误就含「英文缩写（RRAM→RDM、**HBC→HPC**、Tb/TB）」，即「源说 HBC、产出写成 HPC」确有其事。⇒ **错的不是判据方向，是把一个语境相关的改写做成了全库无条件的字面替换**：`HPC` 在 Qualcomm 语境确实该是 `HBC`（图内 `concept_HBCQualcomm`／`HBC3DStackingArchitecture`／`HBCLPDDRIntegration` 等 7 处**是合法术语**，实测未误伤），而在高性能计算语境 `HPC` 就是本字。**同一缩写在两语境下指两个不同实体**，字面替换无判别力。
**影响面**: ① 写入端的 desc 文本；② aliases 被污染后**反向触发撞名闸**，制造假阳性合并信号（本批 9 处撞名里有 2 处即此）；③ 该闸在 `add_nodes`/`update_nodes`/`add_edges` 三处都跑。**同类风险面**：`_ASR_MISNAMES` 另有 `RDM→RRAM`、`ETS托卡马克→BEST`、`易算→亿算` 等 20 余条，**凡「错名」本身也是一个合法词/缩写的都同病**（未逐条普查，未核）。
**建议修法（待裁，三选一）**: ① **删表项**——最小改动，代价是 Qualcomm 语境的 HBC↔HPC 又回到靠 LLM 自觉；② **加语境限定**——替换仅在该节点 id/name/邻近词命中语境词表（如 Qualcomm/HBC 族）时生效；③ **改写保留**——desc 原文不动、只登记「疑似错名」提示，把判定交人。**倾向 ②**（保方向、去误伤），但**②要求引入语境词表**，属功能新增 ⇒ 归 Doctor 裁。**未修代码**。
**本批处置（已完成，不代签）**: canonical 未被触碰（promote 被第 15 项闸拦停）。batch 候选件上已复原 2 处为 HPC、摘除误加 alias，并**顺带订正 canonical 存量 1 处**（`concept_InfiniBand` HBC→HPC）——**随本批 promote 一并生效，届时请确认**。全程留痕于候选件 `metadata._meta_cc_qa_20260929_3pian`。
**同族**: 本文件 L631（ASR 分层归因 · 本条是其**修复器侧**的镜像缺陷：归因对了、修复器做过头）· [[通用教训]] G-X191（配置字段语义由消费它的那一段决定）· G-X208（grep 命中关键串 ≠ 现行在场——本条的二阶后果正靠「命中即信号」放大）。
**来源**: 2026-09-29 帕米尔 3 篇批（量检测／先进封装／沃格TGV）· `kg_ingest.py:581-621` 实读 · 源文与产出逐条对读 · 候选件 `mapping/行业知识图谱_v2_20260929_124425_3篇.json`

## [NOTE-20260930-001] 节点 id 里嵌着**已修正的错名**——检索会命中一个名实不符的节点

**状态**: ✅ 已验收（2026-09-30 立 · 复核 VV《OCS 技术演示文档》时顺带实读发现 · **Doctor 2026-09-30「修掉」已实施**）：`concept_TPUv8tBoardflyTopology` → **`concept_TPUv8t3DTorusTopology`**，旧 id 入 aliases ＋ `_renamed_from`，边 `rel_product_GoogleTPUv8t_concept_TPUv8tBoardflyTopology` 端点同步改（**边 id 留旧**，沿 FIX-20260625-001）；节点数组位置未动。备份 `…bak_surgery_polatis_tpu_20260930_234815` · 墓碑 `mapping/_tombstones/2026-09-30_polatis_tpu_fix.json` · 留痕 `metadata._meta_surgery_polatis_tpu_20260930_234815` · 读盘复校：悬挂/自环/非法 type/同三元组 全 0 · meta 计数自洽 · 结构零丢失。**⚠ 实施者自验、未独立复验——✅ 落签归未参与实施的审核者。** **✅ 落签（未参与实施的审核者 · 独立核验后自主落签 · 2026-10-02）**：实盘重放（备份对拍，全部自行读盘、未采信条内结论句）——BK1「…bak_surgery_polatis_tpu_20260930_234815」**6476/7154** → BK2「…bak_surgery_pass2_20260930_235602」**6476/7153**（两件均在盘于 `mapping/`），差异恰为改名集：旧 id 节点删／新 id 节点增（除 id／aliases／`_renamed_from`／`_renamed_at_utc` 四键外与旧节点**逐字段全等**，数组位次 **682 不变**）；边 `rel_product_GoogleTPUv8t_concept_TPUv8tBoardflyTopology` 变的是 **source** 端点（该边 2026-05-16 relabel 已 swap，故非 target）且**边 id 留旧**；现 canonical 旧 id 零 id 命中，字面仅存留痕位（aliases／`_renamed_from`／边 id／边 `_meta` 史值／边 `_meta` pass-2 注记 `from`／meta log，共 6 个字段）；结构四查（悬挂／自环／非法 type／同三元组）全 **0**；wiki 全树旧节点 id／旧边 id 命中 **0**，`Boardfly` 命中共 **9 件全部指 v8i**、无一张挂 v8t（条内「8 件」系回刷时点值）。⚠ 本签核范围＝**手术对象级**：canonical 其后经 10-01/10-02 他人批次（+587 节点／+496 边、零删除）推进，条内 6476/7153 系**手术时值、非现值**（本签核时实读 **7063/7649** · 2026-10-02 07:35 PDT，canonical mtime 07:23:51）。（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：canonical 实读 7211/7809——`concept_TPUv8t3DTorusTopology` 在盘·旧 id 零 id 命中·aliases 留旧 id·边 id 留旧且端点已同步）
**优先级**: 🟢 低（name/desc 均正确、不影响呈现；但 id 是检索面，会把查「Boardfly」的人引到一个讲 3D Torus 的节点上）
**触发**: 2026-09-30 复核外部技术文档时，把文中「训练型 8t 用三维环面／推理型 8i 用 Boardfly」与图内对拍。
**硬证据（实读）**: `concept_TPUv8tBoardflyTopology` —— **id 含 `Boardfly`，name 却是「TPU v8t三维环形网络拓扑（3D Torus）」**，desc 亦通篇讲 3D Torus。同图另有正确节点 `concept_BoardflyTopology`「Boardfly网络拓扑（TPU v8i专用）」＋ `product_GoogleTPUv8i.properties.network_topology_current = "Boardfly"`、`product_GoogleTPUv8t.properties.network_topology_current = "3D torus"` ⇒ **两处独立自证 name 侧为真、id 侧为误**（Boardfly 是 8i 的，不是 8t 的）。
**根因（推断，未回溯）**: 建节点时先按「8t 的拓扑＝Boardfly」命名，后续按公开资料订正了 name/desc，**id 未跟改**（沿本仓「边 id 留旧」惯例的误用——该惯例是给**边**留痕用的，套到**节点 id** 上就变成活着的错名）。
**影响面**: ① 全文检索／别名归一命中该节点；② 与本仓 id 前缀治理、`check_id_consistency` 系谱相关；③ 同族风险未普查（其他节点 id 是否也嵌了已订正的错名，**未扫**）。
**建议修法（待裁）**: 改名 `concept_TPUv8t3DTorusTopology`（或 `concept_TPUv8tTorusTopology`），旧 id 入 aliases 可回溯，边端点同改；**须先确认无外部消费者按 id 引用**。
**同族**: 本文件 L819（id 前缀与 type 双轨）· 2026-09-29 批 `concept_CoWoSLPanelLevel` 同型（id 错名、由独立复验逮出）。
**来源**: 2026-09-30 OCS 演示文档复核场 · `mapping/行业知识图谱_完整数据库.json` 四节点实读对拍

## [NOTE-20260930-002] 同一实体在**多个节点上挂互斥属性**——两条路线叙事各自自洽、合起来不可能同时为真

**状态**: ✅ 已验收（2026-09-30 立 · 由未参与实施的独立审核者实读发现 · **一真错 + 一疑误** · **Doctor 2026-09-30「修掉」已实施**）：`company_Polatis` **归压电族**——name 改 `Polatis（压电光束偏转型OCS，HUBER+SUHNER旗下）`、desc 重写为压电 DirectLight 光束偏转＋凌云光代理、摘除 `Thales Polatis`/`泰勒斯Polatis` 两条别名、加顶层 `_corrected_20260930`（含改前全文）；`concept_MechanicalOCS` 摘除误挂 alias `Polatis OCS`；**删除误挂边 `rel_company_Polatis_concept_MechanicalOCS`**（全文入墓碑），正确的 `rel_company_Polatis_concept_PiezoelectricCeramicOCS` 保留。canonical **6476/7154 → 6476/7153**。备份/墓碑/留痕同上条。**⚠ 实施者自验、未独立复验——✅ 落签归未参与实施的审核者。** **⚠ 同族第三处未修（新发现，不属本次两条）**：`concept_PiezoelectricOCS` **节点内自相矛盾**——desc 写「切换速度 **10ms**」而自身 props 另有 `switching_time_us_undated: "10-100微秒"`（与 `switching_delay_ms_undated: "几毫秒"`、`switching_speed_current_ms: 10` 并存），差 100–1000 倍；**取值须先定口径**（判断性）⇒ 未擅动。（⚠ 2026-10-23 消化订正：该第三处已随 10-02 批修——canonical 实读 `switching_speed_current_ms`=25、旧『10-100微秒』值已撤〔props `switching_time_note_undated` 记「旧值一手侧零支持，2026-10-02 撤」〕、desc 已改 25ms 数据表口径） **✅ 落签（未参与实施的审核者 · 独立核验后自主落签 · 2026-10-02）**：实盘重放（同上备份对拍 ＋ 墓碑／手术脚本／`_health` 逐一在盘核）——BK1→BK2 结构化 diff **恰为声称集、零夹带**：`company_Polatis` 仅 name／description／aliases／`_corrected_20260930` 四键变（改前值与 BK1 逐字相符，`Thales Polatis`／`泰勒斯Polatis` 确已摘除）；`concept_MechanicalOCS` 的 `Polatis OCS` alias 已摘；误挂边 `rel_company_Polatis_concept_MechanicalOCS` 不在 edges 集合（墓碑 `dropped_edges[0]` 与 BK1 原边**深度相等**），`rel_company_Polatis_concept_PiezoelectricCeramicOCS` 在盘；墓碑 `schema`=**1**（int），其 before／after 块与 BK1／现盘逐字相符（手术脚本 2 件在盘，pass2 一件自 `/tmp` 落 `mapping/`）；pass-2 四项经 BK2→现盘**隔离实证**——该 3 节点＋1 边在此区间**仅** `updated_at` → 2026-09-30（边另加 `_meta.id_renamed_20260930`），无他变；结构四查全 **0**；wiki 全树 `泰勒斯`／`Thales`／`机械臂光纤重排` 命中 **0**（该三词在 canonical 内仅存于 `_corrected_20260930`／`_alias_removed_20260930` 留痕字段）。未申报 **1 处（良性留痕）**：`concept_MechanicalOCS._alias_removed_20260930` 条内未逐字声明；⚠ `_health.json` 现读 **7063/7649 · overall=ok**（随 canonical 推进；条内「现值 6476/7153」为手术时值）。（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：canonical 实读 7211/7809——company_Polatis 压电归族在盘〔name/aliases/`_corrected_20260930`〕·误挂边已删·wiki 全树「泰勒斯/Thales/机械臂光纤重排」零命中）
**⚠ 误挂溯源（复验方定位）**：「泰勒斯」**全库只有一处来源**——`raw/Obsidian Industrial/OSIC 2026-OCS.md` L162-166「### 3. 机械光开关方案 / 代表：Polatis（泰勒斯旗下）」。而同一节点的另一条 P1 源（`2025.11.25-帕米尔研究：OCS产业链深度解读.md` L85）**本来就写对**：「凌云光…主要代理 Polatis 的**压电陶瓷**光开关产品」⇒ **库内两源冲突，一手证据判在压电侧**。**同族教训**：多源入库时，同一实体的**互斥属性**缺跨节点校验（本仓闸门只管重复节点，不管属性对撞）。

**优先级**: 🟡 中（消费端读到哪条取决于命中哪个节点／哪条边，属「结果不可复现」类）
**触发**: 2026-09-30 复核外部文档时查 `company_Polatis`，顺带对读同族节点，发现三条互斥记载。
**硬证据（实读 canonical）**: ① `concept_PiezoelectricOCS`（压电陶瓷型OCS光开关）desc 写「**Polatis 选用此路线**」、`mass_production: 测试未量产（Polatis小规模）`；② `concept_MechanicalOCS`（机械光开关型OCS）aliases 含 `Polatis OCS`、desc 写「采用**机械臂重新排列光纤**…切换时间为**分钟级**」；③ `company_Polatis` name 直接写成 `Polatis（**机械光开关**，泰勒斯旗下）`、desc「代表**机械臂光纤重排**路由技术路线，产品切换时间为**分钟级**」。⇒ ①②③ 对「Polatis 属哪条路线／切换时间量级」给出**不可兼容**的答案（压电光束偏转 vs 机械臂重排光纤；亚毫秒级 vs 分钟级）。
**独立佐证（外部一手）**: Polatis 自署资料为**压电**——产品数据表（HUBER+SUHNER 7000n）逐字 `uses Polatis' patented, highly reliable **piezoelectric DirectLight beam-steering** technology`；Polatis 作者署名的 EU DISCUS D6.5 交付件逐字 `combining patented **piezoelectric actuation**` ＋ `opposing 2-D arrays of fibre-pigtailed collimators are individually steered by **piezoelectric actuators** via a low-stress flexure pivot`。⇒ ②③ 的「机械臂重排光纤／分钟级」与一手资料不符。
**同族第二处（归属疑误）**: `company_Polatis` name 的「**泰勒斯旗下**」——HUBER+SUHNER 2016-05-31 公告收购 Polatis；polatis.com 联系邮箱为 `info.polatis@hubersuhner.com`；其产品页页脚署名 huber-suhner。⇒ 「泰勒斯旗下」疑为误挂（**⚠ 未穷尽回溯泰勒斯是否曾持股**，故记「疑误」不记「实错」）。
**根因（推断，未回溯）**: 同一实体被不同批次分别建/挂在两条路线族下，**各批只看自己那篇源文**，缺跨节点互斥校验；本仓现有闸（同三元组、撞名、span、schema）**都不校验「同一实体的属性是否互斥」**。
**影响面**: ① 检索「Polatis 切换时间」会拿到分钟级，检索「压电 OCS」又拿到 Polatis——**同一事实两个答案**；② 若下游（龙鱼/白泽/风险日报）按边遍历，取到哪条取决于路径；③ 同型风险**未普查**（其他跨族实体是否也这样，未扫）。
**建议修法（待裁）**: ① 定 Polatis 的**唯一路线归属**（一手资料支持「压电」），另两处改挂或加限定；② `company_Polatis` name 里的「泰勒斯旗下」需核后订正或摘除；③ **机制层**：考虑加一条「同一实体跨族属性互斥」检查（与既有「同名实体闸」互补——那个查重复节点，这个查**属性对撞**）。
**本批未动**: 未改 canonical 任何字段（只读审计）。外部文档方面，VV 的《OCS 技术演示文档》**未沿用**「泰勒斯」与「分钟级」表述，未被污染。
**来源**: 2026-09-30 OCS 演示文档复核场 · 独立审核者实读 `mapping/行业知识图谱_完整数据库.json` ＋ Polatis/HUBER+SUHNER 一手页与 PDF

### 2026-09-30 pass-2 补齐（承未参与实施的独立复验 6 条 · 判 PASS_WITH_LIMITS）

> **⚠ 排布订正（2026-10-01）**：本节原先被插在本条 `**状态**` 字段**中间**，致条目自身的 `优先级/触发/硬证据…` 字段一度挂在本节之下。已按正确顺序重排——**内容一字未改，只动位置**。

复验结论：**手术对象级完全干净（未声明改动 0 条、12 条声称逐条成立）**，限项全在留痕/惯例层。已逐条补：
① **边 `_meta` 加 `id_renamed_20260930` 注记**——旧 id 还残留在 `_meta.relabel_2026_05_16.correct_source`（2026-05-16 当日值），**按「改引述＝篡改记录」保留原值、只加注记**，不改历史；
② **补 `updated_at` 4 处**（三个被触及节点 ＋ 1 条边）→ `2026-09-30`（沿本仓批次惯例：touched 即标手术日；此前 09-24/09-26/09-29 批分别为 379/52/271 个节点，本刀原为 0）；
③ **墓碑 `schema` 对齐**为 `1`（原为我自造的 `yuantu_surgery_tombstone_v1`）；**⚠ 该行初写「同批 6 件皆 schema:1」为计数笔误，实为 9 件，承独立复验逮出后已在墓碑内订正**；
④ **`_health.json` 补盖章**（承 `scripts/write_health.py`）→ 现值 **6476/7153 · overall=ok**；⚠ **连带修掉 09-29 promote 也漏刷的那次**（该件此前停在 09-26 的 6449/7118）；
⑤ **落手术脚本** `mapping/_surgery_polatis_tpu_20260930{,_pass2}.py`（沿 `_surgery_pop_meta_20260924.py` 先例；此前只在 /tmp，可追溯性弱）；
⑥ **订正本仓一处措辞说满**：我原写「全图无残留悬挂引用」——**图完整性确无问题，但旧 id 字面残留 5 处**（aliases／`_renamed_from`／边 id／边 `_meta` 历史值／meta log）。⇒ 正解措辞＝「**无悬挂引用；残余旧拼写属留痕或惯例**」。
另复验方两条独立佐证（**未采信我的转述、自行回源**）：F1 前提经 SemiAnalysis InferenceX 词条「TPU 8t, the training chip, keeps the 3D torus. TPU 8i … switches to Boardfly」证实；F2 经 Polatis 6000n 数据表 ＋ EU DISCUS D6.5 ＋ H+S 收购公告证实，且**英文/中文双向检索「Polatis 曾属泰勒斯」零命中**。

### 2026-10-01 pass-3 · wiki 回刷（承第二轮独立复验 · 判 PASS_WITH_LIMITS）

复验结论：**数据全数干净**（canonical 差异恰等于宣称、零未声明改动、wiki 是 canonical 的忠实投影、旧术语零残留）。**限项＝一处自述口径缺陷，且该缺陷已由复验方证伪**：
**⚠ 实施者自曝一处推断错**：我曾称「`--force` 使 987 张卡改动的**只是** `_生成时间` 行」，依据是「那些卡的源节点本次一个没碰 ⇒ 内容不可能变」。**该推断不成立**——复验方走 `.git` 对象库物证路径（自写 zlib 解析、未跑任何 git 命令）实测：**79 张有内容级改动**（905 张仅盖戳、3 张新建）。**错因**：该推理默认 **wiki 树与 canonical 同步**；事实上**树自 09-24 起就没回刷过**，09-26/09-29 两批的图变更一直躺在盘上 ⇒ 那 78 张是**补课**（把积压漂移补齐）、另 1 张是我手术的邻卡 `piezoelectricocs.md`。⇒ **教训：「源未变 ⇒ 派生物不可能变」只在「派生链单次且同步」时成立；存在积压时该推理失效。** 该错已在报告与本节订正，**无数据危害**（全 989 张与现盘字节全等，可证无一处手工拼补）。
**pass-3 实质动作**：按**正式生成链**点名重出两张低于阈值的孤儿卡——`python3 wiki_autogen.py --force concept_MechanicalOCS company_Polatis`（生成器支持按 id 点名，`if args: targets = args`），**未手工拼补**。回读：两卡与 canonical 一致；**全 wiki「泰勒斯」/「Thales」/「机械臂光纤重排」/旧边 id/旧节点 id 命中数全为 0**；`Boardfly` 命中 8 件**全部指 v8i**，无一张挂给 v8t。**同批另登记 `[NOTE-20261001-001]`。**
**终态**：canonical **6476/7153** · 悬挂/自环/非法 type/同三元组 全 0 · 备份两件（`…bak_surgery_polatis_tpu_20260930_234815`、`…bak_surgery_pass2_20260930_235602`）· 墓碑 1 件（＋1 件 typo 备份）· 手术脚本 2 件 · wiki 回刷 989 件 · tmp 残留 0。
**⚠ 各轮均由实施者自验或自报；✅ 落签仍归未参与实施的审核者——pass-2 已过独立复验、pass-3 尚未过第二轮复验。**

## [NOTE-20261001-001] wiki 生成层三处结构缺陷——**slug 撞名静默覆盖** · 孤儿卡永不刷新 · 生成器只写不删

**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：wiki_autogen.py 实读——slug() 保留类型前缀〔L104 · L116「改为保留前缀」〕· check_slug_collisions() 撞名 fail-closed sys.exit(2)〔L124 · L459-465〕· new_card_guard() 无参新件数异常 sys.exit(3) 拦在写盘前〔L139 · L447-454〕· demote/archive 移入 wiki/archive/demoted_<date>/ 并写 _INDEX.md＋_redirects.json.moved〔L214 · L229 · L266 · L522〕· wiki/_redirects.json 实读在盘〔keys=_meta/map/moved · moved 7 条〕· 「`_生成时间` 记写入时刻而非内容变更时刻」语义保留为文档化口径（消费端判新鲜度仍须另找判据））
**⇒ 2026-10-02 现状订正（本场实读 · 非 ✅）**：**第 ① 条已实装**——`wiki_autogen.py` 现文含 `slug()` 保留类型前缀（L87）＋ `check_slug_collisions()`（L107 · 撞名 `sys.exit(2)` L306）＋ `new_card_guard()`（L122 · 无参新件数异常 `sys.exit(3)` L295 · 拦在任何写盘之前），三处调用点 L290/300/307 实读在盘；真值 **5 组／10 节点**撞名已修名并落 `wiki/_redirects.json`。**第 ② ③ 条仍未动**（降度／退役卡未立常态化规则 · `_生成时间` 仍记写入时刻而非内容变更时刻）⇒ 归 Doctor 裁，已列 **2026-10-02 问答板第 4 题**。故本条状态由「三条待修复」订正为「**① 已修待验**（实施者自验，✅ 落签待独立验证）· **②③ 待裁**」。
**优先级**: 🟡 中（不伤 canonical，但 **wiki 是消费者面**；影响是「查不到」与「查到旧值」）
**触发**: 2026-09-30 手术后按常规跑 `wiki_autogen.py --force` 回刷消费者面。
**硬证据（实读/实算）**:
1. **slug 撞名 → 静默覆盖（26 组）**：`wiki_autogen.slug()`（L87）**剥掉类型前缀**后小写化，故「同主体、不同 type」的两个节点塌成同一文件名，后写者覆盖先写者、**无任何告警**。全图实测 **26 组**，例如 `ymtc.md` ← `company_YMTC` ＋ `concept_YMTC`；`faradayrotator.md` ← **三个**节点（material/product/concept）；另有 `smee / moorethreads / huatiantechnology / tsvcmp / xrayinspection / hbf / fau / shufflebox / carriercopperfoil / inpsubstrate / emllaser / glasssubstrateyieldcurrent …`。⇒ 26 组里每组至少一个节点**在 wiki 面无卡**。**本次 `--force` 候选集 988 个节点最终只写出 987 个文件**，差 1 即此机制（`company_SMEE`/`concept_SMEE`）——**根因既有，非本次引入，但是本次把它暴露了**。
> **⚠ 订正（2026-10-01 · 实施 A′ 时实核逮出，原句保留）**：本条的「**26 组**」**不实**——那个数是我**自己手写了一个 slug 函数去模拟生成器**、而那版**多吃掉下划线**（`material_InP_Substrate`→`inpsubstrate`）所致，多出的 **21 组全是假撞名**（`faradayrotator`/`carriercopperfoil`/`inpsubstrate`/`emllaser`/`tsvcmp`/`hbf`/`fau`/`shufflebox` 等均属此类，生成器真身**保留下划线**→`material_inp_substrate`，根本不相撞）。
> **真数（逐字照抄生成器改前的 `slug()` 复算）＝ 5 组 / 10 个节点**：`moorethreads ← [company_MooreThreads, concept_MooreThreads]` · `smee ← [company_SMEE, concept_SMEE]` · `ymtc ← [company_YMTC, concept_YMTC]` · `hongfucheng ← [concept_Hongfucheng, company_Hongfucheng]` · `huatiantechnology ← [company_HuaTianTechnology, concept_HuatianTechnology]`。
> **根因其实有两条**：① 剥 `^(concept|company)_` 前缀（我原先只说了这条）；② **小写化 ⇒ 大小写不敏感**——第 5 组正是靠这条才撞上（`HuaTianTechnology` vs `HuatianTechnology`，两个**来源不同**的写法）。
> **教训（可升格通用教训）**：**模拟/复刻一个函数以统计它，必先 import 真身或逐字照抄**——我凭印象重写了一遍，结果把一条治病的判据（5 组）夸成 26 组，且该错数已随本条流出到问答板与多份报告。⇒ 与 `G-X189`（订正文字＝新的断言）**同族**。

2. **孤儿卡永不刷新（1273 张 · 其中 175 张已漂移）**：生成器只写不删、且阈值为**度 ≥4**（`--min-degree`，默认 4）。实测有卡但节点度 <4 者 **1273 张**（占全 wiki 2305 的 55%）；用现盘 canonical 全量重出后对拍 ⇒ **175 张（13.7%）内容已漂移**（关系区显示旧节点名如 `WinWay Technology`→`穎崴科技`、desc 未收新批次增量、属性表缺新增字段、`曾·` 前缀残留）。**本次只点名重出了 2 张**，**其余 174 张漂移未动**。
3. **`_生成时间` 不能当内容新鲜度用**：该行记的是**文件写入时刻**，不是**内容变更时刻**。本次 `--force` 使 987 张卡的这一行全部变成 2026-09-30，**其中 79 张确有内容级改动、905 张只是重新盖戳**。⇒ 任何以「卡上日期」判「内容是否新鲜」的消费端都会误判（同族 `G-X193`）。
**根因**: 生成器把「节点」当作卡的唯一键，而文件名空间是**按 slug 压缩过的**——压缩不可逆（丢类型维度），既造成撞名覆盖，也使得「节点退役/降度」后旧卡无人回收。**本仓现有闸（同三元组、撞名、span、schema）都在 canonical 层，对派生的 wiki 层零覆盖。**
**影响面**: ① 26 组里每组至少一个节点在 wiki 面**不可检索**；② 1273 张孤儿卡可能长期给出**与 canonical 不一致的旧值**（本次 175 张实证）；③ 消费者 `consumers/龙鱼五力/` 的**冻结批次产物**内嵌旧术语（如「Polatis（机械光开关，泰勒斯旗下）」）——经核**引擎活读路径 `batch_out/latest.json` 未命中旧术语**，故**不构成活引用**，属历史快照，按「历史记录不改」豁免。
**建议修法（待裁）**: ① `slug()` 保留类型前缀（或撞名时加类型后缀）＋ 冲突即 fail-closed 告警（**最小改动、消灭覆盖**）；② 立「降度/退役卡」处置规则——归档或标记 stale，而非静默留存；③ 回刷范围与触发只归「构建链」——本次 `--force` 暴露出**回刷是手工偶发的**，图变了卡不一定跟着变。**三条均属功能新增，未擅动。**
**同族**: `[NOTE-20260930-001]`（id 误名 · 同为「压缩/继承导致的命名收敛」）· `G-X193`（自指指标）。
**来源**: 2026-09-30/10-01 渊图手术与 wiki 回刷 · 独立审核者自写 zlib 解析 `.git` 对象库取改前版本对拍（未跑任何 git 子命令）+ 全量重出对拍

### 追记（2026-10-01 · 实施 A′ 期间的一次自伤，已全数还原）——**生成器没有「试跑沙箱」**

**发生了什么**：实施 A′ 第一步改完 `slug()`（改为保留类型前缀）后，我写了个 N/P 测试，其中一条想验「撞名时生成器 exit 2」。我给它传了环境变量 `WIKI_TEST_ROOT=<临时目录>`——**但脚本根本不读这个变量**，子进程于是以真仓为 cwd 跑了**无参**的 `wiki_autogen.py`。因新 `slug()` 与盘上旧名不再匹配，`existing_wiki_ids()` 判「都不存在」⇒ **新建 783 张带前缀的新卡**（wiki 顶层 2305 → 3088）。**已全数还原**（差集＝783，逐件断言「均为 30 分钟内新建」，删除后回到 2305；无参路径遇已存在即 skip，故**原 2305 件一件未被覆写**，零信息损失）。
**根因（真缺陷，非仅手误）**：`wiki_autogen.py` **没有 root/base 覆盖参数**，也没有 dry-run；它的一切路径都由 `BASE = <脚本所在目录>` 硬定。⇒ **无法在临时库上安全试跑**，任何「跑一下看看」都直接作用在真仓。
**预防门禁（待裁，三条任一即可封堵，我未擅改）**：① 加 `--root <dir>` 或读 `WIKI_ROOT` 环境变量（最小改动，让试跑成为可能）；② 无参路径加**「新件数异常」fail-closed**——未经 `--force` 而要新建 >N 件即中止并报数（本次即会当场拦下）；③ 把「改 `slug()` 与改名」**强绑为同一操作**（改函数即须同批改名，否则必然新旧并存）。
**⚠ 连带发现（同根第二形态）**：`slug()` 一改，**在改名完成前跑任何一次生成器都会造成「新旧两套卡并存」**——无参路径会按新名新建、旧名原地不动。这条在 A′ 实施期间是**活的**，实施顺序必须钉死。
**顺带订正本条上文两处**：① 前文写「`slug()` 剥掉**类型前缀**」——**不准确**，实读 L87-91 只剥 `^(concept|company)_` **两个**前缀（故 metric_/product_/… 本就带前缀、不受影响，这也是「本就带前缀的 458 件不动」的原因）；② 前文称引用面「287 处」——**绝大多数（271 件）是 `graphify-out/cache/` 语义缓存**（可再生、非消费者）；剔除缓存后**真引用仅 11 件**，且逐件查过全是历史脚本／历史札记／打包快照，**无任何活代码按 wiki 文件名读取**（唯一功能性读者是生成器自己，用同一 `slug()` 双侧比对、自洽）。
**来源**: 2026-10-01 A′ 实施现场 · 差集断言与 mtime 复核 · 还原后计数回 2305/2501

**补记（2026-10-01 · 承交叉复核者指出「未见于任何留档」）**：同批我的**对照测试**（`--force --max-new 0`）除新建外**还覆写了 205 张已有卡**（`--force` 分支遇 `dest.exists()` 仍写）。核实结论：**205/205 与用生成器重算逐字节相同 ⇒ 零内容漂移**，唯一变化是 `_生成时间` 由 09-30 变 10-01。**危害**：该行记的是**文件写入时刻**、不是内容变更时刻，故这批「重盖章」会让**任何以卡上日期判内容新鲜度的消费端误判**（与本条 bullet 3 同源）。⇒ 处置：不改回（改回＝再写一次，同病），但**登记在案**；日后若要让日期可信，须改生成器让它只在内容变化时才更新该行。

## [NOTE-20261019-001] batch 漏建主角公司节点——metric 成孤儿 + 竞争边错挂产品

**状态**: ✅ 已修复（2026-10-19 独立验收 PASS_WITH_LIMITS · 代签者=未参与实施的审核 subagent · 授权=Doctor 2026-09-01 常设授权「事实性修复由未参与实施的 subagent 独立验收后代签」· 证据：复验报告 A-I 全过——Cesiyi 节点字段/四边方向/补录 stock_code 实读在盘）
**优先级**: 🟡 中
**触发**: 2026-10-19 帕米尔五篇批 QA——电科思仪篇（全文主角=电科思仪）batch 产出里**没有公司节点**，只有孤儿 `metric_CesiyiVNARevenue2025`（0 边）；「鼎阳挑战电科思仪」的 competes 边被挂到 `product_67GHzVNA` 上（company competes product，类型错位）。
**根因**: LLM 对「通篇主角公司」漏建公司节点（可能因 node_reference 主题过滤后未把公司本体列为候选），却按依赖关系建了它的 metric 与竞争边——结构闸（悬挂/type/三元组）全查不出：边端点存在、类型合法，唯独**语义上缺了主角**。
**影响面**: 下游 kb 检索/公司卡聚合查不到电科思仪；metric 无 measured_by 宿主；竞争关系错挂在产品上。
**修复**: 补建 `company_Cesiyi`（301689.SZ · web 核实上市事实）+ 边重指/改 id + 补 measured_by/supplies 2 边（手术脚本 `outputs/surgery2_pamier5_20261019.py`）。
**预防门禁候选**: ① 沙箱 QA 增「孤儿 metric」检查——metric 节点须至少有 1 条 measured_by 边连 company（或允许的宿主类型），0 边即报；② 「主角公司检查」——batch 日志的「新节点 N」里若某篇 title 主体公司名未出现在新/存量 company name/aliases 中，QA 提示人工核（启发式，非硬闸）。
**来源**: 2026-10-19 帕米尔五篇批入库 QA 场（手术修复 · 核实札记 `raw/核实/2026-10-19-帕米尔五篇批QA核实札记.md` §三）




## [NOTE-20261021-001] market_signal 空壳标签 41 个——键在场、categories 空，星空信号层计数含空壳

**状态**: ✅ 已修复（2026-11-01 Doctor Q6 裁『摘空壳键』· 41 键已摘 · 备份+复验留痕 · 未参与实施的审核者代签）
**优先级**: 🟡 中（不伤 canonical 结构，但空壳带 market_signal 键，下游按类次过滤/展示时可能当作无类别信号）
**触发**: 2026-10-20 深夜→10-21 凌晨市场信号补打标签专场（canonical 手术 239f4311…→72c5942e…）收尾盘点遗留；挂账原文先引本编号（logs/2026-10-20-渊图星空NewlyEmerged与日期滑块.md 遗留节 · 决策记录 2026-10-21 条），条目本体本轮补登。
**硬证据（实跑 · 2026-10-21 04:2x PT）**: canonical `Database/行业研究/mapping/行业知识图谱_完整数据库.json` 实读——sha256 `72c5942e0f8ae63a…` · 7211 节点 / 7809 边；带 `_meta.market_signal` 的节点 **211** 个，其中 `categories` 空或缺 **41** 个（样本：`concept_GlobalTGlassDemand` · `concept_MiddleEastEnergyRisk` · `concept_AluminumGlobalDeficit2026` · `concept_TSMCLeadingEdgeConstraint`）；categories 非空 **170** 个（= 05-17 存量有效标注 + 本批新打 107）。
**根因**: 05-17 一次性标注时部分供需语义节点写入 market_signal 键但未填 categories；本批补打只扫 created_at ≥ 2026-09-01 候选（233），存量空壳不在射程。
**影响面**: 空壳节点带 market_signal 键 ⇒ 星空信号层计数（62→158）是否包含空壳未核（本轮未读星空侧消费代码，不推断）；按类次（supply_shock/persistent_imbalance/demand_surge）过滤的下游会看到 categories 空的信号。
**建议修法（待裁）**: ① 按本批打标口径补填 41 空壳的 categories/confidence/reason/method；或 ② 摘除空壳的 market_signal 键（视同未标注）。二选一归 Doctor 裁。
**来源**: logs/2026-10-20-渊图星空NewlyEmerged与日期滑块.md · 渊图/architecture/决策记录.md 2026-10-21 条挂账① · canonical 实读计数（本轮）

**修复注记（2026-11-01 · 未参与实施的审核者落签 · Q6 摘空壳键复验）**：canonical 实读（2026-11-01）——sha256 `f0e7c4eaf4621ab07b9d90f11c8c2cddc5113bd393535a047d6633cddc8bba73` 与裁定对拍值逐位一致 · 节点 7294 / 边 7917 · 带 `_meta.market_signal` 键节点 **170**（= 原 211 − 空壳 41）· categories 空/缺 **0**（170/170 全非空 · 值域 supply_shock 103 / persistent_imbalance 62 / demand_surge 35）· 结构抽查全绿（悬挂边 0 · 自环 0 · 节点/边重复 id 0 · 节点 type 9 类、边 type 11 类全合法）· 备份 `Database/行业研究/backups/行业知识图谱_完整数据库.json.bak_20261101_shellstrip` 在场（实读＝术前快照：211 ms 节点 / 41 空壳 · sha256 `6c3bb7a2…` ≠ 现 canonical）

## [NOTE-20261026-001] kg_ingest update 路径 LLM 生成 created_at 覆盖存量创建时点（批运行日抹除原始创建日期）

**状态**: ✅ 已修复（2026-11-01 功能性验收 PASS · Doctor 7A 指定未参与实施的 subagent 验收 · 闸实读 kg_ingest.py:779-804/调用点 1150 + 单测 6/6 实跑 + 负向注入原值保留 + canonical 6 节点实读原值在位）**优先级**: 🟡 中

**触发**: 2026-10-26 帕米尔十篇批入库独立复验（审核者 a60d574a）批级变更普查——**6 个存量节点 created_at 被改写成批运行日 2026-10-26**：`company_SunaOptoelectronics`（原 05-31）· `company_ChangguangHuaxin`（09-18）· `company_JoulWatt`（09-13）· `company_SilTerra`（07-28）· `product_Huafeng8600`（09-01）· `company_GaokaiTechnology`（09-18）。数据层已由 `surgery2_20261026_pamir10_auditfix.py` 恢复原值（备份 `backups/行业知识图谱_完整数据库.json.bak_surgery2_auditfix_20261026`）。同场另发现：`rel_Zeiss_EUVMultilayerMirror` 被 update 重写时 weight 0.95→0.85 无理由降权（已恢复 0.95/created_at；desc/evidence 保留本批 P1 增量）；`product_Huafeng8600` 与 `company_GaokaiTechnology` 的 name 被 LLM 改动——经原文复核均为**正确修正**（原文即写「高凯科技」），旧名「高凯技术」入 aliases 可回溯。

**根因**: kg_ingest update 路径——LLM 对部分 update 节点/边生成新 created_at=批运行日，合并层顶层字段整体覆盖（与 NOTE-20260815-001 desc 覆盖族同根：update 槽顶层字段无逐字段保护）。同批 304 个 update 中仅 6 个 created_at 被改写 ⇒ LLM 行为不稳定（有时填有时不填），盘查只能靠 promote 前备份 diff 或全量批级普查。

**影响面**: 创建时点被抹——影响「节点年龄」类统计（星空 NewlyEmerged 按 created_at 过滤）、审计追溯；节点若多次被 touch，created_at 持续漂移。本批经独立复验兜住，此前批次是否已存在同类漂移未普查（未知面）。

**建议修法（待裁）**: kg_ingest/合并层对 created_at 加保护（update 槽遇存量一律保留存量值）；边 weight 无理由降权保护可同批。属 ingest 代码功能性修改，归 Doctor 裁。

**来源**: 2026-10-26 独立复验报告限额 L4 · 手术 `surgery2_20261026_pamir10_auditfix.py` · 批前备份 `backups/…bak_pre_promote_20261026_070413` diff（本轮实跑）

---

**验收注记 NOTE-20261026-001 · 2026-11-01 功能性验收 PASS（Doctor 问答板 7A 指定未参与实施的 subagent 独立验收）**

- **① 闸实装（实读代码）**: `kg_ingest.py:779-804` `_protect_stock_fields` 实码；调用点 `kg_ingest.py:1150`（extract_from_file 内，batch/单文件唯一 LLM 产出路径均经此，merge 写回前执行）。存量 id 的 update_nodes 剥 created_at、update_edges 剥 created_at+weight；`kg_merge.py:111-114/137-139`「保留 base 中 patch 未提供字段」使原值在写回时存活。闸后无 created_at 回注面（`_cite_nodes_to_updates` 只产 {id, updated_at, data_sources}；`combine_patches` 的 created_at 属 patch_meta；tushare_ingest 更新槽无 created_at）。
- **② 单测 6/6 实跑**: `python3 -I` 直跑 `tests/test_kg_ingest_stock_fields.py` 6 条断言全过（沙箱补 anthropic stub 仅因缺该依赖）。
- **③ 负向注入自构复现**: LLM 式越界 update（节点 created_at=批运行日 2026-10-26 · 边 weight 0.95→0.85）走真实闸+`kg_merge.merge` → 原值 05-31/0.95/08-16 全保留、合法字段（description/updated_at/evidence）正常写入；无闸反事实同构复现事故（created_at→2026-10-26、weight→0.85），证明闸承重。
- **④ 数据层实读（只读）**: canonical 6 受害节点 created_at=2026-05-31/09-18/09-13/07-28/09-01/09-18 原值在位（均非 2026-10-26）；`rel_Zeiss_EUVMultilayerMirror` weight=0.95 已恢复。
- **残余面（不成缺陷）**: 保护层在 kg_ingest（LLM 唯一入口）；绕过 ingest 直喂 kg_merge/kg_merge_safe 的体外 patch 不受此闸——已核现无此类含 created_at 的生产路径。
- **证据**: 本场 `outputs/accept_kg_ingest_stock_fields_driver.py` 实跑 ALL PASS · exit 0 · canonical 只读未动。

## [NOTE-20261105-001] dedup_check.py 不扫 .md，只对 .pdf/.txt 去重——MD 通道查重恒报「未发现重复」
**状态**: ✅ 已修复（未参与实施的审核者代签 · 2026-11-05 · 判定 PASS_WITH_LIMITS · 三轮复验：FAIL→修→PASS_WITH_LIMITS→修→PASS_WITH_LIMITS）；限制见 NOTE-20261105-009
**优先级**: 🟡 中
**触发**: 2026-11-05 帕米尔 25 篇入库前，`python3 dedup_check.py "兴森"` 报「✅ 未发现重复」，同时显示语料库只有 1 个文件，而 `index.json` 有 764 篇。
**硬证据/最小复现**: `dedup_check.py` 的 `_build_corpus` 只收 `.pdf`、`.txt` 后缀；帕米尔纪要都是 `.md`，不进语料。命中阈值默认 3 个关键词，单关键词查询也不可能命中。
**根因**: 工具写于 PDF 下载阶段，MD 通道（`raw/Obsidian Industrial/`）成为主通道后没有跟进。
**影响面**: `CLAUDE.md` 新研报流程第 1 步对 MD 通道形同虚设，绿灯不代表无重复。实际防重靠 `index.json` 文件名比对，内容重叠靠后续撞名闸。
**建议修法**: 语料加入 `.md` 与 `index.json` 的 title；阈值按查询词数调整；语料为空或过小时明确报警，不报绿。
**预防门禁**: 查重工具报告语料规模与预期不符时，不采信其结论。
**来源**: 2026-11-05 Code 标签会话（读码＋实跑）。

## [NOTE-20261105-002] 手术脚本直写 canonical 绕过第 18 项（及第 12–17 项）——两条正式写盘链之外仍靠使用纪律
**状态**: ✅ 已修复（Doctor 2026-11-05 裁：印章不一致硬拦、附理由可放行 · 第 21 项；一键门支持合并清单 · 未参与实施的审核者代签 · 2026-11-05 · 判定 PASS_WITH_LIMITS · 三轮复验：FAIL→修→PASS_WITH_LIMITS→修→PASS_WITH_LIMITS）；只防疏忽，删印章或伪造印章防不住，见 NOTE-20261105-009
**优先级**: 🟡 中
**触发**: 2026-11-05 GAI 错题本积压场，未参与实施的审核者独立复核 NOTE-20260926-001 时发现。
**硬证据**: 09-26 之后二十余个 surgery/fix 脚本直接 `json.dump`/`write_text` canonical（例：`surgery3_20261027_huafer_caliber.py`、`outputs/surgery_shellstrip_20261101.py`），均不调用第 18 项；`rules/kg_promote.py` 与 `kg_merge_safe.py` 两条正式链已机器强制（`test_gate18_wiring.py` 16/16）。另：`check_caliber_conflicts.py` 命令行 `main()` 不扫图根层；`CLAUDE.md` 质检清单表未列第 16–18 项、L141 写负向测试「7 项」实为 8 项。
**根因**: 手术脚本是一次性直写路径，不经任何写盘链门禁。
**影响面**: 手术批若带非法 `_caliber_` 键或第 12–17 项违规，可落盘不报。
**建议修法**: ① 手术脚本模板写盘前统一 `import check_caliber_conflicts` 跑 `check()`＋`check_graph_root()`；或 ② 规定手术直写改走 `kg_merge_safe`。CLI `main()` 补图根层扫描；CLAUDE.md 表订正（事务性，可直接做）。
**预防门禁**: 新手术脚本落盘前手工跑 `python3 rules/check_caliber_conflicts.py`。
**来源**: 2026-11-05 审核者 subagent 复核报告（NOTE-20260926-001 落签附注）。
**追记（同日 · 事务性部分已做）**: `CLAUDE.md` 质检清单表补第 16–18 项行、表头 14→18 项、L141「7 项」→「8 项」（备份 `CLAUDE.md.bak_2026-11-05_qatable`）。手术脚本挂闸与 CLI `main()` 图根层扫描仍待裁。

## [NOTE-20261105-003] 帕米尔 25 篇批：存量 description/aliases/source_span/weight 被 LLM 整段改写，`check_desc_shrink` 只比长度报绿
**状态**: ✅ 数据面已修复（未参与实施的审核者代签 · 2026-11-05 · 判定：canonical `e061db7b6d454abd` 对入库前备份，旧 desc 不被包含仅余 `concept_DomesticDSPVendorStatus`〔ASR 订正〕，别名丢失 0，非空 source_span 覆写 0，weight_multiplier/created_by 非空改值 0）；门禁面 ✅ 已修复（第 11 项改包含判据并接入一键门，`_protect_stock_fields` 扩字段，第 20 项 · 未参与实施的审核者代签 · 2026-11-05 · 判定 PASS_WITH_LIMITS · 三轮复验：FAIL→修→PASS_WITH_LIMITS→修→PASS_WITH_LIMITS）；`company_Anthropic` trend ↑→↑↑：Doctor 同日裁 trend/priority 允许更新并留痕，该值数据面未动
**优先级**: 🔴 高
**触发**: 2026-11-05 渊图入库独立复验（未参与实施的审核者），新 canonical（sha256 前 16 位 `ad0f034c877edc6b`）对比入库前备份 `backups/行业知识图谱_完整数据库.json.bak_pre_promote_20261105_023028`（`f0e7c4eaf4621ab0`）。
**硬证据/最小复现**: 存量 description 变化 79 处，其中 73 处为旧文前缀＋追加，6 处旧文不再被包含：`company_Unimicron`（丢「IC 载板及 PCB 制造商、BT 载板主要供应商、受益 Rubin CCL 升级」）、`material_SubmicronSphericalSilica`（「爆燃法……粒径 0.5 微米以上」改成「液相法」）、`concept_ABFFilmDomesticVerificationOpportunity`（丢寒武纪/海光/沐曦/平头哥与莲花二供三供）、`metric_ABFFilmPriceByApplication`（售价节点的 desc 变成成本占比与垄断句）、`metric_ABFSubstratePriceByApplication`、`concept_DomesticDSPVendorStatus`（诚科微→橙科微，属可接受的 ASR 订正）。`python3 rules/check_desc_shrink.py <旧> <新>` 仍报 `desc 不缩减 ✓（0 处）`、rc=0。aliases 丢失 4 节点：`company_Huazheng`（丢 `Huazheng`、`company_HuazhengNewMaterial`）、`material_SubmicronSphericalSilica`（丢 `爆燃法硅微粉`、`亚微米球硅`）、`company_Unimicron`、`company_Anthropic`。另有 `source_span` 非空被覆写 2 节点（`company_Anthropic`、`concept_ABFFilmDomesticVerificationOpportunity`），`weight_multiplier` 改值 2 节点（Anthropic 1.0→1.5、`metric_XinsenABFSubstrateCapacity2026` 1.1→1.0），`created_by` 覆写 3 节点。properties 新增 288 键、删除 0、改值 0；name/created_at/type 零变化。
**根因**: `kg_ingest._protect_stock_fields` 只保护节点 created_at 与边 created_at/weight，其余字段由 update 整字段替换；第 11 项判据只比长度（缩短 >10% 且 >30 字），等长改写过闸。手术脚本 `surgery_20261105_pamir25.py` 只硬编码恢复 `company_Huazheng`。
**影响面**: 硅微粉节点身份漂移，而存量边 `rel_Lianrui_SubmicronSilica_Supply`（「爆燃法」）与 `rel_RawMaterialCostDecline_Boosts_Margin` 仍按爆燃法连接；旧 span 失去溯源。wiki 与消费端已读到改写后文本。
**建议修法**: 按备份恢复上述 5 处旧 desc（旧文＋【增量】），aliases 取并集，恢复被覆写的 source_span/weight_multiplier/created_by；硅微粉是否拆爆燃法与液相法两节点属方向选择，请 Doctor 裁。第 11 项增加「旧文不被新文包含」的报告；`_protect_stock_fields` 扩到 aliases/source_span/weight_multiplier/created_by。
**预防门禁**: promote 前统计存量节点 old_desc ∉ new_desc 与 old_alias − new_alias，清单非空须人工过目。
**来源**: 2026-11-05 审核者复验，实跑实读。同根 NOTE-20260815-001 复发（第二次）。

## [NOTE-20261105-004] 手术 cite 过滤漏新节点、复检先于手术：裁定未全覆盖，3 个节点 name↔status 失配且时效被已剔 cite 抬高
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：canonical 实读 `metric_BTSubstrateGrossMargin` `_meta.temporal.last_updated`=2026-10-26、`last_rechecked`=2026-11-05，本条列的时效虚长已消；残留→见 NOTE-20261105-006 ⑤）
**沿革**: 2026-11-05 已修复主项（未参与实施的审核者代签 · 判定：本批新增 cite 107 条全部合规；3 节点 name/_meta 与入库前一致；data_sources 未变而 updated_at 漂移 0；原 13 个时效虚长节点消除）；残留见 NOTE-20261105-006（`metric_BTSubstrateGrossMargin` 时效仍虚长；时间状态停在 10-26 口径待下次复检）；手术后复检对账的门禁未立
**优先级**: 🔴 高
**触发**: 同上复验。
**硬证据/最小复现**: ① `surgery_20261105_pamir25.py` cite 循环 `if not o: continue` 跳过新节点。canonical 新节点上 14 条本批 cite，10 条不满足 Doctor 裁定：`concept_HWAscend950DTABFSubstrate`、`concept_NVVeraRubinCPUABFSubstrate`（CCL 篇）、`concept_DomesticABFSubstrateCompetitiveLandscapeExpanded`、`concept_EmbeddedCapacitorHDIRubinUltra`、`concept_UpstreamMaterialTightnessBTCCLCarrierCopper`、`concept_XinsenABFSubstrateCustomerMix2026`、`concept_HBMGap2026_2027`（词元部分）；`concept_AIDDLabMarketSpace`、`concept_WetLabFeedbackLoop`（覆盖 0.0，挂 ABF 载板篇）、`concept_CPOOrganicABFCarrierBoard`（未见）。存量节点上 103 条全部合规。② `quarterly_recheck` 在手术前运行（批量日志 02:27:16），`last_updated` 取自后被剔除的 cite：18 个 last_updated 变化节点中 13 个 data_sources 无任何新增，如 `concept_ABFSubstrateCycle` 2026-09-28→2026-11-02，expiry 2026-12-27→2027-01-31。③ 手术「复原 name」撤销了复检的 曾· 改名：`concept_BTSubstratePriceHike2025to2026`、`concept_TaiwanCCLPriceHike2026` 现为 name 带 曾·、status=active、market_signal.categories 非空（入库前 status=ever 且无 market_signal 键）；`concept_CWLaserShortage` 现为 status=ever、categories 空、name 无 曾·。在 scratch 副本重跑 `quarterly_recheck`：两涨价节点回 ever 但 categories 仍非空，CWLaser 仍无 曾·，不会自愈。④ 存量 updated_at 变化 493 节点，其中 339 个 data_sources 未变（`updated_at` 单字段变化 326 个）。
**根因**: 复检读 data_sources 派生时效，手术又改 data_sources，顺序错；name 复原未区分 LLM 覆写与复检改名；cite 过滤只写了存量分支。
**影响面**: 无新来源的信号被复活，前端可能仍渲染特效；时效窗口虚长，下游按 updated_at/expiry 判新鲜度会高估。
**建议修法**: 剔除新节点上 10 条违规 cite；对无新增来源节点恢复入库前 `_meta` 与 updated_at；修正 3 节点 name/status/categories 后，在手术版数据上重跑一次复检。
**预防门禁**: 凡改 data_sources 的手术，必须在其后重跑复检并对账 name 前缀、status、categories 三者一致。
**来源**: 2026-11-05 审核者复验，实跑实读。

## [NOTE-20261105-005] 帕米尔 25 篇批源文抽查：边方向反转、产能单位差 10 倍、价格层越界、主角公司漏建与字节芯片错并
**状态**: ✅ 已修复列明条目（未参与实施的审核者代签 · 2026-11-05 · 判定：3 条反向边、`_kwpm` 8 值、无源边、Meta 股价行、M8 行、字节家族拆回均对原文核过；latest.json 与重建一致）；🔄 仍开放：全批新边方向未普查，价格分流未加股价拒收（门禁面同日 ✅ 已修，见 NOTE-20261105-009），3 个补建公司字段与 mRNA 平台节点命名见 NOTE-20261105-006；⚠️ 本条 ⑥ 的「同芯片」是审核者推断，Ada2 与 Ada 2S 的时间线矛盾见 NOTE-20261105-006
**优先级**: 🟡 中
**触发**: 同上复验，抽查 5 篇（兴森、HBM 11.02、存储 10.30、云顶新耀、AI 算力 11.03）对原文。
**硬证据/最小复现**: ① 方向反转（抽查 57 条边中 3 条）：`metric_BTSubstratePriceHike2026Q4 causes concept_BTSubstrateMSAPMaterialOverlap`（边自身 desc 是重合度推高价格）；`concept_DomesticGPUCostHighSpotHBM causes concept_HBMPriceHighCycle2028`（原文是高价 HBM 抬升成本）；`concept_DRAMCapacityByVendor2026 evolves_from concept_DRAMCapacityReduction2027`。② 单位：`concept_HBMCapacityByVendor2026`、`concept_DRAMCapacityByVendor2026` 的 `*_kwpm` 值 20/18/8/1.2、58/66/35/30，原文单位为「万片」，差 10 倍；同批 `dalian_capacity_current_kwpm`=100（10 万片）是对的。③ 无源：`concept_NANDPriceChinaUSDivergence causes concept_NAND_HBM` 的「促使关注 NAND 基 HBM」，原文无此句。④ 价格层：`Meta股价 648.85 美元/股`（2026-10-22）违反 `prices/PRICE_LAYER.md`「股价不进」；`px_M8覆铜板_M8等级_现货_20261105` 的 as_of 落入库日而源文为 2026-10-27，unit 为 null，price_low 为空串（原文「1200 元/张以上」）。⑤ 主角公司无 company 节点：致尚科技、剂泰医药、药明生物（grep name/aliases 全 0，且为 index subject）。⑥ 合并：`company_ByteDance_AI_Chip` 是字节自研芯片家族描述，被并入 `product_BytedanceAda2S`，使第三代性能键和别名「字节自研芯片」落到二代节点，该别名现与 `product_BytedanceSelfDesignChip`、`product_ByteDanceSICKCHIP` 三方碰撞；存量 `concept_BytedanceAda2Chip` 与 `product_BytedanceAda2S` 带相同的 deployment/shipment/unit_cost 属性，是同芯片漏并。
**根因**: LLM 抽取未校验边方向与单位键；价格分流未拦股价；手术按 id/名近似配对，未核实体粒度。
**影响面**: 下游图距和经济传导读到反向边；按 `_kwpm` 取数偏差 10 倍；抽查比例约 5%，全批 264 条新边未普查。
**建议修法**: 订正列明条目并普查全批新边方向；`company_ByteDance_AI_Chip` 内容按代际拆回、Ada2S 双节点合并；补 3 个公司节点；删或迁出 Meta 股价行。
**预防门禁**: 新增边 desc 与方向一致性抽检进入转录语料断言核查；价格分流加「股价」拒收。
**来源**: 2026-11-05 审核者复验，实跑实读。
**追记（2026-11-13 · 同根复发 · 帕米尔六篇批）**: 状态维持 🔄。batch 产物在 promote 前被逮出同族错误，均已在候选件改正后才写 canonical（7652/8230 · 印章 `aa10e31f…`）：① 单位量级：Lumentum「明年300-400万只」记成 `shipment_2026e_million_units`=300/400（放大 100 倍）；立讯「年产能1100—1200万只、单线约100多万只」记成 `_k`=1100/1200/100（缩小 10 倍）。② 年份：立讯篇文件日期 2026.11.09 被解析成 2025-11-09（19 条 data_vintage/reference、index date），连带属性键年份标成 2025；富创、长鑫两篇解析日期正确，但 LLM 仍把「今年/明年」标成 2025/2026。③ 边语义：5 条删除（凭空因果、张冠李戴、送样写成 supplies），4 条改类型或改端点。新现象：batch 的「解析日期≠文件日期」告警只打印、不拦，年份错会顺着属性键名扩散。建议加门禁：解析日期与文件名日期相差 ≥1 年即 fail-closed；新增数值键的单位后缀与源文量词（万/千/百万）做一致性抽检。证据：`raw/核实/2026-11-13-帕米尔六篇批QA核实札记.md`、`outputs/surgery{,2,3}_20261113_pamir6*.py`；独立复验两轮（FAIL → PASS_WITH_LIMITS），实施者自查与修复，本追记不自签。
**追记（2026-11-23 · 同根复发 · 帕米尔十三篇批）**: 状态维持 🔄。四路源文核对在 promote 前逮出同族错误，均在候选件改正后才写 canonical（7757/8355 · 印章 `83445ea1…`）：① 单位量级——Nebius 全篇「亿美元」记成 `usd_bn`（×10）、方正 2027 产值「130亿元」记成 `_rmb_mn`=130（×100）、PCIe「200万颗」记成 `_k`=200（×10）、中芯「260万片」实为芯片颗数却记 `_k_wafers`；② 年份——奥比、周报「明年」标 2026，阿里「28财年」写成自然年键；③ 边方向反 9 条；④ 撞名闸点名之外另有 13 处新节点与存量同实体（平头哥三型号、海光、数渡、众星微等）；⑤ 新族：batch 静默覆盖存量键值（`concept_Ascend950M7CCLSupply` 华正 40→5、生益 60→30-35，核对包 props 增量里看不出，C 路逮出），手术后全图普查存量 props 值被改 0。**预防补充**：promote 前加「存量 properties 值被改/删」全图普查（第 20 项只锁 region/stock_code，覆盖其它键不报）——**2026-11-23 Doctor 裁 31A 已升为 kg_promote 第 23 项硬拦**（`rules/kg_gates.check_stock_props` · 单测 9/9 · 负向回放当日 batch 恰报两处；手工 patch 通道未接）。来源：2026-11-23 Code 标签会话，札记 `raw/核实/2026-11-23-帕米尔十三篇批QA核实札记.md`。

## [NOTE-20261105-006] 帕米尔 25 篇批二轮修复后残留：药明康德节点混入药明生物内容、平台节点仍错标 TCE、补建公司字段不全、1 节点时效虚长
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：pre_promote 备份对 canonical `8e739b2b…`（sha256 与 `_gate_stamp.json` 一致、`kg_gates.py status` ok）逐节点逐边 diff：改动集合恰为 3 公司节点+21C 五节点+1 metric+新增 Nscale/Lambda+2 supplies 边，无超范围；致尚 301486.SZ 由 `market_data.db`（ro+immutable）stock_daily/limit_list_daily/ipo_daily 独立查得；图内 17 个 .HK 公司 region 全为「港」与药明生物一致；三节点 `s in raw` 实核 True/False/False 与 span_note 相符。残留→见问答板/TODO：⑤ quarterly_recheck 结果未写入 canonical（方向待裁）、wiki 卡刷新未在本轮核）
**沿革**: ✅ 已修复 ①②④⑥（未参与实施的审核者代签 · 2026-11-05 · 判定：canonical `7cb478bdbfcb8fcb` 对 `e061db7b` 逐节点逐边 diff 无超范围改动；Ada2 拆开互指、药明生物内容迁出、`concept_MrnaLNPPlatformAdvantage`、BT 毛利时效均对原文或重跑复检核过）；③ 仅修 `company_WuXiBiologics` stock_code 与 3 条边描述。🔄 仍开放：致尚 id 与 stock_code，3 家公司 category/region，致尚与剂泰 source_span 未标 span_note；⑤ 时间状态未重跑复检（`concept_CWLaserShortage` 信号仍激活）；wiki 卡 `concept_bytedanceada2chip.md`、`concept_ascend950m7cclsupply.md` 未刷新，前者仍显示 Ada 2S 合并内容（低度节点 `wiki_autogen` 不重写；上轮「wiki 全一致」只比了 desc 前 40 字，据此更正）；价格行 `px_华为昇腾950DT训练芯片_950DT_现货_20261103`、`px_保偏FAU__现货_20261103` 的 node_id 指向已并入的旧 id；手术后复检对账与命名等门禁未立。**🔄 已修待验（2026-11-07 Doctor 裁 20A · 实施者自验：③ `company_ZhishangTechnology` 补 category=公司/region=中/stock_code=301486.SZ（只读查自 `Database/Market-Data/market_data.db` limit_list_daily/ipo_daily · Tushare）+span_note「拼接摘要·非原文子串」；`company_METiSPharma` 补 category/region=中/span_note，未上市 stock_code 留空并记 listing_note；`company_WuXiBiologics` 补 category/region=港（图内港股惯例），其 source_span 实核为原文子串（`s in raw` True），故 span_note 记「原文子串」而非「拼接」。走候选件 `mapping/行业知识图谱_v2_20261107_qaboard.json` + `rules/kg_promote.py --manifest mapping/_manifest_20261107_qaboard.json` 过门（第 7/12/13/14/15/16/17/18/11/19/20/22 项全过 · 印章 `8e739b2b…` · 7582/8185）；`rules/bare_alias_check.py` [1] 0、致尚已不在 [2]。⑤ 在手术版候选件副本上重跑 `quarterly_recheck.py --today 2026-11-07`：expiring→expired **10**（预期约 10 ✓）、active→expiring 59、`concept_CWLaserShortage` expiring→ever、`concept_BTSubstratePriceHike2025to2026` ever→active 复活；**另见 36 个 status=ever 但 `_meta.market_signal` 已被摘除的节点会被该脚本翻成 expired（name 仍带「曾·」）——与 NOTE-20261021-001 空壳处置纠缠，属方向问题，实施者未把复检结果写入 canonical，只报告待裁**）**
**优先级**: 🟡 中
**触发**: 2026-11-05 对 `surgery2_20261105_pamir25_auditfix.py` 的独立复验（canonical `e061db7b6d454abd`，7578 节点 / 8182 边）。
**硬证据/最小复现**: ① `concept_WuXiSmallMoleculeCapacityPlan`（药明康德小分子 CDMO 产能规划）的 description 含「本批补充：药明生物产能扩张……收购杭州奕安济世 CDMO 资产……子公司药明合联在欧洲寻求产能收购」，data_sources 含 `2026.10.29-帕米尔研究：药明生物外资观点总结.md`；CXO 调研原文无奕安、合联、药明生物。同内容已有 `concept_WuXiBiologicsHangzhouAcquisition`。② `concept_MrnaLNPPlatformTCEAdvantage`（名「mRNA/LNP平台TCE方向优势」）的 span 是「mRNA/LNP平台的三大优势」，云顶原文 TCE 只在平台清单出现 1 次，未说这些优势属 TCE 方向。③ `company_ZhishangTechnology`、`company_METiSPharma`、`company_WuXiBiologics` 无 category、region、stock_code；`rules/bare_alias_check.py` [2] 把 `company_ZhishangTechnology` 列为裸拼音简称；index 已有药明生物 ticker `02269.HK` 未写入。前两个公司的 source_span 借自目标节点，是拼接摘要、非原文子串（`s in raw` 为 False），节点未带 span_note，也不含公司名；边 desc 都是占位句「是该事项的主体」，边无 weight。④ `metric_BTSubstrateGrossMargin` 的 `_meta.temporal.last_updated` 为 2026-11-02、expiry 2027-01-31，而现存来源最新 2026-10-26；scratch 副本重跑 `quarterly_recheck` 算出 2026-10-26。⑤ 时间状态：整节点复原使 264 个节点回到 `last_rechecked=2026-10-26`，副本重跑显示 expiring→expired 10、active→expiring 5、`concept_CWLaserShortage` expiring→ever；后者 expiry 2026-10-28 已过，当前 categories 仍非空。⑥ `concept_BytedanceAda2Chip` 同时存 `production_start_earliest_2027q4=2027-10`（9-13 芯原篇「第二代产品 Ada2」）与 `mass_production_2026q4=true`（11-03「第二代 Ada 2S 今年四季度部署」），单价 7000 美金与单卡成本 1 万美金并存，旧句未标时效。Ada2 与 Ada 2S 是否同一颗，现有原文无法确认。
**根因**: LLM 把跨篇内容按「同行业词」追加到相近节点；修复脚本补建公司时只写最小字段；时效只恢复了来源完全不变的节点，未在修复后重跑复检；合并按属性重复判定同实体。
**影响面**: 药明康德产能节点读者会读到药明生物的收购；公司节点无 region/stock_code，按代码查询或国别统计漏掉；CWLaser 信号在下次复检前仍激活。
**建议修法**: 从药明康德节点移除该句与对应 data_source；平台节点改名「mRNA/LNP平台优势」；补 3 个公司的 category/region，核后写 stock_code，source_span 标 span_note；在修复后的数据上重跑一次复检并对账 name/status/categories。Ada2 与 Ada 2S 是拆还是加时效标记，属方向选择，请 Doctor 裁。
**预防门禁**: 新增的「本批补充」若主语公司与节点名公司不同即报告；手术补建公司必须过命名铁律与 `bare_alias_check`；改 data_sources 的手术后必须重跑复检。
**来源**: 2026-11-05 审核者复验，实跑实读。
**追记（2026-11-07 Doctor 裁 20C）**: ⑥ Ada2 vs Ada 2S——**2026-11-07 Doctor 裁：不同芯片，维持拆分**（`concept_BytedanceAda2Chip` 与 Ada 2S 节点互指不合并）。
**追记（2026-11-07 Doctor 裁 · ⑤ ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：脚本 diff 仅豁免分支、单测 6/6、canonical 前后逐节点逐边 diff 7582/8185 不变·边 0 改·233 节点只动 `_meta.temporal.*`+2 name+2 categories·迁移 10/59/1/1·ever→expired 0·36 无信号 ever 未动·印章 `aa67f3e2…` 与 sha256 一致））**: recheck 豁免无 market_signal 的 ever 后写入 canonical——`quarterly_recheck.py` 加豁免：`status=="ever"` 且 `_meta.market_signal` 缺失/空的节点（2026-11-01 清壳摘掉 market_signal 的 ever 节点，NOTE-20261021-001，非时效节点）不参与状态推进（不翻 expired、不改 name、不动 temporal；仅新来源使其回 active 时仍走既有复活分支），单测 `tests/test_quarterly_recheck_ever_exempt.py` 6/6（N/P/P1b/P2/P3）。在 canonical 副本上 `--today 2026-11-07` 实跑：豁免 36、expiring→expired 10、active→expiring 59、`concept_CWLaserShortage` expiring→ever（加「曾·」）、`concept_BTSubstratePriceHike2025to2026` ever→active（去「曾·」·复活只回写 `market_signal.categories`，无 confidence/tagged_at，系脚本既有行为）、**ever→expired 0**；改动 233 节点仅 `_meta.temporal`（last_rechecked 233 / status 71 / expiry_date+last_updated 7）+2 name+2 market_signal，边 0 改。候选件 `mapping/行业知识图谱_v2_20261107_recheck.json` + `mapping/_manifest_20261107_recheck.json` 经 `rules/kg_promote.py --manifest` 过门（第 7/18/11/19/20/22 项全过 · 覆盖率告警 147 篇不拦）· 7582/8185 不变 · 印章 `8e739b2b…`→`aa67f3e2…` · 备份 `backups/行业知识图谱_完整数据库.json.bak_pre_promote_20261107_115506` 与 `_bak/行业知识图谱_完整数据库.json.bak_2026-11-07_recheck`，脚本备份 `_bak/quarterly_recheck.py.bak_2026-11-07_recheck`；wiki 重写 9 卡。复检触及节点未写 `updated_at`（quarterly_recheck 为常规工具、本次只改 temporal，手术规范第 4 条是否适用待裁）。

## [NOTE-20261105-007] cite 全量复核：与原文结论相反的条目判定不一致，HBM 价格顶被 drop；兴森 ABF 新值键无口径锚，第 18 项扫不到
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：21A `result_5.json`/`removed_cite_20261105.json` 该条 note 在场；21C 五节点 desc 前缀原样保留、末尾 append 与 `result_6.json` conflicts 逐条一致，conflict_note 的 node_says/source_says/type/file 均为该 conflicts 条目子串；21D `tests/test_gate22_numeric_caliber.py` 7/7，自构最小用例：裸数值键被拦、`_caliber_`/`_src` 放行、带新来源不拦，`kg_promote.py` 对 `_v22` 非空即 exit；本次 pre_promote→canonical 实跑 gate22 违规 0。残留→见问答板/TODO：预防门禁第一、二条未动、兴森四值转 NOTE-008）
**沿革**: ①HBM 价格顶恢复 cite 并并列、②兴森 8 亿改锚键且第 18 项实扫到、④五节点并列标注 —— ✅ 已修复（未参与实施的审核者代签 · 2026-11-05 · 判定：PASS_WITH_LIMITS · canonical `599d6a9095cd8c6c`）。③兴森四值 —— 主口径已标，残留转 NOTE-20261105-008，🔄 仍开放。建议修法「复查判相反的 drop」—— `拿不准` 35 条全进复判；`concept_ClaudeF5CostIncrease`（note「方向相反，未提F5」）未进复判，🔄 仍开放。把握偏低未处理的 5 处冲突（`concept_AnthropicComputeScalingStrategy`、`concept_M10CCLMaterialRoute`、`concept_HBM3DomesticMassProduction2025H2`、`concept_HBMGap2026_2027`、`concept_ABFFilmDomesticCarrierScarcity`）节点未标注，🔄 仍开放。预防门禁三条未实装，🔄 仍开放。**🔄 已修待验（2026-11-07 Doctor 裁 21A/21C/21D · 实施者自验：21A `concept_ClaudeF5CostIncrease` drop note 已改为「不同产品（Opus 5.5 成本下降 vs F5 成本上升），维持 drop · 2026-11-07 Doctor 裁」（`outputs/cite_recheck/result_5.json` note 字段；`outputs/removed_cite_20261105.json` 该条加 drop_note 并保留旧 note 为 drop_note_20261105）。21C 五节点 `concept_AnthropicComputeScalingStrategy`/`concept_M10CCLMaterialRoute`/`concept_HBM3DomesticMassProduction2025H2`/`concept_HBMGap2026_2027`/`concept_ABFFilmDomesticCarrierScarcity` desc 末尾并列 `outputs/cite_recheck/result_6.json` conflicts 的 append 原句（source_says 实核在原文）并加 `properties.conflict_note`（node_says vs source_says + 文件 + 类型），cite 来源未恢复（仍按把握偏低 drop），走同一候选件 promote 过门。21D 预防门禁第三条实装为 **QA 第 22 项** `rules/kg_gates.check_numeric_caliber`（一键门）/`check_patch_numeric_caliber`（kg_merge_safe）：存量节点无新来源却新增数值型 property 键 → 键名须含 `_caliber_` 或带 `<键>_src`/`<键>_unit` 伴随键，否则硬拦；manifest.merged_nodes 继承键豁免；N/P 用例 `tests/test_gate22_numeric_caliber.py` 7/7，`tests/run_all.py` 19/19（沙箱以 anthropic 桩跑）。预防门禁第一、二条（复核提示词、手术脚本自动生成待处理清单）未动）**
**优先级**: 🟡 中
**触发**: 2026-11-05 对 `surgery4_20261105_pamir25_citerestore.py` 的独立复验（canonical `fa2d783b7f1faa69`，基线 `7cb478bdbfcb8fcb`）。
**硬证据/最小复现**: ① `concept_HBMPricePeak2027Q4`（`price_peak_quarter_undated`=2027Q4）在 `outputs/cite_recheck/` 判 drop，note 为「原文断言相反」；`2026.11.02-帕米尔研究：HBM调研` 第 9 问写「2027年不会出现明显高点，涨价趋势将延续至2028年」。同样结论相反的 `concept_BTSubstrateLineConvertMSAP` 判 keep 并在 description 并列。② `metric_XinsenABFRevenue2026E` 新键 `abf_revenue_2026e_rmb_yi_2026_10_26` 不含 `_caliber_`；该节点锚键 0 个，`rules/check_caliber_conflicts.py` rc=0 属未扫描，不是校验通过。③ 兴森 2026 ABF 营收口径并存：本节点 22 亿与 8 亿；`metric_XinsenABFSubstrateRevenueTarget2026` 为 `revenue_target_2026e_rmb_mn`=1000、`revenue_target_2026e_rmb_bn`=12；`metric_XinsenABFSubstrateRevenue2027E` 为 `revenue_2026e_rmb_bn`=12、`revenue_2026e_rmb_mn`=800。本节点 `_review_20260812` 已写「以10亿节点为主口径」，本轮只改了 22 亿节点。④ keep 的 note 自述数值不一致而节点未标注：`concept_3dot2TPCBTechEvolution`（15μm/17μm）、`concept_BTSubstratePriceHike2025to2026`（5800-6000 元/4400→5500 元）、`concept_ABFSubstrateMarginUpsideScenario`（41%/37-38%）、`concept_MSAPCoreEquipmentSupplyChain`（两年/8-10 个月）、`concept_Ascend950M7CCLSupply`（50:50/40:60/4:4:2）。
**根因**: 复核标准只写「是否同一事物」，未规定结论相反时判 keep 还是 drop；手术只处理了人工挑出的两处冲突；新键沿用日期后缀，未按「数字口径标注规范」第 1、6 条带 scope。
**影响面**: HBM 价格见顶节点仍单独呈现 2027Q4，读者看不到 11-02 的相反口径；按属性取兴森 2026 ABF 营收可得 22、12、10、8 亿四个值；第 18 项对无锚键的多值并存不报警。
**建议修法**: 恢复 HBM 价格顶的 cite 并并列相反口径；复查全部判相反或拿不准的 drop（`拿不准` 35 条）；兴森 8 亿改用带 `_caliber_` 的键，四值由 Doctor 定主口径；对 ④ 按规范第 5、6 条逐条核对后标注。
**预防门禁**: 复核提示词明确「同一事物、结论相反＝keep 且列入冲突清单」；手术脚本由 note 含数值不一致的 keep 生成待处理清单；手术新增数值属性时断言键含 `_caliber_`。
**来源**: 2026-11-05 审核者复验，实跑实读（抽样 keep 20、drop 30，种子 20261105）。


## [NOTE-20261105-008] 帕米尔 25 篇批第五轮残留：兴森 10 亿目标时点标错、旧 review 字段仍称 10 亿为主口径；系统概览结构校验行未随批更新
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：③ `metric_XinsenABFSubstrateRevenue2027E` 新锚键 40/24 与原文 07-01 第 117 行「2027年仅ST950一项预计贡献24亿元，整体ABF载板营收预计达40亿元」、10-26 第 97 行「明年营收最少会在40亿以上」实读相符，8 个旧键原值在场未改名；④ 系统概览「当前数字」7582/8185/价格层 1269 实核；⑤ 触及节点 updated_at=2026-11-07 由 diff 实证。残留→见问答板/TODO：①② 未在本次裁定范围）
**沿革**: 🔄 已修待验 ③④⑤（2026-11-07 Doctor 裁 22A/22B · 实施者自验：③ `metric_XinsenABFSubstrateRevenue2027E` 新增锚键 `revenue_2027e_caliber_forecast_rmb_yi`=40、`revenue_from_ascend_950_2027e_caliber_forecast_rmb_yi`=24（各带 `*_rmb_yi_src` 引原文第 117/97 行），旧键 `revenue_2027e_rmb_bn`/`revenue_from_ascend_950_2027e_rmb_bn`/`revenue_2026e_rmb_bn` 不改名、各加 `_deprecated_note`（12 亿为 07-01 旧口径且被 10-26 下修，主口径 8 亿见 `metric_XinsenABFRevenue2026E`）；候选件 promote 过门（第 18 项锚键 27 · 真冲突 0）。④ `系统概览.md`「当前数字」表节点/关系改 7582/8185、结构校验行改 2026-11-07 一键门实跑。⑤ 查实 `rules/kg_promote.py` 只整文件覆盖、**不写 updated_at**（kg_merge 时戳闸只在 kg_merge_safe 路径生效），故 Doctor 裁「手术须维护 updated_at」落为手术脚本纪律：本次 `surgery6_20261107_qaboard.py` 对全部触及节点写 `updated_at=2026-11-07` 并由 promote 落盘实证；merge 规则未改）；①② 未在本次裁定范围，🔄 仍开放
**优先级**: 🟢 低
**触发**: 2026-11-05 对 `surgery5_20261105_pamir25_conflicts.py` 的独立复验（canonical `599d6a9095cd8c6c`，上一版 `fa2d783b7f1faa69`）。
**硬证据/最小复现**: ① `metric_XinsenABFSubstrateRevenueTarget2026` 新增句标「[2026-08 目标口径]」；10 亿目标出自 `2026.05.14-帕米尔研究：头部载板公司（兴森科技）再更新…` 第 91 行，节点 created_at 为 2026-05-16，2026-08 只是另一节点 review 字段的日期。同节点 `revenue_target_2026e_rmb_bn`=12 不见于该源，12 亿出自 `2026.07.01-帕米尔研究：封装载板…` 第 117 行。② `metric_XinsenABFRevenue2026E` 顶层 `_review_20260812` 仍写「以10亿节点为主口径」，与同节点 description「主口径」8 亿冲突。③ 同族单位问题：`metric_XinsenABFSubstrateRevenue2027E` 的 `revenue_2027e_rmb_bn`=40、`revenue_from_ascend_950_2027e_rmb_bn`=24，原文单位均为亿元（第 117 行），键名写 bn，本轮只注明了 `revenue_2026e_rmb_bn`=12。④ `brain/渊图/architecture/系统概览.md` 第 49 行在「当前数字（2026-11-05）」表内仍写「2026-10-26 … `total_nodes/total_edges` 已归正 7294/7917」；canonical metadata 实读 7579/8182。⑤ 本轮改动的 16 节点中，`updated_at` 未更新；除 3 个已是 2026-11-05 外，其余停在旧日期或无此字段（如 `concept_HBMPricePeak2027Q4` 为 2026-10-01）。
**根因**: 手术脚本的时点标签手写，未回源；替换主口径时只改 description，未查节点其余字段；概览只改了节点、边等行；手术脚本不维护 `updated_at`。
**影响面**: 读 10 亿目标会把 5 月口径当 8 月口径；读 `_review_20260812` 会得到与 Doctor 裁定相反的主口径；按键名单位换算兴森营收差 10 倍；概览结构校验行不反映本批。不影响节点数、边数、第 11、16、17、18 项结果。
**建议修法**: 「[2026-08 目标口径]」改为 2026-05-14 并写明 10 亿；`_review_20260812` 保留原文，加时效标记并指向 8 亿主口径；`_bn` 键按口径规范新增正确单位键，旧键不改名；概览第 49 行按本批实测重写；`updated_at` 是否随手术更新请先查 kg_merge 时戳闸的影响。
**预防门禁**: 手术脚本写入的时点标签须能对上该节点 data_sources 的 vintage；改主口径时全文检索节点所有字段的「主口径」字样；概览更新批次时逐行核对「当前数字」表。
**来源**: 2026-11-05 审核者复验，实跑实读。


## [NOTE-20261105-009] 门禁加固时查实的根因与仍在的限制：改写走 add_nodes 撞 id，ASR 闸把缺 name 的条目写成空 name；上一批也有 cite 灌水
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 子项 ⑦（股价行迁墓碑）PASS 可闭：现行 `prices/commodity_prices.jsonl` 1319 行 `is_stock_quote` 命中 0，墓碑含 5 个品名＋1 行 meta，`PRICE_LAYER.md:16` 已写「股价不进」与墓碑惯例，test_gates 106/106。整条维持 ⚠️：① `rules/kg_gates.py:603-605` 印章缺失返回 "absent" 只提示即放行；⑥ 实跑 `PE为30倍`、`target price 120`、`估值` 的 is_stock_quote 均为 False，note 含「股价」的铜行判 True（误拒）；11-17、11-19 两条追记（web 源与 cite_overrides、provenance_kind 规则张力）待 Doctor 裁。①⑥ 属设计上限，可议转 📌（须 Doctor 裁）。
**状态**: 📌 常驻（2026-11-30 Doctor 问答板 5A 裁 · 依据：① 印章缺失仅提示放行、⑥ 股价识别规则有漏有误，均属设计上限；⑦ 复验 PASS 已闭；11-17、11-19 两条追记的规则张力仍待另裁 · 90 天复核 2027-02-28）
**优先级**: 🟡 中
**触发**: 2026-11-05 加固入库链门禁，回放 `mapping/行业知识图谱_v2_20261105_022714_25篇.json.bak_pre_surgery_20261105`，未参与实施的审核者三轮对抗。
**硬证据/最小复现**: `python3 tests/test_gates_20261105.py` 修复后 82 PASS / 0 FAIL；`KG_CODE_ROOT=<HEAD 代码> python3 tests/test_gates_20261105.py` 31 PASS / 51 FAIL。① 夹具里 `created_at` 被改的 9 个节点说明改写不走 `update_nodes`：update 闸早就剥 created_at，只有 `add_nodes` 撞存量 id（`kg_merge` 转成 update）才带得进来。② `_fix_asr_misnames` 无条件写 `n["name"] = nm.replace(...)`，update 条目不带 name 时写入空串，合并后清空存量 name（`concept_DomesticDSPVendorStatus`）。③ cite 灌水不止本批：`行业知识图谱_完整数据库.json.bak_pre_promote_20261026_070413`→`行业知识图谱_完整数据库.json.bak_pre_promote_20261105_023028` 这一窗口新增 cite 279 条，单篇最多 119 条（实读备份对比，未逐条复核）。
**根因**: 保护闸只看 `update_nodes`，而 merge 把撞 id 的 add 也当 update；第 11 项原先不在任何写盘链上。
**影响面**: 历史批次的改写和灌水未回溯普查；存量里可能还有同类改写与灌水 cite。
**仍在的限制**（审核者实跑）: ① 删 `_gate_stamp.json` 即静默回到引导，印章也可伪造，第 21 项只防疏忽。② 灌水条目带 `note`、`evidence`、priority 变更或新 property 时不算只加来源，仍能过；同窗口另一篇改过节点内容时，一键门也认不出。③ `updated_at` 早于存量的条目，来源进队列，reason 写的是 `evidence_insufficient`，易误读（25 篇批 493 条变化中 5 条非当日）。④ 合并清单只核 properties 键，不核值，原值靠墓碑。⑤ 泛化别名（「芯片」）算全名档；拉丁别名的词边界已于同日修复，见 NOTE-20261105-010 追记。⑥ `is_stock_quote` 仍漏 `PE为30倍`、无单位 `target price`、`估值`，note 提及股价的商品会误拒；存量 1274 行实测 5 个品名命中全对。⑦ 存量价格层里这 5 个股价类品名（宇树IPO发行价、兆易H股发行价、英伟达股价目标价、东方电缆股票、北方华创股票）未清理，闸只拦新增。⑧ 分类器翻转 `properties.region` 会被第 20 项拦，须在清单声明 `properties.region`。⑨ 回放夹具 gitignore，缺失时测试报 SKIP，`run_all` 仍算通过。⑩ 未验证：真 LLM 的 `--batch`、`tag_market_signals`、写盘中途失败（只实读）。
**建议修法**: ②③ 加无效键白名单、单篇来源总量告警、kept_base 独立 reason；⑦ 是否清理请 Doctor 定；历史回溯另立专场。
**预防门禁**: `tests/run_all.py`；第 11、19–21 项见 `CLAUDE.md`。
**来源**: 2026-11-05 Code 标签会话，实跑实读；审核者脚本 `/private/tmp/claude-501/aud/`（临时目录）。
**追记（2026-11-07 Doctor 裁 23A · 🔄 已修待验）**: ⑦ 存量 5 条股价类品名行（兆易H股发行价/宇树IPO发行价/英伟达股价目标价/东方电缆股票/北方华创股票）已从 `prices/commodity_prices.jsonl` 迁至 `prices/_tombstones/2026-11-07_stock_quotes.jsonl`（价格层此前无 tombstone 惯例，首例：首行 `_tombstone_meta`，原行加 `_tombstoned_at`/`_tombstone_reason`），jsonl 1274→1269，`latest.json` 重建 1252；`PRICE_LAYER.md` 边界节加「股价不进」与墓碑惯例；`tests/test_gates_20261105.py` ④ 存量普查期望改为 0 命中 + 墓碑含 5 条（106/106 PASS）。备份 `prices/_bak/commodity_prices.jsonl.bak_2026-11-07_qaboard`。
**追记（2026-11-17 · 第 19 项对「只改来源 reference」的判法）**: `outputs/surgery4_20261117_deepseek_hetero_edgefix.py` 只改了 `concept_DeepSeekHeterogeneousTraining` 一条 web 来源（Epoch）的 reference 括注，节点其余字段未动，`kg_promote` 第 19 项报「1 条 cite 找不到可读原文」拦停（canonical 未动）。根因：`rules/kg_gates.new_cites` 以 (file, reference) 判新旧，改了 reference 即算新来源；节点又满足 `_thin_change`（只动来源），于是不论有无 `provenance_kind` 都按 cite 查原文，而 `web:` 源在 raw 树里找不到。处理：在清单 `cite_overrides` 声明该 web 文件并写实读理由后通过。影响：任何只订正来源 reference 的手术都会撞上；属设计行为但规程未写明。建议（待 Doctor 裁，未实施）：CLAUDE.md 手术规范补一句「只改来源 reference 时，web 源须在 cite_overrides 声明」，或 `new_cites` 对 `web:` 源改为不查 raw。状态维持原条。
**追记（2026-11-19 · 规则之间的张力 · ⚠️ 待裁）**: DeepSeek 第二轮入图的首验审核者指出：CLAUDE.md「provenance 时点规范」第 ① 条要求二次转述源补 `provenance_kind: "cite"`，但第 19 项把带该字段的新来源一律按 cite 去 raw 树找原文，`web:` 源在 raw 里没有 ⇒ 补字段就被拦，除非逐条写 `cite_overrides`。全图 300 多条 `web:` 源都未带该字段（实情是规范第 ① 条对 web 源从未执行）。本批四条 web 源未补该字段，转述关系写在 reference/note 里（如「21 世纪经济报道（据媒体报道）」「《财经》（经凤凰网科技、金融界转述）」）。修法候选（待 Doctor 裁，未实施）：① 规范第 ① 条限定为 raw 内文件；② 或 `new_cites` 对 `web:` 源不查 raw、改为要求 note 写明实读方式。状态维持原条。

## [NOTE-20261105-010] kg_ingest PDF 通道必然失败：`file_text` 未赋值，每篇报「未知错误，已跳过」
**状态**: ✅ 已修复（未参与实施的审核者代签 · 2026-11-05 · 判定 PASS_WITH_LIMITS · 复验 FAIL→修→PASS_WITH_LIMITS→修→PASS_WITH_LIMITS）；真 API 的 PDF 附件调用未验证，限制见本条追记
**优先级**: 🟡 中
**触发**: 2026-11-05 加固门禁时读 `extract_from_file`。
**硬证据/最小复现**: 假 LLM 加最小 PDF 调 `extract_from_file`，实跑返回 `{}`，日志 `✗ 未知错误，已跳过: cannot access local variable 'file_text' where it is not associated with a value`。PDF 分支只赋 `file_b64`，而 `_validate_source_span(patch, file_text)` 无条件引用 `file_text`。实读 `index.json`：124 篇 PDF，最新日期 2026-06-09。
**根因**: 溯源校验只考虑文本通道（`git log -S` 实查：该调用随 2026-08-17 的 provenance 提交进入）；异常被通用 except 吞掉，只表现为跳过。
**影响面**: 外资 PDF 放进 `raw/Industrial Analysis pdfs/` 不会入库，也不会标 processed，只烧一次 API。实查该目录 124 个 PDF 全在 `index.json`，故未积压待入库文件。CLAUDE.md 的「PDF 通道」描述与实际不符。
**建议修法**: PDF 分支先抽文本（或显式 `file_text = None` 并让 span 校验跳过），同时决定 PDF 的 cite 证据口径：现在无文本时全部进待复核队列，抽出文本才能自动登记。
**预防门禁**: 给 PDF 通道加 `extract_from_file` 冒烟测试。
**来源**: 2026-11-05 Code 标签会话，实跑。
**追记（同日 · 修复）**: PDF 分支用 `kg_gates.read_pdf_text` 抽文字层（pypdf，抽不到再试 pdfplumber），模型仍读附件，文字层只用于 span 与 cite 校验；抽不到时 span 不校验不打标、cite 全部进队列。第 19 项一键门也能读 PDF。修复中审核者查出：拉丁短别名子串假命中（`SiN` 命中 `Using`，PDF 每篇可达百余个）、纯数字别名假命中、连字和康熙部首对不上，均已修（词边界、纯数字不算证据、NFKC），md 通道同受益；25 篇回放不变（552→登记 103，被复核剔除 0）。`tests/test_gates_20261105.py` 105 PASS / 0 FAIL；真实 PDF 124 篇全部抽得到文字。
**限制**（审核者实跑）: ① 真 API 的 PDF 附件调用未验证，含 DeepSeek 兼容端点是否接受 document 块；index 里最新 PDF 为 2026-06-09，下批首篇 PDF 请盯日志。② 英文散文跨行 span 误标约 3.5%、中文约 5.4%（含栏序因素），只打标不拦。③ 漏判进队列：`GPU`/`GPUs`、`CoWoS`/`Co-WoS`、`PCIe5.0`/`PCIe 5.0`、跨行断词。④ 误放：大小写不敏感（`Arm`/`arm`、`TEL`/`tel`），42 篇 PDF 每篇 0–8 个，`R&D` 命中 `rd`；词元高覆盖档在个别 PDF 全图可达 653 个，受单篇上限 40 约束。⑤ docx/xlsx 单篇入库经 ingest 后，第 19 项读不到其原文会被拦（批量不扫这两类）；docx 未实跑。⑥ 真 CID 字体、超大 PDF（无超时保护）未验证。

## [NOTE-20261105-011] Anthropic 财务 props 停在帕米尔转述的 Q2 口径，SpaceX 租约等多处已被 S-1/A 更新
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：canonical 实读 `company_Anthropic` 有 `rpo_2026q3_usd_bn`=13.8、`aggregate_committed_spend_s1a_20261102_usd_bn`=895.4、`csp_channel_revenue_share_2026h1_s1_pct`=48 与市场份额 source_note，`company_SpaceX` 有 `anthropic_lease_s1a_20261102`，AMD MI450→Anthropic 边已追加 S-1/A HSA 增量，`event_Claude5Shutdown18Days` 有 `s1a_scope_note_20261105`，海外收入 Q3 两键在，data_sources 含两条 sec.gov 源——事实层 ①–⑨ 全部核到；残留 Nscale/Lambda 建节点、P0 触发器 → 已挂问答板）
**沿革**: 2026-11-05 已修待验（Doctor 批追加；patch `mapping/_v3_20261105_AnthropicS1A口径_manual.json` 及 `…补正_manual.json` 已落 canonical）。未参与实施的审核者对首个 patch 判 PASS_WITH_LIMITS，事实与结构可代落，整条不可关闭；补正 patch 仅实施者差异回读加闸与测试，未再过审。Nscale、Lambda 节点未建，「P0 公开即复核」的门禁未实装；`company_Anthropic` 仍保留旧键 40 与注记并存
**优先级**: 🟡 中
**触发**: 2026-11-05 Code 标签解读 Anthropic 招股书，把渊图节点与 S-1/A No.1（2026-11-02）对读。
**硬证据/最小复现**: ① `company_SpaceX` 的 `anthropic_lease` 记 $1.25B/月、总值约 $40B；S-1/A 为满载约 $3.1B/月、上限 $120.5B。② `concept_AnthropicComputeCommitmentMismatch` 记 265.6/321.4/245.0/21.0、RPO 10.8（6 月底及之后）；S-1/A 为总盘 $895.4B、09-30 RPO $13.8B。③ `company_Anthropic` 的 `compute_efficiency_ratio_2026q2`=2.08、`adjusted_operating_margin_2026q2_pct`=19 未错，但无 Q3 值（1.72 为实算，15% 为原文读数），读者易当作现值。④ `product_AMDMI450` 相关边仍为「积极测试」；S-1/A 载 2026-07 已签 Hardware Supply Agreement（2027 年取得首批容量，全额采购时合约期内 >$20B）。⑤ Nscale（约 $44.6B）、Lambda（约 $41.3B）无节点。⑥ `concept_ClaudeOverseasRevenueDropRisk` 的海外断崖假设：S-1/A 与 S-1 相减得 Q3 国际收入 $5,249M、占比 31.0%，高于 H1 的 27.8%。⑦ `event_Claude5Shutdown18Days` 写「Claude 5」；招股书称出口限制对象为 Fable 5 和 Mythos 5。⑧ `enterprise_api_market_share_2025_pct` 等 40/27/21 三键来自帕米尔，S-1 与 S-1/A 均无对应市场份额表述（图片未 OCR）。⑨ `csp_channel_revenue_share_2026h1_pct`=40；S-1 的 H1 值约 48%（帕米尔写「40% 以上」，入图取了下限）。
**根因**: 帕米尔专栏（10-27）基于 10-26 版 S-1，一周后 S-1/A 更新；P1 转述入图后没有「P0 原文公开即复核」的动作，08-15 札记写明的触发器「S-1 公开 → 复核全部数字口径」未执行。
**影响面**: 引用这些 props 的 wiki、风险判断与下游会读到 Q2 口径；结论方向（错配）不变，规模和趋势判断偏差大。风险日报 `narrative_events.json` 已用 S-1/A，与渊图不一致。
**建议修法**: 手工 patch 按时点分层追加（不覆盖旧值，沿「绝对值仅 props」先例），来源升 P0；补 AMD 事实；Nscale、Lambda 是否建节点由 Doctor 裁。注意高时效铁律：财务季报本不入事实层。
**预防门禁**: 札记里的触发器应可被检查（如挂 TODO 带条件），不能只写在札记正文。
**来源**: 本次会话实读 SEC 原文；报告 `AI4ME/Anthropic招股书解读-20261105.md`。
**追记（2026-11-07 Doctor 裁 24A/24B · 🔄 已修待验）**: ⑤ 建 `company_Nscale`、`company_Lambda`（type=company · category=公司 · region=其他）与 `rel_Nscale_supplies_Anthropic`、`rel_Lambda_supplies_Anthropic`（supplies · weight 0.8）；**数值只取自** `AI4ME/Anthropic招股书解读-20261105.md` 第六节表「SpaceXAI 1,205 + Nscale 446 + Lambda 413」（亿美元）与 canonical `concept_AnthropicComputeCommitmentMismatch` 既有 S-1/A props（44.6/41.3 usd_bn）——props 键 `anthropic_commitment_up_to_caliber_official_usd_bn`=44.6 / `anthropic_commitment_caliber_official_usd_bn`=41.3 带 `_src`/`_unit`，边与节点 data_sources 用既有 S-1/A web: 源并 note 引用路径，edge.properties.source_note 写明来源；本地无 S-1/A 原文（`raw/核实/2026-11-05-Anthropic招股书S-1A核实札记.md` 不含金额），未另编数值。span 取解读表格行并标 span_note 非招股书原文子串。走候选件 promote 过门，canonical 7580/8183→7582/8185。24B：P0 触发器已挂 `brain/TODO.md` 待办段（「渊图 · Anthropic P0 触发器…（2026-11-07 Doctor 裁 24B）」）。
**附（工具行为）**: curl 取 sec.gov 对未声明身份的 UA 返回 403（`Your Request Originates from an Undeclared Automated Tool`）；内置浏览器在 sec.gov 页面内 fetch 可取 14MB 原文，DOMParser 转文本后可正则定位。


## [NOTE-20261108-001] 包一层 Python 跑 track_update 时，subprocess.run 中断会强杀子进程并残留 .lock；Terminal 工具的 command 只收 ASCII
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 功能性 PASS，✅ 交 Doctor 落。证据：`track_update.py:663-670` run_child 改 Popen、转发 SIGTERM/SIGHUP、SIGINT 空处理；`:598-605` cmd_run 首次信号后忽略后续 TERM/HUP、finally 删锁；持久测试 `test_dual_forwards_stop_signal_and_releases_lock` 通过（SIGTERM 后 rc=143、无锁、只调 1 个模型）；按原复现路径对进程组发 SIGINT 5 次，锁残留 0/5、第二阶段均未启动；`brain/.skills/update/SKILL.md:50` 已写 Terminal 传 cwd。限制：SIGINT 路径无持久化测试；中断后 dual 退出码 254（子进程 -2 截成 8 位）而非 130，属表象。
**状态**: ✅ 已修已验（2026-11-30 Doctor 问答板 4A 裁落 ✅ · 依据：未参与实施的审核者复验 PASS · 限制：SIGINT 路径无持久化测试；中断退出码 254 而非 130）
**优先级**: 🟡 中
**触发场景**: 为 `/update research files` 新增 `track_update.py dual`，由父进程依次拉起两轮 `run`，并在 Claude Code 里经 `run_in_terminal` 运行。
**硬证据/最小复现**: 独立审核者用假后端发进程组 SIGINT，后端收信号后 0.7 秒才退出时，`.lock` 残留 4/5；单发 SIGTERM 给父进程时，子进程和后端继续运行。`run_in_terminal` 的 schema 要求 `command` 为可打印 ASCII，含「行业研究」的 `cd` 命令会被拒收（依 schema 实读，未实跑）。
**根因**: `subprocess.run` 收到 KeyboardInterrupt 后只等 0.25 秒就 SIGKILL 子进程，子进程的 finally 来不及释放锁；父进程未转发 SIGTERM/SIGHUP。
**影响面**: `dual` 被中断后下一次运行报「已有批次在运行」；子进程失控时继续消耗额度。中文路径的命令无法直接经 Terminal 工具下发。
**修复/建议修法**: 父进程改用 `Popen`，转发 SIGTERM/SIGHUP，SIGINT 用空处理函数（不能用 SIG_IGN，会被子进程继承）；`run` 的信号处理在首次触发后忽略后续信号。Terminal 工具用 `cwd` 传中文目录。
**预防门禁**: `tests/test_track_update.py::test_dual_forwards_stop_signal_and_releases_lock`。
**来源**: 2026-11-08 `/update research files` 注册，未参与实施的审核者实测。

## [NOTE-20261109-001] 追踪件落盘时把检索摘要的数字挂到了不含该数字的来源上
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: PASS_WITH_LIMITS。限制：外部回源未重做（curl Fingrid 页只拿到 539 字节）。本条「修法」原写「用 WebFetch 回到具体页面」，与升格后的通用教训「WebFetch 也是改写摘要，以 curl 原页为准」不一致——以通用教训为准：回源一律 curl 原页，WebFetch 结果不作数字依据。
**状态**: ✅ 已修已验（2026-11-30 未参与实施的审核者子代理独立复验 PASS_WITH_LIMITS 代签 · 证据：`美国AI政策与产业追踪-民主党执政预期.md` L207 芬兰改「超过 3GW、约 68GW【摘要】S90」、8 月近 5GW 标「未回源」，L259/L318 改 EEI 25 州加 8 州待批，L203/L210 魁北克与马来西亚标「摘要，页面未定位」；11-19 复发订正在位（DeepSeek 札记 L37「500 亿美元」划线撤回、L17/L59 主体名改珩岫、中移投资）；已升格通用教训 L3953 追记）
**优先级**: 🟡 中
**触发场景**: 2026-11-09 把美国 AI 追踪件升 v2，直接使用本场 WebSearch 汇总里的数字和来源列表。
**硬证据/最小复现**: 未参与撰写的审核者回源：芬兰「已签近 5GW、询问超 50GW、约一成落地」与 Fingrid 半年报（超过 3GW、用电询问约 68GW）不符；大负荷电价州数已由 EEI 10 月更新为 25 州；魁北克电价、马来西亚 GW 等数字不在所标来源的可读内容中。
**根因**: WebSearch 汇总把多个页面的信息合并，只列一组链接，单个数字和具体页面没有一一对应；写入时按主题就近挂编号。
**影响面**: 追踪件 v2（提交前已订正）；此前交付的对话内推演使用过同批数字。
**修复/建议修法**: 落盘前对高影响数字用 WebFetch 回到具体页面；找不到页面的标「摘要，页面未定位」，不挂编号。
**预防门禁**: 落盘后由未参与撰写的审核者逐条回源，并检查孤儿来源。
**来源**: 2026-11-09 追踪件 v2 独立审核。
**追记（2026-11-19 · 同根复发第 2 次 · 跨项目第 2 例 → 应升格通用教训）**: DeepSeek 第二轮融资追踪，核实札记 `raw/核实/2026-11-19-DeepSeek第二轮融资追踪核实札记.md` §三 写「首轮投后另一说约 500 亿美元」，该说只出自本场 WebSearch 汇总，所读四篇原文均无；21 经济同篇「估值约500亿美元」说的是月之暗面（未参与实施的审核者 curl 回读查出，已撤）。同场另一形态：WebFetch 返回的是小模型改写的摘要，把出资主体「上海珩岫」写成「恒岫」、「中移投资」写成「中移资本」，curl 原文后才订正。根因同上：汇总/摘要层把多页信息合并改写，数字与主体名和具体页面脱钩。入图部分未受影响——手术脚本对每句入图原话做 `assert q in 原文摘录`（摘录来自 curl 原页），首验时数字已全部可回源。跨项目同族：风险日报 ERR-20261118-004（检索摘要的说法挂到不含它的来源上）。建议修法（补充）：① 入图或落札记的数字、主体名一律以 curl 原文为准，WebSearch/WebFetch 摘要只作线索；② 札记里来自摘要、未回到原页的说法标「摘要·页面未定位」，不与已核口径并列成「两说」。状态维持原条。

## [NOTE-20261110-001] 只读取数时查到 4 项、涉及 5 个节点的内部自相矛盾：属性键单位后缀与数值差千倍或十倍、描述与名称/属性互斥
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 已修 4 项 PASS（canonical 实读）：950PR/DT `plan_output_2026e_caliber_forecast_wan`=80/20/40 带 `_deprecated_note`；二代电子布 12 组 `_wan_m_per_month_*_caliber_industry_2026` 加废弃注；长鑫上市节点 `listing_date_caliber_official=2026-07-27`、`name_stale_note` 与两条废弃注；Meta 2025 两键废弃注；字节节点描述带【口径注·2026-11-10】；`rules/check_caliber_conflicts.py` 实跑 OK exit 0。整条不闭：`company_CXMT` 描述仍写「2.8-3万亿」「市值一度突破3.3万亿」；`metric_OpticalModuleOrderFulfillment2026E` 描述仍写「方向与 EML 缺口 70%……（P1 已核）一致」；200G EML 仍只见 70% 一种写法；11-17 伴随键复发修法未实施（`Database/行业研究/CLAUDE.md:63,75` 措辞未改、通用教训未升格），伴随键规程须 Doctor 裁。
**实施（2026-11-30 · CC · Doctor 问答板「全按推荐」）**: 6A：手术脚本 `surgery3_20261130_note1110_residual.py`（候选件 `mapping/行业知识图谱_v2_20261130_note1110_residual.json`，清单 `mapping/_manifest_20261130_note1110_residual.json`）经 `kg_promote` 落图，7757/8355 不变，第 7/11/18/19/20/22/23 项通过，印章更新、wiki 刷新。三处描述均末尾追加、不删旧句：`company_CXMT` 加【口径注】（市场转述「2.8-3万亿」「一度突破3.3万亿」未核，P0 口径募资 579.19 亿、收盘总市值约 3.28 万亿自算）；`metric_OpticalModuleOrderFulfillment2026E` 与 `concept_OpticalModuleLongTermSupplyAgreement` 加【订正】。**新发现**：回源检索 `raw/` 全部 .md，调研情报局 08-19 原文无「70%」，原文里「缺口超 70%」指的是磷化铟衬底（帕米尔 2026-10-11 研究员专栏等 7 处），未找到 200G EML 本体缺口 70% 的原文；~~条目原写的「20–30%（P1 多源）」在 raw 中也未检到，故未补该数字。~~〔此句有误，2026-11-30 复验指出并已更正：raw 中有帕米尔 06-09（约 30%）、08-12 与 09-03（至少 20%-30%）、10-19（约 30%）原文；CC 当时的检索式只认「20-30%」，漏了「20%-30%」写法。已用 `surgery4_20261130_eml_gap_correction.py` 经 `kg_promote` 在两个光模块节点再追加【补正】，7757/8355 不变、门禁全过；另「调研情报局 08-19 原文无「70%」」准确说法是「原文无 EML 缺口 70%」，原文有「百分之七八十」指 2027 订单完成率〕伴随键：`Database/行业研究/CLAUDE.md` 第 22 项与手术规范第 5 条补「`<键>` 取锚前指标名、伴随键不含 `_caliber_`」（备份 `_bak/CLAUDE.md.bak_2026-11-30_companion-key`），升格通用教训 G-X304。
**复验（2026-11-30 · 未参与实施的审核者 · 第二轮）**: 改动面恰 2 个节点、印章一致、四处帕米尔原文措辞准确（06-09「整体缺口从早前20%-30%收窄至5%-10%」主语为 100G EML，补正未引）；指出 metric 节点【补正】错引前句、两节点把 2026/2027 与 Lumentum 全部 EML 口径并写。CC 已用 `surgery5_20261130_eml_wording.py` 经 `kg_promote` 再追加【更正】【口径注】（7757/8355、门禁全过、`run_all` 23/23），该处待轻量复验。
**状态**: 🔄 部分已修（2026-12-04 未参与实施的审核者核对：已过——登记 4 项与字节节点口径注〔2026-11-10 独立验收 PASS_WITH_LIMITS、2026-11-30 复核 PASS〕、company_CXMT【口径注】与「70% 实指磷化铟衬底」〔2026-11-30 代签〕、EML 20%-30% 补正〔2026-12-01 代签〕；长鑫首日市值几种写法与募资 295 亿已在 `concept_CXMTListing2026YE` 描述里注明是口径差、不统一。仍未过三项：① 伴随键规程——渊图 CLAUDE.md 第 22 项与手术规范第 5 条已补，G-X304 仍 🔄 待独立验收；② 长鑫 HBM 月产能多节点缺时点锚，没处理（canonical 实扫 `company_CXMT_HBM`、`product_CXMT_HBM3`、`metric_CXMT_HBM_Capacity_2026_2027` 等节点都有月产能说法）；③ Meta 2025 年真值待 P0 回填——`metric_MetaAICapex2025` 描述首句「660-720 亿美元」仍无源文，节点口径注写「待 P0 回填」，两个旧键只加了废弃注）（原：🔄 已修待验（2026-11-30 未参与实施的审核者复验：事实订正子项「company_CXMT【口径注】」「70% 实指磷化铟衬底」PASS，审核者代签 ✅〔证据：Tushare daily 688825.SH 2026-07-27 pre_close 8.66 / close 49.00 / +465.82%，668.81 亿股×49.00≈3.28 万亿、×8.66≈5792 亿自洽；raw 帕米尔 2026-10-11「磷化铟衬底…缺口超过70%」；调研情报局 08-19 无 EML 缺口 70%，「百分之七八十」指明年订单完成率〕；2026-12-01 未参与实施的审核者轻量复验：子项「EML 20%-30% 补正」（surgery4＋surgery5）PASS，审核者代签 ✅〔证据：canonical 对 `backups/…bak_pre_promote_20261130_235213` 逐节点比对恰 2 节点仅 description 末尾追加、边与顶层键不变、7757/8355；`_gate_stamp.json` sha256 04671038…c5cc 与 canonical 一致；metric 节点【补正】前无「数值待核」；raw 帕米尔 06-09「2026年全球200G EML…缺口比例在30%左右」、08-12/09-03「明年…200G EML…至少20%-30%的缺口」、10-19 Lumentum「明年需求缺口约30%」与【口径注】年份/范围一致；限：首段 70% 原句按只追加规范保留、靠订正对冲〕；伴随键规程见 G-X304（🔄）；长鑫 HBM 月产能四节点时点锚仍开））
**优先级**: 🟡 中
**触发场景**: 2026-11-10 为「中国 AI 硬件 2027 边际变化」推演稿只读抽取 canonical（7582 节点 / 8185 边），未改图。
**硬证据/最小复现**: 读 `mapping/行业知识图谱_完整数据库.json` 对应节点的 description 与 properties（主会话实读）：
1. `product_Ascend950PR.plan_output_2026e_k=800000`、`year_end_extra_output_2026e_k=200000`；`product_Ascend950DT.plan_output_2026e_k=400000`，而同一节点 `total_shipment_2026e_k=750`、`pr_shipment_2026e_k=625`、`dt_shipment_2026e_k=100`。同为 `_k` 后缀，量级差约千倍；前者按键名读是 8 亿、4 亿颗。
2. `concept_Gen2ClothGlobalCapacityLandscape2026`：描述「月总产能约 250–300 万米」，属性 `total_capacity_k_m_per_month_current=250`（按键名为 25 万米），各厂分项同样小十倍。
3. `concept_CXMTListing2026YE`：名称「长鑫存储 2026 年底上市」、属性 `ipo_timing="2026年底"`、`valuation_2026e_rmb_bn="140"`；描述却写「2026 年 7 月 27 日登陆科创板，发行市值约 5792 亿元……收盘总市值约 3.28 万亿元，登顶 A 股市值榜首」。上市日另有外部检索摘要作 07-16，未核；3.28 万亿元未核。
4. `metric_MetaAICapex2025`：描述「2025 年指引约 660–720 亿美元」，属性 `ai_capex_2025_low/high_usd_bn=130/145`，与同节点 2026E 的 135/145 近乎相同，疑把 2026 口径写进 2025 键。
另有未证实的疑点（只列不判）：`metric_ByteDanceCapex2026` 描述「调升至 800 亿」与属性 `total_2026_usd_bn=100` 币种和口径不明；长鑫 HBM 月产能多节点三种说法；200G EML 缺口 70% 与 20–30% 并存。
**根因**: 推断为转录批抽取时键名单位后缀由模型自拟，未与数值量级对账；08-16 普查订正和 11-05 增量只改了描述，旧名称与旧属性原样保留。未回源核对原文。
**影响面**: 按属性键取数的消费端（龙鱼五力、追踪研究、kb 检索摘要）会读到错量级或过期口径；本次推演稿对上述节点只引描述并标注，不用属性值。
**修复/建议修法**: 回源文确认真值后走手工 patch：错单位旧键按规范加 `<键>_deprecated_note`、新值用 `_caliber_` 锚键；长鑫节点改名或在描述首句加时效标记，旧属性加过时标注。
**预防门禁**: 第 22 项只查「新增数值键有无口径锚」，不查键名单位与数值量级是否一致；可考虑对 `_k`/`_mn`/`_bn` 后缀键做同节点同族量级对账，以及描述被订正时提示同节点名称和属性是否仍与之相容。是否加闸归 Doctor 裁。
**来源**: 2026-11-10 推演稿取数；未参与本稿撰写的子代理先报疑点，主会话实读 4 个节点确认。
**修复追记（2026-11-10 · Doctor 令「核实并修复」· 状态 🔄 已修待验）**: 子代理回源定真值，主会话在手术脚本里对源文做子串断言后经 `kg_promote` 落图（`surgery_20261110_note1110_unitfix.py`，清单 `mapping/_manifest_20261110_unitfix.json`；`kg_promote` 当场输出第 7/11/18/19/20/22 项通过，7582/8185 不变）。只追加，不改名、不改旧值。实际改动 7 个节点：登记的 4 项对应 5 个节点（950PR 与 950DT 各一），加同批回源确认的 2 个；另有 `metadata.updated_at`。改前备份 `backups/行业知识图谱_完整数据库.json.bak_pre_promote_20261110_033833`。
1. 昇腾 950PR/DT：源文（帕米尔 06-22）为「规划产量 80 万片、年底可能另加 20 万片晶圆；DT 40 万片」。新增 `plan_output_2026e_caliber_forecast_wan` 等锚键，旧 `_k` 键加 `_deprecated_note`。源文「片」指颗还是晶圆未明，`_unit` 照录。DT 的 `*_shipment_2026e_k=750/625/100` 是 09-29 出货口径（千颗），无错。
2. 二代电子布：源文单位是万米/月。12 个 `_k_m_` 旧键各加 `_deprecated_note`，新增 12 个 `_wan_m_per_month_*_caliber_industry_2026` 键。
3. 长鑫上市节点：上市公告书（巨潮 P0，子代理实读）确认 2026-07-27 上市、发行价 8.66 元、募资 579.19 亿元（超额配售前）；描述追加时效标注（含首日收 49.00 元、+465.82% 与自算收盘市值约 3.28 万亿元），新增 `listing_date_caliber_official`、`listing_date_src`、`name_stale_note` 与一条 P0 `data_sources`，`ipo_timing`、`valuation_2026e_rmb_bn` 加 `_deprecated_note`，名称未改。
4. Meta 2025 键：三篇入库源文均无 2025 年出处，两键加 `_deprecated_note`；描述首句「660–720 亿美元」同样无源文原话，待 P0 回填。
5. 同批回源确认并一起处理：`concept_HWAscend950DTABFSubstrate` 的 2027 键来自源文「明年昇腾950指引是280-300万颗」（缺 HBM 时 240–250 万），源文未分型号，挂为 DT 出货存疑，且旧键 low=2400 取的是缺口下沿；已加锚键、废弃注和 `shipment_2026e_k_units_note`。读作「950 全系」是据帕米尔 07-22（2027 年 950 约 270–280 万颗）的判读，未经第三源确认。2026-11-10 Doctor 裁「保留」：节点现状不回退，键名 `ascend950_total_*` 不改，判读依据与不确定性以节点内注记为准。`metric_ByteDanceCapex2026` 属性（11-03，1000 亿美元）无错，描述里的「800 亿」是 5 月 P3 传闻口径，已加注。
首跑被第 18 项拦停一次：伴随键与上下限后缀写在 `_caliber_` 锚段之后会被判同指标同口径多值，改为把 `_low/_high` 放进锚前、伴随键不带锚后通过。
**独立验收（2026-11-10，未参与实施的审核者）**: PASS_WITH_LIMITS。实跑确认：对改前备份逐节点比对，变动恰为 7 个节点，旧键 0 删除、0 改值，name/type/aliases 未动，描述均为纯追加，边逐条相同；`check_caliber_conflicts.py` OK，`bare_alias_check.py` exit 0，`tests/run_all.py` 21/21，印章与 canonical sha256 一致；各真值与源文一致，长鑫上市公告书 98 页实读一致。限制：第 7/11/19/20/22 项门禁未重放（`kg_promote` 无 dry-run）；「660–720 三篇均无原话」只复查了帕米尔一篇。验收者指出的两处措辞（「950 全系」说得过满、长鑫废弃注日期自相矛盾）已由 `surgery2_20261110_note1110_wording.py` 经门禁订正（清单 `mapping/_manifest_20261110_unitfix_wording.json`），第二次改前备份 `backups/行业知识图谱_完整数据库.json.bak_pre_promote_20261110_205833`。另一名未参与实施的复验者对这次措辞订正判 PASS_WITH_LIMITS：改动只及这两个节点的 4 个字符串属性与一句描述追加，数值键与旧键未动，新措辞与 10-26、07-22 源文相符，印章一致，`tests/run_all.py` 21/21；限制同上（门禁未重放）。ABF 节点描述里早先追加的「指 950 全系」一句仍在，靠其后的【订正】句对冲，键名 `ascend950_total_*` 也带这一判读。两次 promote 均触发 wiki 重生成（`wiki/product_ascend950pr.md`、`product_ascend950dt.md` 等）。状态保持 🔄，未标 ✅。
**仍开（未在本次处理）**: 长鑫首日市值全库四种写法（2.8–3.0 / 3.0 / 3.28 / 3.3 万亿）与募资 295 亿对 579.19 亿并存；长鑫 HBM 月产能四节点缺时点锚；200G EML 缺口 70%（P2 单源）与 20–30%（P1 多源）并存，且 `metric_OpticalModuleOrderFulfillment2026E` 把 P2 数字写成「方向与 P1 已核一致」。
**同根复发追记（2026-11-17 · 第 2 次 · 应升格通用教训）**: `outputs/surgery_20261117_deepseek_hetero_train.py` 首跑 `kg_promote` 被第 18 项拦停（canonical 未动）：伴随键写成 `params_threshold_caliber_industry_src`/`_unit`、`mfu_caliber_self_reported_src`、`chip_count_caliber_market_rumor_src`，检测器按 `{指标}_caliber_{scope}` 解析后判「同指标同口径多值」3 处。改为不带锚的 `params_threshold_src`/`_unit`、`mfu_src`、`chip_count_src`（沿 `surgery_20261115_oracle_rpo_fix.py` 写法）后通过（锚键 57 · 真冲突 0）。**根因补充**：`Database/行业研究/CLAUDE.md` 第 22 项与手术规范第 5 条写「`<键>_src`/`<键>_unit` 伴随键」，`<键>` 易被读成完整锚键；两次复发都按这句写。**建议修法**（待 Doctor 裁，未实施）：① CLAUDE.md 两处补一句「伴随键的 `<键>` 取锚前的指标名，伴随键本身不得含 `_caliber_`」；或 ② 第 18 项把以 `_src`/`_unit`/`_note` 结尾的键排除出取值比较。状态维持 🔄。

**追记（2026-12-06 · 同族复发 · 曦智对账只读场 · 🔄 待修复）**: `company_Lightelligence`（updated_at 2026-09-24）实读，未改图：① `rd_expense_2023_2025_cny_bn`=[2.8, 3.52, 4.79] 与同节点 `rd_share_of_revenue_2025_pct`=450.4、`revenue_2025_cny_mn`=106 互斥——按键名 4.79 bn=4790 百万元，研发/收入应约 4500%；按 450.4% 反推 2025 研发约 4.77 亿元，数值实为亿元，键名后缀 bn 错十倍；`rd_expense_2026h1_cny_bn`=3.5 同形，疑同错（未回源）。② `cumulative_loss_2023_2025_cny_bn`=24.91 与 `cumulative_loss_2023_2025_hkd_bn`=52.7 互斥（52.7 港元 bn 约合 48 人民币 bn），至少一键单位或口径错，未回源判定哪个。另疑（推断，未读披露易原文，不计实错）：`cornerstone_unlock`「11.68% 股本」、`shareholder_unlock`「79.36% 股本」分母实为 H 股约 7680 万股（897.46 万/0.1168≈7684 万；12-02 配售 400 万股=扩大后 H 股 4.95% 反推一致），媒体按总股本口径为 9.54%，写「股本」易误读。**影响面**：龙鱼周班 longyu-equity-thesis-weekly 经 `brain/portable/skills/equity-thesis/references/resources.md` 把 `company_Lightelligence` 列为案例主节点；研发、累计亏损被直接引用时量级错十倍。**建议修法**：同本条——回源招股书/半年报后新增正确单位口径锚键，旧键不改名、加 `_deprecated_note`；股本占比补「分母=H 股」。修不修归 Doctor 裁。**来源**：2026-12-06 Code 标签会话「对一下渊图最近的曦智文章」。

## [NOTE-20261111-001] track_update 门禁四处缺陷：数字门禁按字面匹配误拒、长文本硬截断、「修正」关系绕过窗口门禁、发布日早于窗口的条目被采信
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: FAIL（四处缺陷全在，状态准确）：① 单位/量级未归一，`missing_numbers` 实跑「75MW」对 "75 megawatts"、「1000万」对 "10 million"、「350亿美元」对 "$35 billion"、「15万」对 "150,000" 均判缺失（「3.5万个」「70亿至100亿」「2.8倍」对原文能过，误拒出自 WebFetch 转述文本）；② `track_update.py:315-320` clean() 仍 `text[:limit]` 硬切无标记；③ `:388`、`:395`「修正」仍同时豁免窗口与重复链接门禁，测试 `test_old_date_allowed_for_correction` 固化了该行为；④ published 仍由模型自填未对照页面。最小修法：① 归一 万/亿/十亿/百万/MW/megawatt，比对原始抓取文本；② 超限拒收或句界截断加「…」；③「修正」须指明被修正块号，否则按新增过门禁；④ 日期以抓取页面发布时间为准。修不修待 Doctor 定。追记写的「应升格通用教训候选」尚未落。
**实施（2026-11-30 · CC · Doctor 问答板「全按推荐」）**: 7A：`track_update.py` ① 新增 `MAGNITUDE` 量级折算与 megawatt/gigawatt/kilowatt 归一，来源一侧另收不带单位的 ≥4 位大数（`bare_pairs`），实测 75MW↔75 megawatts、1000万↔10 million、350亿美元↔$35 billion、15万↔150,000 均对上，12亿↔12.5亿、美元↔人民币仍拒；② `clean()` 超长改为尽量句界截断并加「…」；③「修正」须在 affects/summary 写明研究里已有的 `U-YYYYMMDD-NN`，否则按新增过窗口门禁与重复链接门禁，提示词第 6 条同步；④ 新增 `page_dates()`，来源文本里认得出日期时 published 必须是其中之一（拒收「发布日期与来源不符」），认不出则照收并在提案注「发布日期未能与来源对照」。限制：① 中「比对原始抓取文本」做不到——后端 WebFetch 只返回改写摘要，转述类误拒仍在。备份 `_bak/track_update.py.bak_2026-11-30_gate4`、`tests/_bak/test_track_update.py.bak_2026-11-30_gate4`。测试 76/76（改 1 条、新增 4 条），新增 4 条负向测试在旧版上全部失败。
**复验与补丁（2026-11-30 · 未参与实施的审核者 PASS_WITH_LIMITS → CC 补）**: 复验用 12 次运行真实 stream 回放 211 条数字门禁，10 条真误拒翻为通过、0 条新误拒；新增 4 条测试对旧版全失败。复验构造出的误放已补：① 人民币量级不再对上外币——USD/US$/$、EUR/€、JPY、KRW/₩ 及「billion dollars/euros/yen/won」先归成带币种单位，「350亿元」对 USD/€/yen/won 的 35 billion 均拒；② 来源裸数只认带千分位逗号的（如 150,000），年份「2000」、电话、编号不再作依据。日期门禁回放约 2% 误拒（WebFetch 摘要只留事件日期）已减：URL 路径里的日期也算来源日期、±1 天容许时区差、认「November 20th, 2026」。拒收原因里的数字改为不带指数写法。新增 2 组用例，78/78，`run_all` 23/23。仍有的限制：引用研究里任意一个已有块号即可让「修正」绕过窗口门禁（只能核块号存在，核不了语义）；`11/20/2026`、`20.11.2026` 不认；WebFetch 改写摘要导致的转述类误拒仍在。
**第三轮（2026-11-30 · 审核者二轮复验 FAIL → Doctor 裁「收紧，宁可误拒」）**: 二轮复验构造出 4 类新误放（HK$/A$ 等被当美元、「亿元」塌成无单位对上 £/CHF/INR、千分位裸数绕过币种、「千亿」解析成千），日期 ±1 天与 URL 日期又让 ④ 原例（页面 Nov 9、填 11-10）被采信。同一放宽思路连续两轮出新漏洞，改方法：数字先按旧版原样比，对不上时才允许折算，且两边币种须一致（同无币种或同一可识别币种），认不出的币种一律记 OTHER、不参与折算；去掉裸数匹配；补「千亿」「trillion」「GW/MW/KW」折算；日期回到严格核对（不认 URL 日期、不放宽 ±1 天，保留序数日识别）。26 个点名与新构造用例全部符合预期；测试 79/79（新增「折算须同一已知币种」「日期严格」两组，④ 原例回归用例在内），`run_all` 23/23。代价：15万↔150,000 这类真误拒回来（Doctor 已接受）。
**第四轮（2026-12-01 · 审核者三轮复验 FAIL → Doctor 裁「去掉折算，回到原版比法」「认不出日期照收并注明」）**: 三轮复验仍构造出误放（文本里英镑/港币/新台币/万日元等不在单位表，币种被丢后折算对上人民币或美元来源；HK $ 带空格当美元；GWh 当 GW）。按纪律停止补丁、交 Doctor 裁定后：`track_update.py` 的 UNITS/NUMBER/RANGE/UNIT_ALIAS 与 `number_pairs`/`missing_numbers` 整段恢复为改动前原版（脚本比对与 `_bak/track_update.py.bak_2026-11-30_gate4` 逐字一致，仅多一句说明），故相对原版不存在新误放；① 的已知误拒（75MW↔75 megawatts、15万↔150,000 等）照旧。保留：② 截断加「…」、③「修正」须写研究里已有的块号、④ 发布日期严格核对（来源认得出日期时 published 必须是其一，认不出照收并注明，Doctor 裁维持）。测试 77/77（折算类正向用例删除，改为「不做量级换算」负向组），`run_all` 23/23。已知限制：真实事故 Romulus 条（只抓到标题、无日期）仍照收（降摘要 P2 并注明）；正文中引用链接里的日期、「Mayor 10, 2026」这类词会扩大可对照日期集合；「修正」引用任一已有块号即可绕过窗口门禁。
**状态**: ✅ 已修已验（2026-12-01 Doctor 落 ✅ · 依据：② 截断、③「修正」须写块号、④ 日期严格核对经未参与实施的审核者多轮复验；① 按 Doctor 2026-12-01 裁回到原版比法，代码与改动前逐字一致；测试 77/77、`run_all` 23/23 · 限：① 原有误拒照旧；认不出日期照收并注明（Romulus 类仍收、降摘要 P2）；正文引用链接与「Mayor 10, 2026」类词会扩大可对照日期；任一已有块号可让「修正」绕过窗口门禁）
**优先级**: 🟡 中
**触发场景**: 2026-11-11 `/update all` 运行 `track_update.py dual --apply --force --ids us-ai-policy,ai-agent,shengyi-sif,cpo-stage,optical-comm`，写入 5 个 `U-20261111-01` 块后由未参与实施的审核者回源核验。
**硬证据/最小复现**: 运行产物 `Database/行业研究/outputs/track_updates/20261111_023211_456585/*.proposal.json`。① 6 项拒收里 4 项被审核者判为误拒：拒收理由是来源缺「75mw」「100亿、70亿」「1000万」「3.5万」，审核者实读来源分别有 "exceeding 75 megawatts"、「70亿至100亿之间」、"10 million"、「约3.5万个」。② `cpo-stage` 第 1 条进展文字在「Counte」处被 300 字上限截断；多条来源名被 60 字上限截断（如缺右括号）。③ `cpo-stage` 第 3 条（源杰科技前三季度）关系标「修正」，实为新增数据点，且数据属窗口外。④ `us-ai-policy` 第 3 条来源页面发布于 2026-11-09 22:43，早于窗口起点 2026-11-10，仍被采信（URL 路径写 11/10，条目日期填 11-10）。
**根因**: ① 数字门禁对条目数字与来源文本做字面匹配，中英文单位、区间写法、大小写不同即判缺失（审核者据拒收理由与来源对照得出，程序代码未读）。② 截断按字符数硬切，不在句界收束、不留标记。③ 格式标准第 6 节对「修正」关系豁免窗口与重复链接两道门禁，而关系字段由模型自填。④ 条目日期由模型填写，门禁未与页面实际发布时间对照（推断，未读代码）。
**影响面**: ①是 fail-closed，无错误内容写入，但漏记窗口内进展（本批 4 条）。②③④会让不完整或不合窗口的条目进入增量记录区，靠独立回源核验兜底。涉及全部 5 项追踪研究。
**修复/建议修法**: ① 数字比对前做单位归一（万、亿、million、MW 等）并容许区间两端换序；② 截断改在句界并加省略标记，或超限即拒收重写；③ 「修正」关系要求指明被修正的既有块号或原句，否则按「新增」过门禁；④ 日期门禁以抓取到的页面发布时间为准。是否修改由 Doctor 定，本条不授权修复。
**预防门禁**: 修复前，`/update research files` 第 4 步的独立回源核验须同时看 `rejected`（查误拒）与关系为「修正」的条目。
**来源**: 2026-11-11 `/update all` 独立核验（未参与实施的审核者实读 22 条来源与 6 项拒收）；本批已在四份研究文件追加 `U-20261111-02` 修正块，4 条误拒未回补。
**追记（2026-11-13）**: 上句「4 条误拒未回补」已过时。Doctor 2026-11-11 令「误拒回补」后，4 条已以补录块 `U-20261111-03` 写入 `us-ai-policy`（1 条）与 `ai-agent`（3 条加检验点 6），经未参与实施的审核者回源核验落「已核 2026-11-11」（行业研究仓 `58ff7495`）。博伊西 6 个月暂停令一条来源打不开，未回补。门禁本身未改，状态不变。
**追记（2026-11-14 · 同根复发第 2 次）**: 2026-11-13 `/update all` 定时班 `outputs/track_updates/20261113_223743_564778`（第二阶段）与 `20261113_221933_877118`（第一阶段）共 4 例数字误拒：NationalDesk 原文 `$35 billion` 被判「350亿美元未出现」、dataconomy `$35/55 billion` 同理、CBS `150,000/50,000 square feet` 被判「15 万、5 万」缺失、华尔街见闻中文原文有「约为后者的2.8倍」仍被拒——最后一例说明门禁比对的可能是抓取工具返回的英文转述而非原始页面，单位归一修不掉这一类。另见新缺口：门禁不检查「原文」标签是否真是一手文件，ai-agent 5 条新闻被标「原文」未降级（已以修正块 U-20261113-02 订正）。Doctor 2026-11-14 批回补 2 条（us-ai-policy U-20261113-02、ai-agent U-20261113-03）。同族已两次复发，**应升格通用教训候选**（门禁拿转述文本当原文比对）。

## [NOTE-20261114-001] 价格层「历史对比」行的 as_of 常写成研报发布日而非基期日
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 下游闸 PASS（白泽 `fetch_yuantu_prices.py:240-244` 历史行要求 as_of 严格早于 _file_date，否则计 `drop_hist_backdate_fail`）；根因仍在 `kg_ingest.py:243` 提示词「报告未明示则用 {report_date}」。新发现两点：现存 88 条历史类行中 as_of 等于报告日 40 条，另有 5 条 as_of 晚于报告日（本条原未登记）；另一消费端 `prices/price_query.get_series(horizon='历史对比')` 无此闸，会把这些行按 as_of 排成序列返回。入库侧最小修法（须 Doctor 裁）：历史对比行抽不到基期日留空，入库拒收 as_of ≥ 报告日的历史行。维持 ⚠️。
**实施（2026-11-30 · CC · Doctor 问答板「全按推荐」）**: 8A：`kg_ingest.py` 价格抽取提示词 as_of 改为「历史对比填基期日，报告没写基期日填 null，不得用报告日」；`prices/price_query.py` 新增 `_report_date()`（文件名开头日期或名中 20YYMMDD）与 `hist_backdate_ok()`；写入口 `append_prices` 对历史对比行缺 as_of（不再回落入库日）或 as_of ≥ 报告日一律拒收；`get_series` 对历史对比行同款过滤，报告日不明 fail-closed（与白泽 `drop_hist_backdate_fail` 同口径）。备份 `prices/_bak/price_query.py.bak_2026-11-30_histgate`、`_bak/kg_ingest.py.bak_2026-11-30_histasof`。存量不改：现有 84 条历史对比行中 53 条被查询闸挡下（38 条 as_of=报告日、11 条晚于报告日或为 `2026-01` 这类月精度、4 条报告日不明）；全仓无代码以 horizon=历史对比 调 get_series，属预防。新增 `tests/test_price_hist_backdate.py` 12/12（含 6 条负向），`tests/run_all.py` 23/23。
**复验与补丁（2026-11-30 · 未参与实施的审核者 PASS_WITH_LIMITS → CC 补）**: 复验 84 条逐条分类与白泽口径重放 0 分歧、12/12、对旧版 6 条负向全失败；限制之一「闸只认 horizon=历史对比，白泽另收 历史/对比历史/对比/历史对比（去年）」已补：`price_query.HIST_HORIZONS` 与白泽同集合，写入口与查询闸均按集合判，新增 2 条用例（14/14），全库历史类 88 条中 55 条被挡，`run_all` 23/23。仍待 Doctor 裁的方向：① `2026-01` 这类月精度基期是否归一到当月 1 日（现 fail-closed 拒收，与白泽一致）；② 历史对比行抽不到基期日时整行拒收还是留空入库（现为拒收；报告日不明的行写入口照收但查询闸不返回）。
**状态**: ✅ 已修已验（2026-12-01 Doctor 落 ✅ · 依据：未参与实施的审核者复验 PASS_WITH_LIMITS 与补丁后 `test_price_hist_backdate.py` 15/15、`run_all` 23/23；月精度基期与缺基期日整行拒收按 Doctor 2026-11-30 裁维持；限：报告日不明的历史行写入口照收但查询闸不返回，「历史正常行情」3 行不在 HIST_HORIZONS，`_report_date` 比白泽 `_file_date` 宽）
**优先级**: 🟡 中
**触发场景**: 2026-11-13 白泽大宗 `fetch_yuantu_prices.py` 新增 `ref_changes()`，想用 `prices/commodity_prices.jsonl` 同规格两期点价算参考涨幅，基期取 horizon 为「历史对比 / 历史 / 对比」类的行。
**硬证据/最小复现**: 当日实读 90 条历史类行中 48 条的 `as_of` 等于来源研报文件名里的发布日（`source_file` 解析出的日期），并非所比较的基期日；直接当基期用会把「两期」算成同一天或倒挂。
**根因**: 抽取时 `as_of` 默认填报告日，历史对比行没有单独抽取基期日期字段。
**影响面**: 所有用价格层做「同规格两期」比较的消费端（目前只有白泽大宗 ref_changes）；`latest.json` 快照取最新点不受影响。
**修复/建议修法**: 入库侧——历史对比行抽取原文给出的基期日写 `as_of`，抽不到则留空并标注，不以报告日充数。下游现行绕法（白泽已实施）：历史类行只作基期，且须 `as_of` 早于 `source_file` 解析出的报告日，否则排除；`ref_stats` 记排除计数。
**预防门禁**: 新消费端引用价格层历史类行时，先查该行 `as_of` 是否等于来源报告日。
**来源**: 2026-11-13 白泽大宗会话（agents/白泽/logs/2026-11-14-待核验四态与持续性断更修复及看板重渲.md）；代码 `Projects/Financial/白泽大宗/scripts/data_collection/fetch_yuantu_prices.py` `ref_changes` / `_file_date`。

## [NOTE-20261123-001] 入库流程第 3 步 `| tee` 收不到 kg_ingest 日志——日志走 stderr，`$BATCH` 只是碰巧抓到
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: PASS。限制：11-23 后尚无真实 batch 跑过新命令；「kg_ingest 另打一行 stdout」为可选项未做，不影响闭环。
**状态**: ✅ 已修已验（2026-11-30 未参与实施的审核者子代理独立复验 PASS 代签 · 证据：`Database/行业研究/CLAUDE.md` L238 已为 `2>&1 | tee /tmp/kg_batch.log`、L237 有说明；`kg_ingest.py:60` basicConfig 未指定 stream（写 stderr）；最小复现：仅 `| tee` 捕获 0 字节，`2>&1 | tee` 后 $BATCH 正则可抓到产出文件名；仓内其余 kg_ingest 命令均不带 tee；已升格 G-X289）
**优先级**: 🟢 低（初登记写成「`$BATCH` 为空」，同日 Doctor 实跑 grep 抓到文件名，已订正影响面）
**触发场景**: 2026-11-23 帕米尔十三篇批，Doctor 终端照 `Database/行业研究/CLAUDE.md`「新研报入库流程」第 3 步跑 `python3 kg_ingest.py --batch … | tee /tmp/kg_batch.log`；CC 在沙箱挂后台监听等日志出现「最终图谱」。
**硬证据/最小复现**: batch 逐篇处理期间 `/tmp/kg_batch.log` 一直 0 字节（`ls -la` 实读）；跑完后 2786 字节、INFO/WARNING 行 0 条，内容全是 batch 后自动跑的 quarterly_recheck / region_classify 的 stdout（其中「✓ 写回 …_13篇.json」使 `$BATCH` 的 grep 恰好命中）；`kg_ingest.py` 第 60 行 `logging.basicConfig(level=…, format=…)` 未指定 stream，Python 默认写 stderr，第 1833 行「批量完成：…最终图谱 →」也经 logger 输出。
**根因**: 管道只接 stdout；文档命令自 ERR-20260703-001 起沿用 `| tee`，从未在实际日志上验证过 `$BATCH` 非空。
**影响面**: 逐篇告警（span、撞名闸、cite 待复核、日期漂移）与「最终图谱 →」行不进日志，事后无法从日志复盘；`$BATCH` 依赖 quarterly_recheck 的打印格式才非空，复检改输出或失败即落空（落空时第 5 步 `kg_promote` 在用法检查处拦停，属安全失败）；读该日志判 batch 进度的监听在逐篇阶段永久静默（本场 CC 监听即空等，已停）。
**修复/建议修法**: 文档第 3 步改为 `2>&1 | tee`（2026-11-23 已改）。可选：kg_ingest 在结尾把产出文件名另打一行到 stdout。
**预防门禁**: 监听外部进程优先盯产物文件（如 `mapping/行业知识图谱_v2_*_N篇.json` 出现），不盯可能走 stderr 的日志；文档里的捕获命令须用真实输出验证一次。
**来源**: 2026-11-23 Code 标签会话（渊图新进 raw 资料 · 帕米尔十三篇批）。

## [NOTE-20261123-002] 备份文件名的时钟与文件 mtime 相差 8 小时——按文件名排序回放会把旧状态排到后面
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 风险属实、未修：`rules/kg_promote.py:190` 仍用 naive `datetime.now()`。逐个对照 11 月 `bak_pre_promote_*`，偏 +8 小时的有 3 份而非 1 份：`20261107_112950`（mtime 03:29:52）、`20261107_115506`（mtime 03:55:07）、`20261113_085340`（mtime 00:53:42），11-07 两份不影响排序但原条目漏记；`shutil.copy` 不保留源 mtime，mtime 即备份时刻，「以 mtime 为准」成立。改带时区时戳会影响 `bak_pre_promote_*` 下游匹配，须 Doctor 裁。其他备份族（bak_pre_recheck 等）未扫。维持 ⚠️。
**状态**: 📌 常驻（2026-11-30 Doctor 问答板 9A 裁 · 约定：备份回放与排序一律以文件 mtime 为准，不改命名；偏 +8 小时的已知 3 份见复核行 · 90 天复核 2027-02-28）
**优先级**: 🟢 低
**触发场景**: 2026-11-23 为第 23 项门禁做历史回放，按文件名排序遍历 `backups/行业知识图谱_完整数据库.json.bak_pre_promote_*`，相邻两份对比。
**硬证据/最小复现**: `…bak_pre_promote_20261113_085340` 的 mtime 为 2026-11-13 00:53:42（`stat` 实读），内容 7582/8185、不含 11-13 批增量，实为当日最早一份；文件名时钟比 mtime 快 8 小时。按名排序后它落在 `…_051615`（7652/8230）之后，回放报出「59 处存量键被删」的假事故（含 `company_Anthropic.aws_contract_*`、`main_basis_note_20261113`）；核 canonical 现值这些键全在。
**根因**: 生成该备份的进程与其余进程时区不同（疑一处用 UTC+8 时钟命名、系统为另一时区），`kg_promote` 用 `datetime.now()` 命名，未带时区。
**影响面**: 任何按备份文件名推断时间线的考古、回放、对账；canonical 内容不受影响。
**修复/建议修法**: 时间线以 mtime 或文件内 `metadata.updated_at` 为准；可选：备份名改用带时区的时戳。
**预防门禁**: 按备份回放前先按 mtime 排序，并核相邻两份节点数是否单调或有已知手术解释。
**来源**: 2026-11-23 Code 标签会话（问答板 31A 落地时历史回放）。

## [NOTE-20261201-001] 可信度 P→C 迁移后的遗留：正文仍写 P 级、迁移前的 batch 会被拦；P4 无定义（已并入 C3）
**状态**: 📌 常驻（2026-12-03 · 未参与实施的审核 subagent 核为非缺陷：正文 P 字样按质检第 11 项只追加、`rules/confidence_levels.md:6` 已注明按同数字读；旧 batch 被拦是 `rules/cred_level.py` 字母闸的设计行为，`tests/test_cred_level_c.py` 实跑 11/11 PASS；canonical 结构化 `confidence_level` 实扫仅 C0–C3（C1 16172/C3 7631/C2 1846/C0 164），无 P、无 C4；追记所列白泽权重遗留已由 Doctor 2026-12-01 裁定并实施（`白泽大宗/src/core/credibility.py:16` WEIGHTS 含 C3 0.5）；自媒体名单靠文件头判据兜底，测试 `test_cred_level_c.py:104-105` 含名单外样例 · 90 天复核 2027-03-03 · 原：已知风险，迁移后遗留）
**优先级**: 🟡 中
**触发场景**: 2026-12-01 Doctor 裁定渊图可信度 P0–P3 一次性改 C0–C3（只换字母）。CC 用手术候选件 + `kg_promote` 迁移 canonical 25,905 处、价格层 1,319 行，代码与文档同步。
**硬证据/最小复现**: ① 迁移后 canonical 结构化字段 P 级残留 0，但 description/note/reference/verdict 等自由文本、wiki 描述引文、追踪研究正文里仍有大量「P1 已核」「P2 未核」（wiki 104 个文件含 P 字样，均为描述文字）；② `kg_promote` 与 `kg_merge_safe` 新增可信度字母闸，带 P 级的候选件/patch 被拦（`tests/test_cred_level_c.py` N1/N2）；③ 盘点时发现 9 条 `confidence_level: "P4"`（投知君君、Boss老白转录，`confidence: low`），规则从未定义 P4，先按「只统一字母」映射为 C4，同日 Doctor 裁定并入 C3，已二次 promote（`surgery_20261201_cred_c4_to_c3.py`）。另有 6 处带注释的级别值（「P2（转述）」等 5 处、边顶层「P0+分析」1 处），Doctor 裁保持原样只换字母。
**根因**: 质检第 11 项规定存量 description 只许追加，正文不能批量改字母；batch 产物是全量图，迁移前基于旧 canonical 跑出的 batch 带着 P 级；P4 是早期转录批 LLM 自造档。
**影响面**: ① 读正文的人或程序会同时见到 P 与 C（同数字同义）；按正文 P 字样检索的程序（如龙鱼五力 `check_ds_evidence` 的 P3 检测）须两种都认——已改；② 2026-12-01 之前跑出、尚未 promote 的 batch 全量图或手术件会被拦停；③ 并入 C3 后，烛照 `_best_source` 有 4 个节点从无档变 P3，龙鱼「P3当事实」低置信锚多出这 9 个节点/边——Doctor 接受的行为变化；带注释的 6 处在精确匹配的消费方里迁移前后都不被识别。
**修复/建议修法**: ① 不改正文；规则文档已注明按同数字读；② 被拦时用 `rules/cred_level.migrate` 折算候选件后重跑，或基于新 canonical 重跑 batch；③ C4 已并入 C3，写入口把 P4/C4 折算为 C3，门禁遇 C4 拦停。
**预防门禁**: 可信度字母闸（`rules/cred_level.py` · kg_promote/kg_merge_safe 硬拦）；`tests/test_cred_level_c.py` 守 canonical 与价格层零残留。
**来源**: 2026-12-01 Code 标签会话（渊图可信度 P→C 专场）。
**追记（2026-12-01 · 自媒体转录默认 C3）**: Doctor 裁「转录料，按照转录的是什么来安排，如果是自媒体转录语料，默认是C3」并选「存量也改 C3」「按目录和名单识别」。盘点发现自媒体转录来源 7,071 条标 C2（6,952）/C1（119）——C1 是因标题带「高盛」「产业链」被旧定级规则命中；另发现 `raw/视角/` 外的 `raw/核实/` 核实札记文件名也带 UP 主名，但内容已对照一手源核过（C0/C1 有据），**识别时必须排除**，否则会把 7 条坤元财研核实源误降。已二次迁移（canonical 7,071 条、价格层 68 行改 C3），`kg_ingest.grade_source` 自媒体判据先于机构名关键词。⚠ 遗留风险：白泽 `run_full_analysis_v4_1.CRED_W` 只有 P0/P1/P2，渊图 C3 价格行译回 P3 后按默认 0.8 加权，高于 P2 的 0.7；当前 68 行不进白泽任何产出（实跑 fetch/ref_changes/ref_tiers/gen_upgrades 改前改后逐字一致），未改，P3 权重属白泽方法口径待 Doctor 裁。识别名单 `rules/cred_level.SELF_MEDIA` 需随新 UP 主增补，漏登记且文件名无视频号 ID 的转录仍会按旧规则定级。
**追记二（2026-12-01 · 独立复验 FAIL 后补漏）**: 复验实证首轮名单只从 `raw/视角/` 盘点，漏了放在 `raw/Obsidian Industrial/` 的两份抖音转录——`2026.08.19-调研情报局-光通信研究方法与框架.md`（C2 8 / C1 1）、`2026.07.04-机构调研日记-光模块产业链最新梳理.md`（C2 3；新入库会被「纪要」关键词定成 C1），且 D3 测试拿同一份名单自证、测不出漏洞。已修：名单按 `Database/Douyin/Transcripts/` 19 个作者目录补到 27 个；新增文件头判据（`source: 抖音` 等平台或 `aweme_id:`）；排除规则扩成路径或文件名含「核实」（Doctor 裁 Moneydaddy财漫「…核实分析」按核实札记，27 条保持原级别）；补迁移 12 条、头文件全量扫描再无漏网。**预防门禁**：盘点自媒体名单须以 `Database/Douyin/Transcripts/` 作者目录为准，不只看 `raw/视角/`；判据测试须含名单外样例（文件头判据）。

## [NOTE-20261201-002] Obsidian Industrial 镜像同步首版三处边界实错：崩溃与告警同退出码、仅大小写不同的改名会覆盖本机旧件、fuxi 端改名中途失败不回滚
**状态**: 🔄 Mac 侧已验、fuxi 端改名待真机（2026-12-03 未参与实施的独立复验 PASS_WITH_LIMITS：修复①退出码区分、②仅大小写不同改名归冲突，代码成立，`tests/test_sync_obsidian_industrial.py` 34/34，6 个变异各有用例报红——①② 子项凭此代勾 ✅；修复③ `oi_sync.ps1` 回滚与重跑幂等静态审成立，未在 Windows 运行；stage 已于 12-01 10:54、10:57、21:52 真机跑通三次（落位 21、16、6 件，失败 0），fuxi 部署件与仓内版本是否一致未核；rename 尚未真机运行，待 Doctor 跑故障注入与真仓首跑，命令见 `~/Documents/Claude/临时文件/渊图_oi_sync_真机核验命令_2026-12-04.md`；另记未修限制：落位循环三处调用不在逐件容错内、畸形清单行无用例、ROLLBACK_STUCK>0 时说明「fuxi 不变」不成立）（原：🔄 已修待验（独立审查指出后由实施者修复并补测试；修后未再送审，fuxi 端 PowerShell 部分本机无法运行；2026-12-01 06:08 Doctor 终端建仓通过，deploy、manifest、prepare、import 已真机跑通，stage 与修过的 rename 尚未真机运行））
**优先级**: 🟡 中
**触发场景**: 2026-12-01 Doctor 裁 Obsidian Industrial 改为 fuxi 真源、本机镜像，C.C. 写 `scripts/sync_obsidian_industrial.py` 与 `scripts/oi_sync.ps1`。未参与实施的审查员对照 PRD 复核，判 PASS_WITH_LIMITS，指出三处。
**硬证据/最小复现**: ① 基线文件写成 `{}`、`[]` 或 `{"files": null}` 后跑 `sync`，抛 KeyError/TypeError，进程退出码 1，与「成功但有告警」同码；fuxi 有 `zz/x.md` 而本机有同名文件 `zz` 时落位抛异常，同批已落位的新稿没记进基线与回执（审查员实跑）。② 两边同步 `note.md` 后，fuxi 删掉它并新建内容不同的 `Note.md`，`sync --apply` 把本机 `note.md` 的内容换成新版且无备份，回执却列为「fuxi 已删（本机保留）」，之后每次同步都报漂移、工具内无解（审查员实跑）。③ `oi_sync.ps1` 的 rename 逐件 `Move-Item`、无回滚；回程断线后重跑报 NO_SOURCE 永远拒绝（静态推断）。
**根因**: ① `main()` 只接自定义异常，落位循环里的 OSError 与解析错误没有归口；② 分类按区分大小写的文件名做，而 macOS 与 Windows 的文件系统默认都不分大小写；③ 「全有或全无」只做了预检，没做执行阶段的回滚，也没考虑重跑幂等。
**影响面**: 仅镜像同步工具本身；入库链未改。①② 发生时镜像与基线可能不符或本机旧件被覆盖；③ 发生时 fuxi 处于半改状态而本机提示「未动」。真仓 2026-12-01 实扫无大小写撞名。
**修复/建议修法**: ① `main()` 兜底捕获一切异常退 3，用法错误也退 3；`load_state` 校验 `files` 为字典；落位逐件容错，先写临时件核哈希再替换正式件，基线与回执必写；清单与结果解析遇畸形行转为出错。② 分类后按 casefold 检出同名异大小写，一律归冲突、不落位。③ ps1 改名失败时按已完成清单逆序改回；预检把「旧名不在、新名在且哈希相符」视为已完成。另把落位临时件 `*.oi_tmp` 排除出受管范围。
**预防门禁**: `tests/test_sync_obsidian_industrial.py` 新增 8 个用例（异常退出码、基线格式、用法错误、大小写撞名、落位中途失败的自洽、取件失败、落位不留坏字节、改名重跑）；ps1 的回滚与幂等无法在本机测，列入真机首跑核对项。
**来源**: 2026-12-01 Code 标签会话；PRD `logs/checkpoints/2026-12-01_渊图ObsidianIndustrial镜像同步_PRD.md`。
**追记（2026-12-01 · 致 V.V. 流程同步件独立核对 · PASS_WITH_LIMITS）**: 核对员指出 C.C. 多次写的「粘贴不全靠入库后的源文核对兜底、是唯一防线」不成立——源文核对是拿图谱对同一份（可能残缺的）镜像稿，查不出稿子缺段。此话曾出现在方案文档、会话回报和致 V.V. 件初稿里，方案文档与致 V.V. 件已订正；实情是流程里没有任何一步能发现粘贴不全。同次核对还订正了致 V.V. 件里三处与代码不符的描述（`_sync` 两个子目录何时被清、本机漂移与冲突的判据）。
**未处理的已知限制**: 冲突类（含大小写撞名）工具不代为解决，需在 fuxi 理顺或手工使两边一致；fuxi 上「改名同时改内容」会被当成新稿落位、旧名件保留，旧名若已入库则新名件会被当作待入库，有重复入库的可能；改名脚本在 fuxi 改名成功后若本机五面中途失败，会留下 fuxi 已改、本机半改的窗口，须凭 `backups/` 手工恢复。
**复验追记（2026-12-05 · 未参与实施的独立审核 subagent 据 V.V. 回执 `4AI/Shake hands/to CC/VV致CC-渊图改名真机核验回执-26-12-04.md`）**: PASS_WITH_LIMITS，条目不转 ✅。成立（可代签）：修复③（失败回滚＋重跑幂等）的真机故障注入——`FileShare.Read` 锁第二件时 `MOVE_FAILED`、第一件回滚成功、`ROLLBACK_STUCK 0`；部分完成后重跑「1 renamed, 1 already done」exit 0，再跑「0 renamed, 2 already done」exit 0；Mac `scripts/oi_sync.ps1` SHA `bd802109…918` 与回执一致（Fuxi 侧哈希未核·远端）。未清：① 真仓改名首跑（核验命令第 3 节）待 Doctor 定时间；② 落位循环三处调用不在逐件容错内、畸形清单行无用例、`ROLLBACK_STUCK>0` 时 `sync_obsidian_industrial.py` `fuxi_rename` docstring「任何失败抛 SyncError，fuxi 不变」不成立（三项原记限制仍在）。新观察（不阻断）：预检读文件出错时脚本直接异常退出、不写 `rename_result.tsv`，零改动但无结构化失败原因。

## [NOTE-20261201-003] 盘上文件名是 NFD、index 里是 NFC：已入库的 PDF 会被 batch 当成新稿
**状态**: ✅ 已修复（2026-12-03 · 未参与实施的独立复验 subagent 代签：tests/test_kg_ingest_channel.py 8/8、备份版 7/8（NFD→NFC 登记用例失败）；tests/test_price_extract_channel.py 8/8（含 main 传通道用例）；真实目录 pdf 通道候选 0 件；update_index_entry 唯一调用点 kg_ingest.py:1929；原：已修、候独立复验——batch_candidates 与 price_extract 两处 NFC 修复，2026-12-03 补 update_index_entry 同根残余）
**优先级**: 🟡 中
**触发场景**: 2026-12-01 V.V. 来信（`4AI/Shake hands/to CC/VV致CC-渊图raw工具使用指南与PDF解耦请求-26-12-01.md`）称其只读预览里一份安立（6754.T）研报文件名 NFC/NFD 形式不同，请 C.C. 核身份。
**硬证据/最小复现**: `raw/Industrial Analysis pdfs/` 下 `アンリツ_(6754.T)_4Q想定線_…買い再強調。.pdf`（771,795 字节，sha256 前 16 位 a5e4c83336859492，修改时间 2026-04-27）盘上文件名不是 NFC；`index.json` 有规范化后同名的条目（NFC，`kg_processed: true`，date 2026-05-18），两者逐字不相等。修复前对真实目录调候选发现：pdf 通道列出该件 1 件；修复后 0 件（均 2026-12-01 实跑）。目录内规范化同名文件只有这 1 个。
**根因**: `kg_ingest.py` batch 用 `p.name not in processed` 逐字比较文件名，不做 Unicode 规范化。盘上名何时变成 NFD 未核（推断与 2026-11-30 换机复原有关，未证实）。
**影响面**: 修复前任何会扫到 PDF 通道的 batch 都会把这份已入库研报重抽一遍（耗模型额度、可能重复入图）。11-30 之后是否已有 batch 重抽过它未核；`index.json` 里该条目仍只有 1 条。MD 镜像目录 2026-12-01 实扫全部为 NFC，不受影响。
**修复/建议修法**: `kg_ingest.batch_candidates` 改为两边按 NFC 规范化后比对。盘上文件未改名（raw 原件不动）。
**追记（2026-12-01 · 独立复核 PASS_WITH_LIMITS）**: 复核判 `kg_ingest.py` 改动正确、无回归；图谱里指向该件的 `data_sources` 共 5 处、均为 NFC、日期 2026-05-18，佐证 5 月已入库。同根的两处：① `prices/price_extract.py --batch` 同时扫 MD 与 PDF 并按文件名逐字去重，会重抽这份 PDF——Doctor 同日令「补上」，已加 `--channel`（默认 md）并改按 NFC 比对，`tests/test_price_extract_channel.py` 6 个用例，真实目录预览 pdf 通道 0 件；另有 54 篇已在 `index.json` 标入库的 MD 不在 `price_processed` 台账，原因见 NOTE-20261201-004，未处理，该脚本仍属退役；复核指出测试守不住 `main` 把通道传给 `batch_files`，已补 `test_main_passes_cli_channel_to_batch_files`；② （未修） `kg_ingest.update_index_entry` 仍逐字匹配，index 有 NFC 未入库条目而盘上为 NFD 时会多出一条 NFD 条目（改动前即有）。另：V.V. 执行器遇该件即停，不带 `--only` 的 PDF 批抽不了，直到 V.V. 改口径或原件经批准改名。C.C. 在致 V.V. 回执初稿里把 `price_extract.py` 误写成「只读 MD」（只看了第 18 行的一个目录常量就下结论），经复核订正。
**预防门禁**: `tests/test_kg_ingest_channel.py::test_nfd_name_on_disk_matches_nfc_index_entry`；V.V. 执行器 `batch-plan` 另有「文件名规范化后与已入库项相同」的拦截。
**来源**: 2026-12-01 Code 标签会话；V.V. 来信第 3 项。

## [NOTE-20261201-004] 改名脚本漏了第六面：`price_index.json` 的去重台账没跟着改名，32 篇会被价格补提重抽
**状态**: ✅ ①② 已验（改名脚本第六面、32 篇回填——未参与实施的审核者 2026-12-01 独立复核判 PASS_WITH_LIMITS 并给出落签意见，C.C. 转录；真实 `--apply` 含 fuxi 往返未跑）· ⚠️ ③ 其余 22 篇未处理，仍是已知风险
**优先级**: 🟡 中
**触发场景**: 2026-12-01 给 `prices/price_extract.py` 补通道筛选后，对真实目录预览发现 md 通道有 54 篇不在 `price_processed` 台账。未参与实施的审核者复核时查明了大半原因。
**硬证据/最小复现**: 54 篇全部在 `index.json` 标 `kg_processed: true`。其中 32 篇带 `_file_before_meeting_rename`（全库带该标记的也正好 32 条）：这 32 个旧名全部在 `price_processed` 里，新名 0 个在。`scripts/rename_to_meeting_date.py` 全文无 `price_index` / `price_processed`（审核者实跑 grep）。其余 22 篇（4 篇抖音转录、18 篇 2026-10 帕米尔）在 `index.json` 无 `single_patch`、`mapping/_singles/` 无对应件——审核者推断是经手工 patch 入图、没走 `kg_ingest.extract_from_file` 的记账点（第 1418 行），只抽查 6 个文件名、命中 2 个，未逐一证实。
**根因**: 改名脚本同步 raw 文件、`index.json`、图谱、`commodity_prices.jsonl`、wiki 五面，没有同步价格去重台账 `prices/price_index.json`。台账只由 `kg_ingest.extract_from_file` 记账，手工 patch 通道不经过它。
**影响面**: 裸跑 `prices/price_extract.py --batch` 会把这 54 篇全抽一遍；32 篇改名件里 27 篇已有新名下的价格行，去重键含模型产出的品名与规格，措辞一变就成重复行。该脚本另写死 `confidence_level: "C1"`，也不过 `price_query.append_prices` 的股价闸与孤儿 node_id 闸。`kg_ingest --batch` 不受影响（它按 `index.json` 去重）。22 篇里有 2 篇已有 2026-10-15 入库的价格行（共 13 行）却不在台账，写入途径未查明。
**修复/建议修法**: ① 改名脚本补第六面：把 `price_processed` 里的旧名换成新名；② 一次性回填：把这 32 个新名补进台账；③ 22 篇手工 patch 件是否补记台账另议。
**追记（2026-12-01 · 实施）**: ①② 已做。`scripts/rename_to_meeting_date.py` 新增第 ⑥ 面（演练时统计、执行时备份并把台账里的旧名换成新名、落地后核无残留），`tests/test_sync_obsidian_industrial.py` 的改名用例扩到断言台账（成功路径换名、fuxi 失败路径不动）。存量由 `scripts/backfill_price_index_renames_20261201.py` 回填：名对取自 `index.json` 的 `_file_before_meeting_rename`，32 对全部满足「旧名在台账、新名不在、新名文件在盘、旧名文件不在盘」；写前备份 `prices/_bak/price_index.json.bak_2026-12-01_改名回填前`（sha256 前 16 位 fd64984ecbc4cf33），回填后台账 897 条不变、移除 32 新增 32、其余键不变（sha256 前 16 位 bf8e1904cbf41427）；重跑报「无需回填」。回填后 `price_extract.batch_files` 对真实目录 md 通道由 54 件降为 22 件。③ 未做。
**预防门禁**: `tests/test_sync_obsidian_industrial.py` 的改名用例断言台账（成功路径换名且其余不动、fuxi 失败路径不动）；`prices/PRICE_LAYER.md` 的 B 步提示该脚本退役、裸跑仍会抽余下 22 篇。
**来源**: 2026-12-01 Code 标签会话；独立复核报告（价格补提脚本改动）。
**追记二（2026-12-01 · 独立复核 PASS_WITH_LIMITS · 实错 0）**: 审核者独立复算：备份与提交版逐字节相同；用备份加 32 对名对重建的字节与现文件完全相同（没有多动或少动）；仍引用旧名的价格行 0；回填后 md 待抽 22、pdf 0。对改名脚本副本做 5 种变异（第六面不执行、提前到 fuxi 之前写、只加不删、丢其余键、不排序）均有用例失败。回填脚本在假数据上验证了四种条件不满足时整批不动、备份已存在时拒绝、重跑幂等。**已知残余（未修）**: ① 第六面与其余五面一样按文件名逐字比对，盘上名为 NFD 时会漏换且核验照报无残留；② 台账在统计阶段读入、fuxi 改名后才写回，其间并行会话的记账会被旧副本覆盖（index 与图谱同此模式）；③ 22 篇里有 2 篇（10-13 PCB 铜箔 8 行、10-14 兴森调研 5 行）已有价格行却不在台账，裸跑会重抽；④ 范围外、未核：改名脚本直接写图谱文件，是否触发质检第 21 项印章不一致没有查，属本轮改动之前就有的问题。另：审核者演练时见真仓当前有 13 篇待改名（其中 12 篇旧名在台账）。


## [NOTE-20261202-001] `grade_source` 让标题里的词盖过文件名的发布者字段：券商稿被判专家纪要 C1，转载稿被判 C2
**状态**: ✅ 已修复（2026-12-04 未参与实施的独立复验 PASS · 残余②：kg_ingest.grade_source 的 GS/MS/JPM/UBS/CITI/BOFA 改为 (?<![A-Z])…(?![A-Z]) 词边界；tests/test_grade_source_publisher.py 12/12 exit 0、备份码 11/12 新用例报红；盘上 13 篇帕米尔 mSAP/MEMS-OCS 稿由 Morgan Stanley·C1 改判 帕米尔研究·C1）（原：🔄 残余②已修待验（2026-12-03 Doctor 问答板 36A：残余①③与 BofA 存量回查另立 [NOTE-20261203-002]，本条只管残余②）（2026-12-03 CC 实施：grade_source 英文缩写 GS/MS/JPM/UBS/CITI/BOFA 改词边界匹配，另认 J.P. Morgan/摩根大通；语料 2134 件回放 24 件判定变化均为旧版子串误判纠正；tests/test_grade_source_publisher.py 12/12）；残余①③（不以「证券」结尾的券商写法、线索级名单写死）待 Doctor 定是否另立条目（原：🔄 已修待验（2026-12-02 实施；独立复核 PASS_WITH_LIMITS，复核指出的外资证券回归已修、修后未再送审，见追记）））
**复验限制（2026-12-03 · 未参与实施的独立复验 subagent · PASS_WITH_LIMITS）**: 语料回放变化 29 件均为旧版子串误判的纠正；但两份 BofA 研报（`Global_Memory_Tech_Weekly…substrate…pdf`、`Optical_transceiver_and_ABF_substrate…Buy.pdf`，文件名无 BofA 字样）旧版因 SUBSTRATE 含 UBS 碰巧判 C1，新版判 Research·C2。仅凭文件名认不出这类稿，存量未回查；是否按正文识别发布者属残余①③同一裁定。
**优先级**: 🟡 中
**触发场景**: 2026-12-01 V.V. 做帕米尔星标 27 篇批时发现并交接（`4AI/Shake hands/to CC/VV致CC-渊图Markdown发布者定级纠错与二次核验-26-12-01.md`）。
**硬证据/最小复现**: 改动前 `grade_source("2026.12.01-东北证券：东北计算机｜国产算力系列14——超节点更新小范围专家会.md")` 返回 `('专家纪要','C1')`；「国泰海通证券」返回 `('海通证券','C2')`；「国信证券」「网络资源」「会议平台」返回 `('Research','C2')`。C.C. 2026-12-02 用提交版与改后版对真实语料 1,890 件（Obsidian Industrial 与视角的 MD 1,766、PDF 仓 124）回放，定级结果变化 9 件，与 V.V. 所列相同。
**根因**: 定级只在整个文件名里找关键词：「专家」「纪要」先于券商判断；券商靠一张写死的名单，名单里没有的落到默认 `Research · C2`；没有「线索级发布者」这一类。命名规范「YYYY.MM.DD-发布者：标题」里的发布者字段没有被当作字段读。
**影响面**: 只影响新稿定级。等级写进 `data_sources[].confidence_level` 与 `index.json`；C1 误判会让券商二手稿按专家纪要权重入图，C3 误判为 C2 会让线索级转载稿直接入图。本批 9 件 V.V. 已手工按正确等级分流，未经旧逻辑抽取。存量未回查。
**修复/建议修法**: 已做（Doctor 2026-12-02 选择窗裁「按规则识别」，未取 V.V. 写死三家券商名的原补丁）：`.md` 且文件名匹配该命名时，发布者以「证券」结尾 → 该券商 C2；发布者为「网络资源」「会议平台」→ C3；其余照旧走下方规则。自媒体判定仍在最前。
**已知残余（未修）**: ① 发布者字段不以「证券」结尾的券商写法不走新分支：存量「开源证券机械团队」仍判 `专家纪要 · C1`，「国泰海通计算机」「西部计算机」「国泰海通」「西部证券（郑宏达）」仍判 `Research · C2`（等级对、机构名不对）；② 13 篇发布者为帕米尔研究的稿子被标成 `Morgan Stanley · C1`（等级对、机构名不对）：标题并不含外资行名，是文件名转大写后命中子串 `MS`（12 篇含 mSAP/msap，1 篇含 MEMS-OCS），属旧有逻辑；另有 2 篇帕米尔稿被标 `内部学习材料 · C1`。V.V. 另报 11-23 一篇被标成 CICC 并已单篇改回，`grade_source` 不返回 CICC，来源未从本函数复现；③ 线索级发布者是写死的两项，出现新的同类发布者要手工加。
**预防门禁**: `tests/test_grade_source_publisher.py` 11 个用例（含自媒体优先、帕米尔与联合研报不变、PDF 不走此分支、外资行境内证券牌照不降级、无规范日期前缀不走新分支）。
**来源**: 2026-12-02 Code 标签会话；V.V. 交接卡。
**追记（2026-12-02 · 独立复核 PASS_WITH_LIMITS）**: 未参与实施的审核者独立回放 1,890 件、变化 9 件，与实施者一致；图谱 SHA-256 与印章相等、7897/8366；那 9 件在图谱与 `index.json` 的直接引用为 0；14 种变异杀死 10 种。**实错 2 条**：① 新分支排在外资判断之前，「瑞银证券」「高盛高华证券」这类发布者会从 C1 掉到 C2（现语料 0 件命中）——已修：发布者含高盛、大摩、摩根、小摩、瑞银、花旗、美银、野村、巴克莱时不走「证券」分支，落回下方外资规则，补用例；② 本条残余②原写「因标题含外资行名」不实，已按实订正。存活的 4 种变异（去 strip、endswith 改包含、去日期前缀、扩展名大小写）各补了用例，用例由 7 增至 11，全量 28/28，改后回放仍是 9 件。**修后未再送审。** **审核者列的限制（未修）**: 「证券」后缀不验真（未登记的自媒体若取名「XX证券」且文件头无平台标记会判 C2）；发布者字段压过标题里的全部词（券商稿标题带「整理」「笔记」不再判内部学习材料）；不以「证券」结尾的券商发布者（中信建投、中金公司、申万宏源、某证券研究所等）与 `YYYYMMDD-` 命名的 MD、全部 PDF 不受益；「摩根士丹利证券」落回旧规则后因旧规则不认中文全称，判 `Research · C2`。

## [NOTE-20261202-002] 价格候选模式首版晋级脚本的五处实错与留存风险
**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · 实错①–⑥：`Database/行业研究/tests/test_price_candidate_mode.py` 直跑 25/25 passed、exit 0，脚本自带真价格层三件哈希前后一致，跑后 Database／Projects 零写入；第四轮未送审的三小项各有用例在绿：`test_broken_ledger_or_formal_rows_stop_before_any_write`、退回待审不留已处理名单（`test_settled_file_goes_back_to_pending…`）、超大整数 10**400 退出码 2；留存风险已移 [NOTE-20261203-001]）（原：🔄 已修待验（2026-12-03 Doctor 问答板 35A：本条拆分——主条只管实错①–⑥，待未参与实施的审核者签 ✅；留存风险整体移入 [NOTE-20261203-001]）（原：实错①–⑥已修；四轮独立审查依次为 PASS_WITH_LIMITS、PASS_WITH_LIMITS、FAIL、PASS_WITH_LIMITS，第四轮点的三个小项修后未再送审）· ⚠️ 留存风险见下）
**优先级**: 🟡 中
**触发场景**: 2026-12-02 按 PRD `logs/checkpoints/2026-12-02_渊图价格候选模式_PRD.md` 给原生入口加价格候选模式（`kg_ingest.py --price-mode candidate`、`prices/price_promote.py`）。实错由自测与两轮未参与实施的审查者在临时目录复现，真价格层全程零写入。
**硬证据/最小复现**:
① 「仍待审」按「本批里不在这次清单的文件」算，没有排除此前已审结的——补审后退出码仍为 1（自测用例 `test_n1_partial_batch_…` 抓出）。
② `--apply` 写完价格行后若在重建快照前中断，重跑时新增数为 0、`if total_added:` 不成立，`latest.json` 永久陈旧，文件却移入已处理（审查一 E1）。
③ 订正把 `commodity` 置空：`_prepare_rows` 直接跳过且不进任何拒收清单，晋级脚本按「未被闸拒且新增 0」记成「正式层已有」，回执不列（审查一 E2）；订正后与正式层同键不同值也混记在同一栏。
④ 待审名单只按文件名记：同一文件在两个批次都有候选时，审结一批即移出待审，另一批的候选可不审而显示全部审结（审查一 E3）。
⑤ 获准行被孤儿闸拒收（候选指向本批新节点而图谱尚未晋级）时退出码仍为 0、文件移入已处理，那条价格进不了正式层且无后续提示（审查二）；订正值无类型校验，价格写成文字、期限置空都能写进正式层（审查二）。
**根因**: 晋级脚本把「清单逐条有处置」当成「逐条有着落」，没有区分新增、已有、冲突、被闸拒收四种结果；台账的待审粒度（文件名）比候选的粒度（批次内文件）粗；写入动作之后才做的状态更新没有按「可能中断」设计。
**影响面**: 只影响候选模式与晋级脚本（新功能，缺省直接模式行为不变，新旧 `append_prices` 对拍 64 组仅「输入带 `_scope` 时保留」一处差异）。
**修复/建议修法**: 已做——① 仍待审按批次内 `settled.json` 的审结记录算；② `--apply` 无条件重建快照；③ 清单校验阶段拒绝空品名等，逐行记账分为新增、正式层已有、同键不同值、被闸拒收；④ 每批单独记审结文件，所有批次都审结才移出待审名单；⑤ Doctor 2026-12-02 选择窗两裁：有行被闸拒收或同键冲突时该文件留在待审、退出码 1；获准行校验与 V.V. 执行器对齐（品名、单位、价格类型、期限、日期齐全且日期为 YYYY-MM-DD，数值有限、区间不倒挂，`_scope` 必填三值）。另：模型产出里的 `_scope` 在 `route_prices` 一律丢弃，只采信审核给出的。
**留存风险（未修）**: `_mark_price_pending` 失败时候选已落盘而台账未登记，外层只告警；待审名单、清单文件名、改名脚本拦截都是逐字比对，NFC 与 NFD 形态变化会漏；行内 `source_file` 与文件名不同时台账对不上；`kg_ingest` 与晋级脚本同时写 `price_index.json` 无锁；批次目录或 `settled.json` 被删后文件名滞留在待审，只有 `status` 提示；已审结的批次复用批次名再落新候选不提示；重复晋级会累积备份与回执；`stage_prices` 与 `route_prices` 被直接调用时不校验批次名；晋级脚本自行追加正式行（过闸与去重键同一份），今后只改 `append_prices` 的追加循环时晋级路径不会跟上；获准行多带 `_scope` 而正式层同键行没有时算冲突，不能靠晋级给存量行补 `_scope`。
**预防门禁**: `tests/test_price_candidate_mode.py` 24 例（临时目录，起止比对真价格层三件哈希）；`tests/test_price_extract_channel.py::test_main_treats_price_pending_as_done`；`tests/test_sync_obsidian_industrial.py::test_rename_stops_when_price_candidates_pending`。
**来源**: 2026-12-02 Code 标签会话；V.V. 来件 `4AI/Shake hands/to CC/VV致CC-渊图抽取价格候选与审核晋级协作-26-12-02.md`；独立审查两轮报告。
**追记（2026-12-02 · 第三、四轮复验）**: ⑥ 第三轮判 FAIL：按裁定对齐 V.V. 校验时漏了订正字段 `category` / `grade` / `note` / `node_id` 的类型——`category: 5` 会把脏行写进正式 jsonl 后在重建快照时抛 TypeError，重跑不自愈，此后直接模式写入也抛错；`grade` 或 `node_id` 为列表时写了前面的行才抛错。已修：四个字段在清单校验阶段拒绝；读不到正式图谱时在写入与备份之前停下（写入口此时会放行孤儿 node_id）；已审结文件换清单又出现闸拒时退回待审；备份挪到全部读取之后。第四轮 PASS_WITH_LIMITS：99 种怪类型输入全部零写入、6 种变异全杀、27 行真实价格回放一致；另指三项——台账 `price_processed` 在写入之后才读（台账被手改坏时先写后炸）、退回待审的文件同时留在已处理名单、超大整数退出码是 3 而非 2。三项已改（台账两个名单写入前读好验好，并对正式层既有行预演一次快照排序；为此把 `rebuild_latest` 拆出 `build_latest_snapshot`），补用例至 24 例，**这三处改后未再送审**。**第三、四轮新增的留存风险**: 候选件若被手改，`source` / `confidence_level` / `ingested_at` / `ttl_days` 的怪类型不校验、会原样进正式层；候选件 `source_file` 被改成非文字时该行永远审不结；历史对比行在文件名取不到报告日时放行（消费端 `get_series` 会滤掉）；直接模式与候选模式对同一文件混用会双登记，或因正式行无 `_scope` 判冲突而卡在待审；与 V.V. 执行器的有意差异——不限可信度 C0/C1、无证据摘录核对。

**追记（2026-12-02 · V.V. 回复指出回执差异表一处有误）**: 给 V.V. 的回执写「同一文件内订正后口径相同的两条获准行会被拒（您那边没有这条）」。硬证据：`Codex/Infrastructure/skills/yuantu-raw/scripts/yuantu_raw.py` 第 807–812 行，`prepare_release` 把每条已选价格的去重键即时加入集合，同键第二条报「复核价格与现有记录或本批重复」。根因：对照差异时只读了 `approved_prices`，没读调用它的结算函数。影响面：仅回执一句说明，代码与测试不受影响。修法：回执该句已加订正注（保留原句删除线）。预防：对照另一套执行器的校验时，沿调用链读到写盘处再下「对方没有」的结论。来源：V.V. `to CC/VV致CC-渊图原生入口价格候选模式回执回复-26-12-02.md` 第 2 条；C.C. 实读核实。状态：🔄 已修待验。


**追记（2026-12-02 · 留存风险部分收窄）**: 留存风险「候选件若被手改，`source`、`confidence_level`、`ingested_at`、`ttl_days` 不校验」收窄为：出清单之后的任何改动（手改、替换、同批追加）会使清单绑定的 `candidates_sha256` 对不上，晋级以退出码 2 停下（测试 `test_review_must_be_bound_to_current_candidates`）。仍留存：出清单之前的手改不会被发现，这几个字段的取值本身仍不校验；清单没有绑定原件版本。状态：⚠️ 已知风险（本追记所述改动待独立复验）。

**追记（2026-12-02 · 清单绑定改动的独立复验 PASS_WITH_LIMITS）**: 未参与实施的审查者实跑确认绑定检查在任何写入之前、无绕过路径、无代码实错。实错在测试侧：首版新用例只断言正式 jsonl、latest、台账与 `settled.json`，4 个变异存活——检查挪到 `backup_index` 之后、哈希只比前 12 位、去掉清单根对象检查、去掉读取期间二次哈希；另脚本头的清单示例没写 `candidates_sha256`。根因：零写入断言按「我想到的文件」列举，没有做整目录快照。修法：用例改为价格目录整树快照，补「前 12 位相同后段不同」「清单根为列表」「读取期间候选件被改」三例，脚本头说明补齐；实施者在临时副本重做 4 个变异均被杀死。预防：零写入类断言一律用整树快照，不逐文件列举。按低风险批次一轮即止，补后未二审。状态：🔄 已修待验。

## [NOTE-20261203-001] 价格候选模式留存风险（自 NOTE-20261202-002 拆出）：台账与清单逐字比对、无锁并发、批次复用不提示等
**状态**: 📌 常驻（2026-12-03 未参与实施的独立复验核：所列均为并发、手改、文件名形态、批次复用等边界场景，非首版实错；兜底在盘——`prices/price_promote.py` 有 `status` 子命令，清单 `candidates_sha256` 绑定由 `test_review_must_be_bound_to_current_candidates` 守住，晋级遇闸拒或冲突留待审、退出码非 0；限：`kg_ingest` 与晋级脚本写 `price_index.json` 无锁仍是真实缺口，靠不并跑 · 90 天复核 2027-03-03）（原：⚠️ 已知风险（2026-12-03 按 Doctor 问答板 35A 自 NOTE-20261202-002 拆出；拟转 📌 常驻，待未参与实施的审核者核后落））
**优先级**: 🟢 低
**触发场景**: NOTE-20261202-002 主条实错已修、测试 25/25，但其「留存风险（未修）」与两次追记列出的剩余项使主条无法关闭。
**硬证据/最小复现**: 见 NOTE-20261202-002「留存风险（未修）」段与 2026-12-02「留存风险部分收窄」追记（原文保留在原条，此处不重抄）。
**根因**: 多为并发、手改、文件名形态变化、批次复用等边界场景，各项修法都要单独取舍，不属首版实错。
**影响面**: 仅候选模式与晋级脚本；缺省直接模式不受影响。
**修复/建议修法**: 逐项按真实发生再修；日常靠 `price_promote.py status` 与晋级退出码兜底。
**预防门禁**: `tests/test_price_candidate_mode.py`；清单 `candidates_sha256` 绑定（出清单后的改动以退出码 2 停下）。
**来源**: 2026-12-03 GAI 错题本积压场问答板 35A。

## [NOTE-20261203-002] 发布者识别应按正文而非只按文件名：不以「证券」结尾的券商写法、线索级名单写死、两份 BofA 研报 C1 被降 C2
**状态**: ✅ 已修复（2026-12-04 未参与实施的独立复验 PASS_WITH_LIMITS · 证据：tests/test_grade_source_publisher.py 23/23 exit 0、run_all 29/29 exit 0、test_gates_20261105 106/0 exit 0、test_cred_level_c 11/11 exit 0；新测试在修前原码 12/23、首轮码 20/23（均 exit 1）；7 种变异杀 6（存活：去掉「帕米尔联合不被国内落款覆盖」排除，无用例钉住，只影响机构名）；自造 32 条对抗输入：帕米尔/专家纪要/内部学习材料内券商落款均保持 C1，叙述式提及不认，中国证券报/中国证券网/上海证券报/证券日报不当券商，上海证券（券商）文件名仍认；独立回放 raw/ 2142 件，相对修前原码变化 39 件（C2→C1 31、C1→C2 1、仅改机构名 7），与回放报告 39 行逐行一致，抽开 9 件原件首页核签名属实；mapping/、prices/、index.json 共 444 个文件前后 SHA-256 逐一相同。限制：①光大证券「国务院颁布产业链供应链安全相关规定…基础化工行业周报」MD 正文有「光大证券研究所整理」落款，现判 专家纪要·C1（首轮 光大证券·C2），因标题含「产业链」命中 C1 规则——结果错，是否开口子待 Doctor 裁（同名 PDF 修前修后均为 专家纪要·C1）；②第二轮给 domestic_aliases 新增 15 个简称（中信、太平洋、华西、银河、信达、东方财富等），追记未申报，且同时放宽文件名前缀认券商：「中信出版社」「太平洋汽车网」「华西医院」「银河电子」「东方财富网」「招商银行研究院」「长江有色金属网」等会被判成对应券商 C2，现语料命中 0 件；③正文「中金公司研究部」「上海证券研究所」不认（回落文件名，等级不受影响）；④图谱存量 101 处与新定级不符仍未订正）（原：🔄 已修待验（2026-12-04 Doctor 问答板 13A · kg_ingest.grade_source 先按正文首页认发布者（外资免责套话→C1、「XX证券研究所」落款→C2，正文随口提及不算；线索级仍 C3 不上调），认不出再按文件名；文件名兜底补「证券」不在末尾与券商简称；线索级、券商简称、外资签名名单迁至 rules/publisher_registry.json（读不到即报错）；tests/test_grade_source_publisher.py 21/21、旧码 9 例报红、10 种变异全杀，run_all 29/29；raw/ 2142 件回放定级变化 40 件（C2→C1 31、C1→C2 2、仅改机构名 7），两份 BofA 研报回 C1，逐件见 Database/行业研究/docs/2026-12-04_NOTE-20261203-002_发布者正文识别_语料回放.md；图谱存量 101 处与新定级不符未订正 · 待未参与实施者独立复验）（原：🔄 待修复（2026-12-03 按 Doctor 问答板 36A 自 NOTE-20261202-001 残余①③另立）））
**优先级**: 🟡 中
**触发场景**: NOTE-20261202-001 残余①③；2026-12-03 语料回放中两份 BofA 研报文件名无发布者字段，`grade_source` 判 C2（应为 C1）。
**硬证据/最小复现**: `kg_ingest.py grade_source` 只读文件名与标题；BofA 两件回放判定见 2026-12-03 GAI 积压场审核报告。
**根因**: 发布者识别只依赖文件名关键词与写死名单，文件名不带发布者时无从判断。
**影响面**: 可信度分级（C1/C2）；已入库存量里同类件需回查。
**修复/建议修法**: 读 PDF 首页或页眉页脚识别发布者；名单改为可维护的配置；修后对存量（含 BofA 两件）回查并按正式写入链订正。
**预防门禁**: 在 `tests/test_grade_source_publisher.py` 补「文件名无发布者、正文有」用例。
**来源**: 2026-12-03 GAI 错题本积压场问答板 36A。
**追记（2026-12-04 · 独立复验 PASS_WITH_LIMITS 的两条实错，已修，状态仍 🔄 已修待验）**:
- **触发**：未参与实施的复验者对首轮修复做负向构造，硬证据确认两条实错。
- **实错①**：国内正文签名 `([一-龥]{2,6}证券)(股份有限公司|研究所|研究院|研究部|研究中心)` 在首页 6000 字里任意位置都认，且排在帕米尔、专家纪要、内部学习材料等 C1 规则之前；2–6 字的贪婪匹配还会吞进前面的字。最小复现：帕米尔纪要含「我们看到中信证券研究部的报告」→ `('我们看到中信证券','C2')`；专家纪要含「参考华泰证券股份有限公司保荐的项目」→ C2；内部笔记含「转载：天风证券研究所」→ `天风证券·C2`。根因：把正文里「出现券商名」当成了「券商落款」，而且没有限定它与文件名 C1 规则谁先谁后。
- **实错②**：「中国证券报」「中国证券网」→ `中国证券·C2`，「上海证券报」→ `上海证券·C2`。只排除了「证券时报」。根因：文件名发布者字段「含『证券』即截到『证券』」这条规则没有媒体名单。
- **修法**：①国内落款只认落款形态：前面是行首、空白或标点，后面是行尾、空白、标点或「整理」；机构名须在 `rules/publisher_registry.json` 的 `domestic_aliases` 机构名或「简称+证券」之内；国内落款只在文件名规则没给 C1、且不是帕米尔联合研报时采用。外资免责签名照旧直接认。②名单增 `media_names`（证券时报、中国证券报、中国证券网、上海证券报、证券日报、证券市场周刊、证券市场红周刊、中证网），文件名发布者字段与正文落款都排除。备份后缀 `.bak_2026-12-04_body-publisher-r2`；首轮备份原样保留。
- **测试**：`tests/test_grade_source_publisher.py` 由 21 例改为 23 例。删掉首轮的 `test_body_beats_filename_keywords`（它断言的正是被裁掉的行为）；新增 `test_domestic_body_does_not_override_c1_rules`（三条复现各一条）、`test_domestic_body_signoff_form_only`（含前、后边界各一条）、`test_securities_media_not_broker`。新增三例在首轮代码上全部报红（20/23）；5 种变异中 4 种被抓出，「去掉前边界」那种存活（名单内校验加上不重叠匹配已经挡住同类输入）。`tests/run_all.py` 29/29，exit 0。
- **回放**：raw/ 仍是 2142 件。相对修复前原码，变化由 40 件变为 39 件（C2→C1 31、C1→C2 1、仅改机构名 7）。与首轮相比唯一的差别是光大证券那份基础化工行业周报：首轮判 `光大证券·C2`，现在回到 `专家纪要·C1`，原因是标题含「产业链」命中 C1 规则，而国内落款不再压过它。**这一件现在的结果是错的**，属于「国内落款不压过 C1」这条取舍的代价，是否另开口子待 Doctor 裁。回放报告已补「复验后修订」一节，并订正了首轮所写的「共 403 个文件」：那是排除 `_bak/` 后的数，mapping/、prices/、index.json 下全量是 444 个，前后哈希逐一相同。
- **来源**：2026-12-04 复验报告（经协调者转交）；实施者第二轮实跑。

## [NOTE-20261204-001] 券商简称按前缀匹配会把非券商认成券商：长江有色金属网、招商银行研究院、东方财富网等判成对应券商 C2（发布者匹配过宽 · 同根第二次）
**状态**: ✅ PASS_WITH_LIMITS（2026-12-04 第十三轮未参与实施的独立复验：`_foreign_lead` 只看去日期前缀后的开头、境内牌照与登记合资券商排除，与裁定一致；三套测试 exit 0；raw/ 2142 件对第十二轮码 0 件变化；限制：31 件英文标题外资研报经正文免责签名判 C1、不经文件名开头，规则文档未写明，待 Doctor 确认）；第十三轮实施前态 🔄 已修待再验；更早前态 ✅ PASS_WITH_LIMITS（2026-12-04 第十二轮未参与实施的独立复验：第十一轮 FAIL 三处在 MD 字段、PDF/标题、帕米尔联合三条路均已修好，未复现新的违反裁定的代码实错；写法表 357 条 8/8、36/36、run_all 30/30 exit 0；第十一轮码 14/357、第十轮 22、第六轮 94、修前原码 191 不符均 exit 1；对抗输入 196 条＋正文 9 条；raw/ 2142 件对第十一、十轮码 0 件变化、对修前原码 19 件（等级变 16）；445 文件 SHA-256 前后相同。限制：专场文档第十六节「瑞银与国金证券 → 国金证券」已与第十二轮代码不符（现 UBS·C1），第十七节称「其余口径边界不变」须由实施者订正（文案项，修后不二审）；其余口径边界见文末复验追记）；前态 🔄 已修待再验（2026-12-04 第十二轮实施者已修，待未参与实施的独立复验）；更前态 FAIL·已修待再修（2026-12-04 第十一轮未参与实施的独立复验 FAIL · 实错（同一类问题第十一次，第十一轮引入两处＋修前原码即有一处）：① (b) 类：合资牌照判定的正则 `[\u4e00-\u9fff]{2,}?证券` 不限于「紧跟」，外资名与国内券商全名之间隔着任意汉字也当合资——「瑞银上调华泰证券目标价.pdf」→ ('华泰','C2')（第十轮码与修前原码 UBS·C1），「高盛首予中信证券买入评级.pdf」「花旗认为中信证券估值偏低.pdf」「野村点评招商证券年报.pdf」「摩根大通看好国泰海通证券.pdf」同；② (a) 类：登记简称「汇丰前海」不带「证券」时字段与标题两条路定级不同——「汇丰前海计算机：光模块.pdf」→ ('HSBC','C1')、「2026.10.01-汇丰前海计算机：光模块.md」→ ('汇丰前海证券','C2')，「帕米尔研究与汇丰前海：光模块.pdf」→ HSBC·C1、MD 同写法 → 帕米尔研究/汇丰前海证券·C2；③ (b) 类（修前原码即有）：英文缩写边界只看字母不看数字、「大摩」「小摩」按子串——「低时延10ms级光交换.pdf」→ Morgan Stanley·C1，「GS1编码标准.pdf」「5GS核心网.pdf」→ Goldman Sachs·C1，「PTFE小摩擦系数材料.pdf」→ JPMorgan·C1、「大摩擦力轴承.pdf」→ Morgan Stanley·C1；写法表 341 条 7/7、36/36、run_all 30/30 exit 0；旧版副本 180/161/88/66/83/52/36/22/11 不符均 exit 1；自设变异 25 杀 23；raw/ 2142 件对第十至第六轮码 0 件变化、对修前原码 19 件（等级变 16）；445 文件 SHA-256 前后相同；现 raw/ 三类 0 命中）（原：🔄 已修待再验（2026-12-04 第十一轮 · 第十轮复验 FAIL 两处实错已修，Doctor 选择窗裁外资名单并成 foreign_banks 一张表（字段识别、帕米尔联合、正文落款与定级分支共用 _foreign_bank_in，英文 NFKC）、裸「摩根」不算、增 HSBC、汇丰前海按合资国内；写法表 341 条 7/7、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 180/341、第三至第十轮 161/88/66/83/52/36/22/11 不符均 exit 1；变异 124 杀 110（存活 14 种：12 种冗余保护、1 种等价、1 种列口径边界，见专场文档第十六节）；raw/ 2142 件（输入重新生成）对第十轮码 0 件变化、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第十轮未参与实施的独立复验 FAIL · 实错（同一类问题第十次，(a) 类，均为修前原码起即有、非第十轮引入）：① 外资判定两张名单不一致——字段路径按 registry `foreign_bank_cn`（含「摩根」）认外资，定级分支按 `grade_source` 里另写的中文名（高盛/大摩/小摩/摩根大通/瑞银/花旗/美银/野村/巴克莱）给 C1，「摩根士丹利」无对应：「2026.10.01-摩根士丹利证券与国金证券：光模块.md」→ ('国金','C2')，而「瑞银证券与国金证券」→ UBS·C1、「摩根大通证券与国金证券」→ JPMorgan·C1，违反第十轮裁定「字段以外资牌照开头按外资 C1」；「摩根士丹利证券（中国）：光模块.md」「摩根士丹利：光模块.pdf」→ Research·C2，「大摩：光模块.md」→ Morgan Stanley·C1；② 全角英文外资缩写不统一（Q2）——「ＵＢＳ：光模块.pdf」「2026.10.01-ＭＳ：光模块.md」「ＮＯＭＵＲＡ：光模块.pdf」等 → Research·C2，半角 → UBS/Morgan Stanley/Nomura·C1，英文匹配用原文件名 `filename.upper()` 未经 NFKC；写法表 323 条 6/6、36/36、run_all 30/30 均 exit 0；旧版副本修前原码 166/323、第三至第九轮 147/75/56/71/41/25/11 不符均 exit 1；繁简覆盖测试删条 7/7 被杀、ICU 抽样 70 余字正确；前九轮 FAIL 写法按裁定；自设变异 33 杀 30；raw/ 2142 件对第九、八轮码 0 件变化、对修前原码 19 件（等级变 16）；445 文件 SHA-256 前后相同；现 raw/ 两类 0 命中）（原：🔄 已修待再验（2026-12-04 第十轮 · 第九轮复验 FAIL 已修，Doctor 选择窗裁「用工具生成繁简表」、字段外资牌照在前按外资：char_variants 按 macOS ICU「Hant-Hans」补 27 个名单用字繁体，新测试逐字核（改前实跑 FAIL 缺 27）；字段开头外资「…证券」且不含登记国内全名的按外资；写法表 323 条 6/6、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 166/323、第三至第九轮 147/75/56/71/41/25/11 不符均 exit 1；变异 110 杀 97（存活 13 种为冗余保护或等价，见专场文档第十五节）；raw/ 2142 件（输入重新生成）对第九轮码 0 件变化、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第九轮未参与实施的独立复验 FAIL · 实错（同一类问题第九次，(a) 类：繁体统一写法表 char_variants 只收了部分字，名单里用到的「莱」「携」「经」「学」等繁体字不在表内，同一名字繁简两写定级不同——「巴克萊證券」MD → 巴克萊证券·C2、简体 → Barclays·C1，PDF「巴克萊」→ Research·C2、简体 → Barclays·C1；「东方证券攜手帕米尔」MD 由第八轮码联合 C2 退为 帕米尔研究·C1（第九轮收窄引入），简体「携手」→ 联合 C2；「第一財經證券」「中國人民大學證券研究所」→ C2，简体 → C1）；写法表 310 条 5/5、36/36、run_all 30/30 均 exit 0；旧版副本 159/139/64/46/62/32/16 不符均 exit 1；前八轮 FAIL 写法 120 余条按裁定；名单内全名×13 种连接写法×帕米尔前后 MD/PDF 对拍 3588 组 0 差异；自设变异 28 杀 23；raw/ 2142 件对第八、七、六轮码 0 件变化、对修前原码 19 件（等级变 16）；445 文件 SHA-256 前后相同；现 raw/ 0 命中）（原：🔄 已修待再验（2026-12-04 第九轮 · 第八轮复验 FAIL 四处实错已修，Doctor 选择窗裁「收窄名单外」、合资牌照按国内登记名 C2：名单外「XX证券」后只许接公司尾巴/结尾/分隔符/团队后缀/联合/连接位＋帕米尔，撤「部」「事务」尾巴，外资判定看认出的机构名并按统一写法；写法表 310 条 5/5、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 159/310、第三至第八轮 139/64/46/62/32/16 不符均 exit 1；变异 102 杀 90（存活 12 种为收窄后被上一层覆盖的冗余保护，逐项见专场文档第十四节）；raw/ 2142 件（输入重新生成）对第八轮码 0 件变化、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第八轮未参与实施的独立复验 FAIL · 实错（同一类问题第八次：① 名单外正则把连接位与媒体名开头的「证券」吞成机构名——「帕米尔研究团队与证券时报」→ 帕米尔研究/团队与证券·C2、「华泰与证券时报」→ 华泰与证券·C2；② 第八轮新增尾巴「部」「事务」按前缀匹配，也否掉登记全名——「帕米尔研究：华泰证券部门首席专家会.md」「帕米尔研究：中信证券事务交流.pdf」由 C2 退为 C1；③ 外资判定用原字段、券商识别用统一写法——「瑞銀證券」「美銀證券」MD → 国内券商 C2，简体同名 → UBS/BofA·C1；④ 上市公司「证券投资部」「证券与投资者关系部」「证券管理部」仍认成券商 C2）；写法表 284 条 5/5、36/36、run_all 30/30 均 exit 0；旧版副本 146/126/53/33/46/17 不符均 exit 1；名单内全名＋帕米尔 MD/PDF 对拍 5220 组 0 差异（第七轮码 342）；前七轮 FAIL 写法均按裁定；自设变异 22 杀 18；raw/ 2142 件对第七轮、第六轮码 0 件变化、对修前原码 19 件（等级变 16）；445 文件 SHA-256 前后相同；现 raw/ 四类均 0 命中）（原：🔄 已修待再验（2026-12-04 第八轮 · 第七轮复验 FAIL 已修，Doctor 选择窗裁「登记名单优先」、字段裸简称接结尾认、外资境内牌照＋帕米尔按外资 C1：字段先整段找登记券商再试名单外，名单外名字含起分隔作用的连接位不认，zhengquan_non_broker_tails 增「部」「事务」；写法表 284 条 5/5、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 146/284、第三轮 126、第四轮 53、第五轮 33、第六轮 46、第七轮 17 不符均 exit 1；变异 93 杀 88（存活 5 种均等价，理由见专场文档第十三节）；raw/ 2142 件（输入重新生成）对第七轮码 0 件变化、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第七轮未参与实施的独立复验 FAIL · 实错（同一类问题第七次：字段以帕米尔开头时只剥「帕米尔＋分隔符＋一个连接位」，帕米尔与连接位之间夹汉字、或连接位叠用时，名单外「XX证券」正则仍从第 0 位把前缀吞进机构名，名单内券商也错名，字段与标题/PDF 两路认出的写法不一）：「2026.10.01-帕米尔研究团队与国金证券：光模块.md」→('帕米尔研究/团队与国金证券','C2')，「…帕米尔研究院与国金证券…」→ 帕米尔研究/院与国金证券，「…帕米尔专家会与国金证券…」→ 帕米尔研究/专家会与国金证券，「…帕米尔研究与和国金证券…」→ 帕米尔研究/和国金证券，「…帕米尔研究携手联合国金证券…」→ 帕米尔研究/联合国金证券；同名 PDF 与「帕米尔研究团队、国金证券」写法均 → 帕米尔研究/国金，第五轮码「团队」「专家会」两例亦为 帕米尔研究/国金；等级未变（均 C2），现 raw/ 0 命中。已核过成立：写法表 254 条 5/5、test_grade_source_publisher 36/36、run_all 30/30 均 exit 0；$TMPDIR 副本修前原码 124、第三轮 106、第四轮 41、第五轮 20、第六轮 25 条不符均 exit 1；第六轮 FAIL 三类写法全部修好，媒体、银行、证券部、交易所/协会、帕米尔叠写均挡住；自设 24 种变异杀 22；raw/ 2142 件按生产调用回放，对第六轮码 0 件变化、对修前原码 19 件（等级变 16），与实施者第十二节一致；445 文件 SHA-256 前后相同；生产代码无另写券商名单）（原：🔄 已修待再验（2026-12-04 第七轮 · 第六轮复验 FAIL 三处实错已修，Doctor 批按复验者建议修：字段以帕米尔开头先剥帕米尔与其后分隔符、连接位再认，媒体排除在剥后检查，名单外名字不含帕米尔，non_broker_name_words 增「银行」；写法表 254 条 5/5、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 124/254、第三轮 106、第四轮 41、第五轮 20、第六轮 25 不符均 exit 1；变异 78 杀 76（存活 2 种为冗余兜底名）；raw/ 2142 件对第六轮码 0 件变化、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第六轮未参与实施的独立复验 FAIL · 实错（同一类问题第六次：字段路径只在字段开头认券商，字段以帕米尔开头时名单外「XX证券」正则把帕米尔和连接位吞进机构名或认不出＋吞进媒体/话题词）：①「2026.10.01-帕米尔研究&东方证券：光模块.md」（第四轮 FAIL ① 原列写法）「…帕米尔研究&国投证券…」「…帕米尔研究、东方证券…」「…帕米尔研究 东方证券…」「…帕米尔研究丨东方证券…」「…帕米尔研究×国元证券联合…」现码 ('帕米尔研究','C1')，第五轮码 帕米尔研究/东方证券等·C2、修前原码 C2——回归；②「2026.10.01-帕米尔研究与东方证券：光模块.md」→ ('帕米尔研究/帕米尔研究与东方证券','C2')，名单内也错名：「…帕米尔研究与国金证券联合…」→ 帕米尔研究/帕米尔研究与国金证券、「…帕米尔与国金证券联合…」「…帕米尔研究与华泰证券联合…」「…帕米尔研究与申万宏源证券…」同，而同名 PDF「帕米尔研究与国金证券联合：光模块.pdf」→ 帕米尔研究/国金，第五轮码均为 帕米尔研究/国金 等；③ 过宽：「…帕米尔与中国证券报…」「…帕米尔研究与新浪证券…」「…帕米尔研究与第一财经证券…」「…帕米尔与招商银行证券部…」「…帕米尔研究证券部…」现码 联合·C2，第五轮码 ('帕米尔研究','C1')，违反「帕米尔单独→C1」与媒体排除；现 raw/ 三类均 0 命中。已核过成立：写法表 5/5（227 条）exit 0、test_grade_source_publisher 36/36、run_all 30/30 exit 0；$TMPDIR 副本修前原码 100/227、第三轮 82/227、第四轮 29/227、第五轮 16/227 不符均 exit 1；自设 26 种变异杀 25；raw/ 2142 件对第五轮码 1 件变化、对修前原码 19 件（等级变 16），与实施者第十一节一致；445 文件 SHA-256 前后相同；生产代码无另写券商名单）（原：🔄 已修待再验（2026-12-04 第六轮 · 第五轮复验 FAIL 两处实错已修：Doctor 选择窗裁「字段认，标题只认名单」——名单外「XX证券」只在 MD 发布者字段认，字段含帕米尔时用字段认出的券商判联合，PDF 与纯标题只认 brokers；写法表 227 条 5/5、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 100/227、第三轮 82/227、第四轮 29/227、第五轮 16/227 不符均 exit 1；变异 72 杀 70（存活 2 种为冗余兜底名，等价）；raw/ 2142 件对第五轮码 1 件变化（时富证券 PDF 机构名→Research、等级不变）、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第五轮未参与实施的独立复验 FAIL · 实错（同一类问题第五次：字段与标题/联合两路认得的券商仍不是同一批＋名单外标题匹配新增过宽）：①「2026.10.01-东方证券股份有限公司与帕米尔联合：专家.md」「…国元证券股份有限公司与帕米尔联合研究：专家.md」「…东方证券有限责任公司与帕米尔联合：专家.md」现码→('帕米尔研究','C1')，修前原码→('东方证券'/'国元证券','C2')；同一名字字段单写「东方证券股份有限公司」「国元证券股份有限公司」现码认（C2），标题「帕米尔研究与东方证券股份有限公司联合」「帕米尔研究与东方证券公司联合」认不出（C1），登记名「国金证券股份有限公司」在同一写法下认（C2）；另五字以上名单外名「星展唯高达证券」「中国中金财富证券」字段认、联合与标题路径认不出（标题限两到四字）；②名单外「XX证券」标题匹配把话题词认成券商：「帕米尔研究：数字证券研究专家会」「美国证券策略专家会」「区块链证券研究」「港股证券｜两融专家会」「两融证券-专家会」「关于证券电子化专家会」「浅谈证券研究方法」现码→帕米尔研究/数字证券等·C2，第四轮码与修前原码均 C1，违反「帕米尔单独→C1」；现 raw/ 两类均 0 命中。已核过成立：写法表 5/5（217 条）exit 0、test_grade_source_publisher 36/36 exit 0、run_all 30/30 exit 0；$TMPDIR 副本修前原码 98/217、第三轮码 79/217、第四轮码 30/217 不符均 exit 1；前四轮 FAIL 写法与第四轮口径边界共 105 条实跑，第四轮三处实错（名单外×帕米尔、丨、中国国际金融撞名）均已修好；自造对抗输入 145 条；自设 38 种变异杀 34；raw/ 2142 件回放对第四轮码 1 件变化（时富证券补名）、对修前原码 20 件（等级变 16），与实施者第十节一致；回放前后 445 个文件 SHA-256 清单逐行相同；生产代码无另写的券商名单）（原：🔄 已修待再验（2026-12-04 第五轮 · 第四轮复验 FAIL 三处实错已修：名单外「XX证券」字段与标题两条路共用 _firm_at、「丨」当分隔符、「中国国际金融」改为中金 full_names；Doctor 选择窗裁两条路都认、地名维持 Q4、携手/联合算连接词、媒体只看开头、剥转载前缀；写法表 217 条 5/5、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前码 98/217、第三轮 79/217、第四轮 30/217 不符均 exit 1；变异 68 杀 66（存活 2 种为冗余兜底名，等价）；raw/ 2142 件对第四轮码 1 件变化（时富证券补名、等级不变）、445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第四轮未参与实施的独立复验 FAIL · 实错（同一类问题第四次：路径间名单不一致＋边界收紧漏收分隔符）：①「2026.10.01-东方证券与帕米尔联合研究：专家.md」「2026.10.01-东方证券×帕米尔：光模块.md」「国投证券与帕米尔…」「中银证券&帕米尔研究…」现码→('帕米尔研究','C1')，第三轮码与修前原码→('东方证券'/'国投证券'/'中银证券','C2')，本轮新引入：字段含帕米尔改交联合研报规则，而标题路径只认 brokers 名单、字段路径另有名单外「XX证券」正则，两路认得的券商不是同一集合；纯标题「帕米尔研究与东方证券联合：光模块.pdf」「帕米尔研究与国投证券联合」三版均 C1；②「丨」（U+4E28，按汉字判）不当分隔符：「2026.10.01-国金丨电子：专家访谈.md」「2026.10.01-华泰丨研究所：…」现码→('专家纪要','C1')、修前→国金证券/华泰证券·C2，「帕米尔研究丨国金化工：光模块.pdf」「2026.10.01-国金丨帕米尔：光模块.md」现码 C1、修前 C2；③ 新增过宽：any_tail 的「中国国际金融」撞名——「中国国际金融学会」「中国国际金融论坛」字段→('中金公司','C2')、「帕米尔研究：中国国际金融论坛/中心建设专家会」→ 帕米尔研究/中金·C2（两旧版 C1）；现 raw/ 均 0 命中。已核过成立：写法表 5/5（173 条）exit 0、test_grade_source_publisher 36/36 exit 0、run_all 30/30 exit 0；$TMPDIR 副本修前原码 75/173、第四轮前码 50/173 不符均 exit 1；自设 29 种变异杀 25（存活：名单外全名正则 {2,}→{1,}、团队后缀删「研究」、连接位删「×」、兜底删「方正科技」）；raw/ 2142 件独立回放现码对第四轮前码 17 件变化（等级变 14）、对修前原码 19 件（等级变 16），逐件可由 Q4 与体例词口径解释，与实施者报告一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐行相同；生产代码无另写的券商名单）（原：🔄 已修待再验（2026-12-04 第四轮重设计专场 · 先列写法表 173 条再写代码、券商名并成 rules/publisher_registry.json 的 brokers 一张表；Doctor 选择窗 Q1–Q4 均按推荐裁；写法表 5/5、tests/test_grade_source_publisher.py 36/36、run_all 30/30 exit 0；修前原码 75/173、第三轮码 50/173 不符均 exit 1；变异 43 杀 42；raw/ 2142 件回放现码对第三轮码 17 件变化（帕米尔联合 14 件 C1→C2、补机构名 3 件）、mapping/prices/index.json 445 文件哈希不变 · 待未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第三轮未参与实施的独立复验 FAIL · 实错（过窄回归，标题任意位置认券商）：「帕米尔研究与申万宏源联合：光模块.pdf」「帕米尔研究与申万宏源证券联合」→ 帕米尔研究·C1（修前码 → 帕米尔研究/申万·C2），「帕米尔研究与国泰海通证券联合」→ 帕米尔研究·C1（修前码 → 帕米尔研究/海通证券·C2），违反已裁「帕米尔联合各种连接写法为 帕米尔研究/X·C2」：filename_title_brokers 只登记「申万」、无「申万宏源」「国泰海通」，broker_in_filename 右侧校验把「申万宏源」的「宏源」当不合格尾巴、左边界挡掉「国泰海通证券」里的「海通证券」，自首轮引入、二轮三轮未覆盖，现 raw/ 0 命中。已核过成立：tests/test_grade_source_publisher.py 36/36 exit 0；run_all 29/29 exit 0；$TMPDIR 副本修前码+修前名单 24/36、二轮码+二轮名单 33/36 均 exit 1；自设 17 种变异杀 16（存活 i>=2 改 i>=1 近等价）；前两轮 FAIL 全部写法、9 个过宽反例、交易所/协会、一国金融/中金岭南/华泰柏瑞均符合已裁口径；raw/ 2142 件独立回放现码对修前码只光大周报 2 件变化、对二轮码 0 件；回放前后 mapping/、prices/、index.json 共 445 个文件汇总哈希相同；第 3 件存量订正 3 篇在 canonical 仍全为 C2、7897/8366 不变）（原：🔄 已修待再验（2026-12-04 第三轮 · 第二轮复验 FAIL 为同根第二次，停止逐例补，Doctor 选择窗裁判据「认出全名就认，只管裸简称」：字段以「XX证券」开头即认（只排交易所/协会类尾巴 zhengquan_non_broker_tails 与媒体），裸简称后须为结尾/非汉字分隔符/公司尾巴/团队后缀/联合连接位；标题匹配两侧对称放行 joint_connectors；tests/test_grade_source_publisher.py 36/36 exit 0、run_all 29/29、修前原码 24/36 与二轮码 33/36 均 exit 1、15 种变异全杀；raw/ 2142 件相对修前原码仍只光大周报 2 件变化，mapping/、prices/ 与 index.json 哈希不变 · 待另一未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 第二轮未参与实施的独立复验 FAIL · 实错（同根第二次，按「收口按影响面验」应停止点修）：① 帕米尔联合研报券商在前的写法——「国金与帕米尔联合研究」「华泰与帕米尔联合研究」「国金帕米尔联合」「国金和帕米尔研究联合」→ 帕米尔研究·C1（修前码 → 帕米尔研究/国金·C2）：本轮只放开了券商名左边界，右侧只放行「联合」；② 发布者字段券商名与团队/分析师之间带分隔符或多券商联署——「国金证券 电子团队」「华泰证券 研究所」「中金公司 研究部」「国金证券·电子」「国金证券-电子」「国金证券/电子」「国金证券【樊志远】」「国金证券 樊志远」「国金证券&华泰证券」「国金证券、华泰证券联合」「国金电子&计算机」+ 标题含「专家」→ 专家纪要·C1（修前码 → 国金证券/华泰证券/中金公司·C2）：ok_rest 整串匹配，认不出即落标题 C1 规则。两处均自首轮引入、二轮未覆盖，现 raw/ 0 命中。已核过成立：tests/test_grade_source_publisher.py 33/33 exit 0；run_all 29/29 exit 0；$TMPDIR 副本首轮码+首轮名单 30/33、修前码+修前名单 24/33 均 exit 1（确认各读自带名单）；17 种变异杀 15（存活：兜底名单删去二轮新增 7 个、i>=2 改 i>=0 近等价）；上轮 FAIL 所列 7 种写法与两种帕米尔紧贴写法均已回到 C2、9 个过宽反例/交易所/证券业协会/一国金融/中金岭南/华泰柏瑞仍挡住；raw/ 2142 件独立回放：现码对修前码仅光大周报 2 件变化、对首轮码 0 件变化；回放前后 mapping/、prices/ 444 个文件 + index.json 汇总哈希相同（报告「444 个文件」实为 444+index.json 共 445）；第 2 件体例词与第 3 件存量订正未受二轮影响（3 篇订正稿现码仍判 C2））（原：🔄 已修待再验（2026-12-04 第二轮 · Doctor 选择窗裁「全 40 个简称进前缀表」：filename_broker_prefixes 收全 40 个简称、撞名靠 non_broker_names 兜底；发布者字段放行公司尾巴 corporate_tails（公司/股份有限公司/有限责任公司/有限公司）与团队后缀「研究」；broker_in_filename 对 pamirs_joint_left（帕米尔、与、和、及…）放开左边界、右侧放行「联合」；tests/test_grade_source_publisher.py 33/33 exit 0、run_all 29/29、修前原码 24/33 与首轮码 30/33 均 exit 1、15 种变异全杀；raw/ 2142 件相对修前原码仍只光大周报 2 件变化、mapping/prices/index.json 444 个文件哈希不变 · 待另一未参与实施者复验）（原：🔄 FAIL·已修待再修（2026-12-04 未参与实施的独立复验 FAIL · 实错：修法过窄引入回归——发布者字段「中金公司」（前缀表自己登记的机构名）、「XX证券股份有限公司」「华泰证券研究团队」「中金公司研究部」「申万宏源研究」、不收的歧义简称「中信电子」「华西汽车」及「国泰海通银行/有色」认不出券商后落到标题关键词，标题含「专家/纪要/产业链」时判 专家纪要·C1（修前为对应券商 C2），与 12-02 发布者字段优先规则相反，报告与追记所称「认不出落 Research·C2、等级不变」不成立；另 broker_in_filename 左边界要求前一字非汉字，「帕米尔国金联合研究」「帕米尔研究与国金联合」由 帕米尔研究/国金·C2 退为 帕米尔研究·C1。两处现语料均 0 命中。已核过成立的部分：tests/test_grade_source_publisher.py 32/32 exit 0、run_all 29/29 exit 0、修前码+修前名单 24/32 exit 1；自设 14 种变异杀 13（存活「i>=2 改 i>=0」为近等价变异）；raw/ 2142 件独立回放仅光大周报 2 件变化、与报告一致（8 件 docx 因缺 python-docx 两版同样报错，按空 head 补跑两版一致）；体例词裁定实现成立；图谱存量对订正前备份逐字段比对仅 96 处 data_sources.confidence_level C1→C2 与这 96 个对象 updated_at，与报告逐处清单完全一致，万联 5 处 C3 保留，7897/8366 不变，印章 sha256 与 canonical 一致、旧印章＝备份＝HEAD。存量订正子项（第 3 件）与体例词子项（第 2 件）可单独代勾 ✅，前缀修法（第 1 件）待按追记修后复验）（原：🔄 已修待验（2026-12-04 渊图来源定级专场 · Doctor 问答板 1A 授权：先列影响面再修——白名单 `domestic_aliases` 与文件名前缀 `filename_broker_prefixes` 分表（前缀表只收首轮 25 个简称）；发布者字段只认「XX证券/登记简称」+（空或团队后缀 `broker_team_suffixes`），顺带堵住上海证券交易所、中国证券业协会；写死的 `_DOMESTIC_BROKERS` 子串匹配（同根：一国金融→国金、中金岭南→中金）改为带边界的 `broker_in_filename`；兜底 `non_broker_names`；tests/test_grade_source_publisher.py 32/32、修前码 24/32 exit 1、12 种变异全杀（含帕米尔联合不被国内落款覆盖）、run_all 29/29；raw/ 2142 件回放定级变化 2 件，均为光大周报（Doctor 裁体例词口径），前缀修法现语料 0 命中；逐项见 Database/行业研究/docs/2026-12-04_来源定级专场_前缀误匹配与存量订正.md · 待未参与实施者独立复验）（原：🔄 待修复（2026-12-04 登记；外审第二次查出同根遗漏，按「收口按影响面验」停止点修，修法待 Doctor 定或开渊图信源专场）））））））））））））））））））））））
**优先级**: 🟡 中（现语料 0 件命中，属潜在风险；新入库稿可能踩到，且在 MD 发布者字段里会盖过标题里的 C1 关键词）
**触发/硬证据（实跑）**: 2026-12-04 NOTE-20261203-002 第二轮独立复验自造对抗输入：长江有色金属网→长江证券、招商银行研究院→招商证券、中信出版社→中信证券、太平洋汽车网→太平洋证券、华西医院→华西证券、东方财富网→东方财富证券、信达资产→信达证券、银河电子→中国银河证券、兴业银行→兴业证券，均判 C2。
**根因**: `rules/publisher_registry.json` 的 `domestic_aliases` 简称同时用于「正文落款白名单」和「文件名发布者字段按最长前缀认券商」；第二轮为白名单补的 15 个简称（中信、中泰、海通、银河、中国银河、财通、东方财富、安信、华西、国海、东兴、国联民生、信达、华鑫、太平洋）未申报，顺带放宽了文件名前缀匹配。首轮复验已查出「随口提及当落款」「证券报当券商」两处同族过宽（见 NOTE-20261203-002 追记），本条为同根第二次。
**影响面**: 文件名发布者字段以券商简称开头的非券商来源；等级多为 C2，与媒体默认相同，但机构名错，且标题含「专家」等 C1 词时会被压成 C2。
**另两项留存（同场复验）**: ① 帕米尔联合研报不被国内落款覆盖的排除没有测试（变异存活）；② 光大基础化工周报（标题含「产业链」）现判专家纪要·C1，实为券商周报——是否为「专家纪要」规则开口子待 Doctor 裁。
**建议修法**: 文件名前缀匹配改为要求简称后紧跟「证券」或券商常见团队后缀（如「计算机」「机械团队」等需另列），白名单与前缀匹配分两张表；补上述 9 条反例与帕米尔联合排除的用例。
**预防门禁**: 发布者匹配类改动必须带「名字以券商简称开头的非券商」反例集。
**来源**: 2026-12-04 GAI 错题本积压续场 · NOTE-20261203-002 第二轮独立复验报告。
**追记（2026-12-04 · 渊图来源定级专场 · 实施者自报）**:
- **另两项留存的处置**：① 帕米尔联合排除已补用例 `test_pamirs_joint_not_overridden_by_domestic_body`，变异「去掉排除」被杀；② 光大周报口径 Doctor 选择窗裁「体例词让『产业链』失效」：`publisher_registry.json` 增 `report_genre_words`，文件名含周报、点评、快评等时「产业链」不触发专家纪要（专家、纪要不受影响）；光大 MD→光大证券·C2、PDF→Research·C2，图谱存量本已是 C2。
- **NOTE-20261203-002 限制④（图谱存量 101 处）**：成因逐处核对后 Doctor 裁「订正 96 处，万联 C3 保留」：西部计算机 33、西部证券（郑宏达）31、开源证券机械团队 32 处 C1→C2，经 `surgery_20261204_grade_source_stock_c1c2.py` 候选件 → `kg_promote --manifest mapping/_manifest_20261204_gradefix.json`，exit 0、全门禁通过、计数 7897/8366 不变；万联 5 处 C3 视为逐条甄别痕迹保留。
- **新发现的同根面**（已一并修）：「证券」截断规则会把「上海证券交易所」「中国证券业协会」截成券商；写死名单 `_DOMESTIC_BROKERS` 按子串认券商（一国金融、中金岭南、东方财富网），能把帕米尔纯纪要误判联合研报 C2。
- **限制**：~~前缀表不收歧义简称，「中信电子」这类认不出时落 Research·C2（等级不变）~~（复验 FAIL 订正：认不出时落标题规则，标题含专家/纪要即 C1，「等级不变」不成立；第二轮已收全 40 个简称，见下条追记）；团队后缀与兜底名单有限；「帕米尔研究：西部计算机-…」不当联合研报（名单未扩，按规则或应 C2，未裁）。

**追记（2026-12-04 · 独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑）**：现码 `grade_source("2026.10.01-中金公司：专家访谈纪要.md")`→('专家纪要','C1')，修前码→('中金公司','C2')；同样退为 C1 的：「国金证券股份有限公司」「华泰证券研究团队」「中金公司研究部」「申万宏源研究」「国泰海通银行」「国泰海通有色」「中信电子」「华西汽车」+ 标题含「专家」；`grade_source("帕米尔国金联合研究：光模块.pdf")`、「帕米尔研究与国金联合：光模块.pdf」→('帕米尔研究','C1')，修前→('帕米尔研究/国金','C2')。
- **根因**：`broker_from_publisher_field` 只放行「XX证券/登记简称」+（空或 `broker_team_suffixes`），「公司」「股份有限公司」「研究」等常见券商自称尾巴不在后缀表，前缀表的值「中金公司」本身也过不了；认不出后落到下方「专家/纪要/产业链」C1 规则，而非 Research·C2。`broker_in_filename` 的左边界（前一字非汉字）挡掉了「帕米尔国金」「与国金」这类联合写法。
- **影响面**：新入库 MD 稿中券商以上述写法署名、标题带专家会/纪要类词时被抬成 C1；帕米尔联合研报以紧贴写法命名时被抬成 C1。现 raw/ 语料 0 命中，存量不受影响。
- **建议修法**：发布者字段放行「公司」「股份有限公司」「有限公司」及「证券研究/研究团队」类尾巴（或把登记机构全名也作为可认形态）；明确认不出券商时的落点（是否仍让标题 C1 词生效）请 Doctor 定；帕米尔联合判定的左边界对「帕米尔」「与」「和」「×」等连接位放行；补上述用例并更正报告第六节与上条追记里「等级不变」的表述。
**追记（2026-12-04 · 复验 FAIL 后第二轮修复 · 实施者自报）**:
- **修法**：① Doctor 裁「全 40 个简称进前缀表」，二轮 15 个简称收进 `filename_broker_prefixes`，仍须「简称＋（空/公司尾巴/团队后缀）」；撞名兜底增 中信重工、中信特钢、中信海直、华西股份、安信信托、财通基金、海通恒信。② 新键 `corporate_tails`：「中金公司」「国金证券股份有限公司」「中金公司研究部」可认；团队后缀增「研究」（「华泰证券研究团队」「申万宏源研究」）。③ 新键 `pamirs_joint_left`：券商名紧跟「帕米尔」「与」「和」「及」「、」「&」「×」时不受左边界限制，右侧放行「联合」（「帕米尔国金联合研究」「帕米尔研究与国金联合」回到 帕米尔研究/国金·C2）。备份后缀 `.bak_2026-12-04_prefix-guard-r2`。
- **测试**：33 例（新增 `test_review_fail_regressions_r2`，改写两例被新裁定推翻的旧断言：歧义简称不进前缀表 → 撞名由兜底挡住）；首轮码 30/33、修前原码 24/33（均 exit 1）；15 种变异全杀（新增不认公司尾巴、不放连接位、右侧不放联合、左边界全放）。首轮写的「登记机构名也作可认形态」那段为死代码（登记名都以证券/公司结尾，已被覆盖），变异存活后删除。
- **仍存限制**：「简称＋银行/有色」类团队名（国泰海通银行）认不出，标题含专家时为 C1；「长江电子」「国盛电子」这类拼出的真实公司会认成券商 C2；「帕米尔研究：西部计算机-…」两篇 52 处 C1 是否按联合研报处理未裁；8 件 docx 回放时缺 python-docx，head 为空（两版同样处理）。

**追记（2026-12-04 · 第二轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑）**：现码 `grade_source("国金与帕米尔联合研究：光模块.pdf")`→('帕米尔研究','C1')，修前码→('帕米尔研究/国金','C2')；同样退为 C1 的：「华泰与帕米尔联合研究」「国金帕米尔联合」「国金和帕米尔研究联合」、MD「2026.10.01-国金与帕米尔联合研究：专家.md」（修前→国金证券·C2）。现码 `grade_source("2026.10.01-华泰证券 研究所：专家.md")`→('专家纪要','C1')，修前码→('华泰证券','C2')；同样退为 C1 的发布者字段：「国金证券 电子团队」「中金公司 研究部」「国金证券·电子」「国金证券-电子」「国金证券/电子」「国金证券|电子」「国金证券【樊志远】」「国金证券 樊志远」「国金证券&华泰证券」「国金证券、华泰证券联合」「国金电子&计算机」；首轮码结果与现码相同（首轮引入、二轮未覆盖）。另「民生证券（分析师：张三）」因发布者正则在括号内冒号处截断，现码 C1、修前码 C2（低频）。
- **根因**：① `broker_in_filename` 只给券商名左侧开了 `pamirs_joint_left` 例外，右侧仍只放行「证券」「公司」「联合」与团队后缀，券商在前、帕米尔在后（「国金与帕米尔」「国金帕米尔」）被右边界挡掉，落入「帕米尔纯纪要」C1；② `broker_from_publisher_field` 的 `ok_rest` 要求券商名后的余串整串等于（空/公司尾巴/团队后缀），空格、间隔号、横杠、斜杠、方括号、联署连接符都使余串不合格，认不出后落到标题「专家/纪要/产业链」C1 规则。与上轮 FAIL 两条实错同根（白名单整串匹配 + 认不出即落 C1），属同根第二次。
- **影响面**：新入库稿以上述写法命名时被抬成 C1；现 raw/ 2142 件 0 命中，图谱存量不受影响。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：按「收口按影响面验」先列全写法面再改，不再逐例点修——帕米尔联合判定改为「文件名同时含帕米尔与合格券商名（两侧边界对称放行连接位）」；发布者字段先按分隔符（空白、·、-、/、|、&、、、【】）切段，首段认券商即可，或把「认出券商名但余串不合格」与「认不出」区分，后者才让标题 C1 词生效（此落点属方法裁定，问 Doctor）；补上述用例及二轮新增兜底 7 个名字的断言（变异「删去二轮新增兜底」现存活）。
- **仍存限制（复验者实跑，Doctor 已裁接受同类）**：长江传媒、光大环保、长江汽车、中信医药、兴业研究（兴业银行旗下研究机构）认成对应券商 C2；新浪证券、和讯证券（财经门户）三版本均认成券商 C2（修前即有）；海通国际（港股券商）现码认不出，标题含专家时 C1。
- **来源**：2026-12-04 第二轮独立复验（未参与实施）· 对抗输入与回放脚本在 $TMPDIR，已删。
**追记（2026-12-04 · 第二轮复验 FAIL 后第三轮修复 · 实施者自报）**:
- **判据改法（Doctor 裁「认出全名就认，只管裸简称」，不再逐例补）**：`broker_from_publisher_field` ① 字段以「XX证券」（证券前全为汉字）开头即认该券商，后面写分隔符、团队、分析师、联署都不管，只排 `zhengquan_non_broker_tails`（交易所、业协会、投资基金业协会、监督管理、登记结算、报社）；② 只写简称时，后面须是结尾、非汉字分隔符、公司尾巴、团队后缀、联合连接位或「联合」（统一由 `_ok_after_short` 判）。`broker_in_filename` 左侧放行开头/非汉字/联合连接位，不以「证券」结尾的名字右侧同用 `_ok_after_short`，两侧对称。新键 `joint_connectors` 取代 `pamirs_joint_left`；前缀表增「海通国际」。备份后缀 `.bak_2026-12-04_prefix-guard-r3`。
- **清理**：二轮补的 7 个兜底名字（中信重工等）在新判据下已被挡住，属冗余数据，删除（用例 `test_backstop_names_r2_pinned` 保留钉住行为）；「非证券结尾全名直接认」与「简称+公司尾巴」互为冗余，删前者。
- **测试**：36 例（新增全名放宽、连接位两侧、兜底钉住三例），二轮码 33/36、修前原码 24/36；15 种变异全杀。
- **仍存限制**：裸简称+团队后缀拼出的真实公司（长江传媒、光大环保、长江电子等）认成券商 C2；「新浪证券」「和讯证券」这类「XX证券」媒体名（三版相同）认成 C2；「帕米尔研究：西部计算机-…」52 处 C1 未裁。

**追记（2026-12-04 · 第三轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑）**：现码 `grade_source("帕米尔研究与申万宏源联合：光模块.pdf")`→('帕米尔研究','C1')，修前码→('帕米尔研究/申万','C2')；「帕米尔研究与申万宏源证券联合：光模块.pdf」同；「帕米尔研究与国泰海通证券联合：光模块.pdf」现码→('帕米尔研究','C1')，修前码→('帕米尔研究/海通证券','C2')；二轮码结果与现码相同。非帕米尔 PDF「申万宏源证券：电子周报.pdf」「国泰海通证券：电子周报.pdf」机构名由 申万/海通证券 退为 Research（等级同为 C2）。
- **根因**：标题路径的券商名单 `filename_title_brokers` 与发布者字段前缀表分开维护，只收「申万」不收全名「申万宏源」、不收「国泰海通」；`broker_in_filename` 对不以「证券」结尾的名字要求右侧合格（`_ok_after_short`），「申万宏源」的「宏源」不合格；左边界又挡掉「国泰海通证券」里的「海通证券」（该用例 `test_title_broker_needs_boundary` 只断言了负例「国泰海通证券不单认海通证券」「申万菱信不是申万」，没有「申万宏源」「国泰海通」正例）。与前两轮同族（名字边界收紧后漏收合格全名）。
- **影响面**：帕米尔与申万宏源、国泰海通的联合研报按全名命名时被判帕米尔纯纪要 C1；现 raw/ 0 命中、图谱存量不受影响。另「帕米尔研究与中信建投联合」「帕米尔研究与国泰海通联合」三版均为 C1（名单本就缺，修前即有）。
- **建议修法**（不在复验者权限内）：标题路径的券商名由 `filename_broker_prefixes` 的登记名（简称与机构全名）派生或至少补「申万宏源」「国泰海通」「中信建投」，不再单独手维护；补上述正例。
- **本轮新引入的过窄（口径边界，建议 Doctor 定，不计入 FAIL 依据）**：全名分支要求「证券」前全为汉字，「Huatai华泰证券」「Huatai 华泰证券」「GF广发证券」修前码与二轮码为 C2、现码在标题含专家时为 C1；「【国金证券】电子」「（国金证券）」修前码 C2（机构名带括号）、二轮与现码 C1；常见错字「国金证劵」修前码 C2、现码 C1。
- **已接受限制同类（复验者实跑，不构成 FAIL）**：长江和记（简称+连接位「和」）、长江传媒、方正电子认成对应券商 C2；新浪证券、财新网证券频道认成 C2；简称后接英文或数字按非汉字分隔符放行，「东方财富Choice」「国金Research」「中信2026」认成券商（修前即同）；「XX证券」开头的非券商机构不在排除尾巴内的仍认 C2——香港证券及期货事务监察委员会、中国证券投资者保护基金、中国证券金融股份有限公司、深圳证券信息有限公司（修前即同，可考虑补进 `zhengquan_non_broker_tails`）；繁体「華泰證券」三版均认不出。
- **来源**：2026-12-04 第三轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，已删。

**追记（2026-12-04 · 第四轮重设计专场 · 实施者自报，待独立复验）**:
- **做法换了**：先在 `tests/test_broker_naming_table.py` 按写法类别列全正反例（173 条，每条带期望与依据：全名、公司尾巴、团队、分析师与括号含括号内冒号、分隔符、联署、英文前缀、括号包名、错字、繁体、全半角、帕米尔联合各连接写法与纯纪要反例、撞名非券商、证券类媒体、交易所/协会/港证监会/投保基金、外资牌照、非帕米尔标题路径），再写代码；另加派生一致性测试（名单里每家券商在字段、标题、正文落款三条路都认得）。
- **单一名单**：`domestic_aliases`、`filename_broker_prefixes`、`filename_title_brokers` 并成 `brokers`（44 条，含 title_label、any_tail、title_short），删 `corporate_tails`（变异证明简称＋公司尾巴为死规则）；字段与标题共用一个判断 `_broker_at`；加载器拒收旧名单残留与同机构 title_label 分叉。
- **口径（Doctor 本场裁）**：Q1 剥开头英文/括号；Q2 「证劵」当「证券」；Q3 港证监会、投保基金、证金公司、深证信息排除；Q4 标题「简称＋登记行业组」算券商，帕米尔这类判联合 C2。
- **变异查出的新实错（已修）**：全名因交易所尾巴被否后退回简称，「上海」一旦登记，「上海证券交易所」经简称＋「证券」绕过排除；改为全名被尾巴否即止。
- **回放影响**：帕米尔联合 14 件 C1→C2；图谱存量相关约 260 处 C1 未订正（Doctor 选项写明另开专场）。逐项见 `Database/行业研究/docs/2026-12-04_来源定级专场_前缀误匹配与存量订正.md` 第九节。
- **仍存限制**：简称＋行业组拼出的真实非券商（长江传媒、光大环保）仍认成券商，帕米尔标题里会判联合 C2；兜底名单「中金岭南」冗余（变异存活，等价）。

**追记（2026-12-04 · 第四轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑，$TMPDIR 三版副本同输入 `grade_source(fn)`）**：
  - ① 名单外券商＋帕米尔：`2026.10.01-东方证券与帕米尔联合研究：专家.md` 现码 ('帕米尔研究','C1')，第四轮前码与修前原码 ('东方证券','C2')；`2026.10.01-国投证券与帕米尔联合研究：专家.md`、`2026.10.01-东方证券×帕米尔：光模块.md`、`2026.10.01-中银证券&帕米尔研究：光模块.md` 同（旧两版分别为 国投证券/东方证券/中银证券·C2）；`2026.10.01-帕米尔研究&东方证券：光模块.md` 现码 C1、修前 C2。纯标题 `帕米尔研究与东方证券联合：光模块.pdf`、`帕米尔研究与国投证券联合：光模块.pdf`、`2026.10.01-帕米尔研究：东方证券电子-光模块.md`、`帕米尔研究与時富證券联合：x.pdf` 三版均 ('帕米尔研究','C1')。同一券商在字段路径能认（`2026.10.01-东方证券：专家访谈.md`→东方证券·C2），在标题／联合路径认不出。
  - ② 「丨」分隔符：`2026.10.01-国金丨电子：专家访谈.md` 现码 ('专家纪要','C1')，修前 ('国金证券','C2')；`2026.10.01-华泰丨研究所：专家访谈.md` 同（修前 华泰证券·C2）；`帕米尔研究丨国金化工：光模块.pdf`、`2026.10.01-国金丨帕米尔：光模块.md` 现码 ('帕米尔研究','C1')，修前 C2；`2026.10.01-帕米尔研究丨西部计算机-光模块.md` 现码 C1。第四轮前码与现码相同（前三轮引入、本轮未覆盖）。
  - ③ 过宽：`2026.10.01-中国国际金融学会：专家访谈.md`、`…中国国际金融论坛：…` 现码 ('中金公司','C2')，两旧版 ('专家纪要','C1')；`2026.10.01-帕米尔研究：中国国际金融论坛专家会.md`、`…中国国际金融中心建设专家会.md` 现码 ('帕米尔研究/中金','C2')，两旧版 ('帕米尔研究','C1')；`中国国际金融学会：年报.pdf` 现码 ('中金','C2')。
- **根因**：① `broker_from_publisher_field` 在 `_broker_at` 之外还有名单外「XX证券」正则（口径 1「名单外全名照认」），而 `broker_in_filename` 只认 brokers 名单；本轮新加「字段含帕米尔交联合研报规则」后，字段里能认的名单外券商一进联合路径就认不出，落入帕米尔纯纪要 C1。单一名单只统一了「名单内」部分，字段与标题两路认得的券商集合仍不一致。② `_is_han` 按 U+4E00–9FFF 判分隔符，「丨」在此区间，被当成汉字，简称后接「丨」不合格，左边界也不放行。③ 「中国国际金融」标 any_tail（说明写「不与任何非券商撞名」），但它与中国国际金融学会、论坛、中心等撞名。
- **影响面**：新入库稿中名单外券商（东方证券、国投证券（原安信）、中银证券、华安、国元、长城等）与帕米尔联合研报被判 C1；以「丨」分隔的券商署名与帕米尔联合研报被判 C1；以「中国国际金融」开头的非券商机构被判中金 C2。现 raw/ 2142 件均 0 命中，图谱存量不受影响。
- **是否同一类问题**：是。① 属「某条路径的名单与另一条不一致」（前三轮第三次 FAIL 的标题名单缺申万宏源同族）；② 属「边界收紧后漏收合格写法」（第二轮 FAIL 的分隔符同族）；③ 属本条原始的「简称撞名过宽」。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：标题与联合路径也认「XX证券」全名（左边界同简称规则、排除 zhengquan_non_broker_tails 与 media_names），或字段含帕米尔时先用字段路径认券商再判联合，使两路认得的集合相同；「丨」等形似竖线的 CJK 字（丨、〡）并入分隔符；「中国国际金融」去掉 any_tail 或把学会、论坛、中心补进兜底；写法表补上述三类及「名单外券商×帕米尔」「丨」用例，派生一致性测试加名单外全名一项。
- **变异存活（测试缺口，非实错）**：名单外全名正则 `{2,}`→`{1,}`、团队后缀删「研究」（无「简称＋研究」用例）、连接位删「×」（唯一用例的国金是 title_short，不经连接位分支）、兜底删「方正科技」（被后文规则挡住，等价冗余）。
- **口径边界（不计入 FAIL 依据，建议 Doctor 定）**：
  - 地名＋行业组：「帕米尔研究：东北半导体产业专家会」「东北汽车产业」「西部新能源基地」「中信海外并购」「太平洋研究院海底光缆」→ 判联合 C2（两旧版 C1），字段「西部新能源基地」「东北汽车」→ 券商 C2；属已接受的「简称＋行业组拼出非券商」同类，但东北、西部是地名，碰撞面更大。
  - 标题裸简称不对称：「帕米尔研究：华泰｜…」（旧名单 title_short）→ C2，「帕米尔研究：天风-…」「帕米尔研究：西部 计算机-…」→ C1。
  - 连接词：「帕米尔研究携手国金」「帕米尔研究联合国金」现码 C1、修前 C2。
  - 「证」异体「証」（`國金証券`、`華泰証券`）不在 char_variants，现码 C1（修前 国金証券 为 C2）；「（转）国金证券」「【转】国金证券」开头是汉字不剥，C1（修前 C2）。
  - 字段任意位置含媒体名即整段不认：`国金证券研究所·财新网转载`、`国金证券（证券时报转载）` → C1，与口径 1「认出全名后面不管」相反；本轮把财新网补进媒体名后前一例由 C2 变 C1。
  - 「XX证券」开头的其他非券商仍认：中国证券博物馆、中国资产证券化论坛（→「中国资产证券」）、中国人民大学证券研究所、第一财经证券（三版相同）；「平安研究院」→ 平安证券、「中信建投基金」→ 中信建投证券（基金公司）。
  - 正文落款不做繁体／错字统一（「華泰證券研究所」「国金证劵研究所」认不出），且 `body_domestic_pattern` 只抓「XX证券」，名单里的「中金公司」在落款路径永远匹配不到。
  - `rules/confidence_levels.md` 末节「国内券商关键词列表」仍是 22 个名字的手写清单（无代码消费，属文档陈旧）。
- **已核过成立**：写法表 5/5（173 条）exit 0；`tests/test_grade_source_publisher.py` 36/36 exit 0；`tests/run_all.py` 30/30 exit 0；修前原码＋修前名单 75/173、第四轮前码＋名单 50/173 不符，均 exit 1；前三轮 FAIL 写法（中金公司/公司尾巴/团队/分隔符/联署/券商在前的帕米尔联合/申万宏源/国泰海通证券/中信建投/英文前缀/括号/证劵/繁体/港证监会等四家）在写法表内均已覆盖并通过；自造对抗输入 131 条；raw/ 2142 件回放变化清单与实施者第九节一致（帕米尔联合 14、补机构名 3、光大周报 2）；回放前后 445 个文件哈希清单相同；生产代码 grep 无另写的券商名单。8 件 docx 缺 python-docx，head 按空串，三版同样处理。
- **来源**：2026-12-04 第四轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，已删。

**追记（2026-12-04 · 第五轮修复 · 实施者自报，待独立复验）**:
- **实错处置**：① 名单外券商＋帕米尔：字段与标题共用一个判断 `_firm_at`（登记名单 → 名单外 `_generic_zq_at`），标题里的名单外「XX证券」限两到四字并须后接分隔符/行业组/「联合」/连接位＋帕米尔或券商，不以连接位、帕米尔、媒体名开头；② `char_variants` 增「丨」→「|」；③ 删「中国国际金融」简称条目，中金加 `full_names`。
- **Doctor 本场新裁**：名单外两条路都认；地名＋行业组维持 Q4；「携手」「联合」为连接词；字段媒体名只看开头；剥「转载/转自/转」前缀。事实性补充：異体「証」、正文落款统一繁体与错字、「XX证券」开头的大学/资产/博物馆/第一财经不认。
- **证据与限制**：见 `Database/行业研究/docs/2026-12-04_来源定级专场_前缀误匹配与存量订正.md` 第十节。

**追记（2026-12-04 · 第五轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑，$TMPDIR 三版副本各读自带名单，同输入 `grade_source(fn)`）**：
  - ① 名单外全名带公司尾巴、或五字以上，进联合/标题路径认不出：`2026.10.01-东方证券股份有限公司与帕米尔联合：专家.md` 现码与第四轮码 ('帕米尔研究','C1')，修前原码 ('东方证券','C2')；`2026.10.01-国元证券股份有限公司与帕米尔联合研究：专家.md`（修前 国元证券·C2）、`2026.10.01-东方证券有限责任公司与帕米尔联合：专家.md`（修前 东方证券·C2）同；纯标题 `帕米尔研究与东方证券股份有限公司联合：光模块.pdf`、`帕米尔研究与东方证券公司联合：x.pdf` 三版均 C1。对照：字段 `2026.10.01-东方证券股份有限公司：专家访谈.md`→('东方证券','C2')、`…国元证券股份有限公司：…`→('国元证券','C2')；登记名 `帕米尔研究与国金证券股份有限公司联合：光模块.pdf`→('帕米尔研究/国金','C2')。五字以上：字段 `星展唯高达证券`、`中国中金财富证券`→ C2，`…与帕米尔联合研究：专家.md`、`帕米尔研究与…联合：光模块.pdf` 现码 C1（修前原码分别为 星展唯高达证券·C2、帕米尔研究/中金·C2）。
  - ② 名单外标题匹配过宽：`2026.12.01-帕米尔研究：数字证券研究专家会.md`→('帕米尔研究/数字证券','C2')；`…美国证券策略专家会`→美国证券、`…区块链证券研究`→区块链证券、`…港股证券｜两融专家会`→港股证券、`…两融证券-专家会`→两融证券、`…关于证券电子化专家会`→关于证券、`…浅谈证券研究方法`→浅谈证券，均 C2；第四轮码与修前原码均 ('帕米尔研究','C1')。非帕米尔 PDF `关于证券电子化.pdf` 机构名 Research→「关于证券」（等级同 C2）。
- **根因**：`_generic_zq_at` 在标题里（title=True）要求「证券」后接 `_cont_ok`（「证券」「联合」、团队后缀、非汉字、连接位＋帕米尔/券商），不放行「股份有限公司」「有限责任公司」「公司」，而字段路径（title=False）后面不管、登记全名在 `_firm_at` 里也不管——同一机构在字段与联合路径的认法仍不对称（口径 6）；标题里名字限两到四字，字段不限上限。另一方面「两到四字汉字＋证券＋团队后缀/非汉字」这个形状本身也匹配「数字证券研究」「美国证券策略」这类话题词，团队后缀含「研究」「策略」「海外」「宏观」等泛词，非汉字分隔符一律放行。写法表 S 类只有「解读证券法修订」「资产证券化」两条后接汉字的反例，没有后接团队后缀或分隔符的话题词反例。
- **影响面**：新入库帕米尔联合稿以名单外券商法定全称署名时判 C1；帕米尔纯专家会标题以「两到四字＋证券」开头且后接研究/策略/分隔符时判联合 C2。现 raw/ 2142 件两类均 0 命中，图谱存量不受影响。
- **是否同一类问题**：是。① 与第四轮 FAIL ①（东方证券与帕米尔，字段认、联合认不出）、第三轮 FAIL（标题名单缺申万宏源）同族：两路认法不一致；② 与第四轮 FAIL ③（中国国际金融论坛）、本条原始问题同族：扩大认法时没配反例集。按「收口按影响面验」，外审第五次查出同族，应停止点修。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：标题里名单外全名后接「股份有限公司/有限责任公司/有限公司/公司」也放行（与字段一致）；字段含帕米尔时先以字段路径认出的名字作为联合判定的券商，或字段与标题对名单外名字用同一套前后边界；标题里名单外名字放行的后接集合是否收窄（例如只放行「联合」、连接位＋帕米尔/券商、行业组中的具体行业词，不放行「研究」「策略」「海外」与裸分隔符）属方法取舍，请 Doctor 定；写法表补上述正反例。
- **变异存活（测试缺口，非实错）**：去掉 NFKC（全角「＆」作连接位的「西部＆帕米尔」无用例）、帕米尔判定不统一写法（无「國金與帕米爾聯合研究：…md」字段用例）、`non_broker_name_words` 删「学院」（无用例）；连接位不按长度排序为等价变异。
- **口径边界（不计入 FAIL 依据，建议 Doctor 定）**：标题里登记全名不看左边界、名单外要求左边界——「帕米尔研究：电子行业华泰证券深度」C2、「…电子行业东方证券深度」C1；名单外名字吞进前面的词（「关于东方证券电子」→「关于东方证券」，等级不受影响，实施者已报）；「转载自国金证券」→机构名「自国金证券」（等级不受影响）；「转自：国金证券」因发布者正则在首个冒号截断，字段只剩「转自」→ C1；「中金财富」「华泰金融控股」「中信里昂」（券商子公司简称，修前 C2）现 C1；「工商银行证券部」→「工商银行证券」、「金融界证券」→ C2；标题裸简称不对称（「华泰｜」C2、「天风-」C1，第四轮已列）；正文落款只认名单内机构；`rules/confidence_levels.md` 末节 22 名手写清单仍在（无代码消费）；`tests/test_broker_naming_table.py` 中 `test_field_function_standalone` 注释称「grade_source 外层另有一道媒体过滤」，第五轮已删该过滤，注释陈旧。
- **已核过成立**：写法表 5/5（217 条）exit 0；`tests/test_grade_source_publisher.py` 36/36 exit 0；`tests/run_all.py` 30/30 exit 0；修前原码 98/217、第三轮码 79/217、第四轮码 30/217 不符，均 exit 1（确认各读自带名单）；前四轮 FAIL 写法与第四轮口径边界 105 条实跑，第四轮三处实错与「携手/联合」「証」「转载前缀」「媒体只看开头」「大学/资产/博物馆/第一财经」均按第五轮裁定生效；名单外 2–4 字券商（华福、国元、第一创业、中银国际、长城国瑞、中信里昂、中泰国际、汇丰前海）在字段、字段＋帕米尔、标题联合、标题行业组、PDF 默认分支五处结果一致；raw/ 2142 件按生产调用回放（head 按后缀读、first_page=read_first_page_text），现码对第四轮码 1 件变化、对修前原码 20 件（等级变 16：帕米尔联合 14、光大周报 2；补名 4），逐件可由 Q4、体例词与第五轮名单外口径解释，与实施者第十节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐行相同；生产代码 grep 无另写的券商名单。docx 缺 python-docx，三版同样处理；旧版副本共用现行 rules/*.py。
- **来源**：2026-12-04 第五轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，已删。

**追记（2026-12-04 · 第六轮修复 · 实施者自报，待独立复验）**:
- **裁定**：第五轮复验 FAIL 为同类第五次，停手问 Doctor；Doctor 选择窗裁「字段认，标题只认名单（推荐）」。
- **修法**：`kg_ingest.py` 名单外 `_generic_zq_at` 只在字段路径调用；新增 `_publisher_field_hit`，`grade_source` 在 MD 发布者字段含帕米尔时用字段认出的券商判联合（否则用标题认出的名单券商）。`rules/publisher_registry.json` 只改 `_说明`。写法表 S 类按新口径改写并补第五轮实错写法（公司尾巴、五字以上名单外名、话题词），陈旧注释订正。
- **自验（实跑）**：写法表 227 条 5/5 exit 0；`tests/test_grade_source_publisher.py` 36/36；`tests/run_all.py` 30/30；$TMPDIR 副本修前原码 100/227、第三轮 82/227、第四轮 29/227、第五轮 16/227 不符均 exit 1；变异 72 杀 70（存活：兜底删中金岭南、方正科技，冗余等价）；raw/ 2142 件回放对第五轮码 1 件变化（时富证券 PDF 机构名→Research，C2 不变）、对第四轮码 0 件、对修前原码 19 件（等级变 16）；回放前后 mapping/、prices/、index.json 445 个文件 SHA-256 逐行相同。
- **仍存限制**：名单外券商在 PDF/纯标题里不认（要认须登记 brokers）；「转自：国金证券」冒号截断；简称＋行业组撞真实非券商与地名（Doctor 已裁维持）；图谱存量约 260 处帕米尔联合 C1 未订正（另开专场）。逐项见 `Database/行业研究/docs/2026-12-04_来源定级专场_前缀误匹配与存量订正.md` 第十一节。

**追记（2026-12-04 · 第六轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑，$TMPDIR 副本各读自带名单，同输入 `grade_source(fn, False, fn, "")`；格式 现码 / 第五轮码 / 修前原码）**：
  - ① 字段以帕米尔开头、名单外券商在非汉字连接位后——认不出（回归）：`2026.10.01-帕米尔研究&东方证券：光模块.md` ('帕米尔研究','C1') / ('帕米尔研究/东方证券','C2') / ('帕米尔研究&东方证券','C2')（此写法即第四轮 FAIL ① 所列，第五轮已修好）；`…帕米尔研究&国投证券：…`、`…帕米尔研究、东方证券：…`、`…帕米尔研究 东方证券：…`、`…帕米尔研究丨东方证券：…`、`…帕米尔研究×国元证券联合：…`、`…帕米尔研究×东方证券：专家访谈.md` 同（现码 C1，第五轮码与修前原码 C2）。
  - ② 字段以帕米尔开头、券商在汉字连接位后——机构名吞进帕米尔与连接位，名单内也错名：`2026.10.01-帕米尔研究与东方证券：光模块.md` → ('帕米尔研究/帕米尔研究与东方证券','C2') / ('帕米尔研究/东方证券','C2')；名单内 `…帕米尔研究与国金证券联合：…` → 帕米尔研究/帕米尔研究与国金证券（第五轮码 帕米尔研究/国金；同名 PDF `帕米尔研究与国金证券联合：光模块.pdf` 现码 帕米尔研究/国金），`…帕米尔与国金证券联合…`、`…帕米尔研究与华泰证券联合…`、`…帕米尔研究与申万宏源证券…`、`…帕米尔研究携手东方证券…`、`…帕米尔东方证券联合…`、`…帕米尔与高盛高华证券…` 同类。等级仍 C2，但违反「名称为 帕米尔研究/X」与同一券商各路径同名。
  - ③ 过宽（非券商吞进机构名）：`2026.10.01-帕米尔与中国证券报：专家访谈.md` → ('帕米尔研究/帕米尔与中国证券','C2') / ('帕米尔研究','C1') / ('帕米尔研究','C1')；`…帕米尔研究与新浪证券…`、`…帕米尔研究与第一财经证券…`、`…帕米尔与招商银行证券部…`、`…帕米尔研究证券部…`、`…帕米尔研究与中国证券报：光模块.md` 现码均联合 C2，第五轮码均 C1。
- **根因**：`_publisher_field_hit` 只在字段第 0 位调 `_firm_at(s, 0, reg, title=False)`。字段以「帕米尔/帕米尔研究」开头时第 0 位不是券商：名单查不到，就落到名单外 `_generic_zq_at` 的 `[\u4e00-\u9fff]{2,}?证券`——中间全是汉字时把「帕米尔研究与」一起吞进名字（②，媒体名排除只看第 0 位，于是 ③ 的媒体、「证券部」也被认）；中间有非汉字（&、、、空格、丨→|、×）时正则断开返回 None，`_pf_hit` 为 None 退回标题路径，而标题只认名单，名单外券商认不出（①）。第五轮由标题路径的左边界（帕米尔＋连接位放行）认出这些写法，第六轮把名单外移出标题路径后，字段路径没有对应的「跳过帕米尔＋连接位」。写法表 S 类只有「券商在前、帕米尔在后」的字段用例，没有「帕米尔在前、券商在后」的字段用例。
- **影响面**：新入库 MD 以「帕米尔研究＋连接位＋券商」写发布者字段时：名单外券商经非汉字连接位判 C1；经汉字连接位的券商名（含名单内）记成「帕米尔研究与XX证券」；「帕米尔＋连接位＋媒体/XX证券部」判联合 C2。现 raw/ 2142 件 0 命中（对第五轮码仅时富证券 1 件变化），图谱存量不受影响。
- **是否同一类问题**：是，第六次。①② 属 (a)「不同路径认得的券商不是同一批/同一写法」（字段帕米尔在前 vs 在后、字段 vs PDF 标题）；③ 属 (b)「放宽规则吞进非券商」（媒体、证券部）。① 还是第四轮 FAIL 原列写法的回归。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：字段含帕米尔时，先剥开头的 joint_partners 与紧随的连接位/非汉字分隔符，再对剩余部分调 `_firm_at(…, title=False)`（同时适用媒体开头排除）；或在字段内按 `broker_in_filename` 同样的左边界逐位扫描、但允许名单外。`_generic_zq_at` 的名字不得含 joint_partners 与连接位。写法表补「帕米尔在前＋各连接位＋名单内/名单外/媒体/证券部」字段用例。
- **变异（自设 26 种，杀 25）**：存活 1 种——全名分支 `ok = True` 改为也查 `_cont_ok`（近等价：名单内全名失败后同位置的简称＋「证券」仍认；仅 full_names「中国国际金融股份有限公司」在标题里后接汉字时有差，无用例）。被杀的含：名单外标题也认、联合不用字段、字段含帕米尔不回退标题、名单外最少 1 字/上限 4 字、删 non_broker_name_words、generic 删交易所尾巴、字段删媒体排除、不剥转载前缀/开头非汉字、去 NFKC/去繁简、删 non_broker_names、交易所尾巴退回简称、标题裸简称一律放行、简称紧贴帕米尔不放行、全名也查左边界、左边界不放行帕米尔、字段帕米尔判定不归一、外资牌照字段判 C2、联合不要求帕米尔、简称后连接位不放行、删携手、丨不当分隔符、删转载自。
- **口径边界（不计入 FAIL 依据，建议 Doctor 定）**：外资境内牌照与帕米尔联名（`瑞银证券与帕米尔`→帕米尔研究/瑞银证券·C2，第五轮同、修前 UBS·C1）；字段名单外话题词（`数字证券与帕米尔`、`美国证券与帕米尔联合`→联合 C2，属「字段认名单外」的直接后果）；`rules/confidence_levels.md` 末节「国内券商关键词列表」22 名手写清单仍在（无代码消费，文档陈旧，第四、五轮已列）；规则 5 写「字段里同时有帕米尔时用字段认出的券商」，未写明只认字段开头。
- **已核过成立**：写法表 5/5（227 条）exit 0；`tests/test_grade_source_publisher.py` 36/36 exit 0；`tests/run_all.py` 30/30 exit 0；$TMPDIR 副本修前原码 100/227（另 KeyError brokers）、第三轮 82/227、第四轮 29/227（另派生一致性 42 处）、第五轮 16/227 不符，均 exit 1；修前原码 test_grade_source_publisher 24/36；前几轮 FAIL 写法抽测（东方证券股份有限公司与帕米尔、话题词标题、长江有色金属网/招商银行研究院/东方财富网、港证监会等四家、交易所、繁体/证劵/全角/英文前缀/括号/转载前缀、媒体只看开头）均按裁定；raw/ 2142 件按生产调用回放（head 按后缀读、PDF 空、first_page=read_first_page_text），现码对第五轮码 1 件变化（时富证券 PDF→Research，等级不变）、对修前原码 19 件（等级变 16：帕米尔联合 14、光大周报 2；补名 3），均可由 Q4、体例词与 R6 解释，与实施者第十一节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐字节相同；生产代码 grep 无另写券商名单；规则 5、项目 CLAUDE.md、专场文档第十一节与代码设计一致（缺口见上）。
- **来源**：2026-12-04 第六轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，复验后删除。

**追记（2026-12-04 · 第七轮修复 · 实施者自报，待独立复验）**:
- **裁定**：第六轮复验 FAIL 为同类第六次，停手回报；Doctor 批「按复验者建议修」。
- **修法**：`_publisher_field_hit` 剥前缀循环加一步：字段以 `joint_partners` 开头时剥掉帕米尔，再剥其后非汉字与一个连接位并继续循环，媒体开头排除放在剥完之后；`_generic_zq_at` 名单外名字含帕米尔不认；`rules/publisher_registry.json` `non_broker_name_words` 增「银行」（43 家登记名无一含银行，实读）。写法表补帕米尔在前字段用例 27 条。
- **自验（实跑）**：写法表 254 条 5/5 exit 0；36/36；run_all 30/30；$TMPDIR 副本修前原码 124/254、第三轮 106、第四轮 41、第五轮 20、第六轮 25 不符均 exit 1；变异 78 杀 76（首跑存活的「剥帕米尔后不剥分隔符」「名单外名字可含帕米尔」已补用例杀掉）；raw/ 2142 件回放（inputs 沿用第六轮同场）对第六轮码 0 件、对修前原码 19 件（等级变 16）；445 文件 SHA-256 清单回放前后相同。
- **仍存限制**：字段名单外话题词（「数字证券与帕米尔」→ 联合 C2）；字段「光模块与东方证券」整段取名；瑞银证券＋帕米尔判联合 C2（待 Doctor 定）；confidence_levels.md 末节 22 名手写清单陈旧；图谱存量约 260 处帕米尔联合 C1 未订正。逐项见专场文档第十二节。

**追记（2026-12-04 · 第七轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑 · `K.grade_source(f, False, f, "")`）**：「2026.10.01-帕米尔研究团队与国金证券：光模块.md」→ ('帕米尔研究/团队与国金证券','C2')；「…帕米尔研究院与国金证券…」→ 帕米尔研究/院与国金证券；「…帕米尔专家会与国金证券…」→ 帕米尔研究/专家会与国金证券；「…帕米尔研究团队与东方证券…」→ 帕米尔研究/团队与东方证券；连接位叠用「…帕米尔研究与和国金证券…」→ 帕米尔研究/和国金证券、「…帕米尔研究携手联合国金证券…」→ 帕米尔研究/联合国金证券、「…帕米尔研究及及时证券…」→ 帕米尔研究/及时证券。对照：同名 PDF「帕米尔研究团队与国金证券：光模块.pdf」、字段「帕米尔研究团队、国金证券」「帕米尔研究团队&国金证券」均 → 帕米尔研究/国金；第五轮码对「团队」「专家会」两例 → 帕米尔研究/国金，第六轮码 → 帕米尔研究/帕米尔研究团队与国金证券（第六轮已错、第六轮复验未列）。
- **根因**：`_publisher_field_hit` 第七轮只剥「joint_partners＋非汉字＋一个连接位」这一种紧贴形态；剥完后若开头还是汉字（团队、院、专家会，或第二个连接位），`_firm_at(s, 0)` 在第 0 位认不出名单券商，就落到 `_generic_zq_at` 的 `[汉字]{2,}?证券`，把「团队与」「和」「联合」连同其后的名单内全名一起取成机构名；`grade_source` 字段含帕米尔时优先用字段结果（`_pf_hit[1]`），标题路径认出的「国金」被盖掉。中间夹非汉字（、&）时名单外正则断开、回落标题路径，所以那几种写法反而对。
- **是否同类**：是，同一类问题第七次——(a) 字段路径与标题/PDF 路径对同一家名单内券商给出不同写法；(b) 名单外正则吞进非机构名的字。第六轮 FAIL ②（帕米尔研究与国金证券联合 → 帕米尔研究/帕米尔研究与国金证券）的同根残余：第七轮按例修了紧贴形态，没有改「名单外正则从第 0 位取到第一个『证券』」这个吞字机制。
- **影响面**：只影响机构名写法，等级不变（C2）；现 raw/ 2142 件 0 命中（字段含帕米尔的 410 件，字段为「帕米尔研究」409、「帕米尔研究一周总结」1）。新入库稿以「帕米尔研究团队/专家会＋与＋券商」署名时机构名错。
- **建议修法**（供实施方/Doctor 定，不在复验者权限内）：不要再按写法逐个剥；在 `_generic_zq_at` 里，名单外名字内含连接位、或名字内非开头位置能认出登记全名时，不按名单外取名（改用该登记券商，或返回 None 让标题路径接手）；字段与标题同时认出券商时，以名单内结果为准。补「帕米尔＋汉字词＋连接位＋名单内/名单外」「连接位叠用」「连接位后接空格（帕米尔研究与 东方证券）」用例——最后一种现码对，但变异「剥完帕米尔与连接位后直接 break 不再循环」不被现有用例杀掉。
- **预防门禁**：写法表对每条「帕米尔＋券商」字段用例，同时断言同名 PDF（名单内）给出同一写法。
- **口径边界，不计入 FAIL 依据**：① 第七轮新增行为：「帕米尔研究与长江」「…与平安」「…与开源」「…与西部」「帕米尔研究 华西 医院专家」字段 → 帕米尔研究/长江证券 等·C2（第六轮码 C1，同名 PDF C1），属字段裸简称规则（字段里简称接结尾/分隔符即认，R40）与「字段含帕米尔用字段结果」两条裁定叠加；② 「帕米尔研究与高盛高华证券」「…与瑞银证券」MD → 联合 C2、PDF → Goldman Sachs/UBS·C1（实施者已列待 Doctor 定）；③ 字段名单外媒体未登记的（「帕米尔研究与每日经济新闻证券频道」→ 联合 C2）属媒体名单覆盖面；④ 「帕米尔研究联合证券」→ C1（历史券商「联合证券」被当连接位剥掉，现已并入华泰，不影响）；⑤ 字段「天弘基金与国金证券」（帕米尔不在开头）整段取名，修前原码起各版相同，实施者第十二节已列。
- **已核过成立**：写法表 254 条 5/5、`tests/test_grade_source_publisher.py` 36/36、`tests/run_all.py` 30/30，均 exit 0；$TMPDIR 副本（各配自带名单）修前原码 124/254、第三轮 106、第四轮 41、第五轮 20、第六轮 25 条不符，均 exit 1；第六轮 FAIL 三类写法（帕米尔＋非汉字分隔符/连接位＋名单外、帕米尔＋汉字连接位＋名单内、帕米尔＋媒体/银行/证券部）及繁体、括号、转载前缀、Pamir 英文前缀、帕米尔叠写、空字段全部按裁定；自造对抗输入 102 条；前六轮 FAIL 中未入写法表的 32 条写法实跑，第五轮、第六轮、现码结果相同；自设变异 24 种杀 22（存活：`_generic_zq_at` 去掉媒体排除——字段开头已挡，近等价；剥帕米尔后直接 break——见上，测试缺口）；raw/ 2142 件（md 2010、pdf 124、docx 8、xlsx 0）按生产调用回放（head 按后缀读、PDF 空串、first_page=read_first_page_text，PDF 首页 124/124 非空），对第六轮码 0 件变化，对修前原码 19 件（等级变 16：帕米尔联合 Q4 14 件、光大周报 2 件；补名 3 件），与实施者第十二节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐行相同；`rules/confidence_levels.md` 第 5 条、项目 `CLAUDE.md` 信源级别行、专场文档第十二节与代码一致（登记名单 43 家无一含「银行」实读核过）；生产代码 grep 无另写的券商名单（kg_ingest.py 内「国金」「华泰证券」只在注释）。8 件 docx 缺 python-docx，head 按空串，三版同样处理。
- **当前状态**：🔄 FAIL·已修待再修。

**追记（2026-12-04 · 第八轮修复 · 实施者自报，待独立复验）**:
- **裁定**：第七轮复验 FAIL 为同类第七次，停手问 Doctor；选择窗三问均按推荐：登记名单优先；字段裸简称接结尾认（「帕米尔研究与长江」→ 联合 C2）；外资境内牌照＋帕米尔按外资 C1。
- **修法**：`_firm_at` 拆出 `_registered_at`（撞名兜底、交易所尾巴否掉返回 False，不退回名单外）；`_publisher_field_hit` 剥完前缀后逐位置找登记券商（左边是开头、非汉字或连接位，登记全名不看左边，媒体位置跳过），找不到才在开头试名单外；`_generic_zq_at` 增 `_has_separating_connector`；`grade_source` 字段认出外资境内牌照时不按联合判；registry `zhengquan_non_broker_tails` 增「部」「事务」（变异时实跑发现「宁德时代证券部」→ C2，同属 (b) 类，按事实性修）。写法表补 30 条。
- **自验（实跑）**：写法表 284 条 5/5；36/36；run_all 30/30；$TMPDIR 副本修前原码 146/284、第三轮 126、第四轮 53、第五轮 33、第六轮 46、第七轮 17 不符均 exit 1；变异 93 杀 88，存活 5 种等价（兜底中金岭南/方正科技；扫描不跳媒体——无媒体名以登记名开头，实跑；交易所尾巴/撞名否掉后退回名单外——名单外自排尾巴，撞名退回只在「登记简称＋连接位＋撞名名＋证券」下有区别）；raw/ 2142 件重新生成输入（与第六轮逐字节相同）回放对第七轮、第六轮码 0 件，对修前原码 19 件（等级变 16）；445 文件 SHA-256 清单回放前后相同。
- **仍存限制**：名单外券商须在字段开头（「帕米尔研究团队与东方证券」→ C1）；字段名单外话题词（「数字证券与帕米尔」→ 联合 C2）；「国金证券部」不认；「帕米尔研究联合证券」→ C1；未登记媒体「每日经济新闻证券频道」仍认成券商；confidence_levels.md 末节 22 名清单陈旧；图谱存量约 260 处帕米尔联合 C1 未订正。逐项见专场文档第十三节。

**追记（2026-12-04 · 第八轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑 · `K.grade_source(f, False, f, "")`；格式 现码 / 第七轮码 / 修前原码）**：
  - ① 名单外正则吞连接位＋媒体名开头的「证券」（(b) 类，第七轮起即有）：「2026.10.01-帕米尔研究团队与证券时报：光模块.md」→ ('帕米尔研究/团队与证券','C2') / 同 / ('帕米尔研究','C1')；「2026.10.01-华泰与证券时报：专家访谈.md」→ ('华泰与证券','C2') / 同 / ('专家纪要','C1')；「长江与证券日报」→ 长江与证券、「嘉宾与证券市场周刊」→ 嘉宾与证券、「国金和证券时报」→ 国金和证券、「国元及证券时报」→ 国元及证券，均 C2。
  - ② 第八轮新增尾巴「部」「事务」按前缀匹配，登记全名也被否掉（第八轮引入的回归）：「2026.10.01-帕米尔研究：华泰证券部门首席专家会.md」→ ('帕米尔研究','C1') / ('帕米尔研究/华泰','C2') / ('帕米尔研究/华泰','C2')；PDF「帕米尔研究：中信证券部门首席交流.pdf」「帕米尔研究：中信证券事务交流.pdf」「帕米尔研究：华泰证券部分观点.pdf」同（C2→C1）；「2026.10.01-华泰证券部署：专家访谈.md」→ ('专家纪要','C1')（第七轮 华泰证券·C2）；「华泰证券部分观点更新：光模块.pdf」机构名 华泰→Research。违反 Doctor 裁定「登记全名任意位置都认，只排除交易所类尾巴」；规则 5 与专场文档第十三节只写「XX证券部」「XX证券事务部」不认，未写部门、部分、部署也被否。
  - ③ 外资境内牌照繁体写法（(a) 类，第七轮起即有）：「2026.10.01-瑞銀證券：专家访谈.md」→ ('瑞银证券','C2')，「2026.10.01-瑞银证券：专家访谈.md」→ ('UBS','C1')；「美銀證券」→ 美银证券·C2，「美银证券」→ BofA·C1；帕米尔联名「帕米尔研究与瑞銀證券」→ ('帕米尔研究','C1')，简体 → ('UBS','C1')。违反 Q2（繁体按同名认）与外资先于国内券商。
  - ④ 上市公司证券部门写法只挡了两种（(b) 类残余）：「2026.10.01-宁德时代证券投资部：专家访谈.md」「…证券与投资者关系部…」「…证券管理部…」「…证券办…」「…证券投资者关系…」→ ('宁德时代证券','C2')；「帕米尔研究与宁德时代证券投资部」→ 联合 C2。
- **根因**：① `_has_separating_connector` 为放行「万和证券」把「连接位后直接是证券」一律当名字的一部分，`_generic_zq_at` 的媒体排除只看名字开头，媒体名（证券时报、证券日报…）从名字中间开始时不查；② `zhengquan_non_broker_tails` 是名单外与登记全名共用的一张前缀表，「部」「事务」单字/双字前缀会命中部门、部分、部署、事务交流等普通词，而 `_registered_at` 被尾巴否掉即返回 False 不再认；③ `grade_source` 非帕米尔分支的外资排除用原字段 `publisher`（`any(k in publisher …)`），外资分支用原文件名 `fname_for_match`，而券商识别用 `normalize_broker_text` 后的写法，繁体外资名在识别侧变成简体、在排除侧认不出；④ 部门写法逐个列举，未按「XX证券＋…部/办/投资者关系」覆盖。
- **影响面**：①③④ 第七轮码已有，② 为第八轮新引入；现 raw/ 2142 件四类均 0 命中（对第七轮码 0 件变化），图谱存量不受影响。新入库稿：帕米尔＋连接位＋证券类媒体被抬成联合 C2；标题里登记全名后接部门/部分/部署/事务的帕米尔稿被压成 C1；繁体外资牌照署名被判国内 C2；上市公司证券投资部等署名被判券商 C2。
- **是否同一类问题**：是，第八次。③ 属 (a)「同一机构不同写法给出不同等级」；①④ 属 (b)「放宽规则吞进非券商/多余字」；② 属 (b) 的镜像——新加的排除规则没有配正例集，吞掉了合格券商名（与首轮 FAIL「中金公司→C1」同族）。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：「部」「事务」只用于名单外名字，或改成整词（证券部、证券事务部、证券投资部、证券与投资者关系部、证券办…）且不作用于登记全名；名单外名字内任一位置以 `media_names` 开头即不认，且「连接位＋证券」只在连接位前恰为一个汉字时放行（万和、大和）；外资判定统一用 `normalize_broker_text` 后的字段与文件名；写法表补上述四类及「部门/部分/部署」正例。
- **口径边界，不计入 FAIL 依据**：① 登记优先使字段里后出现的登记券商盖过开头的名单外券商——「东方证券与国金证券」→ 国金证券、「东方证券研究所（国金证券转载）」→ 国金证券（转载方），等级不变（第七轮均 东方证券），属「登记名单优先」裁定的直接后果；② 字段里连接位作左边界在词内也成立——「联合太平洋」→ 太平洋证券·C2、「帕米尔研究与联合太平洋」→ 联合 C2、「参与西部」→ 西部证券·C2（第七轮均 C1），另「某咨询公司与长江」「Wind与华泰」「长江商学院与中信」「新浪财经与招商」「中国证券业协会与华泰」「东方财富网与华泰」第七轮 C1 现 C2，按裁定撞名靠 `non_broker_names` 挡；③ 字段里汉字连接位后的裸简称 MD 认、同名 PDF 不认——「帕米尔研究团队与国泰海通/西部/中金」MD 联合 C2、PDF C1（与已接受的「帕米尔研究与长江」同类；登记全名 MD/PDF 对拍 5220 组 0 差异）；④ 「摩根士丹利华鑫证券」与帕米尔 → 帕米尔研究/华鑫证券·C2（登记全名「华鑫证券」在外资合资名内被认，外资判定只看认出的名字；PDF 同；非帕米尔 MD 因原字段含「摩根」跳过字段识别），「瑞信方正证券」→ 方正证券，是否按外资牌照判请 Doctor 定；⑤ 「华泰与招商银行」→ C1 而「华泰、招商银行」→ 华泰证券·C2（第七轮相同）；⑥ `rules/confidence_levels.md` 第 103 行起「国内券商关键词列表」手写清单仍在（无代码消费）。
- **变异（自设 22 种，杀 18）**：存活 4 种——字段扫描左边界去掉「非汉字」（非等价：「帕米尔研究团队 西部」这类空格后接非 title_short 简称无用例）；外资判定改用原字段（非等价：「帕米尔研究与东方证券（瑞银转载）」现码 帕米尔研究/东方证券·C2、变异 UBS·C1，无用例）；扫描不跳媒体、外资判定用标题写法（现名单下等价）。被杀的含：左边界去连接位、全名也看左边界、去 hit is False 早退、分隔阈值改 3、去 j==0、generic 不查连接位、去外资联名规则、registry 删「部」/「事务」/「携手」、扫描只看第 0 位、名单外优先于登记、联合只用标题、generic 允许含帕米尔、剥帕米尔后不剥连接位、全名不查交易所尾巴、扫描取最后一个命中。
- **已核过成立**：写法表 284 条 5/5、`tests/test_grade_source_publisher.py` 36/36、`tests/run_all.py` 30/30，均 exit 0；$TMPDIR 副本（各配自带名单）写法表修前原码 146/284、第三轮 126、第四轮 53、第五轮 33、第六轮 46、第七轮 17 不符均 exit 1（publisher 测试 24/33/35/36/36/36），与实施者自报一致；第七轮 FAIL 全部写法（团队/院/专家会/连接位叠用＋国金证券、团队与东方证券、及时证券）与前六轮 FAIL 写法 101 条按裁定；名单内全名（机构名、简称＋证券、股份有限公司、研究所、full_names）× 15 种连接写法 × 帕米尔前后 5220 组 MD 与同名 PDF 0 差异（第七轮码 342 组）；自造对抗输入 297 条；raw/ 2142 件（md 2010、pdf 124、docx 8、xlsx 0；PDF 首页 124/124 非空；docx 缺 python-docx，head 按空串）按生产调用回放，对第七轮码、第六轮码 0 件变化，对修前原码 19 件（等级变 16：帕米尔联合 Q4 14、光大周报 2；补名 3），与实施者第十三节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐字节相同；生产代码 grep 无另写的券商名单（kg_ingest.py 内券商名只在 docstring）；规则 5、项目 CLAUDE.md 信源级别行、专场文档第十三节与代码设计一致，缺口为上述 ② 的适用范围未写明。
- **来源**：2026-12-04 第八轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，复验后删除。
- **当前状态**：🔄 FAIL·已修待再修。

**追记（2026-12-04 · 第九轮修复 · 实施者自报，待独立复验）**:
- **裁定**：第八轮复验 FAIL 为同类第八次，停手问 Doctor；选择窗两问均按推荐：收窄名单外；合资牌照（摩根士丹利华鑫、瑞信方正）按认出的国内登记名 C2。
- **修法**：`_generic_zq_at` 增 `_generic_rest_ok`（「XX证券」后剥 company_tails，再须是结尾、非汉字分隔符、团队后缀、「联合」或连接位＋帕米尔）；MD 字段分支外资判定改看认出的机构名（与联合路径同一判断），文件名外资中文名改用统一写法匹配；registry 新键 `company_tails`（加载校验），撤第八轮的「部」「事务」尾巴（实错②的根因）。写法表补 26 条。
- **自验（实跑）**：写法表 310 条 5/5；36/36；run_all 30/30；$TMPDIR 副本修前原码 159/310、第三轮 139、第四轮 64、第五轮 46、第六轮 62、第七轮 32、第八轮 16 不符均 exit 1；变异 102 杀 90，存活 12 种均为冗余保护（名单外交易所类尾巴各条目已被 _generic_rest_ok 覆盖；撞名兜底挡/退回名单外；扫描不跳媒体；兜底中金岭南/方正科技）；raw/ 2142 件重新生成输入（与第六轮逐字节相同）回放对第八、七、六轮码 0 件，对修前原码 19 件（等级变 16）；445 文件 SHA-256 清单回放前后相同。
- **仍存限制**：「东方证券首席分析师」不认；「宁德时代证券（投资部）」分隔符后不查仍认；登记券商优先盖过开头名单外（「东方证券研究所（国金证券转载）」→ 国金证券）；字段汉字连接位后裸简称 MD 认、PDF 不认；confidence_levels.md 末节手写清单陈旧；图谱存量约 260 处帕米尔联合 C1 未订正。逐项见专场文档第十四节。

**追记（2026-12-04 · 第九轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑 · `K.grade_source(f, False, f, "")`；格式 现码 / 第八轮码 / 修前原码）**：
  - ① 外资繁体（Q2 与「外资先于国内券商」，第八轮 FAIL ③ 同根，第九轮只修了「瑞銀」「美銀」）：「2026.10.01-巴克萊證券：光模块.md」→ ('巴克萊证券','C2') / 同 / ('Research','C2')，简体「巴克莱证券」→ ('Barclays','C1')；「巴克萊：光模块.pdf」「巴克萊證券：光模块.pdf」→ ('Research','C2')，简体 → ('Barclays','C1')；「2026.10.01-帕米尔研究与巴克萊證券：光模块.md」→ ('帕米尔研究/巴克萊证券','C2')，简体 → ('Barclays','C1')。
  - ② 连接位「携手」繁体（第九轮引入的回归）：「2026.10.01-东方证券攜手帕米尔：光模块.md」→ ('帕米尔研究','C1') / ('帕米尔研究/东方证券','C2') / ('东方证券','C2')，简体「携手」→ ('帕米尔研究/东方证券','C2')；同根旧有：「2026.10.01-帕米尔研究攜手东方证券：光模块.md」→ 帕米尔研究/攜手东方证券（连接位吞进机构名，第七轮 FAIL 同形），「帕米尔研究攜手国金：光模块.pdf」与同名 MD → ('帕米尔研究','C1')，简体 → 帕米尔研究/国金·C2（修前原码 C2）。
  - ③ 排除词繁体：「2026.10.01-第一財經證券：专家访谈.md」→ ('第一财經证券','C2')，简体 → ('专家纪要','C1')；「…帕米尔研究与第一財經證券…」→ 联合 C2，简体 → C1；「2026.10.01-中國人民大學證券研究所：专家访谈.md」→ ('中国人民大學证券','C2')、「某某學院證券研究」→ C2，简体均 → C1（第八轮码相同）。
- **根因**：`char_variants` 是手挑的繁简表，只按券商名用字补，未覆盖名单里其他会参与匹配或排除的字：`foreign_bank_cn`「巴克莱」（萊）、`joint_connectors`「携手」（攜）、`media_names`「第一财经」（經）「和讯证券」（訊）「证券市场周刊」（場、週）、`non_broker_name_words`「大学」「学院」（學）、`zhengquan_non_broker_tails`「博物馆」（館）。第九轮把外资判定改走统一写法，但统一写法本身不全；收窄名单外后，「攜手帕米尔」不再是「连接位＋帕米尔」，名单外券商由联合 C2 落成 C1。
- **影响面**：新入库稿以繁体写巴克莱、携手、第一财经、大学/学院时定级与简体不同；现 raw/ 2142 件文件名含上述繁体字 0 件，图谱存量不受影响。
- **是否同一类问题**：是，第九次，属 (a)「同一名字不同写法给出不同等级/写法」；与第八轮 FAIL ③ 同根（统一写法覆盖面），② 另属第九轮收窄引入的回归。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：不再按例补字——加载时校验：registry 里所有参与匹配的名单（brokers 各名字、foreign_bank_cn、media_names、joint_connectors、joint_partners、non_broker_names、non_broker_name_words、zhengquan_non_broker_tails、company_tails、broker_team_suffixes）逐字检查，凡有繁体异形的字都须在 `char_variants` 里（测试侧维护一张「名单用字→繁体」对照，缺即 fail）；写法表补上述繁体正反例。
- **测试缺口（变异存活，非实错）**：`_generic_rest_ok` 的「连接位后须是帕米尔」改成「连接位后接什么都行」存活——会让第八轮 FAIL ④「宁德时代证券与投资者关系部」重新 → C2、「东方证券与国元证券」→ C2，写法表没有「证券与投资者关系部」这条第八轮 FAIL 原写法；`_generic_rest_ok` 去掉「直接接帕米尔」存活——「国元证券帕米尔研究」「国元证券有限公司帕米尔」会由联合 C2 退为 C1，无用例；另「公司尾巴可叠剥」存活（只差「东方证券公司股份有限公司」这类叠写，无关紧要）；`_generic_zq_at` 去媒体开头、登记全名改查 `_cont_ok` 为近等价。
- **口径边界，不计入 FAIL 依据**：① 外资判定改看认出的机构名后，字段以外资牌照开头、后面出现登记券商的，按登记优先认国内——「2026.10.01-瑞银证券研究所（国金证券转载）：光模块.md」「…瑞银证券与国金证券…」→ ('国金证券','C2')，第八轮码与同名 PDF → ('UBS','C1')；专场文档第十四节「登记券商优先……等级不变」对这类不成立，是否按外资判请 Doctor 定；② 两家名单外券商用汉字连接位并列（「东方证券与国元证券」「东方证券和国元证券联合」）→ C1（第八轮 C2），用「、」「&」→ 东方证券·C2，登记名的 `_cont_ok` 放行「连接位＋另一家券商」而名单外不放行，属收窄裁定的字面结果；③ 收窄的其他直接后果：「东方证券银行/有色/地产/非银/通讯」「国元证券研」「国元证券首席与帕米尔联合」「帕米尔研究与国元证券首席」→ C1（第八轮 C2），与已接受的「首席分析师」同类；④ 「联合」「研究」按前缀放行：「某某证券联合会」「中国证券研究会」「中国证券研究所」→ C2（「中国证券业联合会」因「业」被挡 → C1），属已接受的字段名单外话题词；⑤ `rules/confidence_levels.md` 末节 22 名手写清单仍在（无代码消费，前几轮已列）。
- **已核过成立**：写法表 310 条 5/5、`tests/test_grade_source_publisher.py` 36/36、`tests/run_all.py` 30/30，均 exit 0；$TMPDIR 副本（各配自带名单）修前原码 159/310、第三轮 139、第四轮 64、第五轮 46、第六轮 62、第七轮 32、第八轮 16 不符，均 exit 1（publisher 测试 24/33/35/36/36/36/36），与实施者自报一致；前八轮 FAIL 写法 120 余条按裁定（第八轮四处实错：「华泰与证券时报」等 → C1、「华泰证券部门/部分/部署」「中信证券事务交流」→ 回到 C2、「瑞銀證券」「美銀證券」→ UBS/BofA·C1、「宁德时代证券投资部/管理部/办/投资者关系/与投资者关系部」→ C1）；撤「部」「事务」后第八轮已挡的写法未回来（「宁德时代证券部」「某某公司证券部」「帕米尔研究证券部」「帕米尔与招商银行证券部」均 C1）；合资牌照「摩根士丹利华鑫证券」（含繁体）MD/PDF/帕米尔联名 → 华鑫证券·C2、「瑞信方正证券」→ 方正证券·C2，按裁定；名单内全名（机构名、简称＋证券、full_names）× 13 种连接写法（含「與」「攜手」「聯合」）× 3 种帕米尔写法 × 前后 3588 组 MD 与同名 PDF 0 差异；自造对抗输入约 300 条；raw/ 2142 件（md 2010、pdf 124、docx 8、xlsx 0；PDF 首页 124/124 非空；docx 缺 python-docx，head 按空串）按生产调用回放，对第八、七、六轮码 0 件变化，对修前原码 19 件（等级变 16：帕米尔联合 Q4 14、光大周报 2；补名 3），与实施者第十四节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐字节相同；生产代码 grep 无另写的券商名单；规则 5、项目 CLAUDE.md 信源级别行、专场文档第十四节与代码设计一致（缺口见口径边界 ①）。
- **来源**：2026-12-04 第九轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，复验后删除。
- **当前状态**：🔄 FAIL·已修待再修。

**追记（2026-12-04 · 第十轮修复 · 实施者自报，待独立复验）**:
- **裁定**：第九轮复验 FAIL 为同类第九次，停手问 Doctor；选择窗两问均按推荐：用工具生成繁简表＋逐字覆盖测试（不引入运行时依赖）；字段以外资牌照开头按外资 C1。
- **修法**：pip 装 OpenCC 两次失败（镜像 SSL 被沙箱代理拦，`SSLCertVerificationError`），Swift 工具链与 SDK 不符，改用 macOS 自带 ICU「Hant-Hans」（`tests/_icu_transform.py`，ctypes 调 CoreFoundation `CFStringTransform`；首版 CFRange 按指针传致段错误，改按值传结构体）。新测试 `test_char_variants_cover_all_registry_words`：U+4E00–U+9FFF 逐字转简体，凡转出名单用字的须在 char_variants 里，读不到 CoreFoundation 报错不跳过；registry char_variants 增 27 个 ICU 映射。`_publisher_field_hit`：字段开头「…证券」名含外资中文名、且第 1 位起不含登记国内全名的直接返回该名，由外资判定接手。写法表补 13 条（含复验列出的两处测试缺口）。
- **自验（实跑）**：写法表 323 条 6/6；36/36；run_all 30/30；$TMPDIR 副本修前原码 166/323、第三轮 147、第四轮 75、第五轮 56、第六轮 71、第七轮 41、第八轮 25、第九轮 11 不符均 exit 1；变异 110 杀 97（存活：第九轮所列 12 种冗余保护＋「合资查登记名从第 0 位起」等价）；raw/ 2142 件重新生成输入（与第六轮逐字节相同）回放对第九至第六轮码 0 件，对修前原码 19 件（等级变 16）；445 文件 SHA-256 清单回放前后相同。
- **仍存限制**：繁简只覆盖名单用字，标题关键词「專家」「紀要」不统一（「專家紀要：光模块.pdf」→ Research·C2，不在券商识别范围）；ICU 未给的异体仍靠手工；「瑞银与国金证券」→ 国金证券；第十四节收窄后果不变；confidence_levels.md 末节手写清单陈旧；图谱存量约 260 处帕米尔联合 C1 未订正。逐项见专场文档第十五节。

**追记（2026-12-04 · 第十轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑 · `K.grade_source(f, False, f, "")`；格式 现码 / 第九轮码 / 修前原码）**：
  - ① 「摩根士丹利」外资牌照不按外资（违反第十轮裁定「字段以外资牌照开头按外资 C1」与规则 2「MS → C1」）：「2026.10.01-摩根士丹利证券与国金证券：光模块.md」→ ('国金','C2') / ('国金证券','C2') / ('国金','C2')；对照「…瑞银证券与国金证券…」→ ('UBS','C1')、「…摩根大通证券与国金证券…」→ ('JPMorgan','C1')、「…小摩证券与国金证券…」→ ('JPMorgan','C1')；「2026.10.01-摩根士丹利证券（中国）：光模块.md」「2026.10.01-摩根士丹利：光模块.md」「摩根士丹利：光模块.pdf」→ ('Research','C2')（三版同），「2026.10.01-大摩：光模块.md」→ ('Morgan Stanley','C1')；「…帕米尔研究与摩根士丹利证券…」→ ('帕米尔研究','C1')（等级同，机构名非外资）。
  - ② 全角英文外资缩写（Q2「全角按同名认」）：「ＵＢＳ：光模块.pdf」「2026.10.01-ＵＢＳ：光模块.md」「ＧＳ：光模块.pdf」「2026.10.01-ＭＳ：光模块.md」「2026.10.01-ＪＰＭ：光模块.md」「2026.10.01-Ｃｉｔｉ：光模块.md」「2026.10.01-ＢｏｆＡ：光模块.md」「ＮＯＭＵＲＡ：光模块.pdf」「2026.10.01-ＢＡＲＣＬＡＹＳ：光模块.md」「2026.10.01-Ｍｏｒｇａｎ Ｓｔａｎｌｅｙ：光模块.md」→ ('Research','C2')（三版同），半角写法 → 对应外资·C1。
- **根因**：① `grade_source` 的外资分支在代码里另写了一份中文外资名（高盛、大摩、小摩、摩根大通、瑞银、花旗、美银、野村、巴克莱），与 registry `foreign_bank_cn`（含裸「摩根」）不是同一张表：字段路径与第十轮 `_publisher_field_hit` 按 `foreign_bank_cn` 判「这是外资」并让出国内 C2，定级分支却没有「摩根士丹利/摩根」对应项，于是落到标题券商（国金）或默认 Research·C2——即「另一份手写名单」，属 (a) 类两条路径认的名单不同。② 英文缩写用原文件名 `filename.upper()` 匹配，`normalize_broker_text` 只用于中文，全角拉丁字母未经 NFKC。
- **影响面**：新入库稿以「摩根士丹利（证券）」或全角英文缩写署名的外资稿被判 C2（或被并列的国内券商名盖过）；现 raw/ 2142 件文件名含全角拉丁字母 0 件、含「摩根」14 件均为摩根大通或自媒体（C3），图谱存量不受影响。
- **是否同一类问题**：是，第十次，(a) 类（不同路径/写法给同一机构不同等级）；两处均修前原码即有，非第十轮引入；第十轮把「外资在前按外资」落到字段路径，但外资定级本身仍是第二张手写表。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：外资中文名与英文缩写并入 registry 一张表（机构名 → 中文名/英文缩写列表），字段判定与定级分支共用；英文缩写匹配前先 NFKC；「摩根」单独出现是 JPMorgan 还是 Morgan Stanley 请 Doctor 定；写法表补「摩根士丹利（证券）」「全角缩写」正反例，并加「`foreign_bank_cn` 每个名字在定级分支都有去处」的派生一致性测试。
- **测试缺口（变异存活，非实错）**：`_pf_hit` 的帕米尔判定改用原字段（不统一写法）存活——「2026.10.01-華福證券與帕米爾聯合：光模块.md」（名单外＋繁体帕米尔）会由 帕米尔研究/华福证券·C2 退为 C1，写法表无此用例；第十轮外资判定改看整段字段（`k in s`）存活——「帕米尔研究与国金证券与瑞银」这类写法机构名会由「国金」变「国金证券」，无用例；「合资查登记名从第 0 位起」存活为等价（与实施者自报一致）。
- **繁简覆盖测试核验（实跑）**：从 registry 删「萊/攜/經/學/證/華/銀」任一条，`test_char_variants_cover_all_registry_words` 均报缺 1 条 FAIL；字符集覆盖 registry 中所有与统一写法后文本比对的名单（brokers 各名、foreign_bank_cn、media_names、joint_connectors、joint_partners、non_broker_names、non_broker_name_words、zhengquan_non_broker_tails、company_tails、broker_team_suffixes、field_strip_prefixes、body_domestic_pattern）；未纳入的 `report_genre_words`、`clue_publishers` 在代码里按原文件名比对、不经统一写法（属 Q2 范围外），代码另写的外资名用字（含「大通」）现均无繁体异形；ICU「Hant-Hans」抽样 70 余字（華泰證券、國金、攜手、第一財經、博物館、週、乾隆→干隆、摔跤→摔交等）结果与常规繁简对照一致，按字转换不看词语，跤→交、乾→干类映射对券商识别无害。
- **口径边界，不计入 FAIL 依据**：① 外资名后无「证券」不按外资在前——「瑞银与国金证券」「瑞银研究与国金证券」「高盛与国金证券」→ 国金证券·C2（修前原码 UBS/Goldman Sachs·C1；实施者已列「瑞银与国金证券」）；② 字段以国内券商开头、外资在后——「国金证券与瑞银证券」「国金证券、瑞银证券」→ 国金证券·C2，「瑞银证券、国金证券」→ UBS·C1，按「开头」字面；③ 规则 2 写「HSBC 等 → C1」，代码无 HSBC/汇丰，「HSBC：光模块.pdf」「汇丰：光模块.md」→ Research·C2、「汇丰前海证券」→ 名单外 C2（第五轮复验按名单外券商接受），文档与代码不符，请 Doctor 定；④ 「帕米尔研究与瑞银证券与国金证券」MD/PDF 均 → 帕米尔研究/国金·C2（外资夹在帕米尔与国内券商之间，三版同）；⑤ 标题关键词「專家」「紀要」不统一（实施者已列，Q2 范围外）；⑥ `rules/confidence_levels.md` 末节 22 名手写清单仍在（无代码消费，前几轮已列）。
- **已核过成立**：写法表 323 条 6/6、`tests/test_grade_source_publisher.py` 36/36、`tests/run_all.py` 30/30，均 exit 0；$TMPDIR 副本（各配自带名单与 `_icu_transform.py`）修前原码 166/323、第三轮 147、第四轮 75、第五轮 56、第六轮 71、第七轮 41、第八轮 25、第九轮 11 不符，均 exit 1（publisher 测试 24/33/35/36/36/36/36/36），与实施者自报一致；第九轮三类实错（巴克萊證券、攜手、第一財經/大學/學院）与第十轮外资在前（瑞银证券与国金证券、瑞銀證券研究所（國金證券轉載）、高盛高华/野村东方国际/巴克萊證券＋国金证券、合资摩根士丹利华鑫/瑞信方正按国内）均按裁定；前九轮 FAIL 写法与繁体全名、繁体团队后缀、繁体撞名兜底、繁体媒体与交易所等共 222 条自造对抗输入实跑；自设变异 33 种杀 30（存活见上）；raw/ 2142 件（md 2010、pdf 124、docx 8、xlsx 0；PDF 首页 124/124 非空；docx 缺 python-docx，head 按空串）按生产调用回放（输入重新生成），对第九、八轮码 0 件变化，对修前原码 19 件（等级变 16：帕米尔联合 Q4 14、光大周报 2；补名 3），与实施者第十五节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐字节相同；生产代码无另写的国内券商名单（kg_ingest.py 内国内券商名只在注释），外资中文名有另写一份（见根因 ①）；规则 5、项目 CLAUDE.md 信源级别行、专场文档第十五节与代码一致（规则 2 的 HSBC 见口径边界 ③）。
- **来源**：2026-12-04 第十轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，复验后删除。
- **当前状态**：🔄 FAIL·已修待再修。

**追记（2026-12-04 · 第十一轮修复 · 实施者自报，待独立复验）**:
- **裁定**：第十轮复验 FAIL 为同类第十次（两处修前原码即有），停手问 Doctor；选择窗三问均按推荐：外资名单并一张表＋派生一致性测试；裸「摩根」不当外资；增 HSBC，汇丰前海证券按合资国内。
- **修法**：registry `foreign_bank_cn` 删，新表 `foreign_banks`（cn/abbr/phrase/regex，原定级分支规则原样迁入，增 HSBC/汇丰、摩根士丹利、摩根斯坦利，去裸摩根），登记 汇丰前海，char_variants 增 匯彙豐（覆盖测试实跑查出）；`kg_ingest.py` 加载校验外资表形状、拒旧键、签名机构须在外资表，新 `_foreign_bank_in`（合资牌照判定内置）替换字段外资在前、字段分支、帕米尔联合、正文落款与定级分支八段写死判断，删 `_abbr`。测试：新增外资四路一致性测试（含 ICU 繁体与全角）、写法表补 18 条、加载失败用例补 7 种。
- **自验（实跑）**：写法表 341 条 7/7；36/36；run_all 30/30；$TMPDIR 副本修前原码 180/341、第三轮 161、第四轮 88、第五轮 66、第六轮 83、第七轮 52、第八轮 36、第九轮 22、第十轮 11 不符均 exit 1；变异 124 杀 110（存活：12 种冗余保护；「正文外资判定去掉」等价；「只看第一处中文名」仅「汇丰前海证券…汇丰…」类写法有区别，列口径边界）；raw/ 2142 件重新生成输入（与第六轮逐字节相同）回放对第十至第六轮码 0 件，对修前原码 19 件（等级变 16）；445 文件 SHA-256 清单回放前后相同。
- **仍存限制与口径边界**：「汇丰前海证券：汇丰全球观点」→ HSBC（待定）；「瑞银与国金证券」→ 国金证券；「国金证券、瑞银证券」→ 国金；繁体标题关键词与第九轮收窄后果不变；confidence_levels.md 末节手写清单陈旧；图谱存量约 260 处帕米尔联合 C1 未订正。逐项见专场文档第十六节。

**追记（2026-12-04 · 第十一轮独立复验 FAIL 确认的新实错，未修）**:
- **触发/硬证据（实跑 · `K.grade_source(f, False, f, "", first_page)`；格式 现码 / 第十轮码 / 修前原码）**：
  - ① 合资判定吞字（(b) 类，第十一轮引入到标题/PDF 路径；MD 字段自第十轮即有）：「瑞银上调华泰证券目标价.pdf」「20260601-瑞银上调华泰证券目标价.pdf」→ ('华泰','C2') / ('UBS','C1') / ('UBS','C1')；「高盛首予中信证券买入评级.pdf」→ ('中信证券','C2') / Goldman Sachs·C1 / 同；「花旗认为中信证券估值偏低.pdf」→ 中信证券·C2 / Citi·C1；「野村点评招商证券年报.pdf」→ 招商证券·C2 / Nomura·C1；「摩根大通看好国泰海通证券.pdf」→ 国泰海通证券·C2 / JPMorgan·C1；「高盛首予中信证券买入评级专家会.pdf」→ 专家纪要·C1（机构名丢）；MD「2026.10.01-瑞银看好华泰证券：光模块.md」→ 华泰证券·C2 / 华泰证券·C2 / UBS·C1。带英文缩写的（「…瑞银上调华泰证券目标价 UBS-Huatai.pdf」）、外资名后有标点的（「高盛：首予中信证券买入.pdf」）仍判外资。
  - ② 汇丰前海不带「证券」（(a) 类，第十一轮登记「汇丰前海」＋增「汇丰」后引入）：「汇丰前海计算机：光模块.pdf」→ ('HSBC','C1')，「2026.10.01-汇丰前海计算机：光模块.md」→ ('汇丰前海证券','C2')；「汇丰前海：光模块.pdf」「汇丰前海研究：光模块.pdf」→ HSBC·C1，「2026.10.01-汇丰前海：光模块.md」→ 汇丰前海证券·C2；「帕米尔研究与汇丰前海：光模块.pdf」→ HSBC·C1，「2026.10.01-帕米尔研究与汇丰前海：光模块.md」→ 帕米尔研究/汇丰前海证券·C2。违反第十一轮裁定「汇丰前海证券按合资国内」与 Q4（简称＋登记行业组算券商）。同根未登记写法：「摩根士丹利华鑫：光模块.pdf」「2026.10.01-大摩华鑫：光模块.md」→ Morgan Stanley·C1，「…华鑫证券」写法 → 华鑫证券·C2。
  - ③ 外资缩写与中文简称边界（(b) 类，修前原码起即有，三版同）：「低时延10ms级光交换.pdf」「光模块延迟100ms交换机.pdf」→ ('Morgan Stanley','C1')；「GS1编码标准.pdf」「5GS核心网.pdf」→ ('Goldman Sachs','C1')；「PTFE小摩擦系数材料.pdf」→ ('JPMorgan','C1')，「2026.10.01-帕米尔研究：小摩擦材料专家会.md」→ ('JPMorgan','C1')（应为帕米尔研究），「大摩擦力轴承.pdf」→ ('Morgan Stanley','C1')。「低摩擦材料.pdf」→ Research·C2。
- **根因**：① `_foreign_bank_in` 在外资中文名处用懒惰正则 `[一-鿿]{2,}?证券` 向后取到第一个「证券」，只要这段连续汉字里有登记国内全名就当合资牌照、该处不算外资；外资名与「证券」之间隔了「上调」「首予」「看好」等任意动词也照样成立。第十轮这条只在 MD 字段开头用，第十一轮把它并进定级分支后标题/PDF 路径也受影响。规则 2、项目 CLAUDE.md 与专场文档第十六节写的是「中文名后**紧跟**的『…证券』」，与代码不符。② 合资判定只认「…证券」形状，`汇丰前海` 作为登记简称在字段路径由 `_registered_at` 认成国内，定级分支的外资判定却看不到「证券」→ 按「汇丰」判 HSBC，且外资分支排在 `_title_broker` 之前；字段路径与标题路径给同一机构不同机构名、不同等级。③ abbr 正则只用 `(?<![A-Z])`/`(?![A-Z])`，数字不算边界；中文名按 `find` 子串，「小摩擦」「大摩擦」命中。
- **影响面**：①② 新入库无英文缩写、外资名与国内券商名连写的标题，以及以「汇丰前海」简称署名的稿；③ 文件名含「Nms」「GS数字」「摩擦」的技术类 PDF。现 raw/ 2142 件三类 0 命中（含外资名的 30 余件均为「YYYYMMDD-高盛：…GS-…」形状），图谱存量不受影响。
- **是否同一类问题**：是，第十一次。① 为 (b) 类（放宽的合资规则吞进多余汉字），② 为 (a) 类（字段与标题两条路径对同一机构定级不同），二者均第十一轮引入；③ 为 (b) 类，修前原码即有。
- **建议修法**（不在复验者权限内，供实施方/Doctor 定）：合资判定改为外资名后**直接**接登记国内全名的剩余部分（或把合资牌照全名列进 registry 一张表，如「摩根士丹利华鑫证券」「汇丰前海证券」「汇丰前海」），不用跨任意汉字的懒惰正则；登记简称「汇丰前海」在外资判定里同样按合资处理（外资名后紧跟登记简称即合资）；abbr 边界改为前后不接字母与数字（或 Doctor 定），「大摩」「小摩」后接「擦」等不算；写法表补上述正反例。
- **口径边界，不计入 FAIL 依据**：① 「滙豐」（香港常用异体「滙」）→ Research·C2，ICU「Hant-Hans」不映射「滙」（实跑），属第十轮已接受的「ICU 未给的异体靠手工」，建议手工补；② `body_foreign_signatures` 无 HSBC 项，正文 HSBC 免责套话认不出（签名表只收免责套话，是否补请 Doctor 定）；③ 正文「摩根士丹利华鑫证券研究所」名字 7 字超出 `body_domestic_pattern` 的 2–6 字，认不出（三版同）；④ 英文全称未覆盖：「Goldman Sachs：」「Citigroup：」「MorganStanley：」「Morgan-Stanley：」→ Research·C2（三版同，只有缩写或带空格词组才认）；⑤ 「2026.10.01-ＨＳＢＣ前海：光模块.md」→ HSBC·C1；⑥ 「汇丰前海证券：汇丰全球观点」MD → 汇丰前海证券·C2、PDF → HSBC·C1（实施者已列待定，专场文档只写了 HSBC）；⑦ 生产代码另有一份手写外资名单：`prices/price_extract.py` 的 `_INST`（高盛/GS/大摩/MS/小摩/JPM/花旗/Citi/瑞银/UBS/美银/BofA/野村/Nomura/伯恩斯坦/帕米尔，子串匹配，「MEMS」含「MS」；无 HSBC、巴克莱、摩根士丹利），用于价格层 `source` 标签，`confidence_level` 写死 C1，不经 `grade_source`，不在本轮改动面，是否并入 `foreign_banks` 请 Doctor 定；⑧ `rules/confidence_levels.md` C1 表第 26 行外资举例未列 Barclays/HSBC（写「等」）；⑨ 「2026.10.01-摩根证券：光模块.md」→ 名单外 摩根证券·C2（按裸「摩根」裁定）。
- **已核过成立**：写法表 341 条 7/7、`tests/test_grade_source_publisher.py` 36/36、`tests/run_all.py` 30/30，均 exit 0；$TMPDIR 副本（各配自带名单与 `_icu_transform.py`）修前原码 180/341、第三轮 161、第四轮 88、第五轮 66、第六轮 83、第七轮 52、第八轮 36、第九轮 22、第十轮 11 不符，均 exit 1（publisher 测试 24/33/35/35/35/35/35/35/35），与实施者自报一致；第十轮两处实错（摩根士丹利证券与国金证券、摩根士丹利证券（中国）、摩根士丹利 PDF、全角 ＵＢＳ/ＭＳ/ＧＳ/ＮＯＭＵＲＡ/ＢＡＲＣＬＡＹＳ/ＢｏｆＡ/Ｃｉｔｉ/ＪＰＭ/Ｍｏｒｇａｎ Ｓｔａｎｌｅｙ）均修好；从本条历次追记抽出 64 个文件名写法实跑，第十轮→第十一轮变化 20 件，均为上述修复（含 HSBC、汇丰），其余 44 件与第十轮相同；裸「摩根」→ 不当外资、摩根士丹利华鑫/匯豐前海證券/汇丰前海证券（带「证券」）→ 国内、高盛高华/野村东方国际/瑞银证券有限责任公司/摩根大通证券（中国）→ 外资、mSAP/MEMS/CITIC 不判外资，均按裁定；自设变异 25 种杀 23（存活：「正文国内落款不查外资」等价、「只看第一处中文名」，与实施者自报一致）；raw/ 2142 件（md 2010、pdf 124、docx 8、xlsx 0；PDF 首页 124/124 非空）按生产调用回放（输入重新生成，path 用真实路径），对第十、九、八、七、六轮码 0 件变化，对修前原码 19 件（等级变 16：帕米尔联合 14、光大周报 2；补名 3），与实施者第十六节一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐字节相同；`kg_ingest.py` 内外资名与国内券商名只在注释与文档串中，无另写名单（另见口径边界 ⑦）；规则 5、项目 CLAUDE.md 信源级别行与代码一致，规则 2 与专场文档「紧跟」措辞与代码不符（见根因 ①）。
- **来源**：2026-12-04 第十一轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，复验后删除。
- **当前状态**：🔄 FAIL·已修待再修。

**实施者补记（2026-12-04 · 第十二轮修复 · 实施者自报，待独立复验）**:
- **Doctor 裁定（选择窗，均按推荐）**：① 合资牌照改为显式登记名单（`brokers` 的登记全名），不再按外资名后的文字推断；② 英文缩写边界含数字，「摩擦」列外资排除词；③ `prices/price_extract.py` 的 `_INST` 并表另开会话。
- **修法**：`_foreign_bank_in` 删懒惰正则「…证券」推断，外资中文名的某一处只有落在 `brokers` 登记名（firm、full_names）里、或与 `foreign_non_names` 排除词重叠时才不算外资，其余各处照算（「瑞银上调华泰证券目标价.pdf」→ UBS·C1）；registry 华鑫 full_names 增「摩根士丹利华鑫证券」「摩根士丹利华鑫」「大摩华鑫」，方正增「瑞信方正证券」「瑞信方正」，新键 `foreign_non_names: ["摩擦"]`（加载时校验非空字符串列表）；缩写正则 `(?<![A-Z0-9])X(?![A-Z0-9])`。字段、标题/PDF、帕米尔联合、正文落款、第 2 条定级共用此函数，「汇丰前海计算机：光模块」在 PDF 与 MD 两路均 → 汇丰前海证券·C2。
- **测试与变异（实跑）**：写法表 357 条 8/8（新增合资与边界一节 16 条、合成名单测试 `test_foreign_guard_general_positions` 钉住「登记名中段」「排除词左侧重叠」两种现名单没有的位置）；publisher 测试 36/36（加载失败用例补缺/空 `foreign_non_names`）；`tests/run_all.py` 30/30。修前原码 191/357、第三轮 172、第四轮 99、第五轮 77、第六轮 94、第七轮 63、第八轮 47、第九轮 33、第十轮 22、第十一轮 14 不符，均 exit 1。变异 132 种杀 119，存活 13 种＝第十四节所列 12 种冗余保护＋「正文外资判定去掉」（等价，正文落款只认登记国内名）；第十一轮存活的「只看第一处中文名」本轮已杀。
- **回放（实跑）**：raw/ 2142 件，输入重新生成与第六轮逐字节相同；现码对第十、十一轮码 0 件变化，对修前原码 19 件（等级变 16）；mapping/、prices/、index.json 共 445 个文件 SHA-256 前后相同。
- **文档**：规则 2 改为「合资只认登记全名」、删「紧跟」措辞，规则 5、项目 CLAUDE.md、专场文档第十七节同步。

**追记（2026-12-04 · 第十二轮独立复验 PASS_WITH_LIMITS）**:
- **结论**：PASS_WITH_LIMITS。第十一轮复验 FAIL 的 ①②③ 在 MD 字段、PDF/标题、帕米尔联合三条路上均已修好；正文落款路径只认英文免责套话与登记国内名落款，不受 ① ③ 影响。未复现违反第十二轮及此前仍有效裁定的代码实错。
- **核过的修复（实跑 · `K.grade_source(f, False, f, "", first_page)`；格式 现码 / 第十一轮码）**：① 「瑞银上调华泰证券目标价.pdf」→ UBS·C1 / 华泰·C2；「高盛首予中信证券买入评级.pdf」「花旗认为中信证券估值偏低.pdf」「野村点评招商证券年报.pdf」「摩根大通看好国泰海通证券.pdf」「摩根士丹利看好华鑫证券.pdf」「大摩点评华鑫证券.pdf」→ 对应外资·C1；MD「2026.10.01-瑞银看好华泰证券：专家访谈.md」「…瑞銀上調華泰證券：…md」→ UBS·C1；「摩根士丹利点评摩根士丹利华鑫证券.pdf」→ Morgan Stanley·C1（第二处在登记名内、第一处照算）。② 「汇丰前海计算机：光模块」PDF 与 MD 均 → 汇丰前海证券·C2；「汇丰前海研究」两路均 → 汇丰前海证券·C2；「摩根士丹利华鑫」「大摩华鑫」「大摩華鑫」「瑞信方正」（带或不带证券、带行业组）两路均 → 华鑫证券/方正证券·C2；「帕米尔研究与大摩华鑫」「大摩华鑫与帕米尔联合」「瑞信方正与帕米尔联合」两路均 → 帕米尔研究/华鑫证券、方正证券·C2；「滙豐前海證券」→ 汇丰前海证券·C2（滙已补）。③ 「低时延10ms级光交换」「GS1编码标准」「5GS核心网」「ＧＳ１编码」「2026MS光模块」「MS50指数」「P2MS光模块」「JPM1」「1HSBC」「BOFA2026」「ＭＳ１」→ Research·C2；「GS-光模块」「光模块_MS_2026」「光模块（MS）」「UBS-A」「CITI-2026」仍判外资；「小摩擦」「大摩擦」「大摩擦拭」「2026.10.01-帕米尔研究：小摩擦材料专家会.md」不判外资，「大摩：摩擦材料」「大摩看好摩擦材料」「摩擦大摩」「大摩擦大摩」「大摩摩擦」「小摩摩擦」「磨擦大摩」仍判外资。
- **口径边界，不计入 FAIL 依据（均无裁定覆盖或属既列待定）**：
  - ① 文档与代码不符（(c) 类，第十二轮引入，文案项）：「2026.10.01-瑞银与国金证券：光模块.md」→ UBS·C1（第十一轮码 国金证券·C2），「瑞银与国金证券：光模块.pdf」→ UBS·C1（第十一轮 国金·C2），「2026.10.01-高盛与华泰证券联合：光模块.md」→ Goldman Sachs·C1（第十一轮 华泰证券·C2）。行为符合第十二轮裁定（外资名不在登记名内即算外资），但专场文档第十六节「外资名后无『证券』（『瑞银与国金证券』）按登记优先 → 国金证券」已不成立，第十七节写「第十六节其余口径边界不变」；写法表未钉此变化。须由实施者订正第十七节（修后不二审）并补表。
  - ② 同一机构 MD 字段与 PDF 标题两路定级不同，均按各自现行规则：「2026.10.01-汇丰前海计算机：汇丰观点.md」→ 汇丰前海证券·C2、「汇丰前海计算机：汇丰观点.pdf」→ HSBC·C1；「大摩华鑫：大摩观点」MD → 华鑫证券·C2、PDF → Morgan Stanley·C1（与第十一轮复验口径边界 ⑥「汇丰前海证券：汇丰全球观点」同族，待 Doctor 定）。「中信证券与花旗联合」MD → 中信证券·C2、PDF → Citi·C1；「国金证券：瑞银上调目标价」MD → 国金证券·C2、PDF → UBS·C1（MD 字段优先 R12 与标题外资先于国内的既有设计）。
  - ③ 裸简称在标题里须接续写法（Q4/R6），与字段不同：「帕米尔研究与汇丰前海：光模块.pdf」→ 帕米尔研究·C1、MD → 帕米尔研究/汇丰前海证券·C2；「汇丰前海：光模块.pdf」→ Research·C2、MD → 汇丰前海证券·C2。与「帕米尔研究与西部」「帕米尔研究与开源」「西部：光模块」同形，第十一轮 FAIL ② 里的 HSBC 误认已消除，剩下的是所有非 title_short 简称共有的设计边界。
  - ④ 外资中文名的其他非机构用法无排除词：「小摩托车专家会.pdf」→ JPMorgan·C1，「大摩托车.pdf」→ Morgan Stanley·C1；「MS-DOS系统.pdf」→ Morgan Stanley·C1（连字符算边界）。修前原码起即有，裁定只列「摩擦」，是否加「摩托」请 Doctor 定。
  - ⑤ 登记名写法变体不认：「摩根士丹利 华鑫证券」（中间空格）、「ＭＳ华鑫」→ Morgan Stanley·C1；「汇丰前海外资流入.pdf」→ Research·C2（「汇丰」落在登记简称「汇丰前海」里）。均按「只认登记名」裁定的字面结果。
  - ⑥ 正文落款只认 `known_domestic_firms`（firm 与「简称＋证券」），不认 full_names：正文「瑞信方正证券研究所」「大摩华鑫证券研究所」「摩根士丹利华鑫证券研究所」→ 认不出（Research·C2）；「汇丰前海证券研究所」→ 汇丰前海证券·C2。两版同。
  - ⑦ 规则 2 写「只认 brokers 里登记的全名」，代码对登记简称（「汇丰前海」）同样适用，措辞略窄。
  - ⑧ 测试缺口：自设变异 15 种杀 11；存活「排除词只要在后面出现就算重叠」（`if j != -1`）——「大摩看好摩擦材料.pdf」会被误放成非外资，写法表与合成名单测试都未钉；另 3 种（去掉 `i - k >= 0`、登记名内只查第一处、正文落款不查外资）对现名单等价。
- **已核过成立**：`tests/test_broker_naming_table.py` 357 条 8/8、`tests/test_grade_source_publisher.py` 36/36、`tests/run_all.py` 30/30，均 exit 0；$TMPDIR 副本（各配自带名单、rules/*.py、`_icu_transform.py`，跑现行测试）第十一轮码 14/357（publisher 35/36）、第十轮 22（35/36）、第六轮 94（35/36）、修前原码 `prefix-guard` 191（24/36）不符，均 exit 1，与实施者自报一致；raw/ 2142 件（md 2010、pdf 124、docx 8；PDF 首页 124/124 非空）按生产调用（`read_md_as_text`/`read_docx_as_text`、`read_first_page_text`、真实 path）回放，现码与仓内码结果相同，对第十一、十轮码 0 件变化，对修前原码 19 件（等级变 16：帕米尔联合 14、光大周报 2；补名 3），与实施者一致；回放前后 mapping/、prices/、index.json 共 445 个文件 SHA-256 清单逐字节相同；现 raw/ 文件名含摩擦/汇丰/HSBC/大摩华鑫/瑞信方正 0 件；规则 2、规则 5、项目 CLAUDE.md 信源级别行、专场文档第十七节对第十二轮改动的描述与代码一致（除口径边界 ①⑦）。
- **是否同一类问题**：本轮未见同类新实错；口径边界 ② 属 (a) 类待定（既列 ⑥ 同族），④⑤ 属 (b) 类边界（无裁定覆盖），① 属 (c) 类文档滞后。
- **来源**：2026-12-04 第十二轮独立复验（未参与实施）· 对抗输入、变异与回放脚本在 $TMPDIR，复验后删除。
- **当前状态**：✅ PASS_WITH_LIMITS（口径边界 ① 待实施者订正文档并补表，修后不二审；②④ 待 Doctor 定）。

**实施者补记（2026-12-04 · 第十二轮复验限制的处置）**: 限制①（文档滞后）已改：专场文档第十七节订正「瑞银与国金证券」新口径，写法表补「瑞银与国金证券」MD/PDF、「高盛与华泰证券联合」、「大摩看好摩擦材料」4 条（361 条 8/8，run_all 30/30，实跑）；文案项按全局规则修后不二审。限制②（合资名＋母公司外资名两路不同）Doctor 裁列口径边界不改；限制④「摩托」Doctor 判不现实、不加排除词。其余限制照复验追记所列。

**实施者补记（2026-12-04 · 第十三轮收窄 · 实施者自报，待独立复验）**: Doctor 裁：外资 C1 只看文件名开头（去掉日期前缀后以 foreign_banks 九家之一开头）；外资名后直接接「证券」的境内牌照、以 brokers 登记名开头的合资券商不算外资（增登高盛高华、野村东方国际）；第八至十二轮为外资加的规则撤销（`_foreign_bank_in`、foreign_non_names「摩擦」、字段外资在前、帕米尔联名外资改判、正文落款外资检查）。新规：语义筛查不做穷尽式提前预防，实际语料判不准再问 Doctor（brain `permanent/Doctor协作偏好.md`）。实跑：写法表 361 条 7/7、publisher 36/36、run_all 30/30；raw/ 2142 件对第十二轮码 0 件变化；446 个文件哈希回放前后相同。见专场文档第十八节。


**独立复验补记（2026-12-04 · 第十三轮 · 未参与实施的审核者）**:
- **结论**：✅ PASS_WITH_LIMITS。代码实现第十三轮两条裁定；未发现违反裁定的代码实错；raw/ 无误判实件。
- **代码对裁定（实读）**：`_foreign_lead` 先 `normalize_broker_text`（NFKC+繁体表），剥 `^(\d{8}|\d{4}[.-]\d{2}[.-]\d{2})[-_ ]?` 日期前缀；以 `broker_names`（含 高盛高华/野村东方国际/汇丰前海 与 full_names 摩根士丹利华鑫/大摩华鑫/瑞信方正）开头即非外资；中文名 `startswith`、英文在大写串上 `match`（缩写带 `(?![A-Z0-9])`）；名后直接接「证券」返回 None。`grade_source` 只此一处判文件名外资；`_foreign_bank_in`、字段外资在前、帕米尔联名外资改判均已删（grep 无残留），`foreign_non_names` 作旧键拒收。裁定点名例子实跑：「2026-09-18-高盛中国半导体调研核实札记.md」→ Goldman Sachs；瑞银证券/摩根士丹利华鑫/大摩华鑫/瑞信方正/汇丰前海/高盛高华/野村东方国际 → 非外资。
- **测试（实跑）**：`tests/test_broker_naming_table.py` 7/7（361 条）exit 0；`tests/test_grade_source_publisher.py` 36/36 exit 0；`tests/run_all.py` 30/30 exit 0。
- **raw/ 回放（实跑，生产同款调用：MD/DOCX 传 read_md_as_text/read_docx_as_text 为 head、`first_page=read_first_page_text`）**：2142 件，现码对第十二轮码（_bak r13 + registry r13 备份，$TMPDIR 副本）0 件变化、0 异常。判外资 134 件（GS 57 / MS 43 / JPM 18 / BofA 6 / Citi 5 / UBS 4 / Nomura 1），逐件目检均为该行研报或其核实/概要札记（札记按裁定②认）；文件名含外资名而未判外资的 6 件全是自媒体转录 C3（Boss老白 4、摩根斯坦利宏观策略谈 1、努力进化的派 1），非外资研报，无误判。
- **限制/问 Doctor**：134 件中 31 件（英文标题 PDF 及其 MD 镜像，如 `Expert_Call_Series_Takeaways_Optical_in_the_data_center.pdf`、`Innolight_(300308.SZ)_…pdf`）文件名不以外资名开头，是经 `publisher_from_body` 正文免责签名（「X does and seeks to do business…」，2026-12-04 问答板 13A 规则）判 C1；实读签名确为 BofA/J.P. Morgan/Goldman Sachs，判级事实正确，且与第十二轮一致。但第十三轮裁定文字为「外资 C1 只看文件名开头」，`rules/confidence_levels.md` 第 2 条、项目 CLAUDE.md「信源级别自动判定」与专场文档第十八节均未写明正文签名这条并行路径——须 Doctor 确认「只看开头」只管文件名路径、正文免责签名照旧（推荐保留，否则 31 件真外资研报降为 C2），确认后补一句文档。
- **未发现的**：未造对抗写法（按 Doctor 新常设规则）；未做变异测试。
- **回放前后 SHA-256**：mapping/、prices/ 全部文件＋index.json 共 446 个，前后逐一相同（cmp 一致）。
- **已核过成立**：代码与裁定一致、测试三套 exit 0、回放 0 变化、哈希不变——均实跑实读。
- **来源**：2026-12-04 第十三轮独立复验（未参与实施）· 回放脚本与结果在 $TMPDIR，复验后删除。
- **当前状态**：✅ PASS_WITH_LIMITS（正文签名路径的文档口径待 Doctor 确认）。

**实施者补记（2026-12-04 · 第十三轮复验限制的处置）**: 复验提出的真实语料问题（31 件外资研报靠正文免责声明判 C1）Doctor 裁保留：「只看开头」只管文件名，正文免责声明照判 C1；规则 2、项目 CLAUDE.md、专场文档第十八节已补，`publisher_from_body` 文档串过时表述已改（不动行为）。文案项按全局规则修后不二审。
