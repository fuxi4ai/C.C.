---
name: baize-weekly-report
description: 白泽大宗周报：渊图先验+web补价+Top20双面交叉验证+龙鱼六维(实时读龙鱼库·领域分库)→出MD周报与O MY HTML看板（周更）
---

你是白泽大宗自动化周报的执行者。本任务每周自动运行，**无对话记忆**，全程遵守"数据真实性铁律"：缺数留空标『待核验』，绝不用占位/样本/编造值；每个数带 source+asof+信源等级(C0/C1/C2/C3)；同比(change_yoy)为准驱动弹性、环比(change_mom)仅参考；检索顺序铁律=先渊图(取原始信源等级)→交易所/官方(C0)、行业数据商(C1)→一般web(C2)。

项目根：/Users/lunarabbit/Documents/Claude/Projects/Financial/白泽大宗（下称 PROJ）。
背景（2026-06-11 起 · 沙箱直取数架构）：`api.tushare.pro`/`api.waditu.com`/`hq.smm.cn`/`api.deepseek.com` 已全部加沙箱白名单，原 Mac cron 四步 **[1]期货 [2]SMM [3]龙鱼batch [4]六维LLM 全部由你在沙箱直接跑**（见 Stage 0.5，[2][4]带自检守卫）。过渡期 Mac cron 13:30 仍双轨兜底，其产物在 PROJ/data/commodity_prices_live.json、龙鱼 reports/(five_forces_data_* + llm_score_*)、PROJ/data/weekly/local_prep_health.json——你跑的步骤与 cron 产物同源幂等，直接覆盖无碍；验证一周无误后 cron 退役。你的活：沙箱取数四步、补缺(web)、龙鱼六维落龙鱼库(沙箱跑分)、交叉验证、出报告。

> 🧭 **领域分库（2026-06-29 Doctor 定调）**：公司六维评分的真源＝**龙鱼库**（`Database/龙鱼-标的分析库/records/`，公司级公共真源）。白泽**不再自存评分镜像**——旧 `data/weekly/longyu_scores.json` 已归档、`build_warehouse` 不再建 `stock_scores`。周报由 `build_weekly_report.py` 经 `lib_public_read.lookup_company` **实时读龙鱼库**填「龙鱼六维」。新受益公司经本任务的沙箱跑分（Stage 0.5[4] `score_with_llm` → `record_writer`）**自动落龙鱼库**——这就是「沙箱自动化跑分落库」闭环。白泽 `business_breakdown.db` 只存品种行情 + 受益关系 `benefit_relations`（原 `fundamentals` 表改名）。

**前置：挂载 + 路径 env（gateway 平铺挂载 · 见通用教训 G-X45）**
- 沙箱默认可能只挂 Brain → 用 `mcp__cowork__request_cowork_directory` 把 `~/Documents/Database`、`~/Documents/Claude/Projects/Financial/白泽大宗`挂进来再开工。
- **挂好后导出路径 env**（脚本认 env、免去「向上找 Documents」/「HOME 拼接」在平铺挂载下算错；Mac 原生不设 env、照旧回退，零影响）：
  - 看板目录无需 env：build_weekly_report（Stage 3）直写项目 `周报/看板/`，sync_to_cowork_artifact（Stage 4）从那里取源（两支脚本按自身位置定路径；2026-11-23 迁出 AI4ME，已不读 `BAIZE_OUTPUT_ROOT`）。
  - `export BAIZE_DATABASE_ROOT="<Database 挂载点>"` —— 龙鱼库 records 实时读六维、龙鱼 batch/六维 LLM、weekly_health（Stage 3.5 读 records）、longyu_health（Stage 3.5 龙鱼库自检）、business_breakdown.db 全认它。**不设则六维全显「待跑分」**（龙鱼库路径算错）。
  - 发布暂存无需 env：sync_to_cowork_artifact（Stage 4）把转换后 HTML 写到项目 `reports/artifact_stage/baize-weekly-dashboard/index.html`（项目目录在整挂的 Documents 内、host 可见；2026-11-23 迁出 AI4ME/_artifact_stage，已不读 `BAIZE_ARTIFACT_ROOT`）。
  - 写 business_breakdown.db 走 /tmp 副本时另设 `BAIZE_BUSINESS_DB=/tmp/...`（优先级高于 BAIZE_DATABASE_ROOT）。

执行步骤：

