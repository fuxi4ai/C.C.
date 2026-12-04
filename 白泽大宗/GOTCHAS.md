---
title: 白泽大宗 · GOTCHAS
tags: [白泽大宗, gotchas]
created: 2026-06-10
updated: 2026-12-02
status: active
type: resource
---

# 白泽大宗 GOTCHAS

- **G-01 周报 MD 位置**：`build_weekly_report.py` 的 MD 是**单份滚动**落 `PROJ/周报/白泽周报_最新.md`（每周覆盖、零历史）；看板目录 `PROJ/周报/看板/`**只收看板 HTML**（dated + 定名版；2026-11-23 起，原在 AI4ME outputs）。别去看板目录找 MD。（2026-06-10 修正 Scheduled SKILL.md 漂移）
- **G-02 local_prep_health.json 可能为空 `{}`**：Mac 侧 weekly_local_prep.sh 未跑成或被覆盖时如此。按"健康未知"处理——以 live store 实际新鲜度为准，不臆断 cron 成败。
- **G-03 build_weekly_report.py 验证法**：改模板后在沙箱镜像目录实跑验证（拷 PROJ 到 /tmp/verify/Documents/ 下保持 Documents 祖先名，脚本 `_documents_root()` 即自动指向镜像，不污染真实交付物）。2026-06-10 已用此法验证 06-09 改造：MD 与周日版同长、七节齐全、看板含待核验斜纹+置信徽。
- **G-04 配置权威源**：`configs/config_index.json` 为准（main_config=白泽大宗_v4.1.yaml）；CONFIG_INDEX.md 是人读摘要，曾滞后标 v3.0（2026-06-10 已同步，今后改配置两处一起动）。
- **G-05 tushare-cache 仅 27 只标的**：是白泽取数缓存，不是全市场名单，不可用于 ST 识别/全市场统计。
- **G-06 模板/artifact 字体壳分叉（技术债）**：看板 artifact `baize-weekly-dashboard` 的「系统中文衬线回退栈（Songti/STSong/SimSun）+ 去 Google Fonts 外链」只做在**产物侧手工壳**，**未并入** `_HTML_TMPL`。故每次从脚本重渲都得重套这层壳；下周日 Stage4 自动重渲若未先并模板，产出的 artifact 会缺系统回退栈（外链字体加载慢/失败时中文降级难看）。根治＝把这两项并进 `_HTML_TMPL`，让重渲直接产出 artifact 格式。（2026-07-09 涨价卡改多列时手工补壳发现）状态 ✅ 已修复（2026-11-01 Doctor Q10 批根治 · 壳已并入 _HTML_TMPL · 未参与实施的审核者代签）（注记：核据——`build_weekly_report.py` 实读 fonts.googleapis 零命中 · `--serif` 定义行＝字面栈 "Songti SC","STSong","SimSun","Source Han Serif SC",serif（无 var(--serif) 自引用）· 其余 var(--serif) 引用点均合法 · 产物 白泽周报看板_最新_20261101_Q10验证.html 无 fonts.googleapis、body font-family 字面栈在场）
- **G-07 沙箱直写挂载盘 db 留热 journal（2026-08-06 实撞）**：对本库 business_breakdown.db 直接 UPDATE，commit 半途 disk I/O error 留 41KB 热 journal，此后连只读 open 都报 disk I/O error（要回滚 journal 而写入被拦）。处置：`: > business_breakdown.db-journal` 清零 → 备份 cat 恢复 → 改库全程在 /tmp 副本做、`cat /tmp/x.db > 挂载路径` 覆写回；只读查询用 `file:...?mode=ro` URI。注意 /tmp+cat 已裁定**仅应急**（通用教训 G-X131），常规写库走停写窗口+backup API+原子替换+查并发。
- **G-08 真源 JSON 品种级 source 挂治理文本（2026-08-31 例行自查发现·当日处置）**：`data/stocks_fundamentals.json` 13/14 品种的 source 字段自 08-09 起挂着「年报/投资者问答(P0) · 待逐项标注采集日期」——「待逐项」是治理挂账文本，混进真源数据字段，随 warehouse 投影进 db 的 `benefit_relations.commodity_source`（47/48 行带挂账标记）。处置（Doctor 裁「按范本改口径」）：13 品种 source 改写为「年报/投资者问答(P0) · 披露期 2026-03~04」，核查事实留行级 `verified` 字段（30/48 行有 07-09 核查、18 行无，品种级不写核查句防以偏概全）；范本=覆铜板「2025年报(P0) · 渊图候选补采 2026-06-25」。**预防门禁**：挂账/待办文本不得进真源数据字段——治理欠账记 TODO/札记，数据字段只放事实口径；同类检查=改库前 grep 真源 JSON 的「待/暂/TODO」字样。
- **G-09 钨价 SMM 登录锁 + SVG 坐标幻觉（2026-08-31 实撞 · ✅ 已修已验）**：`commodity_prices_live.json` 钨条目出现 price=**1333 元/标吨**（yoy 算出 -99.4%）。**根因（2026-08-31 重抓证伪后定案）**：SMM h5 钨页（hq.smm.cn/h5/tungsten-ore-price）已将黑钨精矿价格列全部上登录锁（价格单元格=登录锁图、login 链接），公开页无价格数字；回退解析路径在锁定页巨型行内捞数字时，把 SVG 图标的 `transform="translate(-1333,-1165)"` **坐标值当成了均价**——row_match 没抓错行，是无数据+解析器幻觉。**放大器**：weekly_health 只查 asof 新鲜度不查量级 → 幻觉价带「age 0 新鲜」进周报/弹性（-99.4% yoy 污染钨弹性排序），健康层不暴露。**处置（已做）**：Doctor 裁「重抓」→ SMM 免费页已死重抓证伪 → 钨条目降级待核验（price/yoy 置 null·confidence 0·source 注记登录锁+SVG 幻觉·备份 .bak_20260901_pre_w_quarantine）→ warehouse 重建+看板刷新。**修法（✅ 2026-09-01 Doctor 裁「双层守卫」· CC 实施）**：① 锁定页标记检测 `_LOCK_MARKERS=("translate(","登录")`——行内命中即判无数据（探针实证：锁页 pandas 路径价格单元格=nan 已天然 fail-closed，幻觉出自回退路径 `_parse_row` 整行捞数）；② 品种量级校验 `sane_min/sane_max`（钨=50000~800000 元/标吨·历史区间），出界或缺失即拒写（fail-closed）。**证据**：持久化负向测试 `scripts/data_collection/test_smm_h5_guard.py` 9/9 PASS + py_compile 过 + probe 实跑锁页判「均价=None 日期=None」（1333 不再产出）。状态 ✅ 已修已验（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：test_smm_h5_guard.py 沙箱实跑 9/9 PASS·rc=0；守卫在位 fetch_smm_h5.py L100/L132；运行配置 smm_h5_map.json 钨 sane 50000~800000；备份件在 data/archived/；现网钨=315000 元/标吨（中钨在线）无 1333 幻觉价）。**候选源**（未做·待另裁）：中钨在线（免费可爬·信源图谱备选）/SMM 登录态重抓。**注**：SMM 若解锁但页面仍含 translate( 会误拒——可接受的 fail-closed 代价（跳过写留待核验，不造假价）。
- **G-10 persistence_type 全域空转 + 渊图价格层未接线（2026-09-11 发现 · ✅ 已修已验）**：看板 08-23/08-30/09-06 三期**全品种**挂「待判(渊图)」+「渊图待补」旗标。**硬证据**：`commodity_prices_live.json` 8 个鲜价品种 persistence_type 全 None；`fetch_futures_prices.py` L116 写死 None（注释「结构判断交渊图/分析」）后无任何回填者（周班 Stage 1 只对 web 补价品种写 CSV，期货品种天然漏）；`yuantu_priors_2026-09-06.json` 全 14 品种 structure 空串（08-30 版有值——agent 执行回归）。**影响面**：数据驱动结论（compute_persistence·碳酸锂 41 周结构性确认）在场却全挂「渊图待补」，误导读者以为持续性未判定；同期 AI 硬件 6 品种无信源全「待核验+旧价参考(2026-06)」，渊图价格层（prices/latest.json·09-09 更新·134 个相关 P1 点位·消费契约 price-coupling-v1 早已立）从未接线。**修法（✅ 2026-09-11 Doctor 裁「方案 A 全接」· CC 实施）**：① build_weekly_report 数据驱动兜底——persist_weeks>0 时按 persist_label 映射 type（结构性/趋势性），旗标仅剩「无 persist 数据且无 type」者；② 新 `scripts/data_collection/fetch_yuantu_prices.py` 按契约取价（scope=commodity·horizon≠预测·ttl 时效自判·映射表 BAIZE_TO_YUANTU 6 品种）+ 负向测试 `test_fetch_yuantu_prices.py` 7 例 PASS；③ MD 三·附2 + 看板「渊图价格层取数」折叠条（P1 参考不入弹性）；④ 周班 SKILL Stage 1 加 2c 步。**证据**：镜像构建 exit 0 · node --check 0 · payload 实读（碳酸锂/铜/钨=结构性·原油=趋势性·黄金维持待判·旗标仅黄金·yprices 40 条）。状态 ✅ 已修已验（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：test_fetch_yuantu_prices.py /tmp 镜像实跑 PASS rc=0 · build_weekly_report.py L159-165 数据驱动兜底在盘〔persist_weeks>0 按 persist_label 映射 结构性/趋势性·无数据驱动结论维持待判 fail-closed〕· yuantu_price_layer.json 落盘 data/weekly/）。**预防门禁**：①「脚本写死 None 交上游填」必须有下游回填者或消费端兜底断言（本案例两层都缺）；② 已立契约（price-coupling-v1）的取数接口，新周班接入后要有负向测试防预测/陈价混入。
- **G-11 文档口径漂移族（2026-09-11 全金融审计发现 · ✅ 已修已验）**：四处事实性文档错误与真源/调度器不一致——① `README.md` L132 仍写「公司汇总弹性 = Σ(各商品净利润增幅 × revenue_ratio)」，与 2026-07-09 弹性 v2「禁净利润增幅」裁定直接冲突（弹性分=相对排序分·非利润预测）；② `configs/config_index.json` database.main 仍指 `data/business_breakdown.db`（本地库 06-15 已归档·真源=宏观库 lib_paths.BUSINESS_DB）；③ 调度时间三处漂移：概览+接手指南写周报周日 14:30/哨兵工作日 08:40/双scorer 周日 08:01，调度器实为周报周日 01:09（cron `0 1 * * 0`）/哨兵 02:40（`40 2 * * 1-5`）/双scorer 周六 22:01（`0 22 * * 6`）；④ 商品数概览正文自相矛盾（「当前数字」表 13 种 vs 09-11 更新条自写 AI 硬件 6 品种含覆铜板=14 种）。**修法（事务性·唯一最佳解）**：逐处按真源/调度注册表实况同步，待 Doctor 授权执行。**预防门禁**：改调度时间必须同步概览/接手指南/README 三处（调度注册表=真源）。**来源**：2026-09-11 全金融审计（README L132 实读 · list_scheduled_tasks 实读 · 概览内部互斥实读）· **追记 2026-09-12（Doctor 批「同意」· CC 实施）**：四处已按真源同步——① README 公式改 v2 口径（当周同比×持续性系数×信源权重×传导系数·禁净利润增幅）；② config_index database.main 指 lib_paths.BUSINESS_DB（宏观库）；③ 概览触发任务表+接手指南三处时间对齐注册表（周报 01:09/哨兵 02:40/双scorer 周六 22:01·概览加注 cron）；④ 商品数 13→14（周期 8+AI 硬件 6 含覆铜板·fundamentals.json 真源实读 14 键）+ 鲜价分母 8/13→8/14。残留 grep 零命中（实跑）。✅ 已修已验（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：README L132 v2 公式在位且旧公式串 grep 0 命中；config_index database.main=宏观库 lib_paths.BUSINESS_DB；概览+接手指南三处时间=注册表实读 cron 0 1 * * 0 / 40 2 * * 1-5 / 0 22 * * 6；概览 14 种·8/14；fundamentals.json 实读 14 键）。

---

## 自 Projects 侧并入（2026-11-05 · Doctor 裁 1A：brain 为 canonical）

> 以下条目逐字来自 `Projects/Financial/白泽大宗/GOTCHAS.md`（并入前 mtime 2026-11-05 06:01:27 UTC · 585 行 · sha256 前 16 位 `997da1d0a1cb31ed`），编号体系保留原样；原文件已退为指针。

<!-- 2026-09-14 错题本积压复盘（Doctor「审查并修复」批全案 · 大宗·商品数据库例行自查）：
     消化 7 条未闭环——✅ 代标 3 条（ERR-GOTCHA-028 补状态行·node --check 防御在盘 / ERR-20260819-001 window_day L251+sentinel_state=23 实落 /
     ERR-20260912-001 merge_prices L44 纯函数）；⏳→⚠️ 归一 3 条（ERR-20260719-001 / ERR-20260802-002 / NOTE-20260809-001）；
     维持 1 条（NOTE-20260819-001 ⚠️ 审计须知）。
     库结构核：business_breakdown.db integrity ok · ingest_meta 6 deprecated 已登记（commodity_prices 等停 04-05=设计状态）+ 6 ok（09-13 班全新鲜）·
     macro_prediction.db 治理良好 · 0 字节 journal 残骸已清。消化后计数：未闭环 = 0。 -->

---

## 🔴 高频 / 严重

### GOTCHA-001: 核心模块与测试位置分离

| 项目 | 内容 |
|:---|:---|
| **现象** | pytest 报 `ModuleNotFoundError: No module named 'core'` |
| **根因** | 核心模块在 `dragon-palace/src/core/`，测试在 `baize-commodity/tests/`，不在同一目录 |
| **正确操作** | 在 `tests/conftest.py` 中将 `dragon-palace/src/` 加入 `sys.path` |
| **状态** | ✅ 已修复 |
| **发现时间** | 2026-05-06 |

---

### GOTCHA-002: 测试文件 project_root 计算错误

| 项目 | 内容 |
|:---|:---|
| **现象** | `project_root = Path(__file__).parent.parent.parent` 指向错误目录 |
| **根因** | 从 `tests/core/` 出发，parent.parent 已是项目根，多算了一层 |
| **正确操作** | `project_root = Path(__file__).parent.parent`，或在 `conftest.py` 统一处理 |
| **状态** | ✅ 已修复 |
| **发现时间** | 2026-05-06 |

---

### GOTCHA-003: 配置文件路径不一致

| 项目 | 内容 |
|:---|:---|
| **现象** | 引擎找不到 `configs/commodity/白泽大宗_v4.1.yaml` |
| **根因** | 引擎从 `dragon-palace/src/core/` 解析路径，但配置文件在 `baize-commodity/configs/` |
| **正确操作** | 在 `dragon-palace/src/configs/` 创建软链接指向实际配置文件 |
| **状态** | ✅ 已修复 |
| **发现时间** | 2026-05-06 |

---

## 🟡 中频 / 影响大

### GOTCHA-004: extreme 测试配置字段不完整

| 项目 | 内容 |
|:---|:---|
| **现象** | predictor 初始化报 `ValueError: 配置缺少必需字段` |
| **根因** | extreme YAML 缺少 `cut_signals`、`hike_calc`、`macro_weight` 等嵌套字段 |
| **正确操作** | 对照 `predictor.py` 的 `required_keys` 检查配置完整性 |
| **状态** | ✅ 已修复 |
| **发现时间** | 2026-05-06 |

---

### GOTCHA-005: PredictionResult 不可 unpack

| 项目 | 内容 |
|:---|:---|
| **现象** | `recommendation, p_cut, p_hold, p_hike, condition = predictor.predict(data)` 报 TypeError |
| **根因** | `predict()` 返回 `PredictionResult` 对象（dataclass），不是 tuple |
| **正确操作** | `result = predictor.predict(data)`，然后用 `result.policy`、`result.p_cut` 等属性访问 |
| **状态** | ✅ 已修复 |
| **发现时间** | 2026-05-06 |

---

### GOTCHA-006: calculate_growth 返回字段变更

| 项目 | 内容 |
|:---|:---|
| **现象** | 测试访问 `result['growth_mid']` 报 KeyError |
| **根因** | v4.1 版本返回值改为 `{'base_growth', 'adjusted_growth', 'revenue_ratio'}` |
| **正确操作** | 使用 `result['adjusted_growth']` 和 `result['base_growth']` |
| **状态** | ✅ 已修复 |
| **发现时间** | 2026-05-06 |

---

### GOTCHA-007: 数据库文件 0 字节问题

| 项目 | 内容 |
|:---|:---|
| **现象** | `business_breakdown.db` 变为 0 字节 |
| **根因** | 进程异常终止时数据库连接未正确关闭 |
| **正确操作** | 定期检查数据库文件大小，使用 `with` 上下文管理器确保连接关闭 |
| **状态** | ✅ 已解决（2026-05-23 复检：文件大小 108KB，integrity_check=ok） |
| **发现时间** | 2026-05-05 |

---

## 📊 统计（2026-06-07 订正：按实际条目重算）

| 分类 | 数量 |
|:---|:---:|
| 🔴 高频/严重（001-003）| 3 |
| 🟡 中频/影响大（004-007）| 4 |
| 🔒 预防性（008、011）| 2 |
| 🟠 习惯/流程（009、010）| 2 |
| **总计** | **11** |

| 状态 | 数量 |
|:---|:---:|
| ✅ 已解决 | 8（001-007、010）|
| 🔁 复发已收口 | 1（008）|
| 🔒 预防性在管 | 2（008 同时在管、011）|
| ⚠️ 待人工 | Token 轮换（010）|

**收口率**: 9/11 已闭环（另 2 条为长期预防性/待人工轮换）

---

## 🔒 数据真实性铁律（2026-06-07 立 · 本项目重灾区）

### GOTCHA-012: 占位/样本数据冒充行情

| 项目 | 内容 |
|:---|:---|
| **现象** | `run_full_analysis_v4_1.py` 内嵌 `COMMODITY_DATA`/`AI_HARDWARE_DATA` 硬编码样本价（碳酸锂 +112%、稀土 400000 等），报告直接呈现，险些当真实行情用 |
| **根因（三层）** | ① demo-first 脚手架占位跑通后没拆；② `data_collection/` 抓取层从未接入主分析流（主脚本读内嵌常量）；③ 沙箱连不上 Tushare（403/无 MCP）〔注 2026-06-25：该 403 限当时；约 06-11 白名单开放后沙箱经 localhost:3128 代理 + token 已可连，见本档 GOTCHA「tushare 白名单已通」〕，"先写死让它跑"成惯性 |
| **铁律** | **宁可缺数，不可假数**：无新鲜可核验真值→留空(`—`/`待核验`)，绝不占位填充；占位数据**不入库**（含 business_breakdown.db）、**不进最终报告**；取数受阻→报"数据缺失"交 Doctor 跑真实管线，不得退化为硬编码 |
| **正确操作** | ① 主脚本价格改为从 data_collection 实时结果读取，缺失则置空+标注；② 样本仅限 dev/sample 专区且显式标"样本·非真实"；③ 每个数值带 source+asof；④ 交付前自检：报告内是否还有答不出来源的数 |
| **状态** | ✅ 铁律常驻 · 代码层 06-07 已改造 · 库层 08-09 收口（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：`run_full_analysis_v4_1.py` L36-41 注明 COMMODITY_DATA/AI_HARDWARE_DATA 已外化、全仓 `COMMODITY_DATA =` 仅 archive/_archived 旧件命中） |
| **沿革** | 🔒 铁律已立（全局 CLAUDE.md + permanent/通用教训.md）；⚠️ 白泽代码层的占位→留空/实时改造待执行（见下方"待执行"）；✅ **库数据层占位已收口（2026-08-09 P0）**——`commodity_prices`/`price_increases` 全表 26 行 `is_current` 1→0、DROP `latest_prices`/`price_trend` 两视图、行保留考古未删（脚本 `quarantine_legacy_price_data_20260809.py` · commit `08fafdc` · 快照 `bak_p0quarantine_20260809_213249`） |
| **发现时间** | 2026-06-02 首轮标记 → 2026-06-07 升格为铁律 |

> 完整铁律见 `~/Documents/Claude/brain/CLAUDE.md`「🔒 数据真实性铁律」与 `permanent/通用教训.md`「数据治理」。

---

## 🔒 预防性（AI 辅助开发模式固有）

### GOTCHA-008: 接缝债（Iterative Seam Debt）

| 项目 | 内容 |
|:---|:---|
| **现象** | 单模块工程质量高（类型注解、配置驱动、测试齐全），但跨模块接缝处全是坑：字段名对不上、量纲不统一、导了不用、实例化了不调、配置维护成两份 |
| **根因** | AI 辅助开发天然倾向"增量迭代"——每次会话都在加东西，很少有人专门花一轮做跨版本一致性回扫。龙鱼五力 v3.2→v3.3 渊图加载器降级也是同一个味道 |
| **典型案例** | `aggregate_by_company` 读错字段、`resilience` 导了不用、`elasticity_calc` 实例化了不调、`commodity_growth` 一个当百分比一个当小数 |
| **正确操作** | 每次合并/重构后跑一致性检查脚本：字段名对齐、量纲统一、死导入清理、未引用实例检查、配置单源验证 |
| **状态** | 🔁 复发→已收口（2026-06-07：第二轮审计发现仍在——引擎 analyze_stock 字段错配、生产脚本死导入引擎、配置双份。已逐项修复，check_consistency 严重项清零）|
| **发现时间** | 2026-05-23（2026-06-07 复检并修复）|

### GOTCHA-009: 密钥硬编码（习惯问题）

| 项目 | 内容 |
|:---|:---|
| **现象** | Notion Token、飞书 appSecret 明文写死在 shell 脚本和 JSON 配置中 |
| **根因** | 写脚本时顺手写死，后续没意识到风险。跟模型能力无关，纯粹是习惯 |
| **正确操作** | 凭证一律走 `.secrets/*.env` 或环境变量，`.gitignore` 第一时间配好 |
| **状态** | ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：项目内 secret/token 字面量与 40-64 位 hex grep 0 命中，`.secrets/`、`scripts/notion/`、`configs/feishu-config.json` 盘上不存在，.gitignore 四类在列；所引 GOTCHA-010 已闭环且 token 已轮换） |
| **沿革** | ✅ 代码层已修复；⚠️ 但导出 zip 仍把 .secrets 打了进去（见 GOTCHA-010），密钥轮换需手动 |
| **发现时间** | 2026-05-23 |

### GOTCHA-010: 导出/打包不遵守 .gitignore，把密钥打进 zip

| 项目 | 内容 |
|:---|:---|
| **现象** | `.gitignore` 已正确忽略 `.secrets/ *.env scripts/notion/*.sh`，但人工打包导出时按目录全量压缩，真实 Tushare Token 被打进 `4AI/_待审导出/白泽/白泽大宗-baize-commodity.zip` |
| **根因** | 打包用 `zip -r` 直压目录，绕过了 .gitignore；".gitignore 配好"≠"导出安全" |
| **正确操作** | 导出一律用 `git archive HEAD`（自动遵守忽略规则），或显式 `zip ... -x '*.secrets/*' '*.env' 'scripts/notion/*.sh'`；泄露过的 token 一律轮换 |
| **状态** | ✅ 已闭环（2026-06-07）：重打 zip 剔除密钥 + **Token 已轮换**（泄漏的为老 token，已作废）|
| **发现时间** | 2026-06-02（2026-06-07 处置）|

### GOTCHA-011: predictor 跨项目硬路径依赖兄弟目录

| 项目 | 内容 |
|:---|:---|
| **现象** | `src/core/predictor.py` 用 `parents[3]/'白泽观星'/'engine'` 把公共预测引擎接进来 |
| **根因** | 抽公共层（修 predictor 双份）时用了相对硬路径；白泽观星一旦改名/移动，大宗 predictor 立刻 ImportError |
| **正确操作** | 长期应做成可安装包或显式配置路径；至少在此登记这条隐式假设，迁移目录时同步检查 |
| **状态** | 🔒 预防性（当前路径有效，import 验证通过）|
| **发现时间** | 2026-06-07 |

---

## 🔧 周报自动化工作流（2026-06-07 排障实录）

### GOTCHA-013: Tushare token 两套约定不统一，轮换后只更一处 → 全失败

| 项目 | 内容 |
|:---|:---|
| **现象** | 龙鱼引擎全 `ENGINE_FAILED`；token 配好后又变 `找不到标的 002756.SZ`（其实是 stock_basic 鉴权失败被吞成"找不到"）|
| **根因** | 白泽 `fetch_futures` 读 env `TUSHARE_TOKEN`/`.secrets`，龙鱼引擎读 **Keychain 服务名 `tushare_pro`·账户 `doctor`** 或 `~/.tushare/token`——两套约定。轮换后只更新了一处，另一处还是失效老 token |
| **正确操作** | 统一：token 存龙鱼约定（Keychain `tushare_pro/doctor` 或 `~/.tushare/token`）一处；`fetch_futures_prices.get_token()` 与 `weekly_local_prep.sh` 都改为按"env→.secrets→Keychain tushare_pro/doctor→~/.tushare/token"顺序读，一个 token 喂两边。写文件用 `printf` 不用 `echo`（避免尾换行）|
| **状态** | ✅ 已统一（2026-06-07）|

### GOTCHA-014: Cowork 沙箱 `Path.home()` ≠ 挂载的 Documents（跨项目通用坑）

| 项目 | 内容 |
|:---|:---|
| **现象** | 渲染器在沙箱里把报告写到 `/sessions/<id>/Documents/...`（临时、用户看不到），且读不到龙鱼 latest.json → 全"待引擎" |
| **根因** | Cowork 定时任务以沙箱身份跑，`Path.home()`=`/sessions/<id>`，而用户 Documents 挂载在 `/sessions/<id>/mnt/Documents`。Mac 上 `Path.home()/Documents` 才对——所以本机测没事、定时任务翻车 |
| **正确操作** | **绝不用 `Path.home()` 定位 Documents**；改为从脚本自身位置向上找名为 `Documents` 的祖先目录（`_documents_root()`）。Mac 与沙箱都适用 |
| **状态** | ✅ 已修（build_weekly_report 的 OUT 与 _find_longyu_batch）|

### GOTCHA-015: 龙鱼 latest.json 结构 + 只有财务自动分

| 项目 | 内容 |
|:---|:---|
| **现象** | 按 `latest.json[name].total_score` 读，全 None |
| **根因** | 实际结构 `{batch_meta, packages:[{stock.name, financial_score.total(/5), valuation_context.pe_pct_3y, ...}]}`；且引擎只产**财务维度自动分**，完整六维需 LLM 评分步 `score_with_llm_apiyi.py`（未在本地 cron 内）|
| **正确操作** | 消费方按 `packages[].stock.name` 建映射，读 `financial_score.total`（标"龙鱼财务/5"）+ `valuation_context.pe_pct_3y`；完整六维待接 LLM 评分步。期货价的 `persistence_type` 留空由渊图先验填，报告显示"待判(渊图)" |
| **状态** | 🔒 已适配；六维 LLM 评分为后续增强 |

> 通用坑（GOTCHA-014）已同步登记 `brain/permanent/通用教训.md`。

### GOTCHA-016: stocks_fundamentals「赣锋锂业」ts_code 误标 002497.SZ（实为雅化集团）

| 项目 | 内容 |
|:---|:---|
| **现象** | 接龙鱼个股库后，按 ts_code 查分会把 **雅化集团(002497.SZ)** 的财务/估值贴到 **赣锋锂业** 头上 |
| **根因** | `data/stocks_fundamentals.json` 碳酸锂池中赣锋锂业 ts_code 记为 `002497.SZ`（雅化集团代码）；赣锋锂业 A 股应为 **002460.SZ** |
| **正确操作** | ①渲染层已加「名称一致性闸」(`score_of`)：ts_code 命中但分值条目记名 ≠ 本公司则退『待引擎』，绝不张冠李戴；②**待老师核**：用 `sync_longyu_universe.py --expand-universe` 以正确 ts_code(002460.SZ)修正赣锋，或确认是否本就想跟踪雅化集团 |
| **状态** | ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：`data/stocks_fundamentals.json` 赣锋锂业 ts_code=002460.SZ，L58 note「由 002497.SZ 订正为 002460.SZ · 2026-06-07」） |
| **沿革** | 🟡 渲染层已防误贴；源数据 ts_code 待老师核订 |

### GOTCHA-017: latest.json 可能指向失败重跑；逐股 reports/ 才是可用真值

| 项目 | 内容 |
|:---|:---|
| **现象** | `batch_out/latest.json`(13:32 重跑)25 只分值全空，但同日 12:13 的 `reports/five_forces_data_*.json` 有真实财务分+PE/PB分位 |
| **根因** | latest 软链指向最近一次（可能失败）批次；成功批次的逐股报告留在 `reports/` |
| **正确操作** | `sync_longyu_universe.py` 先扫 `reports/` 按时间戳取每股最新**有可用分值**者，再以 latest.json 补缺；六维总分(/100)仍须 LLM 评分步，缺则留『待引擎』 |
| **状态** | ✅ 已适配（connector ingest 逻辑）|

### GOTCHA-018: 钨价『元/标吨』vs『元/吨』量纲冲突（27.7万 vs 44万 vs 104万 之谜）

| 项目 | 内容 |
|:---|:---|
| **现象** | web 检索钨精矿价跨度离谱：27.7万 / 44万 / 104万，无法判真 |
| **根因** | SMM 报『元/**标吨**』(标准吨=折 100% WO₃ 当量)，中钨在线/部分媒体报『元/**吨**』(实物吨)，两者差一个品位折算系数；混用即冲突 |
| **正确操作** | 统一以 **SMM `hq.smm.cn/h5/tungsten-ore-price` 黑钨精矿≥65% 元/标吨** 为准(`fetch_smm_h5.py` 已抓)；同比用同源同单位序列(本地历史 smm_history.jsonl，缺则 config 锚 2025 年均 21.79万/标吨)。本周值: 50.05万/标吨(06-05, P1, 置信60%) |
| **状态** | ✅ 已接 SMM h5 爬取器；钨入库覆盖 8/13 |

### GOTCHA-019: AKShare 大宗现货只覆盖『有期货品种』，不解无期货缺口

| 项目 | 内容 |
|:---|:---|
| **现象** | 期望 AKShare 补稀土/钨/特气，实测补不了 |
| **根因** | akshare `futures_spot_price*` 取生意社「有期货品种」现货(算基差用)，无稀土/钨/氦/六氟化钨/小金属专用接口；沙箱亦被生意社 403 墙 |
| **正确操作** | 无期货品种走 **SMM h5**(`fetch_smm_h5.py`)；AKShare 连接器已归档 `archive/deprecated_sources/`，仅留作未来工业硅/多晶硅现货+基差 |
| **状态** | ✅ 已归档并替换 |

### GOTCHA-020: 沙箱裸 http.client 不认代理 env → 被引擎吞成「找不到标的」

| 项目 | 内容 |
|:---|:---|
| **现象** | tushare 白名单已通(curl/SDK 都行)，龙鱼 batch 在沙箱仍成批 `ENGINE_FAILED`/「找不到标的 002378.SZ」 |
| **根因** | 沙箱出网必经 `https_proxy=localhost:3128`；curl/requests/tushare SDK/urllib 自动走代理，但引擎 `five_forces_engine_v3.py` 用裸 `http.client.HTTPSConnection` 直连 → DNS 失败 → `call()` 返回 ok=False 被标的校验吞成「找不到标的」（GOTCHA-013 同款掩蔽，根因不同）|
| **正确操作** | 引擎 `_connect` 已加补丁(2026-06-11)：有 `https_proxy` env 则 CONNECT 隧道，无则原直连(Mac 零影响)。今后沙箱排查顺序：先 curl 验白名单+token → 再怀疑代理穿透 → 最后才是 ts_code |
| **状态** | ✅ 已修复 |

### GOTCHA-021: 沙箱 bash 每条命令独立 bwrap，nohup 后台进程不跨调用存活

| 项目 | 内容 |
|:---|:---|
| **现象** | `nohup batch_score.py ... &` 后下一条命令查日志——文件不存在，进程无影 |
| **根因** | 每条 bash 调用独立 bwrap 沙箱 + `--die-with-parent`，调用结束即杀全部子进程；只有文件系统跨调用持久 |
| **正确操作** | 长任务**分片**：每条调用同步跑完一小块（龙鱼 batch 每次一只股 `timeout 43`，约 40s/只）；绝不用「后台跑+下条轮询」 |
| **状态** | ✅ 已写入 baize-weekly-report SKILL Stage 0.5 |

### GOTCHA-022: 沙箱白名单是会话启动快照，会话中途加域名当场不生效

| 项目 | 内容 |
|:---|:---|
| **现象** | Doctor 加完 hq.smm.cn/api.deepseek.com 白名单，当前会话 curl 仍被代理 403；而 tushare（会话开始前加的）一直通 |
| **根因** | 沙箱代理的放行规则在会话（VM）启动时固化；中途变更不热加载 |
| **正确操作** | 加白名单后到**新会话**验证（定时任务每次跑都是新会话，天然生效）；无人值守脚本步骤前置 curl 自检，403 即走回退路径 |
| **状态** | ✅ 已写入 SKILL 自检守卫 |

### GOTCHA-023: deepseek-v4-pro 思维链默认开，六维单票 >45s 必撞沙箱上限

| 项目 | 内容 |
|:---|:---|
| **现象** | 沙箱跑 [4] 六维（score_with_llm_apiyi.py → Deepseek anthropic 端点），降 max_tokens 8000→3000 仍超时；16-token 探针 2.3s 返回且 content 是 `thinking` 块 |
| **根因** | `deepseek-v4-pro` 是推理模型，Anthropic 协议下思维链**默认开启**；慢在思维链生成（数千 token），与网络/max_tokens 无关 |
| **正确操作** | 请求体加 `"thinking":{"type":"disabled"}` → 单票 ~22s。`call_apiyi()` 已打补丁（2026-06-11）：base_url 含 deepseek 才加此参数，APIYI/Claude 路径零影响 |
| **状态** | ✅ 已修复（4 家订正股实测 22-24s/只；6/14 [4] 首验应顺畅） |

**⚠ 追记（2026-07-31 · 实测 · 关键是「勿收窄判据」）**

考虑切 `deepseek-v4-flash` 时跑了三组对照探针（`scripts/automation/probe_deepseek_model.py`，走生产同款 `/anthropic/v1/messages` 请求体）：

| 组 | 模型 | `thinking` | 结果 | `content` 类型 | in/out tokens |
|---|---|---|---|---|---|
| A | `deepseek-v4-flash` | `disabled` | ✅ 200 · 1.27s | `['text']` | **12 / 1** |
| B | `deepseek-v4-flash` | 不传 | ✅ 200 · 1.39s | **`['thinking','text']`** | **91 / 16** |
| C | `deepseek-v4-pro` | `disabled` | ✅ 200 · 1.26s | `['text']` | 12 / 1 |

**① `flash` 同样是推理模型、思维链默认开**（B 组吐 `thinking` 块）。⇒ 上面「正确操作」里 `call_apiyi()` 的判据「**base_url 含 deepseek 就加此参数**」对 flash **依然正确**，**切勿收窄成「且 model 含 pro」**——那样等于给 flash 关掉补丁，单票耗时打回 45s 撞沙箱上限，本条坑原样复发。（立此条时的直觉预设恰恰相反：以为 flash 不是推理模型、补丁该收窄。实测推翻。）

**② 思维链的 token 代价首次量化**：同一个 trivial 问题，开/关思维链 **输入侧 91 vs 12（7.6×）、输出侧 16 vs 1**。本条原文只记了耗时，没记成本；六维那种长 prompt 上这是实打实的钱。

**③ 顺带澄清一个前提**：DeepSeek 文档「Responses API 仅支持 `deepseek-v4-flash`，`pro` 待 2026-08 初」说的是 **`/responses` 端点**（为 Codex 而设），与本项目走的 **`/anthropic/v1/messages`** 是两条独立的路——C 组实测 pro 在本端点仍可用。**故不存在「被迫迁移」**；2026-07-31 评估后维持 `KG_MODEL=deepseek-v4-pro`（配在 `~/Documents/Database/.env`）。

**④ 配置侧同日修**：`scripts/automation/weekly_local_prep.sh` 此前只从 `.env` 读 `KG_API_KEY`、**不读 `KG_MODEL`**，而 `docs/WORKFLOW_周报自动化.md` 却写着「如需改在 .env 里设」——那句一直是空头支票。现已补上三档取值（环境变量 → `.env` → 内置兜底 `deepseek-v4-pro`），换模型只动 `.env` 一行。

**来源** → `brain/logs/2026-07-31-US10Y口径终查与TODO五条失效前提-0937.md` 同场后续 · 探针脚本 `scripts/automation/probe_deepseek_model.py`

### GOTCHA-025: Gangtise EDB 滚动一年窗，越界查询报误导性「410006 时间格式错误」

| 项目 | 内容 |
|:---|:---|
| **现象** | `edb-data` 取 2024-05→2025-05 报 `410006 时间格式错误`（格式与成功调用完全一致）；另一窗口从 2025-05-01 请求，首行却是 2025-06-30 |
| **根因** | EDB 数据保留约滚动一年；start-date 越过窗口边界即拒，错误码与「时间格式」无关，纯误导 |
| **正确操作** | ①同比基线**赶早自存本地**（如 `data/weekly/optical_customs.csv` 已存 2025-06 光模块海关基线），别指望 EDB 回溯；②月度海关数据约 T+45 天发布；③遇 410006 先怀疑越界而非格式 |
| **状态** | ✅ 已规避（基线落本地，2026-07 起严格同比自给） |

### GOTCHA-024: SMM h5 对 curl 返回压缩流，不加 --compressed 会误判「页面无内容」

| 项目 | 内容 |
|:---|:---|
| **现象** | 沙箱 curl 抓 hq.smm.cn/h5/* 返回 200 + 百 KB 响应，但 grep 中文/价格全空，疑似 JS 空壳。**2026-06-14 复发升级**：`fetch_smm_h5.py --fetch` 钨/稀土全『未解析到，跳过』，一度误判「SMM 改版/登录墙」。**2026-09 再复发（gzip 修复后新态）**：`--fetch --merge` 对钨页报「未解析到 黑钨精矿≥65% 均价，跳过」，稀土摘除后仅钨仍挂失败——连续三周（09-13/09-20/09-27 周报 health 实据）走 web 补价兜底（中钨在线/生意社），说明页面结构或 row_match 模式又变，与 gzip 无关 |
| **根因** | curl 默认带 `Accept-Encoding` 时服务器返回 gzip 流，落盘是二进制；并非页面无数据——价格其实以内嵌 JSON（`product_name/average/renew_date`）直出。**2026-06-14 升级**：SMM h5 如今对**裸 urllib（不声明 Accept-Encoding）也无条件返回 gzip**——GOTCHA-024 原假设「urllib 路径通常不受影响」已不成立；`fetch_smm_h5._get` 只 `r.read().decode('utf-8')` 不解 gzip → 二进制硬解成乱码 → row_match 找不到「黑钨精矿」→ 误判页面无内容 |
| **正确操作** | curl 探页一律加 `--compressed`；**所有 urllib 取 SMM 的函数都必须按 `Content-Encoding`/gzip 魔数(`\x1f\x8b`)解压**——`fetch_smm_h5._get` 已补（2026-06-14，gzip+deflate 容错）。诊断口诀：SMM 返 200 却解析空时，**先怀疑 gzip 未解，别先怀疑改版/登录墙**（白泽 6/14 首验差点栽这） |
| **状态** | ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：diff `configs/_bak/smm_h5_map.json.bak_2026-11-07_12A` 仅 mappings→[] / 钨整条入 `_retired_mappings` / 新增 `_变更_20261107` 注；审核者独立实跑 `python3 -B scripts/data_collection/fetch_smm_h5.py --fetch` → 「未取到可写现货价」rc 0，`data/weekly/smm_fill.csv`、`smm_history.jsonl` mtime/size 前后不变） |
| **沿革** | 🔄 已修待验（2026-11-07 Doctor 裁 12A：钨 SMM h5 退役、以 web 源为记录源——`configs/smm_h5_map.json` mappings 置空、钨条目移入 `_retired_mappings` 留档（仅改配置、不改代码）；沙箱实跑 `fetch_smm_h5.py --fetch` 零映射→「未取到可写现货价」rc 0、不再对钨报 SMM ✗；钨价按 SKILL Stage 1 web 补价（中钨在线/生意社 P1）。gzip 容错已修·2026-06-14 验证通过；09-13 起钨页 row_match 失配史见上） |

### GOTCHA-026: SMM 稀土 row_match『氧化镨钕』先命中 SEO 文章标题 → 抓到错数

| 项目 | 内容 |
|:---|:---|
| **现象** | gzip 修好后 `fetch_smm_h5` 稀土解出 **1240 元/吨 · 同比 -99.8%**（实价应 ~70万/吨），被 merge 写进 live store，险违铁律 |
| **根因** | `rare-earth-metal-oxides-price` 页顶部有 SEO 月度分析文章标题含「氧化镨钕」（如『淡季拖累5月稀土价格 氧化镨钕、氧化镝跌幅显著』），子串 row_match 先命中标题、抓到邻近无关数字；真正的价格表行未被取到。钨页（黑钨精矿≥65%）无此问题、结构稳 |
| **正确操作** | 稀土**移出 `configs/smm_h5_map.json`**（2026-06-14 新建实配覆盖 sample，只留钨）；稀土非持仓重点、走 web/旧价即可（老师 2026-06-14 定）。如日后要恢复稀土：row_match 须收紧到价格表行（排除 `<a href=.../content/...>` 文章块），或改按内嵌 JSON `product_name=="氧化镨钕"` 精确取 `average` |
| **状态** | ✅ 已规避（稀土摘除 + live store 还原为 web 值 69.75万/05-21）；稀土精确解析为可选后续增强 |

### GOTCHA-027: 沙箱挂载盘禁删文件 → sqlite 直写报 `disk I/O error`

| 项目 | 内容 |
|:---|:---|
| **现象** | Cowork 沙箱内对挂载盘（~/Documents 映射）的 `.db` 用 sqlite3 直写，建表即 `sqlite3.OperationalError: disk I/O error`；只读（`?immutable=1`）正常。中止后还在真机盘留下 hot `-journal` |
| **根因** | 该挂载盘 bash **允许建文件、禁止删文件**（`rm` 报 `Operation not permitted`）。sqlite 事务要建并删 rollback `-journal`，删不掉 → I/O error。注意这是**沙箱挂载层**限制，真机 APFS 上 sqlite 一切正常（现有库即真机写出） |
| **正确操作** | 别在沙箱对挂载盘 .db 直写。两条路：①本地 `/tmp` 拷副本→跑通→`cp` 回（纯 cp 不涉删除，挂载盘可写）；②交真机终端跑。warehouse ingest 即走真机（接手指南 Stage 5）。**遗留清理**：中止留下的 `-journal`、沙箱建的临时 .db 沙箱删不掉，须真机 `rm`（建文件/cp 可在沙箱，仅删除受限） |
| **状态** | ✅ 已根治（2026-06-22：`build_warehouse.py` 自动 /tmp 暂存回写，沙箱单轨自落库；下游连锁与根治详 GOTCHA-028） |

### GOTCHA-028: 中止留下的 hot `-journal` 让"只读"打开也报 `readonly database` → 看板误判断链；build_warehouse 自动 /tmp 回写根治

| 项目 | 内容 |
|:---|:---|
| **现象** | Brain Vault 看板「数据库新鲜度」白泽大宗-商品长期断链；snapshot 以 `?mode=ro` 读 `business_breakdown.db` 报 `attempt to write a readonly database`。库 integrity ok，却连只读都打不开——库旁残留一个与库同时间戳的 `-journal`（6/21 周更写库被 GOTCHA-027 挂载盘 I/O 打断、事务未提交）|
| **根因** | sqlite 打开带 hot `-journal` 的库**必须先回放日志回滚**，而回滚要**写**库；`mode=ro` 写不了 → 报 `readonly database`（非权限问题，是回滚被只读挡住）。任何只读消费者（看板/巡检）全被挡，表象=「断链」。是 GOTCHA-027（挂载盘直写 I/O）的**下游连锁**：直写中止→留 hot journal→只读侧全废 |
| **正确操作** | ①**应急复原**（真机）：备份库+journal → `sqlite3 库 "PRAGMA integrity_check;"`（rw 打开触发回滚+删 journal，打印 ok 即净）。②**根治**（已落）：`build_warehouse.py` 加挂载盘直写兜底——撞 `disk I/O error`/`readonly` 时自动「拷 /tmp→副本上 ingest（顺带回滚 journal）→残留 journal **截断为 0 字节**（挂载盘禁删但可截断·0 字节=无需回滚·无害）→ /tmp 整库 cp 覆盖回写」。沙箱单轨从此自落库，不再每周手动补跑。③真机跑则 journal 正常删除、更干净。④顺带：同款「禁删」也让沙箱 git 留 `.git/index.lock`（陈旧空锁卡 commit），真机 `rm -f .git/index.lock` 即解 |
| **状态** | ✅ 已根治（2026-06-22：自动 /tmp 回写·真实挂载库实测兜底触发+回写成功·integrity ok·幂等不误伤既有表；应急复原流程已验）|

### GOTCHA-029: `business_breakdown` 双关——库文件名 == 库内 SQL 表名，改名禁全局替换

| 项目 | 内容 |
|:---|:---|
| **现象** | 要把库**文件** `business_breakdown.db` 改名时，全仓 grep `business_breakdown` 命中一大片，若无脑 `sed s/business_breakdown/新名/g` 会把库**内表名** `business_breakdown` / `business_breakdown_history` 一起改掉，污染 schema、所有 `FROM business_breakdown` SQL 当场失效 |
| **根因** | `business_breakdown` 是**双关**：既是库文件名（`...宏观-大宗商品/business_breakdown.db`），又是库内核心 SQL 表名（`business_breakdown` 受益关系表、`business_breakdown_history` 历史表）。两者无任何关联，但同名 |
| **正确操作** | 改库文件名只动**路径字面量**，绝不碰裸 `business_breakdown` 表 token。路径收口在 `scripts/lib_paths.py`（SSOT，改一处覆盖 8 个消费脚本）；但 `lib_public_read.py`、`configs/config_index.json`(`"main"`)、`tests/*`、烛照 `tools/fundamentals_lookup.py`、brain `.tools/dashboard-snapshot.py` 各带独立路径字面量须逐一改。**改名前先 `sqlite3 库 ".tables"` 确认有无与文件同名的表** |
| **状态** | 📌 已记录（2026-06-29 海螺看板改名时勘出；当次最终只改看板显示名、未做物理改名，故白泽侧未触发，留作日后真改名的护栏）|

---

## 📝 更新日志

| 日期 | 更新 |
|:---|:---|
| 2026-05-07 | 创建，录入 7 条历史教训 |
| 2026-05-23 | +GOTCHA-008（接缝债）、+GOTCHA-009（密钥硬编码），统计更新 |
| 2026-06-07 | 第二轮审计：GOTCHA-008 标复发并收口；+GOTCHA-010（导出泄密）、+GOTCHA-011（predictor 硬路径）；统计订正 |
| 2026-06-11 | 四域名白名单开通、cron 四步全迁沙箱：+GOTCHA-020（裸 http.client 不认代理）、+GOTCHA-021（nohup 不跨 bash 调用存活）、+GOTCHA-022（白名单=会话快照） |
| 2026-06-11 | 白名单新会话自检通过；4 家订正股六维补跑完成；+GOTCHA-023（deepseek-v4-pro 思维链超时→call_apiyi 补 thinking disabled） |
| 2026-06-12 | HVLP-Gen4 接 SMM 铜箔加工费代理价（探价注记层·老师裁决）：+GOTCHA-024（SMM h5 curl 须 --compressed）；新连接器 fetch_smm_copper_foil_probe.py |
| 2026-06-12 | 铁律修订（老师定）：①旧价/代理价必标具体时点+已过天数（>30 天标『过期』）；②旧价参考**可入弹性测算**〔旧价口径〕，前提是有真实同比基线（probe.yoy），无基线弹性留待核验。渲染器双端+探针+接手指南+信源图谱已同步 |
| 2026-06-15 | 汇总只读层：新增 `scripts/database/build_warehouse.py`（warehouse·6表·additive·周快照累积）+ SKILL Stage 5；+GOTCHA-027（沙箱挂载盘禁删→sqlite 直写报 disk I/O error；/tmp 跑通拷回 或真机跑） |
| 2026-06-14 | 周日双轨首验：GOTCHA-024 升级（SMM h5 对裸 urllib 也无条件 gzip，`fetch_smm_h5._get` 补 gzip 容错→钨解出 52.75万/06-12）；+GOTCHA-026（稀土 row_match 命中文章标题抓错数→稀土摘除走 web）；Mac cron 因『Operation not permitted』全废→老师定**直接退役 cron**，主轨 Cowork 单轨独立兜住 |
| 2026-06-22 | GOTCHA-027 根治：`build_warehouse.py` 加挂载盘直写自动 /tmp 回写（撞 I/O 时拷 /tmp→ingest→残留 journal 截断为 0→cp 覆盖回写）；+GOTCHA-028（hot journal→只读报 readonly→看板断链；应急复原 + 自动回写 + 0 字节 journal + index.lock 顺带）|
| 2026-06-29 | +GOTCHA-029（`business_breakdown` 双关：库文件名==SQL表名，改名禁全局替换·只动路径字面量）——海螺看板「大宗基本面库→大宗·商品数据库」改名时勘出；当次最终只改看板显示名+连线，物理库/脚本未动 |
| 2026-06-24 | **SMM 三坑结案核实**：海螺资产看板 `SMM/web补价` 那条「沙箱代理墙·gzip容错坑·SEO标题误命中」经核=陈旧汇总——gzip=GOTCHA-024（已修·魔数兜底解压）、SEO标题=GOTCHA-026（稀土摘走 web 已处置·现行只抓钨）、代理墙=设计约束（沙箱抓不到→Mac 跑·非 bug）；钨补价正常（asof 2026-06-18/fetched 06-21）。已把 `海螺姑娘/data/asset_manifest.json` 该节点校正 `status=healthy`·`issues=[]`·freshness 重写（看板 Reload 即转绿）|

## [ERR-GOTCHA-028] 看板模板 JS 重复声明 → 全板白屏

**状态**: ✅ 已修（2026-09-14 复盘补标 · node --check 防御实读在盘 build_weekly_report L849-856 · Doctor 批全案 · CC 代记）

- 2026-07-09 版式改造(三级分级)时新段落重复 `const attribBy`，SyntaxError 杀死整段脚本，看板空白。
- 防御: build_weekly_report 渲染后自动 `node --check` 内嵌 JS(语法坏则🟥告警)；改模板新增顶层 const 前先 grep 既有声明。

## [ERR-20260719-001] 沙箱 web_fetch provenance 限制封死东方财富公告 API 兜底路
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：diff `live/baize-weekly-report/_bak/SKILL.md.bak_2026-11-07_11A`→`_12A` 仅 L80-86→L80-82 降级链段；`_12A`→现行仅 L33 一句 12A 注；全文已无「web_fetch 东财 API 自拼」路径为主路、旧路仅作 parse 复用注）
**沿革**: 🔄 已修待验（2026-11-07 Doctor 裁 11A：环境已变、SKILL 降级链已改——baize-weekly-report/SKILL.md Stage 2 第 2 级改为「WebSearch 取到公告页 URL → WebFetch 直取；取不到按原 fail-visible 报缺」；10-11 已有 21 份公告实取）
**优先级**: 🟡 中
**触发场景**: Stage 2 双面交叉验证，WebSearch 可用但欲用 P1 公告面兜底，按 SKILL 走 `fetch_announcement_evidence.py urls` → 对打印的 url 调 `mcp__workspace__web_fetch`。
**错误信息**: `URL not in provenance set. web_fetch can only retrieve URLs that appeared in a user message, a prior web_fetch result, or a WebSearch result.`
**解决方案**: 本轮回退到 SKILL 三级降级的第 1 级（WebSearch），按商品分组做主题检索（每组 1 次覆盖 2-3 家），19 家全部取到双面证据，crossval gate 一次通过。
**预防措施**: 脚本自行拼装的 URL 不在 provenance 集内 → 公告 API 兜底**只在 URL 曾出现于 WebSearch 结果时可用**。SKILL 中「WebSearch 拒返 → web_fetch 公告兜底」的降级链在本环境不成立，应改为：WebSearch 拒返时先用 WebSearch 搜到公告页 URL 再 fetch，否则直接走第 3 级（沿用旧 crossval 并如实声明）。

## [ERR-20260719-002] 原油同比继承了不可靠的美元基线，跨口径误算 +26.1%（实为 +1.2%）
**状态**: ✅ 已解决
**优先级**: 🔴 高（数据真实性铁律相关）
**触发场景**: Stage 1 补价。历史 CSV 注记写「同比基线沿用 EIA 2025-06 月均 $69.85（方法同上期）」，本周照抄该基线、以 Brent 点价 88.09 算得 YoY +26.1% 写入 store，并据此让中国海油/中国石油/石化油服进入受益传导。
**错误信息**: 无报错。build_weekly_report 把原油划进「静默区」并标注「实测同比 -12.8%」（取自 persistence_metrics 的 Tushare SC.INE 同口径序列），与 store 的 +26.1% 正负相反 —— 是渲染层的口径打架暴露了问题，而非任何校验器拦住。
**解决方案**: 直接查 Tushare `fut_daily(SC.INE)`：2026-07-17 收 510.5 元/桶，2025-07-22 收 504.3 元/桶 → 同口径 YoY = **+1.2%**（环比 +0.1%）。以 P0 同口径序列覆盖 store，并在 source 里保留更正说明；同步把三家油企 crossval 的 refute 首条改为口径更正、中国海油由「成立」降为「存疑」。
**预防措施**:
1. **跨口径同比一律不可信**：`点价 vs 月均`、`Brent(美元) vs SC(人民币)` 都不是同比。凡 store 里同比的分子分母不同源/不同频，credibility 上限 P2 且 confidence ≤40，不得驱动弹性。
2. **「方法同上期」是污染放大器**：继承的基线若从未被独立核过，会逐周复制。凡 source 里出现「沿用/方法同上期」，本周必须重新验一次基线，验不动就降级为『待核验』。
3. **有 Tushare 就别用 web 估**：SC.INE/LC.GFE/CU.SHF/AU.SHF 均可 P0 直取同口径同比，优先级高于任何 web 点价拼算。

**追记（2026-09-11 · VV 独立审计确认复发 · CC 实读 live JSON 复核）**: 本条的预防措施 1（跨口径同比不得驱动弹性）在 09-06 期产物仍未生效——`commodity_prices_live.json` 实读：稀土 change_yoy=27.6%（生意社 09-04 点价 727500 vs 中钨在线 2025-08 月均 570095 · **点价vs月均** · confidence 60）、钨 change_yoy=79.2%（卓创**周均价** vs 中钨在线 2025-08-26 **单日点价** · **跨源跨频** · confidence 65）。两者仍标 P1 入弹性候选集；09-06 Artifact culled 区含章源钨业弹性 53.5/厦门钨业 36.4/中国稀土 22.6（当期被市场确认/离场条件剔除未成入选建议，但不合格分数已进入动态中位门槛样本，仍可能影响其他候选筛选）。另发现 `fetch_futures_prices.py` 把 asof 写为**执行当天**而非最后交易日（09-06 周日生成的铜/金/锂 asof=09-06）。**修法候选（VV 建议+CC 同意·待 Doctor 裁）**: 分子/基线分别保留 series ID+日期+频率+单位+品级，只有匹配才生成同比；不匹配则降级「跨口径参考变化」退出弹性分与动态门槛样本；asof 分列最后成交日期与采集时间。

**实施留痕（2026-09-11 晚间 · Doctor 批「三项全开工」· CC 实施 · 状态 🔄 已修待验·实施者不自签 ✅）**:
1. `commodity_prices_live.json`：钨/稀土/六氟化钨标 `yoy_comparable:false`（六氟化钨基线源未注明·保守 false 待补同源基线）、原油 true；期货三品由脚本生成 true。
2. `fetch_futures_prices.py`：asof 改最后交易日（df.trade_date 末行）+ 写 yoy_comparable=True。
3. `refresh_commodity_prices.py --from-csv`：新增 CSV 列 `yoy_comparable`（缺省 False fail-closed）。
4. `src/core/data_source.py` `build_commodity_dataset`：透传 `yoy_comparable`（缺省 True·兼容旧条目）。
5. `build_weekly_report.py`：三处 gate——`_invest_tier`（跨口径降观察区+why 标注）、`enrich_priced`（退出弹性分与 _els_all 门槛样本）、`commodity_attrib`（ref_only 条目·MD/HTML 双端显「跨口径参考变化·未入弹性」）。
6. `run_full_analysis_v4_1.py`：priced/review 两路同 gate。
7. 周班 SKILL Stage 1 加 yoy_comparable 必填说明（staging `~/Documents/_staging_baize_skillaudit_yoyflag_2026-09-11_SKILL.md` · store 部署走 Doctor 终端。**2026-09-12 注记**：该 staging 已随根目录清场归档至 `brain/archived/staging_2026-09-12/`，store 部署早前已执行，本注记仅路径迁移留痕）。
8. **验证（G-03 镜像法实跑）**：/tmp/verify_yoyflag_20260911 镜像 build exit 0——MD/HTML 双端 3 处「跨口径参考变化·未入弹性」；**动态门槛 22.6→21.4**（跨口径样本退出后中位变化）；受益榜 Top20 无钨/稀土系；剔除名单无弹性分理由残留；py_compile 全绿。
**待验**：09-13 周日班自然验证（SKILL 新列+代码 gate 全链）；✅ 归 Doctor/VV 独立验收。

**追记（2026-09-11 深夜 · VV 独立验收后修复 · 状态 🔄 已修待验·第二轮）**: VV 验收四负例（缺旗标/null/字符串"false"/旧价 probe 回退）全部重新计分、门槛升至 24.2——根因=① `data_source` 缺省 True 放行 + ② gate 只排布尔 False + ③ probe 回退不核可比性 + ④ 首屏价格锚/价表/快照未传播身份。已修：① data_source 缺省改 **None（unknown）**、gate 全链改 **`is not True`**（只有规范布尔 True 入弹性；缺旗标/null/字符串全挡）；② probe 回退加 `p.get("yoy_comparable") is True` 判定（fail-closed）；③ live JSON 期货三品补显式 true；④ 可比性身份传播——price_list/comms 加 `cmp` 字段（HTML payload 14 处）、首屏价格锚优先可比项（无可比项才用参考项并标「（参考）·不确认连续同比趋势」）、MD 价格表同比列标「（参考）」；⑤ run_full_analysis 持续性表/核心结论同 gate（L243/L271）。**五用例镜像复现（/tmp/verify_yoyflag2_20260911）**：①-⑤ 全部门槛维持 21.4、钨段「跨口径参考变化·未入弹性」、无弹性分数字残留、剔除名单无钨系——与 VV 验收基线一致。py_compile 5 文件 ✓、live JSON 合法 ✓。**SKILL 部署勘误（VV 验收指出）**：目标 SKILL 与 staging 已同字节（SHA `ceb38eb5…`）——此前「未部署」表述不成立；`preYoyFlag` 备份命令先覆盖后备份、备份件即新版，**不能提供旧版回退**（若需旧版应从可证明版本的历史来源恢复）。staging 件与目标一致，无需重复部署。
**追记（2026-09-11 深夜 · VV 第二轮复验后修复 · 状态 🔄 已修待验·第三轮）**: VV 二轮缺口——① fetch 路径（`refresh --from-fetch`）未透传上游旗标 → 已加 `yoy_comparable` 透传（上游无声明→False fail-closed）；② 合格旧价 probe 被误拦 → probe 判定改「显式 False 才拦、缺失按旧价口径合同放行」+ **enrich_priced 顺序重排**（probe fallback 先于可比性闸——此前 `is not True → continue` 抢在 needs_review 分支前，把无价商品永久拦在 probe 路径外）；③ 价卡「已入弹性(旧价口径)」表述 → 改「有同比基线（是否入弹性以受益榜为准）」。**镜像复验（/tmp/verify_yoyflag3_20260911）**：probe 无声明 → 放行（门槛 24.2·章源离场线剔除）；probe 显式 false → 拦（门槛 21.4·不进 culled）——两方向一致。
**追记（2026-09-12 · VV 第三轮复验后修复 · 状态 🔄 已修待验·第四轮）**: VV 三轮缺口——① 普通价卡未消费可比性（pcard 仍显「同比+连续N周>20%·结构性确认」）→ pcard 加 `isRef=r.cmp!==true`：同比值标「(参)」、persistLine 替换为「参考变化·未入弹性（跨口径）」不显示连续同比确认（首屏/价卡/详情同一资格）；② from_fetch 真实类接口不匹配（`fetch_all` 不存在·真实类为 `fetch_all_commodities` 分组字典）→ 明确 ⛔ unavailable 提示 + 返回空（不接模拟数据·main 已有空 rows 不写 store 守卫）；③ probe 非法值与缺失混同 → 判定改「`"yoy_comparable" in p` 且非 True → 拦（含 null/字符串 false/数字 1）；键缺失 → 旧价口径合同放行」；④ CSV 模板（--template）补 yoy_comparable 列+口径说明。**镜像复验（/tmp/verify_yoyflag4_20260912）**：缺失→放行 24.2 · null/字符串false/数字1→全拦 21.4 四用例一致 + py_compile ✓ + pcard isRef 模板在盘。

**2026-09-12 VV 本次存量价回读**：live JSON 本次快照中铜/黄金/碳酸锂 asof 仍为 2026-09-06（周日），yoy_comparable 均为规范 True；代码已经改为最后 trade_date，不代表旧存量身份已修。本轮不调用行情接口、不猜应改成哪一交易日；建议获批后按真实原序列重新生成，保留采集时间与观察日区别。钨/稀土/六氟化钨 flag 当前均为 false，本轮不复述它们仍入弹性为当前事实。快照与 request_id 见 `/Users/lunarabbit/Documents/AI4ME/Financial-Audit-outputs/harness-rollout/五项目注册与自检_20260912/trial-results.json` baize_live；不据采集日推断交易数据断更。

## [GOTCHA-20260728-001] 弃用表在 ingest_meta 残留 ok 状态 → 被审计当成「断供 30 天」误报
**状态**: ✅ 已定性（2026-07-28 全金融审查勘误）｜ **优先级**: 🟡 中
**现象**: `business_breakdown.stock_scores` 于 2026-06-29 领域分库时刻意弃用（镜像表不再构建/刷新·冻结保留可逆·build_warehouse.py L58/L280），但 `ingest_meta` 仍留有该表 `status='ok', last_success=2026-06-28` 的行、无 deprecated 标记——审查 agent 据元数据判「摄取停摆 30 天」，误报为 P0 断供。真链路：白泽/烛照九阴均直读龙鱼库真源 `龙鱼-标的分析库/records/`（07-26 活·104 只），评分全程健康。
**教训**: 弃用一张表 = 三件事一起做：①停构建 ②源码注释 ③**清理/标注元数据与监控注册**（ingest_meta、_health、MANIFEST）。只做前两件，死表就会伪装成事故，浪费未来审查者（包括 AI）的判断。
**待办（提案·待 Doctor 批）**: ingest_meta 的 stock_scores/fundamentals 行标 `deprecated` 或删除（一条 UPDATE/DELETE·跑前备份）。

## [ERR-20260802-001] 沙箱共享 /tmp 残留他属文件 → 硬编码 /tmp 路径的脚本 PermissionError
**状态**: ✅ 已绕过（脚本未改，运行时替换）
**优先级**: 🟡 中
**触发场景**: 2026-08-02 周任务 Stage 1.6 与 Stage 5。沙箱 `/tmp` 为多会话共享目录（drwxrwxrwt，属 nobody:nogroup + sticky bit），上一轮会话（2026-07-26）留下的中间文件仍在，且属主为 `nobody` —— 本会话用户既不能覆盖也不能删除。
**错误信息**:
- `compute_persistence.py`：`⚠️ warehouse 快照读取失败：[Errno 13] Permission denied: '/tmp/_bb_ro.db'` —— 不报错退出，但**静默丢掉快照类商品**（稀土/钨/六氟化钨/氦气的 persist_weeks 全部缺失，只剩 4 个期货品种）。
- `build_warehouse.py`：`PermissionError: [Errno 13] Permission denied: '/tmp/baize_warehouse/business_breakdown.db'` —— 挂载盘直写先报 `disk I/O error`（GOTCHA-027 老问题）走 /tmp 暂存回写兜底，兜底自己又被 /tmp 权限打死，整步 traceback 退出。
**解决方案**: 不改仓内脚本（避免未批的资产改动），改在运行时替换路径字面量后 exec，`__file__` 仍指向原路径以保 ROOT 解析正确：
```python
p = os.path.abspath("scripts/analysis/compute_persistence.py")
src = open(p).read().replace('"/tmp/_bb_ro.db"', 'os.path.expanduser("~/tmpwork/_bb_ro.db")')
exec(compile(src, p, "exec"), {"__file__": p, "__name__": "__main__"})
```
build_warehouse.py 同法替换 `Path("/tmp/baize_warehouse")`。两步替换后均一次跑通。
**预防措施**:
1. **临时文件落 `$HOME`，不落 `/tmp`**：沙箱 `/tmp` 跨会话共享且他属文件不可删。建议把 `compute_persistence.py:132` 的 `tmp = "/tmp/_bb_ro.db"` 与 `build_warehouse.py:421` 的 `_STAGE_DIR = Path("/tmp/baize_warehouse")` 改为读 `tempfile.gettempdir()`（认 `TMPDIR` env）或直接 `Path.home()/".cache"/...`，并在周任务前置 env 里 `export TMPDIR="$HOME/tmpwork"`。**（改动提案·待 Doctor 批）**
2. **静默降级要出声**：compute_persistence 的 warehouse 分支 `except` 只打印一行 warning 就继续，结果是 8 个商品悄悄变 4 个、弹性系数集体塌到 0.5 而榜照出。凡「取不到就少算一批」的分支，应在产物 JSON 里落一个 `partial: true` 标记，让下游看板/自检能发现，而不是靠人肉比对行数。
3. `build_weekly_report.py:_recent_returns` 已用 `tempfile.gettempdir()`（认 TMPDIR），是正确写法，可作改造样板。

## [ERR-20260802-002] web_fetch provenance 闸复发 —— 公告面兜底路仍不通（ERR-20260719-001 的第二次实测）
**状态**: ✅ 已并入 ERR-20260719-001（重复登记 · 2026-11-07 审核者订正）
**沿革**: ⚠️ 已知风险（2026-09-14 状态词归一 · 公告面兜底路仍不通 · 按既定第 1 级降级绕过中）
**优先级**: 🟡 中
**触发场景**: 2026-08-02 周任务 Stage 2，复现 ERR-20260719-001：`fetch_announcement_evidence.py urls` 生成 29 条东财公告 API URL，逐条调 `mcp__workspace__web_fetch` 全部被拒。
**错误信息**: `URL not in provenance set. web_fetch can only retrieve URLs that appeared in a user message, a prior web_fetch result, or a WebSearch result. Retries will fail.`
**解决方案**: 与上次相同——回退第 1 级 WebSearch，按商品分组做主题检索（7 组覆盖 19 家），成立面/证伪面均取到，crossval gate 一次通过。
**预防措施**: 已确认这是**稳定的环境约束而非偶发**（两次实测同样结果），建议正式修订 SKILL 的三级降级链：删掉「WebSearch 拒返 → 直接 web_fetch 公告 API」这一级（在本环境永不成立），改为「WebSearch 拒返 → WebSearch 搜公告页拿到 URL 后再 fetch → 仍不行则沿用旧 crossval 并如实声明」。**（SKILL 改动提案·待 Doctor 批）**

## [NOTE-20260808-001] 旧价表 commodity_prices/price_increases 停更 4 个月无 deprecated 登记——GOTCHA-20260728-001 同坑复发（第二次实例）
**状态**: ✅ 已登记（2026-08-08 三处补齐：ingest_meta 补 3 行 deprecated·_health.json legacy_sources 补 2 项·lib_public_read.lookup_commodity docstring 标弃用；写库走 Doctor 终端脚本 deprecate_legacy_price_tables_20260808.py）；✅ **库数据层收口（2026-08-09 P0）**：登记落到数据——两旧价表 `is_current` 1→0 + DROP `latest_prices`/`price_trend`，占位价不再经库查询可得（`quarantine_legacy_price_data_20260809.py` · commit `08fafdc`）
**优先级**: 🟡 中
**现象**: 例行自查发现 `commodity_prices`（26 行·停 2026-04-05）、`price_increases`（26 行·停 2026-04-05）已被 `commodity_prices_live.json`+`price_snapshots` 链路整体取代（周日班读价走 live.json·build_weekly_report 全文无 `FROM commodity_prices`·lookup_commodity 零调用方），但三处登记皆缺：ingest_meta 无 deprecated 行、_health.json legacy_sources 未收录、lookup_commodity 无弃用标注——下一个接手人会误判两表仍是现行价源。`update_log`（8 行·停 04-11·含 2 行「测试数据」残留）同批补登。
**根因**: 06-28/07-28 领域分库退役批只登记了 stock_scores/fundamentals，这两张旧价表漏登——正是 GOTCHA-20260728-001「弃用一张表＝三件事一起做（停构建＋源码注释＋元数据登记）」的第二次踩坑（上次是残留 ok 误报断供，这次是干脆无登记）。
**三本账分辨（勿混）**: ① GAI 看板 stale 印章＝**live.json 文件**四品种过期（在轨：TODO 龙鱼 3 件②·周日班处理）；② 本库两旧价表停更＝库内账（本场登记闭环）；③ 快照流水线 6 表（board_snapshots/crossval/web_probes/price_snapshots/proxy_prices/benefit_relations）在更健康——主表 business_breakdown 27 行全 2025 年报期系披露节律非病。
**旧采集管线死链清单（仅登记·不动盘 · 2026-08-08 Doctor 批）**: fetch_real_commodity_data.py / fetch_tushare_data.py / incremental_updater.py / batch_fetcher.py / weekly_database_update.py / run_full_pipeline.py / data_quality_monitor.py——引用自成闭环、无现行入口（唯一外部引用＝docs/审查_20260607 审计文档）。⚠ **手动跑 data_quality_monitor 仍会读旧表出误导报告**；新链路勿引这批脚本。
**⇒ 2026-08-13 P2 剩尾加固（Doctor 批）**：`incremental_updater.insert_with_change_detection` 顶部加守卫生 fail-closed（写 frozen/deprecated 的 business_breakdown_history 直接 RuntimeError 拒绝）——防手滑回混旧刻度。**data_hash 保持旧值、刻意不重算**：旧 hash 与旧口径源数据（百分比刻度）自洽，重算成 0-1 刻度反而会让每次手滑跑旧链都「检测到变更」→ 回混常态化（反效果）。同场：`build_warehouse.py` 澄清 rows_written 语义＝「本次构建收集写入的总行数」（全量重写表=表总行数·board_snapshots 累积表=累积总行数），非「新增行数」。
**教训**: 退役链路登记要「表×文件×函数」三视角全查——表（ingest_meta/_health）登记了不算完，读旧表的公共函数（lookup_commodity）与采集脚本本体同为误导面。

## [NOTE-20260809-001] 中际旭创 1.6T 营收占比库内双值冲突——benefit_relations 0.4 vs history 0.15，标「待核验」不改值
**独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 冲突仍在（宏观库 mode=ro 实读）：`benefit_relations` 300308.SZ／光模块 -1.6T revenue_ratio=0.4（当前行 id 2141，非条目原写 1949——该表每次投影重建，按行 id 定位会失效，今后按 (ts_code, commodity) 定位）；`business_breakdown_history` id57 v2=0.15（is_current=1，2026-04-10）；第三处 `business_breakdown` id90=0.4，真源 `data/stocks_fundamentals.json` 也是 0.4，其 verified 写「2026-07-09 web多源核查(年报/年报点评口径)」而 data_source 写「投资者问答」，字段自相矛盾。分母口径（占总营收还是光模块收入）与原始问答原文未核。维持 ⚠️。
**追记 2026-11-30（专场一手回源 · CC 实跑实读 · 待 Doctor 裁订正方案）**: ① **0.15 是测试数据污染**：`scripts/data_collection/incremental_updater.py` L323-334 自测函数 `test_incremental_updater()` 的 `test_data_3`＝{1.6T, 15.0, 150, 投资者问答, 2026-04-10, 「Q3 批量出货」}，与 history id57／update_log id6 逐字段吻合、同秒落库（2026-04-11 09:33:41）；同批 id55/56（800G 0.55→0.60/600＝test_data_1/2）同源；前值 0.10 出自 `create_business_breakdown_db.py` L134 `insert_sample_data()` 示例数据。属 P1③（id58/59 测试行）同族漏网——当时只按 data_source=「测试数据」筛，本批标的是「投资者问答」故未被捕获。② **0.4 无一手出处**：最早见 `docs/methodology/白泽大宗_v4.1_发布说明.md` L44-53 的**配置示例**（800G 0.6 + 1.6T 0.4，两代归一＝1.0）及 `update_revenue_ratio.py` L150-155 的默认值/归一逻辑；所挂 provenance「投资者问答 · 2026-03-15」来自上条示例数据行，与 0.4 张冠李戴——巨潮 300308 IR 记录 2025-01～2026-11 共 19 份，**无 2026-03-15、亦无 2026-04-10 场次**。③ **一手口径**：2025 年报（巨潮 2026-03-31 · finalpage/2026-03-31/1225056459.PDF）分产品只披露「光通信收发模块 374.57 亿元／营业收入合计 382.40 亿元＝97.95%」，无代际拆分；2026 半年报同；公司两次明确拒绝量化——IR 2026-04-24（业绩说明会）Q24「1.6T 现在占总营收百分比是多少？」答「1.6T 和 800G 在目前的营收占比较高」，IR 2026-10-29 Q2 答「具体比例不方便量化」（finalpage/2026-04-24/1225185699.PDF · finalpage/2026-10-29/1225645972.PDF）。结论：1.6T 营收占比一手值＝**unknown（公司未披露）**；0.4 只能定性为研报级估算/配置示例，分母隐含「800G+1.6T 合计」，与 benefit_relations 字段语义「占公司总营收」不严格同口径。互动易问答接口两次不可达（405/500），**未核**。同族：800G 0.6 行挂同一假 provenance。
**订正实施 2026-11-30（Doctor 问答框裁「保留 0.4 改标注」+「800G 同改·旧表不动」· CC 实施）**: 真源 `data/stocks_fundamentals.json` 中际旭创 800G/1.6T 两行：revenue_ratio 0.6/0.4 **值不动**；data_source「投资者问答」→「研报级估算(公司未披露代际拆分)」；disclosure_date「2026-03-15」→ null；verified 改记本场一手回源；verify_note 写明口径＝占公司总营收、年报 97.95%、两次 IR 拒答、0.4/0.6 出处为 v4.1 配置示例、原 provenance 已撤。priority 维持 P0 未动（`sync_longyu_universe.py` L232 只同步 P0/P1，改 P2 会把中际旭创移出龙鱼标的池，属功能影响，另裁）。备份 `data/_bak/stocks_fundamentals.json.bak_2026-11-30_pre-zjxc-provenance`、库 `Database/宏观-大宗商品/_bak/business_breakdown.db.bak_2026-11-30_pre-zjxc-provenance`（backup API · integrity ok）。`build_warehouse.py` 重投影 rc=0，benefit_relations 48 行，两行回读与 JSON 一致（id 2185/2189）；旧表 business_breakdown id90、history id55-57、update_log id6 按裁定**表体不动**（08-09 已 deprecated，weekly_health 标「勿作现行真源」）。demand_elasticity 0.59/0.53 由同值重算不变。**首轮独立复核 PASS_WITH_LIMITS**（未参与实施的子代理 · C1/C3-C7 成立）：限制＝「0.4 出自 v4.1 发布说明」不确——更早见 `update_revenue_ratio.py` L152 写死默认值（文件时间 2026-04-06 20:15），后入 `configs/commodity/白泽大宗_v4.1.yaml` L615-617（04-09 19:46）与发布说明（04-09 19:53）；且全盘无研报出处，「研报级估算」标签无依据。**二次订正（Doctor 问答框裁「改内部配置假设」）**：两行 data_source →「内部配置假设(公司未披露代际拆分)」、granularity「代际拆分·研报估算」→「代际拆分·内部配置假设」、verify_note 出处句改为上述来源链；JSON 结构化 diff 仅两行五字段（data_source/disclosure_date/granularity/verified/verify_note）变化；重投影 benefit_relations 48 行。待二轮复核。
**状态**: ✅ 已订正已验（2026-11-30 独立复核 · 未参与实施的子代理代签 · 一手值 unknown（公司未披露代际拆分），库内采用 0.4 内部配置假设并如实标注出处与口径）
**复核证据**: 首轮（PASS_WITH_LIMITS）——按 `compute_data_hash` 重算 test_data_3(15.0,150)=823fc69a…＝history id57 data_hash、test_data_1/2＝id55/56；curl+pdftotext 实读 2025 年报分产品仅「光通信收发模块 37,456,518,745.90 / 97.95%」、IR 2026-04-24 A24「1.6T 和 800G 在目前的营收占比较高」、2026-10-29 A2「具体比例不方便量化」、2026 半年报分产品同样无代际；巨潮 IR 列表 totalRecordNum=19 无 03-15/04-10 场次，19 份全文扫无代际百分比；transmission_v2 重算 0.59/0.53。限制＝0.4 出处更早见 update_revenue_ratio.py（04-06）。二轮（PASS）——JSON 对备份结构化 diff 共 10 处＝两行 × data_source/disclosure_date/granularity/verified/verify_note，出处句与 04-06→04-09 来源链一致；宏观库 mode=ro integrity ok、benefit_relations 48 行、两行（id 2233/2237）raw_json 与 JSON 逐键相等、disclosure_date 为 NULL，business_breakdown/history/update_log 三表与备份逐行相同。互动易未核（不影响结论：03-15 已追到示例数据）。
**优先级**: 🟡 中
**现象**: 同标的同产品（中际旭创 300308.SZ · 光模块-1.6T）两表取值不一：`benefit_relations` id 1949〔2026-11-07 实读订正，原记 941〕 = `revenue_ratio 0.4`（40%·源=投资者问答·披露 2026-03-15·P0）；`business_breakdown_history` 当前 v2 = 0.15（`update_log` id6：2026-04-11 由 0.10→0.15·源=投资者问答·note「Q3 批量出货」）。P1 改动①立 benefit_relations 为真源后，若不标注会把存疑的 0.4 一并供为真理。
**研判（非结论·待核原始问答/渊图）**: 1.6T 2025Q3 才放量，FY2025 占总营收 40% 偏高、15% 更贴合时间线；但 0.4 或为「占光模块收入」的不同分母——两值或非同口径，未必谁错。
**处置**: benefit_relations 无 note/status/credibility 列（列仅 commodity…data_source…priority…raw_json），无法行内打 flag，故「待核验」落本错题本、库值 0.4 不动；核清分母口径（总营收 vs 光模块收入）后回写统一。若要行内 flag 需 ALTER TABLE 加列，另案。
**预防**: 真源裁定（表级）与单值存疑（行级）解耦——表立为真源 ≠ 每行已核；行级存疑单列待核验。
**裁定追记（2026-12-01 · Doctor）**: 中际旭创 800G/1.6T 两行的 priority 仍标 P0、与「内部配置假设」口径名不副实，改为 P2 会使其退出龙鱼标的池——Doctor 裁「先不改」，维持 P0。
**改裁（2026-12-01 · Doctor）**: Doctor 改裁「改 P2，置信度和优先级不是一个概念」。已改：`data/stocks_fundamentals.json` 两行 priority P0→P2（diff 仅 2 行，备份 `data/_bak/stocks_fundamentals.json.bak_2026-12-01_zjxc-p2`），`build_warehouse.py` 重新投影（实施方实跑 exit=0；ingest_meta 中 benefit_relations status=ok、last_success_at 00:18:37 佐证），宏观库 `benefit_relations` id 2281/2285 priority=P2、仍 48 行、integrity ok（库备份 `Database/宏观-大宗商品/_bak/business_breakdown.db.bak_2026-12-01_zjxc-p2`）。「改 P2 会退出龙鱼标的池」经查不成立：代码里没有任何地方按 priority 剔除已在池的行，`sync_longyu_universe.py` 只在新导入时要求 P0/P1；实际影响基本为零（独立核验实读）：JSON 的 priority 只经 `build_warehouse.py` 投影进 `benefit_relations.priority`，该列没有活的消费方；`cache_checker`/`weekly_database_update.py` 读的是已弃用旧表 `business_breakdown_history`（300308 为 P1，未变）与写死的 `TEST_STOCKS`，与本次改动无关。残留口径：JSON 品种级 `source` 与 `benefit_relations.commodity_source` 仍写「(P0)」，旧表 business_breakdown 两行仍 P0、history 为 P1，未在本次范围。隐患：`sync_longyu_universe.py --expand-universe` 再导入带 P0/P1 的中际旭创行会把 P2 覆盖回去。字段混用另见 NOTE-20261201-001。〔更正：本追记初稿写「经 cache_checker 改为 30 天检查、不自动更新」，未核读取对象即下结论，经独立核验指出后改正。〕

## [NOTE-20261130-001] build_warehouse ingest_meta 时间戳混用时区（云端 UTC vs 本机 PST · naive ISO）
**状态**: ✅ 已修复（2026-12-04 未参与实施的独立复验 PASS · 复验实跑：diff 对备份只改 NOW 一行；tests/test_warehouse_tz.py 3/3 OK，BW_PATH 指向备份 1 failure+2 errors（变异被拦）；全套 50 项仅既有 test_data_collection 缺 pytest 1 错；全盘 grep 读者：活读者只有 brain/.tools/dashboard-snapshot.py _parse_ts/db_freshness（其余仅注释或一次性写入脚本），临时库混 naive+带偏移+NULL 四值实跑 db_freshness 不报错、取 max 为带偏移新值；ingested_at 无读者。残留：_parse_ts 把旧 naive 值当 +08:00，与写入时区不符，属改前既有口径、不影响新值）（原：🔄 已修待验（2026-12-04 Doctor 问答板 4A/5A · `scripts/database/build_warehouse.py` L86 `NOW` 改 `_dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")`（写 `+00:00` 偏移，旧 naive 值不回改；备份 `scripts/database/_bak/build_warehouse.py.bak_2026-12-04_tz-utc`）；新增 `tests/test_warehouse_tz.py` 3 项（新代码 3/3 过，指向旧版 3/3 失败），全套 `python3 -B -m unittest discover -s tests` 50 项仅 1 项既有错误（test_data_collection 缺 pytest，改前同）；读者盘点：唯一解析 last_success_at 的是 `brain/.tools/dashboard-snapshot.py` `_parse_ts`（带偏移按偏移、naive 按 +08:00），混合值实测可比较、取 max 不报错，未改；benefit_relations.ingested_at 无读者 · 待未参与实施者独立复验）（原：⚠️ 已知风险（2026-11-30 实撞 · 未修）））
**优先级**: 🟢 低
**现象**: 2026-11-30 本机 Code 标签重跑 `build_warehouse.py` 后，`ingest_meta.benefit_relations.last_success_at`＝`2026-11-30T23:26:19`，同库其余源（同日稍早由定时班写）＝`2026-12-01T02:42:12`——后写的反而「更早」。
**根因**: `build_warehouse.py` L84 `NOW = datetime.now().isoformat()` 取运行机本地时区且不带偏移；定时班运行环境为 UTC（02:42Z＝本机 PST 18:42，与库文件 mtime 吻合），本机为 America/Los_Angeles。
**影响面**: 看板／weekly_health 若按字符串或 naive 时间比较 ingest_meta 新鲜度，会把本机写入判早 8 小时；benefit_relations.ingested_at 同理。数据值本身不受影响。
**建议修法**: NOW 改带时区（`datetime.now(timezone.utc).isoformat()` 或业务时区 zoneinfo）——功能性改动，待 Doctor 裁。
**预防门禁**: 多环境写同一库的时间戳一律带偏移；同族见通用教训 G-X105（业务时钟锚业务时区）。
**来源**: NOTE-20260809-001 订正实施场（2026-11-30 · `date`/`date -u` 对表实读）。

## [ERR-20260809-001] build_weekly_report 动态门槛 CULL_MIN_EL 作用域 NameError（仅在『本周有剔除标的』时炸）
**状态**: ✅ 已解决
**优先级**: 🟡 中
**触发场景**: 2026-08-09 周日班 Stage 3 出报告，build_weekly_report.py 在 _render_md 渲染剔除说明时崩：`NameError: name 'CULL_MIN_EL' is not defined`。
**根因**: 07-28 审计修复把剔除门槛从绝对 30 改「候选中位·地板10·上限30」，`CULL_MIN_EL` 在 `build()` 内局部定义，但 `_render_md` 的剔除说明 f-string 也引用它——该 f-string 在 `if culled:` 分支内，故**只有本周真有被剔除标的时才触发**；07-28/08-02 两周 culled 为空 → 潜伏两周未暴露。08-09 市场回撤潮触发 18 家剔除 → 即刻引爆。
**解决方案**: 模块级加默认副本 `CULL_MIN_EL = 10.0`（地板值），`build()` 算出动态值后 `globals()["CULL_MIN_EL"] = CULL_MIN_EL` 同步。两行改动，不改公式语义。
**预防措施**: 凡『分支内才求值的 f-string 引用外层局部变量』的模式，改条件渲染逻辑后须用『分支必触发』的用例回归（本周恰恰是无剔除→有剔除的翻转暴露了它）。同类潜伏面自查：_render_html 未引用该变量，无第二处。

## [NOTE-20260813-001] macro_prediction 择源——v3 为源，v1 弃用
**状态**: ✅ 已裁（2026-08-13 问答板 · Doctor 裁「v3 为源 + v1 标 deprecated」）
**优先级**: 🟡 中
**现象**: macro_prediction.db 里 macro_predictions(v1) 与 macro_predictions_v3 并存，行数相同（3/12）。
**裁定**: v3 为源——v3 是白泽观星引擎 engine_cn.py L662 建表写入的新版口径；v1 是旧表，标 deprecated。
**处置**: ①停构建——v1 已无构建者（观星引擎写 v3）；②源码注释——engine_cn.py 已写 v3；③元数据标注——ingest_meta/_health 若含 v1 登记需同步标 deprecated（db 写沙箱不可达，贴 Doctor 终端）。
**依据**: 问答板 2026-08-13 第 8 题。

## [ERR-20260819-001] 观察窗日计数「第?/40天」——信号B转换日 window_day 未落
**状态**: ✅ 已修（2026-09-14 复盘证据核：breakout_sentinel L251 转换分支已写 window_day + sentinel_state 黄金 active window_day=23 实落 · Doctor 批全案 · CC 代记）｜ **优先级**: 🟢 低（仅显示层）
**触发场景**: 2026-08-19 哨兵日报输出「活跃观察窗：黄金 第?/40天」；同日黄金恰为信号B确认日（pending_confirm→active 转换）。
**硬证据**: ①盘上 sentinel_state.json 黄金事件无 window_day 键（实测）；②源码 breakout_sentinel.py L244-272：状态转换走 `if e["status"]=="pending_confirm"` 分支，转换后 `elif e["status"]=="active"` 不再执行，而 window_day 只在 active 分支 else（L272）赋值；③L324 `.get('window_day','?')` 兜底打印"?"。
**根因**: if/elif 结构 + 展示字段只在非转换分支落值——转换当日 window_day 缺失。
**影响面**: 仅显示层一日之疵：状态/记账/C2 皆不受影响；次日运行起（t0+6）elapsed 重算后自然恢复。误导面：日报"?"易被误判为脚本故障（哨兵任务已据此误报一次）。
**建议修法**: 转换处（L251 置 active 时）同步 `e["window_day"] = elapsed`；或 L324 显示层改由 t0/tds 现算兜底。
**预防门禁**: 状态机「当日转换+当日展示」场景，转换分支须同步落展示字段；回归用例＝转换日实况（本案即 2026-08-19）。
**来源**: 2026-08-19 Doctor「查证」· 只读审计。
**修复（2026-08-21 · Doctor 批 · CC 实施 · 建议修法①）**: L251 转换处同步落 `e["window_day"] = elapsed`——转换日显示 elapsed（=CONFIRM_D），与 active 分支 L272 口径一致。验证：`python3 -m py_compile` exit 0；结构实读 L251 新行在盘、L272/L324 未动；转换日逻辑走查（pending_confirm→active 当日 window_day 已落 → L324 不再打印"?"）。运行时回归＝下个信号确认日实跑（转换日场景自然复现），待独立验收。

## [NOTE-20260819-001] signal_ledger.jsonl 缺席≠路径错——append-only 台账在首个窗口关闭前不存在（审计须知）
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：`data/weekly/signal_ledger.jsonl` 已存在 3 行、首行黄金 C2 exit_date=20260918——「首个闭窗前不存在」前提已于 09-18 自然失效；审计须知保留：ledger 首条随首个闭窗事件产生）｜ **优先级**: 🟢
**沿革**: ⚠️ 已知风险（审计须知 · 非代码错误）
**现象**: 只读审计发现 `data/weekly/signal_ledger.jsonl` 盘上不存在，一度误判「任务书路径与脚本现状有出入」。
**根因**: 台账系 append-only，仅三处写入（B 记账窗到期 L269 / rejected A 回填 L279 / C2 离场 L308），且 gated 事件不入生命周期（L218 pend 只含 pending_confirm/active）。截至 2026-08-19 尚无事件闭窗（黄金 8/11 建档仍 active、原油 8/18 gated），故文件尚未诞生——与 sentinel_state.json（活状态）是两本账，互不替代。
**影响面**: 未来哨兵/审计若见该文件缺席，勿再误报为路径错或断链。
**建议**: 无代码改动；接手指南可补一句「ledger 首条记录随首个闭窗事件产生」。
**来源**: 2026-08-19 Doctor「查证」· 只读审计（上轮哨兵报告误报之自纠）。

## [ERR-20260912-001] 期货部分取数成功时 merge 删除失败品种旧价

**状态**：✅ 已修（2026-09-14 复盘证据核：merge_prices 纯函数 L44 在盘 + 三态负测已过 · Doctor 批全案 · CC 代记 · 原 2026-09-12 Doctor 批「同意」· CC 实施：`merge_prices()` 抽为纯函数——仅按本轮成功品种集合替换，失败品种保留原价与原 asof + `update_status=failed_this_run`/`stale_note` 显式标注陈旧；全失败 `if not rows: return` 保持原 store 不动；写入仍单次 write_text（FUSE 无 rename·原子性按环境能力）。持久化负向测试 `scripts/data_collection/test_fetch_futures_prices_merge.py` 三态+回归 4/4 PASS · py_compile 过（实跑）。✅ 落签归 Doctor。
**优先级**：高（行情条目完整性）。
**触发/根因**：`fetch_futures_prices.py:135-136` 用整个 FUT_MAP 剔除旧项，再追加本轮成功 rows。合成旧价包含氦气/锂/铜/金；仅铜成功时，原两行 merge 输出只剩氦气/铜，锂/金被删除。三品全成功正控保留四品。
**影响边界**：证明部分成功分支会移除失败品种，未证明当前 store 已发生该丢失；本轮不执行完整采集、凭据读取或 LIVE.write_text。
**建议修法**：仅按本轮成功品种集合替换；失败品种保留原价与原 asof，并显式标注本轮更新失败/陈旧，不能当新行情。全失败保持原 store；替换写入保持原子性。
**验法**：全成功、单品成功、全失败三态；核未成功品种原字节身份与日期不被刷新，消费端能看到更新失败。
**证据**：`/Users/lunarabbit/Documents/AI4ME/Financial-Audit-outputs/harness-rollout/五项目注册与自检_20260912/business-replays.json` baize_partial_merge，绑定当前 main L65至函数尾的快照，执行其中精确两行合并代码；独立 Seatbelt 重放一致。

**2026-09-12 CC 独立试用追记（同根·不重复造条）**：/audit 生产管线（inbox→自动派发→同 ID 回读）重放 baize-merge-replay 冻结适配器，request_id `61bdde4b24e54b52837e9f77beb5943c`，10/10 对拍成立（copper_only 案 failed_names_removed=[碳酸锂,黄金]，全成功案四品保留、returned_same_object=true 就地改写）；scope=frozen main merge block with synthetic inputs——outer main/真实拉取/生产写库未执行，10/10 系冻结行为对拍非实跑（V.V. 复核勘误补）；固件 origin sha256=5325fa68… 与现行 fetch_futures_prices.py 全文快照一致（958c75ee 路），确认生产代码含同根缺陷。状态维持 🔄 待 Doctor 审批。

**追记（2026-09-12 深夜 · VV 第四轮复验后修复 · 状态 🔄 已修待验·第五轮）**: 唯一剩余出口补齐——`--fetch` 自动入口：① 能力检查移到构造器之前（类级 `hasattr(CommodityDataFetcher,"fetch_all")`，不实例化真实类）；② main 里 `--fetch` 得空/不可用 → **sys.exit(1) 非零退出**（fail-loud）；CSV 正常路线 exit 0 不受影响。py_compile ✓。

**追记（2026-09-12 深夜 · VV 第五轮复验 · 无新增代码待修）**: 第五轮确认——非零退出、CSV 路线、失败品种旧价保护（ERR-20260912-001 并行补丁）均通过；白泽包无新增待修项。

## [NOTE-20260914-001] 受益公司卡窄屏重叠——640 断点改列未重置子项网格定位

**状态**：✅ 2026-09-14 Doctor 目验落签（「OK了」· 手机宽度目验通过 · CC 代记；修复执行与重建重推全链已收口，git 已提交 5f50e51）
**优先级**：低（展示层）。
**触发/根因**：Doctor 报「窄屏收益公司卡排版问题」→ 实核：`.benrow` 基础四列网格 `46px 1fr 1.5fr auto`，640 断点切两列 `34px 1fr` 但**未重置子项显式网格定位**——`.metrics{grid-column:3}`、`.bverdict{grid-column:4}` 在 2 列下越界且继承 `grid-row:1/span2` → 与 rank/bmain 矩形重叠；`.bmain` 被 1fr 压至 26px 宽、内部固定宽子项（bhead 112 + belb 156）溢出 284px；`.belb{grid-column:1/-1}` 对 flex 子项无效（想换行实际没生效）。`.benwrap{overflow:hidden}` 掩盖溢出——**卡内元素互叠、页面无横滚，问题不显于滚动条**。
**影响面**：≤640px 视口受益公司榜全部卡片；桌面/平板（>640px）零影响。
**修复**：640 断点内显式重置——rank/bmain 固定两列单行、`.bmain` 加 flex-wrap 允许换行、belb 换行独占、metrics/bverdict/bdvg 全宽自然流（grid-row:auto）。headless Chromium 五视口（1280/820/640/390/320）几何断言：零重叠、bmain 零溢出、页无横滚（640px bmain 26→498）；Gateway 回读命中。已重建+重推 baize-weekly-dashboard。
**验法**：手机宽度打开受益公司榜目验。
**教训**：媒体查询里改 grid-template-columns 时，必须同步重置子项继承的显式 grid-column/grid-row；flex 子项不吃 grid 属性。
**来源**：2026-09-14 Doctor 报 · CC 实核（渲染复现 + 几何断言 + 修复后复验）

## [ERR-20260925-001] tushare 拒绝明文 HTTP → 哨兵期货腿与生命周期推进全失败（api.tushare.pro 硬编码 http://）

**状态**：✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：grep `api.tushare.pro` 排 bak 仅 3 处且全为 https（breakout_sentinel L50 / compute_persistence L57 / compute_realized_beta L38）；`sentinel_state.json` mtime 11-06、4 期货腿 asof=20261106 均 checked——09-28 起自然班持续取数成功）
**沿革**：🔄 已修待验（2026-09-25 Doctor 授权修复 · CC 实施：`breakout_sentinel.py` / `compute_persistence.py` / `compute_realized_beta.py` 三处 `http://api.tushare.pro` → `https://api.tushare.pro`，各一处最小改动；自验：哨兵重跑 4 期货腿 + 事件生命周期推进全部恢复、无 ⚠️ 行、exit 0、三文件 py_compile 过。✅ 落签归 Doctor）
**优先级**：🔴 高（哨兵全期货腿断供）
**触发/硬证据**：2026-09-25 哨兵班（baize-breakout-sentinel）输出 4 条「⚠️ 取数失败：HTTP Error 400」+「事件生命周期推进失败」。对照探针（同 token、同 payload、同秒）：`http://api.tushare.pro` → HTTP 400；`https://api.tushare.pro` → code 0 正常返回 trade_cal 数据。token 有效（56 字节，与 Database/.env 一致，写入无尾换行）。
**根因**：tushare 服务端已停止接受明文 HTTP，仅 HTTPS 可用；三个脚本 `_api()` 均硬编码 `http://api.tushare.pro`（urllib 直连，非 SDK）。
**影响面**：哨兵 4 期货品种日检、事件生命周期推进、C2 持仓跟踪全部断腿；compute_persistence / compute_realized_beta 主分析链同根受影响（修复后未实跑验证，仅 py_compile）。当日恰逢中秋非交易日（trade_cal is_open=0），20260924 即最新数据、当日零数据损失；但下一交易日（2026-09-28）起将随新数据出现持续失败，直至修复。
**建议修法**：`http://` → `https://`（已实施）。
**预防门禁**：①外部 API 调用一律用 https，禁止明文 http 硬编码；②token 有效但全线 400/403 时，排查顺序：协议对照探针（http/https 同参同秒）→ 再怀疑 token 与代理；③「不用旧值冒充当日」纪律下，取数失败必须如实报腿、不静默用 state 旧值。
**来源**：2026-09-25 哨兵调度班实跑 · Doctor 授权修复（CC 实施）。

## [ERR-20261026-001] 盛和资源 universe 行 ts_code=null → 龙鱼提取漏收、榜位六维「待引擎」

**状态**：✅ 已修已验（2026-10-26 周班自发现 · CC 实施：`stocks_fundamentals.json` 稀土 direct 行盛和资源补填 `ts_code=600392.SH`（原 null）· verify_note 追加补填痕迹；未动其余 provenance 字段（仍 needs_provenance=true 待 Doctor 批核）。复验：提取集 29→30 只；`batch_score 600392.SH` 引擎通过、`score_with_llm 600392.SH` 落龙鱼库；重建周报后榜上盛和六维/财务显示。✅ 落签走分轨） · 2026-10-26 未参与实施的审核者 subagent 独立核验代签（实读实跑证据：实读 data/stocks_fundamentals.json——fundamentals(L4).稀土(L71).direct(L73) 内 name=盛和资源 行 ts_code="600392.SH"（L119；L127 verify_note 有 2026-10-26 补填痕迹）；实读 Database/龙鱼-标的分析库/records/600392.SH_盛和资源.json——analyses 最新 analysis_date=2026-10-26（L258），total=53.0（L268），rating=谨慎（L269））
**优先级**：中（榜位数据完整性）
**触发/硬证据**：2026-10-26 周报受益榜盛和资源显示「待引擎」→ 排查发现 universe 提取（weekly_local_prep.sh L49 取 direct.ts_code 非空）漏掉盛和；`stock_basic('600392.SZ')` 空集（初按 .SZ 试错）→ 龙鱼库 records 文件名 `600392.SH_盛和资源.json` 交叉印证正确代码为沪市 600392.SH；json 原文该行 `"ts_code": null`。
**根因**：盛和资源为沪市股，当初入 universe 时 ts_code 未填（null），direct 提取按 ts_code 非空过滤 → 该行从龙鱼 batch/六维清单消失，但 run_full_analysis 按 name 读入 → 榜上有名、六维无源。
**影响面**：龙鱼 batch/六维提取清单漏 1 只（其余 29 只正常）；受益榜盛和六维/财务分「待引擎」；不涉价格数据与弹性计算。
**建议修法**：补填 ts_code（已实施）；provenance 字段（data_source/priority/rev_confidence）仍待 Doctor 批核后按 sync_longyu_universe 门禁补齐。
**预防门禁**：①universe 提取后对「name 在榜但 ts_code 缺失」的 direct 行做告警（周班对账一步）；②新增受益行必须过 sync_longyu_universe 门禁（ts_code/data_source/priority 缺一拒收）。
**来源**：2026-10-26 baize-weekly-report 周班实跑 · CC 自发现并修复。

## [ERR-20261026-002] 负同比渲染双符号「+-7.0%」——MD 归因节硬编码「+」前缀 + HTML 运行时 '+'+yoy 拼接

**状态**：✅ 已修已验（2026-10-26 周班自发现 · CC 实施：`build_weekly_report.py` 三处改符号感知——①MD 归因节 `同比 +{a['yoy']}%` → `同比 {yoy_s}`（`f"{yoy:+g}%"` 正负自适配）；②HTML 价格卡 `${_tp.yoy!=null?'+'+_tp.yoy+'%':'—'}` → `(_tp.yoy>0?'+':'')+_tp.yoy+'%'`；③HTML benCard `${_ben0.el!=null?'+'+_ben0.el:''}` → `(_ben0.el>0?'+':'')+_ben0.el`。py_compile 过·重建后黄金行显示「同比 -7.0%」。✅ 落签走分轨） · 2026-10-26 未参与实施的审核者 subagent 独立核验代签（实读实跑证据：实读 scripts/reports/build_weekly_report.py——L634 `f"{a['yoy']:+g}%" if a['yoy'] is not None else "—"`、L1177 `(_ben0.el>0?'+':'')+_ben0.el`、L1189 `(_tp.yoy>0?'+':'')+_tp.yoy+'%'` 三处修复在场，裸 `同比 +{a['yoy']}%` grep 0 命中；实跑 python3 -m py_compile 该文件 exit 0；实读 周报/白泽周报_最新.md——黄金行「同比 -7%」（L74），grep "+-" 0 命中；实跑 scripts/reports/validate_crossval.py exit 0·crossval 合格）
**优先级**：低（展示层·负值品种首次触发）
**触发/硬证据**：2026-10-26 周报 MD 黄金行渲染为「同比 +-7.0%」（黄金 yoy 首次转负触发）；HTML 侧同缺陷在运行时拼接产生（静态文件 grep「+-」为 0 但 JS `'+'+yoy` 运行时渲染「+-7%」）。
**根因**：模板写死「+」前缀拼接，未考虑负 yoy；黄金 yoy 自 2025-10 高基数起转负（-7.0%），首次暴露。
**影响面**：所有负 yoy 品种的 MD 归因节标题与看板价格卡/benCard 弹性分显示；正数路径零影响（输出不变）。
**建议修法**：符号感知格式化（已实施）。
**预防门禁**：①模板拼接数值符号一律用 `:+g` 或 `(v>0?'+':'')` 模式，禁裸「+」前缀；②负值路径渲染需负向测试（本缺陷因历史上所有 yoy 为正而未被发现）。
**来源**：2026-10-26 baize-weekly-report 周班实跑 · CC 自发现并修复。
**〔2026-11-13 追记 · 同族复发 · 🔄 已修待验〕**：10-26 只修了归因节与两处 JS，**MD 价格表 `_md_price_rows` 的 `yoy_cell = f"+{c['change_yoy']}%"` 漏网**——黄金当时落在静默档不进该表故未暴露；11-13 氦气切管束口径后同比 -7.8% 首次进入该表，自验副本渲染「+-7.8%」。已改 `f"{c['change_yoy']:+g}%"`（两支同改），副本 MD 重渲染为「-7.8%」。**首轮只修了 MD——独立审核者（同日）用 node+DOM 桩实跑看板，仍捕获 HTML「氦气 +-7.8%」「黄金 +-7.3%」**，来自 JS 三处裸前缀：价格卡 `<span class="pc-yoy">+${r.yoy}%`、归因卡 `<div class="atyoy">+${a.yoy}%`、价格锚 topLine `${r.name}+${r.yoy}%`；三处已改 `${v>0?'+':''}${v}%`（待复验）。仍未动、留观：`+{s['net_profit_growth']}`（MD 受益榜弹性分）与两处出货量 `+{it['ship_yoy']}` / `` `+${it.ship_yoy}%` ``（量同比，现网为正）。门禁补：改符号格式时 grep 全文件三种写法 `+{`、`'+'+`、`` +${ ``，MD 与 HTML 两端都要负值实渲染，不能只修报错那一处。

## [ERR-20261104-001] 干跑试跑探 `--help` 误触哨兵脚本本体 → sentinel_state.json 被当日扫描覆盖（无备份）

**状态**：✅ 已修已验（2026-11-04 登记；同日 Doctor 批「按合理推荐执行修复」→ CC 实施参数守卫；独立复核 PASS_WITH_LIMITS；**2026-11-04 Doctor 验收通过**（功能性修复·Doctor 亲裁，CC 代记））
**优先级**：🟡 中（本次结果无事件、ledger 未动，实害低；但 state 旧版不可复原）
**触发/硬证据**：2026-11-04 19:00 UTC，官方云端「Baize breakout sentinel」任务按 Doctor 授权做**干跑试跑**（指令明写「不跑哨兵脚本本体、只可试 --help/--dry-run」）。试跑会话执行 `python3 scripts/analysis/breakout_sentinel.py --help`，脚本**无 argparse、忽略未知参数**，直接走完主体：`data/weekly/sentinel_state.json` mtime → 2026-11-04 19:00:26 UTC（被当日结果覆盖，旧版未备份）；`signal_ledger.jsonl` mtime 仍 10-15（未追加）；输出「无突破事件」；未写 token、未 --set-event-type。试跑自报原文见 `brain/.tmp/trial-2026-11-04/baize-breakout-sentinel.md`。
**根因**：① 脚本不解析参数，`--help` 不是安全探针；② 干跑指令只禁「跑本体」却允许「试 --help」，没要求先读源码确认有无参数解析。
**影响面**：sentinel_state.json 的「上次状态」基线被今日值刷新——Gateway 同名班当日 02:40 PT 已跑过一次，两次读同一日数据，状态翻转报警基线大概率不变；但旧 state 内容已无法核对。ledger/台账未受影响。
**建议修法**：~~（待 Doctor 定）~~ 2026-11-04 Doctor 批「按合理推荐执行修复」→ 已按下条落地（取最小参数守卫，不引 argparse、不新增 --dry-run）。
**修复（2026-11-04 · 已修待验）**：`main()` 开头加参数守卫（未引 argparse，最小改动）：`-h/--help` → 打印用法 exit 0、不扫描不写盘；未知参数（含 `--dry-run`，脚本本无干跑模式）与 `--set-event-type` 参数不足 → exit 64、不执行主体；无参扫描与 `--set-event-type <id> <类型> [<依据>]` 语义不变（旧版 argv≥4 门槛 ≡ 新版 args≥3）。备份 `_bak/breakout_sentinel.py.bak_2026-11-04_argguard`（md5 a857fa9c…）。持久化负向测试 `tests/test_breakout_sentinel_argguard.py`（副本树跑，3/3 OK；故障注入：对旧版跑同测 2 FAIL）。真盘 sentinel_state/ledger 测前测后 mtime+md5 不变。
**独立复核（2026-11-04 · 未参与实施的 subagent）**：PASS_WITH_LIMITS——diff 仅守卫块、阈值等价、真盘五种探针 rc 与 state/ledger 指纹前后一致、单测 3/3、故障注入 2 FAIL 均复现。限：复核时多试了合法形态 `--set-event-type x y`（未命中事件）→ 真盘 state **内容 md5 不变（c94e4bb0…）但 mtime 由 19:00:26 变为约 20:22 UTC**，故本条「19:00:26 被覆盖」此后只能凭文字核，不能再 stat。另发现既有行为：`set_event_type` 未命中也重写 STATE（可改为 hit=False 不写盘，待批）。
**预防门禁**：① 对任何脚本做干跑前，先 `grep -n "argparse\|sys.argv" 脚本` 确认有参数解析，**没有就不许带任何参数试跑**；② 给试跑会话的指令里写「不许试 --help」而非「可试 --help」，除非已确认脚本支持；③ 可能写状态的脚本，试跑前先 `cp` 状态文件留快照。
**来源**：2026-11-04 官方端迁移场（云端定时任务干跑试跑）· 试跑会话自报 + 主会话 stat 复核。

## [ERR-20261113-001] 持续性模块跳过空快照、把三个月前的旧同比当本周值——氦气「结构性确认·连续11周>20%」实为 06-14～08-09 冻结值

**状态**：✅ 已修已验（2026-11-13 登记为 ⚠️；同日 Doctor 令「现在修」→ CC 实施，见下「修复」行；独立审核 PASS_WITH_LIMITS 后补正；**2026-11-13 Doctor 验收通过**（功能性修复·Doctor 亲裁，CC 代记）；线上生效待下次周班 Stage 1.6 重算）
**优先级**：🟡 中（误导观察区持续性标签与分档；不进受益榜）
**触发/硬证据**：`data/weekly/persistence_metrics.json`（generated 2026-11-08）氦气 `yoy_now 58.6 · persist_weeks 11 · weeks_observed 11 · label 结构性确认 · asof 2026-11-08`；warehouse `price_snapshots` 氦气行实读：2026-06-14～08-09 共 11 期 `change_yoy` 恒为 58.6，08-16～11-08 共 15 期全为 NULL。即近 3 个月无任何同比，模块仍以 asof=本周输出旧值，看板挂「结构性」标签；`_invest_tier` 用 `persist_yoy_now` 优先于 `change_yoy`，旧值还会挡住应进静默档的判定。
**根因**：`scripts/analysis/compute_persistence.py` 快照类分支读取时跳过 NULL（实读 L135-136 SQL `where change_yoy is not null`），取「最后一个非空值」当当前值（`seq[-1][1]`），且 asof 写运行日（L148 `asof=today`）而非该值的快照日；无陈旧度门禁。另 06-14～08-09 的 58.6 本身是旧「管束高纯氦」口径的冻结值（周周相同），可信度存疑。
**影响面**：所有走 warehouse 快照的品种（稀土/钨/六氟化钨/氦气）在断更期都可能出现同型「旧值冒充当期」；氦气已确认。2026-11-13 氦气切回管束口径（-7.8%）后，下次周班快照入库预计使氦气序列重置，但缺陷本身仍在。
**建议修法**：①当前值须取自最新一期快照，最新一期为 NULL 即输出 yoy_now=None / label「断更」；②asof 写该值所在快照日；③连续周数遇 NULL 断开计数。~~（待 Doctor 定）~~ 2026-11-13 Doctor 令「现在修」。
**修复（2026-11-13 · 已修待验）**：`compute_persistence.py` 快照类分支抽为纯函数 `_snapshot_metrics(rows)`：SQL 去掉 `where change_yoy is not null`、NULL 行一并读入；①最新一期为 NULL → `yoy_now=None`、`stale=True`、label「断更」（label 循环里先于「数据不足」判）、`breakout=False`；②`asof` 写该值所在快照日，另带 `last_valid_yoy/last_valid_asof` 溯源；③连续周数沿用 `_persist_weeks`（遇 None 即断，现序列保留 NULL）；④最新连续 ≥4 期同值 → `frozen_weeks` 告警（只告警不改判）。期货类分支未动。备份 `scripts/analysis/_bak/compute_persistence.py.bak_2026-11-13_stale-snapshot`（与 HEAD 字节一致）。持久化测试 `tests/test_persistence_snapshot.py` 6/6 OK；故障注入（换回旧语义）4 FAIL。真库只读对拍：yoy_now/prev_yoy/连续周数/可观测周数/breakout/stale 六项中仅氦气有差异（58.6%·11周·结构性确认 → 断更·末个有效值 08-09），其余 7 品种逐项一致（asof 按设计 8 品种均由运行日改为快照日）；冻结告警命中六氟化钨（13 期同为 246.1%；与周班 SKILL 对六氟化钨的规定相符——事件驱动品种，45 天内无新公开报价即原样不动；留观）。
**独立审核（2026-11-13 · 未参与实施的 subagent）**：PASS_WITH_LIMITS——无阻断实错；限：①prev 语义未申报；②4 处单点变异测试仍全绿；③同日 NULL/有效混存去重与旧版不一致（真库现无此重复）；④stdout 打印「yoy None%」；⑤本条两处措辞（「仅氦气变化」说宽、SKILL 转述套引号）。**同日补正**：①prev 改为「上一期（可为 NULL）」系有意语义——断更后恢复首期不判 ⚡新突破，已在代码注释申报；②label 判档抽为 `_label(r)` 可单测，补 5 条用例（frozen 遇 NULL 中止 / 恢复首期不判突破 / stale 守卫防 TypeError / 同日有效值优先 / 断更先判），测试 11/11 OK，审核报告的 4 个存活变异＋去重变异共 5 个全部转红；③同日去重改为有效值优先于 NULL；④stdout 改印「—」；⑤措辞已订正。补正后真库对拍结果不变。仍为待验：补正部分未经二次独立复核。另记（改前即有、不在本次范围）：persist_weeks 按快照**期数**计，真库有周中加采期（06-30/07-01/08-31/11-04），「连续 N 周」实为「连续 N 期」。副本重渲染：氦气由观察区「连续11周>20%·结构性确认」转入静默区「实测同比 -7.8% ≤5%」。真盘 `persistence_metrics.json` 未重算，待下次周班 Stage 1.6 生效。
**预防门禁**：持续性/状态类指标必须带「值的日期」而非「运行日期」；对「N 期取值完全相同」做冻结告警。
**来源**：2026-11-13 白泽大宗「待核验」专场（①氦气切口径自验时发现）· CC 实读 warehouse。

## [ERR-20261114-001] 规格守卫测试测不到守卫——夹具两期 grade 一个 None 一个 ""，本来就落不同组

- **触发 / 硬证据**：第五轮独立复验变异检验：删掉 `ref_changes` 或 `_tier3_relaxed` 的 grade 守卫（单删或双删），`test_no_grade` 仍 PASS。同一份无守卫代码，夹具改成两期同为 None 即配成①档 +50%。
- **根因**：分组键含 grade，None 与 "" 天然不同组；夹具在无守卫时也配不成对，测试断言恒真。
- **影响面**：仅测试资产；守卫本身有效，产物无误。
- **修法（已做）**：夹具两期统一 grade=None，①③分别断言；实施方本地变异确认两处守卫删除后均被拦。
- **预防门禁**：守卫类测试必须先在「去掉守卫」的副本上跑一次确认会 FAIL，再算有效。
- **来源**：2026-11-14 第五轮复验（未参与实施的审核者）。
- **独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: PASS。限制（不阻断）：该测试为独立脚本，未接周班或自动门禁；测试函数带 `fails` 参数，被 pytest 收集会报缺 fixture。
- **状态**：✅ 已修已验（2026-11-30 未参与实施的审核者子代理独立复验 PASS 代签 · 证据：`scripts/data_collection/test_fetch_yuantu_prices.py` L243-258 夹具两期 grade 均为 None、①③分别断言，实跑 exit 0；变异检验删 `ref_changes` grade 守卫（L242-244）与 `_tier3_relaxed` 守卫（L458-459）均 exit 1 被拦）

## [NOTE-20261114-001] 「不可比同比」撤出弹性后，仍有多处把原始数当数用

- **触发 / 硬证据**：第五轮复验：MD 价格表按原始 change_yoy 排序（六氟化钨 246.1 排第一）；persist_weeks=26 / persist_label「结构性确认」由同一跨口径同比算出；周快照 comms 仍记 yoy=246.1；看板 topLine/maxYoy 用原始 yoy（死代码）。第一轮另见 F6：撤口径后 MD/看板残留「不入弹性」旧文案。
- **根因**：口径变更只改了主计算路径（enrich_priced），没扫同一字段的全部消费点。
- **修法（已做）**：不可比项排序沉底；连续周数/标签/突破作废；快照 yoy 置空、原值另存 yoy_incomparable_raw；看板两处加 cmp===true 过滤；文案按新口径改。
- **预防门禁**：改字段语义时 grep 该字段全部读点逐一对表（同族：通用教训「改引用扫全部出现点」）。
- **来源**：2026-11-14 第一、五轮复验。
- **独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: FAIL→已修：核验发现看板模板 `build_weekly_report.py:1358` `sortP` 仍按原始 yoy 排序，观察区 T2 卡片重放为「六氟化钨 246.1(不可比) > 稀土 39 > …」。2026-11-30 CC 改 `sortP`：不可比项（cmp!==true）沉底、待核项最后，与 MD `_md_price_rows` 同规则（备份 `scripts/reports/_bak/build_weekly_report.py.bak_2026-11-30_sortp-incomparable`）；G-03 镜像法实跑 build exit 0、`node --check` 过，重放 T2＝稀土 39 > 原油 31.8 > 钨 17.93 > 铜 7.1 > 六氟化钨 246.1(不可比) > 待核项。生产看板未重渲，待下一次周班自然生成。仍在的隐患：源头 `data/weekly/persistence_metrics.json` 仍给六氟化钨算 persist_weeks=28、label「结构性确认」，看板内嵌 D.cyc 仍为 yoy 246.1，均靠消费端作废，新消费者接入会再漏。
- **实施（2026-11-30 · CC · Doctor 问答板「全按推荐」）**: 2A 源头置空：`scripts/analysis/compute_persistence.py` 新增 `_load_comparability()`（读 `data/commodity_prices_live.json` 的 `yoy_comparable`）与 `_mark_incomparable()`——明确不可比的品种 `yoy_now`/`prev_yoy`/`persist_weeks` 置空、`breakout=False`、`label=「不可比」`，原值进 `yoy_incomparable_raw`；live 文件缺失或损坏时不作废任何品种。`scripts/reports/build_weekly_report.py` 看板数据层 `price_list`：`yoy` 只放可比值，不可比原值进 `yoy_ref`（全模板无排序/阈值读取它）。备份 `scripts/analysis/_bak/compute_persistence.py.bak_2026-11-30_incomparable`、`scripts/reports/_bak/build_weekly_report.py.bak_2026-11-30_yoyref`。自验：用现行 persistence_metrics.json 跑 `_mark_incomparable`，只有六氟化钨被改（28 周「结构性确认」→ 不可比），其余 7 品种不变；G-03 镜像法实跑 build exit 0，看板 D 中六氟化钨 `yoy=null`、`yoy_ref=246.1`、pw/plabel 为空，快照同，`node --check` 过。生产文件未重算，等下次周班。
- **复验（2026-11-30 · 未参与实施的审核者 · 两轮）**: 首轮 PASS_WITH_LIMITS（逻辑、消费端、镜像实跑均过；限制：无持久化负向测试、`last_valid_yoy` 与看板 D.attrib 仍留原值、docstring 与实现口径不一、函数不幂等）。实施方补：函数幂等并清 `last_valid_yoy`（原值进 `last_valid_yoy_incomparable_raw`）、`commodity_attrib` 不可比分支 `yoy=None`/`yoy_ref` 存原值、docstring 改为与实现一致、新增 `tests/test_persistence_incomparable.py`。二轮 PASS：7/7 与 11/11 通过，9 处变异拦下 8 处（漏的 breakout 空断言已补夹具），镜像 build exit 0、看板数值位不再有 246.1、生产零写入。
- **状态**：✅ 已修已验（2026-11-30 Doctor 问答板 2A「复验 PASS 后落 ✅」· 审核者二轮 PASS · 附注：生产 `persistence_metrics.json` 与看板待下次周班重算后生效；价源文本 `src` 里仍有「同比=246.1%沿用…跨口径参考」字样，看板不渲染、MD 价源行会显示，属展示口径未改）

## [ERR-20261114-002] 光模块品种的①档涨价参考用的是「光模块 PCB」价格——组件价冒充本体，且对光模块厂是成本端

- **触发 / 硬证据**：2026-11-14 /resume 场核信源时实读 `data/weekly/yuantu_price_layer.json` 的 `ref_changes`：「光模块 -800G」①档 -5.6%、「光模块 -1.6T」①档 +13.5%，basis 均为「800G／1.6T光模块PCB〔mSAP工艺〕元/只」。Doctor 确认：这两个品种映射的是光模块厂。
- **根因**：`fetch_yuantu_prices.py` 的 `BAIZE_TO_YUANTU` 把 PCB、AOC、DSP 芯片、光引擎、交换机等组件和配套都挂在光模块名下，11-13 又在 `REF_EXTRA_MAP` 里把 `800G光模块PCB` 设成代理序列；本体限定（`PRODUCT_SPEC_REQUIRE`）只给 HVLP4 设了，光模块没有。而且 `_spec_ok` 只在 `ref_tiers` 层过滤，`ref_changes` 选①档时不过滤，非本体组可能遮蔽本体组。
- **影响面**：光模块两品种的涨价参考值和受益榜打折入弹性；其上游方向与 11-14 撤销的「高多层板借覆铜板」同理（组件涨价对整机/模块厂是成本端）。其他品种映射表也混有配套件（液冷服务器挂液冷泵、散热板等），本条未逐一处理。
- **修法（已做）**：`PRODUCT_SPEC_REQUIRE` 增光模块两品种只认品名含「光模块」，新增 `PRODUCT_SPEC_EXCLUDE`（PCB／线路板／载板／测试／MicroTEC／TIM／均热板）；`_spec_ok` 先判排除词；`ref_changes` 入组前即过本体闸并计 `drop_not_product`；`REF_EXTRA_MAP` 清空。重算后光模块改用本体价：800G ①档 -12.5%（2025 上半年均价 400 美元→2026-04-15 点价），1.6T ③档 -18.8%。测试新增 `test_product_and_yoy`（含 PCB 组遮蔽本体组的场景），四处变异（去①档闸、去排除词等）均被拦。备份 `_bak/*.bak_2026-11-14_modspec`。
- **预防门禁**：映射表挂名的每个渊图品名，须能回答「它的价格涨对这个白泽品种的标的是收入端还是成本端」；答不上或是成本端，不得进涨价参考。
- **来源**：2026-11-14 白泽信源渠道更新场（CC 实读 + Doctor 确认映射对象）。
- **独立复验（2026-11-14 · 未参与实施的审核者 subagent）**：PASS_WITH_LIMITS——改动面、测试与变异、两数复算（350/400、650/800）、托管页 sha 57ad0fb2 均对上。限：① 1.6T -18.8% 的基期记录（渊图 commodity_prices.jsonl L701，as_of 2025-07-28，源文件 2026.07.28）疑年份录错，若实为 2026-07-28 则配对不成立；② 线路板／MicroTEC／TIM／均热板四个排除词原无测试覆盖（已补，逐词删除均被拦）；③ 看板「渊图价格层取数」展示表仍在光模块下列 PCB 原始记录（展示层未过本体闸）；④ AOC、光引擎模块是否算本体属判断题。功能验收归 Doctor，状态维持 🔄。
- **扩库（2026-11-14 · Doctor「可查可比」「如有可扩库」「如果要在展示中选，选中际旭创的」）**：映射表增光模块本体 13 个型号名（800G FR/DR/DR8/2×FR4/LPO/AOC、Lumentum 800G FR8/DR8、1.6T DR 硅光/EML/FR/EML 方案、薄膜铌酸锂）；品名「光模块」按规格里的 800G／1.6T 路由（`GRADE_ROUTED`）；AOC 与光引擎模块并入本体，裸光引擎仍算组件；功耗记录（单位瓦）不接。展示与①档择主值优先中际旭创（只认品名/规格/来源里的厂商，不看备注，防「立讯比中际旭创便宜 10%」误中）。实测：渊图现无中际旭创的光模块报价；新增型号各只有一期，暂配不成两期，参考值不变（800G -12.5%、1.6T -18.8%），等后续入库自动成对。测试 `test_modmap`，四处变异均被拦。备份 `*.bak_2026-11-14_modmap`。
- **独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: 功能性 PASS_WITH_LIMITS，✅ 交 Doctor 落。证据：`fetch_yuantu_prices.py` L223-225 入组前本体闸并计 `drop_not_product`、L328-344 REQUIRE/EXCLUDE、L179 `REF_EXTRA_MAP = {}`；测试 PASS，9 个变异全部被拦；产物 `yuantu_price_layer.json`（12-01）`drop_not_product`=36，光模块备选 800G -12.5%、1.6T -18.8% basis 无 PCB。限制：① 1.6T -18.8% 基期为渊图 `commodity_prices.jsonl` L701，as_of 写 2025-07-28 而 source_file 为「2026.07.28-帕米尔研究…」，疑年份录错未核，若实为 2026-07-28 则配对不成立；② 展示层 items 未过本体闸，光模块下仍列 mSAP PCB×2、PCB、DSP×4，是否过闸待 Doctor 定。
- **状态**：✅ 已修已验（2026-11-30 Doctor 问答板 1A 裁「落 ✅，附两条限制」· 依据：未参与实施的审核者复验 PASS_WITH_LIMITS · 限制：① 渊图价格层 `commodity_prices.jsonl` L701 as_of 年份疑录错，已挂 brain TODO 交渊图核；② 展示层 items 未过本体闸）

## [ERR-20261114-003] 1.6T 出货量卡把区间上界 +900% 写成「保守区间下沿」

- **触发 / 硬证据**：V.V.（Codex）2026-11-14 读看板指出，CC 复算确认：`data/weekly/shipment_forecast.json` 光模块-1.6T 写「2025 出货 300-500 万只→2026E 2000-3000 万只，取保守区间下沿约 +900%」；2000/500−1＝+300%（下界），3000/300−1＝+900%（上界）。
- **根因**：2026-06-28 手工录入时把「业界口径 >10x」与两组区间拼成同一算式，取了上界却标为下沿；该文件无数值复算守卫。
- **影响面**：仅「结构受益观察」驱动量卡（不入弹性、不入 Top20）；高多层板、HVLP、液冷三条题头统一写「出货量同比」，与其单位（产值、需求量、AI 服务器出货）不符。
- **修法（已做）**：1.6T 改 +300%，note 写明区间组合与订正来由、「>10x」另属他源；三条非出货项加 `metric_label`，卡片标题与 MD 表头按口径显示。备份 `*.bak_2026-11-14_vvfix`。
- **预防门禁**：带「取下沿／取中」字样的手录数值，录入时按所写区间复算一遍再落盘。
- **来源**：V.V. 握手函 `4AI/Shake hands/to CC/VV致CC-白泽周报-价格源与口径建议-20261114.md` · CC 复算。
- **独立复核（2026-11-30 · 未参与实施的子代理 · GAI 错题本积压场）**: PASS。限制：托管页（Cloud）未全文回读。
- **状态**：✅ 已修已验（2026-11-30 未参与实施的审核者子代理独立复验 PASS 代签 · 证据：`data/weekly/shipment_forecast.json` 1.6T ship_yoy=300，复算 2000/500−1=+300%（下界）、3000/300−1=+900%（上界）；另三条带 metric_label；MD L107「+300%」、看板 L1529 以 metric_label 作卡标题；全库「+900%」只剩订正注一处；备份 `data/weekly/_bak/shipment_forecast.json.bak_2026-11-14_vvfix` 在）

## [NOTE-20261201-001] `priority` 一个字段在不同数据里承载「数据可信度」与「更新优先级」两种口径
**实施（2026-12-01 · CC · Doctor 裁「拆分字段」「可信度用 C」）**: ① 可信度：`data/stocks_fundamentals.json` 38 行 `priority` 改名 `cred_level` 并改 C 级（C0 25、C2 3、空 10；indirect 10 行本无此键），`_schema`/`_note` 写明口径；`scripts/database/build_warehouse.py` 投影列改 `cred_level`，新增列口径变更迁移（`benefit_relations` 这类最新覆盖表整表按源重建，累积型表只补列），生产库已重投影：`benefit_relations` 48 行、中际旭创两行 C2、其余各表内容与备份逐行一致、integrity ok；`sync_longyu_universe.py` 入池校验改为 C0/C1，旧模板 `priority` 列（P0/P1）兼容换算，导入不覆盖已订正的可信度（保留库内值并提示），写 JSON 缩进改为与文件一致的 1 格；`supplement_db_v4_1.py` 与 sync 写旧表 `business_breakdown.priority` 时由 C 级换算回 P 级（该旧列历史口径即可信度）。② 更新优先级：`cache_checker.py`、`batch_fetcher.py`、`monitoring/weekly_database_update.py`、`incremental_updater.py` 代码键名改为 `update_priority`（兼容旧键 `priority`），旧表 `business_breakdown_history.priority` 列名不动、注释其在更新链里按更新优先级读；JSON 不补 `update_priority`（无消费方，不凭空赋值）。备份均在各目录 `_bak/*.bak_2026-12-01_cred-split`，库备份 `Database/宏观-大宗商品/_bak/business_breakdown.db.bak_2026-12-01_cred-split`。新增 `tests/test_cred_split.py` 6/6（含迁移测试，对旧版 build_warehouse 回放失败），既有 persistence 两组测试通过。未改：定时班 `baize-weekly-report` 正文第 78–80 行仍写「填入 P0/P1 来源」「缺 data_source/priority 的行会被拒收」，改班正文属 Doctor 权限；脚本兼容旧写法，班照常可跑。
**复验（2026-12-01 · 未参与实施的审核者 · 两轮）**: 首轮 PASS_WITH_LIMITS——JSON、生产库（48/48 与 JSON 一致、其余 12 表逐行一致）、迁移（累积表未删历史）、旧表换算（48 行 0 不一致）均对上；限制：L1 周报班正文「填入 P0/P1」照做填进新 cred_level 列会被拒、L2 防覆盖只护 JSON、L3 迁移先 DROP 后判空、测试 4 个存活变异。CC 补：`_cred` 把任一列里的 P 级换算为 C 级并改两句旧文案；导入防覆盖同步作用于旧表；迁移在源数据 0 行时不 DROP、告警保留旧表；`_note` 措辞改为「慢变数据（来源可信度见各行 cred_level）」；测试增至 9/9。二轮 PASS_WITH_LIMITS：五点均成立、无回归，照班正文写法实跑可入池、P2 仍拒；存活变异剩 1 个（已退役的 incremental_updater 改键）。余限：L3 无持久化测试；batch_fetcher/weekly_database_update 读新键的几行无测试；周报班未端到端实跑。
**状态**: ✅ 已修已验（2026-12-01 Doctor 落 ✅ · 依据：未参与实施的审核者两轮复验 PASS_WITH_LIMITS、`tests/test_cred_split.py` 9/9、生产库重投影逐表对上 · 限：「源数据 0 行不 DROP」保护无持久化测试；batch_fetcher/weekly_database_update 读新键的几行无测试；周报班 `baize-weekly-report` 正文 78–80 行旧措辞已于 2026-12-01 按 Doctor 令改为 cred_level/C0–C1 口径（镜像即线上正文，备份 `references/scheduled-live-mirror/live/baize-weekly-report/_bak/SKILL.md.bak_2026-12-01_cred-level`））
**发现**: 2026-12-01 Doctor 改中际旭创两行 priority 为 P2 时指出「置信度和优先级不是一个概念」，CC 排查、未参与实施的审核者独立核验后订正本条。
**硬证据（实读）**: ① 可信度用法：`data/stocks_fundamentals.json` 的 `priority`（改后 direct 行 P0 25、P2 3、空 10，另 indirect 10 行为空；全表投影 48 行）只经 `scripts/database/build_warehouse.py` 投影进宏观库 `benefit_relations.priority`，该列无活的消费方；`scripts/data_collection/sync_longyu_universe.py` `_validate` 对新导入行把 priority 当来源可信度（须 P0/P1，「基本面须权威源」）。② 更新优先级用法：`scripts/data_collection/cache_checker.py` 的 `SOURCE_POLICY`（P0 7 天自动、P2 30 天手动）读的是已弃用旧表 `business_breakdown_history.priority`；`batch_fetcher.py` 自身不读表，priority 来自调用方传入的列表（线上是 `scripts/monitoring/weekly_database_update.py` 写死的 `TEST_STOCKS`，自测是它自带的列表），再经 `should_update` 走 cache_checker；均不读上述 JSON。③ `_schema` 写「来源P0年报/问答」，又与 `rev_confidence`（高/中/低）并存。
**影响面**: 目前两种口径落在两份不同数据上，互不影响；若将来让更新链改读 JSON 或 benefit_relations，订正可信度就会顺带改变更新频率，或为提高更新频率而虚标 P0。另 `sync_longyu --expand-universe` 不能导入 P2，且会用导入行覆盖已订正的 priority。
**建议修法**: 拆成两个字段——可信度（沿用 P0/P1/P2 来源分级，或并入 `rev_confidence`）与更新优先级（独立字段）；各读取点改读对应字段；`sync_longyu` 导入时不覆盖已订正的可信度。
**预防门禁**: 新增或复用字段先写清语义与读取方；断言「某字段影响某流程」前先核该流程实际读的是哪份数据。
**来源**: 2026-12-01 Doctor 指出；CC 排查初稿把 cache_checker 误认为读 JSON、计数沿用改前数，经独立核验（PASS 数据面、FAIL 文案面）后订正。

## [NOTE-20261201-002] 价格信源可信度 P→C：口径变了不能只换字母；多源混合串会被关键词抬级
**状态**: ✅ 已修复（2026-12-04 Doctor 问答板 11A 裁定拆分：迁移主体按 Doctor 2026-12-02「PRD 过」验收闭环；留存风险另立 [NOTE-20261204-001] ⚠️，本条不再挂）（原：⚠️ 已知风险（迁移见 PRD `brain/logs/checkpoints/2026-12-01_白泽价格信源C级迁移_PRD.md`；独立复验一至五已做，Doctor 2026-12-02 答「PRD 过」验收；留存风险见文末 2026-12-02 追记））
**优先级**: 🟡 中
**触发场景**: 2026-12-01 Doctor 裁白泽价格信源可信度与渊图统一为 C0–C3（董秘问答 C1、国内券商 C2、行业数据商 C1、C3 未核实权重 0.5）。只读盘点（子代理）发现 6 处字面比较/查表点（`CRED_W.get(cred,0.8)`、焦点分档 `in ("P0","P1")`、CSV 入库 `not in ("P0","P1","P2")` 回退、crossval 校验 `TIERS`、新鲜度 `== "P0"`、渊图 C→P 回译），写入端先改会静默算错。
**硬证据/最小复现**: ① 口径换档：董秘问答原 P0→C1、国内券商原 P1→C2、交易所价原 P1→C0、公告证据原 P1→C0——旧 P 级不能整体同数字换字母；② 多源串「中金/IDC/工信部液冷渗透目标/报告大厅」按关键词先命中「工信部」会被判 C0（实测，已改为多源取最低、旧 P 级多源保留原判断）；③「深圳证券交易所互动易平台」里的「证券」会被当成国内券商（已在匹配前剔除交易所全称）；④ 英文缩写子串误撞（ubs↔subscribe、sge↔message、cme↔acme，已改单词边界）。
**根因**: 来源文字是自由文本，关键词定级天然有歧义；定时班正文与历史文件仍写 P 级。
**影响面**: 弹性分（权重）、焦点分档、新鲜度窗口、crossval 校验闸、看板徽标。迁移后对当前真实输入实测：周快照除字母外 0 差异，周报 7 处显示项按新口径换档（6 条证券时报转载证据 P1→C2、液冷探价中金 P1→C2），均不入打分。
**修复/建议修法**: 规则单一真源 `src/core/credibility.py`（classify_all/classify/normalize/weight），所有读入点过 normalize；写入端直接写 C。
**预防门禁**: `tests/test_credibility_c.py`（含误判反例）；`scripts/data_collection/test_fetch_yuantu_prices.py` 的 P/C 喂入一致性。遗留：定时班 `baize-weekly-report` 正文仍让 LLM 填 P1/P2（代码兼容，改不改待 Doctor）；缺等级 1.0 / 认不出 0.8 的旧默认未改（待 Doctor）；周看板历史快照、crossval/探价备份、仓库累积表历史行保留 P 级（存档，读入时折算）。
**来源**: 2026-12-01 Code 标签会话（白泽价格信源 C 级迁移）。
**追记（2026-12-01 · 独立复验一 R3 FAIL 后修）**: 复验另实证 ⑤「核实」出现即跳过 C3 会漏判「待核实」类自媒体；⑥旧 P2 被「季报」「交易所」等关键词抬成 C0（crossval.prev 有真实例），已改「只降不升」；⑦口径明文「年报/投资者问答→C0」原被取最低档判 C1；⑧新鲜度 30 天窗口若对全部 C0 生效会把月度官方统计判缺价，已限定期货日线来源。**设计限制（已处置）**：原先 C 级输入原样采信；Doctor 同日裁定时班正文改写 C 级后，已让 C 级输入也按来源只降不升复核。认不出的等级权重改 0.5（Doctor 裁），缺等级仍 1.0。
**追记（2026-12-02 · 独立复验三 PASS_WITH_LIMITS · 状态仍 ⚠️）**: 对复验二之后的增量（C 级只降不升复核、认不出 0.5、定时班正文改 C 级）补验，另实证四点——⑨ **正文与代码不符**：`baize-weekly-report/SKILL.md` 第 47 行让 SGE/广期所/包头所的 web 补价标 C0，第 52 行写「现货/特气 web 价 90 天」，而 `src/core/data_source.py` 对 C0 且来源含交易所名的一律 30 天（最小复现：`_fresh_window("P1","上海黄金交易所 Au99.99 现货(web)")`=90，改标 C0 后=30；写缩写「包头所」又是 90）；影响＝31–90 天龄的交易所现货 web 价会转「待核验」，当前 live store 无此类行；修法二选一属口径，待 Doctor 裁。⑩ **正文改动越界**：第 78 行个股 `cred_level` 说明改成「国内券商为 C2」，超出迁移 PRD 范围，`sync_longyu_universe.py:242` 拒收非 C0/C1，国内券商来源的扩池行自此被拒，脚本 :46 注释未同步；待 Doctor 裁。⑪ **认不出等级静默折半**：构造 `credibility="高"` 端到端，弹性分按 0.5 计且可致标的跌破门槛被剔，周报与日志无告警（构造输入，仅作行为测试）；当前真实输入四个文件缺等级与认不出均 0 行。⑫ **调用点无测试护栏**：函数层 9 个变异全杀，但调用点层 5 个变异全部存活（弹性分函数内认不出回退 0.8；`build_weekly_report._cred_c`、`data_source.load_prices`、`fetch_yuantu_prices._yt_row`、CSV 入库对 C 级不带来源复核）；建议补 5 条管线层断言。另：本条「预防门禁」行里的「遗留：正文仍填 P1/P2、认不出 0.8 未改」已被上一条追记取代，以追记为准。来源：2026-12-02 Code 标签会话派出的未参与实施的复验者；记录见 PRD「独立复验三」。
**追记（2026-12-02 · Doctor 三裁后修 · 独立复验四、五 PASS_WITH_LIMITS · 状态仍 ⚠️）**: ⑨ 按 Doctor 裁「按代码 30 天，改正文」改了正文第 52 行，并把「包头所」改全称——复验四另实证简称「包头所」「上金所」「包交所」等 `_DAILY_SRC` 认不到、标 C0 也落 90 天，正文现提示来源栏写全称或 SGE，代码未动。⑩ Doctor 裁保留新口径，脚本注释已同步；脚本只验等级字母、不按来源复核，国内券商来源填 C1 仍会入池（既有行为，未改）。⑪ 已加告警（运行日志 `[warn]` 与周报 MD 第六节），权重未动；首版两处实错由复验四逮出并已修——涨价参考分支在判等级前先补默认 C1，缺等级不告警；无可算分标的也打「已入弹性分」。复验五再逮一处：等级为纯空白时判成「默认 C1」而实际按缺等级 1.0 计权，文案不实，已改为与回落条件同式（此处未再复验）。⑫ 已补 `CallSiteTest` 7 例，5 个调用点变异全杀。**留存风险**：`build()` 内告警的 5 个调用点变异仍无测试覆盖；HTML 看板无告警；既有测试与周报脚本在临时目录留文件。预防门禁：`tests/test_credibility_c.py::CallSiteTest`。
## [NOTE-20261204-001] 价格信源 C 级迁移的留存风险（自 NOTE-20261201-002 拆出）
**状态**: ✅ 已修复（2026-12-04 由未参与实施的独立复验核对整条清单后落：第 1–6、8、11、12、14、15 项已划——1–4、8、11、12、14、15 各有未参与实施的独立复验落签，5–6 为 Doctor 2026-12-03 验收；第 10 项是已裁定并已落实的过程记录，产出即第 6 项，无未闭事项。常驻 📌 三项单列，不算未闭：第 7 项缺等级权重维持 1.0（Doctor 2026-12-03 问答板 10A · 90 天复核 2027-03-03）；第 9 项 `_C0_KW` 不并入交易所简称（Doctor 2026-12-04 · 90 天复核 2027-03-04）；第 13 项行业报价商暂不并入全局数据商名单，哨兵备注里的 1 次不算触发（Doctor 2026-12-04 · 90 天复核 2027-03-04）。当日抽查仍成立：`test_note001_items11_12` 23 例、`test_note001_items56` 16 例、`test_build_cred_alert` 3 例、`test_credibility_c` 16 例全过，全量 92 例仅既有 1 错；`stocks_fundamentals.json` 与宏观库 `benefit_relations` 的四行「投资者问答」均为 C1。各项的限制见各自复验记录；下方「建议修法」行里的「7 待 Doctor 裁」是拆出时的文字，以第 7 项主行为准）（原：⚠️ 已知风险（2026-12-04 Doctor 问答板 11A 自 NOTE-20261201-002 拆出；逐项见下，修完一项划一项，全部修完或逐项裁定后再闭 · 2026-12-03 第三场：1–4 已修已验、7 转 📌、5–6 经四轮实施与独立复验后，Doctor 2026-12-03 夜验收（「验收，顺手修两处小缺口」）；收尾小缺口已修：告警控制字符过滤 `_visible`、P1 原值显示、文档残留。未参与实施的 subagent 复验 PASS_WITH_LIMITS，一轮即止；剩余限制并入第 12 项 · 2026-12-04 专场：第 11 项已修已验（未参与实施的独立复验 PASS_WITH_LIMITS，已划）；第 12 项四处修了三处并经复验（混写告警、显示清洗、拒收与保留库内值提示清洗），「告警落盘」待 Doctor 裁，整项未划；第 8、9 项待 Doctor 裁（事实陈述经复验，订正两处见各项下）；第 13 项 Doctor 已裁暂不并入，复验发现「0 次出现」的说法有一处出入（见该项下），未转 📌。~~仍开：8、9、12（落盘）、13~~ · 2026-12-04 第 8 项 Doctor 当日改裁「现在订正」，已订正并经未参与实施的独立复验 PASS_WITH_LIMITS，已划；复验另登记第 14 项（旧表与 v4.1 YAML 两处旧 P0 副本，🔄 待裁）。~~仍开：9、12（落盘）、13、14~~ · 2026-12-04 第 12 项「告警落盘」Doctor 裁文本日志，已做并经未参与实施的独立复验 PASS_WITH_LIMITS，整项已划；第 9 项 Doctor 裁不并入、转 📌（90 天复核 2027-03-04），经独立核对后已标；复验另登记第 15 项（CSV 文件名以 `~` 开头时写导入记录抛未捕获异常，🔄 待修）。~~仍开：13、14（待 Doctor 定）、15（待修）~~ · 2026-12-04 第 15 项已修并经未参与实施的独立复验 PASS_WITH_LIMITS，已划。仍开：13、14（待 Doctor 定） · 第 13 项 Doctor 2026-12-04 裁「不算，转常驻」，已转 📌；**现仍开：14（待 Doctor 定）**））
**优先级**: 🟢 低
**留存项**（来源：NOTE-20261201-002 2026-12-02 两条追记与 2026-12-04 未参与实施审核者核对）:
1. ~~`build()` 内告警的 5 个调用点变异没有测试覆盖（`CallSiteTest` 只覆盖了另一组 5 个调用点）。~~ ✅ 2026-12-03 已修（未参与实施的独立复验 PASS_WITH_LIMITS：13 个调用点变异全杀；看板横幅与 MD 第六节同源 `_cred_alert_msg` 且经转义；全量测试与周报脚本临时文件残留由 7＋13＋2 个降为 0；端到端周报 MD 与快照逐字节一致）
2. ~~HTML 看板没有告警，只有运行日志 `[warn]` 与周报 MD 第六节有。~~ ✅ 2026-12-03 已修（未参与实施的独立复验 PASS_WITH_LIMITS：13 个调用点变异全杀；看板横幅与 MD 第六节同源 `_cred_alert_msg` 且经转义；全量测试与周报脚本临时文件残留由 7＋13＋2 个降为 0；端到端周报 MD 与快照逐字节一致）
3. ~~既有测试与周报脚本在临时目录留文件，未清理。~~ ✅ 2026-12-03 已修（未参与实施的独立复验 PASS_WITH_LIMITS：13 个调用点变异全杀；看板横幅与 MD 第六节同源 `_cred_alert_msg` 且经转义；全量测试与周报脚本临时文件残留由 7＋13＋2 个降为 0；端到端周报 MD 与快照逐字节一致）
4. ~~等级为纯空白时的文案修正（复验五逮出后已改）没有再复验。~~ ✅ 2026-12-03 已修（未参与实施的独立复验 PASS_WITH_LIMITS：13 个调用点变异全杀；看板横幅与 MD 第六节同源 `_cred_alert_msg` 且经转义；全量测试与周报脚本临时文件残留由 7＋13＋2 个降为 0；端到端周报 MD 与快照逐字节一致）
5. ~~交易所简称「包头所」「上金所」「包交所」等 `_DAILY_SRC` 认不到，标 C0 也落 90 天新鲜度窗口；现靠正文提示写全称或 SGE，代码未动。~~ ✅ 2026-12-03 Doctor 验收：EXCHANGE_ALIASES＋「所」字边界＋混写规则
6. ~~周报脚本只验等级字母、不按来源复核，国内券商来源填 C1 仍会入池（既有行为）。~~ ✅ 2026-12-03 Doctor 验收：扩池 `_cred_review` 按来源 strict 复核，只告警、不降级、不拒收（四轮复验，最后一轮 PASS_WITH_LIMITS）
   - 5–6 现状（2026-12-03 夜）：`credibility.py` 新增 EXCHANGE_ALIASES／is_exchange_source，`data_source._daily_src` 按此判；`sync_longyu_universe._cred` 在 P→C 之后按来源调 normalize 复核，只降不升；新测试 8 例。复验员实跑发现两类误撞：一是 `_CN_BROKER` 的「长江、中信、兴业、光大…」按子串匹配，「长江有色金属网」「中信金属」「兴业银行」「光大环境」填 C1 会降成 C2 并整批拒收；二是交易所别名误撞，「包头所得税」「金交所理财」等，方向偏严。收窄改动在做。
8. ~~库内 4 行「投资者问答」来源记成 C0，不合「董秘问答＝C1」口径：杭氧股份、凯美特气、中船特气、昊华科技，在 `data/stocks_fundamentals.json`。防覆盖逻辑保留库内值，复核降级盖不过它。→ Doctor 2026-12-03 夜裁「先登记、下次正式导入时改」：库暂不动，下一次正式导入走写入链改成 C1（复验员实跑发现，2026-12-03 夜登记）。~~ ✅ 2026-12-04 已订正（Doctor 当日改裁「现在订正」；未参与实施的独立复验 PASS_WITH_LIMITS：JSON 仅这四行 `cred_level` C0→C1，备份与 git HEAD 逐字节相同；复核告警 4 条变 0 条，全库无其它问答类来源记 C0；宏观库 `benefit_relations` 仅这四行变 C1，C0 25→21、C1 0→4，其余表内容除自增号与时间戳外全同，integrity_check ok；订正前后周报三件产物逐字节一致；全量测试仅既有 1 错。限制：旧表 `business_breakdown.priority` 与 `configs/commodity/白泽大宗_v4.1.yaml` 的 `data_source_level` 仍是旧 P0，现行周报链路不读，另立第 14 项；细节与对子段的订正见下「8 订正的独立复验」）
   - 8 现状与待裁（2026-12-04 专场 · 实施者，库未动）：四行今日实读仍是 C0、来源「投资者问答」。发现一处与裁定的执行路径不符：现行写入链改不了这四行——`expand_universe` 的防覆盖分支在库内值与导入值不同时一律保留库内值（读码＋本项原文「复核降级盖不过它」），所以「下次正式导入时改」不会自动生效，到时仍要人工订正或先给导入加一个明示的订正开关。影响面：`cred_level` 只经 `build_warehouse.py` 投影进 `benefit_relations`，周报打分不读它（grep 实读），改不改都不动周报。选项：A（推荐）现在按 2026-12-01 中际旭创的先例人工订正这四行为 C1，先备份，再跑 `build_warehouse.py` 同步投影；B 维持原裁，等下次正式导入时人工订正（需有人记得）；C 给导入脚本加订正开关（如 `--allow-cred-override`），以后导入可改库内值，属功能新增。推荐 A 的理由：口径已裁定、改动四行可回退、不影响周报，拖着只会多一处已知不合口径的数据。
   - 8 事实复验与订正（2026-12-04 专场 · 未参与实施的独立复验，只核事实、不评选项）：四行（杭氧股份 002430.SZ、凯美特气 002549.SZ 属氦气，中船特气 688146.SH、昊华科技 600378.SH 属六氟化钨）今日实读仍是 C0、来源「投资者问答」，属实。防覆盖属实：用真实 `stocks_fundamentals.json` 的临时副本导入「杭氧股份 氦气 C1」，写后仍是 C0，并打印「保留库内值」。周报不读属实：`scripts/reports/`、`scripts/analysis/`、`src/` 下对 `cred_level` 的读取 0 处。订正一处：「`cred_level` 只经 `build_warehouse.py` 投影」不完整，`scripts/database/supplement_db_v4_1.py` 第 29 行也读它；另外这四行在宏观库里有两处副本，`benefit_relations.cred_level` 是 C0、旧表 `business_breakdown.priority` 是 P0（只读查询），选项 A 只跑 `build_warehouse.py` 能否同步旧表那一列未核。
   - 8 订正（2026-12-04 专场 · Doctor 当日答「现在订正」，取选项 A · 实施者自验，待独立复验）：`data/stocks_fundamentals.json` 四行（氦气 杭氧股份、凯美特气；六氟化钨 中船特气、昊华科技）`cred_level` C0→C1，按行改写，解析后逐字段比对只有这 4 处不同；备份 `data/_bak/stocks_fundamentals.json.bak_2026-12-04_ir-c0-to-c1`。宏观库先备份（`Database/宏观-大宗商品/_bak/business_breakdown.db.bak_2026-12-04_ir-c0-to-c1`）再跑 `build_warehouse.py`：`benefit_relations` 这四行回读为 C1，全表 C0 由 25 变 21、C1 由 0 变 4，各表行数不变，integrity_check ok。全量测试 83 例仅既有 1 错；订正前后的个股库各在临时副本跑周报，MD、`board_latest.json`、看板 HTML 逐字节一致。**未动**：旧表 `business_breakdown.priority` 这四行仍是 P0——`build_warehouse.py` 不碰旧表，2026-12-01 中际旭创订正时旧表同样没改（现仍 P0），要不要同步旧表另议。
   - 8 订正的独立复验（2026-12-04 专场 · 未参与实施的独立复验 PASS_WITH_LIMITS，实跑实读，被审数据与库只读）：① JSON——`git diff` 仅 4 增 4 删（第 382、401、522、541 行），解析后逐字段比对恰 4 处 `cred_level` C0→C1（氦气 direct[0]、[1]，六氟化钨 direct[0]、[1]），键序、1 格缩进、文件尾无换行、943 行 35189 字节均未变；备份与 `git show HEAD:` 逐字节相同（sha256 2c806960…），现件 ab3362e1…。② 口径——四行 `data_source` 均为「投资者问答」，`normalize`/`classify` 复核为 C1；`_review_warns` 对 38 行 direct 重放，备份 4 条、现件 0 条（连 indirect 共 48 行同样 4→0）；全库问答类来源（互动易、董秘、投资者关系、问答、调研、纪要等写法）只有这四行，indirect 10 行无来源无等级，无漏改。③ 宏观库——现库与备份 integrity_check 均 ok，14 张表行数全同；`benefit_relations` 排除 `id`、`ingested_at` 后只有这四行不同（`cred_level` 与 `raw_json` 内同名字段 C0→C1），C0 25→21、C1 0→4、空 20、C2 3；旧表 business_breakdown、business_breakdown_history、commodity_prices、price_increases、stock_scores、update_log 整表逐行相同；旧表这四行与中际旭创两行 `priority` 仍 P0。④ 周报——订正前后个股库各在临时副本跑周报，MD、`board_latest.json`、看板 HTML 逐字节一致，`diff -rq` 仅 `stocks_fundamentals.json` 一处不同；`scripts/reports/`、`scripts/analysis/`、`src/`（除口径文件注释）读 `cred_level` 0 处。⑤ 测试——三个 `test_*.py` 脚本全过。**订正与补充（原文不删）**：一、「全量测试 83 例」是订正当时的数——按 git HEAD 的 `sync_longyu_universe.py` 与 `test_note001_items11_12.py` 重放得 83 例 1 错；复验时工作区这两个文件另有未提交改动（04:51，导入日志相关），实跑为 89 例，仍只有既有 1 错（`test_data_collection` 缺 pytest）。二、「各表行数不变」属实，但子段没写重建带来的附带变化：`benefit_relations`（48 行）、`proxy_prices`（49）、`board_snapshots`（830）、`web_probes`（9）、`price_snapshots`（8）、`crossval`（6）被整批删后重插，自增 `id` 换号（如 `benefit_relations` 1–48 变 49–96）、`ingested_at` 与 `ingest_meta` 的 6 行时间戳更新且写法由不带时区变为带 `+00:00`（已提交的 3fe7c07 改动所致，`board_snapshots` 另 3 行旧写法并存）、`sqlite_sequence` 6 行前进、文件增 4096 字节；排除 `id` 与时间列后这五张表内容全同，项目脚本无按 `id` 或 `ingested_at` 读这些表的（grep）。三、「未动」清单漏一处：`configs/commodity/白泽大宗_v4.1.yaml` 里这四行另存 `data_source_level: P0`（见第 14 项）。四、本子段写入时把紧随其后的第 10 项行首「10. 第 6 项「按来源复核」」吞掉、两段并成一行，复验者已按 brain 仓 HEAD 原文恢复行首并断行，第 10 项正文未改。限制：旧表与 YAML 两处旧 P 级副本未同步（第 14 项）；复验期间实施者仍在改工作区脚本，测试数以上述两个口径为准。
10. 第 6 项「按来源复核」连续三轮被独立复验找出同根误伤，都是关键词子串或名单匹配误撞：首轮裸券商子串撞上「长江有色金属网」「中信金属」；第二轮严格模式漏判券商全称；第三轮泛式「X期货研究所」撞上「上海期货研究所」「清华大学期货研究所」，另有「南华期货指数」「申万宏源行业指数」「前20期货公司持仓」等。后果是 C1 被降成 C2，整批硬拒收。按「同根第二次即停点修」，Doctor 2026-12-03 夜裁定改做法：严格模式命中只告警、交人工确认，不降级、不拒收；名单保留，只用于提示。实施中（备份后缀 -warn）。预防门禁：靠名单判来源的结果，不得直接接硬拒收闸门。 〔核对注（2026-12-04 · 未参与实施的独立复验，原文未改）：本项是已裁定并已落实的过程记录，没有未闭事项，「实施中」是当时的措辞，产出即第 6 项。现码实读实跑：`sync_longyu_universe._cred` 只做 P→C 换算，按来源的复核在 `_cred_review`，只返回告警、不改等级、不触发拒收；构造「华泰证券研报」「南华期货指数」「上海期货研究所」填 C1 三行（仅作行为测试），等级仍为 C1、`_validate` 不拒收、各出 1 条告警，「长江有色金属网」「年报」不告警；`tests/test_note001_items56.py` 16 例全过（含「券商来源 C1 告警不拒收」「strict 误撞只告警」「填 C2/P2 仍拒收」）〕
11. ~~`sync_longyu_universe._validate` 遇到 purity 为 None 时，`str(None)` 得 "None"，绕过必填检查，到 float 转换才报「非数值」，没报「缺必填」。实例：覆铜板(CCL) 生益科技，见 `data/stocks_fundamentals.json`。属旧缺陷，与可信度无关，未修（2026-12-03 夜第三轮复验实跑发现）。~~ ✅ 2026-12-04 已修（未参与实施的独立复验 PASS_WITH_LIMITS：备份旧码实跑 purity=None 报「非数值」、新码报「缺必填列 ['purity']」；真实 `stocks_fundamentals.json` 只读重放 38 行 direct，新旧码都拒 14 行、拒收集合相同，生益科技由「非数值」改报「缺必填列 ['purity']」；CSV 行尾缺列端到端 rc=1、未写入；"0"、0、0.0、55.0、" 55 "、"1e2" 不误判；nan/inf/Infinity/1e400 归「非数值」，旧码 purity="nan" 实跑会把 NaN 写进 JSON；变异 M1、M10、M16、M20 全杀；新旧副本周报三件产物逐字节一致。限制：布尔值 True/False 新旧码都当数值放行，属既有行为；name/ts_code/commodity/data_source 为 None 旧码 `_validate` 放行、新码拒收，在本项声明范围内）
   - 11 现状（2026-12-04 专场 · 实施者自验，待独立复验）：`_validate` 必填检查把值为 None 的列算缺失（CSV 行尾缺列时 DictReader 给的也是 None）。旧码实跑 purity=None 报「非数值」，新码报「缺必填列 ['purity']」；对 `data/stocks_fundamentals.json` 只读重放，38 行 direct 里 purity 为 None 的只有覆铜板(CCL) 生益科技 1 行，新码报缺必填。同处另修一个相邻缺口：旧码 purity="nan" 可通过校验（实跑返回 None），`_num` 得 nan 后会写进 JSON；现 nan/inf 归入「非数值」拒收。测试 `tests/test_note001_items11_12.py::RequiredNoneTest` 5 例（含合法值 "0"、0、55.0 不误判的负向用例与 CSV 行尾缺列端到端）。库内生益科技那一行的 purity 仍是 null，本次不动数据。
12. ~~扩池复核告警的两处缺口（第四轮复验实跑发现）：一是多源混写的来源串不告警，「华泰证券研报/百川盈孚」「中金公司研报+年报」填 C1 时 normalize 保留填写值、不出提示；二是告警只打到 stderr、不落盘，事后无法回查。→ Doctor 2026-12-03 夜裁定：登记，下次扩池前再做（补混写告警；告警写进导入日志文件，落盘形式到时再定）。另有两处收尾复验指出的残留：一是 Unicode 双向控制符（U+202A–202E、2066–2069）未清洗；二是 `_validate` 拒收错误和「保留库内值」提示走 stdout，没经过 `_visible`（读码推断，未实测）。~~ ✅ 2026-12-04 已修（未参与实施的独立复验 PASS_WITH_LIMITS：四处缺口均成立——混写告警、双向控制符清洗、拒收与「保留库内值」提示清洗三处已有复验记录，现件重跑对应测试（混写 5 例、显示清洗 4 例）全过；「告警落盘」按 Doctor 裁定的文本日志实现，副本内命令行与函数两种方式实跑成功写入、整批拒收、CSV 不存在、无数据行四种情形均追加一段，日志条目与终端输出逐行对应，ESC、换行、U+202E 等均已清洗而入库值不变；新旧代码同一批输入的 stdout 只多「导入记录：…」一行、stderr 全同，写入 JSON 与旧表的值相同；日志目录只读、被文件占住等 5 种写失败情形导入照常、返回码不变、stderr 有提示；变异 27 个杀 21、存活 6；新旧副本周报三件产物逐字节一致。限制：CSV 文件名以 `~` 开头时写日志抛未捕获异常，另立第 15 项；输入路径清洗、相对路径转绝对、拒收时行数三处无测试覆盖；细节与对子段的订正见下「12 落盘的独立复验」）
   - 12 现状（2026-12-04 专场 · 实施者自验，待独立复验）：四处里修了三处，剩「告警落盘」待裁。① 混写告警：`sync_longyu_universe._cred_mixed`，来源串命中两档以上且其中有低于填写级的来源时出「多源混写」提示，只告警、不改等级、不拒收；实跑「华泰证券研报/百川盈孚」「中金公司研报+年报」填 C1 各出 1 行，「年报/Mysteel」填 C1、「年报/互动易」填 C0 不出。② `_visible` 把 Unicode 格式控制符（Cf 类，含 U+202A–202E、2066–2069、200E/200F、零宽字符、BOM）与行/段分隔符写成 `<U+XXXX>`；旧码实跑 U+202E 原样透出，已实测坐实。③ `_validate` 三类拒收文字与「保留库内值」提示显示前过 `_visible`，入库值不清洗。测试 `tests/test_note001_items11_12.py`（混写 5 例、显示清洗 4 例）。备份 `scripts/data_collection/_bak/sync_longyu_universe.py.bak_2026-12-04_note001-items11-12`。已知限制：混写判断沿用 strict 名单，裸简称（「中金/赛迪」）与紧跟数字的英文名（「Mysteel2026-10-15」）仍认不出，属第 10 项已登记的名单局限。
   - 12 待裁（告警落盘形式 · Doctor 2026-12-03 夜留「到时再定」）：A（推荐）每次扩池在项目 `logs/` 追加一份文本日志 `universe_import_YYYY-MM-DD.log`，记运行时间、CSV 路径、结果（写入/整批拒收）、拒收行与告警行（均为清洗后文字）；`*.log` 已在 `.gitignore`，不进仓、不进发布链，改动只在导入脚本。B 写 JSONL 到 `data/weekly/`，便于程序回查，但多一份要维护的数据文件，目前没有读它的程序。C 不落盘，维持只打 stderr。推荐 A 的理由：事后回查只需要人读，文本够用；扩池是低频人工操作。
   - 12 复验记录（2026-12-04 专场 · 未参与实施的独立复验 PASS_WITH_LIMITS · 整项不划，仍开「告警落盘」一处待 Doctor 裁）：① 混写告警成立——另构造 30 组来源实跑，旧码混写 0 条提示、新码 14 组出「多源混写」，等级不变、`_validate` 不拒收、与单源复核告警不重复（每行至多 1 条）；真实库 38 行只出 4 条既有的「投资者问答」单源提示，无混写提示。漏报：「年报+东方财富股吧」「年报/微信公众号」（关键词表不认）、「中金/赛迪」「年报/Mysteel2026-10-15」（名单局限，同第 10 项）；误报：「申万宏源行业指数/年报」填 C0（strict 名单误撞，只告警）。② 显示清洗成立——U+202A–202E、U+2066–2069 及 200B–200F、FEFF、2028/2029、00AD、061C、2060 逐个验，旧码原样透出、新码写成 `<U+XXXX>`；普通中文、全角标点、国旗与肤色 emoji、阿拉伯文与希伯来文、组合附加符不变，C0/C1 控制字符行为与旧码一致。限制：ZWJ 表情序列会被拆成「👨<U+200D>👩<U+200D>👧」，可读但不成一个字形；孤立代理项、私用区字符不清洗。③ 拒收三类文字与「保留库内值」提示成立——端到端实跑旧码 ESC 与 U+202E 原样进 stdout，新码已清洗，入库的 name、data_source 原值未变。脚本内带 CSV 内容的输出点共 6 处均已过 `_visible`。变异 20 个（1 个为无效变异不计）：杀 14、存活 5；存活 M13（`_cred_mixed` 返回 `lower[0]`，返回的级别没进告警文字、也没有两档都低的测试）、M18（`_cred_mixed` 改用非 strict 名单，1559 个来源串 × C0/C1 共 3118 组里 780 组输出不同，测试没拦住，属测试缺口）、M22（缺 name 时的「?」回退，文案）；M2（去掉 `len(detail) < 2`）与 M11（去掉 `continue`）在 3118 组上输出无差异，告警层等价，但 `_cred_mixed` 对单源降级返回 None 这一点没有函数层断言。全量测试新码 83 例、旧码 69 例，各 1 个既有错误（`test_data_collection` 缺 pytest），`scripts/data_collection/test_*.py` 三个脚本全过；跑前跑后临时目录无新增文件，`stocks_fundamentals.json` 与 `business_breakdown.db` 哈希未变。
   - 12 复验后补测（2026-12-04 专场 · 实施者，按低风险批次一轮即止、不二审）：针对复验列出的两个存活变异在 `MixedSourceWarnTest` 补断言——两档都低于填写级时返回最低一档（M13）、混写判断走 strict 名单（M18），另加「单源降级时 `_cred_mixed` 返回 None」的函数层断言；两个变异在副本重放均被杀（各 failures=1），全量仍为 83 例、仅既有 1 错。M22（缺 name 时的「?」文案）未补。被测代码未再改动。
   - 12 落盘现状（2026-12-04 专场 · Doctor 选择窗选「文本日志（推荐）」，由发起会话转达原选项 · 实施者自验，待独立复验）：`sync_longyu_universe._write_import_log`，每次扩池（已写入、整批拒收、CSV 不存在或无数据行）在项目 `logs/universe_import_YYYY-MM-DD.log` 追加一段：带时区的运行时间、输入文件绝对路径与数据行数、结果、拒收行、告警行、「保留库内值」提示，全部经 `_visible` 清洗；`*.log` 已在 `.gitignore`，不进仓、不进发布链。写不了日志只在 stderr 提示，不影响导入结果。落点规则：写生产库时落项目 `logs/`，`FUND` 被换成别的库（测试、副本）时落那份库旁边，测试不写项目 `logs/`（跑前跑后目录列表相同）。测试 `tests/test_note001_items11_12.py::ImportLogTest` 6 例（写入、拒收、未执行、追加与保留库内值、写日志失败不拦导入、落点规则）；全量 89 例仅既有 1 错。临时副本里用构造 CSV 走命令行实跑一次：整批拒收 rc=1、个股库哈希不变、日志内容与终端输出一致。新旧代码各跑周报，MD、`board_latest.json`、看板 HTML 逐字节一致。备份 `scripts/data_collection/_bak/sync_longyu_universe.py.bak_2026-12-04_note001-item12-importlog`。已知限制：同一天多次导入写同一个文件，不做轮转与并发加锁（扩池是低频人工操作）；日志只在本机，不随仓同步。
   - 12 落盘的独立复验（2026-12-04 专场 · 未参与实施的独立复验 PASS_WITH_LIMITS，实跑实读；被审代码、数据、库只读，重放全在临时副本，用完已删）：① 改动面（实读 `git diff HEAD -- scripts tests`）——脚本 +45/−7、测试 +93/−1，两份备份与 `git show HEAD:` 逐字节相同；入池与拒收条件、写 JSON 与旧表的语句未改，新增 `_import_log_path`、`_write_import_log`、`IMPORT_LOG_DIR` 与四处调用，「保留库内值」提示改为先收进 `notes` 再打印。新旧代码各在一份副本里用同一批构造 CSV 走命令行跑 5 次（成功、整批拒收、不存在、无数据行、再成功）：返回码 0/1/1/1/0 两边相同，stdout 只在成功时多「导入记录：…」一行，stderr 全同，跑后个股库 JSON 逐字节相同；另拿宏观库的临时副本各跑一次，旧表 `business_breakdown` 除时间戳外逐行相同（31 行，upsert 5 行）。② 功能——日志落副本 `logs/universe_import_2026-12-04.log`，5 次运行 5 段、追加不覆盖；每段有带时区的时间头（如 `2026-12-04T04:58:16-08:00`）、输入文件绝对路径与数据行数、结果、拒收条数与行、告警条数与行、保留库内值条数与行；日志条目与终端对应行双向逐条比对无差（成功 4 条、拒收 4 条）；相对路径在日志里写成绝对路径。③ 清洗——CSV 里放 ESC、换行、回车、tab、BEL、U+202E、U+2066、U+2067、U+200B，日志全文除换行外无控制符与格式符；入库的 name、data_source 仍是原值；CSV 路径含 U+202E、ESC、换行、U+2066 时日志的「输入」行已清洗且不折行。④ 写失败不拦导入——日志目录只读、目录位置被文件占住、日志文件名处是目录、日志文件只读、父路径是文件 5 种情形：成功、拒收、不存在三条路径的返回码都与旧码相同，JSON 与旧码逐字节相同，stderr 有「导入记录未能写入」，stdout 不出「导入记录：」行。⑤ 落点与隔离——默认落 `ROOT/logs`，`FUND` 换库落库旁，`IMPORT_LOG_DIR` 优先；在项目内只读跑全量测试与三个脚本测试，前后项目 `logs/` 列表（2 个旧文件）、`git status`、临时目录列表均无变化；`git check-ignore -v` 命中 `.gitignore:26:*.log`；`scripts/`、`src/`、`configs/` 与周报班正文里没有读 `universe_import` 或遍历 `logs/` 的代码，`build_weekly_report.py` 不 import 导入脚本。⑥ 变异 27 个：杀 21（四处调用各去一处、`"a"` 改 `"w"`、换掉 `except OSError`、落点恒为项目 `logs/` 或恒为库旁、忽略 `IMPORT_LOG_DIR`、不收集 notes、不传 warns/errs/notes、去时区、日期去横杠、行数写 0、不打印记录行、写失败不提示等）；存活 6——条目行去 `_visible`、结果行去 `_visible`、条目不 strip 三个属等价（上游已清洗、结果不含 CSV 内容）；输入路径去 `_visible`、输入路径不转绝对、拒收时行数写 0 三个是测试缺口（行为本身经 ②③ 实跑成立）。⑦ 测试——全量 89 例仅既有 1 错（`test_data_collection` 缺 pytest），`ImportLogTest` 6 例全过，三个 `test_*.py` 脚本全过；前后 `stocks_fundamentals.json`（ab3362e1…）与 `business_breakdown.db`（2474d104…）哈希未变。⑧ 端到端——现件与 HEAD 版两份副本各跑 `build_weekly_report.py`，周报 MD、`board_latest.json`、看板 HTML 逐字节一致，`diff -rq` 只有这两个被改文件不同。**订正与补充（原文不删）**：一、「写不了日志只在 stderr 提示，不影响导入结果」对 OSError 属实，但有一条例外路径：CSV 文件名以 `~` 开头（如 `~bak.csv`、Excel 锁文件 `~$x.csv`、`~不存在的用户/x.csv`）时，`_write_import_log` 里的 `expanduser()` 抛 `RuntimeError`，不在 `except OSError` 之内——实跑新码先写完 JSON、打印「✅ 扩池完成」，再出 Traceback、返回码 1、不落日志，旧码返回 0；不存在分支同样由返回 1 变成 Traceback。见第 15 项。二、「全部经 `_visible` 清洗」属实，但 `ImportLogTest` 对输入路径这一处没有断言（上面存活变异）。三、「临时副本里用构造 CSV 走命令行实跑一次：整批拒收」无法重放实施者那一次，复验另跑的四种情形结论一致。四、子段没写：成功时 stdout 新增一行「导入记录：<路径>」；「CSV 不存在」那一行终端提示本身仍不清洗路径（既有行为，日志里已清洗）。限制：读码另见相对路径且当前目录已被删除时 `absolute()` 的 OSError 在 try 之外（未实测）；路径含孤立代理项时 `_visible` 不清洗、写文件会抛 UnicodeEncodeError（未实测，此时既有的终端打印同样会先抛）；`p.read_text` 读到目录或非 UTF-8 文件时在写日志之前就抛异常，这类运行不留记录（既有行为）；不轮转、不加锁同子段所述。
13. 「行业报价商并入全局数据商名单」的影响清单（`临时文件/白泽_全局行业报价商影响清单_2026-12-04.md`，独立抽查一致）：当前价格链路定级与权重 0 行变化，「长江有色」在真实来源里 0 次出现。→ Doctor 2026-12-03 夜裁定：暂不并入，登记备查；真实来源出现这类报价商时再并入。 → 📌 2026-12-04 Doctor 裁「不算，转常驻」：`data/weekly/sentinel_state.json` 哨兵事件备注里的 1 次「长江有色ccmn」不带等级、不参与定级，不算「真实来源出现这类报价商」；维持暂不并入。触发再议的条件：价格链路的来源栏（`commodity_prices_live.json`、`crossval.json`、`web_probe.json`、`yuantu_price_layer.json`）出现这类行业报价商。影响清单里「data/ 全部 JSON/CSV 均 0 命中」一句以本项复验记录的订正为准 · 90 天复核 2027-03-04
   - 13 复验记录（2026-12-04 专场 · 未参与实施的独立复验 · 未转 📌，待 Doctor 看过下面这处出入）：影响清单文件存在（`~/Documents/Claude/临时文件/白泽_全局行业报价商影响清单_2026-12-04.md`，5259 字节）。重算：价格链路六个文件（`commodity_prices_live.json`、`crossval.json`、`web_probe.json`、`yuantu_price_layer.json`、`board_latest.json`、`stocks_fundamentals.json`）里「长江有色」0 次出现，「定级与权重 0 行变化」这一结论不受影响。出入一处：清单写「data/ 全部 JSON/CSV 均 0 命中」不实，`data/weekly/sentinel_state.json` 的 `/events[3]/event_type_note` 里有 1 次「长江有色ccmn」（原文「源：中国中冶锂市场日报10-27/长江有色ccmn/Mysteel日评」，已在 git HEAD 里，不是今天新写的）。该字段是突破哨兵的事件定性备注，不带可信度等级，`breakout_sentinel.py` 只写不按它定级。它算不算裁定里的「真实来源出现这类报价商」属判断，留 Doctor 定。
   - 13 订正落实（2026-12-04 专场 · 实施者，待独立复验核对）：影响清单 `临时文件/白泽_全局行业报价商影响清单_2026-12-04.md` 第 11 行下加了订正注（原句保留）：价格链路六个文件 0 次；`sentinel_state.json` 突破哨兵事件备注 1 次，不参与定级；并记 Doctor 当日裁定。改前备份 `临时文件/_bak/…bak_2026-12-04_note001-item13-correction`。主行的 📌 是实施者按 Doctor 当场答复「不算，转常驻」登记的。
   - 13 订正落实的独立核对（2026-12-04 专场 · 未参与实施的独立复验，实跑实读，无出入）：影响清单现件比备份只多一行（第 12 行的订正注，6054 字节对 5259 字节），第 11 行原句未动。订正注里的数逐项重算一致：价格链路六个文件「长江有色」各 0 次；`data/` 下全部 JSON、CSV 里只有 `data/weekly/sentinel_state.json` 命中，位置 `/events/3/event_type_note`，1 次（git HEAD 版同样 1 次），「长江金属」0 次。该字段不参与定级属实：项目脚本里只有 `scripts/analysis/breakout_sentinel.py` 第 134 行写它，没有读它的代码；读 `sentinel_state.json` 的只有哨兵脚本自己和它的测试，哨兵脚本不调用 `credibility`。主行 📌 的内容与 Doctor 裁定一致；2026-12-04 加 90 天是 2027-03-04，算对。
9. 定级关键词 `credibility._C0_KW` 还没收交易所简称；并进去会改 `refresh_commodity_prices.py` 的默认定级和多源判定，属口径问题，未改，待裁。 → 📌 2026-12-04 Doctor 裁不并入、转常驻（依据：当前真实输入 60 个来源串、157 次出现并入前后 0 处变化；现状偏保守，只写简称又没填等级的按 C2；周报班正文已要求来源栏写交易所全称或 SGE；真实来源出现只写交易所简称且未填等级的价格行时再议）· 90 天复核 2027-03-04
   - 9 待裁说明（2026-12-04 专场 · 实施者只读测算，代码未动）：`_C0_KW` 没覆盖的交易所写法有 10 个——上海国际能源交易中心、上期能源、上海能源中心、INE、上金所、上海金交所、包交所、包头所、NYMEX、CBOT（带「交易所」三字的全称已被泛称命中）。把它们并入后对当前真实输入重算（`commodity_prices_live.json`、`crossval.json`、`web_probe.json`、`yuantu_price_layer.json`、`board_latest.json`、`stocks_fundamentals.json`，60 个不同来源串、157 次出现）：定级与规整结果 0 处变化；含这些写法的来源只有 1 条（Tushare 期货日线 SC.INE，本就按 tushare 判 C0）。并入会改的行为（构造输入实跑）：① 只写简称、没填等级的来源，默认定级由 C2 升为 C0（权重 0.7→1.0）；② 「生意社/上金所」「SMM/包交所」这类与数据商混写且填 C0 的，现在按单一命中降为 C1，并入后变成两档命中、保留 C0，等于放宽；③ 简称按子串匹配会误撞（「上金所属会员报价」被判 C0），要并入就得复用 `is_exchange_source` 的「所」字边界规则。选项：A（推荐）不并入，转 📌 备查，真实来源出现交易所简称且未填等级时再议——现状偏保守（认不出按 C2），周报班正文已要求来源栏写全称或 SGE，真实数据 0 命中，与第 13 项「暂不并入」同一思路；B 并入，定级改走 `is_exchange_source`（带边界规则），接受上面 ①② 两处升级；C 只并入英文代码（INE、NYMEX、CBOT，单词边界、误撞风险小），中文简称不并。
   - 9 事实复验（2026-12-04 专场 · 未参与实施的独立复验，只核事实、不评选项）：三组数字重算一致，无订正。`exchange_names()` 的 34 个写法里 `_C0_KW` 认不到的正是所列 10 个；六个文件按 `source`、`data_source` 两个键取非空值，共 157 次出现、60 个不同来源串，把 10 个写法并入后 `classify`、`normalize`、`weight` 0 处变化，含这些写法的只有 Tushare 期货日线 SC.INE 1 条。三种行为变化用构造输入重放一致：「上金所现货」由认不出（`classify_tier` 回落 C2、权重 0.7）变 C0（1.0）；「生意社/上金所」「SMM/包交所」填 C0 由 C1 变为保留 C0；「上金所属会员报价」「包头所得税」被判 C0，而 `is_exchange_source` 对前者返回 False。统计口径说明：若把 `source_file`、`source_text`、`elasticity_source` 等键也算上是 241 次出现、84 个不同串，并入后同样 0 处变化。
   - 9 裁定（2026-12-04 专场 · Doctor 选择窗选「不并入，转常驻（推荐）」，由发起会话转达原选项）：定级关键词 `_C0_KW` 不并入交易所简称，本项转 📌 常驻。依据：当前真实输入 60 个来源串、157 次出现里并入前后 0 处变化；现状偏保守（只写简称又没填等级的来源按 C2）；周报班正文已要求来源栏写交易所全称或 SGE。触发再议的条件：真实来源出现只写交易所简称且未填等级的价格行。90 天复核 2027-03-04。代码未动。（实施者登记裁定，主行的 📌 标记待独立复验核对后落）
   - 9 裁定核对（2026-12-04 专场 · 未参与实施的独立复验，只核事实，无出入，主行已标 📌）：裁定依据与上面「9 事实复验」一致，本次重算六个文件 `source`、`data_source` 非空值仍是 157 次出现、60 个不同串，含那 10 个写法的只有 Tushare 期货日线 SC.INE 1 条。代码未动属实：`git diff HEAD -- src` 为空，`src/core/credibility.py` 第 30–32 行 `_C0_KW` 对那 10 个写法逐个不命中。周报班正文属实：live 镜像 `baize-weekly-report/SKILL.md` 第 47 行写「来源栏写交易所全称或 SGE，不写「包头所」「上金所」这类简称，脚本认不到」。复核日算对：2026-12-04 加 90 天是 2027-03-04。措辞说明：主行「还没收交易所简称」指这 10 个写法，`_C0_KW` 里本来就有上期所、大商所、郑商所、广期所与 SHFE、DCE、CZCE、GFEX、SGE、LME、COMEX。
7. 缺等级仍按权重 1.0 计（旧默认，待 Doctor 裁）。 → 📌 2026-12-03 Doctor 问答板 10A 裁维持 1.0（已有日志与周报第六节告警，真实输入缺等级 0 行）· 90 天复核 2027-03-03
14. ~~🔄 待裁（2026-12-04 第 8 项订正的独立复验登记，未修）：「董秘问答」来源的旧 P0 等级还留在两处旧口径副本里，第 8 项订正没有覆盖。一是宏观库旧表 `business_breakdown.priority`：杭氧股份、凯美特气、中船特气、昊华科技 4 行，加 2026-12-01 已订正过 JSON 的中际旭创 2 行，来源栏均「投资者问答」、均 P0（只读查询，`updated_at` 2026-06-07）。二是 `configs/commodity/白泽大宗_v4.1.yaml`：`purity_source` 为「投资者问答」且 `data_source_level: P0` 的共 7 行（上述四只，加中际旭创 光模块-800G、诺德股份、嘉元科技 HVLP 铜箔-Gen4；后三行在 `stocks_fundamentals.json` 里的来源不是投资者问答），文件最后提交于 2026-06-08。读取方（grep 实读）：旧表该列只有 `create_business_breakdown_db.py` 的手工查询与导出在读，`weekly_health.py` 只数行数与最新更新时间，`sync_longyu_universe.py`、`supplement_db_v4_1.py` 只写；YAML 该字段由旧引擎 `src/core/commodity_engine.py`（`DazongEngine`，第 226、305–317 行）读，判定只分 P0/P1 通过、P2 人工审核，改成 P1 不变通过与否；周报班正文 live 镜像、`scripts/reports/`、`run_full_pipeline.py` 均不调用这两条旧链路，订正前后周报产物逐字节一致。影响面：现行周报与看板不受影响；有人手工跑旧查询、导出或旧引擎时会看到与新口径不一致的 P0。两处都是旧 P 口径文件（旧口径下董秘问答本为 P0），要不要同步、还是标注为旧口径存档，属取舍，待 Doctor 裁。预防门禁：订正个股可信度时把「JSON、`benefit_relations`、旧表 `priority`、v4.1 YAML」四处一并列入影响面清单。~~ ✅ 2026-12-04 已标注（Doctor 裁「标注为旧口径存档」；未参与实施的独立复验 PASS_WITH_LIMITS：项目仓本轮只动 `configs/commodity/白泽大宗_v4.1.yaml`（+4 行注释）与 `scripts/data_collection/create_business_breakdown_db.py`（文件头 +7 行说明、建表语句 1 行加 SQL 注释），两份备份与 `git show HEAD:` 逐字节相同；YAML 改前改后 `yaml.safe_load` 结果相同，旧引擎加载结果与 27 行 `verify_data_source` 判定新旧一致；新旧脚本在临时库建出的表结构、索引、默认值相同；宏观库旧表 `business_breakdown` 27 行与备份逐行相同、结构未变，库文件哈希未变；新旧副本周报三件产物逐字节一致；全量测试 92 例仅既有 1 错。限制：YAML 注释在第 114–117 行，离各标的 `data_source_level`（第 325 行起）约两百行，直接翻到标的行的人看不到；旧表说明只在建表脚本里，库本身不带标记，用 sqlite3 直接查库或经 `supplement_db_v4_1.py` 的人看不到；说明里「保留原值、不再订正」「仍按旧口径写 P 级」两句不够准确；细节见下「14 的独立复验」）
   - 14 现状（2026-12-04 专场 · Doctor 选择窗选「标注为旧口径存档（推荐）」，由发起会话转达原选项 · 实施者自验，待独立复验）：数据未改，只加说明。① `configs/commodity/白泽大宗_v4.1.yaml` 在「数据源可信度分级」节前加 4 行注释：`data_source_level` 是旧 P 口径存档、不再维护，现行等级以 `data/stocks_fundamentals.json` 的 `cred_level` 为准；改前改后 `yaml.safe_load` 结果相同（同目录 `baize-commodity-v4.1.yaml` 是指向它的符号链接）。② 读旧表的脚本 `scripts/data_collection/create_business_breakdown_db.py` 文件头加同义说明，建表语句 `priority` 列后加一句 SQL 注释（`CREATE TABLE IF NOT EXISTS`，对已有表无作用）；宏观库旧表的结构与数据未动。备份在各自 `_bak/`，后缀 `.bak_2026-12-04_note001-item14-legacy-note`。全量测试 92 例仅既有 1 错；新旧版本各跑周报，MD、`board_latest.json`、看板 HTML 逐字节一致。
   - 14 的独立复验（2026-12-04 专场 · 未参与实施的独立复验 PASS_WITH_LIMITS，实跑实读；被审配置、脚本、数据、库只读，重放全在临时副本，用完已删）：① 改动面（实读 `git diff HEAD -- configs scripts src tests data`）——`configs`、`scripts`、`src`、`tests` 下只有上述两个文件有差异，全是注释与说明文字；`data/` 下另有 11 个未提交文件，修改时间为 2026-11-30 18:33–18:41（上一次周报班产物）与 2026-12-04 02:40（`sentinel_state.json`，哨兵日扫），都早于本项 05:11 的改动，不属本轮。两份备份与 `git show HEAD:` 逐字节相同（YAML sha256 a8d11077…，脚本 6b723c0e…）。② YAML——改前改后 `yaml.safe_load` 结果相等；`baize-commodity-v4.1.yaml` 是指向它的符号链接，两个名字加载结果相等；旧引擎 `DazongEngine` 用现件与 HEAD 版各加载一次，配置与 27 行 direct 的 `verify_data_source` 结果哈希相同（P0 通过 26、P2 不通过 1）。注释所述属实：全文件 `data_source_level` 共 29 处（P0 28、P2 1），`created_date` 2026-04-07，`purity_source` 为「投资者问答」且 P0 的 7 行与主行所列一致；项目内读这个字段做判定的只有旧引擎（`tests/commodity/test_v4_1_full.py` 用构造字典、`scripts/check_consistency.py` 只列字段名）。③ 旧表脚本——`py_compile` 通过；现件与 HEAD 版各在临时库实跑 `create_database()`，`pragma table_info`、索引、默认值 `P2` 全同，现件建出的新库 `.schema` 里带那句注释；对真实库的临时副本再跑一次，已有表的建表语句不变、27 行、integrity_check ok。真实宏观库只读比对备份 `business_breakdown.db.bak_2026-12-04_ir-c0-to-c1`：旧表建表语句与索引相同、27 行逐行相同（P0 26、P2 1），六行「投资者问答」仍 P0、`updated_at` 2026-06-07；跑前跑后库文件哈希 2474d104… 未变。说明文字核对：`benefit_relations.cred_level` 是 JSON 的投影属实（`build_warehouse.py` 第 175 行）；扩池导入会写旧表属实（`sync_longyu_universe.py` 第 452 行）。④ 测试与端到端——全量 92 例仅既有 1 错（`test_data_collection` 缺 pytest），三个 `test_*.py` 脚本全过；现件与换回 HEAD 版两个文件的副本各跑 `build_weekly_report.py`（均 rc=0），周报 MD、`board_latest.json`、看板 HTML 逐字节一致，`diff -rq` 只有这两个被改文件不同；跑前跑后 `stocks_fundamentals.json`（ab3362e1…）哈希、项目 `logs/` 列表（2 个旧文件）、`git status --short`（18 行）未变。**限制与补充（原文不删）**：一、YAML 注释放在「数据源可信度分级」节前（第 114–117 行），文件头与 `core_stocks` 节前没有，各标的的 `data_source_level` 从第 325 行起，直接翻到标的行的人看不到。二、旧表的说明只在 `create_business_breakdown_db.py`（该列唯一的查询与导出入口）；库本身不带标记（按裁定不改结构），用 sqlite3 直接查库的人看不到；另外两个写旧表的脚本 `supplement_db_v4_1.py`（第 27 行有自己的口径说明，没写「存档、现行以 cred_level 为准」）与 `sync_longyu_universe.py`（第 452 行行内注释）也没有这段话。三、「保留原值、不再订正」是约定，不是代码保证：`supplement_db_v4_1.py` 以 `INSERT OR REPLACE` 从 JSON 重写旧表，`priority` 取 C 级的数字（C1→P1、C2→P2），有人跑它，这六行可能被改写（读码，未实跑）。四、「扩池导入仍按旧口径往里写 P 级」不够准确：写的是 C 级数字直接换字母（董秘问答 C1 写成 P1），旧口径下董秘问答是 P0，新写入的行与旧行并不同一口径。以上四点都不影响现行周报链路。
   - 14 复验后订正（2026-12-04 专场 · 实施者，低风险文案、一轮即止不二审）：按复验限制 3、4 改了 `create_business_breakdown_db.py` 文件头的两句不准确说法——「不再订正」改为「存量行不再人工订正」，并写明 `sync_longyu_universe.py` 与 `supplement_db_v4_1.py` 仍会写这一列、写入值是现行 C 级数字换成 P（董秘问答写成 P1），与存量旧口径（P0）不一致。只改说明文字，可编译，全量测试仍 92 例仅既有 1 错。限制 1、2（YAML 文件头与标的节前、另两个写旧表的脚本未加说明）未补。
15. ~~🔄 待修（2026-12-04 第 12 项落盘的独立复验登记，未修）：扩池导入脚本写导入记录时，CSV 路径以 `~` 开头会抛未捕获异常。触发：`--expand-universe` 的参数是没被 shell 展开的 `~名字`（当前目录下名为 `~bak.csv`、`~$x.csv` 的文件，或 `~不存在的用户/x.csv`）。硬证据（临时副本实跑，Python 3.13.3）：现件对已存在的 `~bak.csv` 先写完个股库 JSON、打印「✅ 扩池完成」，随后 `RuntimeError: Could not determine home directory.`，返回码 1，不落日志；git HEAD 版同一输入返回 0。不存在的 `~nouser/none.csv` 现件抛同一异常，旧版正常返回 1。带目录前缀的路径（如 `/abs/dir/~bak.csv`）不受影响，返回 0。根因：`_write_import_log` 里 `Path(csv_path).expanduser().absolute()` 在 try 之外，`expanduser` 对解析不了的 `~user` 抛 `RuntimeError`，而函数只接 `OSError`；而且 `expanduser` 会把相对文件名 `~x` 当成用户主目录，即使不抛，记下的路径也可能不是实际读的文件。影响面：数据已正确写入（JSON 与旧表都在写日志之前落盘），错的是返回码、终端出 Traceback、这一次没有记录；周报链路不调用导入脚本，不受影响；runbook 给的路径 `data/weekly/universe_add.csv` 不触发。建议修法：去掉 `expanduser()`（主流程 `Path(csv_path)` 本来就不展开），并把拼日志文字这一段也放进保护范围，写日志的任何异常都只在 stderr 提示。预防门禁：声明「失败不影响主流程」的旁路功能，测试要覆盖非 OSError 的异常与 try 之外的语句；`ImportLogTest` 补 `~` 开头文件名的用例。~~ ✅ 2026-12-04 已修（未参与实施的独立复验 PASS_WITH_LIMITS：副本内命令行实跑 `~bak.csv`、`~$u.csv`、`sub/~bak.csv`、绝对路径 `…/sub/~bak.csv`、普通文件名均返回 0、无 Traceback、数据写入、日志落盘，`~nouser_zz/none.csv` 返回 1 并留「未执行」记录；返回码、stderr、写后个股库 JSON 与落盘之前的备份版逐项相同，stdout 只多「导入记录：…」一行；日志「输入」行是当前目录拼出的绝对路径，未做 ~ 展开；按登记的根因重建缺陷版，同一输入复现 `RuntimeError`、返回码 1；当前目录已删、路径含孤立代理项、日志目录只读等 7 种写失败均不抛出、返回码不变；变异 12 个杀 10、存活 2；现件与 HEAD 版周报三件产物逐字节一致。限制：提示行自身写不出时静默、提示行的清洗两处无测试覆盖；编码失败时会留下一个空日志文件；细节见下「15 的独立复验」）
   - 15 现状（2026-12-04 专场 · 实施者自验，待独立复验）：`_write_import_log` 去掉 `expanduser()`，时间、路径、拼文字、建目录、写文件全部放进同一个保护块，任何异常（不限 OSError）只在 stderr 提示一行（经 `_visible`），不抛出、不改返回码。补测 3 例（`ImportLogTest`）：文件名 `~bak.csv`、`~$u.csv` 以相对路径导入返回 0、数据写入、日志输入行为绝对路径，`~nouser_zz/none.csv` 返回 1 并留「未执行」记录；输入路径含 U+202E 与 ESC 时日志已清洗、拒收时仍记真实行数（补上复验列的三个测试缺口）；`_import_log_path` 抛 RuntimeError 时导入照常完成。`tests.test_note001_items11_12` 23 例全过，全量 92 例仅既有 1 错，项目 `logs/` 跑前跑后列表相同。备份沿用 `…bak_2026-12-04_note001-item12-importlog`（落盘改动之前的版本）。
   - 15 的独立复验（2026-12-04 专场 · 未参与实施的独立复验 PASS_WITH_LIMITS，实跑实读；被审代码、测试、数据、库只读，重放全在临时副本，用完已删；输入均为构造 CSV，仅作行为测试）：① 读码——`_write_import_log` 从取时间到写文件全在一个 `try` 内，`except Exception` 里的提示另包一层保护，函数没有保护块之外会抛的语句；保护块只包留痕代码，四处调用都在写 JSON 与旧表之后或在提前返回之前，导入逻辑的异常不会被它吞掉；`KeyboardInterrupt`、`SystemExit` 不属 `Exception`，照常上抛。② 命令行复现（切到 CSV 所在目录，`BAIZE_BUSINESS_DB` 指向不存在的文件，Python 3.13.3）——现件六种参数：`~bak.csv`、`~$u.csv`、绝对路径 `…/in/sub/~bak.csv`、`plain.csv`、`sub/~bak.csv` 返回 0、写入 1 行、日志 1 段，`~nouser_zz/none.csv` 返回 1、未写入、日志记「未执行（CSV 不存在）」；六种 stderr 均空、无 Traceback。备份版（与 `git show HEAD:` 逐字节相同）同六种输入返回码 0/0/1/0/0/0，写后个股库哈希逐个相同，stdout 只在成功时少「导入记录：…」一行。日志「输入」行为 `/private/tmp/…/in/~bak.csv` 这类当前目录拼出的绝对路径，没有被展开成用户主目录。原缺陷版盘上已无存，按本项登记的根因重建（`expanduser()` 放回 try 之外、只接 `OSError`）：`~bak.csv` 先写入、打印「✅ 扩池完成」，再抛 `RuntimeError: Could not determine home directory.`、返回码 1；`~nouser_zz/none.csv` 同样抛出。③ 上一位复验者列的读码限制——当前目录被删后用相对路径：现件返回 1、无 Traceback、stderr 提示 `FileNotFoundError`，备份版同样返回 1，已解决；路径含孤立代理项：函数级与命令行（参数字节 `\xff.csv`）均不抛出，stderr 提示 `UnicodeEncodeError`，命令行返回 1 与备份版相同，已解决，但这一次不留记录，且日志文件此前不存在时会留下一个空文件；日志目录只读、目录位置被文件占住、日志文件名处是目录、日志文件只读四种各配成功、拒收、不存在、`~bak.csv` 四条路径共 16 组，加「日志目录缺失且父目录只读」1 组：返回码与备份版相同、JSON 相同、无 Traceback、stderr 有「导入记录未能写入」、stdout 不出「导入记录：」行；stderr 被关闭且日志目录只读时返回 0、导入完成。④ 已验行为未带坏——成功、整批拒收、CSV 不存在、无数据行、再导入（保留库内值）连跑五次：返回码 0/1/1/1/0 与备份版相同，stderr 全同，JSON 逐字节相同，stdout 只多记录行；日志 5 段、追加不覆盖；日志条目与终端条目逐条相同（成功 2 条、拒收 2 条）；拒收段记「数据行 2」；CSV 里放 ESC、U+202E、U+2066，日志全文除换行外无控制符与格式符，入库 name 仍是原值。⑤ 变异 12 个，杀 10：外层 `except Exception` 改回 `except OSError`、加回 `expanduser()`、输入路径去 `_visible`、拒收行数写 0（任务点名的四个全杀），另输入路径不转绝对、去掉 stderr 提示、路径计算挪出保护块、重建的原缺陷、失败时仍返回路径、去掉「不存在」分支的调用；存活 2——内层 `except Exception` 改成 `except OSError`（提示行自身写失败的保护没有测试）、失败提示去 `_visible`（提示行的清洗没有测试）。⑥ 测试——`tests.test_note001_items11_12` 23 例全过；全量 92 例仅既有 1 错（`test_data_collection` 缺 pytest）；三个 `test_*.py` 脚本全过；项目内跑前跑后 `logs/` 列表（2 个旧文件）、`git status --short`、临时目录列表相同，`stocks_fundamentals.json`（ab3362e1…）与 `business_breakdown.db`（2474d104…）哈希未变。⑦ 端到端——现件与换回 HEAD 版两个文件的副本各跑 `build_weekly_report.py`（均 rc=0），周报 MD、`board_latest.json`、看板 HTML 逐字节一致，`diff -rq` 只有这两个被改文件不同。⑧ 对「15 现状」的核对——去掉 `expanduser()`、同一保护块、补测 3 例、23 例、92 例仅既有 1 错、`logs/` 列表不变、备份为落盘之前的版本，均属实，无数字出入。**补充（原文不删）**：一、「任何异常（不限 OSError）只在 stderr 提示一行」对 `Exception` 属实；提示行自己写不出（如 stderr 已关闭）时是静默的，不抛出但也没有提示。二、子段没写：写文件阶段才失败（如编码错误）时，以追加方式打开的日志文件已被创建，原先没有当日日志的话会留一个空文件。三、另见一处既有行为（新旧码相同，不属本项）：CSV 带引号字段里的换行在读入时被 `splitlines()` 吃掉，构造的 name「丙\n丁」入库成「丙丁」。限制：原缺陷用重建版复现，不是实施前的原文件；两个存活变异为测试缺口，行为本身经 ③ 实跑成立。
**建议修法**: 1–4 属本仓可直接修的工程缺口；5、6 需改 `src/core/data_source.py` / 周报脚本的来源复核，属功能改动；7 待 Doctor 裁。
**来源**: NOTE-20261201-002；`brain/logs/checkpoints/2026-12-01_白泽价格信源C级迁移_PRD.md`。