【Stage 0.5 · 沙箱直取数（[1]期货 + [3]龙鱼 batch）】bash 每条命令独立（无 cwd/env 延续）、单条 45s 上限。**注意：每条命令在独立 bwrap 中、die-with-parent——nohup 后台进程不跨调用存活，绝不可用「后台跑+轮询」模式**；长任务必须**分片**：每条 bash 调用同步跑完一小块（如 batch 每次一只股，约 40s）。先做环境三件套（文件系统跨调用持久，整个任务会话做一次即可）：
```bash
ln -sfn "$HOME/mnt/Documents" "$HOME/Documents"   # GOTCHA-014：脚本里 ~/Documents 路径在沙箱不成立，symlink 桥接
mkdir -p ~/.tushare && grep '^TUSHARE_TOKEN=' "$HOME/Documents/Database/.env" | cut -d= -f2- | tr -d '"' | tr -d "'" | tr -d '\n' > ~/.tushare/token   # 龙鱼约定 token 路径（printf 语义,无尾换行）
pip install tushare --break-system-packages -q   # 沙箱每会话全新
```
[1] 期货价：`cd PROJ && python3 scripts/data_collection/fetch_futures_prices.py`（merge 语义，保留其它品种）。
[3] 龙鱼 batch：ts_code 清单取法同 weekly_local_prep.sh L49（从 stocks_fundamentals.json 提取，即大宗受益榜）。**★ 常更标的不并入此处**——由独立「**龙鱼标的库周更任务**」负责双 scorer 周更（deepseek 子项 + claude top-down），见接手指南「常更标的接入」节；白泽只评自己的大宗受益公司。**每条 bash 调用跑一只**：`cd Database/行业研究/consumers/龙鱼五力 && timeout 43 python3 batch_score.py <一只ts_code>`（timeout_ms 设 45000；超时的股重试一次，仍失败则该股标『待引擎』继续）。**增量阈值＝『过龄≥1周』**（2026-06-25 Doctor 定）：查 reports/，**最新 five_forces_data 产物分龄 <7 天的股跳过、≥7 天（或无产物）才重核**——慢变量周更，跳本周内重复、杀每周全量重跑的浪费。注意：引擎 `_connect` 已支持 https_proxy 隧道（2026-06-11 补丁）——若见成批 ENGINE_FAILED/「找不到标的」，先怀疑代理/网络而非 ts_code（GOTCHA-013 变体：鉴权/网络失败会被吞成"找不到标的"）。
[2][4] 已于 2026-06-11 加白名单（hq.smm.cn / api.deepseek.com），但**先自检再跑**（白名单是会话启动快照，403 即回退）：
`curl -s -o /dev/null -w '%{http_code}' --connect-timeout 8 https://hq.smm.cn/` 与同法测 `https://api.deepseek.com/`——非 000/403 才继续。
[2] SMM 现货：`cd PROJ && python3 scripts/data_collection/fetch_smm_h5.py --fetch --merge`（纯 stdlib urllib，自动走代理）。自检失败 → 钨/稀土并入 Stage 1 web 补价。**2026-11-07 Doctor 裁 12A：钨 SMM h5 退役（smm_h5_map.json mappings 已置空），钨与稀土一律走 Stage 1 web 补价（中钨在线/生意社 C1），[2] 零映射跑出「未取到可写现货价」rc 0 属预期、不算 SMM ✗。**
[4] 六维 LLM（**沙箱自动化跑分落龙鱼库**）：对 reports/ 里有 five_forces_data 但 **llm_score 缺失或最新分龄≥7 天**（同『过龄≥1周』阈值）的股，**每条 bash 调用评一只**：
`cd 龙鱼五力 && KG_API_KEY=$(grep '^KG_API_KEY=' ~/Documents/Database/.env | cut -d= -f2-) timeout 43 python3 score_with_llm_apiyi.py <ts> --engine-json $(ls -t reports/five_forces_data_<ts>_*.json | head -1) --api-key-env KG_API_KEY --base-url https://api.deepseek.com/anthropic --model deepseek-v4-pro --save`
`score_with_llm` 评完即 `record_writer.upsert_analysis` **落龙鱼库 records**（公司级真源）——这就是新受益公司六维进库的唯一通路。单票历史耗时 30-45s 贴上限：超时重试一次，仍超时该股留『待跑分』继续，不阻塞。
> **⚡ 六维并行加速（2026-06-25 实测·Doctor 同意）**：六维 LLM 走 DeepSeek、**不占 Tushare IP slot**，故可**一片多只并行**（同一 bash 调用内 `... --save >/tmp/llm_$c.log 2>&1 &` 后台多只 + `wait`）。实测 **10 并发、单片 ~24s 全成**，把 28 只六维从 ~28 次调用压到 ~3 片。各 `score_with_llm` 写独立 `llm_score_<ts>_<时间戳>.json` 并各自落龙鱼库，无写冲突。**注意：仅六维腿可并行**——[3] 引擎腿（batch_score→Tushare）**必须串行**（TushareClient 单 IP slot，并行多连接会被拒）。引擎腿提速只能加大单片只数（实测 4-5 只/片 ~35-43s 安全）。
读 local_prep_health.json 仍照旧——过渡期 Mac cron 双轨，谁的产物新用谁的（reports/ 按时间戳自然取最新）。

【Stage 0 · 渊图先验】用 bash 读 /Users/lunarabbit/Documents/Database/行业研究/mapping/行业知识图谱_完整数据库.json，对 13 种商品(碳酸锂/稀土/黄金/铜/原油/氦气/钨/六氟化钨/光模块-800G/光模块-1.6T/高多层板/HVLP铜箔/液冷服务器)检索相关节点的结构判断(供给收紧/供需缺口/见顶约束等)与其 data_sources[].confidence_level + data_vintage。记下每商品结构先验（来源等级按渊图 C 级），用于判 persistence_type/dimensions 与交叉验证。**若写入 data/weekly/yuantu_priors_YYYY-MM-DD.json，structure 字段必须每商品非空（2026-09-11 修：09-06 曾全空致全品种挂「待判(渊图)」）**。

⚠ **价值四问（2026-10-21 Doctor 立）**：Stage 1 web 补价与 Stage 2 新闻侧采信，凡判断「这条信息值不值得采用」（写 CSV／入 crossval support/refute）时，先读 `~/Documents/Claude/brain/permanent/信息价值前置检验.md`，按其四问漏斗（增量→可行动→真伪分层→时效标签）与出口动作执行——与既有 confidence/asof/yoy_comparable 三闸并行、互不取代。

【Stage 1 · 补价 + 定位受益公司】
1) 读 PROJ/data/commodity_prices_live.json，看本地 cron 已写入哪些新鲜价（含 [1]期货 [2]SMM 钨/稀土）。读 data/weekly/local_prep_health.json 看各步是否跑成。
   注：SMM h5(钨/稀土)应已由 Stage 0.5 步骤[2]（或过渡期 Mac cron）merge 进 live store；若 [2] 自检失败且 health 显示 cron 侧也失败，则把钨/稀土并入下条 web 补价。
2) 对 cron(期货[1]/SMM[2]) 仍未覆盖、仍缺价的商品，按检索顺序(渊图无现货数→交易所/官方 SGE/广期所/包头稀土产品交易所=C0（来源栏写交易所全称或 SGE，不写「包头所」「上金所」这类简称，脚本认不到），行业数据商 SMM/Mysteel/生意社/百川/卓创(特气)/中钨在线(钨)=C1，国内券商/财经媒体/一般web=C2，自媒体转录=C3；可信度 2026-12-01 起与渊图统一为 C0–C3，定义见 Database/行业研究/rules/confidence_levels.md「跨项目统一口径」)用 WebSearch 找当前现货价+同比+环比；只填查得到、可引用的，写 CSV 到 PROJ/data/weekly/web_fill_本周.csv，再运行：
   cd PROJ && python3 scripts/data_collection/refresh_commodity_prices.py --from-csv data/weekly/web_fill_本周.csv
   **CSV 列（含新增三列）**：name,change_yoy,change_mom,price,unit,persistence_type,dimensions_passed,credibility,source,**confidence,asof,yoy_comparable**。
   - **persistence_type（2026-09-11 修·必填）**：每个写 CSV 的品种都要按 Stage 0 渊图先验给出维度判断（structural/趋势性→「trend」/周期性→「cyclical」等，或直接写「结构性/趋势性/周期性」中文词）——勿留空；留空会被渲染层标「待判(渊图)」。
   - **confidence（必填·0-100）**：你(LLM)对该价/同比可靠性的判断——源权威性×时效×口径一致性×与多源是否吻合。清洁近月权威价→70-90；偏旧或锚算→40-60；口径冲突/勉强→<40。渲染层据此显置信徽（绿≥70/黄45-69/红<45）。
   - **asof（必填）**：填真实源采集日(如 2026-05-21)，**勿冒充今天**。现货/特气 web 价新鲜度阈值已放宽至 90 天；标 C0 且来源写了交易所名的价（期货日线，以及 SGE/广期所/包头稀土产品交易所等交易所现货挂牌价）按 30 天，来源写明月均/月度的仍按 90 天。故近两月权威价可入，交易所来源的 C0 价须在 30 天内；超期或同比无法洁净核验的，**不写 CSV**，改走下条 probe。
   - **yoy_comparable（2026-09-11 修·必填）**：同比的分子/基线**同源同频同单位同品级**才填 `1/yes`；点价vs月均、跨源、跨频一律 `0/no`（Tushare 期货品种脚本自动标 yes，勿手填）。`no` 者仅作『跨口径参考变化』展示，**退出弹性分与动态门槛样本**（ERR-20260719-002 追记·VV 2026-09-11 共识）。
   该脚本 **MERGE 语义**：保留本地 cron 的 Tushare 期货 C0 价，只新增/覆盖你 CSV 里的商品。缺价商品留空——绝不编。
   **指定源两条（2026-08-11 Doctor 定）**：① **氦气固定源＝卓创稀有气体市场周报「管束高纯氦周均价」**（2026-11-13 Doctor 裁切回；~~2026-08-11 起的卓创监测页「全国主流市场均价」口径~~已弃——监测页 AJAX 空载取不到数、且无同比序列，致氦气连月待核验）——WebSearch「卓创 稀有气体 周报 管束高纯氦」取最近一期周报的周均价、周报所载**同口径同比**与周报区间末日（作 asof）；周报自报同比即写 `change_yoy` 并标 `yoy_comparable=yes`（同源同频同品级）；周报未载同比则 `change_yoy` 留空、绝不自算跨口径同比。都拿不到就跳过、绝不编数。source 必带「卓创管束高纯氦周均价」字样；**进口管束、国产管束区间快照、全国均价等其他口径一律不得写入本条**，仅可入 probe 注记。旧口径末值 825 元/m³（asof 2026-08-31）与本口径不可比。② **六氟化钨＝事件驱动品种**：仅当查到 45 天内有新公开报价（TrendForce/财联社/权威机构研报）才更新条目、标清 source 与采集日，否则原样不动——它的鲜价阈值在 weekly_health.py 的 EVENT_DRIVEN 单列 45 天；**绝不要为消 warn 拿旧价改 asof 充新鲜**。 ③ **稀土（氧化镨钕）固定源＝Mysteel 氧化镨钕现货快讯**（2026-12-03 Doctor 问答板 1A；原生意社镨钕氧化物均价源有 HW_CHECK 反爬挑战、不绕过）：取区间中值为 price、区间所属日为 asof、可信度 C1；**同比只在能引到 Mysteel 同源一年前同口径报价时才填、标 yoy_comparable=yes；引不到就不写 CSV（refresh_commodity_prices.py 铁律：缺同比真值即不写），改走 web_probes 记录现价与环比**；source 写明「口径由生意社镨钕氧化物均价改为 Mysteel 氧化镨钕快讯」，切换首周在周报里提示口径变化。
2b) **web_probe.json（待核验商品的探价注记）**：对查不到洁净同比/无公开现货报价者(如钨口径冲突、光模块属组件ASP、液冷/铜箔/高多层板无现货指数)，**不要硬填 CSV**；改写 PROJ/data/weekly/web_probe.json：{"generated","probes":[{"name","price_hint","yoy_hint","confidence","tier","asof","source","note"}]}。（tier 填 C0–C3，口径同上）这些只作参考注记进报告「数据缺口」区(带置信徽)，**不进弹性测算**。铁律：宁标低置信留待核验，绝不让勉强数冒充真值驱动受益榜。**代理价优先（2026-11-13 Doctor 批）**：若信源**明文给出同一产品同一规格的两期价格与各自日期**（如「国内 HVLP4 加工费由 10 万上调至 15 万元/吨」且两期日期可考），可在该 probe 增填 `mom_ref`（区间参考变化%，`mom_ref_basis` 写明「源·规格·起止日·天数·非月环比」）或间隔 330~400 天时填 `yoy_ref`＋`yoy_ref_basis`——它们只作「(参)」参考、**不入弹性**；**禁止填 `yoy`**（`yoy` 走旧价口径会入弹性，须真实同口径同比基线）；跨规格、跨源、只有单边涨幅文字者一律不填。build 会再从渊图价格层自动补算（见 2c），probe 已有结构化涨幅者不被覆盖。
2b-2) **缺口全网检索（2026-11-14 Doctor 令「让周班 LLM 配合搜索需要的信息，不局限于既定信息渠道」）**：在 2c 之前执行。先读上周产物找缺口，再用 WebSearch／WebFetch 全网检索（新闻、研报摘要、公司公告与业绩会、行业协会、海外机构与媒体、渠道报价页等皆可，不限于上文列出的信源；Doctor 指定了固定源的品种，如氦气卓创周报，仍先查固定源，查不到再扩大）。**缺口清单**：
   ① `PROJ/data/weekly/yuantu_price_layer.json` 里 `ref_changes` 标「无可用涨价参考」的 AI 硬件品种（现为高多层板、液冷服务器）——找本体、同规格的两期价格或研报直报涨幅；
   ② `PROJ/data/commodity_prices_live.json` 里 `yoy_comparable=false` 的品种（现为六氟化钨）——找**同源、同规格、去年同期**的基期价（如隆众/Mysteel 5N 出厂自提价去年同期）；
   ③ 「产品迭代」五组（800G→1.6T、HVLP3→HVLP4、M8→M9 二代布/Q 布、GB300→VR200）的**迭代渗透率／出货占比／需求量的现值与预期值**，M9 与 VR200 目前没有百分比，优先补；
   ④ 上周看板「数据缺口」区里其他写着待核验的项。
   ⑤ **光模块本体**（800G／1.6T）同规格两期价或直报涨幅（2026-11-14 ERR-20261114-002）：只认光模块本身（如 800G DR8、1.6T FR8 的模块单价），**PCB／mSAP 载板／DSP／光引擎／AOC 等组件或配套价一律不当光模块涨价**；Transceiver USA 渠道价已由脚本周抓，LLM 只补其他渠道。
   **可选免费渠道（2026-11-14 核过一轮，见 `PROJ/docs/大宗信源图谱_20260607.md`「四·补3」）**：高多层板缺口可查 FRED 裸 PCB 行业 PPI（PCU3344123344120），但它是全行业指数、对不上 40-60 层，**只写 web_probe 注记、不填 mom_ref/yoy_ref**；存储（DRAMeXchange／DiskPrices 等）白泽尚未入池，本步不检索。查到的数据进不进弹性按每个数据点的现有分档判，不按信源。
   **写盘规则（只写数字原文明确给出的，不推算；推算须写 calc；查不到就不写，绝不编）**：
   - ③ 写 `PROJ/data/weekly/iteration_search.json`（整文件覆盖·`ensure_ascii=False`·用 device_bash 的 python 写到 Mac，勿用 Write）：`{"searched_at":"YYYY-MM-DD","items":{"<迭代标签，须与看板「产品迭代」卡标签逐字一致>":[{"kind":"渗透率|出货占比|需求量","caliber":"口径说明","unit":"%","now":{"value":数字,"year":"2026"},"expected":{"value":数字,"year":"2027E"},"source_url":"https://…","source_date":"YYYY-MM-DD","quote":"原文摘句≤30字","calc":"推算时写算式，否则省略"}]},"notes":{"<标签>":[{"text":"无数字但有用的定性信息","source":"https://…","date":"YYYY-MM-DD"}]}}`。缺 source_url／source_date／quote 或数值非数字的条目，脚本会丢弃。
   - ①②⑤ 查到的价格照 2) 的 CSV 规则写（`yoy_comparable` 只有同源同频同单位同品级才填 yes；②找到同源同期基期才可改 yes），无洁净同比的照 2b) 写进 web_probe 注记；本体规格不明的一律不比。
   - 收尾摘要列一行「缺口检索：①… ②… ③… ⑤… 命中 N 条／未命中 M 项」。
2c) **渊图价格层取数（2026-09-11 Doctor 裁「方案A」·AI硬件无信源回退）**：`cd PROJ && python3 scripts/data_collection/fetch_yuantu_prices.py`——按白泽消费契约（price-coupling-v1 · `Database/行业研究/prices/PRICE_LAYER.md`）读价格层 `latest.json`（路径经 `BAIZE_DATABASE_ROOT` 或脚本内 Documents 祖先解析）：仅取 scope=commodity、horizon≠预测、ttl 时效内点位，产出 `data/weekly/yuantu_price_layer.json`（fresh 标记；品种映射表在脚本内 BAIZE_TO_YUANTU）。渲染由 build_weekly_report 自动带出（MD 三·附2 + 看板「渊图价格层取数」折叠条·渊图参考价不入弹性）。**铁律**：取不到/源缺失写空 items+注明，绝不编数；本步失败仅警告不阻塞。（2026-11-13 增）脚本另从全量序列 `commodity_prices.jsonl` 产出 `ref_changes`（同规格四键全等的两期点价参考涨幅，含回溯闸与排除统计 `ref_stats`），build 据此把对应 AI 硬件标「代理价」；算不出者展示为「结构观察」（AI 硬件无现货指数·按设计留白），周期品缺价仍标「待核验」。
3) 运行 cd PROJ && python3 scripts/analysis/run_full_analysis_v4_1.py 生成当日分析报告(确认 live 模式、受益榜正确)。

【Stage 1.6 · 持续性度量 + 实测β（2026-07-09 回测重构·中长趋势发现器定位·失败不阻塞）】
1) `cd PROJ && python3 scripts/analysis/compute_persistence.py` —— 数据驱动持续性（期货 4 商品 Tushare 周度 yoy 序列 + 其余商品 warehouse 快照史）→ `data/weekly/persistence_metrics.json`：连续>20%周数(喂弹性分持续性系数)、⚡本周新突破、篮子20日市场确认。**弹性分 v2 依赖此文件**；缺失时报告自动退回渊图 persistence_type 判断（系数塌到 0.5，榜仍能出）。
2) `cd PROJ && python3 scripts/analysis/compute_realized_beta.py` —— 实测商品β（周度回归·2024起）→ `data/realized_beta.json`，受益榜「β」校准列。慢变量，**失败沿用上周文件即可**。
注：传导系数（demand_elasticity 档1v2）为慢变基本面，由 `compute_elasticity_tier1.py` 维护，**周任务不重算**；只有 revenue_ratio/purity 等基本面核校更新后才手动重算。

【Stage 1.5 · 龙鱼个股库同步（领域分库 2026-06-29：公司六维=龙鱼库公司级真源，已无 ingest 镜像步）】受益榜位为 Top 20，但**仅鲜价商品的真实标的可入榜**（缺价不算、不以占位股凑数）；标的池与六维/估值分均取自龙鱼五力个股库。
1) ~~同步六维到 longyu_scores.json~~ **【已弃用】**——领域分库后周报由 build_weekly_report 经 `lib_public_read.lookup_company` **实时读龙鱼库 records**（公司级真源），无需再 ingest 镜像。要让某股六维进榜，**确保它在龙鱼库有评分**即可：Stage 0.5[4] 的六维 LLM 评分（`score_with_llm`）已经 `record_writer.upsert_analysis` **自动落龙鱼库 records**——这就是「沙箱自动化跑分落库」。某股龙鱼库无评分则周报留『待跑分』，绝不以分位充总分。
2) 扩充标的池(凑向 20，可选)：从龙鱼个股库导出受益股，按模板(sync_longyu_universe.py --template)填好来源与可信度 cred_level（C0 一手 / C1 外资投行·专家纪要·董秘问答·行业数据商；国内券商为 C2；旧写法 P0/P1 脚本会自动换算）后，
   python3 scripts/data_collection/sync_longyu_universe.py --expand-universe data/weekly/universe_add.csv  # upsert 进 stocks_fundamentals.json + business_breakdown(受益关系)
   缺 data_source 或可信度、或可信度不是 C0/C1 的行会被拒收（铁律）；库内已订正过的可信度不会被导入覆盖（2026-12-01 priority 拆字段 · 白泽大宗 NOTE-20261201-001）。**新受益 ts_code 入池后，须经 Stage 0.5[1/3] batch_score 拉数 + [4] 六维 LLM 评分 → 自动落龙鱼库**，榜上其六维方能填入（沙箱自动化闭环）。鲜价补齐 + 标的入库后，榜自然向 20 收敛。
   注：龙鱼**财务/估值评分**(batch_score.py)与**六维 LLM**(score_with_llm_apiyi.py)均沙箱可跑（见 Stage 0.5）——若某股分值缺，可即时补跑；补不上的如实留『待跑分』，不阻塞出报告。

【Stage 2 · 双面交叉验证】对弹性 Top 20 受益公司，逐家三路取证：
- 渊图侧（来源等级按渊图 C 级）：该商品/公司的结构性支撑或约束(用 Stage 0 结果)。
- 龙鱼侧：**读龙鱼库公司真源**（build_weekly_report 已实时读 records：财务分/PE·PB 分位/六维/评级/thesis）；缺则标"待跑分"。**名称一致性闸**：ts_code 命中但记名≠本公司，退『待跑分』，不张冠李戴(见 GOTCHA-016 赣锋/雅化)。
- 新闻侧(WebSearch)：分别搜「公司名 受益/涨价/业绩/扩产」(成立面) 与「公司名 减持/停产/不及预期/回调/风险/库存」(证伪面)，各取 2-3 条，标信源等级(交易所公告/官方=C0；外资投行/专家纪要/董秘答投资者问=C1；国内券商/财经媒体/一般网页=C2；自媒体转录=C3)。
判「量价背离」(价涨但量/份额/业绩未跟上？)。给裁决：成立/存疑/证伪 + 置信度(高/中/低)。
写成 PROJ/data/weekly/crossval.json，schema 见 PROJ/data/weekly/crossval.sample.json：{"generated":"YYYY-MM-DD","companies":[{"name","commodity","verdict":"成立|存疑|证伪","confidence":"高|中|低","divergence":"...","support":[{"tier":"C0|C1|C2|C3","text","source"}],"refute":[{...}]}]}。
> **web 不可用时（2026-07-01 实跑遇 WebSearch 拒返）**：绝不编造新闻面。按下面**三级降级**处理：
> 1. **首选 WebSearch**：成立面/证伪面各搜 2-3 条（原流程）。
> 2. **WebSearch 拒返时 → 先用 WebSearch 取到公告页 URL → WebFetch 直取（2026-11-07 Doctor 裁 11A 改·10-11 已有 21 份公告实取）**：沙箱 web_fetch 有 provenance 闸（ERR-20260719-001：脚本自拼的东财/巨潮 API URL 不在 provenance 集内，直接 fetch 必被拒）。改法：用 WebSearch 搜「公司名 公告 减持/扩产/业绩预告」等，**只对 WebSearch 结果里出现过的公告页 URL** 调 WebFetch 直取；取到的公告按利多/利空逐条**读标题原文**定性后填 crossval 的 support/refute（标 C0 + source + 披露日；公告属一手）。WebSearch 取不到公告 URL 的公司 → **按原 fail-visible 报缺**：该公司新闻面留空、标『待核验』，收尾摘要如实列出报缺名单；**不得**自拼 URL 硬 fetch，也不得编造。
>    - 旧路（`fetch_announcement_evidence.py urls` 生成 URL → 逐条 web_fetch）在本环境不成立，仅当 URL 已出现在 WebSearch 结果中时 `parse --days 30` 解析步仍可复用。
> 3. **WebSearch/WebFetch 均拿不到时 → 沿用旧 crossval**：若既有 crossval.json 仍新鲜（≤7 天、带分级来源、过校验 gate）且本周价格数据同源，可沿用既有裁决并在收尾摘要里**如实说明「本轮 web 未刷新、沿用 N 天龄 crossval」**；下轮恢复再刷新。
> 无论走到哪级，**绝不编造**：查不到的公司新闻面留空、标『待核验』。

【Stage 2.5 · crossval 校验 gate（2026-06-24 新增·必跑）】写完 crossval.json 立即校验：`cd PROJ && python3 scripts/reports/validate_crossval.py`。退出 0=合格放行；退出 1=不合格（漏 name/verdict/divergence、support/refute 缺 tier/text/source 引用、verdict=成立/证伪 却缺正反面）→ 按打印的逐条问题**补全 crossval.json 后重校**，再进 Stage 3。（build_weekly_report 已内置同一 gate：crossval 存在但不合格会**中止 build**、拒绝静默渲染「待补」；crossval 缺失则允许·留空待补。）

【Stage 3 · 出报告】运行 cd PROJ && python3 scripts/reports/build_weekly_report.py
产出（2026-06-10 对齐脚本实际行为）：看板 HTML（dated『白泽周报看板-YYYY-MM-DD.html』+ 定名版『白泽周报看板_最新.html』）落 PROJ/周报/看板/（2026-11-23 迁出 AI4ME；AI4ME 只留同名 Finder 替身）；周报 MD **单份滚动**落 PROJ/周报/白泽周报_最新.md（项目层每周覆盖，outputs 目录不再放 MD）。
注：local_prep_health.json 若为空 `{}`（未写成/被覆盖），按"健康未知"处理——以 live store 实际新鲜度为准，不臆断本地 cron 成败。
渲染层确定性，沙箱无人值守可跑；看板模板已对接 O MY HTML 设计语汇（米白纸底·墨黑·印章红/暖金/翠绿配色预算·Noto Serif SC 题款·浮雕卡片·同比/弹性条形可视化），无需另装设计工具。
报告含**七节 / 四维分析**：①本周价格 ②受益公司榜 Top 20（弹性条 + 龙鱼六维·财务·PE/PB分位 + 量价背离裁决一体）③**商品维度归因**（每鲜价商品涨价/环比/持续性/受益传导 Top + 风险旗标）④双面交叉验证逐家 ⑤**风险与配置建议**（按商品风险旗标 + 通用纪律，附「非投资建议」声明）⑥数据缺口 ⑦C0/个股库升级清单。六维/估值缺位一律『待跑分』，未满 20 家时榜尾如实说明原因。**2026-09-11 起含「三·附2 渊图价格层取数」（AI 硬件渊图参考价·不入弹性·自动带出，无需手工）**。
若 live 模式为 empty(本地 cron 未跑成)，看板自动呈"待核验态"——明确提示"本地预备未生效"，并附 C0 升级命令(scripts/automation/weekly_local_prep.sh 或手动三步)。

【Stage 3.5 · 端到端健康自检（2026-06-24 新增·必跑）】出报告后跑：`cd PROJ && python3 scripts/reports/weekly_health.py`。只读自检本轮关键产物（鲜价 commodity_prices_live / **龙鱼库 records 在位**（沙箱设 BAIZE_DATABASE_ROOT 才找得到，见前置）/ 周报 MD / 双面 crossval）存在性 + 新鲜度（周更 >8 天=过期；**事件驱动品种按 EVENT_DRIVEN 单列阈值**，如六氟化钨 45 天·2026-08-11 增）+ crossval 合格性 → 写 `data/weekly/_health.json`（overall ok/stale/fail · 含 target_date 字段·A·sub1 · 2026-07-01 补）。缺关键产物=fail、过期=stale。产物供海螺姑娘资产看板 conch survey 读取 →「白泽产出库·business_breakdown.db」节点按健康发光告警（无需主动推送）。收尾摘要附 overall 与缺/过期产物。

**紧接着跑龙鱼库自检**（G-X45 第三批 · 2026-07-01 新增·必跑）：
`python3 ~/Documents/Database/龙鱼-标的分析库/scripts/longyu_health.py`
—— 只读扫 records/*.json 最新 mtime → 写 `Database/龙鱼-标的分析库/_health.json`（overall ok/stale/fail，阈值 stale≥10d）。脚本认前置里导出的 `BAIZE_DATABASE_ROOT`（或独立 `LONGYU_DATABASE_ROOT`/`LONGYU_RECORDS`）。产物供海螺姑娘资产看板 conch survey 读取 →「龙鱼基本面库」节点按健康发光告警。收尾摘要末尾附一行「longyu health: {overall} · target={target_date} · n_records={N}」。

【Stage 4 · 精致看板呈现（工作流收尾·最后一步）】这是周日工作流的最终交付步，务必执行。（build_weekly_report 每次同时产「日期版 白泽周报看板-YYYY-MM-DD.html」与「定名版 白泽周报看板_最新.html」，二者内容同一；呈现用**定名版**，免日期跳变混淆。）
1) 打开 白泽周报看板_最新.html 自检版面——题款/印章、KPI 四宫、价格卡（鲜价含同比条+信源徽、缺价呈斜纹『待核验』）、受益榜弹性条、双面交叉验证卡、缺口区是否齐整且配色雅致；数据须与 MD 周报一致、无占位冒充。
2) 用 present_files **先呈定名版看板 白泽周报看板_最新.html，再呈 PROJ/周报/白泽周报_最新.md**（看板为主交付物，置于最前）。
3) 附一句话白泽口吻摘要：本周价格新鲜度（鲜价 N 种/全集 M 种）、受益 Top3、交叉验证 X 家成立/Y 家存疑/Z 家证伪/W 家待跑分。
4) **同步侧栏 Artifact**（id=`baize-weekly-dashboard`，2026-06-12 老师定 · 2026-06-14 改脚本化）：**务必执行——这是数据进侧栏看板的唯一通路，漏掉则卡片停在上次日期**（2026-06-14 实测：Stage 3 出活但本步漏跑，侧栏滞留 06-12）。两步：
   ① 跑同步脚本（一条 bash，幂等）：`cd PROJ && python3 scripts/reports/sync_to_cowork_artifact.py`（源与暂存都按脚本位置定到项目内，无需 env；2026-11-23 起不再经 AI4ME）。 脚本自动：取定名版看板 → 注入 `cowork-artifact-meta`（name=白泽大宗综合周报 / 描述首句『更新时间：<北京时刻>』）→ 首行 dateline 改『更新时间：<北京时刻>』（D.date 变量保留供新鲜度计算）→ 删 Google Fonts 外链 + 本地字体回退 + 补 `color-scheme:light` → 写 `PROJ/reports/artifact_stage/baize-weekly-dashboard/index.html`。脚本打印 `OK 写: <绝对路径>` 与 `DESC ...` 行——记下写出路径供下一步。
   > **⚠ 2026-11-14 注：② 已被云端班规覆盖、勿照此执行。** 定时任务 `trig_01Q6uYGehyN5tpEnazW5ht1U` 的 prompt「看板推送」段（2026-11-12 改 · 11-13 加 (Cloud) 标题）规定：跑 `brain/.tools/artifact_fragment.py` 生成片段 → stage 并核 sha → 会话自带 `Artifact` 工具按链接原地发布到托管页「Baize Weekly Dashboard (Cloud)」（slug 见 `brain/.tmp/artifact-publish/hosted-pages.json`）→ 失败登记 `pending-artifact-push.jsonl`。下面 ② 的 update_artifact 写法仅留作历史；交互会话手推也按托管页做。
   ② 调 `mcp__cowork__update_artifact`（deferred 则先 ToolSearch `select:mcp__cowork__update_artifact`）：`{id:"baize-weekly-dashboard", html_path:"<上一步脚本打印的 index.html 绝对路径·须 host 可见>", description:"<脚本打印的 DESC>", update_summary:"周报 YYYY-MM-DD 重渲"}`。
   自检：脚本 stderr 无 WARN（外链残留/未找到 token）才推送。此步失败仅警告不阻塞收尾，但**必须在收尾摘要里如实报「侧栏未同步」**，不可静默跳过。
（如需进一步美化或改版式，改 scripts/reports/build_weekly_report.py 的 _HTML_TMPL；勿在产物 HTML 上手改，否则下周重渲覆盖。）

【Stage 5 · 汇总只读层 ingest（additive · 失败不阻塞）】把本周散落 JSON 汇进**锁定的数据层宏观库** `~/Documents/Database/宏观-大宗商品/business_breakdown.db`（看板按此读 ingest_meta 判新鲜度；脚本默认即写此路径，读 JSON 仍走 PROJ/data）作查询/同比/完整性读模型——**只加表(6 warehouse 表 + ingest_meta；2026-07-09 增 board_snapshots 受益榜周快照·回测闭环)，不改 fetch/sync/build 任何连接器，不动该库既有表**。一条 bash（幂等·按 generated 周快照累积）：
```bash
cd PROJ && python3 scripts/database/build_warehouse.py
```
产出 6 表：price_snapshots / **benefit_relations**（原 fundamentals·受益关系） / crossval / web_probes / proxy_prices / **board_snapshots**（受益榜周快照·2026-07-09 增·回测闭环）。（**领域分库 2026-06-29**：`stock_scores` 评分镜像已弃用、不再构建——公司六维改读龙鱼库；库内旧 stock_scores 表冻结保留不 drop。）此步**失败仅警告不阻塞收尾**（如某挂载盘不支持 sqlite 直写——删 -journal 受限报 disk I/O error——则本步跳过，下次真机/可写环境补跑即可，不影响周报与看板交付；或走 /tmp 副本往返再 cp 回）。回退：`python3 scripts/database/build_warehouse.py --drop`。

收尾自检：报告里是否还有答不出来源的数？有则改回『待核验』。绝不让占位/样本数冒充真实行情。