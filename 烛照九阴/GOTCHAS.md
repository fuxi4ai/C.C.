---
title: 烛照九阴 · GOTCHAS（已知坑）
tags: [烛照九阴, gotchas]
created: 2026-07-19
updated: 2026-12-03
status: active
type: resource
project: 烛照九阴
---

# 烛照九阴 · GOTCHAS（已知坑）

> 排查超过一轮的问题都该记录在这里。CC 遇到报错并解决后**立即**回写，无需 Doctor 提示。
> 本文件 2026-07-19 补建——此前 烛照九阴 缺 GOTCHAS.md（REQ-F2 标了 [x] 但漏了本项目）。

## 格式

```
## [ERR-YYYYMMDD-NNN] 简要描述
**状态**: 🔄 待修复/已修待验 / ⚠️ 已知风险；✅ 已修复（**仅由 Doctor 或指定独立验收方落，实施者不得自标**）（⏳ 旧状态词 2026-08-26 迁移专场退役）
**现象** / **根因** / **判别信号** / **正确做法** / **来源**
```

<!-- 2026-09-14 错题本积压复盘（Doctor「审查并修复」批全案 · 未闭环 11 条=已修待验 9 + 真待修复 1 + ⚠️ 1）：
     9 条已修待验证据实读核过（gen L1040 升维注释 / dim1·dim3 按 date 重复=0 / fetch_fred_ust bootstrap 三防线 L22-26 /
     SA_WRITE_CODE L160+L218 / cn_index_daily 655 行 / industry_signals 09-07 viewpoint_owner 空=0 /
     ipo_coverage 覆盖 20260817-20260915 complete=1 / plist SHA 双端一致 / 黄横幅 Gateway 回读命中）· ✅ 落签归 Doctor。
     真积压 2 条防再犯已提炼 README（stock_tracking 回写入链待授权 · RAW_RECAP_DIR 派生风险观察）。
     消化后计数：🔄 待修复 = 1（ERR-20260911-001）· ⚠️ = 1（ERR-20260830-001）· ✅ 2026-09-14 晚 Doctor 批「批准收取」→ 9 条已落签（CC 代记）。 -->

---

## [ERR-20260722-002] 生成器「已部署到 Cowork artifact」日志误导——写的是非规范本地镜像，非 live 真身

**状态**: ✅ 已解决（根因坐实 + 生成器误导文案已正名 2026-07-22；ARTIFACT_ROOT 是否统一为可选优化、非缺陷，暂不动）

**现象**：手动跑 `gen_daily_report.py`（正式模式）日志打「🚀 已部署到 Cowork artifact → ~/Documents/Claude/Artifacts/...」，看着像 live 卡片更新了，但 Cowork 卡片其实没变——非手工 `update_artifact` 不动。

**根因坐实**（2026-07-22，`readlink` 确认**非软链**）：
- `config.ARTIFACT_ROOT = <Documents>/Claude/Artifacts`（`config.py:52`，`PROJECT_ROOT.parents[3]`）——生成器 `_deploy_to_artifact` 写这里。
- Cowork **真身**按 `list_artifacts` 的 `path` 落在 `~/Claude's workspace/Artifacts/{id}/index.html`（本环境 Cowork 工作区，另一物理目录；疑自 06-30 gateway 切换后与 Documents 镜像脱钩，参 [[artifact存储机制]]）。
- 两者不同源 → 生成器的文件写只更新**非规范镜像**，Cowork 不读它。

**关键澄清（勿再误判）**：**live 卡片并非不更新**——定时链 SKILL（`Scheduled/zhuzhao-market-fetch-daily-report` step 6.5）每天独立做 §6.5 兼容转换后调 `update_artifact` 推真身，日更正常。缺陷只在**生成器自身的文案**：`_deploy_to_artifact` 的 `🚀 已部署到 Cowork artifact` 日志 + `无需手工 update_artifact` 注释（gen_daily_report.py ~line1405）给手动运行者**假信心**。

**判别信号**：改了报告、生成器打「已部署」，但 Cowork 卡片不变；手工 `update_artifact` 后才变。

**正确做法**：更新 live 卡片**只认 `update_artifact`**（daily 走 step 6.5；手动改后须自己补一发 `update_artifact`，html 取生成器写出的自包含 index.html）。**已改（2026-07-22 · Doctor 批）**：生成器 `_deploy_to_artifact` docstring/日志/meta 描述 + line44 注释已正名——日志由「🚀 已部署到 Cowork artifact」改「🪞 已写本地 artifact 镜像（非 live·真身走 update_artifact）」、meta 改「定时链 step 6.5 经 update_artifact 推送」、docstring 明写此目录非 live 真身。逻辑零改、py_compile 过。**仍开放（可选优化·非缺陷）**：是否把 `ARTIFACT_ROOT` 指向真身或删镜像——直写 `~/Claude's workspace/Artifacts` 能否被 Cowork 认、manifest 刷不刷均未验，Doctor 定「暂不动」。

**来源** → logs/2026-07-22-成交额口径纠偏与条幅两行artifact推送.md · [[artifact存储机制]]

---

## [ERR-20260722-001] 日报把 market_amount_daily 成指代理当「两市/全市场成交额」显示——系统性低估约2成

**状态**: ✅ 已解决（2026-07-22 换源）

**现象**：Doctor 第一性原理核成交额，发现日报「两市总成交额」07-21 显 2.38万亿，与新闻全市场读数（~2.97万亿）差约 0.5–0.6万亿。

**根因**：`gen_daily_report.py` 取 `market_amount_daily.total_trillion`＝「沪成指+深成指」**指数成分股**加总代理（漏北交所+深市非成分股），却标签「两市总成交额」「全市场成交额」。逐日比全口径低约 **0.5–0.6万亿 / ~20%**，非常稳定。该代理还喂 `kcap()` 容量模型 → K_cap 长期偏紧、主线放行偏少（kcap 经验表 1/2/3万亿本是全口径心智，Doctor 2026-07-22 确认）。

**判别信号**：日报成交额比同日新闻全市场读数低约 0.5–0.6万亿（~2成）即中招；或对照 `daily_market.volume_trillion` 差一个恒定 gap。

**正确做法**：日报成交额统一取 `daily_market.volume_trillion`（全A含北交所）+ `WHERE volume_trillion>0`（挡 ERR-20260719-003 的历史 0-fill）；显示+K_cap 同源；标签「全市场成交额」名实相符；kcap 不重标（全口径心智）。历史长序列量能研究仍按 ERR-20260719-003 用 index_research.db。

**来源** → logs/2026-07-22-F4虹吸窗口20到10与ipo_date误标修正.md（同日 A 档换源）· 决策记录 2026-07-22 F4 条

---

## [ERR-20260719-003] daily_market.volume_trillion 历史全 0 非 NULL——名义覆盖 1584 日实际仅 32 日

**状态**: ✅ 已解决（2026-08-09 全量回补收口 · A2 双综指口径）

**收口（2026-08-09）**：旧段 1552 行（20200102→20260602）全量回补、0 值清零。口径 **A2 = 000001.SH + 399106.SZ 双综指**（tushare index_daily，千元→万亿）；对 20260603 起 B 本地加总口径（全A含北交所）实测缝差 -0.6~-0.8%（10/10 近期样本；残差即北交所量级——双综指不含、B 池含）。**daily_market.volume_trillion 自此 = 本地可回测的真全市场成交额长序列（2020+，旧段缺北交所 <1%）**；下文「连带」「正确做法」中与之冲突的旧指引以本收口为准。教训加一条：初版脚本（08-08）合成口径含 399001.SZ——本条早已警示其不可用于历史（2015-05 成分 40→500 扩容断点 + 成分股非全市场），起草时未读全条目、docstring「预计 <2%」亦未先实测；幸 dry-run 口径校验当场逮住（10/10 样本 -20~23%），换双综指重填覆盖。工具：`剑酒青丘/infrastructure/取数工具/refill_daily_market_volume_a2_20260809.py`（v1 已 _DEPRECATED_）；快照 `market_data.db.bak_20260808_volume` / `bak_20260809_volume_a2` 留档至 08-15 批次清理。**注意**：本条只解数据缺口；风险日报「成交额定源裁定（甲案）」的前提「volume_trillion 仅 2026-06 起」已破——甲案是否修订另案请 Doctor 裁。

**现象**：对该列做滚动 252 日分位，近期分位恒≈1.0——历史 0 垫底，任何近期值都是"史高"。

**根因**：`volume_trillion` 20260603 起才回填（与 stock_daily 扩容同日启动的 enrich），之前 1552 行填 **0 而非 NULL**——缺数当 0（ERR-20260719-002 同族，这次是在数值列上）。

**连带**：`market_amount_daily.total_trillion` 是「沪+深成指」**指数加总代理**（0717=2.12 vs 真两市 2.67 万亿，缺北交所+深市非成分），且仅 2025+。~~本地不存在可回测的真两市成交额历史序列~~（2026-08-09 起失效：`daily_market.volume_trillion` 已回补为 2020+ 真全市场序列，见本条目收口）。

**判别信号**：`SELECT COUNT(*) FROM daily_market WHERE volume_trillion>0` 与总行数比对（32 vs 1584）；或分位分布中位=1.0。

**正确做法**：用前先查非零覆盖；长历史量能研究改用 `index_research.db` 的 **000001.SH**（沪市全市场口径，2010+ 稳定）或 **399006.SZ**（创业板，与标签同体）指数 amount；**深成指 399001.SZ amount 有 2015-05 成分 40→500 扩容断点，不可用于历史**。（2026-08-09 收口后：2020+ 全市场研究首选 `daily_market.volume_trillion` 本列——旧段 A2 双综指、新段本地加总，缝差 <1%；2010+ 更长历史仍走 index_research.db。）

**回补路径**：tushare 大盘接口（Doctor 终端跑，非沙箱）。

**来源** → `AI4ME/CC-遗漏风险因子回测-成交额与浮盈-20260719.md` §二（2026-07-19 首轮跑数中被分位分布异常暴露）

---

**追记（2026-11-19 · 同一断点在 `market_amount_daily` 里，口径说明没有写）**：`market_amount_daily.total_trillion` 由 `烛照九阴/scripts/fetch_market_amount.py` 取 000001.SH 加 399001.SZ 的成交额相加而成，上面所说的深成指 2015-05 断点就在这张表里：`sz_trillion` 从 2015-05-19 的 0.0848 跳到 05-20 的 0.4500（同日 `sh_trillion` 0.694 到 0.806），深/沪之比年均在 2010 至 2014 年为 0.12 至 0.13、2016 年起为 0.56 至 0.79（CC 与独立核对者各自实跑）。所以这张表 2015-05-20 前后不可比，凡用百日窗口的统计要到 2015-10-19 才是纯新口径。`Database/Market-Data/MANIFEST.md` 把它写作「tushare 沪深两市官方口径」，没有提成份指数与断点，另把适用范围写成「2010 前长史专用」（该表 2010-01-04 才开始，疑为「2020 前」之误）；两处待行情库维护方订正，CC 没有改 MANIFEST。触发：风险日报原子量尺第一批实算拿这张表当 2010 年以来的可比长史，独立核对查出；见风险日报 GOTCHAS `NOTE-20261119-003`。状态维持原条的 ✅，本追记所述 MANIFEST 订正为 🔄 待办。

## [ERR-20260719-002] 校准工具把 F4「无 IPO 数据的日子」静默记成「未触发」——可评日虚高 2.6 倍，lift 被低估

**状态**: ✅ 已解决（2026-07-19 修 `calibrate_risk_factors.py`）

**现象**：`五因回测校准_20260719.md` 里 F4 可评日 **1581**，而同表 F1/F3/F5 只有 610/606/610。且 F4 阈值扫描 400亿/500亿 档显示 **n=0 触发**，与纪要「滚动20日 max=712亿」直接矛盾。

**根因（两处，独立）**：

1. **缺数当未触发**。原码只在**整张 ipo 表为空**时返 `None`（不可评）：
   ```python
   if not DATA["ipo"]: out["F4"] = None
   else: s = sum(...); out["F4"] = bool(s >= th)   # 表非空 → 每天都可评
   ```
   而 `ipo_daily` 实际只覆盖 **20240102 → 20260716**。2020–2023 约 970 个交易日无数据、滚动和恒为 0 → 判成 `False`「未触发」。
   **F1/F3/F5 本来就是对的**（都用 `anyN` 标记本窗口内是否真有数据点），**只有 F4 这一支漏了**。

2. **样本终点切掉了唯一的尾部事件**。全样本里滚动20日历日募资 ≥400亿 的**只有 20260716 一天（712.2亿，长鑫科技单笔 666亿）**，第二名 20260701 仅 376.6亿。而校准样本终点是 20260714——差两天，正好排除。纪要 §一 明写「F4 尾部几乎由长鑫科技单笔 666亿 驱动」，故那份报告的 F4 描述的是**一个没有它自己主导事件的世界**。

**影响**：

| | 错误值 | 修正后应为 |
|---|---|---|
| F4 可评日 | 1581 | ~610 |
| F4 触发率 | 2.1% (33/1581) | ~5.4% (33/610) |
| F4 lift | 1.55 | ~1.70（基准从全样本 3.9% 回到窗口内 ~3.59%） |

注意方向：**lift 是被低估而非高估**，F4 比报告显示的更有区分力。

**判别信号**：单因子表里某因子的「可评日」显著高于同表其他因子，而其数据源覆盖并不更长。

**正确做法**：按 F5 的写法判可评——检查**本窗口与数据覆盖区间是否有交集**，无交集返 `None`。已实装：
```python
_lo_cov, _hi_cov = min(ipo), max(ipo)
if d <= _lo_cov or lo >= _hi_cov: out["F4"] = None
```
**附带收益**：若 `ipo_daily` 某天起停更，F4 会自动转「不可评」而非静默「未触发」——把静默失败变成显式缺口。

**边界**：只影响 F4 的**统计口径**，不影响日报的当日实时判定（日报读的是当日真实 ipo 数据，不走本回测路径）。

**同族**：[[通用教训]] G-X75（相减前确认两边可比——「无数据」与「未触发」不是一回事）· G-X67（静默截断）· G-X8（已落盘假象）。**元讽刺**：本条是在验证 G-X75 那次改动所产出的报告里发现的。

**来源** → logs/2026-07-19-口径对齐-龙鱼订正与F5债腿降层.md

---

## [ERR-20260719-001] stock_daily 的票池 2026-06-03 从「前 800」扩到全市场，跨此日的截面统计会被宇宙切换污染

**状态**: ✅ 已解决（口径已明确，做法已定）

**这不是缺数，是设计。** `Market-Data/market_data.db` 的 `stock_daily` 研究范围由 Doctor 设定为**市值/流动性靠前的约 800 只 + 渊图内浮现的额外标的**——不是全市场快照。2026-06-03 起扩容到全市场。

**实测边界**（read-only 查 `market_data.db`）：

| 年份 | distinct ts_code |
|---|---|
| 2020 | 736 |
| 2021 | 759 |
| 2022 | 803 |
| 2023 | 826 |
| 2024 | 833 |
| 2025 | 878 |
| 2026 | **5541** |

按日定位：**2026-06-03 当天 876 → 5511，一日跳 +4635**。2026-05 及以前月份稳定在 878~882。

**危害**：任何**跨 2026-06-03** 的**截面占比类**统计，分母凭空变大 6.3 倍——市场宽度、涨跌家数占比、创新低占比、高位股占比、集中度，全部失真。而且**不报错**：脚本照跑、图照出，只是 6 月 3 日那天所有比例指标出现一个纯人造的台阶。

**判别信号**：任何按日的「XX 占比」时间序列在 2026-06-03 出现无法用行情解释的断层；或 `count(distinct ts_code) group by trade_date` 在该日跳变。

**正确做法**：跨期截面统计**必须锁固定宇宙**——先取一个在全区间都有数据的票池再统计。回调级别判别器即锁 **729 只固定池**（`AI4ME/回调级别判别/`），这是范式，不是特例。**只做 2026-06-03 之后的分析可以用全市场**，但要在产物里写明起始日，否则下一个人接手会跨回去。

**边界**：本条只约束**截面占比**类统计。个股时间序列（单只票的价格/成交）不受影响——扩容只加票、不改已有票的历史。

**来源** → `logs/2026-07-18-回调级别判别器.md`（坑首次暴露）· 本条 2026-07-19 由 Doctor 确认设计意图并补全边界日期

---

## [ERR-20260721-001] zhuzhao 任务 /tmp 副本域下 `DATABASE_ROOT.parent` 拼第三方路径全部失效——A6 断更 / B6 不可读 / 级别读数块消失,三症同根

**状态**: ✅ 已解决(2026-07-21 修 gen_daily_report.py ×3 + calibrate_risk_factors.py ×1 + config b6.universe;Doctor 批清单后落地)

**现象**:S2 首份日报(数据日 20260720)三症并发:①A6「最新分位 p91(数据截至 2026-07-17·当日缺→不可评)」;②B6「缺数·分位不可得(stock_daily/宇宙不可读)」;③回调级别读数块整体消失(全文 0 处渲染)。温度「共振1/1」——环境层三盏仅 F1 可评;B6 实际 p96 本应亮灯,当晚真值应为「共振2/3」,读数被低估。

**根因**:zhuzhao 日更任务按 0623 管线 PRD 走 /tmp 副本域(`ZZJY_DATABASE_ROOT` 覆盖 `config.DATABASE_ROOT`)。凡以 `DATABASE_ROOT.parent` 拼「Database/ 之外的第三方路径」者,任务域下全部指向不存在的 /tmp/...:

- grade_section 的 adjustment_grade.py 路径 → subprocess 双分支 FileNotFoundError 被 `except: continue` 静默吞掉 → **`--update` 从未在定时 run 里执行过** → index_research.db 断更在 0717 → A6 当日缺;
- B6 的 universe_fixed.json 路径 → json.load OSError → 「不可读」。

A6 自身的 index_research.db 路径用 OUTPUT_ROOT(PROJECT_ROOT 锚)→ 读到真库,只是库没人更新。**数据本体全程无缺**:stock_daily 更到 0720、729 池当日截面 727 只、B6 只读复现 3.4s 出数(p96)。0718 部署当天的「三分支实测」全部跑在开发环境真路径下,任务域首个交易日(0720)即翻车——**开发环境实测 ≠ 任务沙箱域实测**(G-X8/G-X51 同族)。

**判别信号**:日报 A6/B6/级别块任意组合「不可评/不可读/消失」,而同款命令终端手动跑一切正常;`index_research.db` 的 max(trade_date) 落后 `stock_daily`。

**正确做法**:任务域内引用 Database/ 之外的资产,锚一律取 `PROJECT_ROOT`(脚本真实位置)或 `OUTPUT_ROOT`,禁用 `DATABASE_ROOT.parent`;config `b6.universe` 语义=相对 OUTPUT_ROOT。凡新增跨域路径,须在 `ZZJY_DATABASE_ROOT=/tmp/空目录` 模拟下断言可达再上线。静默吞噬按 0714 根治口径改 fail-loud(stderr 一行 + 日报灰字占位)。

**断点回补**:2026-07-21 Doctor 终端 `adjustment_grade.py --update --json` 一次补齐三指数 0720+0721(各 +2 行),同时反证 token/网络/接口全程无恙。

**来源** → 本场会话(2026-07-21,日志待 /save)· 承 [[2026-07-19-口径对齐-龙鱼订正与F5债腿降层]] S2 线 · PRD B 组 B1/B2 的数据链前提

**补注（2026-07-21 · 四件核验闭环时发现）**：修复上线后仍撞到 ③ 的一个**新变体**——最新正式报（0721·某次自动生成）级别读数块显示 fail-loud 占位「级别读数不可用」，而**工具与数据本身健康**：只读 `adjustment_grade.py --json` 当场返回 `L3(急跌型)·confirm=true·dd244 -15.69·ep14`。即：路径修复已生效（占位=显式化起效、非静默消失），但**某次自动生成进程里 subprocess 两分支仍全败**，根因未定（已排除 `ZZJY_DATABASE_ROOT` 覆盖——工具不吃该 env）。**Doctor 终端真实 shell 重跑 `python3 tools/gen_daily_report.py` 即补齐 L3**。教训：占位≠数据坏；「手动 regen 正常 ≠ 定时链路正常」，定时环境是否复发须在下次 10:00 run 后查 stderr `[grade_section]` 行确认。

---

## [ERR-20260722-004] `market_data.db` 中断写留下热日志(-journal) → 只读(mode=ro)打开报 `attempt to write a readonly database`,日报 regen 取数当场崩
> 原编号 ERR-20260722-001 与 L54 条撞号（内容无关），2026-11-05 审计订正 改号为 -004（-002/-003 已占用）。

**状态**: ✅ 已解决(2026-07-22 · Doctor 终端 `sqlite3 <db> "PRAGMA quick_check;"` 触发自动回滚,-journal 清除,regen 跑通)

**现象**:`gen_daily_report.py` regen 在 `gather()` 第一句 `md.execute("SELECT trade_date,etf_code,pct_chg FROM theme_etf_daily …")` 即抛 `sqlite3.OperationalError: attempt to write a readonly database`。诡异点:是 **SELECT**、且连接明明是**只读**打开(`sqlite3.connect(f"file:{MARKET_DB}?mode=ro", uri=True)`,脚本 line 296)。

**根因**:`Database/Market-Data/market_data.db` 旁挂一个 **9.4MB 的 `market_data.db-journal`(回滚日志)**——上游一次写入(大概率句芒行情更新)**写到一半被中断**,留下「热日志」。SQLite 打开一个带热日志的库时,**必须先回滚这条半截事务**才能给出一致视图;而 `mode=ro` 只读态**写不了**(回滚要写主库),于是把「我需要写但写不了」报成 `attempt to write a readonly database`。**不是文件权限问题**——库(600)与目录对属主可写,`os.access(...,W_OK)` 为真。

**判别信号**:① 报错落在**只读连接的 SELECT** 上、措辞是「readonly database」——十有八九是热日志,不是 chmod;② 库目录里有 `*.db-journal`(回滚模式) 或未 checkpoint 的 `*.db-wal`;③ 同库同命令换读写方式打开就好。

**正确做法(修复)**:让 SQLite **读写打开一次触发标准崩溃恢复**——Doctor 终端 `sqlite3 <db> "PRAGMA quick_check;"`(读写默认打开 → 回滚半截事务 + 删 -journal + 顺带查完整性)。回滚会**丢弃那次没写完的更新**(库回到上一致状态,安全);之后让上游更新重跑补数即可。**铁律:切勿手动 `rm` 掉 -journal**——那会丢失回滚信息、直接毁库。CC 不在沙箱对生产库跑写命令(挂载盘=Doctor 真实 Documents,沙箱写即写真库),恢复命令一律交 Doctor 终端。**动前先 `lsof`/`ps` 确认没有进程正在写该库**,别在活事务上回滚。

**与 07-21 的互链(强候选·未坐实)**:ERR-20260721-001 补注里「某次自动生成 subprocess 两分支全败、级别读数不可用、根因未定」——**极可能同一失败类**:热日志/中断写落在挂载盘 DB,只读打开崩溃恢复失败。惟当时是 `adjustment_grade` 读 `index_research.db`、今日是 `gen_daily_report` 读 `market_data.db`,**不同库**,故只标强候选、非同一实例坐实。下次定时 run 若再现,先查目标库有无 `*-journal/*-wal`。

**上游隐患(待另治)**:热日志说明句芒行情更新链路存在**中断写**风险(被 kill / 崩 / 挂载抖动)。根治应在更新脚本:写入包事务 + 完成即 checkpoint/清 journal;或换 WAL 并定期 `wal_checkpoint(TRUNCATE)`。归入 disk-I/O 家族 TODO。

**来源** → brain/logs/2026-07-22-五因regen验收与resume开声固化.md · 承 [[2026-07-21-级别读数占位根因定位与语音链路坐实]] disk-I/O 线


## [ERR-20260722-003] 沙箱经 FUSE 整库写回，大表(stock_daily)不 durable 落 Mac 真实盘 → 日报隔天退回

**状态**: ✅ 已根治（2026-07-22 写库迁 Mac 原生 launchd · plist 指向 `ops/mac_daily_marketdata.py` 在产、.sh 版已弃归档 · 2026-08-08 复盘补标；通用层 FUSE 隐患由「沙箱写库优先交 Mac 原生侧」规覆盖）

**现象**：Doctor 报「复盘日报 artifact 落后一天」。07-23 中午库里 `stock_daily`/五张烛照表停 07-21、唯 `daily_market` 到 07-22。句芒 07-22 日志明写当时已把 07-22 落进 stock_daily（+5526、原子 mv、immutable 复读验过 max=20260722），但 **Doctor 自己 Mac 原生盘复核仍 stock_daily=20260721**。

**根因**：句芒/九儿写库走「整库拷 /tmp → 改 → `mv` 覆盖回挂载盘」。这条 mv 覆盖经 Cowork 的 FUSE 桥回写 Mac 真实文件时**大写入不 durable**：5526 行的 stock_daily 新页没落住、1 行的 daily_market 侥幸落住 → 单表回退。**非 Tushare 缺数、非日报逻辑 bug、非读缓存陈旧**（Doctor 原生盘亲测坐实是"写没落住"＝A 类）。

**判别信号**：① 某表沙箱内写完复读 OK、隔数小时/换进程读又退回旧值；② 大表退回、同库小表存活＝页级部分持久化特征；③ 到 Mac 原生盘复核最新交易日即定 A(写没落)/B(读脏)。

**正确做法（根治）**：写库任务挪回 **Mac 原生 launchd**（本机 ext 写即 durable、无 /tmp mv、无 FUSE），沙箱侧改只读消费。见 `烛照九阴/ops/`（Phase 1）+ [[烛照九阴/architecture/决策记录]] 2026-07-22 迁移条。**缓解（未采）**：写锁 + mv 后 fsync + 丢缓存新连接复读重试。

**同族**：disk-I/O 家族（ERR-20260719-003 历史 0-fill · 五因场热日志 -journal）· 句芒「放回必 cp→原子 mv、绝不 cp 盖原文件」。**来源** → brain/logs/2026-07-22-日报隔天退回根治与Mac原生Phase1.md

## [ERR-20260728-005] 同库两个「全市场成交额」定义相差 25%，无一处注明（同名异义）
**状态**: ✅ 已裁定（2026-07-28 甲案·Doctor 批）：按用途定源＋禁跨源——分位/比值/回测类锁 `market_amount_daily.total_trillion`、水平显示/容量类锁 `daily_market.volume_trillion`；见 `Database/Market-Data/MANIFEST.md`「双源定源裁定」节。（2026-08-08 复盘补同步：本条「待择一」系档案滞后——甲案同日已批、状态行未回写，NOTE-20260719-001 族）（**2026-08-09 乙案修订·Doctor 批**：成交额条改为 2020+ 全锁 `volume_trillion`，`market_amount_daily` 降 2010 前长史专用+对撞监控；甲案「少计属口径特征非误差」前提被实测证伪——两源比值日摆 1.18–1.79、252 日分位差中位 3.2pp/max 29.4pp。阈值分位等效重锚 0.045→0.030 等，详见 MANIFEST 定源裁定节）
**优先级**: 🔴 高（任何「全市场成交额分位」选错源结论即偏 25%）
**触发场景**: `daily_market.volume_trillion`（≡SUM(stock_daily.amount)/1e9·全A逐股加总·20260727=2.089万亿）vs `market_amount_daily.total_trillion`（tushare 沪深两市官方口径·同日 1.6649万亿），系统性 +25~26%。
**解决方案（临时）**: 已在 `Database/Market-Data/MANIFEST.md` 加「同名异义警示」节；正式择一并统一消费方待 Doctor 裁。
**预防措施**: 新表引入时先做「同名概念对撞检查」；25% 级安静偏差比全 0 伪列更危险（后者一眼可穿）。

## [ERR-20260728-006] 涨跌停家数双源不一致（差 3–22%），远超 MANIFEST 声明的 ±2 家
**状态**: ✅ 已裁定（2026-07-28 甲案·Doctor 批）：`emotion_cycle` 存量链锁 `daily_market.limit_up/down` 不换（390 天分位历史自洽·换源=断代重校）；新增用途一律 `limit_list_daily`（个股级清单真源·连板梯队必经）；见 `Database/Market-Data/MANIFEST.md`「双源定源裁定」节。（2026-08-08 复盘补同步：本条「待择一」系档案滞后——甲案同日已批、状态行未回写）
**优先级**: 🟡 中
**触发场景**: `daily_market.limit_up/limit_down` vs `limit_list_daily` 计数：0723 涨停 127 vs 116、0727 119 vs 111、0720 跌停 257 vs 210（差 22%）。日报快照与 emotion_cycle 走 daily_market 支。
**预防措施**: 同上「同名异义对撞检查」；emotion 引擎若换源须整体重校分位。

## [ERR-20260728-007] `daily_market.max_consecutive` 与 `emotion_cycle.total_volume` 为 volume_trillion 同族伪列（未登记过）
**状态**: ✅ 已定性（勿用）（2026-08-09 注：`volume_trillion` 本体已 A2 回补修复、ERR-20260719-003 收口，并从 MANIFEST 伪列黑名单摘帽；本条对 `max_consecutive` / `seal_rate` / `total_volume` 继续有效）
**优先级**: 🟡 中
**触发场景**: `max_consecutive` 首个非零 20260603（此前全 0 非 NULL·与 ERR-20260719-003 同族同源）；`emotion_cycle.total_volume` 284/390 行为 0（与 seal_rate 死列同家）。
**预防措施**: 伪列黑名单从单列扩为族：volume_trillion / max_consecutive / seal_rate / total_volume；回测取列前先做「量纲/符号/覆盖/披露制度」四查。

## [ERR-20260728-008] north_flow 语义翻转日精确定位 20240819，且 daily_market.north_money 为同一污染的镜像列
**状态**: ✅ 已定性（补充 ERR-20260727-004）
**优先级**: 🟡 中
**触发场景**: 20240816 net=−6774.99 → 20240819 起 north_money ≡ hgt+sgt（买卖成交总额·2025-26 零负值）。`daily_market.north_money` 与其同日完全相等＝同污染。
**解决方案**: 净额语义 2024-08-19 前有效；此后仅可作「北向参与度/活跃度」用且须重命名语义；镜像列同禁。

## [ERR-20260731-001] `intl_index_daily::US10Y`(^TNX) 与 FRED `DGS10` 是**同名异义三轴**——平日差 0~1bp 骗过校准，**事件日劈 5bp**
**状态**: ✅ 已定性（2026-07-31 财政部方法论页坐实，由「时点语义」升格为三轴；**同日分时实测订正轴Ⅰ 的时点方向，升 v3**，详见 [[剑酒青丘/frameworks/事件归因台账]] P-11 v3）
**优先级**: 🔴 高（任何把本地 ^TNX 当「官方 10Y 收盘」用的归因/回测结论都可能整条作废）
**触发场景**: 2026-07-29（FOMC 决议日）同一个「10Y 收盘」，两源差 **5bp**——FRED `DGS10` ＝ **4.67**，本地 `intl_index_daily` code=US10Y(^TNX) ＝ **4.62**。逐日对表：

| 日期 | DGS10 | 本地 ^TNX | 差 |
|---|---|---|---|
| 07-20 / 21 / 22 / 23 / 24 / 27 / 28 | 4.60 / 4.63 / 4.67 / 4.71 / 4.69 / 4.65 / 4.61 | 4.60 / 4.63 / 4.66 / 4.70 / 4.68 / 4.64 / 4.60 | **0~1bp** |
| **07-29（决议日）** | **4.67** | **4.62** | **5bp** ⚠ |

**根因（同名异义·三轴 · ERR-20260728-005 家族 · v2 按财政部原文坐实 · v3 按分时实测订正轴Ⅰ）**: **Ⅰ时点轴**——`DGS10` 输入为纽约联储 *at or near 3:30 PM*（官方措辞带弹性，非硬 15:30）取得，`^TNX` 是 **Cboe Indices 15:00 ET 收市**。**⚠ 方向订正（v3 · 2026-07-31 实测）**：v2 原写「`^TNX` 是 CBOE **16:00 收盘**」，由此得到的「`DGS10` 早、`^TNX` 晚」**与事实相反**——`^TNX` 时段为 **08:20–15:00 ET**，`DGS10` 取数反而**晚约 30 分钟**，箭头掉头。实测（Yahoo chart `meta`）：`exchangeTimezoneName=America/Chicago` · `gmtoffset=-18000` · regular `12:20→19:00 UTC`＝08:20–15:00 ET；07-29 末根 `18:59 UTC`＝**14:59 ET＝4.622**，与库中 close 4.62 一致 ⇒ **库里存的是 15:00 ET 收市读数**。「16:00」当初无任何来源，是按美股收盘惯例默认的，同属「没核口径就用」。**Ⅱ报价 vs 成交轴**——`DGS10` 输入是 *indicative, bid-side market price quotations (not actual transactions)*＝指示性买方报价、明文非成交，`^TNX` 由成交推得，事件日尾盘报价与成交本就不同步；**Ⅲ插值 vs 单券轴**——`DGS10` 是 par yield curve（monotone convex）插值出的常年期构造值，未必对应任何真实券（H.15 脚注 9），`^TNX` 跟单一标的。平日尾盘无事三轴均不显形，事件日一起显形。**坑源注**：H.15 页自述 *closing market bid yields*、财政部方法论页写 *at or near 3:30 PM* 快照——两官方页措辞打架，只读 H.15 必然读成「收盘价」；本条口径以财政部方法论页为准。

**⚠ 4.67 vs 本地全日高 4.655 落差（判据 v3 · 2026-07-31 分时实测后重写 · 本议题结案）**: ① **全日高订正为 4.655 @ 12:15 ET**（v2 记 4.651 @ 12:10 系二手转述；实测 1m/5m 双口径一致。差 0.4bp / 5 分钟，不影响结论）。② **轴Ⅲ 结论不变**：`DGS10` 是插值构造值，没有义务落进 `^TNX` 日内区间，v1 判据「落不进去 ⇒ 某一侧数据有问题」维持作废。③ **v2 保留的用途「重取分时测时点轴贡献」查明不可行，结案**——15:30 ET 时 `^TNX` 已收市（15:00 ET），**该时刻不存在报价**，此测量在本源上**结构性做不到**，非数据缺失。要测须换源：CME `ZN=F` 或现券 tick。④ **方向可解释、量级未证**：07-29 路径 12:15 高 4.655 → 14:49 低 4.610 → 14:59 收 4.622（末 10 分钟反弹中）；若 15:00→15:30 延续动能，`DGS10` 达 4.67 需再涨约 **4.8bp**。**此为外推、非实测**，按「禁止用代理值外推权威值」只记「方向可解释、量级未证」，不得当已核事实引用。剩余落差按轴Ⅱ/Ⅲ 记口径差，非数据错误。

**判别信号**: ① 同一标的两个源在**平静期**高度贴合，却在**事件日/数据日**突然劈开 → 十有八九是时点语义差，不是数据错；② 差值方向恒定（本例 FRED 系统性 ≥ 本地 0~1bp）说明是**口径偏置**而非随机噪声。

**正确做法**:
- **归因账引用美债收益率一律以 H.15 / FRED 为权威源**；本地 `^TNX` 仅作**时效代理**（H.15 T+1 发布、代理可当日取），引用必须标口径。
- **禁止用代理值外推权威值**。本例活体教训：H.15 尚未发布 07-29 时，CC 用本地 4.62 ＋「近 5 日差 0~1bp」外推「FRED ≈4.62~4.63」并当作**已核事实**写进提案 P-09 与 case study，隔日取到真值 4.67，**整条提案作废**（CC 第三次撤回）。官方源没出就写「未发布」。
- **跨源校准的有效期只到下一个事件日**——「N 天差 0~1bp」不构成事件日仍成立的证据，事件日必须单独复核。
- 两源差 **>2bp** 的交易日标「**源分歧**」，两值并列、不取单值入序列。

**与 G033 的关系**: G033 管「同一张表里读数语义腿 vs 收盘语义腿」（**表内**分层），本条管「同一标的跨库两个源的时点口径」（**跨源**分层）。两者叠加意味着 `US10Y` 这条腿有**双重语义风险**：既可能取到盘中读数、又与官方 CMT 口径不同源。

**来源** → brain/logs/2026-07-31-*（2Y终核与P-09撤回）· [[剑酒青丘/frameworks/事件归因台账]] §六 P-11/P-12 · 同族 ERR-20260728-005（全市场成交额两口径差 25%）

## [ERR-20260811-001] 内联 echarts 大 HTML 找 body/切片：`h.find("<body")` 会误中 echarts JS 字符串，真 body 在首个 `</script>` 后
**状态**: ✅ 已定性（2026-08-11 手机卡切片两次踩中后定位）
**优先级**: 🟡 中（凡要解析/切片烛照九阴日报这类「1MB echarts 全内联」的单文件 HTML 就绕不开）
**触发场景**: 做 9:16 手机卡要切日报结构。`h.find("<body")` 命中 @849272——那是 echarts toolbox saveAsImage 代码里的字符串 `'<body style="margin:0;">...'`，不是真 body；真 body 在 @2054693。接着 html.parser 切结构又吐垃圾伪标签 `<e.length;r++){var>`——内联 echarts JS 里的 `<` 被当标签解析。
**根因**: 烛照日报把 ~1MB echarts 库整段内联在 `<script>`（@164→1033604），里面含 `<body`、`<div`、大量 `<` 比较符。任何「全文找标签 / 正则定位 / 不剥 script 的 parser」都会被这些字符串带偏。
**正确做法**:
- 找真 body：取**第一个 `</script>` 之后**的 `<body`（`h.find("<body", h.find("</script>"))`）；`</body>` 用 `rfind`。
- 切 top-level 结构前**先 `re.sub(r"<script[\s\S]*?</script>","",body)` 剥掉内联脚本**（`<template>`/`<style>` 同理），否则 echarts JS 里的 `<` 会被 HTMLParser 当开标签、吐出 `<e.length...` 伪节点。
- 定位各 section 用**带 id 的锚点**（`<h2 id="sec-main"/sec-gap/sec-opp"`）或唯一类名（`.rr-band`/`.p0-strip`），别用会被 CSS/字符串撞中的裸文本。
**来源** → brain/logs/2026-08-11-手机卡916模块点名与终卡.md

## [ERR-20260813-001] Safari 不吃 `display:grid`：手机卡壳内可见 grid 容器须全转 flex
**状态**: ✅ 已定性（2026-08-13 手机卡打磨实测三连踩：GAP 标签列 → row2 图表 → 四联条依次在 Safari 上下堆叠；同文件 Chrome headless 渲染正常）
**优先级**: 🔴 高（手机卡在 Safari 是第一查看环境；任何新增 grid 布局都会重蹈）
**触发场景**: 手机卡壳（`#zzcard` 内嵌报告 + zz-card-css）里用 `display:grid` 的容器——`.zzgrid .zzrow`（GAP 左列）、`.row2`（情绪图×容量表）、`.snapshot-band`（四联条）、`.liquidity-grid`（成交额×满载）——在 Safari 全部失效为普通流/行内，布局上下堆叠；同文件 Chrome 无头渲染完全正常。缓存已排除（换文件名重开同样复现）。
**根因**: 未深挖 WebKit 具体缺陷（规则字节干净、括号配平、Safari 26 理应支持 grid）；从工程角度判为「本环境 Safari 对 body 内嵌 `<style>` 中 grid 规则的选择性失效」。
**正确做法**:
- 壳内**可见布局容器一律 flex**：`.row2` 用定宽百分比（`width:calc(54% - 6px)` 等比，勿依赖 flex-grow 让图表固有宽度干扰）；左列 gutter 用 `flex:0 0 {px}` 固定宽 + `justify-content:center`。
- 改完必验双端：Chrome 无头渲染 + Safari 真机刷新（本坑 Chrome 全绿、Safari 全崩，只看一端必漏）。
- 隐藏模块（`.zzh{display:none}`）内的 grid 不必动——不渲染不害事。
**来源** → brain/logs/2026-08-13-手机卡终卡打磨与兑现闸门回测落地.md

## [ERR-20260813-002] `<b>` 标签的 `font-weight:bolder` 是**相对值**：父级提重后子级漂移一档
**状态**: ✅ 已定性（2026-08-13 手机卡加粗后「情绪周期与市场快照」h2 与「满载」b 明显不同重）
**优先级**: 🟡 中（凡给容器整体加粗/改字重就会触发）
**触发场景**: body `font-weight` 400→700 后，「满载」等 `<b>` 文本从 Bold 变成 Heavy（900），而显式写 700 的 h2 停在 Bold——两处视觉明显不同重，Doctor 报「字体变了」。查规则链条：h2 与 b 的 font-family 完全同栈，唯一差异在字重。
**根因**: 浏览器 UA 默认样式里 `<b>,<strong>` 是 `font-weight:bolder`（**相对父级**的档位），不是绝对 bold。父级 400 时 b=700；父级 700 时 b=900。改容器字重不动 `<b>`，它就跟着漂。
**正确做法**:
- 要让某元素与 `<b>` 视觉同重，按其**实际解析值**显式对齐（本例 h2 700→900），别写「和 b 一样 bold」。
- 容器加粗时，逐元素核对 `<b>/<strong>` 是否漂移；要钉死就用显式数值（700/900）。
- 与 ERR-20260731-001 同族：**相对语义 vs 绝对语义**——bolder 是相对、bold 是绝对，命名像、行为不同。
**来源** → brain/logs/2026-08-13-手机卡终卡打磨与兑现闸门回测落地.md

## [ERR-20260819-001] dim4_trade_plan.position_repr 数值列落定性文本（类型污染）——07-08 首犯、07-18 修、08-02/03/05 复发、08-19 档2 全量清空

**状态**: ✅ 已修复（Doctor 2026-08-19 落签——哥哥「同意」。句芒档2清空 3 行 repr 文本 + dim2 补近似注记 2 行；九儿按 06-28/07-07 双先例清空 08-03 min/max 分项口径、ingest SKILL 落三道闸门根治；G-X152 通用教训已升格）

**优先级**: 🟡 中（喂回测的仓位数值列混入文本，错一个污染一串）

**触发场景**: dim4_trade_plan 入库时把定性表述写进 position_repr（REAL 语义数值列）；判别：`SELECT date FROM dim4_trade_plan WHERE position_repr IS NOT NULL AND typeof(position_repr) NOT IN ('real','integer')`。

**硬证据/最小复现**: 修前该查询返回 3 行——2026-08-02「中等仓位(定性·未给总仓位数字)+浮动仓10%-20%」、2026-08-03「硬科技20%-40%+其他轮动板块约20%试探·总仓低水位运行(定性)」、2026-08-05「中等/适中仓位(定性·原文未给总仓位数字)+避免满仓」；修后 0 行。

**根因**: 规约文本与实际口径打架——07-18 订正注记「repr 应为数值」（07-08 行经哥哥批准移 position_band）未落成入库侧闸门；08-02 起实际口径演化为「repr=代表性表述、回测只读 min/max」，九儿连续落文本，审查班 08-02/03/05 三次报「只报不改」等裁。2026-08-18 哥哥立档2协议裁死：repr 文本行清空为 NULL（现行口径回测只读 min/max），定性说明归 position_band / 待复核清单。

**影响面**: 仓位数值列类型污染（下游 float 读取静默强转 0.0 或报错）；08-03 行还叠加「分项仓位当总仓」口径张力（min=0.2/max=0.4 系硬科技分项 20%-40%、非总仓）——同日九儿按 06-28/07-07 双先例清空（见待复核清单订正回执，哥哥可一句话推翻）。

**修复/建议修法**（2026-08-19 句芒已执行）: 3 行 repr 清 NULL，定性文本原样保留于各 position_band 与待复核清单判读；备份 `recap.db.bak_20260819_prefix句芒`，/tmp 副本往返（G-X33），证据四件套见 `agents/句芒/logs/2026-08-19-课件入库审核.md`「修复记录」。**入库侧根治已落**（2026-08-19 哥哥交九儿优化执行）: ingest SKILL 落三道闸门——闸①repr 只接受 0-1 数值（定性文本→position_band/raw、repr=NULL）；闸②分项/子仓/条件情景数字不落总仓数值列（06-28/07-07 双先例）；闸③dim2 涨跌停近似数必落【近似注记】至 supply_demand_pattern。证据见 `agents/烛阴/logs/2026-08-19-闸门优化.md`。

**预防门禁**: 每班 dim4 审查必跑 typeof 检查（已纳入复发扫描）；同根复发追记本条目、不新增。

**来源**: agents/句芒/logs/2026-08-19-课件入库审核.md · agents/句芒/logs/2026-07-08-课件入库审核.md（首报）· 2026-08-18 哥哥立修复协议（档2）

**应升格通用教训**（同族第二次复发·07-08→08-02/03/05）: 已升格 **G-X152**（`brain/permanent/通用教训.md`，2026-08-19 哥哥「你来决定」授权九儿执笔）——「数值列不得落定性文本与分项口径，入库侧落类型+口径双闸」。✅ 已于 2026-08-19 由 Doctor 落签（哥哥「同意」）。

**追记 2026-09-19（同族新暴露·档2 已修待验 · 入库侧闸门覆盖不全挂单）**: 2026-09-19 句芒课件入库审核班把「数值列 typeof 污染」扫描从 dim4 扩到全课件线表 REAL/INTEGER 列，新暴露 **4 处 26 行历史存量**：① `dim1_external_pricing.usd_cny`（REAL）×1（2026-06-14「6.79附近(掉期口径)」）；② `dim1_external_pricing.forex_swap`（INTEGER）×2（2026-06-10/06-14 区间描述文本）；③ `dim2_sector_themes.main_line_sustainability`（INTEGER·语义「持续性天数」见 docs/复盘数据要素提炼.md L93）×19（2026-07-05~09-17 定性分析文本）；④ `dim3_sentiment_tech.ma60`（REAL「MA60 均线」）×4（2026-07-16/08-27/09-16/09-17 趋势描述文本）。**与 08-19 repr 案同根**（数值列落定性文本）；**非复发**——四列不在三道闸门覆盖内（闸门只护 dim4 仓位列与 dim2 涨跌停），九儿持续落文本（ma60 最近 09-17 仍在落）。
处置（**档2 保守默认修·哥哥可一句话推翻重裁**）：26 行全清空为 NULL——依据 ERR-20260819-001 先例（repr 清空）+ G-X152 + 数据真实性铁律（宁缺勿假）。原文备份 `Database/烛照九阴/_bak_archive/dim_text_rows_backup_20260919.json`（26 行完整原文）；备份 `recap.db.bak_20260919_prefix句芒`（md5 96455395…），/tmp 副本往返（G-X33）：副本 UPDATE 26 行（4 条 SQL·rowcount 1/2/19/4）→ 副本 integrity ok → 35 表行数全一致 → 逐行内容比对仅目标 4 列差异（dim1 2 行/dim2 19 行/dim3 4 行）→ cp→原子 mv 放回 → 真库复验 integrity ok、残留 0（修后 md5 6ce37851…）。消费端零影响：ma60/main_line_sustainability/forex_swap 无脚本消费（仅 demo.py 打印）；usd_cny 消费方 `fetch_fx_cnh.backfill_dim1` 有 try/except float 防护、文本行原本即被跳过。未触碰 gap 跟踪列与 10:00 zhuzhao 班域。**挂单请哥哥批**：九儿 ingest 闸门扩到全课件线表数值列（dim1 usd_cny/forex_swap、dim2 main_line_sustainability/limit_up_count/limit_down_count、dim3 ma60 等 REAL/INTEGER 列只接受数值，定性描述归对应 TEXT 列）——不擅改九儿 SKILL。

**追记 2026-10-12（句芒课件入库审核班·晚间·同族复发·档2 已修待验 · 挂单重申）**: 09-19 扩展口径四列扫描复发——`dim2.main_line_sustainability`（INTEGER·语义「持续性天数」）在 09-19 清空 19 行后又有 **3 行新文本**（2026-10-08 21:42、2026-10-11 09:12、2026-10-12 20:06 三班连续落文本；本轮复查 ma60/usd_cny/forex_swap 三列 0 违例）。根因即 09-19 挂单未获批：九儿 ingest 闸门仍只护 dim4 仓位列与 dim2 涨跌停，未扩到全课件线数值列。句芒按 09-19 先例档2 保守默认修：3 行清空为 NULL（原文本与 dim2 同行 main_line/main_line_2 等列内容重叠、无独有信息丢失；修前值/SQL/exit 0 见 `agents/句芒/logs/2026-10-12-课件入库审核.md` 晚间段，备份 `recap.db.bak_20261012_句芒`）。**挂单重申请哥哥批**：九儿 ingest 闸门扩到全课件线表数值列（至少 dim2.main_line_sustainability 先行）——已连续三班复发，哥哥可一句话推翻本班清空处置。

**追记 2026-10-18（句芒课件入库审核班·复发扫描·同根复发·档2 已修待验 · 挂单三申）**: 09-19 扩展口径四列扫描再次复发——`dim2.main_line_sustainability`（INTEGER·语义「持续性天数」）在 10-12 清空 3 行后，今日（2026-10-18）九儿新入库行 id=292 又落定性文本（「飞行汽车持续性验证窗口=5天…50相对500/1000的强势可能维持更久」）。本轮复查其余三列（ma60/usd_cny/forex_swap）0 违例、dim4 position_repr/min/max 0 违例。根因同前：九儿 ingest 闸门仍只护 dim4 仓位列与 dim2 涨跌停，未扩到全课件线数值列（挂单仍未获批）。句芒按 09-19/10-12 先例档2 保守默认修：1 行清空为 NULL（原文本与同行 main_line/supply_demand_pattern 内容重叠、无独有信息丢失；修前值/SQL/退出码见 `agents/句芒/logs/2026-10-18-课件入库审核.md`「修复记录」，备份 `recap.db.bak_20261018_prefix句芒`，修前 md5 fc468ae4…=真库）。**挂单第三次申请哥哥批**：九儿 ingest 闸门扩到全课件线表数值列（至少 dim2.main_line_sustainability 先行）——10-08/10-11/10-12 三班之后 10-18 再犯、已四班复发，哥哥可一句话推翻本班清空处置。**独立验收（2026-10-18 · 未参与实施的 subagent 实读实跑）：PASS**——目标单元格已清空、修前原文完整保留于备份、35 表全量比对仅该格差异、GOTCHAS 追记到位且无自签 ✅、无文件残留（全程只读）。挂单方向项仍归 Doctor，未随代签闭合。

**追记 2026-10-19（句芒课件入库审核班·复发扫描·同根复发·档2 已修待验 · 挂单四申）**: 09-19 扩展口径四列扫描今日再复发——`dim2.main_line_sustainability`（INTEGER·语义「持续性天数」）在 10-18 清空 1 行后，今日（2026-10-19）九儿新入库行 id=293 又落定性文本（「科技硬件=可尝试低仓位试仓…红利银行=长期资金…」分线持续性判读）。本轮复查其余三列（ma60/usd_cny/forex_swap）0 违例、dim4 position_repr/min/max 0 违例、10-18 修复行 id=292 保持 NULL 无回退。根因同前：九儿 ingest 闸门仍只护 dim4 仓位列与 dim2 涨跌停，未扩到全课件线数值列（挂单仍未获批）。句芒按 09-19/10-12/10-18 先例档2 保守默认修：1 行清空为 NULL（原文本与同行 main_line/main_line_2/sectors_bullish 内容重叠、无独有信息丢失；修前值/修后值/SQL/退出码见 `agents/句芒/logs/2026-10-19-课件入库审核.md`「修复记录」，备份 `recap.db.bak_20261019_prefix句芒`，修前 md5 60057d05…、修后 md5 b95601db…，/tmp 副本往返 diff 仅目标格一处差异、35 表行数全一致、放回后 integrity ok、无 journal/wal/shm 残留）。**挂单第四次申请哥哥批**：九儿 ingest 闸门扩到全课件线表数值列（至少 dim2.main_line_sustainability 先行）——10-08/10-11/10-12/10-18 之后 10-19 再犯、已连续五班复发，哥哥可一句话推翻本班清空处置。

---

## [ERR-20260820-001] 日报风险区「逾期未启动信号」把条目级负状态升维成板块级——热门已启动板块被列进「等轮动」名单

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-08-20 实施完成 · 待 Doctor 或指定独立验收方验；实施者不自签 ✅ · 2026-09-14 复盘：gen L1040「不得升维成板块名单」在盘 ✓ · ✅ 已落签）

**实施留痕**（2026-08-20 · Doctor 裁 C 案后执行）：`gen_daily_report.py` L963-967 改——① 文案精确化：「逾期未兑现锚点信号 N 条——单条信号锚存疑，板块整体启动状态见兑现状态区」；② 聚合过滤：只列该锚逾期未兑现条目占比 ≥30% 的锚（HAVING 子查询），列表空则走「分散于各板块（无板块占比超 30%）」分支。自验证据：py_compile 通过 · live DB 只读复算（原口径 56 条/15 锚 vs 新口径过滤后空列表·最高占比券商 22.2%）· `--output /tmp` 试跑 exit=0 渲染出新文案、旧文案零残留。**生产生效路径**：正式产物已重生成（AI4ME·旧报快照 _pre-snapshots/）+ live artifact 已推（updatedAt 08-20T17:27Z·SHA 02bbc425… 三层一致）；git 收口已核实（Doctor 终端跑·gitcheck.py 实核：brain `b625d488` / 烛照九阴 `9af7fbcb` 两 commit 在 HEAD 链·push 已同步）。**待验项**：Doctor/独立验收方目验 live 卡片风险区文案（实施者不自签 ✅）。

**条目级处置追记**（2026-08-21 · Doctor 裁「按锚抽审+批量退役」· 二次确认「改锚7+退役28+留观察21」· 执行修正后终值 56→27）：① **退役 29 条**（无锚 7：情绪周期/宏观/跨域——商业航天×2、创新药连板梯队、光伏反内卷+风电、黄金×2；过时封顶 21+沙特补漏 1：信达BD/流感/券商合并/银行PB/铝/CCL/印尼镍/稀土/航天事件等——全部 >120 日窗口封顶未兑现）——`status='retired'` 标记，closure `load_signals` 加退役过滤（引擎跳过不重算、gap_* 历史账保留、可回滚），台账 `docs/退役登记_20260821.tsv` 29 行；② **改锚 7 条**（`SIGNAL_THEME_OVERRIDE` kw 唯一子串精确匹配：硅片×3+靶材→半导体、四氯化硅→光模块、算力能源/SOFC→电力、半导体/光模块→半导体）——**6/7 条在正确锚下「起死回生」**（半导体锚已点亮 2 次·峰值 +24.9%~+32.0%、SOFC +11.9%、长鑫 +7.5%），坐实「错挂锚致『从未启动』误判」；四氯化硅改挂光模块后仍逾期（42 日 −19.8%，诚实保留）；③ **留观察 20 + 重算漂移 6**：30-120 日窗口内锚对条目保持观察，dry-run 全量重算新增 6 条刚跨 30 日（自然时间推进）；④ 生成器逾期查询加 `status != 'retired'`（56→27）；⑤ 日报重生成 + artifact 已推（2026-08-21）。**结构缺口修复**：closure 状态机自此有「锚失效出口」（退役态），计数不再只增不减。自验：副本库全链路 dry-run（tier_override=7 精确、退役残留 0、逾期 27 无一条早于 04-21）· Doctor 终端 apply 后现库核验（retired=29 · 逾期 27 · 审核表 1683 行）。**待验**：Doctor 目验日报黄条新数字与退役效果（实施者不自签 ✅）。

**触发**: 2026-08-20 Doctor 挑错复盘日报 artifact：风险区「逾期未启动信号 56 条（创新药,券商/金融,商业航天/卫星,有色金属,黄金/贵金属,AI软件/应用,光伏,电力/电网,稀土,机器人,新能源电池,钨/小金属,AI算力,光模块,半导体…）——逻辑存疑或等轮动」——Doctor 指出里面很多板块是**启动过的**，而非逾期未启动。

**硬证据**: ① `gen_daily_report.py` L963-967：`SELECT COUNT(*), GROUP_CONCAT(DISTINCT etf_anchor) FROM industry_signals WHERE gap_desc LIKE '%逾期%'` 聚合出板块列表；② `closure_engine.py` L254-265：`describe()` 中 `status=open 且 n_days>30` → 单条信号「⚠️逾期未启动（N日，累计x%）——逻辑存疑或锚不对」——是**单条信号锚失效判定**，非板块级状态；③ 板块聚合实核（`docs/兑现检测_审核表_20260820.tsv`，56 条 industry + 5 条 yuantu）：被列 15 板块兑现率 82-99%——新能源电池 157/159 兑现·149 点亮、AI算力 235/251、光模块 157/171、黄金 40/44、钨 28/29、稀土 13/14、有色 59/63、半导体 87/95、商业航天 83/93、机器人 56/68；且 61 行全部 relit_count=0、date_realized 空——条目级「从未启动」为真、板块级「未启动」为假。

**根因**: 呈现层聚合维度错配——条目级负状态（单条信号 30 日+未兑现）按 etf_anchor 升维成板块名单，文案「逾期未启动信号（板块列表）——逻辑存疑或等轮动」被读成板块级「没启动/等轮动」；条目级事实与板块级事实（绝大多数早已启动兑现）被混成一句。

**影响面**: 日报风险区黄条长期误导板块启动状态判断，Doctor 读报判断被带偏（用户可感知的功能性误导）。附发现：日报统计只查 `industry_signals`，yuantu_buy_signals 的同款 5 条逾期未启动不在口径内。

**建议修法**: 待 Doctor 裁——A 文案精确化（「逾期未兑现锚点信号 N 条（板块）——单条信号锚存疑，板块启动状态见兑现区」）；B 聚合层过滤（只列该板块逾期占比超阈值的板块）；C A+B。

**预防门禁**: 聚合呈现前核对「条目级状态」与「聚合维度文案」语义同层；改动上线后 Doctor 目验日报风险区。

**来源**: 2026-08-20 会话 Doctor 挑错 · `gen_daily_report.py` L963-967 · `closure_engine.py` L254-265 · `docs/兑现检测_审核表_20260820.tsv`（板块聚合实核）

---

## [ERR-20260826-001] dim1/dim3 同 kejian_date 重复入库——2025-10-19 与 2026-03-08 三对重复行（05-06/05-09 双轮回填无去重）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-08-26 句芒档1 修复完成 · 待 Doctor 或指定独立验收方验；实施者不自签 ✅ · 2026-09-14 复盘：dim1/dim3 按 date 同日重复=0 ✓ · ✅ 已落签）

**优先级**: 🟡 中（同内容双行 → 按日 COUNT/聚合类下游统计双重计数，dim3 情绪序列两日被重复加权）

**触发场景**: 全表同日多行扫描：`SELECT date, COUNT(*) FROM dim1_external_pricing GROUP BY date HAVING COUNT(*)>1`（dim1 命中 2026-03-08；dim3 命中 2025-10-19、2026-03-08）。

**硬证据/最小复现**: 三对行除 id/created_at 外内容全同——dim1 2026-03-08: id 38（created 2026-05-06 18:13:23）与 id 45（created 2026-05-09 14:03:21）全列相同；dim3 2026-03-08: id 419 vs 462 全列相同；dim3 2025-10-19: id 331 vs 461 仅差 support_level（'3936' vs NULL，早期行更全）。修后 GROUP BY 复查 0 组。

**根因**: 2026-05-06 18:12-18:13 全量历史回填批（recap_daily ~105 行/dim2 ~106 行/dim3 ~106 行/dim1 30 行）落库后，2026-05-09 14:03 又跑一轮小批次补漏（recap_daily 2 行 + dim1 1 行 + dim3 2 行），补漏批对 dim1/dim3 未做「该 date 是否已有行」去重 → 同日双行。属 processed_kejian 去重表建立（或覆盖）之前的早期管线缺陷，非现行 ingest 引入。

**影响面**: dim1/dim3 按日读取的下游（四维度复盘、情绪周期研究）对 2025-10-19、2026-03-08 双计；dim3 2025-10-19 行的 support_level='3936' 仅存于早期行，若误删早期行会丢失该字段。

**修复/建议修法**（2026-08-26 句芒已执行）: 档1 当场修——保留早期行（id 38/331/419），删除后补重复行（id 45/461/462）；备份 `recap.db.bak_20260826_prefix句芒`，/tmp 副本往返（mktemp 换根·G-X96），放回走 cp→原子 mv（ERR-20260722-003），真库复验 integrity=ok、md5=91743c2db7473391bfd1574bada5f832、只增不减（dim1 180→179、dim3 212→210，其余表不变）。证据四件套见 `agents/句芒/logs/2026-08-26-课件入库审核.md`「修复记录」。未触碰 gap 跟踪列与 10:00 zhuzhao 班域。

**预防门禁**: 审查班六项审查「去重完整性」升级为**全表 GROUP BY date 扫描**（此前只查当日行，历史残留漏网至今）；入库侧现已有 processed_kejian filename+md5 双判 + 九儿断言自检，若再现同款（同 date 双行）说明现行去重失效，同根复发追记本条、不新增。

**来源**: agents/句芒/logs/2026-08-26-课件入库审核.md（二次触发复核段）· 本条目 2026-08-26 句芒课件入库审核班发现并修复

**追记 2026-09-01（同族新暴露·非复发 · 挂单待裁）**: 2026-09-01 句芒审核班将 GROUP BY date 扫描扩到 dim2_sector_themes 时新暴露历史残留——`2026-05-05`（id 158/184）与 `2026-05-06`（id 157/185）各两行。与 08-26 修掉的全同重复行**不同**：两行各含独有数据——05-11 批行（id 157/158）main_line/sub_themes/sectors_* 为 NULL 但 sector_logic/price_catalyst 带 KB-P2 知识库来源内容（电新周报/光刻机行业深度）；06-03 批行（id 184/185）为课件维度完整实体行。删任一行都会丢独有信息，合并方案（并入实体行保留 KB-P2 字段？按日期双行并存是否有下游依赖？）属判断性+不可逆，**本班未动库、挂单请 Doctor 裁**。已知下游 `scripts/enhance_with_jumang.py` L61 用 `WHERE main_line IS NOT NULL` 读取（仅命中实体行、不受双行影响）；其他下游未逐一排查（未核）。本班日志：`agents/句芒/logs/2026-09-01-课件入库审核.md`。


---

## [ERR-20260827-001] fetch_fred_ust.py 缺项目根 bootstrap——沙箱内 import config 失败 fallback 直写 live market_data.db（G019 同族·留热 journal）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · **2026-09-01 Doctor 裁「根治」→ CC 实施三层防线**：① 顶部 `sys.path.insert(0, 项目根)` bootstrap——保证班域内 import config 成功、`config.MARKET_DB` 随 `ZZJY_DATABASE_ROOT` 指向 /tmp 副本根（主因消除）；② `_db_path()` 删 `except Exception` 静默 fallback——不再回退直写 live（2026-09-14 复盘：bootstrap 三防线实读在盘 L22-26 ✓ · ✅ 已落签）fail-loud）；③ 写连接改走 `config.connect_write` 中央护栏——沙箱挂载盘（含 /sessions//mnt/）直写被拒（G019 兜底）。**全 scripts/ 扫查：唯本脚本缺 bootstrap**（其余 15 件均有）——四次复发同源收敛单文件。验证：py_compile ✓ · 班域模拟 `ZZJY_DATABASE_ROOT=/tmp/zzdbroot` → `_db_path=/tmp/zzdbroot/Market-Data/market_data.db` ✓ · 负向无 env 沙箱域 → connect_write 抛 RuntimeError 拒绝 live ✓。**实施者不自签**——待独立验收）

**现象**: 2026-08-27 10:00 定时班跑 `python3 scripts/fetch_fred_ust.py`（已 source env · ZZJY_DATABASE_ROOT=/tmp 副本根），FRED 取数两序列 [ok]（DFII10 +32 行 / THREEFYTP10 +30 行）但 `con.commit()` 抛 `sqlite3.OperationalError: disk I/O error`；随后 live `market_data.db` 出现 12824 字节热 journal、主文件 mtime 被改，任何只读打开 live 的进程报「attempt to write a readonly database」（热 journal recovery 需写权限，挂载盘写被 FUSE 拒）。

**根因**: 本脚本（2026-08-27 Doctor 令新增）顶部**无** `sys.path.insert(0, 项目根)` bootstrap（对照 `scripts/fetch_limit_list.py` L14 有）。`python3 scripts/xxx.py` 运行时 sys.path[0]=scripts/ 目录，`import config` ModuleNotFoundError → 被 `_db_path()` 的 `except Exception` 吞掉 → fallback `_docroot()` 沿父目录找到 `Database/.env` → 返回 **live 真盘** `market_data.db` → 挂载盘直写（GOTCHAS G019 同族）commit 必报 disk I/O error → 未提交事务 + 热 journal 残留。

**影响面**: ① live 库被未提交 REPLACE 事务部分写入（FRED 表 62 行无新观测，数据零损失）；② 热 journal 残留致后续任何打开 live 者（含本班放回前只读校验、句芒班、Mac 班）recovery 失败；③ 本班处置：先备份 live main+journal（`.bak_zhuzhao_20260827_prewrite` + `-journal`），staging 校验后原子 mv 换新 main，旧 journal park 为 `.STALE-20260827-zhuzhao-parked`，副本上以 `PYTHONPATH="$…/pylib-linux:$项目根"` 重跑 FRED 成功（exit 0）。

**建议修法**: `fetch_fred_ust.py` 顶部加同款 bootstrap（`sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))`）再 `import config`；并考虑把「import config 失败即 abort」改为不静默 fallback（或 fallback 前检查路径含 /sessions//mnt/ 即拒写，复用 connect_write 护栏）。

**预防门禁**: 新 scripts 上架前查「import config 前有无 bootstrap」；班内跑新脚本先 `python3 -c "import config; print(config.MARKET_DB)"` 确认指向副本根再放行。同族复发（另一脚本 fallback 直写 live）追记本条。

**来源**: 2026-08-27 zhuzhao 定时班实测 · agents/烛阴/logs/2026-08-27-行情拉取与日报.md · live 残留证据 `market_data.db-journal.STALE-20260827-zhuzhao-parked`

**追记 2026-08-31（同根第三次复发 · 通用教训坐实）**: 2026-08-31 zhuzhao 定时班第三次触发——`fetch_fred_ust.py` 无 bootstrap 直写 live market_data.db。与前两次不同：本次直写**成功**（未报 disk I/O error、未留热 journal，live integrity ok，fred_ust_daily 63→65 行）——挂载盘直写小事务可侥幸成功，比「报错留 journal」更隐蔽：若本班未察觉而用旧副本放回，live 的 FRED 新行会被回退 2 行（20260826→20260828 丢失）。本班处置：察觉后以 `PYTHONPATH="$pylib-linux:$项目根"` 在副本重跑 FRED 对齐（副本 20260828/65 行 = live 同值），放回无回退。三次复发坐实 2026-08-28 追记提出的通用教训升格：**任何无 bootstrap 直 `import config` 的脚本在班内必 fallback 直写真盘**——建议 Doctor 批一次扫修（grep 含 `import config` 且无 `sys.path.insert` 的 scripts）或 `_db_path()` 加写前路径护栏（含 `/sessions/` 即 abort，复用 connect_write）。条目状态维持 🔄 待修复，不自行闭环。

**来源（追记）**: 2026-08-31 zhuzhao 定时班实测 · agents/烛阴/logs/2026-08-31-行情拉取与日报.md · live fred_ust_daily 20260828/65 行（updated_at 2026-08-31 21:30 沙箱钟）

**追记 2026-09-01（同根第四次复发）**: 2026-09-01 zhuzhao 定时班第四次触发，模式回到初犯形态——`python3 scripts/fetch_fred_ust.py` 直写 live，`con.commit()` 报 `sqlite3.OperationalError: disk I/O error`（FRED 两序列 [ok] 打印后崩，exit 非 2 的优雅跳过而是事务崩溃），live 留 12824 字节热 journal（与 08-27/08-28 完全同尺寸同模式）。处置同 08-27 初犯：恢复验证（live main+journal 拷贝 /tmp 打开自动回滚 → integrity ok → 全表行数 vs 班前基线逐一相同 → 失败事务未污染主库，且真盘 main 指纹 md5 6d7432ff… 与快照时刻一致）→ journal park 为 `.STALE-20260901-zhuzhao-parked` → `PYTHONPATH="$pylib-linux:$项目根"` 绕行重跑副本成功（DFII10 +30 行至 20260828=2.42、THREEFYTP10 +25 行至 20260821=0.8682，净增 0 行=幂等重写）。**四次复发、两种病征（报错留 journal / 静默直写成功）全齐**：通用教训已从「应升格」到「坐实」再到「第四犯」，靠班内绕行只能止血不能断根——请 Doctor 裁一次根治（批扫修「import config 无 bootstrap」的 scripts，或 `_db_path()` 加写前路径护栏：路径含 `/sessions/` 或 `mnt/` 即 abort）。条目状态维持 🔄 待修复，不自行闭环。

**来源（追记）**: 2026-09-01 zhuzhao 定时班实测 · agents/烛阴/logs/2026-09-01-行情拉取与日报.md · live 残留证据 `market_data.db-journal.STALE-20260901-zhuzhao-parked`

---

## [ERR-20260828-001] SA 应急通道 QQQ 值写 code='NASDAQ'——与主路 ^NDX 同主键互覆风险（口径差 ~40 倍）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-08-28 Doctor 裁「另立 code」（推荐项）→ 已改：`fetch_intl_index.py` SA 写入映射 `SA_WRITE_CODE={"NASDAQ":"NASDAQ_QQQ"}`（2026-09-14 复盘：L160 映射+L218 调用实读在盘 ✓ · ✅ 已落签） + `gen_daily_report.py` 两处 QQQ fallback（主路 ^NDX 缺当日行时顶替并标注「主路^NDX缺·应急代理」）· 自验：py_compile 两文件 ✓ · /tmp 库副本跑真实 stockanalysis 分支 → 20260827 两列并存（NASDAQ=^NDX 29641.56 保留 + NASDAQ_QQQ=QQQ 530.5 独立写入）✓ · 实施者不自签）

**优先级**: 🟡 中（触发即污染：同主键 (trade_date,code) INSERT OR REPLACE → ETF 价混入指数点位列 → pct 链全废 + F1 外盘传导/展示栏读错量级）

**触发**: 2026-08-26 /todo 时发现 QQQ 值写入覆盖 ^NDX 行风险，Doctor 裁「并入 08-28 核验场一起裁」；2026-08-28 胜宏半年报核验场同场裁「另立 code」。

**硬证据/最小复现**: `scripts/fetch_intl_index.py` SA_SOURCES `"NASDAQ": ("QQQ", ...)` 写入 `code="NASDAQ"`（L~176 写分支）· 表 PK=(trade_date,code)（L67）· 主路 INDICES `"NASDAQ": ("^NDX", ...)` 同 code——SA 应急与 yfinance 主路同日同 code 即 REPLACE 互覆。两口径量级差：^NDX 指数点位 ~29,000 vs QQQ ETF 价 ~530（~55 倍）。DB 现状实读（2026-08-28）：最近 10 行全 ^NDX/source=yahoo，污染未兑现，属预防性根治。

**根因**: 08-25「QQQ ETF 代理退役·改指数本身」裁定只改了 yfinance 主路 symbol，SA 应急路（生产沙箱 yahoo 403 常态主路）仍以 QQQ 写同 code——两路同键不同口径的设计缺陷。

**修复**: 另立 code（输入契约不动：九儿班 JSON 键仍 "NASDAQ"）→ 库内 NASDAQ 主列永为指数口径、NASDAQ_QQQ 应急列独立；消费端 fallback 保应急可用性（gen_daily_report L512/L540 两处，INTL_US_INDEX/F1 semi_codes/_EP_SYM 三消费点键不变零改动）。

**预防门禁**: ① 代理/口径替代类取数（ETF 代理指数、期货代理）写库前必核「同 code 是否已有不同口径写入方」，口径不同即另立 code 或显式合并策略；② 同一 code 下 symbol/kind 语义变更时走 Doctor 裁定并在 note 记版本。

**来源**: 2026-08-28 胜宏半年报核验场（Doctor 裁「另立 code」）· fetch_intl_index.py L147-156/L203-218 · gen_daily_report.py L512/L540 · 自验脚本 outputs 级命令（/tmp 副本 · 20260827 两列并存断言）

**追记 2026-08-28（同根第二次复发 · 应升格通用教训）**: 2026-08-28 10:00 zhuzhao 定时班再次触发——`fetch_fred_ust.py` 直写 live market_data.db，commit 报 disk I/O error，live 留下 12824 字节热 journal（与 08-27 完全同尺寸同模式）。处置同昨日：恢复副本验证（live main+journal 拷贝 /tmp 打开自动回滚 → integrity ok → 全表行数与班前基线逐一相同 → 证明失败事务未污染主库），journal park 为 `.STALE-20260828-zhuzhao-parked`，`PYTHONPATH=$pylib-linux:$项目根` 绕行重跑成功（DFII10 +32 行至 20260826=2.34、THREEFYTP10 +29 行至 20260821=0.8682）。同族二犯，按治理合同应升格通用教训：任何 scripts/ 下直接 `import config` 的脚本在 `python3 scripts/x.py` 形态运行时 sys.path[0]=scripts/，无 bootstrap 必 fallback 直写真盘——建议 Doctor 批一次扫修（grep 无 bootstrap 的脚本）或加 commit 前写路径护栏。条目状态维持 🔄 待修复，不自行闭环。

**来源（追记）**: 2026-08-28 zhuzhao 定时班实测 · agents/烛阴/logs/2026-08-28-行情拉取与日报.md · live 残留 `market_data.db-journal.STALE-20260828-zhuzhao-parked`

**追记 2026-09-02（历史口径混合 · 复发扫描新发现 · ⚠️ 已知风险）**: 句芒 09-02 审核班复发扫描扩查发现 `intl_index_daily` code='NASDAQ' 序列为**历史口径混合**——`20240102→20260812` 共 655 行 QQQ ETF 尺度（close 396.28~724 · source=yahoo · 系 08-25 裁定前「QQQ 代理」设计遗留），`20260813→20260901` 共 14 行 ^NDX 指数尺度（~29,000+）。**断点 20260813**：跨断点的任何时间序列/分位/回测研究将遭 ~40-70 倍跳变污染。本条「污染未兑现」仅对 08-28 修复后的新增行成立，对历史序列不成立。历史处置（重标口径/另立 code/归档旧段/加版本注记）属 Doctor 裁定——本班只读观测、不动库。另注：数据断点 20260813 早于 GOTCHAS 所记裁定日 08-25，切换实际执行日待核。

## [ERR-20260830-001] config.py 的 RAW_RECAP_DIR 从 DATABASE_ROOT 派生——误设 env 时漂移，record --all-new 静默扫空返回 0

**状态**: ✅ 已修复（✅ 2026-10-23 修复批验收 · 未参与实施的审核 subagent 落签 · Doctor 问答板批 · 证据：config.py L63 `RAW_RECAP_DIR = os.environ.get("ZZJY_RAW_RECAP_DIR") or str(DATABASE_ROOT / "烛照九阴" / "Raw-Recap")` 独立 env 实装（L60-62 注释挂本条 ID）· /tmp 副本进程内三态断言 3/3 全绿（无 env→DATABASE_ROOT 派生不变 / 仅 ZZJY_DATABASE_ROOT env→随根漂移·旧行为保留 / 双 env→RAW 钉住解耦且 RECAP_DB 仍随 DATABASE_ROOT）· py_compile rc=0）
**优先级**: 🟡 中
**触发场景**: ingest 工作流设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 做隔离操作时，config.py 的 RAW_RECAP_DIR 随 DATABASE_ROOT 派生漂移至 /tmp 下不存在路径 → scan 扫空 → `record --all-new` 返回 0，误判「无新课件」。
**硬证据/最小复现**: 九儿 2026-08-30 ingest 日志（`agents/烛阴/logs/2026-08-30-课件入库.md`「过程备注」）：`ZZJY_DATABASE_ROOT=/tmp/dbroot` 后 record --all-new 首次返回 0；解法为 `ln -s` 真 Raw-Recap 至 /tmp/dbroot/烛照九阴/Raw-Recap 后 record 成功（260830 入库 17 条）。
**根因**: config.py 中 RAW_RECAP_DIR 系从 DATABASE_ROOT 派生（输入目录与输出目录未解耦）——输入侧（Raw-Recap 源文件）本应固定指真实库目录，不应随输出侧 env 漂移。
**影响面**: 只影响「误设 env」场景；不损坏数据（scan 扫空只是少处理，processed_kejian 未登记 → 下一班会补）。危险点在于**静默**：返回 0 无报错，若不看日志会漏判为当日无课件。
**修复/建议修法**: ① config.py 支持独立 env（如 `ZZJY_RAW_RECAP_DIR`）或 RAW_RECAP_DIR 默认值不依赖 DATABASE_ROOT；② record 命令在 scan 0 文件且 Raw-Recap 目录非空时告警（fail-loud）。
**预防门禁**: 任何「设 env 做隔离」的操作前，先确认输入路径是否随该 env 派生；scan 结果为 0 时对照目录 ls 再下「无新课件」结论。
**来源**: 2026-08-30 句芒审核班（转记自九儿 2026-08-30 课件入库日志「过程备注」· 九儿已建议登记，本班代登记，状态不自标 ✅）
**追记 2026-09-29（句芒课件审核班·复发扫描·同根复发）**: 同日第二班（260929 课件·11:21 落库）再次踩中——九儿设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 隔离写库，record --all-new 首跑 scan 得 0 文件记 0 条；九儿班内自愈（把 260929 课件拷进 /tmp/dbroot/烛照九阴/Raw-Recap/ 后复跑记 1 条，record 只存 filename+hash+date 无路径残留）。句芒独立核验终态：processed_kejian 对 260929 恰 1 行、hash=38d20efa…与磁盘 md5 一致、22 条业务行齐整、无 0 行污染 → **数据无损，自愈有效**。但风险本身第三次走同一条路（08-30 软链、09-29 拷文件），「输入/输出目录未解耦 + 静默扫空」未根治——建议修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-09-30（句芒课件审核班·复发扫描·同款场景第三次出现·防御有效）**: 九儿 09-30 班（当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑 dedup scan，班内以软链（Raw-Recap 软链指向真目录）防御——scan 得 286 课件全部未变、待处理 0，与 08-30 同款解法。句芒独立核验终态：Raw-Recap 实际 286 个 pdf/doc/docx ↔ processed_kejian 286 行一一对应、最新登记 260929 的 file_hash 与磁盘 md5 一致（38d20efa…）、recap.db 今日零写入（mtime 停在 09-29 11:21、六张关键 dim 表 max(date)=09-29）→ **数据无损、无漏扫，软链防御生效**。但「输入/输出目录未解耦 + 扫空静默」未根治，同款场景已第三次出现（08-30 软链、09-29 拷文件、09-30 软链）——修法①②仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-01（句芒课件审核班·复发扫描·同款场景第四次出现·防御有效）**: 九儿 10-01 班（国庆休市·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑 dedup scan 双跑（真库 mode=ro 直读 + /tmp/dbroot 副本）——副本侧 scan 得 286 课件全未变、待处理 0（new 0 / changed 0 / 无 undated），防御照旧生效。句芒独立核验终态：真库 recap.db 7,475,200 B · mtime 2026-09-30 10:08（今日零写入）· md5 92f35edf… 与九儿所记一致 · processed_kejian 286 行（0 重复 filename/hash）↔ Raw-Recap 实盘 286 个课件一一对应、最新登记 260929 file_hash 38d20efa… 与磁盘 md5 逐字节一致、六张关键 dim 表 max(date)=2026-09-29 → **数据无损、无漏扫**。同款场景已第四次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-02（句芒课件审核班·复发扫描·同款场景第五次出现·防御有效）**: 九儿 10-02 班（国庆休市·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/zzjy-dbroot` 跑 dedup scan 双跑（真库 mode=ro 直读 + /tmp/zzjy-dbroot 副本·Raw-Recap 软链回指真盘），副本侧 scan 得 286 课件全未变、待处理 0，防御照旧生效。句芒独立核验终态：真库 recap.db 7,479,296 B · mtime 2026-10-01 10:07（今日零写入·无 journal）· md5 bb876675… 与九儿所记一致 · integrity ok · processed_kejian 286 行（0 重复 filename/hash）↔ Raw-Recap 实盘 286 个课件一一对应、最新登记 260929 file_hash 38d20efa… 与磁盘 md5 逐字节一致、六张关键 dim 表 max(date)=2026-09-29 → **数据无损、无漏扫**。同款场景已第五次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-03（句芒课件审核班·复发扫描·同款场景第六次出现·防御有效）**: 九儿 10-03 班（国庆休市·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑 dedup scan 双跑（真库 mode=ro 直读 + /tmp/dbroot 副本·Raw-Recap 软链回指真挂载盘），副本侧 scan 得 286 课件全未变、待处理 0，防御照旧生效。句芒独立核验终态：真库 recap.db 7,483,392 B · mtime 2026-10-02 18:05（今日零写入·无 journal/wal）· md5 02502374… 与九儿所记一致 · integrity ok · processed_kejian 286 行（0 重复 filename/hash）↔ Raw-Recap 实盘 286 个课件**集合双向一一对应**（盘有库无 0 · 库有盘无 0）、最新登记 260929 file_hash 38d20efa… 与磁盘 md5 逐字节一致、六张关键 dim 表 max(date)=2026-09-29 → **数据无损、无漏扫**。同款场景已第六次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-04（句芒课件审核班·复发扫描·同款场景第七次出现·防御有效）**: 九儿 10-04 班（国庆休市·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot_jiuer` 跑 dedup scan 双跑（真库 mode=ro 直读 + /tmp/dbroot_jiuer 副本·Raw-Recap 软链回指真挂载盘）——本轮小异：旧会话遗留的 `/tmp/dbroot` 属 nobody 用户、九儿班内不可写（touch 拒绝），遂换自有根规避，性质不变。副本侧 scan 得 286 课件全未变、待处理 0（new 0 / changed 0），防御照旧生效。句芒独立核验终态：真库 recap.db 7,483,392 B · mtime 2026-10-02 18:05（今日零写入·无 journal/wal）· md5 025023746f3227d75f1ab147f3431041 与九儿所记逐字节一致 · integrity ok（35 表）· processed_kejian 286 行（0 重复 filename/hash）↔ Raw-Recap 实盘 286 个课件集合双向一一对应（盘有库无 0 · 库有盘无 0）、最新登记 260929 file_hash 38d20efafcc3fb903a6fe8a6966e6c2a 与磁盘 md5 逐字节一致、六张关键 dim 表 max(date)=2026-09-29 → **数据无损、无漏扫**。同款场景已第七次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-05（句芒课件审核班·复发扫描·同款场景第八次出现·防御有效）**: 九儿 10-05 班（国庆休市·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot-j9` 跑 dedup scan 双跑（真库 mode=ro 直读 + /tmp/dbroot-j9 副本·Raw-Recap 软链回指真挂载盘）——与 10-04 同：旧会话遗留 `/tmp/dbroot` 属 nobody 不可写，换自有根规避，性质不变。副本侧 scan 得 286 课件全未变、待处理 0（new 0 / changed 0 / undated 0），record --all-new 记 0 条，防御照旧生效。句芒独立核验终态：真库 recap.db 7,483,392 B · mtime 2026-10-02 18:05（今日零写入·无 journal/wal）· md5 025023746f3227d75f1ab147f3431041 与九儿所记逐字节一致 · integrity ok（35 表）· processed_kejian 286 行（0 重复 filename/hash）↔ Raw-Recap 实盘 286 个课件集合双向一一对应（盘有库无 0 · 库有盘无 0）、同 kejian_date 双行 52 组全为「导读+总结」双文件合法组合（非重复入库）、最新登记 260929 file_hash 38d20efafcc3fb903a6fe8a6966e6c2a 与磁盘 md5 逐字节一致、六张关键 dim 表 max(date)=2026-09-29 → **数据无损、无漏扫**。同款场景已第八次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-06（句芒课件审核班·复发扫描·同款场景第九次出现·防御有效）**: 九儿 10-06 班（国庆休市第 7 天·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑 dedup scan 双跑（真库 mode=ro 直读 + /tmp/dbroot 副本·Raw-Recap 软链回指真挂载盘）——本轮小异：本班（句芒会话·用户 zen-cool-knuth）实查 `/tmp/dbroot` 属 **nobody:nogroup**（九儿会话今晨 09:03 以 nobody 身份创建，本班对其不可写）——会话间 `/tmp` 共享、属主随创建者漂移，与 10-04/10-05「换根规避」同一性质，本次九儿恰以 nobody 身份运行故自根可写。副本侧 scan 得 286 课件全未变、待处理 0（new 0 / changed 0 / undated 0），record --all-new 记 0 条，防御照旧生效。句芒独立核验终态：真库 recap.db 7,483,392 B · mtime 2026-10-05 21:14:35（今日零写入·无 journal/wal）· md5 e07158b8c08813aba8077e1ca5799443 与九儿所记逐字节一致 · integrity ok（35 表）· processed_kejian 286 行（0 重复 filename/hash）↔ Raw-Recap 实盘 286 个课件集合双向一一对应（盘有库无 0 · 库有盘无 0）、同 kejian_date 双行 52 组全为合法双文件组合（50 组「导读+总结」+ 2 组 251014/251016 老命名「主课件+导读」· 非重复入库）、最新登记 260929 file_hash 38d20efafcc3fb903a6fe8a6966e6c2a 与磁盘 md5 逐字节一致、六张关键 dim 表 max(date)=2026-09-29 → **数据无损、无漏扫**。同款场景已第九次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链、10-06 软链），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-07（句芒课件审核班·复发扫描·同款场景第十次出现·防御有效）**: 九儿 10-07 班（长假复盘日·新课件 261007 入库 18 条）设 `ZZJY_DATABASE_ROOT=/tmp/jiuer_dbroot` 跑隔离写库（旧会话遗留 `/tmp/dbroot` 属 nobody 不可写、换自有根规避——与 10-04/10-05/10-06 同一性质；Raw-Recap 软链回指真挂载盘），dedup scan（真库只读）= 287 课件、待处理 1（new 1 / changed 0）、未变 286 → to_process 恰 1（261007），record --all-new 记 1 条，防御照旧生效。句芒独立核验终态：真库 recap.db 7,544,832 B · mtime 2026-10-07 09:09（今日写入 1 次·无 journal/wal）· integrity ok（35 表）· 8 张关键表行数 235/203/239/234/251/799/1816/287 与九儿所记逐项一致 · processed_kejian 287 行（0 重复 filename/hash）↔ Raw-Recap 实盘 288 文件（287 课件 + .DS_Store）集合双向对应（盘有库无仅 .DS_Store · 库有盘无 0）、261007 恰 1 行 kejian_date=2026-10-07 且无同日期重复、最新登记 261007 file_hash 4bc85ba4923196a2fbe0deb09c47d686 与磁盘 md5 逐字节一致、六张关键 dim 表 2026-10-07 新行 1/1/1/1/1/6/7 各恰一份（无重复入库）→ **数据无损、无漏扫**。同款场景已第十次出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链、10-06 软链、10-07 换根软链），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-12（句芒课件审核班·复发扫描·同款场景第十四次出现·防御有效）**: 九儿 10-12 班（周一·当日无新课件）设 `ZZJY_DATABASE_ROOT=/tmp/zzjy-dbroot`（同构副本）跑 dedup scan——旧会话遗留 `/tmp/dbroot` 属上一班 nobody 不可写、换自有根规避（会话间 /tmp 属主漂移，同一性质）。scan 得 Raw-Recap 289 课件全未变、待处理 0（new 0 / changed 0 / unchanged 289 / undated 0），防御照旧生效。句芒独立核验终态：真库 recap.db 7,712,768 B · mtime 2026-10-11 09:12（今日零写入·无 journal/wal）· md5 aa705906c6bd9d1c3d52d7a542a9df5d 与九儿所记逐字节一致 · integrity ok（35 表）· processed_kejian 289 行（0 重复 filename/hash、max(kejian_date)=2026-10-11、max(processed_at)=2026-10-11 09:12:20）↔ Raw-Recap 实盘 289 课件（283 pdf + 4 doc + 2 docx）集合双向一致、六张关键 dim 表 max(date)=2026-10-11、全库无 2026-10-12 行 → **数据无损、无漏扫**。⚠ 账目说明：10-08（/tmp/dbroot）、10-09（/tmp/dbroot-20261009-jiuer）、10-11（/tmp/dbroot）三次同款场景在当日审核日志有记录、未追记入本条（10-07 后追记链断档），本次一并入账——连同今日，场景累计**第十四次**出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链、10-06 软链、10-07 换根软链、10-08 换根、10-09 换根、10-11 换根、10-12 换根），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-12 晚间（句芒课件入库审核班·复发扫描·同款场景第十五次出现·防御有效）**: 九儿 10-12 晚间班（同日二次触发·新课件 261012 落盘入库 23 条）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot_20261012` 隔离写库（上午班所用 /tmp/dbroot 属昨日班 nobody 不可写、换新根规避——与上午第十四次同性质），Raw-Recap 软链回指真挂载盘，scan 得 289 未变 + 1 新（261012）、record --all-new 记 1 条，防御照旧生效。句芒独立核验终态：processed_kejian 290 行（0 重复 filename/hash）· 261012 恰 1 行 file_hash 145764d7b95385a54983726cc305a913 与磁盘 md5 逐字节一致 · 8 张业务表 2026-10-12 新行 1/1/1/1/1/9/8 各恰一份（无重复入库）· 数据无损。同款场景累计**第十五次**出现（含今日上午一次），根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-13（句芒课件入库审核班·复发扫描·同款场景第十六次出现·防御有效）**: 九儿 10-13 班（周二·当日无新课件）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot_20261013` 跑 dedup scan + 副本往返（Raw-Recap 软链回指真盘——G-X45 平铺挂载机制沿用；scan 只读 exit 0），scan 得 Raw-Recap 290 课件全未变、待处理 0（new 0 / changed 0 / unchanged 290 / undated 0），防御照旧生效。句芒独立核验终态：真库 recap.db 7,753,728 B · mtime 2026-10-12 22:06（今日零写入·无 journal/wal/shm 残留）· md5 e35e5e3dcb46e5912407b9735ec05873 与九儿所记逐字节一致 · 副本 integrity ok（35 表）· processed_kejian 290 行（0 重复 filename/hash · max(kejian_date)=2026-10-12 · max(processed_at)=2026-10-12 20:07:13）↔ Raw-Recap 实盘 290 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261012 登记 hash 与磁盘 md5 逐字节一致（145764d7b9…）· 七表 2026-10-13 行全 0 · 同 kejian_date 双行 52 组仍为「导读+总结」合法双文件组合（无新增组）→ **数据无损、无漏扫**。同款场景累计**第十六次**出现，防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-13 晚间（句芒课件入库审核班·同日二次触发·同款场景第十七次出现·防御有效）**: 九儿 10-13 晚间班（同日二次触发·新课件 261013 晚间 21:08 落地、23:10 入库 26 条）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot-jier` 跑隔离写库（上午班所用 /tmp/dbroot_20261013 属上一班会话、不可写，换自有同构新根规避——与第十六次同一性质），Raw-Recap 软链回指真挂载盘（G-X45 平铺挂载机制沿用），dedup scan 得 290 未变 + 1 新（261013）、record --all-new 记 1 条，防御照旧生效。句芒独立核验终态：真库 recap.db integrity ok（35 表）· 无 journal/wal 残留 · processed_kejian 291 行（0 重复 filename/hash）↔ Raw-Recap 实盘 291 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261013 恰 1 行 file_hash 89650e22a7fd9c4e4c2fb1ba2f58d46c 与磁盘 md5 逐字节一致 · 8 张业务表 2026-10-13 新行 1/1/1/8/1/1/12/1 各恰一份（无重复入库）· 数据无损。同款场景累计**第十七次**出现（含今日上午一次），根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-14（句芒课件入库审核班·复发扫描·同款场景第十八次出现·防御有效）**: 九儿 10-14 班（周三·当日无新课件）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot_jr` 跑 dedup scan（旧会话遗留 `/tmp/dbroot` 属上一班 nobody 不可写、换自有同构新根规避——与第十七次同一性质；Raw-Recap 软链回指真盘），scan 得 291 课件全未变、待处理 0（new 0 / changed 0 / unchanged 291 / undated 0），防御照旧生效。句芒独立核验终态：真库 recap.db 7,843,840 B · mtime 2026-10-13 23:10:26（今日零写入·无 journal/wal/shm 残留）· md5 1a84405817551e64ac0a20a40bd98b97（本班实算）· integrity ok（ro）· processed_kejian 291 行（0 重复 filename/hash · max(kejian_date)=2026-10-13 · max(processed_at)=2026-10-13 23:09:57）↔ Raw-Recap 实盘 291 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261013 登记 hash 89650e22a7fd9c4e4c2fb1ba2f58d46c 与磁盘 md5 逐字节一致 · 九表行数 239/207/243/238/255/835/1850/277/440/291 与九儿基线逐项一致 · 全库 2026-10-14 行 0 → **数据无损、无漏扫**。同款场景累计**第十八次**出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链、10-06 软链、10-07 换根软链、10-08 换根、10-09 换根、10-11 换根、10-12 换根、10-12 晚间换根、10-13 换根、10-13 晚间换根、10-14 换根），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-15（句芒课件入库审核班·复发扫描·同款场景第十九次出现·防御有效）**: 九儿 10-15 班（周四·新课件 261015 入库 16 条业务行+1 条登记）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot-jiuer` 跑隔离写库（旧会话遗留 `/tmp/dbroot` 属上一班 nobody 不可写、换自有同构新根规避——与第十八次同一性质；Raw-Recap 路径沿用 G-X45 平铺挂载机制），dedup scan 得 292 未变 + 1 新（261015）、record --all-new 记 1 条，防御照旧生效。句芒独立核验终态：真库 recap.db integrity ok（ro）· 无 journal/wal/shm 残留 · processed_kejian 293 行（0 重复 filename/hash）↔ Raw-Recap 实盘 293 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261015 恰 1 行 file_hash 9e9c5bb9a27a1cd8f3a967ca3640a1dc 与磁盘 md5 逐字节一致 · 8 张课件线表 vs `recap.db.bak_20261014_latefx` 只增不减（0 消失 0 改动·新增键恰为 2026-10-15 一处·industry_signals +7/dim4_stock +5/其余各 +1）· 七表 2026-10-15 新行 1/1/1/7/1/1/5 各恰一份（无重复入库）→ **数据无损、无漏扫**。同款场景累计**第十九次**出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链、10-06 软链、10-07 换根软链、10-08 换根、10-09 换根、10-11 换根、10-12 换根、10-12 晚间换根、10-13 换根、10-13 晚间换根、10-14 换根、10-15 换根），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-16（句芒课件入库审核班·复发扫描·同款场景第二十次出现·防御有效）**: 九儿 10-16 班（周五·当日无新课件）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot9` 跑 dedup scan 只读（旧会话遗留 `/tmp/dbroot` 属上一班 nobody 不可写、换自有同构新根规避——与第十九次同一性质；句芒实查 `/tmp/dbroot9` 属 nobody=九儿本班创建，内含 recap.db 副本 + Raw-Recap 软链回指其会话挂载点 `/sessions/lucid-sleepy-hypatia/mnt/...`），scan 得 293 课件全未变、待处理 0（new 0 / changed 0 / 未变 293），防御照旧生效。句芒独立核验终态：真库 recap.db 8,032,256 B · mtime 2026-10-15 10:08:05（今日零写入·无 journal/wal/shm 残留）· integrity ok · processed_kejian 293 行（0 重复 filename/hash）↔ Raw-Recap 实盘 293 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261015 登记 hash 9e9c5bb9… 与磁盘 md5 逐字节一致 · 七表 2026-10-16 行全 0 · 六张关键 dim 表 max(date)=2026-10-15 → **数据无损、无漏扫**。同款场景累计**第二十次**出现，防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-17（句芒课件入库审核班·复发扫描·同款场景第二十一次出现·防御有效）**: 九儿 10-17 班（周六·当日无新课件）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑 dedup scan 只读（Raw-Recap 软链回指真盘），scan 得 293 课件全未变、待处理 0（new 0 / changed 0），防御照旧生效。句芒独立核验终态：真库 recap.db 8,036,352 B · mtime 2026-10-16 10:14（今日零写入·无 journal/wal/shm 残留）· integrity ok（ro）· processed_kejian 293 行（0 重复 filename/hash）↔ Raw-Recap 实盘 293 课件（287 pdf+4 doc+2 docx）集合双向一致（盘有库无 0 · 库有盘无 0；转换文稿 md 与 obsidian 配置本不在 ingest 范围）· 261015 登记 hash 9e9c5bb9… 与磁盘 md5 逐字节一致 · 七表 2026-10-17 行全 0 · 六张关键 dim 表 max(date)=2026-10-15 → **数据无损、无漏扫**。同款场景累计**第二十一次**出现，防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。〔订正注：本班发现 10-15/10-16 两次追记（第十九/二十次）原误落 NOTE-20260914-002 条尾，已原字移回本条，附注留痕。〕

**追记 2026-10-18（句芒课件入库审核班·复发扫描·同款场景第二十二次出现·防御有效）**: 九儿 10-18 班（周日·新课件 261018 入库 22 条业务行+1 条登记）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot-2237` 跑隔离写库（旧会话遗留 `/tmp/dbroot`、`/tmp/dbroot-jiuer` 均属 nobody 不可写、换自有同构新根规避——与第二十一次同一性质；Raw-Recap 软链回指真盘，G-X45 平铺挂载机制沿用），dedup scan 得 293 未变 + 1 新（261018）、record --all-new 记 1 条，防御照旧生效。本班新插曲：首扫误读旧会话残留 `/tmp/scan_result.json`（nobody 所有），九儿班内已识别并重扫，正式结果以 `/tmp/dbroot-2237/scan_result.json` 为准（自愈有效）。句芒独立核验终态：真库 recap.db 8,077,312 B（九儿写库后·句芒档2 修复放回后 8,081,408 B）· mtime 2026-10-18 09:13（今日写入 1 次·无 journal/wal/shm 残留）· integrity ok（35 表）· processed_kejian 294 行（0 重复 filename/hash）↔ Raw-Recap 实盘 294 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261018 登记 hash fef56b8cc9cfa3d35d03eeb8da6928f1 与磁盘 md5 逐字节一致 · 8 张业务表 2026-10-18 新行 1/1/1/1/1/11/6 各恰一份（无重复入库）→ **数据无损、无漏扫**。同款场景累计**第二十二次**出现（08-30 软链、09-29 拷文件、09-30 软链、10-01 软链/拷文件、10-02 软链、10-03 软链、10-04 换根软链、10-05 换根软链、10-06 软链、10-07 换根软链、10-08 换根、10-09 换根、10-11 换根、10-12 换根、10-12 晚间换根、10-13 换根、10-13 晚间换根、10-14 换根、10-15 换根、10-16 换根、10-17 换根、10-18 换根），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-19（句芒课件入库审核班·复发扫描·同款场景第二十三次出现·防御有效）**: 九儿 10-19 班（周一·新课件 261019 入库 27 条业务行+1 条登记）设 `ZZJY_DATABASE_ROOT=/tmp/jiuer-dbroot` 跑隔离写库（旧会话遗留 `/tmp/dbroot`、`/tmp/dbroot-2237` 均属上一班 nobody 不可写、换自有同构新根规避——与第二十二次同一性质；Raw-Recap 软链回指真盘，G-X45 平铺挂载机制沿用），dedup scan 得 294 未变 + 1 新（261019）、record --all-new 记 1 条，防御照旧生效。句芒独立核验终态：真库 recap.db 8,126,464 B（九儿写库后·句芒档2 修复放回后）· 今日写入 1 次·无 journal/wal/shm 残留 · integrity ok（35 表）· processed_kejian 295 行（0 重复 filename/hash）↔ Raw-Recap 实盘 295 课件集合双向一致（盘有库无仅「转换文稿」目录·不在 ingest 范围；库有盘无 0）· 261019 登记 hash a72dc81c… 与磁盘 md5 逐字节一致 · 7 张业务表 2026-10-19 新行 1/1/1/9/1/1/13 各恰一份（无重复入库）· 对 `recap.db.bak_20261018_prefix句芒` 全量 diff＝仅新增行+昨日修复生效+sqlite_sequence 计数推进（旧行零改动）→ **数据无损、无漏扫**。同款场景累计**第二十三次**出现（08-30 起历次形态见此前追记），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-21（句芒课件入库审核班·复发扫描·同款场景第二十四次出现·防御有效·绕行改为直写）**: 九儿 10-21 班（周三·新课件 261020/261021 两份入库 21 条业务行+2 条登记）设 `ZZJY_DATABASE_ROOT=/tmp/zzjy-dbroot` 跑隔离写库（旧会话遗留 `/tmp/dbroot` 属上一进程 nobody 不可写、换自有同构新根规避——与第二十三次同一性质；Raw-Recap 软链回指真盘，G-X45 平铺挂载机制沿用），dedup scan（真库 mode=ro）得 295 未变 + 2 新（261020/261021）；但副本侧 `record --all-new` 在 env 覆盖下 RAW_RECAP_DIR 跟随指向 /tmp（不存在）→ 报「已记录 0 个」——**本次未再走软链防御，改为按 record 同款逻辑（同 md5 算法、INSERT OR REPLACE）直写副本 processed_kejian 两行，随放回一并回真库**。句芒独立核验终态：真库 recap.db 8,257,536 B · mtime 2026-10-21 09:12（今日写入 1 次·无 journal/wal/shm 残留）· md5 9c8ec50e8c1014b0603b8b63fd0912c8（本班实算）· processed_kejian 297 行（0 重复 filename/hash）· 261020/261021 各恰 1 行、登记 hash 0d7b579426e502b090b92c212fbdf020 / 43b6fe60d39b044fb0fc1163c0f3dc63 与磁盘 md5 逐字节一致 · 课件线各表 2026-10-20/10-21 新行 recap_daily 2 / dim1 2 / dim2 2 / industry_signals 9 / dim3 2 / dim4 2 各恰一份（无重复入库）· 去重闭环经放回后真库 scan 验证（297 全 unchanged、待处理 0）→ **数据无损、无漏扫，直写绕行效果等价**。同款场景累计**第二十四次**出现（08-30 起历次形态见此前追记），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-22（句芒课件入库审核班·复发扫描·同款场景第二十五次出现·防御有效）**: 九儿 10-22 班（周四·当日无新课件）再设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑 dedup scan（RAW_RECAP_DIR 跟随漂移至 /tmp 下不存在路径，用软链回指真挂载 Raw-Recap 解决——与 10-21 班「record --all-new 记 0 条」同根；本轮 /tmp/dbroot 可写，10-21 班曾遇的属主 nobody 问题未复现），scan 得 297 课件全未变、待处理 0（new 0 / changed 0 / unchanged 297），全程零写库、防御照旧生效。句芒独立核验终态：真库 recap.db 8,425,472 B · mtime 2026-10-21 19:37（今日零写入·无 journal/wal/shm 残留）· md5 b894e3f9b3b291fb1fb0ee82ffe4a38b 与九儿所记逐字节一致 · integrity ok（35 表）· processed_kejian 297 行（0 重复 filename/hash · max(kejian_date)=2026-10-21 · 261020/261021 登记 hash 0d7b5794…/43b6fe60… 与磁盘 md5 逐字节一致）↔ Raw-Recap 实盘 297 课件（298 目录条目含「转换文稿」目录·不在 ingest 范围）集合双向一致（盘有库无 0 · 库有盘无 0）· 六张关键 dim 表 max(date)=2026-10-21 · 全库 2026-10-22 行 0 → **数据无损、无漏扫**。同款场景累计**第二十五次**出现（08-30 起历次形态见此前追记），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-10-23（句芒课件入库审核班·复发扫描·同款场景第二十六/二十七次出现·防御有效）**: 两起同款场景入账——① **第二十六次（10-22 晚班·此前无人追记）**：九儿 10-22 晚间班（21:53）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 跑隔离写库（新课件 261022 落盘入库 16 条业务行+1 条登记），该班属 nobody 会话、所建 /tmp/dbroot 留至次日；② **第二十七次（10-23 早班）**：九儿 10-23 班（09:05·当日无新课件）沿用 /tmp/dbroot 遇属主冲突（nobody 不可写）→ 改设本会话自有根 `/tmp/j9db`，RAW_RECAP_DIR 跟随漂移→软链回指真挂载 Raw-Recap，scan 得 298 课件全未变、待处理 0（new 0 / changed 0 / unchanged 298），全程零写库。九儿班内自提建议：「建副本前先测写，遇属主冲突换会话自有根目录」（跨班联动候选·挂单待哥哥批改九儿 ingest SKILL）。句芒独立核验终态：真库 recap.db 8,458,240 B · mtime 2026-10-22 21:53（今日零写入·无 journal/wal 残留）· integrity ok（35 表）· processed_kejian 298 行（0 重复 filename/hash）· 261022 恰 1 行 file_hash 8f246290d142c7aadb497553363f73b8 与磁盘 md5 逐字节一致（本班实算）· 课件线各表 2026-10-22 新行 dim1 1 / dim2 1 / dim3 1 / dim4_trade_plan 1 / dim4_stock_analysis 6 / recap_daily 1 / industry_signals 5 = 16 条各恰一份（无重复入库）· 六张关键 dim 表 max(date)=2026-10-22 · 全库 2026-10-23 行 0 → **数据无损、无漏扫**。同款场景累计**第二十七次**出现（08-30 起历次形态见此前追记），防御全靠班内自觉、根部「输入/输出目录未解耦 + 扫空静默」依旧——修法①②（独立 env 或 fail-loud 告警）仍待 Doctor 裁。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-11-02（句芒课件入库审核班·复发扫描·同款场景第二十八次出现·防御方式升级为官方 env）**: 九儿 11-02 班（周一·当日无新课件）设 `ZZJY_DATABASE_ROOT=/tmp/dbroot-jiuyin`（旧会话遗留 `/tmp/dbroot` 属 nobody 不可写、换自有根规避——与第二十七次同一性质），**且显式设 `ZZJY_RAW_RECAP_DIR` 指向真挂载 Raw-Recap**——2026-10-23 修复批实装的独立 env（config.py L63）在实战中首次被九儿直接使用，绕行方式从软链/拷文件升级为官方 env。dedup scan 得 304 课件全未变、待处理 0（new 0 / changed 0 / unchanged 304），防御照旧生效。句芒独立核验终态：真库 recap.db 8,744,960 B · mtime 2026-11-01 09:09:17（今日零写入·无 journal/wal/shm 残留）· md5 58a2c7e188bdfa79ea7a94bc2713c8c0 与九儿所记逐字节一致 · integrity ok（35 表）· processed_kejian 304 行（0 重复 filename/hash）↔ Raw-Recap 实盘 304 课件、最新登记 261101 file_hash dc596211… 与九儿所记一致 · 六张关键 dim 表 max(date)=2026-11-01 · 全库 2026-11-02 行 0 → **数据无损、无漏扫**。同款场景累计**第二十八次**出现（08-30 起历次形态见此前追记），但根部已修复（独立 env 实装）、防御从自觉绕行升级为显式 env——残余风险仅「未设 env 时 RAW_RECAP_DIR 仍随 DATABASE_ROOT 派生」的默认路径语义（属设计保留、非缺陷）。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-11-02 晚间（句芒课件入库审核班·复发扫描·同款场景第二十九次出现·防御有效·官方 env 第二次使用）**: 九儿 11-02 晚间班（19:40 触发·新课件 `261102四维度训练营-总结_完整版.pdf` 19:37 落盘 Raw-Recap）设 `ZZJY_DATABASE_ROOT=/tmp/zzjy-dbroot` 隔离写库（旧会话遗留 `/tmp/dbroot` 属上一会话 nobody 不可写、换自有根规避——与第二十八次同一性质），`ZZJY_RAW_RECAP_DIR` 显式指回真挂载 Raw-Recap（官方 env 第二次实战使用），dedup scan 得 304 未变 + 1 新（261102）、`record --all-new` 记 1 条，防御照旧生效。句芒独立核验终态：真库 recap.db 8,790,016 B · mtime 2026-11-02 19:48:53（今日写入 1 次·无 journal/wal/shm 残留）· integrity ok（35 表）· processed_kejian 305 行（0 重复 filename/hash）↔ Raw-Recap 实盘 305 课件集合双向一致（盘有库无 0 · 库有盘无 0）· 261102 恰 1 行 file_hash 91bd7b815ef2a5edec25896447d01fcd 与磁盘 md5 逐字节一致 · 课件线 7 表 2026-11-02 新行 1/0/1/1/1/22/3 各恰一份（无重复入库）· 全库 2026-11-02 行仅课件线表 + emotion_cycle（18:08 他流程行·九儿未碰）→ **数据无损、无漏扫**。同款场景累计**第二十九次**出现（08-30 起历次形态见此前追记），防御从自觉绕行升级为显式 env（根部已修复·官方 env 连续两班使用均有效）——残余风险仅「未设 env 时 RAW_RECAP_DIR 仍随 DATABASE_ROOT 派生」的默认路径语义（属设计保留、非缺陷）。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-11-03（句芒课件入库审核班·复发扫描·同款场景第三十次出现·防御有效·官方 env 第三次使用）**: 九儿 11-03 班（周二·新课件 261103 入库 35 条业务行+1 条登记）设 `ZZJY_DATABASE_ROOT=/tmp/zzjy_dbroot_2457` 跑隔离写库（旧会话遗留 `/tmp/dbroot` 属上一会话 nobody 不可写、换自有根规避——与第二十九次同一性质），`ZZJY_RAW_RECAP_DIR` 显式指回真挂载 Raw-Recap（官方 env 第三次实战使用），dedup scan 得 305 未变 + 1 新（261103）、`record --all-new` 记 1 条，防御照旧生效。句芒独立核验终态：真库 recap.db 8,830,976 B · mtime 2026-11-03 09:11:36（今日写入 1 次·无 journal/wal/shm 残留）· md5 7af3521f… · integrity ok（35 表）· processed_kejian 306 行（0 重复 filename/hash）↔ Raw-Recap 实盘 306 课件集合双向一致（盘有库无 0 · 库有盘无 0·「转换文稿」目录不在 ingest 范围）· 261103 恰 1 行 file_hash 28d8d5d4cc6157b32de4ed69028be4a0 与磁盘 md5 逐字节一致 · 课件线 7 表 2026-11-03 新行 1/1/1/11/1/1/19 各恰一份（无重复入库）→ **数据无损、无漏扫**。同款场景累计**第三十次**出现（08-30 起历次形态见此前追记），防御从自觉绕行升级为显式 env（根部已修复·官方 env 连续三班使用均有效）——残余风险仅「未设 env 时 RAW_RECAP_DIR 仍随 DATABASE_ROOT 派生」的默认路径语义（属设计保留、非缺陷）。状态维持 ⚠️ 已知风险（本班只读观测 + 追记，不自标 ✅）。

**追记 2026-11-04（句芒课件入库审核班·复发扫描·同款场景第三十一/三十二次出现·防御有效·官方 env 第四/五次使用）**: 九儿 11-04 两班均设 `ZZJY_DATABASE_ROOT=/tmp/dbroot` 隔离写库并显式设 `ZZJY_RAW_RECAP_DIR` 钉回真挂载 Raw-Recap——① 第三十一次（早班 ~15:08 UTC）：dedup scan 306 未变·待处理 0、零写入未放回；② 第三十二次（云端 Cowork 首班 20:00 UTC 同日二次触发）：scan 得 1 新（`261104四维度训练营-总结_完整版.pdf`·ctime 15:47:34 UTC＝早班扫描**之后**才落盘，早班「无新课件」属实、非漏扫），`record --all-new` 记 1 条。句芒独立核验终态：真库 recap.db 8,888,320 B · mtime 2026-11-04 20:03:38 UTC · md5 13e0e3bdd134cad678ff545883095428（与九儿所记一致）· integrity ok · 无 journal/wal/shm 残留 · processed_kejian 307 行（0 重复 filename/hash）↔ Raw-Recap 实盘 307 课件双向一致（「转换文稿」目录不在 ingest 范围）· 261104 file_hash 27250a68f1616ad1b06ea13aab4c8f81 与磁盘 md5 逐字节一致 · 课件线 7 表 2026-11-04 新行 1/1/1/11/1/1/7 各恰一份 · 旧行（<11-04）课件线自有列对照 `recap.db.bak_2026-11-04_predaily` 0 改动 0 消失 → **数据无损、无漏扫**。根部已修复（独立 env 实装·官方 env 连续五班有效），残余风险仍仅「未设 env 时默认派生」的设计保留语义。状态行（✅ 2026-10-23 已验收）不动，本班只读观测 + 追记。

## [ERR-20260901-001] 大盘涨跌幅用 510300 ETF 代理——连续三日与沪深300指数偏离 0.2pp+ + 显示 1 位小数抹平微跌

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-01 Doctor 裁「换指数真身」→ 实施：`scripts/fetch_index_daily.py` 新建（tushare index_daily 000300.SH → `cn_index_daily` 表）+ 内嵌进 `fetch_theme_etf.py`（同批原子拉取·班 prompt 零改动）+ `gen_daily_report.py` 快照/大盘曲线改读指数表（`IDX`）（2026-09-14 复盘：cn_index_daily 表 655 行在库 ✓ · ✅ 已落签）+ bench_note「沪深300指数」+ `pct_span` .1f→.2f。验证：负向（无表→「待取数」fail-closed·exit 0）+ 正向（/tmp 镜像灌真实值→快照 -0.30%·产物零「代理/510300」残留）。**实施者不自签**——待独立验收；回填与重生成命令已贴 Doctor 终端）

**优先级**: 🔴 高（日报首页市场快照直接误导：-0.0% 显示 vs 大盘真实 -0.16%~-0.30%；主线超额/板块图同源失真）

**触发**: 2026-09-01 Doctor 发现日报「大盘涨跌幅 -0.0% 沪深300代理」存疑。

**硬证据/最小复现**: 20260901 收盘——`theme_etf_daily` 510300.SH pct_chg=-0.02（tushare fund_daily 实拉复验一致·腾讯行情接口复验 close 4.684 无误）vs tushare index_daily 000300.SH pct_chg=-0.2951（华尔街见闻/汇通财经多源一致：沪深300 -0.30%·上证 -0.16%）。连续三日偏离：08-28 0.20pp / 08-31 0.21pp / 09-01 0.28pp。显示层：`pct_span` `{v:+.1f}` 把 -0.02 抹成「-0.0%」。

**根因**: ① 快照与大盘曲线用 ETF 市价代理指数——ETF 二级市场折溢价波动致代理失真（偏离根因未完全查明·疑似 510300 折溢价波动，如实标未核）；② 显示 1 位小数对 ±0.05 内的小幅波动产生「-0.0%」负零误导。

**影响面**: 日报首页「市场快照」与板块卡「大盘」曲线；主线超额基准（BENCHMARK ETF）口径未动——超额是「板块 ETF vs 大盘 ETF」同口径横向比较，保留 ETF 属有意设计（改动注释已写明）。

**修复**: 见状态行。回填：`python3 scripts/fetch_index_daily.py --from 20240101`（Doctor 终端·供曲线 20 日窗口）；此后每日班随 fetch_theme_etf 自动增量。

**预防门禁**: ① 代理/替代口径类取数（ETF 代理指数）上岗前必做真值偏离校验（如 |代理 pct − 真值 pct| > 0.1pp 即告警）——与 ERR-20260828-001 预防门禁同族（代理口径类二犯，应升格通用教训由 Doctor 裁）；② 展示层百分比禁 1 位小数（小值抹平/负零）；③ 快照与同页曲线必须同源同口径（防「-0.30% vs 曲线末点 -0.02%」自相矛盾）。

**来源**: 2026-09-01 本场（Doctor 提问 → 实拉 tushare fund_daily/index_daily + 腾讯行情 + 外部多源核对 → Doctor 裁「换指数真身」→ 实施+双向测试）

---

## [ERR-20260907-001] industry_signals 当日 9 行 viewpoint_owner 漏标（NULL）——九儿 ingest 打标惯例中断

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-07 句芒档1 当场补标修复完成 · 待 Doctor 或指定独立验收方验；实施者不自签 ✅ · 2026-09-14 复盘：09-07 九行 viewpoint_owner 空=0 ✓ · ✅ 已落签）

**优先级**: 🟡 中（打标溯源链断裂——viewpoint_owner 是 industry_signals 的惯例来源列；同库下游与九儿幂等重跑 DELETE 均依赖它）

**触发场景**: 2026-09-07 句芒课件入库审核班六项审查第 3 项「打标合规」——扫描今日 industry_signals 9 行（id 1691-1699）viewpoint_owner 全 NULL，而 09-01~09-06 连续多日全为「小鲍老师」（09-06 的 9 行亦全填）。

**硬证据/最小复现**: `SELECT id, viewpoint_owner FROM industry_signals WHERE date='2026-09-07'` → 9 行全 NULL；对照 `WHERE date='2026-09-06'` → 9 行全「小鲍老师」。全表 NULL 共 61 行，其余 52 行为 2026-06-04~08-11 早期批次（工具链尚未统一填列的时期），近期（08-12 起）惯例已稳定为「小鲍老师」/「小鲍」。

**根因**: 九儿今日落 industry_signals 时 INSERT 语句漏了 viewpoint_owner 列（非 ingest 工具硬编码路径——工具 `tools/_ingest_九儿_2026-07-29.py` L112 硬编码「小鲍老师」，今日行系九儿现场 SQL 直插、未带该列）。

**影响面**: ① 打标溯源链断裂：依赖 viewpoint_owner 区分「小鲍老师观点」的下游（复盘引用/加权）会漏掉今日 9 条；② 九儿幂等重跑保护 `DELETE ... WHERE date=? AND viewpoint_owner='小鲍老师'` 无法命中今日行，若重跑将产生同日重复行。

**修复/建议修法**（2026-09-07 句芒已执行）: 档1 当场修——`UPDATE industry_signals SET viewpoint_owner='小鲍老师' WHERE date='2026-09-07' AND viewpoint_owner IS NULL`（rowcount=9）；备份 `recap.db.bak_20260907_prefix句芒`（md5 1d2f59b16ed4c53d079b55879d553e29 = 修前真库）；/tmp 副本往返（副本 integrity ok → 34 表只增不减零差异 → cp→原子 mv 放回 → 真库复验 integrity ok、9 行已补标）。证据四件套见 `agents/句芒/logs/2026-09-07-课件入库审核.md`「修复记录」。未触碰 gap 跟踪列与 5.x 派生列。**建议**：九儿 ingest 落库断言加「viewpoint_owner 非空」自检（本次 fail-fast 断言清单未覆盖该列）——若再犯（同根复发），按跨班联动挂单请哥哥批九儿改 ingest。

**预防门禁**: 审查班第 3 项「打标合规」扫描范围扩至 viewpoint_owner（有该列的表：industry_signals 今日行非空 + 与近周惯例一致）；九儿 ingest 侧建议同步加断言。

**来源**: agents/句芒/logs/2026-09-07-课件入库审核.md · 本条目 2026-09-07 句芒课件入库审核班发现并修复

**追记 2026-10-26（同根第二次复发 · 句芒课件入库审核班 · 档1 当场修）**: 2026-10-25 批次 industry_signals 6 行（id 1904-1909）viewpoint_owner 再次全 NULL，而 10-15~10-22 连续 6 批次惯例全为「小鲍老师」——九儿现场 INSERT 再漏该列，与 09-07 同款。句芒档1 当场修：`UPDATE industry_signals SET viewpoint_owner='小鲍老师' WHERE date='2026-10-25' AND viewpoint_owner IS NULL`（rowcount=6；修前 6 NULL / 修后 0 NULL）；备份 `recap.db.bak_20261026_prefix句芒`（md5 1ad0db7c9dc471b885465924f6ad85b5=修前真库）；/tmp 副本往返（副本 integrity ok → 修 → cp 放回 → 真库再验 integrity ok、8 表行数与修前一致只增不减）。证据四件套见 `agents/句芒/logs/2026-10-26-课件入库审核.md`「修复记录」。**同款二犯 → 已按跨班联动协议挂单请哥哥批九儿改 ingest**（落库断言加「industry_signals.viewpoint_owner 非空」自检·见 brain/TODO.md）。状态 ✅ 已验收（2026-10-26 班次待办验收 · 未参与实施的审核 subagent 落签 · 证据：recap.db 只读实读 2026-10-25 六行（id 1904-1909）viewpoint_owner 非 NULL 6/6 全「小鲍老师」· 修前备份 recap.db.bak_20261026_prefix句芒 同批六行全 NULL · md5 1ad0db7c9dc471b885465924f6ad85b5 与日志一致 · 近周惯例 10-20/21/22 亦全「小鲍老师」）。

## [ERR-20260911-001] stock_tracking 结果回写列 0/3986——信号收益闭环断裂 7 周未修（07-28 审计 P0-3 同根确认）

**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权「认可已实施面」· 证据：tools/signal_winrate_backtest.py 实读——unresolved/无行情标的收益列照常回写（docstring L21「按持有窗到期即写、不论 resolve 与否」）、池胜率分母仍只收 resolve_status='resolved'（L155/170/177）· recap.db 只读实读 stock_tracking excess_1d 非空 2045 行（总行 5216 · max(signal_date)=2026-10-21）· gen_daily_report.py L865-875 胜率引用改滚动窗口〔own 池 resolved·剔 gap1×price_driven·COUNT/AVG/MAX(signal_date) 动态口径·注释挂本条 ID〕· 条目内 ②分簇③retrospective 标注未实装（描述保留不删 · 不属本批已实施面））

**现象**: `stock_tracking` 3986 行中 `excess_1d/3d/5d/10d/hit_3d` 五列 **0 行非空**（2026-09-11 只读探针实跑）；`resolve_status` 3986/3986 已填（2708 resolved / 1278 unresolved）——兑现状态机在跑，但「结果 vs 基准」的收益测量列全空。

**根因**: 回写工具存在、不在任何调度链（2026-07-28 全金融审查 P0-3 已立条挂账，两月未动）；信号池 3089→3986 行持续增长，欠账同步扩大。

**影响面**: 体系「记预测」密度高、「记结果」几乎为零——日报所引胜率（如一段确认 3d 84.5%）仍为 2026-07-06 静态快照，不随新数据滚动；「信号灵不灵」无法用库内数据回答。同族：predictor_accuracy 停更、board_snapshots 关键列空洞、龙鱼评分无收益闭环——**应升格通用教训候选**「预测/结果记账必须成对入调度」。

**正确做法**: ① 回写脚本入日链（信号 t+3/t+10 后自动补 excess 列——行情在 market_data.db，可离线补算存量 3986 行一步到位）；② 信号胜率引用改「滚动窗口+样本数+日期」动态口径，废除静态快照。

**来源**: 2026-09-11 全金融审计（recap.db 只读探针实跑 · 07-28 审计报告对照）
**追记（2026-09-11 晚间 · VV 交叉复核补充 · CC 接受）**: 「正确做法」①修正——回写**按持有窗到期**计算（信号日起 t+3/5/10 到点即写，**不论 resolve 与否**），不只统计已 resolved 信号，否则会漏掉失败、未兑现和无法成交的样本（完成偏误）；②补充分簇——同一事件跨公司/跨窗口要分簇，3986 行不能当 3986 个独立样本；③回补旧结果标 retrospective/diagnostic，只有从现在起冻结的才有资格逐步形成前瞻证据。

## [ERR-20260911-002] IPO 事件表无新行被算成「0 募资=平静」——覆盖判断缺位，双消费端同根（2026-09-11 VV 独立审计发现 · CC 实读产物确认）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-11 Doctor 批「三项全开工」· CC 实施双端修复 · 实施者不自签 ✅ · 2026-09-14 复盘：ipo_coverage 覆盖 20260817-20260915 complete=1 ✓ · ✅ 已落签）

**实施留痕（2026-09-11 晚间）**: ① `build_risk_daily.py` 分子·新股虹吸段——新增 `_ipo_covered = _ipo_data_max >= cutoff`（窗口起点）判定；未覆盖 → raise10/ratio/temperature 全 None，detail/summary 显「◌不可判 · 事件表覆盖不足：数据截止 X 早于窗口起点 Y——『无新股』与『采集未覆盖』无法区分」（走既有 None 渲染路径，复合卡 `_ipo_r is not None` 判定自动降级）；② `gen_daily_report.py` F4——`ipo["covered"] = latest >= _cut` + 渲染段新增覆盖不足分支（◌不可判·数据至 latest）；③ 负向分支验证（内联复刻判定式：07-22 截止→不可判 / 09-10→正常 / 无记录→不可判）✓ + py_compile 双端 ✓。**待验**：09-12 班自然运行后回读风险日报卡片与烛照 F4 文案；✅ 归 Doctor/VV 独立验收。

**现象**: ipo_daily 最新事件日 20260722（7 周无新行）；09-11 风险快照仍显示「近 10 日募资 0 · 温度 0 · 平静」、复合风险文字「今日无募资（剂量 0=历史最安全态之一）」；09-10 烛照日报 F4 同款「平静 · 近 10 日新股 0 只 · 募资 0 亿」。CC 实读风险日报 HTML：卡片虽有「ipo数据至20260722」小字注记，但温度/触发语义未降级。

**根因**: 读取层窗口内无行时 `COALESCE(SUM(...),0)`（gen_daily_report.py F4 段 / build_risk_daily.py 复合卡）——「事件表无新行」被等同于「确认无事件」；而事件表无行既可能是无事件也可能是采集未覆盖。Market-Data `_health.json` overall=ok 未含 IPO 覆盖检查。

**影响面**: 两个日报把「不可判」呈现为「安全」；F4/复合风险卡的温度与文字都受影响。

**正确做法**: 事件记录与「本次查询成功覆盖到哪一天」分开维护——有成功覆盖且无事件才是 0，无覆盖则为 unknown；仅把依赖 IPO 的风险卡标不可判，其他独立指标继续判断；验证 unknown 能穿透复合卡/F4/总览文字而非只留在小字。IPO 覆盖可直接补入现有健康摘要。

**来源**: 2026-09-11 VV 独立审计 1.3 节 · CC 实读风险日报 HTML（ipo 卡「平静·0.0000·ipo数据至20260722」）与 gen_daily_report.py F4 段

**追记（2026-09-11 深夜 · VV 两轮验收后修复 · 状态 🔄 已修待验·第三轮）**: 覆盖证明机制重做——① `fetch_ipo.py` 新增 `ipo_coverage` 表（scan_start/scan_end/complete/funds_missing/fetched_at·零事件也落行·区间绑定事件版本）+ 金额缺失计数（None/不可转换计入 funds_missing 而非静默 0.0）；② 双端 covered 改读覆盖证明（区间必须完整包含目标窗口 [cutoff,today]），`MAX(event_date)` 仅展示；③ **修复 CC 自己引入的 IndexError**（risk_daily `q()` 返回行列表·单行覆盖时 `_ipo_cov[1]` 越界 → 先取行再解包）；④ 金额缺失 → value=None + trig=unknown（TRIG_NAME 新增「◌不可判」）+ 烛照 st4=pending（不能 quiet）；⑤ risk_daily 窗口加上界 `<= bj_today`（未来事件不混入）。**判定式复验**：完整覆盖有/零事件=可评 · 部分/无覆盖=不可判 · 金额缺失=下限不可评 · 未来事件不混入 · 单行解包不炸——五态全过 + py_compile 双端 ✓。**边界**：当前库无 ipo_coverage 表 → 双端 fail-closed 显示不可判（预期）；覆盖行落库需采集班下一轮实跑。
**追记（2026-09-12 · VV 第三轮复验后修复 · 状态 🔄 已修待验·第四轮）**: 判断合同补全——① **事件版本绑定**：覆盖行加 `events_hash`（[scan_start,scan_end] 内事件行状态哈希），消费端按 `fetched_at` 最新行取证明并重算比对——不匹配=证明过期 → 不可判（新事件不得借旧证明；VV case19 反例已复刻通过）；② **NaN/Infinity 治理**：fetch 聚合前 `math.isfinite` 校验，非有限值计缺失不入合计；③ **行级缺失**：ipo_daily 加 `funds_missing` 列（当日缺失条数），消费端按窗口求和——旧行无标记/funds NULL → 缺失数未知 → 不可评（fail-closed）；④ **真零可评**：完整覆盖+空窗口 → funds_win=0 合法 quiet；⑤ **首屏三态**：有 pending 时「已知项未触发·部分不可评」，两项均 quiet 才称平静；⑥ **窗口/分母一致**：risk_daily 窗口改 `> cutoff`（不含 D-10）且 amt 分母加 `trade_date<=bj_today` 截止（未来成交额不稀释 ratio）；⑦ 缺 ipo_date 坏行 → complete=0。**判定式复验**：版本绑定失效/窄区间不可判/NaN/Inf/真零/旧行未知/坏行——七态全过 + py_compile 3 文件 ✓。**边界**：真实 API 完整性未核；旧 996 行无 funds_missing 标记 → 回填前窗口含旧事件行将显示不可评（fail-closed 预期）。

**2026-09-12 VV 现役源码隔离复验（同根补充，金额完整性尚有缺口；待 Doctor 批修）**：以本次 `fetch_ipo.py` 快照执行完整 fetch+ensure_table，接口替换为合成行，数据库仅为内存 SQLite。有限值/None/不可转换三正负控符合当前合同；NaN 落为 SQL NULL、Infinity 落为 inf，两例却仍 `funds_missing=0`。`complete=1` 表示接口覆盖，本轮不把这个字段本身定为错误；缺口是金额有效性被误报完整。转换后及汇总后均应检查 `math.isfinite`（防累加溢出），异常计缺失并向消费端保留 unknown/已知下限。未调用真实接口、未查询生产库，不能据此认定现库已有非有限金额。证据：`/Users/lunarabbit/Documents/AI4ME/Financial-Audit-outputs/harness-rollout/五项目注册与自检_20260912/business-replays.json` ipo_nonfinite；独立 Seatbelt 重放输出一致。代码、生产表及消费者均未修改，修复状态不得据机制复验升级为已修。


**追记（2026-09-12 深夜 · VV 第四轮复验后修复 · 状态 🔄 已修待验·第五轮）**: 读数与显示合同收口——① **真零可评**：缺失/金额 NULL 计数改用 `COUNT(CASE…)`（空集返回 0，SUM 返回 NULL 曾致真零误拒）；② **覆盖下界差一天**：窗口 `(D-10,D]` 首个包含日=`D-9`，覆盖判断/查询/提示统一从 `win_start` 派生（恰好覆盖 `[09-02,09-11]` 不再被误拒）；③ **单事务快照读**：risk_daily 改单连接 `BEGIN` 显式只读事务（金额/覆盖/hash/质量/分母同一版本——VV 竞态反例 10亿→400亿不再混读）；烛照 md 连接 IPO 段同款 BEGIN/COMMIT+ROLLBACK；④ **候选先验后选**：coverage 候选遍历（区间含窗口+complete+hash 一致才可用），未来无关扫描不再遮住有效覆盖；⑤ **首屏三态统一**：状态仅从 F4/F5 派生（pending/na 均属未知），徽标（blabel/emoji）与正文共用同一状态「部分不可评」，F3 等信息层缺失只在明细；⑥ **旧 schema 迁移**：ensure_table 改 PRAGMA 检查补列（events_hash/funds_missing），旧行无法认证保持未验证、不做破坏性迁移。**判定式复验**：空窗口聚合=0（真零可评）/win_start 边界/候选选择三反例全过 + py_compile 4 文件 ✓。

**追记（2026-09-12 深夜 · VV 第五轮复验后修复 · 状态 🔄 已修待验·第六轮）**: ① 候选覆盖 SQL 双端改**窗口过滤下推**（`WHERE scan_start<=? AND scan_end>=? AND complete=1 AND events_hash IS NOT NULL`），无关未来扫描不再靠 LIMIT 5 侥幸；② 最老版 schema（scan_end 主键）迁移改 **rename 留档 + 重建新表**（旧行无法认证保留在 `ipo_coverage_legacy_*`），不再只警告。判定式复验（最老表迁移实跑）+ py_compile 双端 ✓。

**追记（2026-09-13 · VV 复核撤回 1.5 挂班方案 · 状态 🔄 已修待验·第七轮）**: CC 提出的「refresh-risk-daily 班生成前续采」方案被 VV 三点证伪后撤回——① **分段续采恢复不了可评**：消费合同要求单条覆盖完整包含十日窗，续采窄条 `[09-13,09-13]` scan_start 晚于窗口起点、旧条 scan_end 落后北京日，两条皆不满足（判定式复验复现）；② **结束日未绑北京日**：fetch_ipo 默认 --to 取主机 PT 日，落后消费者一天；③ **整库放回丢他人写入**：/tmp 副本覆写回 live 会覆盖同库其他写入方的新行（VV 小库实测 integrity ok 但行丢失）——错峰只是概率非机制。**转向（VV 定案）**：停用班内 1.5（SKILL 回滚）；采集改 **Mac 原生滚动窗口 `[D-29, D]`**（北京日 D 显式 --to），直写 ipo_daily/ipo_coverage 两表不做整库放回（SQLite 行级锁并发安全）；失败保持不可判、日报照常。落地件：`scripts/fetch_ipo_rolling.sh`（已建·bash -n ✓·判定式复验三案全过）。执行面（launchd 挂载/手动惯例）归 Doctor 裁。

**追记（2026-09-13 · VV 复核常驻模板两处调整 · 状态 🔄 已修待验·第八轮）**: ① **改时间**：15:00 PT = 北京次日 06:00（夏令时）/07:00（冬令时），到 09:08 PT 日报班时证明仍落后一天——改为**每日 09:00 PT（覆盖周末）**，仅 8 分钟提前量（VV 标残余风险：休眠/网络/后台权限需一次实际作业验收）；② **固定解释器**：`/bin/bash → python3` 依赖环境 PATH，系统 python3 缺 tushare——改为 **`fetch_ipo_rolling.py`**（`#!/usr/bin/env python3.13`·zoneinfo 算北京日·import 同目录 fetch_ipo），launchd ProgramArguments 用 python3.13 绝对路径+脚本路径；③ 窗口写法勘误认领：十日窗应为 **(09-03, 09-13]**（D-10 起），09-04 无事件故当期数值未受影响。旧 `fetch_ipo_rolling.sh` 由 Doctor 终端删除（本轮临时产物）。

**追记（2026-09-13 · launchd 运行时切换完成 · 状态 🔄 已修待验·第九轮）**: VV 差异复验四例（北京午夜前后/冬令时/采集异常）通过后，Doctor 部署 VV 无占位符 plist（python3.13 框架绝对路径 `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13`·每日 09:00 PT·HOME/PATH 显式）并 kickstart 试跑——`launchctl list` LastExitStatus=0 · 日志「IPO 滚动采集 [20260815,20260913]·写入 14 申购日 18 只 207 亿」· 同日幂等实核：覆盖行 REPLACE 同键、events_hash 不变（9fe74bae…）、窗口 23.832 亿/4 家未变、消费判定可评 ✓ · 旧 `fetch_ipo_rolling.sh` 已删（先切后清·VV 顺序）。**残余边界（照录 VV）**：后台权限与真实作业长期行为、正式产物更新（明晨 09:08 PT 班后回读）仍未核。

## [NOTE-20260914-001] launchd 有装机无源——com.zhuzhao.ipo-rolling plist 源未落 ops/（2026-09-14 周巡检发现 · CC 实核确认）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-14 CC 修复：plist 归位 + README 三班登记 · 实施者不自签 ✅ · 09-14 复盘：plist SHA 双端一致 ✓ · ✅ 已落签）

**现象**: 2026-09-14 周巡检 🔴「com.zhuzhao.ipo-rolling ⚠ 有装机无源——在跑但项目里没有可维护的源文件」（装机 mtime 2026-09-12 23:40 · 已加载 · last exit 0）。

**根因**: 09-12/13 IPO 常驻上线时，无占位符 plist 由 VV 在复验证据目录（AI4ME/Financial-Audit-outputs/…/python_entry_diff/）生成、Doctor 直接部署到 ~/Library/LaunchAgents——**装机与源分离**：源唯一副本留在审计输出位而非项目维护位 ops/，README_launchd.md 亦未登记第三班（仍写「两个 job」）。

**影响面**: 重装/误删无法从仓内恢复；plist 改动无法走仓内 review 与 git 审计；文档与实装不一致；巡检每周报 🔴 直到修复。

**修复（2026-09-14 CC）**: ① plist 副本归位 `ops/com.zhuzhao.ipo-rolling.plist`（与证据目录 SHA 双端一致 0303ae4e…）；② README_launchd.md 登记第三班（标题/三班表/落地状态/安装段/历史段五处）；③ 本条目留痕。git commit 走 Doctor 终端。

**验收判据**: 下周日 20:00 周班重跑后，`_scheduler_snapshot.md` 面③ 不再报「有装机无源」。

**⚠ 应升格通用教训**：装机与源分离＝发布链洞同族——DVA NOTE-20260820-001/002/003（换 runtime 丢 fuxi 侧文件三连）后第 4 例跨项目出现；升格由通用教训维护侧裁。

**来源**: 2026-09-14 周巡检快照（Doctor 终端实跑）· CC 实核：ops/ 无 plist + VV 证据目录有源 + .git/index 明文核 fetch_ipo_rolling.py 已跟踪

**追记（2026-10-14 · 同族第 5 例 · 反向形态：改了装机没回写源 · 状态 ✅ 已验收（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：_scheduler_snapshot.json 实读 launchd.consistency=[] · generated_at 2026-10-19T22:31:42-07:00 · triggered_by=scheduled））**: 2026-10-13 快照 `launchd.consistency` 报三件「❌ 源↔装机不一致（改了源没重装，等同死树分叉）」——ipo-rolling（src `895820739ea7` vs installed `d09f033c0547`）· marketdata（`eea31d1f14ae` vs `b9be31baf158`）· usclose（`7060853ca2ed` vs `18ba1d6a766f`）；装机侧 mtime 均 2026-10-10 09:53。**实核根因（方向反了）**：brain 日志 `2026-10-10-零字节专项与pyc根治.md` 实读——2026-10-10 pyc 根治给 launchd 四班（eal.postevent-native + zhuzhao 三件）+ audit-harness 的**装机 plist** 加 `PYTHONDONTWRITEBYTECODE` 键并重载（「验证逐行 1」），**只改装机位、未回写源件** → 源侧三件 EnvironmentVariables 仅 HOME/PATH（CC 逐件实读确认无该键）→ 分叉 4 天无人察觉，10-13 快照才报。快照判词「改了源没重装」预设方向、按「sha 不等」不分向出词——本案实为**改了装机没回写源**。**同批连带**：eal.postevent-native 装机 `7d8603c47959` ≠ 源 `235e84d02585` 同根分叉，但快照 `sources` 段未登记 eal（覆盖盲区，未报）；audit-harness 装机同批被改（源在 Codex 树，VV 域，未处置）。
**处置（CC 出清单 · 装机执行归 Doctor 终端）**: 源侧回写 env 键（保注释）→ plutil -lint → cp 源→装机 → 双端 SHA 对拍 → bootout/bootstrap 重载；验收判据＝下份快照（周班 10-18 或 Doctor 终端 `--triggered-by scheduled`）面③ consistency 空。
**执行（2026-10-14 00:1x PT · Doctor 终端 · 三件闭环）**: 段 0 diff 逐件确认差异＝+`PYTHONDONTWRITEBYTECODE`＋PlistBuddy 剥注释/键序重排（**无其他实质键**，schedule/脚本路径/PATH/stdio 全同）→ 源回写三件（备份 `_bak/*.bak_20261014_pre_pycenv` 在盘）→ plutil -lint 三件 OK → cp 双端对拍一致 ×3 → bootout/bootstrap 重载（state=not running · RunAtLoad=false 待自然排期）→ git commit `1458cff`（3 files · 6 insertions；备份件 .gitignore 命中不入仓）。**eal 第 4 件未处置**（diff 已确认同根，处置由 Doctor 定）。**状态 ✅ 已验收（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权）**——验收判据（下份快照面③ consistency 空）已达成：_scheduler_snapshot.json（generated_at 2026-10-19T22:31:42-07:00 · triggered_by=scheduled）launchd.consistency=[] 实读在盘；按分轨由未参与实施的 subagent 核快照实据代签。
**执行②（2026-10-14 00:1x PT · Doctor 终端 · eal 第 4 件一并闭环）**: 源回写（备份 `宏观研究体系/_bak/com.eal.postevent-native.plist.bak_20261014_pre_pycenv`）→ lint OK → cp 对拍一致 → bootout/bootstrap（(never exited) 正常）→ git commit `cace380`（1 file · 2 insertions）。**四件至此全部收口，状态 ✅ 已验收（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权）**——唯一验收判据（下份快照面③ `launchd.consistency` 空）已由 2026-10-19 scheduled 快照实读达成（launchd.consistency=[]），由未参与实施的 subagent 核快照实据按分轨代签。
**预防门禁（建议，未擅改代码）**: ① 任何「直改 ~/Library/LaunchAgents 装机位」的动作，同批必须回写对应项目源件并双端 sha 对拍（git 只兜源侧、兜不住装机位）；② scheduler_snapshot.py consistency 判词改方向中立（报「sha 不等」不预设「改了源没重装」）＋ `sources` 段补登记 eal；③ 应升格通用教训维持并加码（同族第 5 例）。
**来源**: 2026-10-13 快照实读 · 10-10 pyc 根治场日志实读 · 三件源 plist 全文实读 · 全树 plist SHA 对撞（装机侧 5 sha 零命中副本）

## [NOTE-20260914-002] 日报「渊图信号源停更」横幅话术与判据错配——指向 KG 链路、实为信号层低频（2026-09-14 Doctor 报「渊图最近有更新」· CC 实核）

**状态**: ✅ 已验收（Doctor 2026-09-14 落签「批准收取」 · CC 代记 · 2026-09-14 Doctor 裁「话术分诊+阈值分级」· CC 实施+当日重推：yuantu_client.kg_health_meta + sync 落 yuantu_kg_health 表 + gen 分诊横幅 · 正负向测试全绿 · live recap.db 已带新表（备份 recap.db.bak_20260914_predaily）· zhuzhao-jiuyin-daily 已重推、Gateway 回读黄横幅命中 · 实施者不自签 ✅ · ✅ 2026-09-14 Doctor 落签「批准收取」 · CC 代记 · 目验归 Doctor）

**现象**: 2026-09-14 日报 GAP 栏横幅「⚠ 渊图信号源已停更 5 天（最新信号日 2026-09-09）——…请核渊图采集链路（KG _health 戳）」；Doctor 报「渊图最近是有更新的」——报警与事实矛盾。

**根因（三层实核）**:
1. **判据层**：`gen_daily_report.py` L2607 判据＝`yt_stale_days > 3`（yuantu_buy_signals MAX(date) 距今天数）→ 挂红色冷冻横幅。信号表 MAX(date)=09-09 属实（recap.db 实读）。
2. **话术层（错配·缺陷）**：横幅文案硬编码「请核渊图采集链路（KG _health 戳）」——但 KG 采集链路**健康**：`_health.json` overall=ok（09-12 戳）、canonical 09-13 已大更新（6259/6893 · +676/+673）。**「信号层没新货」被话术说成「KG 链路断」**，把 Doctor 引向错误排查方向。
3. **信号层（低频真相）**：信号＝KG 节点 `_meta.market_signal`（yuantu_client.get_signals）。104 个信号节点**全部 tagged_at=2026-05-17**（一次 LLM 批标），此后无新信号节点；信号 date 前进靠老信号节点**追加新 data_sources**（场次驱动）。09-13 大入图 95 篇＝存量 P1 事实核实，节点不带 market_signal、也不给老信号补源；09-13 有 2 个信号节点 updated_at 变化＝promote 门 48 同名并入手术的副作用（非新信号）。故信号日期停在 09-09 是「信号层 5 天无新标注」，不是采集断。

**影响面**: 日报第三栏与 P0·GAP 卡确有冷冻警示需求（信号 5 天未动属实），但话术误导排查；且 >3 天阈值对「事件驱动低频信号」过紧——05-17 后从未有新信号节点，补源节奏本就以周计。

**建议修法**（待 Doctor 裁）: ① 话术分诊——横幅先对 KG _health/图谱更新日，健康则说「信号层 N 天无新标注（KG 图谱健康·最新图 X）」、不健康才说「核采集链路」；② 阈值分级——>3 天黄提示（低频非断链）、>7 天红冷冻警示；③（可选）信号打标机制本身 05-17 起无新标，是否需重开事件打标归 Doctor/VV 另裁。

**来源**: 2026-09-14 Doctor 报 · CC 实核（recap.db 只读 · KG canonical 实读 · yuantu_client signals CLI 实跑 · gen_daily_report.py L2607 实读）

---

## [ERR-20260915-001] dim4_trade_plan.plan_window 日期括注笔误——「周四（9-18）」应为「周四（9-17）」（2026-09-18 是周五）

**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：recap.db 只读实读——date=2026-09-15 行 plan_window 现为「明日（9-16）至周四（9-17）变盘窗口…」· 全表「周四（9-17）」命中 1 ·「周四（9-18）」零残留（全表「9-18」字面 2 处均非本笔误形态：09-06 行「9-18富时A50指数调整生效日」、09-17 行「明日（9-18）」——9-17 的明日即 9-18，无误））

**优先级**: 🟢 低（单行文本括注错一天；数值列/结构化列不受影响）

**触发场景**: 六项审查「数据合理性」——dim4_trade_plan date=2026-09-15 行与课件原文（pdftotext 抽 260915四维度训练营-总结_完整版.pdf）逐条对账时发现 plan_window 写「明日（9-16）至周四（9-18）变盘窗口」，而 2026-09-18 是**周五**（python calendar 验证：09-15=周二/09-16=周三/09-17=周四/09-18=周五）。

**硬证据/最小复现**: 同表 prediction 字段写「僵持状态可能在周四（9-17）结束」——同一行内 plan_window 与 prediction 括注自相矛盾（9-18 vs 9-17）；课件原文「这种僵持状态可能在周四结束」「重点关注周三至周四的市场表现」；`python3 -c "import datetime; print(datetime.date(2026,9,17).strftime('%A'))"` → Thursday。

**根因**: 九儿 ingest 时手工做「星期→日期」括注换算，未用程序验证（周四落成周五日期）。同日 prediction 字段换算正确，说明非系统性、系单点笔误。

**影响面**: dim4_trade_plan.plan_window 文本进入下游四维度复盘/报告引用时，「变盘窗口」终点日期被读成周五 9-18、错一天；不影响 position_pct 数值列与 stance/conf 结构化列。

**修复/建议修法**（2026-09-15 句芒已执行）: 档1 当场修——`UPDATE dim4_trade_plan SET plan_window = REPLACE(plan_window, '周四（9-18）', '周四（9-17）') WHERE date='2026-09-15' AND plan_window LIKE '%周四（9-18）%'`（影响 1 行）；备份 `recap.db.bak_20260915_prefix句芒`（md5 44f21afb7a3d50271cd940992c0ceee2）；/tmp 副本往返、副本 integrity=ok、34 表只增不减全一致、放回后真库 integrity=ok、复验「周四（9-17）」在库且「周四（9-18）」零残留。证据四件套见 `agents/句芒/logs/2026-09-15-课件入库审核.md`「修复记录」。

**预防门禁**: ① 建议九儿 ingest 侧所有「星期→日期」括注用 python `datetime.date` 推导（或省略日期括注只留星期）；② 审查班「数据合理性」保留对 plan_window/prediction 内日期括注的逐条对账。若同款再犯，追记本条、不新增。

**来源**: 2026-09-15 句芒课件入库审核班 · 课件原文 pdftotext 实抽 · recap.db 实读

## [ERR-20260916-001] 情绪周期引擎「报错撤回」触发器致冬跳夏+取消冬后变更（Doctor 报修 · 当日修复）

**状态**: ✅ 已修复（Doctor 2026-09-17 落签 · CC 代记——修复已实施+负向测试 4/4 · DB 已 apply〔2026-09-16 深夜场·406 交易日 0 反向跳变·13 处残余 v1 遗留非交易日噪声定性保留〕）

**优先级**: 🟡 中（消费端可见：复盘日报季节序列出现反向跳变与历史改写）

**触发场景**: Doctor 2026-09-16 晚场报「复盘日报情绪周期存在冬跳夏、且把冬取消的后变更现象」。

**硬证据/最小复现**: `tools/emotion_engine_v2.py` 单向状态机含两个「报错撤回」触发器——① `S in (秋,冬) and s > summer_peak` → 把段内已落标日全部改写为夏；② `S in (春,夏) and s < winter_trough` → 段改写为冬。实跑 dry-run：406 日历史「修正 9 次」；DB `emotion_cycle` 现序列 20 处反向跳变（秋→夏 ×9、夏→冬→夏 往返 ×2、冬→秋 ×2、春→秋/秋→春 ×2 等）；被取消的冬段 3 处（20250325-0403 9 日、20260309-0323 11 日〔含 20260323 极寒日——极寒日被标成夏〕、20260910-0916 7 日〔最近段·Doctor 所见〕）。季节分布失真：夏 180 天（修复后 124）。

**根因**: 撤回触发器是**后向**状态迁移（夏←秋/冬、冬←春/夏），违反 Doctor 2026-06-10 立的单向模式「春夏秋冬单向前进」；且整段改写使历史标签依赖未来数据（非因果），每次 --apply 全史重算都可能翻改过去。

**修复（2026-09-16 已实施）**: 移除两处撤回触发器（及 summer_peak/winter_trough/trans_idx/corrections 配套变量）——状态机严格单向；每日期 label 仅依赖当日及之前数据（因果稳定）。`corrected` 字段保留恒 False 兼容。持久化负向测试 `tools/test_emotion_oneway.py` 4 组全过：A 无反向跳变（406 日 0 处）· B corrected 恒 False · C 因果稳定（6 日截断重算逐日一致）· D 极寒必在冬。修复后：周期 14→19 · 夏 180→124 · 冬 89→126 · 极寒 6→7 天 · DB 需变更 70 日（含 20260910-16 夏→冬）。

**影响面**: `emotion_cycle` 表 70 日 season 与现库不一致，apply 后复盘日报季节序列回归单向；下游 dim3 情绪序列/四维度复盘读 emotion_season 的消费端随 apply 自然修正。

**建议修法**: 已修（如上）。apply 已于 2026-09-16 深夜场完成（406 交易日 0 反向跳变·13 处残余 v1 遗留非交易日噪声定性保留·日报已重建+update_artifact 已推）——✅ 已落签（Doctor 2026-09-17 · CC 代记）。

**预防门禁**: 状态机任何新触发器只允许前向迁移或当日判定；「撤回/改写历史」类机制必须先过「不反向跳跃+无后变更」负向测试（test_emotion_oneway.py 常驻回归）。差异样本积累走人工标注层（docs/情绪周期_人工标注.tsv），引擎不做回溯裁决。

**来源**: 2026-09-16 Doctor 报修 · CC 实读引擎源码+DB 实读+dry-run 复现

## [ERR-20260921-001] dim3.volume_trillion 老区段(2025-10~2026-03) 101 行错值/无出处值——59 行与课件原文对不上、42 行无任何课件依据

**状态**: ✅ 已修复（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · Doctor 2026-10-23 问答板授权 · 证据：recap.db 只读实读——dim3_sentiment_tech.volume_trillion MAX=3.69 · MIN=1.33 · 全表 >5 行数 0（9.0/8.0/7.0 假数已清）· 老区段样例对拍 2026-01-13=3.69 / 2025-10-26=1.99 / 2025-10-29=2.29 / 2026-03-08=2.21 与课件原文逐项一致 · NULL=117（42 行清 NULL + 近期既有 NULL 行））

**优先级**: 🔴 高（假数进库·数据真实性铁律级；dim3.volume_trillion 系复盘引用消费列）

**触发场景**: 2026-09-21 审核班六项审查第 2 项「数据合理性」全表量级 sanity——`dim3_sentiment_tech.volume_trillion` 最大值 9.0 超常识区间（A股两市成交额 9 万亿不可能）；追查发现老区段整数 3.0~9.0 成片分布，而近期（2026-05+）全部 1.6~3.6 正常。

**硬证据/最小复现**: pdftotext 逐日抽 Raw-Recap 课件原文比对——59 行与课件原文矛盾（如 2025-10-26 库 9.0 vs 课件「上周五大盘成交额达 1.99 万亿」、2025-10-29 库 9.0 vs 课件「成交额达 2.29 万亿」、2026-01-13 库 9.0 vs 课件「全天成交额达 3.69 万亿」、2026-03-08 库 1.0 vs 课件「当日成交金额 2.21 万亿」）；42 行（含 19 个 Raw-Recap 无该日课件文件的日期、23 个课件未提及成交额的日期）无任何课件依据。同区段 consecutive_boards / limit_up / limit_down 数值正常、dim2 老区段正常、近期行抽验可回原文（05-14「约3.3万亿」✓ / 09-14「1.64万亿」✓）——病仅此一列、仅老区段。全项目代码 grep 确认消费方仅 `recap_cli.py` 展示与复盘引用，无脚本计算消费该列。

**根因**: 老区段系早期回填批次数据，来源不明（非现 ingest 工具链——dedup_kejian 固化于 2026-06-24；现九儿工具含「课件明说才落、绝不倒灌」纪律，2026-05+ 行全部可溯源）。疑似早期回填混入非课件口径数。九儿现行 ingest 无同款问题——**不挂单**。

**影响面**: ① 59 行假数（9.0/8.0/7.0 万亿等）进库，复盘引用会引用假成交额；② 42 行无出处值同样污染。P2 语料层、展示级消费，但违反数据真实性铁律（假数进库）。

**修复/建议修法**（2026-09-21 句芒已执行 · 档1）: 59 行按课件原文修正（如 9.0→1.99/3.69）、42 行清 NULL（宁缺勿假）；17 行经原文核验保留（其中 11 个无课件文件日期经相邻课件「上周五/昨日」引文核验一致）。备份 `recap.db.bak_20260921_prefix句芒`（修前 md5 6ce37851…，与 09-19 修后真库一致，佐证周末零写入）；/tmp 副本往返（G-X33）：副本 UPDATE 59+42 → integrity ok → 35 表行数全一致 → 逐行复核 101 行全对 → cp→原子 mv 放回 → 真库复验 integrity ok、md5 与副本一致、残留 journal 无。证据四件套 + 修前/修后逐行值见 `agents/句芒/logs/2026-09-21-课件入库审核.md`「修复记录」。未触碰 gap 跟踪列与 10:00 zhuzhao 班域。

**预防门禁**: ① 审查班 dim3 检查从「近 N 日」扩到「全表 volume_trillion 量级 sanity（0~5 万亿）+ 抽查回原文」（纳入复发扫描）；② 日后重建老区段数据一律走课件原文逐日抽取、不得复用旧值；③ 早期回填批次若还有其他列同款病，发现即按本条追记。

**来源**: 2026-09-21 句芒课件入库审核班 · pdftotext 实抽 Raw-Recap 逐日原文 · recap.db 实读

## [ERR-20260922-001] Mac 原生路径 DNS 解析间歇失效——两个国内域同时 `Errno 8`，同刻境外域正常（2026-09-22 /resume 场实读）

**状态**: ⚠️ 已知风险（**根因未实锤 · 会复发** · 2026-12-04 起行情班自动取证＋有限重试已实装待生产实证；标题里「同刻境外域正常」经 2026-12-04 取证**证伪**，见末条追记）
**等待**: DNS 守卫首次生产运行回读（行情班 plist 只排周一至周五 02:30 PST，12-05、12-06 周末无班，首班为 2026-12-07 02:30；看 `logs/mac_marketdata_20261207.log` 正常路径不出现「DNS 守卫」字样、退出码与状态戳照旧），以及下次复发时 `logs/dns_forensics_*.log` 的自动取证（复查 2026-12-08）

**现象**: 09-22 02:30 的 `com.zhuzhao.marketdata` 班三项 ❌（`stock_daily` / `market_amount` / `guarantee_ratio`）；09-21 09:00 的 IPO 班栈底报错——两处**同一域名** `api.waditu.com`：`Failed to resolve 'api.waditu.com' ([Errno 8] nodename nor servname provided, or not known)`；东财 `datacenter-web.eastmoney.com` 同批失败。

**关键判据（区分「解析层故障」与「某域被墙」）**: `Errno 8` = 解析器返回「名字不存在」。**同一次运行里** `intl_index`(yfinance/Yahoo) 与 `kr_stocks` **成功** ⇒ **不是整体网络故障，而是按域名选择性的解析失败**；且两个受害域**都是国内托管**（`api.waditu.com` CNAME → `cn-beijing.alb.aliyuncsslb.com`；东财 → `queniukt.com`）。间歇性：09-21 09:00 败 / 09-21 14:00 成 / 09-22 02:30 败。

**根因**: **未定**。候选＝本机代理/DNS 层对部分域名的分流解析间歇失效（本环境有已知的 `198.18.x.x` fake-IP 映射痕迹）。**推断，未核。**

**影响面**: ① 行情链 `stock_daily`/`market_amount` 当日零落（被沙箱班兜住）；② `margin_daily`/`margin_guarantee_ratio` **自 09-16 起连缺 4 个交易日**——该腿以 WARNING 降级、不阻断退出码，故长期静默；③ IPO 班滚动采集失败。

**修复/建议修法**: 无根治（根因未定）。每次复现时按 `dig +short <域名>` 与 `scutil --dns` 取证。

**预防门禁**: 取数步的「零新增」必须能被退出码看见（见 `ops/mac_daily_marketdata.py` 的 `STALE_POLICY`）；`margin` 腿的 WARNING 级降级需与「真失败」区分。

**来源**: 2026-09-22 /resume 场 · `logs/mac_marketdata_20260922.log` · `/tmp/ipo_rolling.err` · Doctor 终端 `dig` 实跑

**追记 2026-11-07（审计追记）**: 10-06/10-28/10-29 第 4～6 次复发（`logs/mac_marketdata_2026{1006,1028,1029}.log` Errno 8 各 52/54/54 行，`ops/.last_run_status` FAIL 10-28/10-29）；11-04～11-06 OK（三日 log Errno 8 均 0 行）；Doctor 裁维持 ⚠。
**追记 2026-11-09（复发）**: 按本条计数第 7 次复发。`logs/mac_marketdata_20261109.log` Errno 8 共 54 行，stock_daily、ks50_index 等步骤 ❌，末行横幅 `完成但有 ❌`，`ops/.last_run_status` 末行 `FAIL 2026-11-09 02:47:53`。同一日志里 `trade_cal 落表失败` 只是 ⚠，时钟落后 3 天未超阈值 3，收尾仍打印「✅ 各表均达到」，属 ERR-20261026-001 预防门禁所说的共模假绿，未修。`~/.zshrc` 自 2026-11-08 起导出 FlClash 代理变量，launchd 环境没有，与本次失败是否相关未核。来源：`/update market data` 路由审核实读。
**追记 2026-12-04（根因取证 ＋ 自动取证与有限重试实装 · GAI 错题本专场）**:
- **实测①（订正本条前提）**: 行情班 95 份日志（`logs/mac_marketdata_2026{0722…1204}.log`）里含 `Errno 8` 的共 **9 天**——09-03、09-04、09-07、09-22、10-06、10-26、10-28、10-29、11-09（本条此前计数从 09-21 IPO 班起算，漏了 09-03/04/07 三天）。这 9 次里 `intl_index`（Yahoo）**全部**「缺 9/9、写 0 行」、`kr_stocks` 全部 2/2 失败，报的同样是 `Errno 8`。⇒ **「同刻境外域正常」不成立**：这两步解析失败后仍 exit 0 打 ✅，当初是把 ✅ 读成了成功。实际形态是**该时刻本机解析整体不可用**，不是按域选择性失败。「国内域分流规则」这条候选因此失去依据。（09-21 09:00 IPO 班那次的日志 `/tmp/ipo_rolling.err` 已不在，未能复核。）
- **实测②（时间规律）**: 9 次里 8 次**起跑迟到或耗时异常**——起跑 02:30:41～02:40:21（正常为 02:30:00～06），整班耗时 688～5276 秒（正常 24～200 秒），单步出现 3560 秒这类远超任何超时设置的停顿；仅 09-22 一次准点起跑、24 秒跑完。反向看：83 次准点且短的运行里只有 1 次（09-22）见 `Errno 8`；11 次迟到或超长的运行里 8 次见 `Errno 8`（另 3 次 08-24、11-27、11-30 正常）。同日 3～4 小时后手工补跑（09-07 06:42、09-22 03:51、11-09 06:52）均成功。
- **实测③（11-09 之后）**: 11-10 至 12-04 共 19 个运行日 `Errno 8` 均为 0 行，**未再复发**。其间 11-18 的 FAIL 是 tushare `HTTP Error 502`，10-08 的 FAIL 是 `margin_daily` 应到未到，都不属本条。补数班 `logs/mac_usclose_20261024.log`（01:41 起跑）另有一次同款 `Errno 8`。
- **实测④（本机现状 · 只读）**: `pmset -g custom`：电池供电 `sleep 1`、接电 `sleep 0`，两者 `powernap 1`；`ifconfig` 有 `utun6 inet 198.18.0.1`（代理软件的虚拟网卡在挂）；`~/.zshrc` 自 11-08 起导出 FlClash 的 `127.0.0.1:7890`；仓内 launchd plist 的环境变量只有 HOME/PATH/PYTHONDONTWRITEBYTECODE，无代理变量。
- **推断（未实锤）**: 起跑迟到 ＋ 单步长时间停顿是「排期那刻机器在睡眠、被唤醒后补跑、运行中又反复睡下」的特征；刚唤醒时网络或虚拟网卡上的解析器尚未就绪，于是所有域一起 `Errno 8`。与代理软件虚拟网卡在睡眠唤醒后的恢复时序是否有关，未能区分。09-22 那次准点失败不符合这个模式，说明至少还有一种别的触发。
- **未核**: ① 失败当刻的 `scutil --dns` 与解析器指向——历史上没留；② 那 9 天 02:30 前后的睡眠唤醒事件——`pmset -g log` 窗口现只回溯到 11-30；③ 现时对受害域的解析结果、`networksetup` 的 DNS 与代理设置——会话沙箱里一切域名都 `Errno 8`、`scutil --dns` 与 `networksetup` 被拒，需在 Doctor 终端跑；④ 代理软件 TUN 与 DNS 劫持的具体配置。
- **改动（缓解，不是根治）**: 新增 `ops/dns_guard.py`，行情班 9 个联网取数步改经 `run_net()`。开跑前探该步依赖域名的解析：失败即落取证到 `logs/dns_forensics_YYYYMMDD.log`，再按 10/20/40/80/150 秒退避重探（全班共用，最多 5 次、等待合计 300 秒；守卫全班总开销另有 600 秒上限、逐动作先查，硬上界 620 秒），恢复即开跑并留痕，用尽照原路径开跑。**不重跑步骤、不改成败、不改退出码与 `STALE_POLICY` 判定**；守卫模块缺失或出错时整班不带守卫照常跑。说明见 `ops/README_launchd.md` 末节，测试 `tests/test_dns_guard.py`（20 条）。未接守卫：`exchange_info`/`cn_liquidity`/`fred_ust`、补数班、IPO 班。
- **下次复发会自动留下**: 当刻本地与 UTC 时间；3 个受害域（`api.tushare.pro`、`api.waditu.com`、`datacenter-web.eastmoney.com`）与 2 个境外对照域的解析结果及「全部失败 / 按域选择性失败」小结；`scutil --dns` 摘要、`scutil --nwi`、`scutil --proxy`；网卡；代理类进程及已运行时长；最近 12 条电源事件；电源来源；以及重试几次后是否恢复。凭这份取证即可判定上面的推断成立与否。
- **`margin` 腿现状（只核实，未改）**: `scripts/fetch_margin.py` L77-78 仍把拉取异常记 WARNING 后跳过、exit 0（降级级别未变）。但「长期静默缺数」已不成立：`margin_daily` 在 `STALE_POLICY` 里是计入退出码的 D1 档，12-04 起又加了近 40 个开市日的中间缺日自检；今日班日志 `margin_daily 20261203`、无中间缺日。降级级别要不要改属行为变化，留 Doctor 裁。
- **独立复验**: 三轮，均由未参与实施的审核者实跑实读，三轮结论都是 PASS_WITH_LIMITS。第一轮报出「最坏额外耗时约 835 秒而非 300 秒」「守卫模块载入不受保护」，已修；第二轮报出「600 秒不是硬上界、对应测试撞不到上限」，已改为逐动作判定并补能撞到上限的测试；第三轮确认 620 秒上界在 16 万组假时钟搜索下无反例（量到最大 610 秒）、备份版与现版 856 组对拍退出码/状态戳/调用序列不一致数为 0、三套测试全过，另报一条取证小结文案错误（已修并补测试，此项修后未再复验）。遗留限制：两处近似等价变异测试抓不到；上界按进程清醒时间计；真机上解析正常路径与真实 5 秒超时路径只经打桩验证，**尚无一次生产运行实证**。
- **给 Doctor 的建议**: 证据目前指向「睡眠唤醒后解析未就绪」而非代理分流规则，所以不建议现在动分流规则。可选的根治方向（都是系统层设置，归 Doctor）：让机器在 02:30 前后保持清醒并接电，或用 `pmset repeat wake` 在 02:25 定时唤醒。等下一份 `dns_forensics` 出来再定更稳。
- 来源：2026-12-04 GAI 错题本专场 · 95 份行情班日志逐份统计 · `ops/.last_run_status` · `pmset`/`ifconfig`/`scutil` 只读实跑。

## [NOTE-20260922-001] 判「排期那刻机器在不在」必须读 pmset 事件史——`kern.boottime` 会掩盖真漏跑（2026-09-22 实撞）

**状态**: ✅ 已实装（面③ `machine_state_at()` + 纯函数 `classify_machine_state()`，见 `brain/.tools/scheduler_snapshot.py`）

**问题**: launchd 排期落空时要先分清「机器当时没开（非故障）」与「机器在运行却没跑（真故障）」。**`kern.boottime` 做不到**——它只给**最近一次**开机：若 exp 之后重启过，「最近一次开机晚于 exp」既可能是「exp 时本没开」，也可能是「exp 处在一个已被重启终结的会话里」，二者不可区分。**据此降级会掩盖真漏跑**（二轮复验给过可复现负例）。

**做法**: 读 `pmset -g log` 的 `Start`/`Sleep`/`Wake` 事件，取「exp 之前最后一个事件」定当时状态——`Start`/`Wake` → 在运行；`Sleep` → 在睡眠；exp 前无事件而其後首个是 `Start` → 未开机；取不到 → `unknown`（不猜）。

**实撞样本（09-21 02:30）**: `kern.boottime` = 09-21 06:50:09；pmset 该日 00:00–06:50 **零条目、无 Sleep/Wake 对** ⇒ **机器整夜关机**，排期时它根本没开——**不是 launchd 故障**。（三天缺口由此收敛：09-17/18 = TCC 已治本、09-21 = 正常作息。）

**残余盲区（如实标注）**: pmset 日志有滚动窗口，窗口外取不到 → `unknown`（按漏跑判红，可能有噪音）；「睡眠」与「关机」在窗口外不可分。

**来源**: 2026-09-22 /resume 场 · Doctor 终端 `sysctl -n kern.boottime` + `pmset -g log -g` 实读

## [NOTE-20260922-002] `ops/.last_run_status` 只留最后一行 ⇒ 同日重跑即抹掉失败记录（同一盲区第三次咬人）

**状态**: ✅ 已修复（✅ 2026-10-23 修复批验收 · 未参与实施的审核 subagent 落签 · Doctor 问答板批 · 证据：ops/mac_daily_marketdata.py write_status 改追加式+30 天滚动+封顶 500 行〔L94-123·末行仍为「此刻最新一次是成是败」既有消费口径不变·不换文件名防打断既有消费方〕· /tmp 副本探针 6/6 全绿（首次 FAIL 单行 / 同日补跑 FAIL 保留且末行=OK / 超窗旧行剔除 / 窗内行不受影响 / 写失败只打日志不抛）· py_compile rc=0 · test_marketdata_staleness.py 重跑全过（真库 mtime/size 逐位未变））

**问题**: 该文件是 `open(STATUS,"w")` 覆盖写。任何一次**手工补跑**都会把当天的 `FAIL` 抹成 `OK`——2026-09-22 03:51 的手工补跑正是如此。

**已三次咬人（同一形态）**: ① 09-18 判「marketdata 连停两天」时只能看到 `OK 09-16`，看不到 09-17/18 各自的退出码；② 09-22 查 launchd 时 `.last_run_status` 已是当天新值，看不出周一那次成败；③ 09-22 补跑后 02:30 的 `FAIL` 记录消失（脚本自管日志里还在）。

**判据/做法**: 需要某日的真实结果时，**以 `logs/mac_marketdata_YYYYMMDD.log` 的收尾行为准**；`.last_run_status` 只适合回答「此刻最新一次是成是败」。

**来源**: 2026-09-22 /resume 场 · `ops/mac_daily_marketdata.py` STATUS 写入段实读 · 三次实例

**追记 2026-10-26（生产实证 · 班次待办场）**: 追加式修复首次在真事故中兑现——`.last_run_status` 保住「OK 2026-10-23 02:33:23 → FAIL 2026-10-26 03:35:41」两行（旧覆盖式下这次 FAIL 无痕）；同日该 FAIL 引导出 ERR-20261026-001（trade_cal 时钟停更环）并成为其硬证据②。

**追记 2026-11-01（第三次复发确证 · GAI 未尽检查场）**: ERR-20261026-001 根因经实读 `logs/mac_marketdata_20261026.log` 确证——10-26 晨班 tushare `api.waditu.com` DNS `Errno 8` 全断（trade_cal 3/3 失败 + stock_daily/ks50/fund_daily 全批失败），即本族**第三次复发**（09-22 → 10-26）；10-27 起自愈。班脚本 `end_date` 取「今天」的口径缺陷假设被证伪（`ops/ingest_stock_daily.py` L128 实读）。DNS 层根治与「自检第二判据」一并挂本族预防门禁线待裁。

## [ERR-20260923-001] 九儿核实课件数字跨日错比——260923 课件的「今日 1.77 万亿」错拿去和 9/22 的 2.14 万亿比，误判「课件错误」并错误撤下已入库数值

**状态**: ✅ 已闭环（Doctor 2026-09-23 语「应该固化完成了」 · 句芒未参与实施·实读核验代记——live ingest SKILL 已含「日期指涉核对」护栏段、与建议修法①②③逐条对应；brain live 镜像为派生只读副本、待 Doctor 终端 rsync 刷新，命令已随本班 git 块贴出；可回退·Doctor 一句话可改）

**触发/硬证据**: 2026-09-23 课件入库班后，Doctor 令「联网核实 260923 课件连板句矛盾」→ 九儿核实 9/22 数据（2.14 万亿放量、6 板）后，把 260923 课件的「今日成交 1.77 万亿、较前一日缩量 17%」与 9/22 对比 → 判「课件数字错误」，撤下 dim3 2026-09-23 行 volume_trillion=1.77（修前 (1.77)→(None)）。Doctor 追问后重新核实 9/23 真实盘面：两市约 1.76 万亿（三市 1.78 万亿）、较 9/22 缩量约 3705 亿≈17%、涨停 51、跌停 14、最高板 4 板——**与课件完全吻合**（2.14×0.83≈1.77 恰为缩 17% 值）。修后回滚：volume_trillion=1.77、consecutive_boards=4。

**根因（三层叠加）**: ① 框架先入：核实搜索上下文全是 9/22 数据，遂把 260923 课件也锚定在 9/22（用「美股 7 点」时区猜测支撑「同日两版」假设），文件名前缀 260923 这一默认证据被复杂假设覆盖；② 证实性偏差：带着「再揪几个课件错误」的倾向取数，「1.77≠2.14」被顺势读成课件错误而非日期错位；③ 奥卡姆剃刀用反：自算的 2.14×0.83≈1.77 精确吻合本是最强反证（乱写不会恰撞缩量 17% 的乘法关系），却被读成「AI 把明日预测写成今日事实」。诱因（非根因）：哥哥 09-22 漏放课件、09-23 补放，两份连续日期文件同班 ingest，内容重叠（新华传媒/PCB 跨日连热）助长「同日」错觉。

**影响面**: dim3/dim2/recap_daily/dim4 的 2026-09-23 行短暂写入「课件数字不符」的错误注记约 1 小时，期间若被消费会读到错误定性；数值列 volume_trillion 一度被撤。当日已全部回滚修复，真库 integrity ok、行数不变校验 8 表 OK。

**建议修法/预防门禁**: ① 核实课件数字前先钉死「课件说的哪一天」（kejian_date + 内容『今日/明日/前一日』指涉）再取对日数据；② 同班 ingest 多份课件时逐份先核对日期指涉再提炼；③ 发现精确吻合先读成简单真相（奥卡姆剃刀），不先构造复杂解释。①②已落本班日志「流程护栏」段；是否将护栏固化进 ingest SKILL 待 Doctor 裁（prompt 改动走 Doctor 终端）。

**来源**: agents/烛阴/logs/2026-09-23-课件入库.md（追加复核段 v2 + 根因补充 + 流程护栏）· 本会话 Doctor 三问纠错 · 联网核实源见日志
**追记 2026-09-23（同日）**: 护栏固化已实施——Doctor 授权「直接改」，九儿经 update_scheduled_task 把「日期指涉核对」条写入 ingest SKILL 真身（三道入库闸门之前），回读消费端验证通过。本条目「建议修法/预防门禁」第③句「待 Doctor 裁」状态完结。

**追记 2026-10-12（句芒课件入库审核班·晚间·同根新形态·档1 已修待验）**: 日期指涉核对纪律再次失效——九儿 10-12 晚间班对 261012 课件「上周两个交易日也能感受到沪深300和上证50偏强」做 trade_cal 核对时，只数了周末（10/10、10/11 休市），漏了周内交易日 10/8，得出「上周（10/5-11）仅 10/9 一个交易日」的错结论，反向误判「课件表述不准」，并作为注记写进 dim1_external_pricing 2026-10-12 行 key_signals。硬证据：Market-Data trade_cal 实读 20261008=1、20261009=1（10/5-7 国庆休市、10/10-11 周末）→ 上周确为两个交易日、课件表述正确；stock_daily 20261008 有 5557 行佐证当日开市。与 09-23 原案不同（那是「跨日错比」，这是「区间核对漏日」），但同属日期指涉核对纪律的失效形态。句芒档1 当场修：dim1 注记 UPDATE 为「确为两个交易日（10/8、10/9）·课件表述与交易日历一致」；独立复验（未参与实施的 subagent）发现同批入库的 **recap_daily.market_summary 2026-10-12 行还存同款错注记的措辞变体**（「经trade_cal核对上周仅10/9一个交易日、系课件AI撰写措辞不准、不构成交易日证据」）——同错两处落点，句芒随即档1 追修该处（修前/修后/SQL/exit 0 见 `agents/句芒/logs/2026-10-12-课件入库审核.md` 晚间段）。预防门禁建议补充：区间交易日计数须用 trade_cal 全区间（周内逐日）遍历，禁只查周末两天；九儿日志同款错注记未改（历史记录照留）。状态 🔄 已修待验（实施者不自标 ✅）。

**追记 2026-10-30（句芒课件入库审核班·同根新形态·错日断言·本轮数据无损零修库）**: 日期指涉核对纪律第三次失效——九儿 10-30 班日志「日期指涉核对」段把 10-26 标为「周日」并打 ✓（逐字：「10-26=周日（上海方案出台日）✓」）。硬证据：2026-10-30=周五（今日）→ 10-26=周一；Market-Data trade_cal 实读 20261026 is_open=1（交易日）；Python isoweekday(2026-10-26)=1（周一）；课件 PDF 原文仅「上海 10 月 26 日出台卫星互联网方案」、无任何工作日字样——「周日」系九儿自行核对得出的错日，非课件说法。与 09-23（跨日错比）、10-12（区间漏日）同属日期指涉核对纪律失效，本形态=「星期断言凭印象未实查」。影响面：本次零——库内今日 7 表 14 行引用 10-26 处（上海方案）均未带工作日标注（句芒全表扫「周日/周一」零命中），错日未入库存；九儿日志按 10-12 先例历史照留不改。预防门禁建议：日期指涉核对中「星期几」断言必须实查（Python isoweekday 或 trade_cal），禁心算/凭印象；建议并入九儿 ingest SKILL 日期指涉护栏段（已挂单 TODO·prompt 改动走 Doctor 终端）。状态 🔄 待修复（纪律层·护栏未落；本轮数据无损、句芒零修库）。

## [ERR-20260925-001] 补数编排器对「最新日部分缺票」只报一次、永不重试——单票瞬时故障造成当日永久空洞（next_iso 自愈不覆盖 max 日）

**状态**: ✅ 已修复（✅ 2026-10-23 修复批验收 · 未参与实施的审核 subagent 落签 · Doctor 问答板批 · 证据：ops/mac_us_close_backfill.py anchor_from() 改锚「最新完整日」〔修法①·L167-198·票数≥EXPECT_ANCHOR_N 的最新 trade_date 次日——缺票日次班自动重试；无完整日回退 MAX 当日有界重拉；表空回看 7 天兜底·注释挂本条 ID 与 Doctor 2026-10-23 批〕· /tmp 副本探针 5/5 全绿（最新日缺票→锚回缺口日 / 最新完整日→次日正常推进 / 无完整日→回退 MAX 当日 / 表空→7 天兜底 / 缺票日在完整日之后→重试缺口）· py_compile rc=0）

**触发/硬证据**: 2026-09-24 launchd 补数班（14:02 起）NVDA 取数 yahoo SSL 握手超时、两源皆无 → 当日 us_anchor_daily 18/19，状态 FAIL。Doctor 按 SKILL 指引 kickstart 重跑（22:48）：水位 MAX=20260924 → 起点=2026-09-25，日志「待拉 [2026-09-25→2026-09-24]」空区间，0 行写入——编排器根本没重试 9-24。随后 01:23 手动补 9-24 又撞 Yahoo 全线 403（IP 级临时封）。库内实核：NVDA 本人最新行停在 20260923。

**根因**: `mac_us_close_backfill.py` 的 `next_iso()` 锚定 `MAX(trade_date)+1`，只对「整日没写」自愈（盘中守卫丢末根场景）；「当日部分票失败」时 max 已推进，缺票日落在起点之后，`verify()` 只查最新日票数、只在那一次标 ❌，此后无任何代码路径重试或再报警该日。

**影响面**: 任一交易日任一票瞬时失败（SSL 超时/单票限流）→ us_anchor_daily 当日永久缺一行；状态文件只第一次标 FAIL，此后各班全绿，缺口静默；下游按日线消费该票会看到断档（本例 NVDA 9-23→9-25）。SKILL 指引的 kickstart 补数对这类缺票实际无效。

**判别信号**: 补数班日志「✅ 完成，写入 N 行」且 N<EXPECT；或某票 MAX(trade_date) 落后锚票一日以上而日志无对应 ❌。

**建议修法（三选一，待 Doctor 裁）**: ① 起点改锚「最新完整日」`MAX(date WHERE count=EXPECT_ANCHOR_N)`——缺票日次班自动重试；② `verify()` 发现缺票时班内即时重试缺票 ticker（设重试次数/间隔上限）；③ 缺票清单落盘（如 ops/.pending_patch），下一班消费。改 `mac_us_close_backfill.py` 与补数看门狗 SKILL 验收段同步。

**预防门禁**: 根治后须过一次负向测试（人为制造单票失败 → 次日自动补上）；未根治前，看门狗班继续人工兜底（本轮已用 stockanalysis 应急通道手动补单方案，见会话）。

**来源**: 2026-09-24/25 us-close-backfill 班实跑（库只读实核 + `mac_us_close_backfill.py` next_iso/verify 段实读）+ Doctor 终端 kickstart 三份日志互证
**追记 2026-09-25**: 本例数据洞已闭环——Yahoo 封禁解除后 Doctor 终端重跑 `fetch_us_anchor.py --from 2026-09-24 --to 2026-09-24`，19/19 全 yahoo 来源，NVDA close_adj=224.58、pct=-0.4124 与三源交叉验证一致（看门狗只读复核）。**设计洞仍在**：next_iso 对「最新日缺票」不自愈的根因未修，修法三选一待 Doctor 裁。
**追记 2026-09-26（句芒课件审核班·复发扫描）**: Yahoo 封禁第三次复发——09-25 14:29 usclose 班 yfinance 全线 HTTP 403（9/9 缺），写 0 行、标缺保留旧行，us_anchor_daily/intl_index 美股腿停在 20260924，**20260925 全日 0 行**。本轮系「整日缺失」（非「部分缺票」）——next_iso 自愈覆盖此场景，周六无班（排期 1-5）、周一班预期回补 0925。两处盲区存照：① 班日志收尾「全部完成 · 无 ❌」而实际写 0 行——退出码不反映零新增（与 ERR-20260922-001 预防门禁同族）；② `.last_run_status` 只留 marketdata 班 02:30 行、usclose 班成败无痕（NOTE-20260922-002 盲区再现）。编排器重试根因修复仍待 Doctor 裁（三选一）。

## [ERR-20261008-001] 日报「级别读数」小节连续多班降级——adjustment_grade.py 锚定的 `AI4ME/回调级别判别/index_research.db` 自 AI4ME 迁移后去向不明

**状态**: ✅ 已修复（跨项目·剑酒青丘线基础设施）（✅ 2026-10-23 错题本消化 · 未参与实施的审核 subagent 落签 · 证据：adjustment_grade.py L43-44 RES 与 gen_daily_report.py L2436-37 B6 universe 均改锚 剑酒青丘/回调级别判别/（2026-10-21 Doctor 裁迁出 AI4ME 记于 docstring L8）· index_research.db 在盘 index_daily 12136 行 max=20261022 · 10-22 成品报渲染 L3(慢磨型)、「级别读数不可用」占位 0（10-21 报为 1））

**触发/硬证据**: 2026-10-08 烛照日报班 gen_daily_report 实跑：`[grade_section] 级别读数降级(两分支均败)`——`--update` 与 `--json` 两分支均报 `sqlite3.OperationalError: unable to open database file`（IDX=`AI4ME/回调级别判别/index_research.db`）。实读挂载树：`AI4ME/` 下无 `回调级别判别/` 目录；迁移后新址 `AI4ME/剑酒青丘-outputs/回调级别判别/` 存在但 `outputs/`、`scripts/` 皆空、无 db；`AI4ME/_migrated_in_from_claude_AI4ME_2026-09-07/` 仅剩空壳 `us_intraday_20260729/`。AI4ME（限深4）与剑酒青丘项目树（限深4）均搜不到 index_research.db。成品报回读：archived/烛照九阴日报_20260930.html 与当日烛照九阴日报_20261008.html 的「回调级别」出现次数均为 0——降级已连续多班（10-05/06/07 日志同根记载）。

**根因**: 2026-09-07 AI4ME 大迁移把 `AI4ME/回调级别判别/`（729 固定池 episode 库 + index_research.db，冻结 2026-07-18）移走/遗落，`adjustment_grade.py`（剑酒青丘 infrastructure）RES 仍锚旧路径且无自愈；迁移残留目录为空壳。

**影响面**: 烛照日报「回调级别读数」小节连续多班灰字占位「级别读数不可用」；不阻断日报其余部分（设计内降级）。

**建议修法**: 剑酒青丘线/Doctor 核实 index_research.db 实际去向（Mac 本机 AI4ME 或归档区），任选其一：① 恢复 `AI4ME/回调级别判别/`（含 db）至脚本锚定路径；② 改 `adjustment_grade.py` 的 RES 指向新址（改剑酒青丘资产须经其线确认）。**应升格通用教训候选**：跨项目脚本锚定对方输出目录时，迁移须带「消费方路径回归」清单（路径漂移断链多次咬人）。

**预防门禁**: 日报生成日志出现「级别读数降级」即核 `AI4ME/回调级别判别/index_research.db` 存在性；`_health.json` 不覆盖此节（属剑酒青丘资产），以日志 grep 为哨。

**来源**: 本班 2026-10-08 实跑（gen_daily_report 输出 + 挂载树实读 + 两期成品报 grep 回读）+ agents/烛阴/logs/2026-10-07-行情拉取与日报.md（同根记载·待哥哥核实数据去向）

**追记 2026-10-09（烛照日报晨班·同根复发）**: 10-09 班 gen_daily_report 同报 `级别读数降级(两分支均败)`；实读复核：`AI4ME/回调级别判别/` 仍不存在、新址 `AI4ME/剑酒青丘-outputs/回调级别判别/`（10-04 创建）`outputs/`+`scripts/` 仍为空、`index_research.db` 在 Documents 限深 5 内仍无踪影。修法二选一继续待剑酒青丘线/哥哥核实数据去向（本班未动任何修复动作）。

**追记 2026-10-12（烛照日报班·同根复发·第 6+ 班）**: 10-12 班 gen_daily_report 同报 `级别读数降级(两分支均败)`（--update/--json 均 `unable to open database file`）；实读复核：旧路径 `AI4ME/回调级别判别/` 仍不存在、新址 `AI4ME/剑酒青丘-outputs/回调级别判别/` 仍仅 `outputs/`+`scripts/` 两目录（空）。修法二选一继续待剑酒青丘线/哥哥核实（本班未动任何修复动作）。

## [ERR-20261008-002] closure_engine 留痕「固定名覆盖 + NULL→首评不计数」双缺陷——同日二次触发吞掉晨班审计文件

**状态**: ✅ 已修复（✅ 2026-10-23 修复批验收 · 未参与实施的审核 subagent 落签 · Doctor 问答板批 · 证据：tools/closure_engine.py 留痕函数实读——① 首评单列 firsts〔L462·NULL→首评附 id/状态 L478-483·计入变更总数 L499·留痕独立小节 L507-510〕；② 按次命名 `兑现变更_{YYYYMMDD}_{HHMM}.md`〔L487-490·同分钟碰撞降 HHMMSS·仍撞加序号 _k·同日永不覆盖 L491-498〕· py_compile rc=0）

**触发/硬证据**: 2026-10-08 同日二次触发（app 白天未开，晨班 10:04-20:37 跑完、晚班 21:56 再触发）晚班重跑 `closure_engine --apply`：① 引擎留痕写 `docs/兑现变更_20261008.md`（固定名 `兑现变更_{今日}.md`），**同名覆盖**晨班 20:31 留痕（7 条 gap_status 变更明细，714B→被写成「变更 0 条」）；② 引擎自报「gap_status 变更 0 条」，但库内实际发生 8 条 NULL→首评写入（3 open / 5 no_anchor，id 1817-1824）——diff 只计旧值非空的行。晨班 7 条明细已由本班按 db 三快照机械 diff 重建还原（见 `兑现变更_20261008.md` 重建说明与 `兑现变更_20261008_晚班.md`）。

**根因**: ① 留痕文件名固定 `{今日}.md` 且写模式为覆盖——同日二次触发属常态（排班迟到/补跑/手动重触发都会撞）；② 引擎变更 diff 排除 NULL 起点（首评），而首评恰是当日新入库信号的主变更形态（课件 review 班入库 → 当日 closure 首评）。

**影响面**: 审计证据丢失（本班已重建，但依赖三快照齐备才可重建——若引擎 .bak 与 predaily 锚缺失则不可恢复）；当日新信号首评在留痕中不可见 → 事后抽查盲区。回滚语义漂移：晨班锚点晚于执行时会连带撤销后续段（本班已在重建文件中加提示）。

**建议修法**: ① 留痕文件按次命名（如 `兑现变更_{今日}_r{run}` 或 HHMM 后缀），同日内永不覆盖；② 引擎 diff 把 NULL→首评单列「首评 N 条」（附 id/状态），计入变更总数。两处均在 closure_engine.py 留痕函数内改，改动面小。

**预防门禁**: 同日二次触发跑 closure 前先 `ls docs/兑现变更_{今日}*.md` 存在性判断；跑后 grep 留痕「变更 N 条」与库内 `gap_status` 实际变化数对表（首评算入）。今日起晚班留痕改用手动命名（`兑现变更_{今日}_晚班.md`）规避覆盖。

**来源**: 本班 2026-10-08 二次触发实跑（引擎输出 + db 三快照 diff：predaily 锚 20:30 / 引擎 .bak 22:05 / 放回后 22:05）

## [ERR-20261008-003] gen_daily_report 在 /tmp 副本根缺「龙鱼-标的分析库 / 宏观-大宗商品」软链时六维分静默回退图谱口径

**状态**: ✅ 已闭（2026-11-05 · 未参与实施的审核者独立核验 PASS_WITH_LIMITS）← 原：🔄 已修待验（2026-11-05 缺件告警实施·SKILL 六件套未做）

**触发/硬证据**: 2026-10-08 晚班二次触发重出日报：按 SKILL 步骤 2 四件套（market_data.db 快照 / tushare-cache / 行业研究 / .env）搭 /tmp 副本根跑 `gen_daily_report`，产出报「受益标的」注解从晨班的「六维61.5」等静默退化为「图谱:…」（六维 0 处）。根因定位：`fundamentals_lookup.py` 六维分读 `DATABASE_ROOT/龙鱼-标的分析库/records/` + `DATABASE_ROOT/宏观-大宗商品/business_breakdown.db`，两者均不在四件套内 → /tmp 根下缺失 → fl 查不到 → 无任何告警回退图谱口径。补齐两条软链重跑即恢复（六维 18 处）。晨班 20:31 报六维正常（其副本根带了这两条），证明非源数据问题、纯副本根缺件。

**根因**: SKILL 步骤 2「副本根四件套」只覆盖写库链路（market_data/recap/tushare-cache/行业研究/.env），未覆盖 `gen_daily_report` 的只读第三方依赖（龙鱼-标的分析库、宏观-大宗商品）；生成器缺件时回退无告警（静默降级）。

**影响面**: 任何按四件套搭根重出日报的班次（尤其二次触发/补报），「受益标的」注解会静默丢失白泽六维分、退化为图谱口径——内容仍真实（图谱口径同样有据），但口径不一致且无提示，读者难察觉。

**建议修法**: 二选一：① SKILL 步骤 2 四件套扩为六件套（+ `龙鱼-标的分析库` + `宏观-大宗商品` 软链），成本低、通用；② gen_daily_report 缺件时告警一行（不静默回退）。推荐 ①，② 可并行。

**预防门禁**: 重出日报后 grep 成品报「六维」计数——为 0 即触发本条排查；与晨班/上一版报 grep 对拍「六维」处数一致方算同口径。

**来源**: 本班 2026-10-08 二次触发实跑（22:07 降级版 vs 22:09 修复版 grep 对拍 + fundamentals_lookup.py 源码实读）
**修复记录（2026-11-05 · GAI 错题本积压场 · Doctor 批「日报六维缺件告警」· 已修待验）**: 取建议修法 ②——`tools/fundamentals_lookup.py` 加 `_warn_missing_once()`：首次 `lookup` 时若 `龙鱼-标的分析库/records` 或 `宏观-大宗商品/business_breakdown.db` 缺，向 stderr 打一行 `[fundamentals_lookup] ⚠ 缺件：…`（每进程一次，不改返回值/退出码）。备份 `_bak/fundamentals_lookup.py.bak_2026-11-05_misswarn`。测试 `tests/test_fundamentals_missing_warn.py` 2/2（缺件恰一行 · 齐件零告警）连同 `test_retired_filter_null` 共 4/4 OK；旧版跑新测 FAIL；真库查询零误报。修法 ①（SKILL 四件套→六件套）**订正（同日审核者2实读）**：镜像 SKILL L44 已是「副本根六件套（2026-11-01 ERR-20261008-003 修法）」，本记录初稿称「未做」有误；云端正文未核；「stderr 见缺件即补链」门禁尚未写进 SKILL。预防门禁可加一条：日报班 stderr 出现 `[fundamentals_lookup] ⚠ 缺件` 即补软链重跑。✅ 待未参与实施的审核者落签。
**✅ 落签（2026-11-05 · 未参与实施的审核者 · 独立核验后自主落签）**: PASS_WITH_LIMITS——① diff 对 `_bak/fundamentals_lookup.py.bak_2026-11-05_misswarn` 仅新增 `_MISSING_WARNED`+`_warn_missing_once()` 与 `lookup()` 内一行调用，返回值/退出码零改；② `python3 -m unittest tests.test_fundamentals_missing_warn` 2/2 OK（连同 test_retired_filter_null 4/4）；备份置入临时深层副本根跑同测 → 缺件用例 FAIL（0≠1）、齐件用例 ok；③ 真库 `lookup('300502.SZ')` 命中六维 83.5、stderr 零告警；④ `gen_daily_report --output /tmp --no-archive --no-deploy` 齐件 rc=0、stderr 空、「六维」48 处；缺两库的临时 DATABASE_ROOT rc=0、stderr 恰一行 `[fundamentals_lookup] ⚠ 缺件`、六维 0 处（降级已可见）；⑤ stderr 消费面：fundamentals_lookup 仅被 gen_daily_report import，烛照班 SKILL 镜像仅 L11 `ls … 2>/dev/null` 涉 stderr，全仓无解析 gen_daily_report stderr 的调用方 → 新告警不破坏下游。限：原状态「SKILL 六件套未做」与盘面不符——镜像 `references/scheduled-live-mirror/live/zhuzhao-market-fetch-daily-report/SKILL.md` L44 已是「副本根六件套（…2026-11-01 ERR-20261008-003 修法）」含 ⑤⑥ 软链（云端正文未核）；预防门禁「stderr 见 ⚠ 缺件即补链重跑」尚未写进 SKILL。

## [ERR-20261016-001] cn_index_daily 两种日期格式混写（000688.SH 带横杠 vs 000300.SH 无横杠）→ 按格式过滤静默漏读科创50

**状态**: ✅ 已修复（2026-11-01 Doctor Q9 重裁『统一横杠』· 000300 存量 683 行已归一+写入方加 _norm_date · 与 10-13 裁定方向一致 · 未参与实施的审核者代签）

**触发/硬证据**: 2026-10-16 07:2x PT A股收盘回填任务实读 `market_data.db`——`SELECT * FROM cn_index_daily WHERE trade_date='20261016'` 只返回 000300.SH 一行、科创50 10-16 行「消失」；按 `idx_code='000688.SH'` 查则存在。逐行实读：000688.SH 行 `trade_date='2026-10-16'`（带横杠）、000300.SH 行 `'20261016'`（无横杠）；同库其余五表（daily_market / stock_daily / intl_index_daily / theme_etf_daily / market_amount_daily）实测全部无横杠。写库历史：000688 系 2026-10-13 起由 `剑酒青丘/infrastructure/取数工具/fetch_ks50_index.py` 写入（L113 `r["trade_date"] = norm(r["trade_date"])` 把 Tushare 原生 `20261016` 归一成带横杠再入库），000300 由既有班按原生格式直写。

**根因**: 两个写入方日期格式约定不一致；后接入的 KS50 写入方擅自格式归一，与表既有约定（紧凑）及全库其余表背离。

**影响面**: 任何按紧凑格式过滤 `cn_index_daily` 的查询静默漏掉全部科创50行（本次实际踩到：回填时一度误判「科创50 10-16 未落库」）；按带横杠过滤则反向漏掉 000300。V1 日更信号器与后续消费者若按不同格式取数，同一表得出不同数据集。

**建议修法**（候选 · 归 Doctor 裁）：① 统一紧凑格式——`fetch_ks50_index.py` 去掉 norm（或改紧凑输出）、既有 000688 四行（10-13~10-16）就地迁移为紧凑；② 或统一带横杠——000300 写入方与全库其余表跟随（改动面大、不建议）；③ 迁移前先核 `cn_index_daily` 既有消费端（V1 日更链等）按哪种格式查询，避免统一后消费端读空。

**预防门禁**: 新接入行情库任何表的写入方，首跑前对拍该表既有行的日期格式（及全库同名列格式）；跨格式查询一律先归一（「日期格式比较先归一」通用教训同族）。

**来源**: 2026-10-16 A股收盘回填场实读（复盘文件 §六 回填任务 · DB 查询输出与会话留痕）

**修复注记（2026-11-01 · 未参与实施的审核者落签 · Q9 统一横杠复验）**：① market_data.db 只读实读——cn_index_daily 全表 881 行按 idx_code×length(trade_date) 仅两组、全为长度 10 横杠（000300.SH 683 行 · 000688.SH 198 行 · 长度 8 行数 0 · integrity ok · 无 journal/wal）；② 备份 `market_data.db.bak_20261101_datefmt` 在场；③ 写入方 `scripts/fetch_index_daily.py` 实读含 `_norm_date`（L91-98：紧凑 8 位→横杠归一 · 非法格式 raise ValueError 拒写 · 注释挂本条目 ID 与 2026-11-01 裁）+ py_compile 通过；④ 消费端 `剑酒青丘/仓位管理策略/tools/v1_daily_signal.py` `_norm` 防御在场（L67-69 · 容忍历史紧凑）+ py_compile 通过。

## [ERR-20261017-001] 五因计温 × 科创50 审计未过闸 + A6/B6 源件不可审计 + CNH 腿错报区

**状态**: 📌 常驻（依据：Doctor 2026-10-17 裁「不退役·记注收口」·生产零改动，`config/risk_factors.json` calibration_note 已追记「lift 仅限创业板·禁外推科创50」；审计报告所列 CNH 腿/A6·B6 在位性核查为待裁观察项、非本条待修；复核 2027-02-03）

**触发/硬证据**: 2026-10-17 Doctor 令审计（窗口 2026-02-28~10-16 · 标的 000688.SH 科创50 · 预注册 + 生产原码重放）——154 日 14 触发日（全 F5 贡献·F4 全程休眠）冰点率 21.4% vs 基准 17.5% · lift 1.22 · Fisher p=0.459 · **置换 p=0.447（N=1000·seed 42）**；样本内 lift 0.52（方向反）· 样本外 3 日 lift 3.80（n=3）。3 月 8 日密集触发段 fwd3 多平缓（错报区）· 7 月 13/23/29 三次连续命中（真信号区）。

**根因**: ① 校准 lift（F4 2.63/F5 2.22）为创业板口径，跨标的移植不成立；② 环境层源件（A6=index_research.db · B6=AI4ME/回调级别判别/outputs/universe_fixed.json）沙箱/盘上不可达——生产每日消费、审计链缺环；③ CNH 汇率腿 3 月错报区疑似「已吸收/滞后信息」通则（F1/F3 同源失效）在 F5 上的重现；④ F4 可评率仅 43%（funds_missing fail-closed），休眠期内近六成日不可评。

**影响面**: 五因计温对科创50 无预警力——**校准 lift 数字此后仅限创业板引用，禁外推科创50/其他标的**；环境层 2/3 因子无沙箱审计能力；若未来 F4 应亮而不可评，预警链有缺口。

**建议修法**（归 Doctor 裁）: ① 维持生产零改动（本次裁定）；② CNH 腿降信息层或收紧阈值需新预注册回测（F3/债腿先例）；③ A6/B6 源件 Mac 侧在位性核查另开小场。

**预防门禁**: 审计/校准结论跨标的引用前先过同标的复验；生产链消费的外部源件必须可被沙箱审计链读取（不可审计＝治理盲区）。

**来源**: 2026-10-17 审计场（报告 `剑酒青丘/回测报告/2026-10-17_五因_科创50计温审计.md` · 重放脚本 `outputs/audit_wuyin_ks50_20261017.py`）

## [ERR-20261026-001] Mac marketdata 班时钟源 trade_cal 停更 10-23 → 班时钟锁死 → ks50/market_amount/guarantee_ratio 三步失败（2026-10-26 巡检红条 · CC 登记）

**状态**: ✅ 已修复（2026-11-01 根因确证：DNS 间歇失效（ERR-20260922-001 第三次复发）· 假设①证伪 · 班 10-27 起自愈 · 未参与实施的审核者代签）
**优先级**: 🔴 高（Mac 班三步停摆 · 巡检红条现行）
**触发场景**: 2026-10-26 03:18 PT Mac 班（launchd com.zhuzhao.marketdata）——市场时钟=trade_cal·D0=20261023（落后截点 3 日历天·阈值 3 边缘），ks50_index/market_amount 03:18:52 失败、guarantee_ratio 03:35:41 失败（exit 1）；巡检快照（Doctor 07:10 终端实跑）报 🔴 marketdata/ipo-rolling 上次退出码 1。
**硬证据**: ① trade_cal 表 10-26 晨止 20261023（CC 实读 · 已回补至 10-31）；② `.last_run_status` 追加式史：OK 10-23 → FAIL 10-26 03:35:41（追加式修复首次逮住失败记录——旧覆盖式下此失败无痕）；③ 班 stdout（Doctor 终端 tail）：三步失败 + 表 MAX 全停 10-23/22 + 班自判「✅ 各表均达档位」（时钟自身共模盲区 · STALE_POLICY 注）。
**根因（2026-11-01 确证 · 实读 `烛照九阴/logs/mac_marketdata_20261026.log` + `ops/ingest_stock_daily.py`）**: **假设②成立、假设①证伪**——① 证伪：代码 L128 `persist_trade_cal(con, token, today_bj)`，end_date 取**今天**（北京时间），从未取「昨日」；② 成立：日志 L5-11 trade_cal 拉取 **3/3 失败 `[Errno 8] nodename nor servname provided`（DNS 解析失效）**，L8「trade_cal 落表失败（不阻断行情落库；下游陈旧判定将退回 stock_daily 时钟）」，随后 03:17 stock_daily 落库、03:18:52 ks50、03:18:53 fund_daily 全批失败——**全部 `api.waditu.com Failed to resolve`**。即 10-26 晨班 tushare 域名 DNS 间歇失效（与 ERR-20260922-001 **同根第三次复发**：09-22 → 10-26），trade_cal 更新步失败 → 时钟锁 10-23 → 当日步判无新交易日 → 三步 fail-closed（正确行为，未编数）。10-27 起 DNS 恢复、班自愈（10-27~10-30 数据全落库实据）。
**影响面**: cn_index_daily 000688 停 10-23（已由 CC KS50 补写 10-26 修复）、market_amount_daily 停 10-23（烛照班 10:03 PT 覆盖）；数据链总体被 Cowork 句芒班（04:14 成功落 10-26 全量）兜住——Mac 班失败≠数据缺，但若持续失败其独有表（market_amount/theme_etf/limit_list/margin 系）将停更。
**建议修法**: ① ~~trade_cal 更新 end_date 取「今天」~~（前提不成立，作废——代码本就取今天）；② 班自检加第二判据——时钟落后截点 ≥2 日历天时显式红字（防共模盲区静默）——**仍适用，归并 ERR-20260922-001 预防门禁线待裁**；③ DNS 线根治（代理/DNS 分流）同归 ERR-20260922-001。
**预防门禁**: 时钟源表（trade_cal）自身的停更不得被「按时钟判档位」的自检吞掉——自检必须含「时钟 vs 日历」第二判据。
**来源**: 2026-10-26 巡检红条（Doctor 07:10 实跑快照）+ Doctor 终端 stdout tail + CC 实读 trade_cal/DB；根因确证 2026-11-01 CC 实读班日志+代码
**核验注记（2026-11-01 · 未参与实施的审核者代签）**: 三判据实跑实读全绿——① 日志 L5-11 trade_cal 两轮 3/3 失败 `[Errno 8] nodename nor servname provided`（DNS 断）+ L8「trade_cal 落表失败（不阻断行情落库…）」；03:17:14 stock_daily 失败 (exit 1)（根=trade_cal DNS 重试耗尽）、03:18:52 ks50_index 失败（tushare HTTPS getaddrinfo Errno 8）、03:18:53 fund_daily/index_daily 全批 `Failed to resolve 'api.waditu.com'`；② 代码 `ops/ingest_stock_daily.py` L122-123 `today_bj`=北京时间今天、L129 `persist_trade_cal(con, token, today_bj)` 之 end_date 取今天——假设①证伪；③ market_data.db 只读实查（sqlite mode=ro）——trade_cal MAX(cal_date)=20261031、10-27~10-30 四日 is_open=1（10-31=0）；cn_index_daily max=2026-10-30 四日各 2 行、daily_market max=20261030 四日各 1 行、stock_daily max=20261030 四日各 5570~5571 行——班 10-27 起自愈成立，落签 ✅。

## [ERR-20261104-001] 平铺挂载（无整盘 Documents）下 adjustment_grade.py `_find_root` 命中 mnt、RES 拼 `Claude/Projects/Financial/剑酒青丘` 不存在 → 级别读数两分支均败
**状态**: ✅ 已闭（2026-11-05 · 未参与实施的审核者独立核验 PASS）← 原：🔄 已修待验（2026-11-05 根修实施）
**优先级**: 🟡 中
**触发场景**: 2026-11-04 烛照班（07:09 PST 触发），本 session 挂载为平铺七目录（Database / 烛照九阴 / 剑酒青丘 / AI4ME / brain…），非 11-03 班的整盘 Documents。
**硬证据/最小复现**: gen_daily_report 首跑 stderr：`[grade_section] 级别读数降级(两分支均败): --update rc=1 … sqlite3.OperationalError: unable to open database file | --json rc=1 …`。`_find_root()` 上找到含 `Database/` 的 `mnt/` 作根 → `RES=mnt/Claude/Projects/Financial/剑酒青丘/回调级别判别` 不存在；真址 `mnt/剑酒青丘/回调级别判别/index_research.db` 在盘。
**根因**: `_find_root` 只保证 Database 可达，RES 仍假定 Documents 整树结构；平铺挂载下 Database 与 剑酒青丘 是兄弟而非 Documents 子树。与 ERR-20261008-001（路径迁移）、ERR-20260721-001（/tmp 域）同族、不同变体。
**影响面**: 平铺挂载的班次日报「回调级别读数」灰字占位（不阻断）。
**修复/建议修法**: 本班绕过：`/tmp/zzmnt-*/Database→Database 挂载点`、`/tmp/zzmnt-*/Claude/Projects/Financial/剑酒青丘→剑酒青丘 挂载点` 软链，`export ZZJY_MNT_ROOT=/tmp/zzmnt-*` 后重跑 → 降级行消失、成品 0 处「级别读数不可用」。根修（改剑酒青丘资产，须其线/Doctor 确认）：RES 改为先试 `HERE` 相对上溯（脚本自身在 剑酒青丘/infrastructure/取数工具/ 下，`HERE/../../回调级别判别` 即真址），再回退 `_mnt(...)`；或 SKILL 前置段把 `ZZJY_MNT_ROOT` 垫片列为常规步骤。
**预防门禁**: 日报生成 stderr 出现 `[grade_section]` 即查挂载形态；SKILL 前置 env 段补 ZZJY_MNT_ROOT。
**来源**: 2026-11-04 烛照班 CC（九儿）实跑实读。
**修复记录（2026-11-05 · GAI 错题本积压场 · Doctor 批「_find_root 根修」· 已修待验）**: 剑酒青丘 `infrastructure/取数工具/adjustment_grade.py` 新增 `_find_res()`——RES 顺序 ① 设了 `ZZJY_MNT_ROOT` 时取 env 根下整树址（保留垫片语义）② 脚本自身上溯 `HERE/../../回调级别判别` ③ 原 `_mnt` 整树址保底。备份 `adjustment_grade.py.bak_2026-11-05_resfix`。持久化测试 `test_adjustment_grade_res.py`（平铺 / 整盘 / 垫片三形态临时树）新版 3/3 rc=0；指向旧版 → 平铺用例 FAIL rc=1。整盘实跑 `--json` 新旧输出逐字节一致（rc=0）。✅ 待未参与实施的审核者落签。
**✅ 落签（2026-11-05 · 未参与实施的审核者 · 独立核验后自主落签）**: PASS——① diff 对备份 `adjustment_grade.py.bak_2026-11-05_resfix` 仅一处（原 L43 单行 `RES=_mnt(...)` → `_find_res()` 三级候选，其余零动）；② `test_adjustment_grade_res.py` 新版 3/3 rc=0，指向备份 → 平铺用例 FAIL rc=1；③ 整盘实跑 `--json` 新/旧 rc=0/0、输出 587 B 逐字节一致（_ROOT=Documents，RES=canonical `剑酒青丘/回调级别判别`）；④ `gen_daily_report --output /tmp --no-archive --no-deploy`（ZZJY_MNT_ROOT 指临时垫片、防 --update 写真库）rc=0、成品 0 处「级别读数不可用」。解析顺序复核：gen_daily_report 以 `PROJECT_ROOT.parent/剑酒青丘/…` 调真脚本 → HERE 上溯即 canonical；env 优先仅在 env 根下整树址真实存在时生效（与旧垫片语义同，env 指向旧副本时读副本属显式覆盖、非新风险）；盘上另一 `回调级别判别` 仅在 Codex 镜像、其旁无本脚本，不会误绑。残余观察：平铺挂载的生产班尚未自然跑过（临时树用例已覆盖该形态）。

## [ERR-20261104-002] closure_engine 选行 `WHERE status != 'retired'` 漏掉 status 为 NULL 的行 → 2026-08-23 四条 industry_signals 永不重算 gap_status
**状态**: ✅ 已修已验（2026-11-05 未参与实施的 subagent 独立复核 PASS 代签：2026-11-05 10:00 班 5c-4 closure_engine --apply 自然首评 1611–1614 → dormant/no_anchor/dormant/closing，退役 29 行 gap_* 零变化；原 2026-11-04 Doctor 批修复）
**优先级**: 🟢 低（4 行，均为历史行）
**触发场景**: 2026-11-04 官方端迁移场，独立复核 subagent 只读查 recap.db 时发现；主会话 CC 复核实读确认。
**硬证据/最小复现**: `sqlite3 'file:recap.db?mode=ro'` → `select id,date,status,gap_status from industry_signals where status is null` 返回 1611–1614（date 2026-08-23，status NULL，gap_status NULL，info_gap_level 3/3/3/2）；`tools/closure_engine.py` 约 L319–320 选行为 `WHERE status != 'retired'`，SQL 三值逻辑下 `NULL != 'retired'` 为 NULL → 这 4 行被排除。
**根因**: 退役过滤写成不等式，没处理 NULL；入库侧当时未给 status 赋默认值（其余行为 'new' 等）。
**影响面**: 这 4 条信号的 gap_status / 兑现跟踪恒空，日报与回测里按「无状态」处理；不影响其他行。
**修复/建议修法**: 二选一（Doctor 选①）：① 改选行为 `WHERE status IS NULL OR status != 'retired'`（或 `COALESCE(status,'') != 'retired'`）；② 数据侧把 4 行 status 补 'new' 再由次日班重算。
**修复记录（2026-11-04 · 已修待验）**: 同根三处一并改为 `COALESCE(status, '') != 'retired'`——`tools/closure_engine.py` L321（选行，另加注释）、`tools/gen_daily_report.py` L1085/L1090（日报「逾期未兑现」计数与高占比锚聚合，与引擎口径保持一致）。备份 `_bak/{closure_engine,gen_daily_report}.py.bak_2026-11-04_nullstatus`（md5 103dd5d0… / 8f4212e6…）。验证（/tmp 隔离根 + recap.db 副本，真库 md5 前后同 13e0e3bd…）：`closure_engine --dry-run --table industry` 新版审核表比旧版多且只多 1611–1614 四行（dormant / no_anchor / dormant / closing），其余 1926 行逐字一致；retired 29 行仍排除；日报逾期计数今日 61→61（四行 gap_desc 尚空，次日 apply 后才可能计入）。持久化测试 `tests/test_retired_filter_null.py`（静态禁裸写法 + 内存库语义）2/2 OK；故障注入：旧版 closure_engine 放临时树 → 静态测 FAIL 并点名 L320。真库落库由次日 10:00 班 5c-4 `--apply` 完成，CC 未手动 apply。（5c-4 出处：`brain/references/scheduled-live-mirror/live/zhuzhao-market-fetch-daily-report/SKILL.md` 第 5c 节第 4 步 `closure_engine.py --apply`。）
**独立复核（2026-11-04 · 未参与实施的 subagent）**: PASS_WITH_LIMITS——diff 仅三处谓词+1 注释；自建隔离根 dry-run 新旧 TSV 只差 1611–1614；retired 29 行两版均排除；真库 md5/mtime 前后不变。限：原静态正则漏 `<>`/表别名/双引号/`NOT IN` → 已扩正则并以七种写法注入验证（五种违规 rc=1、COALESCE 与 gap_status rc=0），测试改 with-open 消 ResourceWarning。✅ 待次日 apply 后只读复查 1611–1614 gap_status 已填再落。
**预防门禁**: 带不等式的 SQL 过滤对可空列一律显式处理 NULL；入库写 status 默认值。
**来源**: 2026-11-04 官方端迁移场 · 独立复核 subagent 发现 + CC 实读复核。
**验收（2026-11-05）**: PASS —— ①代码：closure_engine.py L321 与 gen_daily_report.py L1085/L1090 均为 `COALESCE(status, '') != 'retired'`；全仓 grep `status *!=`/`<>`/`NOT IN` 及 `!= 'retired'` 除 tests/test_retired_filter_null.py 的说明/对照用例外零命中（_bak 除外）。②数据（真库只读副本 md5 ee6b95cd…）：1611–1614 gap_status = dormant/no_anchor/dormant/closing（全非空，status 仍 NULL）；date='2026-11-04' 共 11 行、gap_status 空 0 行；status='retired' 29 行 gap_status 全为 'open'，与班前回滚锚 recap.db.bak_2026-11-05_predaily 逐行比 14 个 gap_* 字段 0 行变化。③自然运行：烛阴日志 2026-11-05-行情拉取与日报.md（mtime 18:11 UTC）5c-4 closure_engine --apply rc=0、首评 15 条；留痕 docs/兑现变更_20261105_1809.md「首评（NULL → 首评）」表列 1611–1614；班前锚中这 4 行 gap_status 全 NULL、11-04 行 11/11 空，recap.db mtime 2026-11-05 18:09:42 UTC 与班次吻合 → 由班自然重算。

## [ERR-20261106-001] 隔日关注摘录文件写成紧凑日期名 `daily_integration_20261028.json` → 生成器按横杠名读漏 → 10-28 日报「隔日关注」渲染「今日无」（5 条摘录实存却不显）
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：docs/ 紧凑名文件 0 个、`integration_slots.py --check-names` rc=0、`--date 2026-10-28 --dry-run` rc=0 且 10-28 json md5 不变含 5 notes+eal/starry_ne；11-06 自然班成品 `AI4ME/烛照九阴-outputs/烛照九阴日报_20261106.html` 「固定槽位」2 处、当日 json 已补两键 · 残留：SKILL 5.5 步 / ensure_slots try 已挂问答板）
**沿革**: 🔄 已修·独立复核 PASS_WITH_LIMITS（2026-11-06 未参与实施的 subagent：diff 3 hunk 全在声明区、10-28 重渲 5 条摘录在场/「今日无」0、正向两例与源独立对拍一致、上游 mtime 未动；局限＝EAL「无」未带 DB 新鲜度、并存文件不告警——两点已由 CC 复核后小改并自验，**未再独立复验**；写回副作用与坏 json 路径见下）
**优先级**: 🟡 中（单日静默漏显；契约违反无任何告警）
**触发场景**: 2026-10-28 班摘录步落盘用了 `YYYYMMDD` 文件名；`tools/gen_daily_report.py` L1118 以 `iso(data_day)`（`YYYY-MM-DD`）拼路径 → `exists()` 为假 → `D["integration"]=None` → 渲染「今日无」。
**硬证据/最小复现**（2026-11-06 实跑）: `python3 tools/gen_daily_report.py --date 20261028 --output <scratch> --no-archive --no-deploy` → 产物 `sec-intg` 段仅「今日无」；`ls docs/` 同时见 `daily_integration_2026-10-27.json`、`daily_integration_20261028.json`、`daily_integration_2026-10-29.json`，10-28 文件 5 条 notes 实存（风险日报/白泽观星/剑酒青丘/白泽哨兵/白泽周报）。`git ls-files docs` 证明紧凑名已入库（commit 2f5d66c）。
**根因**: 班 SKILL 写明「数据日用横杠格式」，但落盘是人工/模型步，无机器断言；生成器缺件即静默「今日无」（设计为不阻断，但把「契约违反」与「真无增量」混为一态）。与 ERR-20261016-001（cn_index_daily 日期格式混写静默漏读）同族——**日期格式混写 → 按格式过滤静默漏读** 第二例，应升格通用教训。
**影响面**: 仅 2026-10-28 日报隔日关注栏；其余日期文件名合格（`scripts/integration_slots.py --check-names` rc=0）。
**修复记录（2026-11-06 · CC 实施 · 不自签）**: ① `mv docs/daily_integration_20261028.json docs/daily_integration_2026-10-28.json`（内容未改；git 侧为 delete+untracked，提交归 Doctor 终端）；② `tools/gen_daily_report.py` 读取处加紧凑名探测 → `logger.warning` fail-visible（仍按缺件渲染，不偷读以免掩盖契约）；③ 新建 `scripts/integration_slots.py`：`check_filenames()` 断言 + `--check-names` CLI；同脚本给隔日关注 json 补两个固定键 `eal`（attribution.db macro_* 当日±1 发布/惊奇 z，只读 `mode=ro`）与 `starry_ne`（星空 render-archive 渊图产物 `starscape-data` 内 `signal_emerged_at==数据日` 节点），无当日产物 text=「无」并带 note 说明窗口，不编数；生成器 gather 调 `ensure_slots` 写回当日 json 两键并恒显两张「固定槽位」卡。备份 `tools/gen_daily_report.py.bak_2026-11-06_l3slots`。自验（实跑）：改名后 10-28 重渲 sec-intg 段 5 条摘录在场、「今日无」0 处、「固定槽位」2 处；`--date 2026-10-15 --dry-run` 星空 NE 3 个节点、`--date 20260904 --dry-run` EAL NFP z=+0.10（正向路径）；两上游文件 mtime 未动。
**预防门禁**: 班摘录步落盘后跑 `python3 scripts/integration_slots.py --date <YYYY-MM-DD>`（含文件名断言 + 补槽位；rc≠0 即红字）——该行须加进 Cowork 侧 `zhuzhao-market-fetch-daily-report` SKILL 步骤 5.5（prompt 改动走 Doctor 终端，本场未改）。
**独立复核（2026-11-06 · 未参与实施的 subagent）**: PASS_WITH_LIMITS。局限：① 生成器 `write_back=True` 无开关，任何 `--date` 测试跑都会给当日 docs json 补两键（幂等，但属 docs/ 副作用；现存 10-21～11-05 其余 json 下次各日重跑时会被补键）；② `ensure_slots` 读 json 未包 try，坏 json 走生成器 except → 卡显「无（槽位未计算）」、原因只在 warning 日志；③ 回退子查询 `ORDER BY metric_code LIMIT 1` 多指标事件取法任意（当前数据未触发）；④「仅紧凑文件」场景在生成器层仅凭条件推断未实跑。复核后 CC 小改两处（EAL「无」note 追加 `DB 最新发布 {max(release_date)}`；横杠/紧凑并存时生成器也 warning），10-28 重渲自验通过，未再独立复验。
**来源**: 2026-11-06 金融线脑暴17项 L3 专场 · CC 实跑实核 · 独立复核 subagent 落签 PASS_WITH_LIMITS。
**追记 2026-11-07**: 残留 ①② 已按 Doctor 裁 15A 实施，待独立复验——① 班正文镜像 `brain/references/scheduled-live-mirror/live/zhuzhao-market-fetch-daily-report/SKILL.md` 于 5.6 摘录之后、步骤 6 之前加 **5.7**（问答板写作 5.5，因 5.5 已为 market_health 占用）`python3 scripts/integration_slots.py --date <YYYY-MM-DD>`（参数按 `--help` 实读：--date/--dry-run/--check-names）；② `scripts/integration_slots.py` `ensure_slots` 的 `json.loads` 包 try/except(ValueError, OSError)：解析失败 stderr 红字报文件名、info 记 json_error、返回 None 跳过该件不写回。实跑：`py_compile` 过；`--check-names` rc=0；`--date 2026-10-28 --dry-run` rc=0 且 10-28 json md5 前后一致（e8e739a3…）；坏 json 临时件（/tmp）走 except 路径返回 None 并报文件名。备份 `scripts/_bak/integration_slots.py.bak_2026-11-07_15A`、镜像 `_bak/SKILL.md.bak_2026-11-07_15A`。prompt 实体（Cowork 定时任务）改动仍归 Doctor 终端。 → 2026-11-07 审核者复验 PASS（镜像 diff 仅 L108-109 新增 5.7；脚本 diff 仅 L179→L179-185 try/except；`--check-names` rc 0、`--date 2026-10-28 --dry-run` rc 0 且 10-28 json md5 e8e739a3… 前后不变；/tmp 坏 json 走 except → stderr 红字报文件名、info.json_error 记、返回 None、坏件未被改写。限：坏 json 时 CLI 进程 rc 仍为 0，仅 stderr 可见）

## [ERR-20261111-001] 云端 Cowork 新环境下 `config.connect_write` 护栏按路径含 `/sessions/` 误拒 VM 本地副本 → 课件班 `dedup_kejian.py record` 在 `$HOME/dbroot` 副本上报 RuntimeError
**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · `config.py:125-127` 只按 `/mnt/` 段判挂载盘；`tests/test_connect_write_guard.py` 5/5 OK，换回备份版 config 后 `test_sessions_home_dbroot_allowed` 报 RuntimeError；烛照 tests 全量 224 项 OK。班 prompt「写前」步骤与 /tmp 属主漂移未在本次范围）（原：🔄 待修复（九儿实施者登记·不自标 ✅））
**优先级**: 🟡 中（fail-closed 不伤数据，但让「$HOME/dbroot」这条班内绕法对写库不可用；与 /tmp/dbroot 属主漂移叠加时，班内只剩换 /tmp 新根一条路）
**触发场景**: 2026-11-11 17:04 UTC 九儿课件入库班（同日二次触发）。早班（05:39）因 `/tmp/dbroot` 属 nobody 不可写改用 `$HOME/dbroot`，当时零写入未暴露；本班有 2 份新课件，在 `$HOME/dbroot/烛照九阴/recap.db` 副本完成 dim 表插入后跑 `ZZJY_DATABASE_ROOT=$HOME/dbroot python3 tools/dedup_kejian.py record --all-new`。
**硬证据/最小复现**（实跑）: 报 `RuntimeError: [connect_write] 拒绝直写挂载盘真盘: /sessions/rcw-…/dbroot/烛照九阴/recap.db`，exit=1。该路径在 VM 本地 home（`$HOME=/sessions/rcw-…`），并非挂载盘（挂载盘在 `$HOME/mnt/…`）。`config.py` L118-127：`if (("/sessions/" in s) or ("/mnt/" in s)) and not ZZJY_ALLOW_MOUNT_WRITE: raise`。同环境 `/tmp/dbroot` 属 nobody:nogroup、本班不可写。
**根因**: 护栏以子串 `/sessions/` 识别「沙箱挂载盘」——旧沙箱挂载点形如 `/sessions/<会话>/mnt/<名>`，新云端 VM 的整个 home 都在 `/sessions/…` 下，`/sessions/` 不再等价于挂载盘，判定过宽。
**影响面**: 所有在 `$HOME`（非 mnt）下建副本、经 `config.connect_write` 写库的班（课件入库 record、凡走 connect_write 的写脚本）；数据无损（拒写＝fail-closed）。
**本班处置**: 将副本 cp 至 `/tmp/dbroot2/烛照九阴/recap.db`（integrity ok）后 record 成功（exit 0，复扫待处理 0），随后整库放回真库（integrity ok · 34 表 0 mismatch）。未设 `ZZJY_ALLOW_MOUNT_WRITE`。
**建议修法**: 判定改为「解析后路径位于挂载根之下」——例如 `s` 含 `/mnt/` 段，或 `Path(s).is_relative_to(Path.home()/'mnt')`，去掉裸 `/sessions/` 子串；或在班 prompt 统一写死 `/tmp/<自有新根>`（并处理 /tmp 属主漂移，见本文件 dedup 输入/输出解耦条目里的 nobody 追记）。改护栏属中风险（写入口安全面），须负向测试：mnt 下路径仍拒、`$HOME/dbroot` 与 `/tmp/x` 放行。
**预防门禁**: 护栏改后加持久化负向/正向测试各一例；班 prompt「写前」步骤明写副本根须在 /tmp 且可写（`touch` 探测，不可写换新根）。
**来源**: 2026-11-11 九儿课件入库班实跑（日志 `agents/烛阴/logs/2026-11-11-课件入库.md` 复核段）。
**复发追记 2026-11-15**（同根·第 2 次，同一环境同一班）: 九儿课件入库班 17:07 UTC 实跑——`/tmp/dbroot` 仍属 nobody:nogroup（cp 报 Permission denied），`$HOME/dbroot` 副本上 `dedup_kejian.py record --all-new` 再报同一 `RuntimeError [connect_write] 拒绝直写挂载盘真盘`，exit=1；改用 `/tmp/dbroot_2026-11-15` 后 record exit 0、复扫待处理 0，放回 integrity ok · 35 表 0 mismatch。数据无损。同族第二次复发 → 依登记合同标「应升格通用教训」（不自行闭环）；班 prompt 「写前」步骤仍写死 `/tmp/dbroot`，与现实不符，建议随护栏修法一并改。
**复发追记 2026-11-16**（同根·第 3 次）: 课件班 17:04 UTC——`/tmp/dbroot` 仍属 nobody:nogroup（cp Permission denied）；按 11-15 经验直接改用 `/tmp/dbroot_2026-11-16`，record exit 0、复扫待处理 0、放回 integrity ok · 34 表 0 mismatch。另：仅设 `ZZJY_DATABASE_ROOT` 时 scan 读到 0 个课件（Raw-Recap 随根漂移，ERR-20260830-001 已设 `ZZJY_RAW_RECAP_DIR` 解耦，但班 prompt 未写该变量）→ 补设后正常。建议班 prompt「写前」同时写明可写 /tmp 新根 + `ZZJY_RAW_RECAP_DIR`。状态仍 🔄。
**复发追记 2026-11-22**（同根·第 4 次 · 句芒审核班登记）: 九儿课件班 17:0x UTC 有 3 份新课件，日志自述「`$HOME/dbroot` 能插数据，但 `config.connect_write` 认 `/sessions/...` 为挂载盘、拒绝 record」→ 整库挪 `/tmp/dbroot_2026-11-22` 后 record exit 0、放回 integrity ok · 35 表 0 mismatch（句芒副本复核：processed_kejian 319/319/319、三份 file_hash 与磁盘 md5 一致）。数据无损；九儿本班未在本条追记，由句芒补记。根修（护栏判定改挂载根）仍待 Doctor 批，状态维持 🔄。

---

## [ERR-20261112-001] 日报上云拆分器只认 echarts 版本串、不钉内联库哈希；题图缺失也照发
**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · `artifact_split_zhuzhao.py` 加原件当期把关：report-meta 与 title 数据日各恰一处且一致、须等于 `--expect-date` 或太平洋时间今天，否则 exit 1 零产物；`.tools/test_artifact_split_guards.py` 12 例全 PASS；同一份 12-02 原件不给 `--expect-date`：备份版 exit 0 写出 3 件、现版 exit 1 零产物。同批已知风险②manifest 带会话路径未动）（原：🔄 已修待验（2026-11-12 Doctor 裁「修」：拆分器加 `PINNED_LIB_SHA256` 钉内联库源码指纹、`MIN_ASSETS=1` 题图必有，`--check-cdn` 模式不查名单；持久化负向测试 `brain/.tools/test_artifact_split_guards.py` 8 例全过；备份 `.bak_2026-11-12_pre-pin`。「不核原件是否当日新生成」「manifest 带会话路径」两条未动，仍属已知风险）｜2026-11-12 独立复验 PASS_WITH_LIMITS（未参与实施的 subagent））
**优先级**: 🟡 中
**触发**: 2026-11-12 独立复验 `brain/.tools/artifact_split_zhuzhao.py`（未参与实施的 subagent · 结论 PASS_WITH_LIMITS）做负向测试时发现。
**硬证据（复验实跑）**: 12 个坏输入里 9 个 exit 1、零产物；**3 个放行**——① 内联库版本串改成 9.9.9、② 改成 5.5.0、③ 库体被改而版本串不变，均 exit 0 并写出产物。另：题图缺失时 exit 0、照发无图页。今天的实际产物无误（cdnjs 5.6.0 的 echarts.min.js 与原件内联源码逐字节相同，1,034,102 字节，sha bf4a2235）。
**根因**: 拆分器把「内联的是 echarts 5.6.0」当作前提，只在手动 `--check-cdn` 时才比字节；常规运行不核内联块哈希。班规里写的「逐字节相同」没有机器把关。
**影响面**: 生成器哪天换了 echarts 版本或内联库被改，云端页会静默改用 cdnjs 5.6.0，图表可能渲染不同而班报成功。本地原件不受影响。
**建议修法**: 常规运行钉内联块 sha256（不符 exit 1、不写产物）；题图解码失败或缺失即 exit 1。
**预防门禁**: 负向测试用例落盘（现只在复验的临时目录 `$HOME/verify`）。
**同批另记（复验发现 · 属已知风险）**: ① 拆分器不核原件是否当日新生成——上游没写新文件时会把旧报重发并报成功；② manifest 的 `source` 带会话绝对路径，跨会话不逐字节相同。
**来源**: 2026-11-12 看板上云场 · 独立复验报告（摘要见 `brain/TODO.md`「看板推送改为云端班自推」zhuzhao 子行）。

## [ERR-20261112-002] `xiaobao_extractor.write_to_db` 用 INSERT OR REPLACE 写 emotion_cycle → 整行重建，情绪分清零、created_at 重置
**状态**: ✅ 已修并经独立核验（PASS_WITH_LIMITS · 2026-11-12 22:55 PST · 落签者＝未参与实施的审核者 subagent · 见末行注记）；「已知风险」与「同批另记」未修
**优先级**: 🟡 中
**触发**: 2026-11-12 剑酒青丘/仓位管理策略 KS50-PIT-004 独立核验（未参与实施的 subagent）追查 emotion_cycle 的写入方时实读发现。
**硬证据（实读＋临时库实跑）**: `tools/xiaobao_extractor.py:285` 原为 `INSERT OR REPLACE INTO emotion_cycle (date, limit_up, limit_down, seal_rate, total_volume, up_down_ratio, updated_at)`；REPLACE 先删后插，未列出的 emotion_score 回到列默认 0、emotion_season 等回到 NULL，created_at 取当前时刻。修后在临时库实跑：已有行（分数 44、季节「秋」、created_at 2026-11-03 18:08:35）经 `write_to_db` 写入后三者保持不变，只更新涨跌停等 5 列与 updated_at。
**根因**: 两个写入方（本脚本写市场数据、`emotion_engine_v2.py` 写评分）共用一张表，本脚本用整行替换而非按列更新。
**影响面**: 课件入库若晚于评分引擎运行，当日情绪分变 0，下游按「≤50 为低位」的判据（仓位管理策略 L5）会误亮，直到引擎下次整表回填；created_at 被重置后「该分数何时可得」的判断也失真。窗口 2026-07-01~11-10 的 89 行 id 随日期单调，未见事后重写痕迹（实跑），是否发生过未证实。
**修复**: 改为 `INSERT … ON CONFLICT(date) DO UPDATE SET` 只更新本脚本负责的 5 列与 updated_at。
**已知风险（未修）**: 本脚本先于引擎为新日期建行时，emotion_score 仍是列默认 0、created_at 是建行时刻而非评分时刻——下游读到的是「0 分、已可得」。根治需把列默认改为 NULL 或由引擎独占建行，属表结构改动，未动。
**预防门禁**: 多写入方共用的表一律按列 upsert，禁整行 REPLACE；`_legacy/scripts/migrate_base_tables.py:146` 另有同形写法（遗留脚本，未动）。
**来源**: 2026-11-12 仓位管理策略 GOTCHAS KS50-PIT-004 独立核验注记。
**独立核验注记（2026-11-12 22:55 PST · 只读 · 临时库实跑）**: 真实表 `date TEXT NOT NULL UNIQUE`（462 行 462 个日期），ON CONFLICT(date) 有支撑；用真实建表语句建临时库、拷入 11-03 真实行后执行 `write_to_db`：只变 limit_up / limit_down / seal_rate / total_volume / up_down_ratio / updated_at，id、emotion_score 44.3、季节「秋」、created_at 及其余列不变；新日期可插入（分数为列默认 0.0）；dry_run=True 仍以读写方式开库并执行全部 INSERT、只是不提交（不落库，但会短暂持写锁，库不存在时会新建文件）。非归档目录里对 emotion_cycle 的写入只剩本脚本与 `emotion_engine_v2.py:328`，均按列更新。限制：只在临时库验证，未经 `extract_from_file` 全链路、未在真实库上跑。
**同批另记（核验发现 · ⚠️ 已知风险 · 未修）**: ① `xiaobao_extractor.py:305` 的 `INSERT OR REPLACE INTO hot_sectors` 因表上没有 (date, rank) 唯一约束而等同普通插入，同一日期重跑会使 hot_sectors 与 industry_signals（:324 普通 INSERT）各多一份重复行（临时库实跑）；② `:291-296` 课件没提取到的字段用 `.get(..., 0)` 写 0，会覆盖已有非零值，其中 limit_up / limit_down 也是评分引擎的写入列，谁后写谁生效。

## [ERR-20261114-001] 日报「隔日关注」栏美化把摘录正文重排成账目行，首版会丢字、拆坏数字、把读数挂错行
**状态**: ✅ 十二轮复验 PASS_WITH_LIMITS（2026-11-15 · 未参与实施的审核者 subagent · 对象 v9c；功能与审美验收归 Doctor）
**优先级**: 🟡 中（首版只在盘上停留约半小时，未经任何日报班运行，未上托管页）
**触发**: 2026-11-14 Doctor 令美化「隔日关注」栏，CC 改写 `tools/gen_daily_report.py` 栏目代码段（札记页版式：条目并栏、来源印章、名目｜要点数｜附注三列账目行）。未参与实施的审核者 subagent 独立复验首版，判 FAIL。
**硬证据（复验实跑 · 历史 17 个文件 62 条逐条渲染＋构造样例）**:
- 丢字：首个「：」落在括号里时标题被截并丢字——「观星读数（注：模型候选）：…」标题成「观星读数」，「注」与左括号消失（旧实现不丢）。
- 数字拆坏（新正则引入）：「沪深300-1.40%」排成 `沪深｜300-1.40%`、「科创50-2.1%」排成 `科创｜50-2.1%`（把指数名尾数当区间起点）；全角号、号后带空格、「3%-5%」等情形正负号或区间被分到不同格。
- 读数挂错行（历史已触发 5 条）：11-02 FOMC「…cut 0%（双源对拍通过），1 月累计 +25bp 58.4%」里独立读数成了 cut 行的附注；10-28 观星「…P(hold) 74.6%，与市场隐含 7.2% 差异大」的比较语挂到 P(hold)；11-03～11-05 FOMC 用「；」分开的两组被压平成六行同级、出现两个 hold。
- 放大旧值（潜在）：句尾括注清单展开时，括号前已有当期读数的行被放大了括注里的旧值。
- 约定退化：无标题条目带 `polarity` 时没有任何可见标记（旧版有左色条）。
- 测试盲区：首版对账测试两边都删空白与分隔符，删斜杠、删格内空白、逗号改分号、括注去括号都逮不到；历史文件为空时也照过。
**根因**: 旧版数字与文字在同一行内相邻，正则取数不准也不改变读法；改成分格后，取数边界与拆行规则直接决定「哪个数属于哪个名目」，而首版只按当日样例调规则，没先拿历史全量通读。
**影响面**: 仅 `gen_daily_report.py` 栏目代码段（`# ── 体系提炼摘录栏目` 至 `def _font_face` 之前）与新增测试；段外逐字节未动。日报班下一跑 2026-11-16 18:04Z。
**修复（同场）**: ① 标题只认括号外第一个「：」，副题只剥句尾全角括注；② 数字识别改 `_intg_nums`：正负号跟数字、指数名尾数不吞、区间算一个数，拿不准的标为不可单独成格；③ `_intg_kv`：顶层有拿不准的数字、名目为空、数字后紧接「、」都整行照原文；门槛（比较号后）与旧值（由/从/自 后）不当要点数；④ 先按顶层「，」分句再拆「 / 」并列，末项句尾括注单列一行，「；」分开的多行组之间留实线；⑤ 括号前已有数字的不展开括注清单；⑥ `polarity` 加顶边色线、无标题也出小签，小签颜色随小签自身；⑦ 持仓命中条的名称补转义（既有缺口）。测试改为「每一格都是原文里逐字连续的一段、按序排列、格间只隔分隔符」，并收进复验反例（`tests/test_integration_section.py` 32 例）。
**预防门禁**: 把自由文本重排成表格前，先拿历史全量逐条通读「名目｜数｜附注」；规则拿不准时退回原文行内排版，不强排。
**已知风险（未修 · 观感）**: 成对读数只放大第一个（如「纳指 -1.38% → 沪深300低开-1.40%」）；「——」后若是实质内容仍降成脚注小字（旧实现相同）；「tier 4 / 1.0% 仓位」这类名目带悬空斜杠。
**来源**: 2026-11-14 /resume 后续场 · 独立复验报告（未参与实施的审核者 subagent · FAIL）。备份 `烛照九阴/_bak/gen_daily_report.py.bak_2026-11-14_intgbeauty`。
**二轮复验与再修（2026-11-14 · 二轮 FAIL 窄幅 · 未参与实施的审核者 subagent）**: 首轮 1–6 的原样例全部复现为已修好、历史 62 条通读无失实；新报两处拦截——① 带正负号的区间仍被拆开（「回撤 -5~-3%」排成 `回撤 -5~｜-3%`，「-5%~-3%」只放大一端；与首轮「区间拆坏」同根未修全）；② 同一「；」段里两个 `marks` 只生效第一个。另报少见横线字符（「—3%」等）把号留在名目格、对账测试看不见「分格落在哪」、无标题极性测试是空守、槽位字段转义没测。**同根第二次被逮，停止逐例点修，改做法**：数字识别从「正则取数＋补例外」改为白名单——先取「号、数字、单位、区间号」连成的整串，只有属于认得准的形态（单个带号数、波浪号区间、两端不带号且前小后大的横杠区间、名字尾数＋横杠＋小数、名字尾数＋明确正负号）且左邻是空/空白/文字/普通标点、右侧不再接「区间号＋数字」才允许单独成格，其余所在行一律照原文；`marks` 改逐行匹配；非字符串字段不再中断整栏。测试加「分格通则」：凡排成账目行的，要点数须是白名单形态、名目不得以正负号/横线结尾、附注不得以「区间号＋数字」开头、数字不得被从中间拆开——用历史 62 条、构造样例和 1.3 万余条组合写法一起压（组合压测先后逮出 3 类实施者没想到的拆法，均已收口）；空守与转义缺口补齐（41 例）。旧值规则扩到「前值／较…的／较前日」。**保守取舍（不失实）**：「S&P500-1.2%」「中证A500-1.2%」这类拉丁名尾数接横杠、「10bp 至 2.40%」这类「至」前后带空格的，都退回照原文行内排，不排表。

**三轮复验与回退（2026-11-14 · 三轮 FAIL 窄幅 · 未参与实施的审核者 subagent）**: 段外逐字节未动（实跑）；三个测试文件 41/2/2 例全过、10 处变异全部变红（实跑）；首轮六项、二轮两项及另报项全部复现为已修好；历史 62 条逐格对账无失实。新构造约 50 条中逮到两类阻断（实跑最小复现）——① 科学计数被拆：「误差 1e-3%」→ `误差 1e｜-3%`（`_intg_nums` 左邻字母即放行，未区分数字后的 e/E）；② 斜杠成对读数被拆：「hold/hike 28/72%」→ `hold/hike 28/｜72%`（`/` 在 `_INTG_LEFT_OK`，左邻「数字＋/」也放行；分格通则只查名目以数字结尾，漏「/」结尾）。与二轮「-5~｜-3%」同根第三次被逮。观感另报：「hike 72%→81%」放大的是箭头前旧值。**处置（主会话执行）**: 按 Doctor 预定回退——`tools/gen_daily_report.py` 由 `_bak/…intgbeauty` 拷回（sha256 前缀 5ca19da17ce3f05c 与备份一致，ast 解析通过，另两测试文件 2/2 例 OK，`integration_section(D)` 调用仍在）；美化版存 `_bak/gen_daily_report.py.bak_2026-11-14_intgbeauty-r3fail`（fd9e28b0ace13925）；测试 `tests/test_integration_section.py` 随之移入 `archived/test_integration_section.py.archived_2026-11-14`（对旧版不适用）。回退后版本＝11-14 intgcard 版（九儿 polarity/marks 标注支持仍在，日报班 5.6 步不受影响）。**若重做**: 窄修方向（推断未实施）＝左邻「数字＋e/E」或「数字＋/」判拿不准、整行照原文；通则补「名目以 `数字/`、`数字e` 结尾」；箭头后接也视作旧值。同根已三次复发，按「外审第二次发现同根遗漏立即停止点修」应先改识别口径（例如只认白名单完整 token）再动手。

**三轮后再修（2026-11-14 · Doctor 令「先修」· 主会话实施）**: 不逐例补洞，改识别口径——`_intg_nums` 加一条总则：数字左侧**紧贴的非汉字词**（遇空白、汉字、开括号、逗顿分号即断，正则 `_INTG_GLUE`）里只要含数字，该数就认不准、整行照原文（例外：左邻本身是数字时仍走原有「名字尾数＋明确正负号」分支，如「中证1000+0.5%」）。一条覆盖科学计数「1e-3%」、斜杠成对「28/72%」、箭头前后「72%→81%」，以及「Q3：5%」一类。测试同步：分格通则补「紧贴的名目尾词里有数字」，通则有牙用例补 3 条，新增回归 `test_number_glued_to_a_digit_word_is_left_inline`（三轮报的 9 个写法）。自验（实跑）：42 例全过（含 1 万余组合压测、历史 62 条对账）；删掉新守卫即变红；历史 62 条与三轮前版本逐卡对比 **0 张变化**；段外与改前备份逐字节相同；另两测试文件 OK。改动仅 3 行（diff 对 `_bak/…intgbeauty-r3fail`）。现文件 sha256 前缀 732a85ae1bbaafb9，测试 58297a2e7e11f50a。

**再修 v2（2026-11-14 · Doctor 令「保守处要修、不能回退」· 主会话实施）**: v1 总则把带分隔的名目也整行退回原文（实跑：「Q3：5%」「Top10：45%」「H20=5%」「72%→81%」均 RAW）。v2：① `_INTG_GLUE` 遇名目分隔「：＝=|·」与箭头「→」也断开，「/」「:」不断（「28/72%」「55:45%」是成对读数，仍照原文）；② 斜杠/冒号后带空格（「28/ 72%」）也算紧贴；③ 新增 `_INTG_ARROW_NEXT`：箭头后紧跟数字时，箭头前是同一读数的旧值、不当要点数（「hike 72% → 81%」取 81%；「纳指 -1.38% → 沪深300…」箭头后另起名目，不算）。测试补回归 `test_label_separators_and_arrows_still_lay_out`（9 例）并扩成对读数回归。自验（实跑）：43 例全过；两处新逻辑各自变异均变红；历史 62 条与 r3fail 版逐卡 0 变化；段外逐字节同改前备份；另两测试 OK。sha256：代码 6dd46775968fa474、测试 d86004bae350690d；v1 存 `_bak/*.bak_2026-11-14_glue-v1`。**订正**：主会话此前向 Doctor 举例「（截至11-13）3.2% 会退回原文」**不实**——括注是独立片段，v1 实跑即正常排表；系凭印象未核即断言。**已知残留（观感）**：「28 / 72%」（斜杠两侧都有空格）与「tier 4 / 1.0%」同形、仍排成「28 / ｜72%」。**过程瑕疵**：四轮（v1）复验者变异测试时工作目录失效，5 个变异版曾依次写入真文件各约 2 秒，最终写回原内容（sha 未变、mtime 变为 17:34:27Z）；该轮已中止、未判定。

**四轮复验（v2）FAIL 与 v3 修复（2026-11-14 · 主会话实施）**: 四轮（未参与实施的审核者）判 FAIL 窄幅：v2 只认「→」，「->」「=>」「-->」「⇒」「➜」后紧跟新值时仍取旧值（转义后「-&gt;」被 `_INTG_NOTKEY` 当门槛「>」）；另报测试缺「Q3·5%」用例（缺口、非阻断）。v3：① `_INTG_ARROWS` 认 →⇒➜➔⟶ 与转义后的 `[-–—=]{1,2}&gt;`，`_INTG_ARROW_NEXT` 与 GLUE 断点、左邻白名单同步；② `_INTG_NOTKEY` 的「&gt;」加反向断言 `(?<![\-–—=])`，「->」「=>」不再当门槛（「>20%」「>=5%」仍是门槛）。**v3b（Doctor AskUserQuestion 裁「对称名目再合，28/72% 的 28 补成 28%，两边都要完整符号」）**：③ `_INTG_PAIRL`：名目带斜杠且段数与数字段数相同（名目段不含数字）→ 成对读数整组成一格，缺单位的段补末段单位（`_intg_fill`，补的字包 `<span class="ig-fill">`，测试对账时剔除）：「hold/hike 28/72%」→「hold/hike｜28%/72%」；④ `_intg_slash_rows`：前项以裸数结尾、后项以带单位数开头且非成对 → 拆成各自一行，「tier 4 / 1.0% 仓位」不再挂悬空斜杠。自验（实跑）：45 例全过；箭头、成对、补单位、拆行四处各自变异均变红；历史 62 条对 r3fail 仅 1 条变化（即 10-21 tier 条，变为「hold｜tier 4｜1.0% 仓位｜无待执行单」各行）；段外逐字节同改前备份。sha256：代码 e72e51a03784f9c5、测试 b828509a8d908632；v2 存 `_bak/*.bak_2026-11-14_glue-v2`，v3 箭头版存 `_bak/*.bak_2026-11-14_glue-v3arrow`。**注意**：③ 是本栏目首次在大号格里显示原文没有的字（补单位）——系 Doctor 明裁，对账以 ig-fill 标记豁免。

**五轮复验（v3b）FAIL 与 v4 修复（2026-11-14 · 主会话实施）**: 五轮判 FAIL 窄幅、**箭头同根第二次**：v3 箭头仍逐个列举，「➡」「--->」「⇢」「→→」「~>」「- >」仍取旧值；成对读数补单位核为正确；测试缺「名目含数字」用例（缺口）；观感：无对称名目的「28 / 72%」被 tier 规则拆两行。按「同根第二次停止点修」改口径：v4 箭头**按 Unicode 区段认**（`_INTG_ARROW_CH`＝U+2190–21FF、27F0–27FF、2900–297F、2B00–2BFF、2794、2798–27BF），ASCII 拼法通则 `[-–—=~]+\s?&gt;`，可重复；左邻、GLUE 断点同用该区段；`_INTG_NOTKEY` 的 &gt; 反向断言扩到「~」与「横/等/波浪＋空格」；箭头后允许「约/≈」再接新值。测试补五轮 6 例复现＋「↗」「⟹」「⤳」「→ 约 81%」，及「Q3/Q4 5/6%」「H20/B30 5/6%」照原文。自验（实跑）：45 例全过；区段收窄、ASCII 拼法收窄、NOTKEY 空格断言、「约」四处变异各自变红；历史 62 条对 v3b 0 变化；段外逐字节同改前备份。sha256：代码见下次复验记录前缀、v3b 存 `_bak/*.bak_2026-11-14_glue-v3b`。**歧义保留**：「门槛 =>5%」中「=>」按箭头读（五轮列为观察项、不阻断）。**过程订正**：五轮报「上轮留在 $HOME/r5 的临时物开场前已不在」——系主会话在准备 v3 工作区时一并清理（mnt 之外的复验临时物），非复验者所为。

**v4b（2026-11-14 · Doctor 裁「=> 不按箭头读，箭头不许这样写」· 主会话实施）**: ASCII 箭头拼法收为 `[-–—~]+\s?&gt;`（去掉「=」）；`_INTG_NOTKEY` 的 &gt; 反向断言同步去掉「=」，「=>」「==>」按门槛 ≥ 处理、其后的数不当要点数（「hike 72% => 81%」取 72%；「门槛 =>5% 持续」整行照原文）。v4 中「=>」按箭头读的观察项由此作废。测试：删 v3 的「=> 取新值」用例，新增 `test_fat_arrow_is_a_threshold_not_an_arrow`（3 例）。自验（实跑）：46 例全过；把「=」放回箭头拼法即变红；历史 62 条对 v4 0 变化；段外逐字节同改前备份。v4 存 `_bak/*.bak_2026-11-14_glue-v4`。六轮复验（v4）已中止、未判定。

**六轮（v4/v4b）中止前发现与 v5 修复（2026-11-14 · 主会话实施）**: 六轮复验者中止前报 v4 新引入三类阻断（实跑）：① 涨跌标记「CPI 3.2% ↓0.1pp」被当箭头、大号格放大变化量 0.1pp；② 反向「72% ← 81%」取到旧值 81%；③ 双向「3% ⟷ 5%」把区间拆成只放大一端。根因＝v4 把整段箭头区段都当「旧值→新值」。v5：`_intg_right_arrows()` 在同样的 Unicode 箭头区段内按**字符名**取「RIGHTWARDS / POINTING DIRECTLY RIGHT / …RIGHT ARROW」且名中不含 LEFT/UP/DOWN/NORTH/SOUTH 者（共 95 个，含 →⇒⟶⟹⇢➡➜➔⮕⤳⇉ 等；排除 ←↔⟷↑↓↕⬆⬇⤴⤵↗⇐ 及区内非箭头符号 ⬛⭐），只有这些是「旧值→新值」；左邻白名单与 GLUE 断点同用该集合，其余箭头恢复 v3b 行为。测试新增 `test_only_rightward_arrows_mean_old_to_new`（9 例＋14 字符排除断言），补「⮕」（2B00 区右箭头）与「72%➡81%」（左邻认右箭头）用例。自验（实跑）：47 例全过；去掉 UP/DOWN 排除、去掉 2B00 区段、左邻不认右箭头三处变异各自变红；历史 62 条对 v3b 0 变化；段外逐字节同改前备份。v4b 存 `_bak/*.bak_2026-11-14_glue-v4b`。

**v5b（2026-11-14 · Doctor 问「==> 怎么能按 ≥ 处理呢」· 主会话实施）**: **主会话误读**：Doctor 裁「=> 不按箭头读，箭头不许这样写」只否定其箭头含义，主会话擅自补成「按门槛 ≥」（v4b、v5 均如此）——系对裁定加料，不是 Doctor 原意。v5b 改正：「=>」「==>」既不是箭头也不是门槛，当普通符号——`_INTG_NOTKEY` 的 &gt; 反向断言恢复含「=」，`=&gt;` 不再当门槛；ASCII 箭头仍不含「=」。效果：「hike 72% => 81%」取 72%（无箭头含义，取首个百分数），「门槛 =>5% 持续」排成「门槛 =>｜5%｜持续」；「>=5%」仍是门槛。测试 `test_fat_arrow_is_neither_arrow_nor_threshold`（5 例）。自验（实跑）：47 例全过；改回「=> 当门槛」即变红；历史 62 条对 v3b 0 变化；段外逐字节同改前备份。v5 存 `_bak/*.bak_2026-11-14_glue-v5`。

**七轮（v5）中止前发现与 v6 修复（2026-11-14 · 主会话实施）**: 七轮复验者中止前报：按字符名取出的 95 个右向箭头里混有否定/关系符（↛⇏⇸ 带划线「不→」、⥇ 穿 X、⥱⥸⥹ 叠关系符等），会把箭头后的数放大成要点数，与原意相反。v6 改为**正向词表**：字符名里每个词都只是方向、线形与装饰（`_INTG_ARROW_STYLE`）才认，出现任何别的词（LEFT/UP/STROKE/THROUGH/ABOVE/FROM BAR/WITH HOOK…）即不认，结果 51 个，测试钉死该集合；箭头重复允许中间一个空格（「→ → 81%」）。测试新增 `test_negated_and_relational_arrows_are_not_old_to_new`（28 个字符逐一断言＋集合钉死）。自验（实跑）：48 例全过；词表放进 STROKE/WITH/VERTICAL、重复不许空格两处变异各自变红；历史 62 条对 v3b 0 变化；段外逐字节同改前备份。v5b 存 `_bak/*.bak_2026-11-14_glue-v5b`。
**语料核查（Doctor 问「哪的语料这么胡写箭头」）**: 实跑统计历史 17 个文件 62 条（2026-10-21～11-13）：Unicode 箭头字符全语料只出现 **1 次「→」**，ASCII 箭头拼法 **0 次**。四～七轮逮到的 ➡ ⇢ ~> ↛ ⥇ 等全部来自复验者的对抗构造，真实语料里没有。教训：对抗构造的阻断判定须锚定真实语料与写入方（九儿摘录）的可能写法，生僻 Unicode 写法应降为观察项，否则复验会在不会出现的输入上无限循环。

**七轮复验（v6）FAIL 与 v7 修复（2026-11-14 · 主会话实施）**: 七轮按「真实写法」口径判 FAIL 窄幅：旧值后先跟括注再接「→ 新值」（「hike 72.8%（11-06）→ 78.0%（11-09）」）仍取旧值——`_INTG_ARROW_NEXT` 只看同一段顶层文字，括注挡住了后面的箭头（v3b 起即有）；观察项：「hike 74.9% 升至 81.2%」取 74.9%。v7：新增 `_intg_is_old(parts, idx, e)`，数字后紧跟「箭头＋数」或「升至/降至/回落至/收窄至/扩大至…＋数」（`_INTG_MOVE_NEXT`）即为旧值，中间隔一个括注也算。测试新增 `test_old_value_before_paren_then_arrow_or_move_verb`（8 例，含对账）。自验（实跑）：49 例全过；去掉「隔括注」与去掉「升至类」两处变异各自变红；历史 62 条对 v3b 0 变化；段外逐字节同改前备份。v6 存 `_bak/*.bak_2026-11-14_glue-v6`。

**八轮复验（2026-11-14 · 判定 PASS_WITH_LIMITS · 未参与实施的审核者 subagent · 对象 v7：代码 sha256 9d65ba0eb330ba7d、测试 27ff8540b94d8827）**: 口径＝阻断只认真实可能出现的写法，生僻构造列观察项；失实定义不变。证据（均实跑，变异与对抗都在 mnt 外拷贝 `$HOME/r5/pa`）：① 段外逐字节同改前备份（段前 a5e216a412ec／段后 89753f9ce9b7）；对 v6 diff 共 3 处，与自述一致：`_INTG_MOVE_NEXT`、`_intg_is_old`（隔一个括注也看）、`_intg_kv` 候选改用 `_intg_is_old`。② 三测试 49/2/2 例 OK，rc=0。③ 变异 10 处 5 处变红：去「隔括注」、MOVE 失效、去「回落」、去「收窄」、回退到只看箭头；5 处未变红＝测试缺口（括注后只认箭头不认「升至」、括注前允许有文字、不要求括注、MOVE 不认「约」、MOVE 不要求后接数字），代码行为本身正确。④ 七轮最小复现 4 例全部转正（「72.8%（11-06）→ 78.0%」等取新值），观察项「hike 74.9% 升至 81.2%」取 81.2%。⑤ 七轮九儿写法 45 条无退化：「由/从 A 升至 B」「较前日 +1.2pp」「前值」「区间」「同比/环比」「下行 3bp 至 4.52%」「84.7% 至 87%」均与 v6 相同；变化的只有箭头和「升至」类，且都改取新值。⑥ 历史 62 条逐格对账 0 处异常，对 v3b 0 变化。⑦ 新逻辑边界对抗 70 条：括注后不是箭头的、括注后箭头指向非读数（照原文，保守）、合并括注、「升至」后带括注、「由…升至」「降至」与门槛并用、「升 0.5pp 至 3.2%」（照原文）、「升至」后接非读数（照原文）都无失实；marks、polarity、转义抽查正常；前几轮回归（三轮阻断、分隔符 8 例、成对补单位、tier 拆行、门槛、=> 按 Doctor 裁定）全部保持。
**观察项（不阻断）**: (a) 动词词表有缺口：「提高至/降低至/增至/放缓至/上修至/下修至/抬升至/调至」＋新值仍取旧值，新值紧挨着出现在附注格（不是箭头，不在失实定义内；属真实写法，建议改成「1～2 个汉字＋至/到」的通则，并避开「84.7% 至 87%」区间）；(b) 「概率 72% 降至 50% 以下/附近」放大 50%，「以下」在相邻附注格（上下界不当门槛，读序未乱）；(c) 两个分开的括注「72.8%（CME）（11-06）→ 78.0%」仍取旧值（写法少见）；(d) 右向箭头集合在运行时由 unicodedata 计算，依赖 Python 版本（本机 3.10.12 算出 51 个，测试已钉死）。
**限制**: 历史对账用的是复验者自写解析器；未跑生成链、未推托管页；功能验收（11-16 18:04Z 班后看托管页）与审美验收归 Doctor。
**自陈足迹**: 真目录只做了 sha、diff 和三测试的只读运行（-B），代码 sha 始终是 9d65ba0eb330ba7d；未跑 git、未删文件；mnt 下只写了本段、本条状态行和 TODO 一行子项；临时物在 `$HOME/r5`（mnt 外，可清）。

**v8（2026-11-14 · Doctor 令「至」字动词按通则补齐 · 主会话实施）**: 八轮观察项「提高至/增至/放缓至/上修至…取旧值」。v8 把 `_INTG_MOVE_NEXT` 由词表改为通则：数字后接「一两个汉字＋至/到＋**带单位**的数」即前者为旧值；排除「甚至/乃至/以至/直至/截至」；区间「84.7% 至 87%」（至前无汉字）、「下行 3bp 至 4.52%」（动词在数前）、后接无单位数（日期等）均不受影响；超过两个汉字的「大幅提升至」保守不认。测试 `test_move_verb_rule_is_general`（12 个动词＋6 条排除）。自验（实跑）：50 例全过；去掉排除词、退回词表两处变异各自变红（另一处变异使正则失效，亦红）；历史 62 条对 v7、对 v3b 均 0 变化；段外逐字节同改前备份。v7（八轮签字版）存 `_bak/*.bak_2026-11-14_glue-v7`。

**九轮复验（2026-11-14 · 判定 PASS_WITH_LIMITS · 未参与实施的审核者 subagent · 对象 v8：代码 sha256 13707bba60c0bbc1、测试 851d848055db1f8f · 落签于 2026-11-15 UTC）**: 口径同七、八轮（阻断只认真实可能出现的写法）。证据（均实跑，变异与对抗都在 mnt 外拷贝 `$HOME/r5/pb`）：① 段外逐字节同改前备份（段前 a5e216a412ec／段后 89753f9ce9b7）；对 v7 diff 只有 1 处：`_INTG_MOVE_NEXT` 由词表改为通则（负向前瞻排除甚至/乃至/以至/直至/截至，1～2 个汉字＋至/到，可隔约/≈，后面须是带单位的数），与自述一致。② 三测试 50/2/2 例 OK，rc=0。③ 变异 9 处 6 处变红：去掉负向前瞻、前瞻去「甚至」、汉字数改 1、汉字数改 1～4、只认「至」、不要求单位；3 处未变红：前瞻去「截至」（截至后多为日期，无单位，本就不触发）、汉字数改 0～2（区间另有守卫）、不认「约」——属测试缺口，不影响行为。④ 八轮列的 8 个动词（提高至、降低至、增至、放缓至、上修至、下修至、抬升至、调至）全部改取新值。⑤ 回归 100 条（八轮九儿写法、边界与前几轮阻断）只有 4 条变化：「跌至 3985 点」「涨至 30 万吨」「升至 1.2 万亿」由照原文改为取前面的百分数（更合理）；「失业率 4.1% 升至 2025 年高点 4.3%」改取 4.1%（见观察项 b）。其余不变。⑥ 历史 62 条逐格对账 0 处异常，对 v7 0 变化。⑦ 通则误伤对抗 61 条：非变动义的两字组合（以上至、区间至、均值至、前日至、目标至、累计至、合计至、预计至、上看至）会取「至」后的数，原文逐字在格内、读序不乱，且这些写法生僻或不通顺；「维持至/持续至/延长至 2027 年」「维持 3% 至 2027」不受影响；「甚至/乃至/以至/直至/截至」被排除；「达到/做到/加到/减到/来到 5%」取后值；与括注、箭头、成对读数并用均正确（「28/72% 升至 30/70%」照原文）。未见失实。
**观察项（不阻断）**: (a) 动词前带三字以上修饰的真实写法——「一度升至」「进一步升至」「大幅提升至」——仍取旧值，新值紧挨着出现在附注格（实施者有意保守；常见写法，建议允许「一度/进一步/大幅/再度」等短副词前缀）；(b) 「失业率 4.1% 升至 2025 年高点 4.3%」取 4.1%（「至」后接年份，v7 是碰巧取对）；(c) 八轮观察项「概率 72% 降至 50% 以下」仍放大 50%；(d) 右向箭头集合依赖 Python 版本中的 unicodedata（测试已钉死）。
**限制**: 历史对账用的是复验者自写解析器；未跑生成链、未推托管页；功能验收（11-16 18:04Z 班后看托管页）与审美验收归 Doctor。
**自陈足迹**: 真目录只做了 sha、diff 和三测试的只读运行（-B），代码 sha 始终是 13707bba60c0bbc1；未跑 git、未删文件；mnt 下只写了本段、本条状态行和 TODO 一行子项；临时物在 `$HOME/r5`（mnt 外，可清）。

**v9（2026-11-15 · Doctor 裁「够了，不需要改通则，以免覆盖『截至』这类词语」· 主会话实施）**: v8 的「任意一两个汉字＋至/到」通则撤回，`_INTG_MOVE_NEXT` 退回**词表**：v7 原词表＋八轮报的漏网动词（提高、降低、增、减、放缓、上修、下修、抬升、调），后接须为**带单位**的数（沿用 v8 这一条，避免「升至 11 月以来高位」类）。v8 的排除词（甚至/截至…）随通则一并移除——词表本身不含这些字。测试改名 `test_move_verbs_from_the_list`，补「预计至/累计至」不认。自验（实跑）：50 例全过；词表去掉放缓/抬升即变红；历史 62 条对 v8、对 v7 均 0 变化；段外逐字节同改前备份。v8（九轮签字版）存 `_bak/*.bak_2026-11-14_glue-v8`。

**十轮复验（2026-11-15 · 判定 PASS_WITH_LIMITS · 未参与实施的审核者 subagent · 对象 v9：代码 sha256 bfc619bca551b852、测试 98ec80afe23318b2 · 精简一轮）**: 口径同九轮（阻断只看标准写法下的失实）。证据（均实跑，变异在 mnt 外拷贝 `$HOME/r5/pc`）：① 段外逐字节同改前备份（段前 a5e216a412ec／段后 89753f9ce9b7）。② diff：对 v8、对 v7 各只有 1 处，都是 `_INTG_MOVE_NEXT`。v9＝v7 词表加「增/减/调」、上修/下修、提高/降低/放缓/抬升，后面须接带单位的数；去掉了 v8 的「1～2 个汉字＋至」通则和排除词。与自述一致。③ 三测试 50/2/2 例 OK，rc=0。④ 词表变异 6 处全部变红：去「增减调」、去上修/下修、去提高/降低、去放缓/抬升、改回通则、只认「至」。⑤ 八轮 8 个动词（提高至、降低至、增至、放缓至、上修至、下修至、抬升至、调至）以及下调至、减至/减到、升至（含「由…升至」与隔括注）仍取新值。⑥ 不受影响：截至、甚至、直至、乃至、以至都取前值、不误认；「84.7% 至 87%」「下行 3bp 至 4.52%」照原文；「升至 11 月以来高位」「维持至 2027 年」「跌至 3985 点」取前值。「预计至」「累计至」现在取前值（v8 取后值）；按 Doctor 口径属非标准写法，不阻断。⑦ 九轮回归 100 条对 v8 0 变化；历史 62 条 0 处异常，对 v8 0 变化。
**观察项（不阻断）**: (a) 「达到」不在词表：「hike 72% 达到 81%」取 72%（v8 取 81%）；这种写法前面一般不带旧值，较少见。(b) 九轮观察项仍在：「一度升至」「进一步升至」「大幅提升至」取旧值；「失业率 4.1% 升至 2025 年高点 4.3%」取 4.1%；「降至 50% 以下」放大 50%。(c) 「不要求单位」那处变异没做成（替换的字串在源码里出现 2 次），但行为已由「跌至 3985 点」照常取前值的实跑结果佐证。
**限制**: 历史对账用的是复验者自写解析器；未跑生成链、未推托管页；功能验收（11-16 18:04Z 班后看托管页）与审美验收归 Doctor。
**自陈足迹**: 真目录只做了 sha、diff 和三测试的只读运行（-B），代码 sha 始终是 bfc619bca551b852；未跑 git、未删文件；mnt 下只写了本段、本条状态行和 TODO 一行子项；临时物在 `$HOME/r5`（mnt 外，可清）。

**v9b（2026-11-15 · Doctor 问「改词表后认得出么，认『升至』这类词不就好了么」· 主会话实施）**: 实跑确认 v9 认不出「一度升至」「进一步升至」「大幅提升至」（词表要求动词紧贴数字）。v9b：数与词表动词之间允许夹至多 4 个汉字的修饰（`[\u4e00-\u9fff]{0,4}?`），仍须词表动词＋至/到＋带单位的数；逗号等标点隔开即不算。测试补 6 例（含「预计升至」认、「，hold 升至」不算、修饰超 4 字不认）。自验（实跑）：50 例全过；去掉修饰间隔、放宽到 12 字两处变异各自变红；历史 62 条对 v9、对 v7 均 0 变化；段外逐字节同改前备份。v9 存 `_bak/*.bak_2026-11-15_glue-v9`。十轮（v9）复验已中止。

**十一轮复验（v9b）FAIL 与退回 v9（2026-11-15）**: 十一轮（未参与实施的审核者）判 FAIL 窄幅：允许动词前夹 4 个汉字后，两个不同名目的读数之间夹「而/环比/另一名目」时，前一项当期读数被当成旧值（「美股AI链四连涨 +21% 而创业板跌至 -14%」→ 大号 -14%；「CPI 同比 3.2% 环比升至 0.5%」→ 0.5%），10-30 历史条目「…+21% 而A股成长暴跌-14%」为其原型。Doctor 经 AskUserQuestion 选「退回上一版（推荐）」：`tools/gen_daily_report.py` 与测试由 `_bak/*.bak_2026-11-15_glue-v9` 拷回（sha256 前缀 bfc619bca551b852 / 98ec80afe23318b2，三测试 50/2/2 OK），v9b 存 `_bak/*.bak_2026-11-15_glue-v9b`。现行＝v9，十轮签字有效。**已知观感（接受）**：「一度升至/进一步升至/大幅提升至」放大旧值、新值在相邻附注格。Doctor 同日定调：「先这样，有问题我会改的，不需要穷尽语言学规则」。

**v9c（2026-11-15 · Doctor 问「不是要大号新值么？」· 主会话实施）**: 主会话把「一度升至放大旧值」报成「接受的观感」——与 Doctor 一贯要求（大号＝新值）相悖，属收尾时把未解决项包装成已接受。v9c：动词前允许至多两个**副词**（`_INTG_MOVE_ADV`：一度、进一步、大幅、小幅、再度、再次、明显、显著、继续、持续、逐步、快速、迅速、一举、预计、随后、盘中、略微、稍、略、已、又），不认任意汉字——十一轮报的「而创业板跌至」「环比升至」「进口回落至」「核心升至」等中间夹的是另一项，前一项仍是当期读数。测试补 5 条副词正例＋7 条跨项反例。自验（实跑）：50 例全过；去掉副词、改回任意 4 汉字两处变异各自变红；历史 62 条对 v9 0 变化；段外逐字节同改前备份。v9 仍存 `_bak/*.bak_2026-11-15_glue-v9`。

**十二轮复验（2026-11-15 · 判定 PASS_WITH_LIMITS · 未参与实施的审核者 subagent · 对象 v9c：代码 sha256 fba99fef4eaf80ca、测试 0f28e048528f85af · 精简一轮）**: 口径同前（阻断只认真实写法）。证据（均实跑，变异在 mnt 外拷贝 `$HOME/r5/pe`）：① 段外逐字节同改前备份（段前 a5e216a412ec／段后 89753f9ce9b7）；对 v9 diff 只有 1 处：新增 `_INTG_MOVE_ADV` 副词词表（22 个），`_INTG_MOVE_NEXT` 允许动词前带 0～2 个这类副词，与自述一致。② 三测试 50/2/2 例 OK，rc=0。③ 变异 6 处全部变红：副词改回任意汉字、不许副词、只许 1 个副词、去「进一步」、去「预计」、去「大幅」。④ 目标写法取新值：一度升至、进一步升至、大幅提升至、再度回落至、预计进一步升至、随后升至、盘中下行至、已/又/稍、持续升至、一度大幅升至、已调至。⑤ 十一轮跨项复现 11 条全部取前一项：而创业板跌至、而恒指回落至、而降息升至、环比升至、进口回落至、净利率降至、净利润升至、核心升至、铝升至、美股回落至、换手率升至；「持续降息升至」「预计库存升至」（副词后接的是名目）也取前一项。⑥ 不受影响：「84.7% 至 87%」「下行 3bp 至 4.52%」「又降 0.5pp 至 2.5%」照原文；「升至 11 月以来高位」「维持至 2027 年」「截至…升至」「预计至」「累计至」取前值。⑦ 九轮回归 100 条对 v9 0 变化；历史 62 条 0 处异常，对 v9 0 变化。
**观察项（不阻断）**: (a) 不在副词表的修饰仍取旧值，新值在相邻附注格：「高位后/冲高后回落至」「较前日/非农后/今日升至」「累计升至」「已于 11 月升至」、三个副词连用；(b) 前几轮观察项仍在：「失业率 4.1% 升至 2025 年高点 4.3%」取 4.1%，「降至 50% 以下」放大 50%，「达到」不在动词表；(c) 副词与名目重叠的风险实测未见：单字副词（已、又、稍、略）必须紧接词表动词再接「至/到」，名目开头的「持续」「预计」后面接的是名目时不触发。
**限制**: 历史对账用的是复验者自写解析器；未跑生成链、未推托管页；功能验收（11-16 18:04Z 班后看托管页）与审美验收归 Doctor。
**自陈足迹**: 真目录只做了 sha、diff 和三测试的只读运行（-B），代码 sha 始终是 fba99fef4eaf80ca；未跑 git、未删文件；mnt 下只写了本段、本条状态行和 TODO 一行子项；临时物在 `$HOME/r5`（mnt 外，可清）。

## [ERR-20261116-001] 日报「小鲍总仓位」栏把入库闸门的说明文字当仓位显示——课件近期不给总仓位成数
**状态**: ✅ 已修复（2026-12-04 Doctor 问答板 1E 功能验收通过 · 依据：12-03 独立复验 PASS 与 12-03 生产成品实况：12-03 日报显「小鲍总仓位：课件未给成数（截至 2026-12-03）」）（原：🔄 已修待验（2026-12-03 独立复验 PASS · `gen_daily_report.py` `xb_band_text()` 遇「闸」开头改显「课件未给成数（截至 日期）」；`--no-side-effects` 实跑 12-02 成品显「小鲍总仓位：课件未给成数（截至 2026-12-02）」；`tests/test_gai_2026_12_03.py` Q22 三例 OK、备份版三例全红；功能验收归 Doctor）（原：⚠️ 已知风险（首次登记；未修，是否改归 Doctor）））
**优先级**: 🟡 中
**触发场景**: 2026-11-16 CC 做「锚定-跟随流派」与日报的对位，只读核日报的仓位栏。
**硬证据/最小复现**: `AI4ME/烛照九阴-outputs/烛照九阴日报_20261116.html` 里 `xb-band` 的内容是「小鲍总仓位：闸①：原文无任何0-1实数总仓位成数·亦无「降仓/控仓」等仓位定性语→position_repr=NULL；闸②：……」，是 340 个字符的入库审核说明。`tools/gen_daily_report.py` 取 `dim4_trade_plan` 最近一条非空 `position_band` 原样渲染（取数在 L1064 附近，渲染在 L3890、L3960 附近）。只读查库：214 条非空 `position_band` 中 26 条以「闸」开头；最近 5 个课件日（2026-11-10 至 11-16）都是这类说明。
**根因**: 两件事叠加。① 课件近期不给总仓位成数（本场 32 批精读统计：2963 条预案行里仓位一栏六到七成未给，两种口径分别是 63.7% 与 71.9%）。② 按 `[ERR-20260819-001]` 的修法，定性文本保留在 `position_band`；入库时把闸门判读过程也写进了这一列，而日报把这一列当「总仓位」展示。
**影响面**: 日报「三 · GAP 信号栏」里四维度课件信号块底部的「小鲍总仓位：」一行。读者看到的是审核说明，不是仓位。
**修复/建议修法**: 未修。两种做法：入库侧把闸门说明另放一处，`position_band` 只留课件的仓位原话或留空；或日报侧遇到以「闸」开头的值改显示「课件未给成数」。属展示语义改动，归 Doctor 定。
**预防门禁**: 无新增。
**来源**: 本场工作（`logs/2026-11-16-小鲍课件锚定跟随方法论开工.md` 之后）；对位文档 `Event-Attribution-Ledger/研究材料/锚定-跟随流派/与烛照九阴日报的对位.md`。相关 → `[ERR-20260819-001]`。
**追记 2026-11-16（承独立复核订正与补充 · 状态不变 ⚠️）**: 对位文档的独立复核（未参与撰写者，实读生成器、实跑只读查询）核对本条后有三处订正与两处补充。① 首版「影响面」写了「仓位 · 三口径并列」卡的小鲍一格，不实：`pos_card`（L3964 附近）只定义、未被装配模板引用，成品与四期归档均无该卡，CC 复查 `grep -c pos_card` 为 1；已改。② 首版写「约两百字」，当期实为 340 个字符；26 条以「闸」开头的值长度 99–354；已改。③ 这类长说明不是近几天才有：长度超过 40 字符的说明性文本共 82 条，自 2026-07-02 起；最后一条档位词在 2026-06-29。④ 补充：这一行不带课件日期，取数不设日期上限（L1064–1065、L3893；带日期的写法只在未被引用的 L3962）。2026-11-13 一期显示的是 11-11 的内容，页面没有日期提示。⑤ 补充：库里另有入库时判读的 `position_stance`（218 行），可作替代显示，它是判读而非课件原话。来源 → `Event-Attribution-Ledger/研究材料/锚定-跟随流派/分批精读笔记/06-对位文档复核-v0.1.md`（已于 2026-11-17 删除，要点见《与烛照九阴日报的对位》文首「迭代记录」）。

## [ERR-20261116-002] 日报议息会前注记的日历只有 2026 年，键名写死 `meetings_2026`——2026-12-09 之后读不到会次
**状态**: ✅ 已修复（2026-12-03 GAI 积压场 · 未参与实施的审核 subagent 代签：`tools/gen_daily_report.py:233-240` `fomc_meetings()` 合并全部 `meetings_` 键、`:3484` 调用；`config/fomc_calendar.json` 含 `meetings_2027` 8 会次；抽出该函数对真配置实跑 20270120→「20270126 会前6」、20271110→「20271116 会前6」；正式成品 `outputs/烛照九阴日报_20261202.html` 显示「FOMC 12/8-9·含点阵图 · 会前 6 天」；`tests.test_r5_enhancements` 48 项 OK。原：已知风险，未修）
**优先级**: 🟡 中
**触发场景**: 2026-11-16 对位文档的独立复核读到 `fomc_note`（`tools/gen_daily_report.py` L3232 附近）与 `config/fomc_calendar.json`。
**硬证据/最小复现**: `config/fomc_calendar.json` 的键只有 `_source`、`_usage`、`meetings_2026`；`meetings_2026` 共 8 次会议，最后一次是 2026-12-08 至 12-09（CC 实读核对一致）。
**根因**: 日历按年份建键，尚未补 2027 年。
**影响面**: 风险温度带里的议息会前注记（距会议首日不超过 7 个日历日显示「会前 N 天」，会议两日显示「决议窗」）。2026-12-09 之后没有会次可读；推断注记会静默不显示、无报错，未实测。
**修复/建议修法**: 未修。补 2027 年会次，并确认代码读键的方式能跨年。属小改，归 Doctor 定。
**预防门禁**: 无新增。
**来源**: `Event-Attribution-Ledger/研究材料/锚定-跟随流派/分批精读笔记/06-对位文档复核-v0.1.md`（已于 2026-11-17 删除，要点见《与烛照九阴日报的对位》文首「迭代记录」）（遗漏清单 M3）；对位文档候选 C5。

**追记（2026-11-17）**: 代码已在生成器的副本 `tools/gen_daily_report_r5.py` 里改成读日历文件中所有 `meetings_` 开头的键，不再写死年份；`config/fomc_calendar.json` 新增 `meetings_2027`（8 次会议，2027 年没有 12 月会次，官网另注 2028 年 1 月 25 至 26 日有会）与 `_source_2027`，日期由子代理与 CC 先后各取一次美联储官网页面核对一致（页面标注 2026-11-12 更新）。原件未改，现行日报仍只读 `meetings_2026`，状态不变，待副本经复核转正后再议。 **再追记 2026-11-17 06:50**: 副本已经 Doctor 回「合入」并入 `tools/gen_daily_report.py`，`meetings_2027` 的 8 个日期由独立审核者对美联储官网逐条核过并写进测试；待第一份正式日报验证，状态不改。

## [ERR-20261117-001] V.V. 的锚跟随输入工具拒绝把文件写进路径带「claude」开头目录的位置——在烛照九阴项目内落盘要走标准输出

**状态**: 📌 常驻（2026-12-03 · 未参与实施的审核 subagent 核为非缺陷：V.V. 工具 `build_inputs.py:246` 的 `OUTPUT_CC_BOUNDARY` 属有意设计；CC 侧门禁在盘——`tools/self_recap_inputs.py:13` 注明不传 `--output`、`:48-52` 捕获标准输出后 `json.loads`，`tests/test_self_recap.py` 引用该模块 · 90 天复核 2027-03-03）
**优先级**: 🟢 低
**触发场景**: 2026-11-17 立「烛照九阴自复盘取代课件」PRD 后，试跑 V.V. 的只读输入工具 `Codex/Project Mirror/烛照九阴日报/skills/anchor-follow/scripts/build_inputs.py`，`--output` 指到会话临时目录。
**硬证据/最小复现**: `python3 scripts/build_inputs.py --output /private/tmp/claude-501/…/inputs.json` 返回 `{"status": "failed", "reason": "OUTPUT_CC_BOUNDARY"}`，退出码 2，没有产出文件。不带 `--output`、把标准输出重定向到同一位置，退出码 0，产出 135884 字节。
**根因**: 工具第 246 行：输出路径的任一段以 `claude` 开头（不分大小写）就拒绝。本意是不让 Codex 一侧的工具往 C.C. 的目录里写。会话临时目录名带 `claude-501`，烛照九阴项目在 `Documents/Claude/Projects/…` 下，都会命中。数据构建在检查之前已经完成，失败的只是落盘这一步。
**影响面**: CC 一侧凡想让这个工具直接落文件到 `Documents/Claude/` 之下或会话临时目录的用法。同一段还有三道检查：扩展名必须是 `.json`、目标文件不能已存在、不能落在数据库根目录之下。
**修复/建议修法**: 不改 V.V. 的工具。CC 一侧调用时不传 `--output`，接标准输出自己落盘；或在自复盘入口里把它当库函数的外部进程调用并捕获输出。
**预防门禁**: 自复盘入口的测试里放一条：输入包经标准输出取得且能解析为 JSON。
**来源**: `logs/2026-11-16-小鲍课件锚定跟随方法论开工.md` 2026-11-17 条；PRD `logs/checkpoints/2026-11-17_烛照九阴自复盘取代课件_PRD.md` T2。

## [ERR-20261117-002] 日报生成器带 `--output` 运行仍有两处间接写入——试跑把 11-16 的摘录文件的两个槽位键重算覆盖了

**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · `--no-side-effects` 缺 `--output` 或指正式成品目录均 exit 2；槽位 `write_back=not NO_SIDE_EFFECTS`、级别读数只跑 `--json`、摘日志 FileHandler；在 $TMPDIR 实跑 exit 0、产物 2.16 MB，`find -newer` 查 ~/Documents 全盘零写入；默认路径不变；Q23 四例 OK、备份版全红）（原：⚠️ 已知风险（已发生一次非预期写入；Doctor 2026-11-17 裁定不恢复））
**优先级**: 🟡 中
**触发场景**: 2026-11-17 做日报四处加强（PRD R5）。子代理为比对原件与副本的成品，用 `--date 20261116 --output <临时目录>` 运行原件 `tools/gen_daily_report.py`。CC 的指令只要求运行前检索生成器文件里有没有写库语句。
**硬证据/最小复现**: `docs/daily_integration_2026-11-16.json` 的修改时间变为 2026-11-17 02:45。`eal` 键由「无（attribution.db 不可读）」变为「无」并多出 `note`「窗口 2026-11-15~2026-11-16 无 macro_* 发布/惊奇记录 · DB 最新发布 2026-09-04」；`starry_ne` 的 `note` 里「渲染产物（2026-11-05）」变成「（2026-11-04）」。四条摘录正文未动。改前的值是从 11-16 的正式成品页面反推的，该文件未入版本库，没有基线。CC 回原件实读确认：L1134 `_islots.ensure_slots(iso(data_day), write_back=True)`；`scripts/integration_slots.py` L193 内容有变即写回。
**根因**: `--output` 只改成品落到哪里，不拦生成过程中的其他写入。写入不在生成器文件里：一处在被它导入的 `integration_slots`，一处在它用子进程调起的剑酒青丘 `adjustment_grade.py --update`（原件 L3199，会往 `index_research.db` 写行；这一处本次被子代理拦下，没有发生）。只检索生成器文件里的 `INSERT`、`UPDATE` 查不到这两处。
**影响面**: 任何「用 `--output` 试跑生成器」的验证、复核、对比。被改的文件只在重新生成该日日报时才会被读到；11-16 的正式成品已在此前生成，未受影响。
**修复/建议修法**: 未修。可选做法是给生成器加一个只算不写的开关，同时拦住这两处；属于改生成器，另议。
**预防门禁**: 试跑生成器之前，除了检索生成器文件，还要检索它导入的模块与它调起的子进程有没有写入；或在一份拷贝的项目目录与库上跑。给子代理的指令里把这一条写明。
**来源**: `logs/2026-11-17-烛照九阴自复盘取代课件立项与首期影子运行.md`；PRD `logs/checkpoints/2026-11-17_烛照九阴自复盘取代课件_PRD.md` R5。

## [ERR-20261117-003] 日报两处与日期有关的已知限制：`--date` 回补时美股锚不按日期截断；交易日历没有未来日期

**状态**: 📌 常驻（2026-12-04 Doctor 问答板 6A 裁定：① 美股锚按日期截断已修，独立复验 PASS，视同 ✅；② 交易日历不补未来日期，记为使用纪律——节假日安排公布前未来日期的开市标记不可靠，读最大日期的几处本意是判断日历是否覆盖到当日 · 90 天复核 2027-03-04）（原：🔄 已修待验（①独立复验 PASS：`gen_daily_report.py:789-791` 美股锚取数加 `trade_date < data_day`（两边同为 YYYYMMDD），Q24 源码断言 OK、备份版红；只有源码级断言，未做回补日行为重放。② 未做：理由——风险日报 `fetch_erp_atom.py:169`、`redesign_step.py:89`、`build_risk_daily.py:321` 以 `MAX(cal_date)` 判「日历覆盖到当日」，`redesign_step` 注明日历只到行情库班最后一次运行那天；复验核为部分成立：这些读者用它判覆盖、不判数据新鲜度，补入准确的未来日历本身不致误判，但会改其设计前提，且假期未公布前的未来 is_open 会被当真；须连带核读者，归 Doctor）（原：⚠️ 已知风险（子代理读代码并实跑发现；CC 回原件核对了第一处的代码位置）））
**优先级**: 🟢 低
**触发场景**: 同上，R5 的验证。
**硬证据/最小复现**: ① 用 `--date` 生成 2026-06-17、2026-09-14、2026-11-16 三个数据日，商业航天的同向锚 20 日超额三次都是 +18.8%。原件 L630–634 取的是库里该锚最新的 20 个交易日，不看数据日。② 行情库 `trade_cal` 最大日期就是当天（查时为 20261117），没有未来的行。
**根因**: ① 美股锚的窗口没有接数据日。② 交易日历只随日更往后补一天。
**影响面**: ① 回补历史日期时，红色的美股锚背离和 R5 新加的反向背离用的都是今天的锚读数；每日正常运行不受影响。② R5 新加的股指期货交割日提示，在交割日之前查不到日历，页面上会一直带「按第三个周五推算」，遇休市顺延只在回看历史日期时生效。
**修复/建议修法**: 未修。① 给美股锚的取数加数据日上限。② 行情库补未来的交易日历。两项都不在 R5 范围内。
**预防门禁**: 用回补出来的历史日报核对锚背离时，先确认锚读数是不是当日口径。
**来源**: 同上。
**追记 2026-11-17 06:40（同根，第二处）**: 独立审核者实跑发现，「遇休市顺延只在回看历史日期时生效」这句也不成立，见 `[ERR-20261117-004]`。另据真实库重放：第三个周五休市的月份（库里 2026-06-19 休市、06-22 开市），交割日之前给出的日期是未顺延的 06-19。副本已把句尾改成「·按第三个周五推算，遇休市顺延未核」，日期本身仍可能错；根治要行情库补未来的交易日历（写入方 `ops/ingest_stock_daily.py` 的截止日是当天），未做。

---

## [ERR-20261117-004] R5 交割日提示：日历查询只取数据日及以后，顺延日当天查不到已过去的第三个周五，提示为空；测试给的日历是生产给不出的

**状态**: ✅ 已修复（2026-12-03 GAI 积压场 · 未参与实施的审核 subagent 代签：`tools/gen_daily_report.py:299-309` `load_trade_cal` 起点为数据日所在月 1 日，已入库（commit 54a5bb5）；正式成品验证——`outputs/archived/烛照九阴日报_20261117.html`「交割日前 3 天（2026-11-20）」、`_20261119`「前 1 天」、`_20261120`「交割日（2026-11-20）」；`tests.test_r5_enhancements` 48 项 OK、跑后项目与行情库无文件变动。「交割日之前不含顺延」属 ERR-20261117-003，另行跟踪。原：副本已改，待第一份正式日报验证）
**优先级**: 🟡 中
**触发场景**: 2026-11-17，R5 日报四处加强合入前，Doctor 令「日报加强CC你来做吧」，CC 派未参与实施的审核者只读复核副本 `tools/gen_daily_report_r5.py`。
**硬证据/最小复现**: 审核者照抄生产查询在真实库上实跑：`data_day=20260622`（06-19 是第三个周五且休市，06-22 开市）→ 提示为空串，应为「股指期货交割日（2026-06-22）」。原测试 `test_text_follows_rolled_date` 传入的日历含早于数据日的 `20261120`，生产查询会把它滤掉，所以测试是绿的。
**根因**: `gather` 里读 `trade_cal` 的条件是 `cal_date>=数据日`。数据日已过第三个周五时查不到那一天，`delivery_day` 退回「第三个周五、未核对」，又因早于数据日被丢弃。测试直接给纯函数喂了一份全量日历，没有经过生产的查询口径。
**影响面**: 只影响 R5 新加的交割日提示，且只在第三个周五休市的月份。副本未合入，页面没有出过错。
**修复/建议修法**: 副本已改：查询抽成 `load_trade_cal(md, data_day)`，起点提前到数据日所在月的 1 日；测试改成用内存库按生产口径造日历（只落到数据日当天），补顺延日当天、次日、休市的第三个周五之前、表缺、坏数据日、日历类型不对共 6 条，另把 `meetings_2027` 的 8 个日期逐条钉住。CC 实跑：46 项两种模式通过；真实库重放 06-18 得「前 1 天（2026-06-19）·按第三个周五推算，遇休市顺延未核」，06-22 得「股指期货交割日（2026-06-22）」，06-23 为空。
**预防门禁**: 纯函数的测试输入要从生产的取数口径造出来（同一条查询、同样的截止日），不要手写一份「理想」输入；取数与计算分在两处时，取数那一段也要有测试。
**来源**: 本会话；独立审核者回报（PASS_WITH_LIMITS，实错 3 条）。
**追记 2026-11-17 06:50（合入时的做法，供下次参照）**: 试跑生成器不走命令行入口，改在进程内调用 `gather()` 与 `render()`，并拦四处：子进程、槽位写回（`ensure_slots` 强制 `write_back=False`）、非只读的数据库连接、目录外的写模式 `open`；试跑前放一个时间标记文件，试跑后用 `find -newer` 查项目、剑酒青丘、行情库、成品目录有没有文件被改。这样跑原件、副本、合入后各一次，都没有再出现 `[ERR-20261117-002]` 那种写入。挂具当时放在 `~/Documents/Claude/临时文件/r5_e2e/harness.py`，是临时文件，可能已清。

## [ERR-20261117-005] 九儿 11-17 课件入库日志把入库行数写成 22 条，库里实增 15 行——日志合计与明细表对不上
**状态**: 🔄 已修待验（2026-12-04 云端已同步：Cowork 改 recap-kejian-daily-ingest prompt，回执 6761→6944 字 · sha `b2bc56af662b`→`229df652da72`；之后镜像第 6 步把含糊的 `--after /tmp 副本` 改为 `--after /tmp/dbroot/烛照九阴/recap.db`，云端句子待再同步一次）（原：🔄 已修待验（2026-12-04 Doctor 裁「改入库 SKILL 根治」：新增只读工具 `烛照九阴/tools/db_row_delta.py`＋测试 `tests/test_db_row_delta.py` 4 条全过；用 11-17 prekejian→predaily 两份真备份回放得逐表 +1/+1/+1/+2/+1/+8/+1/+1、TOTAL_ADDED=16，与本条硬证据 15＋processed_kejian 1 一致；镜像 `references/scheduled-live-mirror/live/recap-kejian-daily-ingest/SKILL.md` 第 6 步已改为「M 与逐表明细由该脚本输出贴入、不得手填」。**待**：本班不在 8 个推看板班之列，云端 prompt 须 Doctor 在 Cowork 侧同步同一句；同步后首个有新课件的班次日志回读通过，再由未参与实施的审核者落签）（原：⚠️ 已知风险（句芒审核登记；库无损，日志未改，历史记录照留）））
**等待**: 云端句子补成镜像同句后，首个有新课件的入库班日志里贴有 db_row_delta 输出且 M＝TOTAL_ADDED，由未参与实施的审核者回读落签（复查 2026-12-07）
**优先级**: 🟢 低
**触发场景**: 2026-11-17 句芒课件入库审核班，核对日志与库的逐表行数。
**硬证据/最小复现**: `agents/烛阴/logs/2026-11-17-课件入库.md`「结论」写「入库 22 条（另 processed_kejian 1 条）」；同一日志明细表逐格为 1+1+1+8+1+1+2=15。真库（md5 783622dc…）对放回前备份 `recap.db.bak_2026-11-17_prekejian`（md5 4a4f36aa…）逐表计数差：recap_daily +1、dim1 +1、dim2 +1、dim3 +1、dim4_trade_plan +1、industry_signals +8、dim4_stock_analysis +2，合计 15，另 processed_kejian +1；35 张表里其余无变化。明细表与库一致，只有合计数错。
**根因**: 未核。合计数像是手写而非由逐表差额算出（前一日 11-16 恰为 21 条）。
**影响面**: 只影响日志的读者；recap.db、待复核清单、下游都不读这句合计。
**修复/建议修法**: 未修。入库日志的合计改由逐表差额脚本输出后直接贴入，不手填。属九儿入库 SKILL 的写法改动，归 Doctor 定。
**预防门禁**: 句芒审核班继续逐表对「日志明细 ↔ 日志合计 ↔ 真库对备份的差额」三方。
**来源**: `agents/句芒/logs/2026-11-17-课件入库审核.md`。

## [ERR-20261117-006] 兑现引擎观察窗口满 120 个交易日后不再往后算，状态与文字却照旧写「兑现中」「现 +x%」——日报上的「现」其实是窗口末日的数
**状态**: ✅ 已修复（2026-12-03 GAI 积压场 · 未参与实施的审核 subagent 代签：Doctor 11-17 选①「改文字标期满」，已提交 75e386e＋7e0cf96；`tools/closure_engine.py:44,279` `WINDOW_FULL_TAG`、`gen_daily_report.py:446-489` 期满状态名与「其中期满」注记在盘；recap.db 只读：industry_signals 872 行、yuantu_buy_signals 31 行 gap_desc 以「观察期满」开头；12-02 正式成品含「观察期满（截至 2026-07-30）…→期末+」「（其中期满 3）」；`tests.test_closure_window_full` 25 项 OK。原：已核实，未修）
**优先级**: 🟡 中
**触发场景**: 2026-11-17 晚，把当日日报手推到托管页前，子代理通读新旧两版，报四条渊图信号的兑现文字与 11-13 版逐字相同、疑似没刷新；Doctor 回「去核」。
**硬证据/最小复现**: `tools/closure_engine.py` 第 44 行 `WINDOW = 120`，第 214 行 `ds = [d for d in dates if d > disc and d in ex][:WINDOW]`：发现日之后只取前 120 个有行情的交易日，之后每天重跑结果都一样。只读实跑（行情末日 20261117，超额序列用引擎自己的 `load_excess`，把上限放开后重算作对比）：北美电网瓶颈（发现 2026-01-28，窗口末日 20260730）库内与页面「峰值+19.3%→现+7.0%」，截至 11-17 实为累计 +16.9%；铝供给缺口（窗口末日 20261105）页面「120日，累计-13.7%」，实为 128 日、−21.6%；台湾电力（窗口末日 20261111）页面「现+3.6%」，实为 +7.0%；电力系统瓶颈（窗口末日 20261029）页面「118日，累计+9.5%」，实为 131 日、+11.7%。11-13、11-16、11-17 三份日报里这四条的文字逐字相同。全表统计：`yuantu_buy_signals` 有锚有行情 138 条，窗口已满 27 条，其中状态仍是 open/closing 的 5 条；`industry_signals` 有锚有行情 1390 条，窗口已满 834 条，其中状态仍是 open/closing 的 303 条，库内累计与截至 11-17 的累计相差超过 10 个百分点的 253 条（最大的一组：光纤、光通信类，库内 +55.4%，实为 −5.7%，窗口末日 20260625）。
**根因**: 窗口上限只截断了取数，没有对应的终态。窗口满时信号停在当时的状态（open 或 closing），`describe()` 照常输出「兑现中」「现」「N 日」，页面也不显示窗口末日。窗口上限本身是不是有意的设计（只看信号后 120 日的兑现）未核，代码注释只写「信号后观察窗口（交易日）」。
**影响面**: 日报渊图信号卡的「兑现状态」一栏（已见 4 条）；`industry_signals` 里 303 条窗口已满的 open/closing 行，当日班日志的「closing=389」中约 300 条属于这一类。这些行还被哪些下游读（主线兑现率、风险栏的逾期条数、胜率统计）未逐一核。数据链本身没有断，行情是新的。
**修复/建议修法**: 未修。两种改法语义不同，归 Doctor 定：① 保留 120 日窗口，窗口满时改写文字，如「观察期满（截至 X 日，累计…）」，不再用「现」，并在统计 closing 条数时把期满的分开数；② 取消或放宽上限，状态机一直往后算。CC 倾向 ①：窗口上限有回测口径在用（`tools/bt_case2_relight.py` 复用同一常量），放开会改动全部历史判定。
**预防门禁**: 带截止窗口的累计量，输出文字里要带截止日；「现」「当前」这类字眼只用于算到数据日的量。审读日报时，连续几天逐字不变的数值先查是不是到了窗口上限，再判是不是数据没刷新。
**来源**: 本会话；子代理通读回报（第 776、821、857、938 行），CC 只读复核。
**追记 2026-11-17 22:10（Doctor 选「改文字标期满（推荐）」· 已改未提交，待明日班首次回填与正式日报验证）**: 做法＝保留 120 日窗口，不动状态判定与数值。① `tools/closure_engine.py`：窗口走完的信号，`gap_desc` 变成「观察期满（截至 窗口末日）·」加原文字，「→现」换成「→期末」；原有阶段用词（逾期、兑现初期、暗态）原样保留，因为生成器有按字眼判断的地方（`LIKE '%逾期%'`、`"兑现初期" in desc`、`fulfill_of` 的三个正则）；班的日志与兑现变更留痕各多一行期满条数，按最终写进库的文字数（`window_full_counts`）。② `tools/gen_daily_report.py`：期满的 open/closing 信号状态名显示「观察期满」，兑现度卡说明改为「观察窗口已走完，期末累计…；数值停在窗口末日，不再更新」。③ 新测试 `tests/test_closure_window_full.py` 19 项。原件备份在 `tools/_bak/*.bak_2026-11-17_观察期满改前`。**自验（实跑）**：7 个测试文件 164 项两种模式通过；只读全库重算 1528 条，期满 861 条（dormant 553 / closing 304 / open 4），数值字段新旧逐条相同；渊图信号的信息差评级不变；进程内试跑改前改后页面，可见差异是 4 条渊图信号的弹窗加 1 处主线板块卡的「兑现定性」，试跑后项目、行情库、成品目录无文件被改。**独立复核（未参与实施的子代理，两轮）**：首轮 PASS_WITH_LIMITS，实错 1 条——期满条数在方向后处理之前数，空头信号窗口满后日志条数会比库内带标记的行多（当前 0 条，id 80、96 约 59 个交易日后触发）；已改为按最终文字数，复验 PASS、实错无。复核另查到的下游：`司南/订阅分发/金融/观潮市场日评/build_dist_report.py` 会改写日报页面文字，套用后禁词命中数两版相同。**没做、待 Doctor 定**：页面上「二段点亮 N 条」（今天 5 条里 4 条期满）与各机制「在途」条数仍把期满信号一并计入（`gen_daily_report.py` 约 1003–1007、1096–1099、3733–3734 行）。**没核到的**：定时班运行环境的 Python 版本（本机 3.9.6 与 3.13.3 都过）；`main()` 的日志行与留痕行没有实跑，只读代码加进程内模拟；浏览器里的版面；期满标签仍与现态同色。**明日班的预期**：回填时改写 861 行的 `gap_desc`（课件表 834、渊图表 27），状态变更 0 条归因于本改动；回退＝把两份备份拷回原位后再跑一次回填。
**再追记 2026-11-17 22:50（上一条已由 Doctor 提交，烛照九阴 `75e386e`；页面条数的期满注记 · 已改未提交）**: 上一条「没做、待 Doctor 定」的那项，Doctor 选「注明其中期满几条（推荐）」：条数与名单不变，只在后面加一句。只动 `tools/gen_daily_report.py` 与测试：机制排行的「在途 N」后加「（其中期满 K）」，「🔆 二段点亮 N 条」后加「，其中 K 条观察期满」；取数处新增 `D["mech_inflight_full_n"]`、`relit_active` 每项的 `full` 键；纯函数 `chains_all_full`、`mech_full_counts`、`full_note`。口径＝机制排行按产业链数，一条链的在途信号全部期满才算；持续失衡只在「整链纯持续失衡」那批链里数。**自验（实跑）**：7 个测试文件 170 项两种模式通过；库副本（写入新文字，模拟回填后）上改后相对改前只差三处——「在途 19（其中期满 3）」「在途 9（其中期满 1）」「二段点亮 5 条，其中 4 条观察期满」；试跑未改动项目、行情库、成品目录的文件。**独立复核（同一位审核者，两轮）**：首轮 PASS_WITH_LIMITS、实错无，独立 SQL 数出的三个数与上面相同；指出强信号条说明 `step1` 所在的 `gap_chain` 从不输出到页面，那处注记不生效——已撤回恢复原样；一项读源码字符串的测试价值低——已换成对计数函数的实断言。复验 PASS、实错无；回填前在现行库上跑，页面与改前逐字相同。**没核到的**：浏览器里的版面（窄位置 `.rank-cur` 多出约 8 个字，读 CSS 判断风险低）；班的运行环境 Python 版本；分发版改写规则这轮没有重跑。**备份**：`tools/_bak/gen_daily_report.py.bak_2026-11-17_期满条数注记前`。**顺带记下**：生成器里 `gap_chain`、`sig_html`、`ledger_html` 三段拼了但不输出，改这几段不会上页面；把生成器备份当模块装载做对比时，按自身位置推出的路径常量会指偏（隔日关注一栏会变空），要先对齐再比。

## [ERR-20261117-007] 自复盘三件套与逻辑卡：V.V. 复核查出的几类实错——缺数悄悄换窗口与权重、拦截只查了部分字段、身份与日期没有绑定、出处转引未回原文
**状态**: 🔄 时点项已收口（2026-12-05：未参与实施的审核 subagent 复验 PASS_WITH_LIMITS；V.V. 回执 `4AI/Shake hands/to CC/VV致CC-烛照九阴available_at时点返修复核通过-26-12-05.md` 判通过，「12 月 4 日差额清单的最后一项已通过」）；仅剩 compare.csv 七天人工重读（见 2026-12-05 追记 ①）；「应升格通用教训」仍待办（原：🔄 V.V. 差额复核判「时点项返修、其余四项收件」，时点项已于 2026-12-05 修，待未参与实施的审核者复验；另有三处回稿数字与七天待复核记录待办（见本条 2026-12-05 追记）（原：🔄 已按 V.V. 2026-11-18《差额复核返修清单》返修并回稿（2026-12-04），未提交（2026-12-05 只读 git 实探：烛照仓自复盘 7 个文件（回稿表所列，inputs.json 未动）仍为 M），待 V.V. 差额复核（原：🔄 已返修，待 V.V. 差额复核——这一句从 11-18 起就不属实：V.V. 当天回了返修清单，C.C. 一侧到 12-04 才办））
**优先级**: 🟡 中
**触发场景**: 2026-11-17，V.V. 对 PRD「烛照九阴自复盘取代课件」的逻辑卡、三件套与首期记录做只读复核，结论需返修；Doctor 转贴给 CC。
**硬证据/最小复现**: `Event-Attribution-Ledger/研究材料/工作日志.md` 2026-11-17 V.V. 条，十二条都带位置与复现办法，绑定了被审文件的 SHA-256。CC 复现或回原文核过的：① 输入包用「基准现有的行」定义窗口，删掉基准一天仍输出完整数值、没有缺口；篮子里一只成员缺一天就被剔出均值，权重变了也没有缺口；主线当日涨跌取第一只 ETF，而超额取均值。② 校验器的舍弃词只查五个判断字段且区分大小写，`ma60`、「两日不涨则止损」、证据备注、`local_only`、`no_change_note` 都能过；课件引用的黑名单漏了派生表，`local_only` 不查。③ 交易日写成 `20261399`、写作时刻写 `unknown`、证据日期在未来、数值为 NaN、绑定别的交易日的输入包，都能过。④ 对照重跑按交易日无条件保留人工结论。⑤ 逻辑卡九处出处或角色问题，子代理回原文核，全部成立（T06 原文与卡片所署意思相反的有两处；D083 被拿来支持它并不支持的断言，三处）。⑥ 首期记录 02 把截止日不同、基准不同的两个 20 日超额说成「几乎相同」，同截止日重算是 -16.2 对 -23.8。
**根因**: 写的时候只验了正例。缺数的判断挂在「表里有哪些行」上，而不是「应该有哪些行」；拦截是往几个字段上套黑名单，不是对整份文件设边界；校验值只证明字节相同，不证明是对的那一份；人工结论没有和它所依据的内容绑在一起。逻辑卡的出处是从方法论转引的，没有回原文，方法论里的一处错归被照抄。
**影响面**: 并行期的自复盘记录与对照表。11-16 首期是非盲写、只验证流程；11-17 一期由芒芒班按旧格式写成，没有经过这次的校验。日报不读这些产物。
**修复/建议修法**: 已改，见 PRD R2、R3、R4 的证据栏：窗口按交易日历取、成员不齐不出数；舍弃词与课件引用查整份文件的每段文字；日期、时刻、数值、输入包身份逐项校验；网址证据写明是否读正文与首次公开时刻；人工结论绑定两侧校验值，变过即标待复核；逻辑卡 v1.1；首期记录订正。测试 20 项增到 39 项。
**预防门禁**: 「缺数不补值」要用「应有的集合」来判（日历、固定篮子），再写一条删掉基准行的负例。黑名单式的拦截先问「还有哪些字段会被人读到」，按整份文件设边界，并明说拦不住改写。校验值之外要核身份（类型、日期、版本）。人工填的结论要记下它依据的版本。转引的出处，在别人会据此判断的文件里，回原文核一遍；课件与我方补定分开标。
**来源**: 本会话；V.V. 复核（EAL 工作日志）；子代理回原文核对回报。
**追记 2026-11-17 22:46**: Doctor 裁「三项都补」。记录格式加了传导链与商业暴露、完备度（观察或条件草案）、前轮承接；校验器逐条核对上一期的每条记录都有去向。测试 49 项。明天的芒芒班是新格式第一次在班上跑：它要先读上一期（11-17，旧格式）的五条记录并逐条给出去向，校验不过会按报错改。
**追记 2026-12-04（同根复发 · 应升格通用教训）**: 两件事。**其一，状态行失实 16 天。** V.V. 2026-11-18 已回《差额复核返修清单》（`4AI/Shake hands/to CC/VV致CC-烛照九阴自复盘差额复核返修清单-20261118.md`），要求先返修再回稿；本条状态却一直写「已返修，待 V.V. 差额复核」。12-04 Doctor 清全局资产看板积压时，上级会话实读才发现：自复盘相关文件最后一次提交仍是 V.V. 审的基线 `4d86606`，测试 49 项，首期记录 01、02 仍是「宜减／条件草案」，信箱 `to VV` 里没有回稿。根因：状态行写的是「我方做完了」，没有随对方的回信更新；信箱 `to CC` 没有人定期看。**其二，返修中「先放行、再拦常见错写法」的老毛病又犯了三轮。** 本场按清单返修（改动与证据见 PRD R3、R4 的 2026-12-04 证据栏，回稿在 `4AI/Shake hands/to VV/CC致VV-烛照九阴自复盘差额复核返修回稿-2026-12-04.md`）。校验器要从证据的来源推出「最早可得时点」，第一版对 ref 只做宽松解析。未参与实施的子代理连续三轮从同一处绕过去：写一个更早的 `available_at` 盖掉已知收盘时刻；ref 尾巴多一段、日期不写 8 位、换个 kind、代码改小写或加下划线；两融这类 T+1 才到数的表按当日收盘算；代码段里藏日期。第三轮判 FAIL 后才改成登记表白名单（表、代码、序列名、路径逐段登记，认不出的报错），第四轮又查出三张序列表只按字符集核、没有逐个登记，第五轮 PASS_WITH_LIMITS。这正是本条预防门禁第二句（「黑名单式的拦截先问还有哪些字段会被人读到，按整份文件设边界」）说过的事，换了个位置重犯，按同族第二次复发登记「应升格通用教训」，未自行升格。另有一类崩溃：应为文字的字段写成列表时集合查找抛 `TypeError`，日期写 `99991231` 时抛 `OverflowError`，两个命令行都以 traceback 退出。**影响面**: 11-17 至 12-03 的 11 期记录是按旧规则写的，当作新格式重放共 40 处报错（未标盘后跟踪 18、快照缺可得时点 16、`daily_market` 的 ref 把日期写两遍 6）；这些原件没有改，对照脚本按登记的校验值走历史读取。**修法**: 已改，未提交，待 V.V. 差额复核，不自签。**预防门禁**: ① 状态行写「待对方」时同时写明「对方上一次回信的日期与位置」，对方回了信就必须改；`to CC` 信箱要有人看（放进 /resume 或巡检，归 Doctor 定）。② 凡是「从一段自由文字推出一个会影响判断的量」的校验，一开始就做成白名单：先列出认得的写法，其余报错；不要先解析再补黑名单。③ 校验函数对外只返回错误列表，类型不对、取值越界一律算校验不过，命令行不得以 traceback 退出；负向测试里放「字段写成列表」「日期越界」各一例。④ 让独立复验者自己攻一轮，不只重放清单上的反例——本场清单反例第一轮就全过了，旁路是后面四轮攻出来的。**当前限制（已写进《记录写法》「校验器管不到的」一节）**: 对时点说不准的来源，`available_at` 与带时刻的 `asof` 是写作者的声明；校验器不连库；时点按整张表登记（`daily_market` 的北向资金列管不到）；`cn_macro_monthly` 的统计期与发布日分不出；三处低严重度边角未修（`trade_cal` 远期日期与配更早 `available_at` 被误拒、网址尾带孤立代理字符放行）。**另见两项待定**: 生产对照表有 7 行人工结论所对的课件版本已不是复盘库现版本，重跑才会标待复核；11-27、12-02、12-03 三期冻结包里个别美股锚的 `ex20` 与现库重算值不同，出自冻结后行情库的回修。**来源**: 2026-12-04 本会话（上级会话转 Doctor「专场现在都开」）；五轮独立复验回报。
**追记 2026-12-05（V.V. 差额复核回执 · 时点项返修）**: V.V. 回执 `4AI/Shake hands/to CC/VV致CC-烛照九阴自复盘差额复核回执-26-12-04.md`（2026-12-04 22:06 到件；本条上午所加「待 Doctor 提交并转 V.V.」的等待行写时已过时，已删）。结论：时点项返修，其余四项收件（美股整日缺数、承接冲突、旧表兼容、01／02 两条判断改写）。漏洞：证据 `available_at` 晚于 `doc.observed_at` 时校验器仍放行——未参与实施的审核者在隔离副本复现属实（首期给 evidence[1]、evidence[3] 补 `2026-11-19T00:00:00+00:00`，普通与 -O 共 4 次全退出 0；`tools/self_recap_validate.py` 原只核 available_at 格式与下限）。**已修（实施者自验，待独立复验）**：校验器对每个已填且合法的 `available_at` 单独核 `<= doc.observed_at`，错误定位到该字段；`tests/test_self_recap.py` 新增 `test_available_at_later_than_observed_rejected`（首期原样复制普通与 -O 须退出 0，补晚时点后两例普通与 -O 须退出 1 且输出含字段定位）；换回旧校验器该测试报红；全量 372 条通过；全部 13 期记录逐期回放退出码与改前一致（11-16、12-04 两期为格式 3 通过，其余为历史格式按设计拒）。备份 `tools/_bak/self_recap_validate.py.bak_2026-12-05_avail-upper`、`tests/_bak/test_self_recap.py.bak_2026-12-05_avail-upper`。**仍待办（V.V. 提出）**：① compare.csv 七天标「待复核：填写后课件信号变过」，须按当时版本人工重读再定结论，11-17 维持「填写时没有记下两侧版本」；② 11-16 现行重算为 4／6／3，回稿写 5／6／4 须订正；③ 回稿把全文件 value 计成 8 个，应为 19。②③是给 V.V. 的回稿文字订正，①要逐日重读。
**追记 2026-12-05 晚（时点项收口）**: 返修回稿 `4AI/Shake hands/to VV/CC致VV-烛照九阴available_at时点漏检返修回稿-2026-12-05.md`（提交 `1c45d14`，校验器 SHA-256 `132d1fd2…ba5cd638`；两反例普通/-O 均退出 1 且定位到各自 available_at，正例含等号边界均退出 0，收盘下限仍拒；unittest 两模式各 112 项退出 0）。未参与实施的审核 subagent 独立重放 PASS_WITH_LIMITS（指出回稿父提交误写 abf053b→实为 1b8e3e8 等三处文字，已改）；V.V. 22:34 回执判通过、本项收口，并裁 WSJ 盘前/盘后归类保留现行规则（按市场公开时点；作者读取时点只用于归因）。追记 ②③（4／6／3、19 个 value）V.V. 已在 12-04 回执自行更正并据以收件，已发出的 12-04 回稿原件不改。剩余：① 七天人工重读。

## [NOTE-20261119-001] `intl_index_daily` 新加 SOX（kind=overnight）后，美股收盘班的验收清单没有它——SOX 单条缺数不会报 ❌；另：给这张表加序列不能跑全清单 `--from` 回补
**状态**: 🔄 本机已修已验，云端已同步待首班回读（2026-12-04 Cowork 改 us-close-backfill prompt：集合加 SOX、「5 条齐」改「6 条齐」，回执 4788→4798 字 · sha `602f1475e592`→`2fe636d9e2d6`；镜像同日已改为 6 条；CC 侧因 trigger id 不全未能独立 get 回读）（原：🔄 本机部分已修已验，Cowork 侧待同步（2026-12-03 未参与实施的审核 subagent 核：本机修复在 `cb8d798`（2026-11-19 18:19 PST），`US_LEG_CODES` 含 SOX，注释和 `ops/README_launchd.md:102` 同步为 6 条；11-19 至 12-03 共 11 次收盘班「到齐」都有 SOX、无 ❌，库内 SOX 与其余五条逐日同日至 20261203；剩余：Cowork 只读看门狗 SKILL 的清单副本（镜像 `live/us-close-backfill/SKILL.md:77,90` 仍是 5 条）要到 Cowork 侧改，云端实际文本未核；负向路径生产上未真实触发过）（原：🔄 已修待验（2026-11-19 Doctor 裁「加」，句芒已把 SOX 列进验收清单并自验，未提交，待独立验收；Cowork 看门狗 SKILL 的清单副本尚未同步——见文末追记）））
**等待**: 首个自然运行的美股收盘班（工作日 14:30 PT）验收输出里美股腿按 6 条判定、SOX 在列，由未参与实施的审核者读运行记录落签（复查 2026-12-08）
**优先级**: 🟢 低
**触发场景**: 2026-11-19 Doctor 裁「公共行情库加序列」，句芒在 `scripts/fetch_intl_index.py` 的 `INDICES` 加 SOX（`^SOX`，kind=`overnight`，只供风险日报读数、不入烛照日报展示）并只回补这一条。动手前通读按 kind 取数的消费端时发现。
**硬证据/最小复现**: 实读 `ops/mac_us_close_backfill.py`：第 51 行 `US_LEG_CODES = {"NASDAQ", "SPCX", "NVDA", "AVGO", "LITE"}`、第 52 行 `US_LEG_KINDS = ("overnight", "us_stock")`；`verify()` 只在 `US_LEG_CODES - got` 非空时报 ❌，所以多出来的 SOX 不会误报，但 SOX 某天没取到也不会被这一班发现。`probe()` 的水位是 `MAX(trade_date) WHERE kind IN (overnight, us_stock)`，SOX 现在算在里面（与其余美股标的同一次取数、同一末日，20261118）。脚本第 47–49 行自己写着「改票池时记得同步这里」。其余消费端（`tools/gen_daily_report.py`、`tools/calibrate_risk_factors.py`、`config/risk_factors.json` 的 `semi_codes`、风险日报各脚本）实读都是按明确 code 取，不按 kind，不受影响。
**根因**: 验收清单是手写的固定集合，与取数清单 `INDICES` 分开维护；新加序列时没有任何闸门提醒两边要对一下。
**影响面**: 只影响「SOX 缺数能不能被班次自己发现」。SOX 的下游是风险日报资金结构状态机的「跟随」读数；若雅虎单独对 `^SOX` 失败，取数脚本会记一行 `✗ SOX(^SOX): 无数据 → 标缺`，退出码仍是 0，收盘班回读核对不报 ❌，下游读到的是前一日的末行。
**修复/建议修法**: 未修。两种做法归 Doctor 定：① 把 `SOX` 加进 `US_LEG_CODES`（收盘班会对它验收，等于改了编排器的验收行为）；② 不动编排器，由消费方（风险日报）自己核对 SOX 末行日期是否等于其余美股标的的末行日期，陈旧就标缺。
**预防门禁**: 给 `INDICES` 加序列时三件事一起做——先搜一遍按 kind 取数的地方（`grep -rn "overnight\|us_stock"`）；对一下 `mac_us_close_backfill.py` 的验收清单；**回补只针对新加的那一条**（引入脚本的 `fetch_yf` 单取单写）。不能直接跑 `fetch_intl_index.py --from <起点>`：写入是 `INSERT OR REPLACE`，会把 JP_FUT / US10Y / US30Y / BRENT 这几条「取数时点快照」的历史读数整段覆盖成现在取到的值。
**来源**: 2026-11-19 句芒实施场（CC 转 Doctor 交办）；`agents/句芒/logs/2026-11-19-SOX序列加入与回补.md`。
**追记 2026-11-19 12:30 PST（Doctor 选做法 ①「加」，经 CC 转述、句芒未见原话 · 已改未提交 · 待独立验收）**: 做法＝`ops/mac_us_close_backfill.py` 的 `US_LEG_CODES` 加 `"SOX"`，紧邻注释补来由并把「美股腿 5 条」改成 6 条；`ops/README_launchd.md` 铁律第 5 条的清单同步成 6 条。别的逻辑没动。原件备份在 `ops/_bak/mac_us_close_backfill.py.bak_2026-11-19_pre-sox-验收清单`、`ops/_bak/README_launchd.md.bak_2026-11-19_pre-sox-验收清单`。**加入后行为上多了什么（实读）**：`verify()` 取 `overnight` / `us_stock` 两类的最新日，看这一天到了哪些 code；最新日没有 SOX 行时多打一行 `❌ 美股腿缺：['SOX']`，`verify()` 返回 False，班次退出码 1、状态戳写 `FAIL`。`verify()` 排在两步取数之后，后面只剩日志和状态戳，所以不阻断任何步骤、不触发重跑；launchd 配置里没有失败重试。取数起点 `next_iso(l_max)` 与清单无关，没有变。**自验（实跑，班用的 python3.13；被测源码改写库、日志、状态戳三处路径后装载，取数步打桩，没有取数、没有写真库和项目目录）**：① 真库只读——到齐 `['AVGO','LITE','NASDAQ','NVDA','SOX','SPCX']`，无 ❌，`verify()` 返回 True，`main()` 返回 0；② 系统临时目录里的库副本（backup API 生成）删掉 SOX 最新一行 `('20261118','SOX',9652.8)`——新脚本打 `❌ 美股腿缺：['SOX']`，`verify()` 返回 False，`main()` 返回 1、临时状态戳 `FAIL`；③ 同一副本上跑改前备份——无 ❌、返回 True（即改前的静默）；④ 真库前后 sha256 与修改时间相同，项目 `logs/` 没有多出当日日志，状态戳末行仍是 11-18 的 OK。**会不会误报（实跑）**：库内 SOX 与 NASDAQ、NVDA、AVGO、LITE 在 20240102–20261118 的 724 个交易日集合逐条相同，与 SPCX 在其上市后 111 日相同；按新清单逐日回放，缺项 0 天。美股休市日六条都没有新行，最新日不前移，不会因此报缺。**测试覆盖**：没有覆盖这段的测试。`tools/test_marketdata_staleness.py` 测的是日更主班 `mac_daily_marketdata.py`（实跑全过，与本改动无关）；`tests/` 下没有文件引用收盘班脚本。**没做、没核到的**：ⓐ Cowork 只读看门狗 SKILL（镜像 `brain/references/scheduled-live-mirror/live/us-close-backfill/SKILL.md` 第 77、90 行）自己手写了一份 5 条清单，SOX 缺数时它的第二步仍会报「5 条齐」，只在第一步读状态戳与日志尾时看得到 `FAIL` 和 ❌ 行；改它要去 Cowork 侧，本轮没动。ⓑ 班次还没有真取过 SOX：当日 14:00 PT 那一班是第一次，雅虎对 `^SOX` 的盘中守卫元数据在收盘后一小时是否与 `^NDX` 一样齐全未核（本轮不许取数）；元数据不全时守卫按「未收盘」丢掉末根，那一天会报缺 SOX。改动未提交也已生效——launchd 跑的是工作区里的文件。ⓒ 报缺只报一次，收盘班自己不回头补：缺 SOX 的那天水位已被其余五条推到当日，收盘班次日起点是水位次日（ERR-20260925-001 的起点回退只修了 `us_anchor`，这一侧没改）。补洞靠的是日更主班（工作日 02:30 PT）——它调 `fetch_intl_index.py` 不带 `--from`，默认回看 12 天、`INSERT OR REPLACE`（实读 `ops/mac_daily_marketdata.py` 第 153 行与取数脚本第 187–188 行），雅虎那时能给就补上；周五缺的要等到周一。主班不核对逐条到齐，所以补没补上没有哪一班会再说，要看就读库。从报缺到主班补上之间，下游读到的 SOX 末行是前一日的。这条「主班会补」是读代码的推断，没有实撞过。
**复验追记（2026-12-04 · 独立审核 subagent）**: 判 PASS_WITH_LIMITS，不落 ✅。本机部分复核仍成立：`ops/mac_us_close_backfill.py:56` `US_LEG_CODES` 含 SOX；库内 SOX 与 NASDAQ/SPCX/NVDA/AVGO/LITE 末日同为 20261203（只读实查）。缺口：Cowork 侧未见同步证据——镜像 `brain/references/scheduled-live-mirror/live/us-close-backfill/SKILL.md`（mtime 2026-11-05，早于 SOX 加入）第 77、90 行仍是 5 条清单，镜像目录无任何含 SOX 的副本；该班不在「推看板 8 班」之列，正文在云端，镜像只是参考，云端现况未核。闭环条件：Doctor 在 Cowork 侧改看门狗清单为 6 条并回写镜像后再复核。

---

### [ERR-20261125-001] 日报 EAL 固定槽位在 /tmp 副本根下误报「attribution.db 不可读」

**状态**: 🔄 已修待验（2026-12-05 按建议修法 ① 改班正文：`references/scheduled-live-mirror/live/zhuzhao-market-fetch-daily-report/SKILL.md`「副本根六件套」扩为七件套，⑦＝`宏观研究体系` 软链只读；该班属推看板 8 班，镜像即线上正文；备份 `_bak/SKILL.md.bak_2026-12-05_eal-symlink`）（原：🔄 待修复（2026-11-25 烛阴班实撞 · 本班已用真盘根重渲绕过，未改代码/SKILL））
**等待**: 改后首个烛阴日更班（工作日傍晚，首班 2026-12-07）日志副本根一行列出 ⑦、当日日报宏观惊奇槽不含「不可读」，由未参与实施的审核者读日志与成品落签（复查 2026-12-08）
**触发/硬证据（实跑）**: 班内 `ZZJY_DATABASE_ROOT=/tmp/dbroot-…` 下跑 `scripts/integration_slots.py --date 2026-11-25` 与 `tools/gen_daily_report.py` → EAL 槽位 text=「无（attribution.db 不可读）」；同时真盘 `Database/宏观研究体系/EAL/attribution.db` 存在、`mode=ro` 下 `quick_check`=ok、含 `macro_event_releases`。改 `ZZJY_DATABASE_ROOT=<真盘 Database>` 重跑 → 正常输出「无 · 窗口 2026-11-24~25 无 macro_* 发布/惊奇记录 · DB 最新发布 2026-09-04」。
**根因**: `integration_slots.py` L42 `ATTR_DB = DATABASE_ROOT/宏观研究体系/EAL/attribution.db`，`DATABASE_ROOT` 随 env 指向副本根；SKILL 步骤 2「副本根六件套」无 `宏观研究体系` 软链 → `is_file()` 假 → 走「不可读」分支（L75），且 gen_daily_report 内部 `ensure_slots` 同样按副本根重算，覆盖 json 里的值。
**影响面**: 自副本根改造后，凡班内副本根未补该软链的日子，日报 EAL 槽位都显示「不可读」而非真实读数（降级可见、未编数；但会掩盖真有发布日的惊奇 z）。2026-11-24 报显示正常读数，说明前班另有做法，未核。
**建议修法**: ① SKILL 步骤 2 六件套扩为七件套（+`宏观研究体系` 软链·只读）；或 ② 槽位只读源固定走真盘根（如 `ZZJY_SLOTS_DATABASE_ROOT` / paths.py 真盘解析）。推荐 ①（与 ERR-20261008-003 同族：副本根缺只读源软链 → 静默降级），改 SKILL prompt 走 Doctor 终端。
**预防门禁**: 班内槽位步后 grep 当日 json `eal.text` 含「不可读」即视为副本根缺件、补链重跑。
**来源**: brain/agents/烛阴/logs/2026-11-25-行情拉取与日报.md
**升格提示**: 与 ERR-20261008-003（副本根缺 ⑤⑥ 软链致六维静默回退）同族第二次复发 → 应升格通用教训（「/tmp 副本根须覆盖全部只读上游」），本条不自行闭环。

---

### [ERR-20261128-001] 课件班 /tmp 副本整库放回无「放回前 md5 复核」→ 覆盖了并发班的新写入（已当班修复）

**状态**: 🔄 待修复（数据层已当班补回并经句芒复核；根因修法「放回前真库 md5 闸」未进班正文——2026-12-05 实读镜像 `live/recap-kejian-daily-ingest/SKILL.md` 第 17 行「写后放回」仍只有只增不减与 integrity 两道，无 md5 比对；该班不属推看板 8 班，正文整篇在 Cowork 云端，须 Doctor 在 Cowork 侧改）（原：🔄 已修待验（2026-11-28 烛阴课件班实撞 · 当班已 rebase 补回，班 prompt 未改）——「已修」只指数据层，状态措辞易误读为根因已修）
**等待**: 班正文改动请 Doctor 转 Cowork 落（拟改文字：「写后放回」开头加「复制真库时记 `COPY_MD5`；放回前重算真库 md5，与 `COPY_MD5` 不等即不放回、以真库为底重放本班写入，或 staged 交回；日志记复制时、放回前、放回后三个 md5」），回执后由未参与实施的审核者读云端正文与下一班日志落签（复查 2026-12-19）
**触发/硬证据（实跑）**: 02:48Z 复制真库 md5=d3b8f170…；02:50:04–12Z 并发的行情/日报班直写真库（emotion_cycle +2 行〔11-26/11-27〕且改写 11-25 行 updated_at、fx_cnh_daily +3 行〔至 20261127〕），真库变为 md5=484c762c…；02:50:24Z 本班按 prompt「只增不减校验→cp 覆盖」放回 → 上述并发写入被覆盖（放回前的只增不减校验是拿副本对比**复制时**的计数，看不出真库已变）。
**处置（当班）**: 放回前备份 `Database/烛照九阴/_bak/recap.db.bak_2026-11-28_prekejian` 恰好留住了并发版本（md5 484c…）→ 以该备份为底在 `/tmp/db2` 重放本班入库脚本 + `dedup_kejian.py record --all-new`，校验并发行仍在（emotion_cycle 11-26/27 共 2 行、fx_cnh 至 20261127），放回前再核真库 md5 仍为本班首次放回值 dd2b6422… 后覆盖；终态 md5=43b1bdac…，integrity ok。
**根因**: 班 prompt「写后放回」只做「副本 vs 复制时」只增不减，缺「放回前真库 md5 == 复制时 md5」这一并发闸；整库 cp 放回本质是 last-writer-wins。
**影响面**: 所有走 /tmp 副本整库放回的写 recap.db 班（课件班、日报班、句芒班）与直写真库的班并发时，均可能静默丢他人行；integrity ok、只增不减都拦不住。
**建议修法**: ① 放回前强制比对真库 md5 与复制时 md5，不等则 fail-closed（以真库为底重放本班写入，或停放回、staged 交回）；② 长期：按 2026-09-13 VV 定案思路改为 Mac 原生直写（行级锁），不做整库放回。
**预防门禁**: 放回命令写成 `[ "$(md5sum < $REAL)" = "$COPY_MD5" ] && cp …`，失败即走重放分支；日志记录复制时/放回前/放回后三个 md5。
**来源**: brain/agents/烛阴/logs/2026-11-28-课件入库.md；同族前例＝本文件 2026-09-13 追记③「整库放回丢他人写入」（VV 小库实测）。
**升格提示**: 同族第二次出现（IPO 采集方案 → 课件班实撞）→ 应升格通用教训（「整库放回须带并发 md5 闸」），本条不自行闭环。
**追记 2026-11-28（句芒课件入库审核班 · 未参与实施 · 数据层复核）**: 实跑核对——`_bak/recap.db.bak_2026-11-28_prekejian` 的 sha256 前缀 `68a9d0f9…` 与行情/日报班日志 5d 放回后的新 sha 一致，确认九儿 rebase 的底库就是并发班的最终版；终态 recap.db（md5 `43b1bdac…`）与该底库逐表全行比对：只有课件线 8 张表有新增（共 28 行），底库原有行一行不缺，emotion_cycle 473、fx_cnh_daily 181、industry_signals 原 2084 行（含并发班改动的 21 条状态）全部原样在。数据层修复成立；根因修法（放回前真库 md5 闸）仍未落到班 prompt，状态维持 🔄，不标 ✅。另：并发班的 eod-final 体检生成于 02:50:25，早于本条终态放回（02:51:08），按 staleness_rule 那一份已作废，以句芒 02:56 的 ingest-check 为准。


## [ERR-20261202-001] `us_anchor_daily.close_adj` 的复权基准不连续：除息前几日是复权价，更早的行是未复权价
**状态**: ✅ 已修复（2026-12-03 Doctor 问答板 7A 功能验收通过 · 证据：美股收盘班 `mac_us_close_backfill.py` 12-03 14:00 PT 按新代码从 2025-01-01 整段重取，日志 `logs/mac_usclose_20261203.log` 第 7 行「全历史重取起点 2025-01-01」；`us_anchor_daily` 9158 行 updated_at 全为 12-03、pct 自洽）（原：🔄 已修待 Doctor 功能验收（2026-12-04 回读，实读：问答板 3A 原拟手动重取，核得已无必要——美股收盘班 `mac_us_close_backfill.py` 每班调用本脚本，12-03 14:00 PT 那班已按新代码从 2025-01-01 整段重取，日志 `logs/mac_usclose_20261203.log` 第 7 行「全历史重取起点 2025-01-01」、19 只各 482 行（yahoo）；只读回读 market_data.db：us_anchor_daily 9158 行、19 只、20250102–20261203，updated_at 全部为 2）
**优先级**: 🟡 中
**触发场景**: 2026-12-02 Code 标签会话做两库重叠序列对拍（EAL `attribution.db` 的 `prices_daily` 未复权收盘，对 `market_data.db` 的 `us_anchor_daily.close_adj`），2026-07-10 以来各 101 个交易日全量比对。
**硬证据/最小复现**: 只读查库（`mode=ro`）。SPY：09-10 为 757.83、09-11 为 764.29，与未复权收盘相等；09-14、09-15、09-16、09-17 为 758.9952、755.5139、752.1822、760.7110，比未复权收盘（760.88、757.39、754.05、762.60）各低约 1.88；09-18 起又相等（761.69）。同样的形态：QQQ 在 09-16、09-17、09-18 三日低约 0.73；NVDA 在 09-08、09-09 两日低约 0.25。其余日期差值为 0。这几行的 `updated_at` 分别是 09-21 至 09-23，晚于各自交易日约一周。
**根因**: 推断，未读除息公告核实——取数取的是雅虎「取数当时」的复权价（`fetch_us_anchor.py:228–232`）。除息日之后，烛阴班 `--from` 前推 5 天的覆盖式重写把窗口内的几日改成了新基准下的复权价，窗口之外更早的行仍停在旧基准（当时复权价等于未复权价）。于是同一列里混了两种基准，断点落在除息日前第 5 个日历日附近。
**影响面**: 表内 `pct_chg` 是取数时按同一基准算的，逐日看没有问题（如 SPY 09-18 存 +0.1287%，是含息口径）。出问题的是**用 `close_adj` 的水平值跨断点算区间收益**：SPY 从 09-11 到 09-14，按该列算是 −0.69%，按未复权收盘算是 −0.45%。凡是拿这一列做多日累计、均线、回撤的读者都会带进这个台阶。读者有哪些未逐一核。
**修复/建议修法**: 未修。两种做法归 Doctor 定：① 该列改名实相符——只存未复权收盘，含息收益另用 `pct_chg` 累乘；② 每次除息后对该票全历史重取一遍，使整列同一基准。
**预防门禁**: 对拍命令里把「同一代码两库差值由 0 变非 0 再变回 0」作为复权断点的告警形态（见 EAL `records/两库统一读取层设计稿-2026-12-02.md` 第六节）。
**来源**: 2026-12-02 Code 标签会话；未参与撰写的核验者先指出对拍基线不成立，会话全量对拍后发现。

## [NOTE-20261202-002] 日报两个固定槽位读的是早已停更的输入，页面上看不出过期
**状态**: ✅ 已修复（2026-12-04 Doctor 问答板 1F 功能验收通过 · 依据：12-03 独立复验 PASS 与 12-03 生产成品实况：12-03 日报显「宏观惊奇 as_of 2026-09-04 上游已停更」「渲染产物已过期（早于数据日 28 天）」）（原：🔄 已修待验（2026-12-03 独立复验 PASS · `scripts/integration_slots.py` 宏观槽最新发布距数据日 >14 天显「上游已停更（最新 日期）」、as_of 填最新发布日；星空槽产物早于数据日 ≥7 天加过期提示；Q27 五例 OK、备份版 3 例红；`--no-side-effects` 实跑 12-02 成品显「as_of 2026-09-04 上游已停更（最新 2026-09-04）」「渲染产物已过期（2026-11-04，早于数据日 28 天）」；阈值与显示归 Doctor 验收）（原：⚠️ 已知风险（只读审计发现，代码未动）））
**触发/硬证据**: 2026-12-02 只读核对（未参与实施的子任务查证，C.C. 抽核行号）。① EAL 宏观槽位：`scripts/integration_slots.py:72–126` 读 EAL 的宏观发布表，该表最新发布日是 2026-09-04；12-02 成品显示「EAL · 宏观惊奇 as_of 2026-12-02 无 … DB 最新发布 2026-09-04」，`as_of` 填的是当日。② 渊图星空槽位：`integration_slots.py:43,130–155` 读 `Projects/星空/render-archive/yuantu-starry-skies-v3-full-inlined.html`，该文件修改时间 2026-11-04 22:33 PST，内含信号的最晚出现日是 2026-10-16；调用链 `tools/gen_daily_report.py:1362–1371`、渲染 `:2436–2444`。12-02 成品显示「渲染产物（2026-11-05）内无 signal_emerged_at=2026-12-02 的信号节点」。
**根因**: 两个槽位都按「当日有没有新条目」取数，上游停更时结果恒为「无」，与「当日确实没有」无法区分；`as_of` 取运行日而不是数据截止日。
**影响面**: 日报「隔日关注」固定槽位。读者会把「无」理解成当日无事件，而实际是上游三个月（宏观）或一个多月（星空）没有更新。
**建议修法**: 宏观槽位的 `as_of` 改填库内最新发布日，并在超过约定天数时写明「上游已停更」；星空槽位在渲染产物日期早于数据日若干天时加过期提示。阈值由 Doctor 定。
**预防门禁**: 固定槽位的输入一律带数据截止日；「无」与「上游过期」分成两种显示。
**来源**: 2026-12-02 Code 标签会话（行情库首批交接第 3 项）；`Projects/Financial/Event-Attribution-Ledger/records/行情库首批交接回报-2026-12-02.md` 第四节。同族：EAL `GOTCHAS.md` EAL-D006（宏观表停更）。

## [NOTE-20261202-003] 编排器新接入的两步若在持锁写库的瞬间被超时强杀，会留下公共写锁，取数脚本不回收陈旧锁
**状态**: ✅ 已修复（2026-12-03 未参与实施的独立复验 PASS · 剑酒青丘 `取数工具/fetch_cn_liquidity.py` `reclaim_stale_lock()`（读得出 pid、host 为本机或缺省、owner 龄 >30 分钟、进程已不在，四条齐备才原子改名回收）、`fetch_exchange_daily_info.py` 复用；`test_stale_lock_reclaim.py` 8/8 OK，同目录既有三测 119 项 OK，跑后 Projects／Database 零写入；限：`fetch_cn_macro.py` 与 refill 脚本仍写无 host 的旧 owner、本身不回收；云端班 owner 现为 `zhuzhao-日期-数字` 无 `pid=`，不会被误回收）（原：⚠️ 已知风险（未发生；独立复验读代码指出））
**触发/硬证据**: `ops/mac_daily_marketdata.py:84–100` 的 `run()` 超时走 `subprocess.run(timeout=…)`，到时强杀子进程；`fetch_exchange_daily_info.py:162–171` 与 `fetch_cn_liquidity.py` 的同款 `acquire_lock` 用原子 mkdir 抢 `.market-data-writer.lock`，释放写在 `finally` 里，被强杀时不执行；抢锁逻辑不判断锁的年龄。未实跑复现。
**根因**: 锁没有过期与回收机制；超时终止不给子进程收尾机会。
**影响面**: 残锁出现后，编排器的 `exchange_info` 每班退出 3、整班标 FAIL，`cn_liquidity` 每班失败，烛阴云端班 10:00 抢不到锁，直到人工处理。写库段是单事务、耗时很短，超时值（600、900 秒）远大于正常耗时约 13 秒，概率低。
**建议修法**: 锁目录里记进程号与时间，抢锁时发现持有者进程已不在且锁龄超过阈值即回收；或超时先发终止信号、留几秒再强杀。取哪种待定。
**预防门禁**: 首班回读与日常回读都看锁目录是否残留；整班 FAIL 且日志有「公共写锁被占用」时先查锁的 owner 文件与修改时间，不直接删。
**来源**: 2026-12-02 Code 标签会话，未参与实施的复验者指出；`Projects/Financial/Event-Attribution-Ledger/records/写者收敛与库职责划分-执行方案-2026-12-02.md` 第七节。

## [ERR-20261203-001] `dedup_kejian.py` 找不到 Raw-Recap 目录时静默当成「零个课件」：`record --all-new` 报记录 0 个仍 exit 0；`prune --apply` 会把全部登记当陈旧记录删掉
**状态**: ✅ 已修复（2026-12-04 未参与实施的独立复验 PASS · 新测 5/5 exit 0、改前版本 4 项 FAIL（prune 实删 3 行复现）；全套 229 OK；生产只读 scan 328 个课件 rc 0；读码 scan/record --all-new/prune 均先 _require_raw_dir，prune --apply 全删闸 exit 3）（原：🔄 已修待验（2026-12-04 CC 按建议修法实施：`tools/dedup_kejian.py` 新增 `_require_raw_dir()`，scan/record/prune 遇 Raw-Recap 目录缺失或不是目录即报错、打印解析到的路径并 exit 2；prune --apply 待删＝全部登记时拒绝执行 exit 3、不写库；目录存在但为空照常报 0、exit 0。新测 `tests/test_dedup_kejian_rawdir.py` 5 项 OK（临时根＋子进程跑真脚本、库 sha256 前后相同），改前版本跑 4 项失败；烛照全套 229 项 OK；生产只读 scan 实跑 328 个课件、待处理 0、rc 0。备份 `tools/_bak/dedup_kejian.py.bak_2026-12-04_rawdir-failfast`。待未参与实施者独立复验）（原：🔄 待修复（2026-12-03 句芒审核班登记 · 代码未动 · 库无损）））
**优先级**: 🟡 中（`prune --apply` 那一支一旦在错的根下跑，会清空 processed_kejian 去重表）
**触发场景**: 2026-12-03 17:0x UTC 九儿课件入库班。设 `ZZJY_DATABASE_ROOT=/tmp/dbroot`（只放了 recap.db 副本）后跑 `dedup_kejian.py record --all-new`，脚本去 `/tmp/dbroot/烛照九阴/Raw-Recap` 找课件，目录不存在，输出「已记录 0 个」、exit 0。九儿临时软链 Raw-Recap 后重跑才记录成功（见 `agents/烛阴/logs/2026-12-03-课件入库.md`「坑记一笔」）。
**硬证据/最小复现**: 读码（句芒实读）：`tools/dedup_kejian.py:56` `files = sorted(...) if RAW_DIR.exists() else []`——目录不存在时与「目录为空」同一结果；`record` 走 `scan()["to_process"]`，空表 → 返回 0。`:102` `prune()` 同款 `existing = {...} if RAW_DIR.exists() else set()` → 全部登记都算「文件已不在」；默认 dry-run 只打印，`--apply` 实删（`:116–118` `DELETE FROM processed_kejian WHERE filename=?`）。prune 这一支本班未实跑，属读码推断。
**根因**: 把「输入目录缺失」和「输入目录为空」合成一个分支，没有 fail-fast。`ZZJY_DATABASE_ROOT` 指向只装了库副本的临时根时（课件班 /tmp 往返的标准做法），两者必然分家。
**影响面**: ① record：当班新课件漏登记 → 下一班会被当新课件重复入库（ERR-20260826-001 同日重复入库族的另一入口）；九儿本班已发现并补救，库里 processed_kejian 328 行、filename/hash 各不重、新行 hash 与磁盘一致（句芒实读）。② prune --apply：可清空去重表。③ scan：报「共 0 个课件」，看起来像正常。
**建议修法**: `RAW_DIR` 不存在（或不是目录）时 scan/record/prune 一律报错退出非 0，并打印实际解析到的路径；prune 另加「待删条数 = 全部登记」时拒绝执行的闸。属工具改动，交 Doctor 批后由入库线实施。
**预防门禁**: 负向测试：在只含 recap.db 的临时根下跑 `scan`、`record --all-new`、`prune --apply`，三者都须非 0 退出且库零写入。
**来源**: 九儿 2026-12-03 课件入库日志自述；句芒审核班读码确认（未参与实施）。同族：ERR-20260826-001（同日重复入库）。

## [ERR-20261203-002] 云端 Cowork VM 的 `TMPDIR` 指向已满的 `/sessions` 盘：日报「回调级别读数」两分支都报 `database or disk is full` 降级成「级别读数不可用」
**状态**: ✅ 已修复（2026-12-04 未参与实施的独立复验 PASS · 复验实跑：diff 对备份只增 _sqlite_tmpdir_env 与 grade_section 一行调用；tests/test_sqlite_tmpdir_fallback.py 5/5 OK，GDR_PATH 指向备份 2 failures；自做 3 个变异（阈值比较取反、忽略既有 SQLITE_TMPDIR、删调用）分别 3/1/2 failures 被拦；全套 python3 -I -B -m unittest discover -s tests -q 248 项 OK exit 0。残留：只兜 grade_section 子进程、不核 /tmp 自身剩余空间；云端首班未实跑）（原：🔄 已修待验（2026-12-04 Doctor 问答板 4A/5A · `tools/gen_daily_report.py` 新增 `_sqlite_tmpdir_env` 与 `SQLITE_TMP_MIN_FREE`=512MiB，grade_section 起级别读数子进程前调用：未设 SQLITE_TMPDIR、TMPDIR 所在盘剩余 <512MiB 且 /tmp 可写时给子进程加 `SQLITE_TMPDIR=/tmp` 并打一行 stderr，否则 env 原样（默认路径仍传 None）；备份 `tools/_bak/gen_daily_report.py.bak_2026-12-04_sqlite-tmpdir`；新增 `tests/test_sqlite_tmpdir_fallback.py` 5 项（新代码 5/5 过；指向旧版 2 项兜底用例失败、3 项「行为不变」用例照过）；全套 `python3 -I -B -m unittest discover -s tests -q` 248 项 OK；班 prompt 未改 · 待未参与实施者独立复验）（原：🔄 待修复（2026-12-03 烛阴行情日报班实撞 · 本班已用 `TMPDIR=/tmp SQLITE_TMPDIR=/tmp` 重渲绕过，代码与班 prompt 未改）））
**优先级**: 🟡 中（降级可见、不编数，但每班都可能撞；其他做大 GROUP BY / 排序的 SQLite 读者同样会撞）
**触发/硬证据（实跑）**: device_bash 环境 `TMPDIR=/sessions/<会话>/tmp`；`df -h $HOME` → `/dev/nvme0n1 9.8G 9.3G 25M 100% /sessions`（`/sessions` 下 1000+ 会话目录共用），而 `/tmp` 在根盘 3.3G 可用。`tools/gen_daily_report.py` 首跑 stderr：`[grade_section] 级别读数降级(两分支均败): --update rc=1 … from stock_daily where trade_date between ? and ? group by ts_code': database or disk is full | --json rc=1 …同`。同环境加 `TMPDIR=/tmp SQLITE_TMPDIR=/tmp` 重跑 → 无降级行，成品显「L3(慢磨型)」，`级别读数不可用` 计数 0。
**根因**: 剑酒青丘 `adjustment_grade.py` 对 stock_daily 做全表 GROUP BY，SQLite 临时排序文件落 `$TMPDIR`；VM 默认 TMPDIR 所在盘已满。属运行环境问题，非代码逻辑错。
**影响面**: 当班日报温度卡的级别读数（降级为灰字占位）；同环境下凡大查询溢出到临时文件的脚本（emotion/closure/winrate 等本班 rc=0 未受影响，未逐一核其临时文件用量）。
**建议修法**: ① 班 prompt 运行环境前置加一行 `export TMPDIR=/tmp SQLITE_TMPDIR=/tmp`（推荐，改 prompt 走 Doctor）；或 ② grade_section 子进程显式传 `SQLITE_TMPDIR`。
**预防门禁**: 日报生成后 grep 成品 `级别读数不可用`，>0 即查 `df -h $TMPDIR` 后重渲。
**来源**: brain/agents/烛阴/logs/2026-12-03-行情拉取与日报.md

## [NOTE-20261203-001] 板块别名表里「算力」「AI算力」同时挂在光模块和 AI 算力两个板块下，兑现引擎按先到先得落到光模块
**状态**: ✅ 已闭（2026-12-04 未参与实施的独立审核 subagent 复验 PASS：12-04 日更班收尾后只读回读，别名表第 1 行＝`光模块,CPO,光通信`，industry `69|69`、yuantu `5|5`，7 条翻转信号全部锚 AI算力且状态与留痕清单 status_V4 逐条一致）（原：🔄 已修待验（2026-12-03 22:5x PT 上线 v4 引擎：删别名＋`PINNED_ALIASES` 显式钉住；日报 gen_daily_report.py 保持原版；Doctor 已裁接受次日回写 74 条；待 2026-12-04 日更班后回读，再由未参与实施的审核者落签）（原：⚠️ 已知风险（是否有意为之未核；未改引擎与别名表）））
**优先级**: 🟡 中（影响信号锚定到哪个板块，进而影响兑现判定用的行情）
**触发场景**: 2026-12-03 日报三栏改版，给渊图新入图节点配板块时，「xAI 2026年算力部署规模」「字节东南亚智算中心」等被映射到光模块。
**硬证据/最小复现**: `recap.db` 的 `sector_alias`：`光模块/CPO` 行别名含「AI算力,算力」，`AI算力` 行别名也含「AI算力,算力」（实读）。`tools/closure_engine.py` 的 `load_alias` 按别名长度降序排，同长度保持读表顺序，`map_theme` 取第一个命中，光模块行在前。实测库内：渊图买入信号里产业链名含「算力」的 5 条全部锚在光模块；课件信号关键词含「算力」的 81 条里 55 条锚在光模块、13 条锚在 AI 算力。
**根因**: 同一别名登记在两个板块下，匹配函数没有平手规则，结果取决于读表顺序。
**影响面**: 兑现引擎对这些信号用的是光模块 ETF 的超额来判兑现；两个板块走势分化时判定会偏。历史兑现记录、BT-28 的板块归属都带着这个口径。日报三栏新卡在展示侧另加了平手规则（取名称里含该词的板块），与引擎口径不一致。
**建议修法**: 由 Doctor 定「算力」归哪个板块；定后在别名表里只留一处，或给 `map_theme` 加明确的平手规则，并重跑兑现引擎看锚定变化清单。
**预防门禁**: `load_alias` 加自检：同一别名映射到两个不同板块时打印清单（或拒绝运行）。
**来源**: CC 2026-12-03 三栏改版实施中实读实测。
**Doctor 裁定（2026-12-03 夜 · 选择窗）**: ①「算力」「AI算力」归 AI算力，从 `光模块/CPO` 行删掉这两个别名；② 历史兑现记录「先出变化清单再定」，看过清单再决定是否回写。**别名表与正式库截至本注均未改。**
**变化清单（2026-12-03 夜 · 只读重算，未写库、未调 `main`）**: 行情末日 20261203，有效信号 2323 条，结果有变 74 条（`industry_signals` 69、`yuantu_buy_signals` 5）。换锚去向：AI算力 62、半导体 7、光伏 3、消费电子 1、券商/金融 1；其中兑现状态翻转 11 条（closing→dormant 4、dormant→open 4、dormant→closing 3）。清单暂存 `~/Documents/Claude/临时文件/算力别名归AI算力_锚定变化清单_2026-12-03.tsv`。**新发现**：有 12 条没有落到 AI算力——删掉光模块行的两字别名「算力」后，AI算力行的「算力」在同长度别名里排到「芯片」「光伏」等之后，关键词同时含这些词的信号被别的板块先命中。同长度平手仍取决于读表顺序，只删别名治不了根，`map_theme` 需要明确的平手规则。
**v2（2026-12-03 夜 · Doctor 问答板 2A）**: 删掉 `光模块/CPO` 行的「AI算力,算力」，引擎与日报共用 `pick_alias` 四级平手规则：①更长者优先，②同长度时板块名含该别名者优先，③别名表先于补充词，④按板块名排序。实测换锚 88 条：74 条算力信号全部落到 AI算力；另有 14 条副作用与算力无关，其中 5 条状态翻转，#1285 建滔积层板由 AI 改到半导体，看起来改错了。日更班第 4 步 `closure_engine.py --apply` 会在次日自动回写，等于绕过「看过清单再回写」。**Doctor 裁定（22:1x PT · 选择窗）：收窄规则，纠正前先退回。** 22:15 PT 已把两份代码从 `alias-tiebreak` 备份还原，并逐字节核对；别名行改回原值，整库 dump 与改前备份逐字节相同；线上 260 条测试通过。v2 暂存在 `tools/_bak/*.bak_2026-12-04_alias-v2-staged` 与 `tests/_bak/`。v3 的收窄方向：②④只在同一别名重复登记时启用。v3 出清单后交 Doctor 看，看过再上线。
**v3→v4→上线（2026-12-03 夜）**: v3 把 ②④ 收窄到只对重复登记生效，副作用降到 0，但配新表只有 62/74 落 AI算力：删掉别名后「算力」不再属于重复登记，平手规则就不启用了。Doctor 选 (b) 显式钉住，得 v4：换锚 74，74/74 落 AI算力，副作用 0，翻转 7（id 28、53、772、793、799、800、1834）。v4 经未参与实施的审核者独立重算，逐字段 0 差异，PASS_WITH_LIMITS。复验指出，日报侧若共用 `pick_alias`，渊图会有 54 个节点改映射，其中有错映射（如「燃气发电机」→机器人）。Doctor 裁定只上引擎、日报保持原版，测试改为 v4b。日报原版配 v4 引擎时，有 26 个含「算力」的节点改去 AI算力：半导体 19 个、商业航天 7 个，起因是引擎改动，与改表无关。这 26 个目前都不在日报窗口内；商业航天 7 个节点：Doctor 2026-12-03 夜裁定「接受归 AI算力」。上线包经第二位审核者复核，PASS_WITH_LIMITS，上线步骤里的两处实错（回滚顺序、兑现变更文件名）已按复核意见订正。上线按「先代码、后改表」执行：v4 引擎与 v4b 测试 sha 为 e90e0435／13a00644；`.backup` 至 `_bak/recap.db.bak_2026-12-04_alias-v4-golive`，integrity ok，UPDATE 三重 WHERE changes=1，整库 dump 只差这一行；线上 289 条测试 OK；`map_theme` 抽检结果为 AI×4、光模块、半导体；74 条回写留痕清单与 26 节点清单已归档到项目 `docs/`。上线步骤见项目 `docs/算力别名v4上线步骤_2026-12-04.md` 第 5 步次日回读。已知限制：新增的日报冒烟测试守不住回归；每次运行 stderr 都会出一行「封测」自检提示；`bt_case2_relight.py` 重跑结果会变。
**✅ 落签（2026-12-04 · 独立审核 subagent）**: 按 `docs/算力别名v4上线步骤_2026-12-04.md` 第 5 步回读（实跑，recap.db 以 sqlite URI `mode=ro` 打开，未写库）。① 日更班已跑完：`agents/烛阴/logs/2026-12-04-行情拉取与日报.md` 记 18:05 UTC 触发、5c 全部 rc=0、closure 变更 25 条、5d 放回 integrity ok、5f `overall ok`；`recap.db` mtime 12-04 10:07 PST＝`_health.json` 的 `db_mtime_at_check` 18:07:23Z；`docs/兑现变更_20261204_1807.md` 与 `recap.db.bak_2026-12-04_predaily` 在盘。② 第 1 行 `光模块,CPO,光通信`（未被覆盖；predaily 内也已是新值）。③ industry 69 个 id `(69, 69)`，yuantu `(5, 5)`。④ 28、53＝closing，772、793、799、800＝dormant，1834＝open，锚均为 `AI算力/AI硬件/科技硬件`，与 `docs/算力别名归AI算力_回写留痕清单_2026-12-04.tsv` 的 status_V4 7/7 一致；兑现变更 md 的 25 条覆盖这 7 条（另 18 条为当日正常变化）。5b 两个分支均未触发。⑤ 线上 `tools/closure_engine.py` sha256 `e90e0435…`、测试 `13a00644…`、`gen_daily_report.py` 仍 `32ae249c…`；`python3 -m unittest tests.test_alias_tiebreak_2026_12_04` Ran 29 OK。⑥ 第 6 项：26 个节点的 node_id 与名称在 `outputs/烛照九阴日报_20261204.html` 中 0 命中，均不在窗口内，本项本次无可核对象。限制：未跑全量 289 条测试；上文「已知限制」三项不属本条验收点，仍在。

## [NOTE-20261203-002] 半导体设备板块接入首版：设备关键词过宽造成误归、正文层顺带提及被当成设备、成份缺数时各处口径不一、新板块挤占榜位
**状态**: 🔄 ① D1/D2 已再修并经复验 PASS、② 已过二审、③④⑤ 与 D3 待 Doctor 取舍（2026-12-05 再修见末条追记；③④⑤/D3 仍挂烛照专场 TODO）（原：🔄 已修待再修（2026-12-04 未参与实施的审核者二审：① FAIL、② PASS，见下「二审追记」；③④⑤未改，待 Doctor 取舍，已挂烛照专场 TODO））（原：🔄 已修待验（①②已改并补测试，修后未二审；③④⑤未改，待 Doctor 取舍））
**优先级**: 🟡 中（影响信号锚到哪个板块，进而影响兑现判定；定时班每日自动回写）
**触发场景**: 2026-12-03 夜新立「半导体设备」板块（10 只个股等权篮子），未参与实施的审核者独立复核（判 PASS_WITH_LIMITS）。
**硬证据/最小复现**: 审核者对真实别名表实测——① 裸词误归：「销量测算上修」「流量测试」命中「量测」，「第三方测试机构」命中「测试机」，「矿石分选机」「光伏清洗设备」「光伏PECVD设备」被归半导体设备；② 正文层误归：信号 415「事件催化/抢出口」正文是「关税范围…不含半导体设备」、410／424 是洁净室、195 是中芯国际稼动率，首版都被改锚到设备；③ 成份缺数口径：引擎与日报主线榜按当日可用只数降级出数，日报渊图增量栏 `_r5` 与自复盘 `_basket` 要求成份全有否则缺数，主题强度按共同交易日取轴（拓荆科技 2026-06-29 至 07-10 停牌即为实例）；④ 2026-12-02 主线榜前三里光模块被新板块挤出，而容量宽度计数不含新板块，「合格数」与「宽度」口径不再一致；⑤ 残余误归：「薄膜沉积材料／前驱体」「半导体设备材料／零部件」仍会归设备，「晶圆厂扩产」仍被既有词「晶圆」带到 AI算力。
**根因**: 引擎是子串最长匹配，没有否定词与行业限定；首版照设备工艺名直接列词，没有先拿真实别名表和存量信号做反例实测。正文层匹配对「顺带一提」没有区分。
**影响面**: `tools/closure_engine.py` 的 `ENGINE_HINTS`、`map_theme`；`recap.db.sector_alias`；日报主线榜与机会栏；每日定时班 `closure_engine.py --apply` 的回写结果。首版变化清单 20 条里有 7 条属误归。
**已做修法**: ① 设备补充词与别名表行一律改成带限定的写法（量测设备、半导体清洗设备、测试分选机、测试机国产等），去掉「晶圆检测」；② 新增 `CONTENT_FALLBACK`：正文层命中设备词时落回原半导体主线，与接入前行为一致；③ 测试补反例 12 条、正文层 2 条。修后只读重算：改锚 13 条（全部是关键词层面的设备信号），状态翻转 5 条，原 20 个主线超额逐日零差异，全量测试 258 条通过。
**建议修法（未做）**: ③ 定一个缺数口径并让各处一致；④ 定新板块是否参与榜位与容量计数；⑤ 给 `map_theme` 加否定词或行业限定能力。
**预防门禁**: 往 `ENGINE_HINTS` 或别名表加词之前，先用该词对存量信号关键词做子串扫描并列出命中，再配至少同数量的反例测试。
**二审追记（2026-12-04 · 未参与实施的审核者 subagent · 实跑，正式库只读、未运行 --apply；本场未改代码）**: ② PASS——`CONTENT_FALLBACK` 在盘且生效，信号 415／410／424／195 落回原半导体主线，清空它测试报红。① FAIL，三处：D1 条目点名的反例「光伏PECVD设备」仍归半导体设备（`map_theme("光伏PECVD设备", "", pairs)` 返回 `('半导体设备','hint')`；补充词「CVD设备」是其子串且长于「光伏」），`closure_engine.py` 第 100–101 行注释称 PECVD 已收紧与实际不符，测试 `NEG_ANY` 无此条；D2 测试守不住两处——把「晶圆检测」加回补充词、把「CVD设备」改回裸「PECVD」，10 条测试仍全过；D3「一律带限定」不成立——CVD设备／ALD设备、热处理设备、封装设备、外延设备、划片机／固晶机、键合机／键合设备、量测设备、测试机台、离子注入、薄膜沉积、探针台只带「设备／机」后缀、无行业限定，自构反例（光伏CVD设备、钢铁热处理设备、食品封装设备、LED划片机、锂电量测设备等约 22 个）都归半导体设备。存量影响：2323 条信号重算锚到设备 13 条，无跨行业误归，D1、D3 属前瞻风险；其中 1705、2091 两条归属可商榷。未核：全量测试 258 条、首版词表原貌、下一次定时回写结果。D3 的口径与 ⑤ 的行业限定能力一并在专场定；D1、D2 的最小修法＝收紧「CVD设备／ALD设备」并在 `NEG_ANY` 补两条反例，修后再开一轮复验。
**来源**: 未参与实施的审核者 subagent 2026-12-03 夜实跑（80 余个关键词对真实别名表实测、旧新两版只读重算比对）；CC 修复后实跑。PRD `logs/checkpoints/2026-12-03_半导体设备篮子接入_PRD.md`。
**追记 2026-12-05（D1/D2 再修 · GAI 未关闭项处理场 · 实施者自验，待未参与实施的审核者复验）**: 按二审最小修法：`tools/closure_engine.py` 设备补充词「CVD设备」「ALD设备」改为「半导体CVD设备」「半导体ALD设备」，第 100–106 行注释订正（删去「PECVD 已收紧」的不实说法，列明 D3 残余词）；`tests/test_semi_equip_basket_2026_12_03.py` 的 `NEG_ANY` 补「光伏PECVD设备」「光伏ALD设备」与存量信号 1672 原文（含「硅光晶圆检测」）三条。自验：设备测试 10/10、全量 371 条通过；进程内变异四种（CVD设备、ALD设备改回裸词，补充词改回裸「PECVD」，加回「晶圆检测」）各报 1 失败；新旧两版对 `industry_signals` 全部 2143 条只读对拍映射差异 0（存量无一条含 CVD设备／ALD设备／PECVD）；「光伏PECVD设备」现归光伏。备份 `tools/_bak/closure_engine.py.bak_2026-12-05_cvd-tighten`、`tests/_bak/test_semi_equip_basket_2026_12_03.py.bak_2026-12-05_cvd-tighten`。D3（其余只带「设备／机」后缀的词）未动，归专场。
**复验追记（2026-12-05 · 未参与实施的审核者 subagent · 实跑）**: D1/D2 再修 PASS——diff 范围与声明一致；全量 371、设备 10 条通过；进程内变异 6 种（含审核者自加裸「CVD」）各报 1 失败、0 导入错误；`industry_signals` 2143 行、`yuantu_buy_signals` 209 行新旧对拍差异均 0；「光伏PECVD设备」「光伏ALD设备」现归光伏、「锂电ALD设备」归锂电、「半导体CVD设备」仍归设备。限制：裸「CVD设备」「PECVD设备」现为未匹配（原归设备），存量无此写法，归 D3 专场一并定。

## [NOTE-20261204-001] `fetch_kr_stocks.py` 显式写本机时间：`intl_index_daily.updated_at` 同一列混着 UTC 与 PST 两种口径
**状态**: ✅ 已闭（2026-12-04 未参与实施的独立审核 subagent 复验 PASS：修后首次行情班 2026-12-04 02:31 PST 写入的 KR_HYNIX/KR_SAMSUNG 各 14 行 updated_at 均为 UTC 空格格式 `2026-12-04 10:31:05`）（原：🔄 已修待验（2026-12-03 Doctor 问答板 3A · `scripts/fetch_kr_stocks.py` 的 INSERT 去掉 `updated_at` 列，交给表默认 CURRENT_TIMESTAMP，与同表 `fetch_intl_index.py` 写法一致；历史 240 行不动；新测试 `tests/test_fetch_kr_stocks_utc.py` 2 条（源码不写 updated_at、真实建表语句下默认值为 UTC 空格格式），旧代码下 1 失败 1 错；备份 `scripts/_bak/fetch_kr_stocks.py.bak_2026-12-04_utc-default` · 2026-12-03 夜未参与实施的 subagent 独立复验 PASS：diff 只有一处，新测试 2/2，换回旧代码 1 败 1 错，全量 260 OK，表默认值实读为 CURRENT_TIMESTAMP · 剩下一次行情班实库回读，看 KR 行写成 UTC 空格格式后即可落 ✅）（原：⚠️ 已知风险（2026-12-04 登记；未改代码、未改库）））
**优先级**: 🟢 低
**触发**: 2026-12-03 GAI 错题本积压续场，未参与实施的审核 subagent 逐表核 `market_data.db` 的 `updated_at` 口径（剑酒青丘 NOTE-20261203-002 转 📌 前）。
**硬证据/最小复现**: `intl_index_daily` 建表默认 `CURRENT_TIMESTAMP`（UTC），8724 行为空格格式 UTC（如 12-03 美股腿 `22:00:32`，对应 14:00 PST 收盘班）；KR_HYNIX、KR_SAMSUNG 共 240 行为 `2026-12-03T02:30:43` 这种带 T 的本机时间，写入方 `scripts/fetch_kr_stocks.py:90` `datetime.datetime.now().isoformat(timespec="seconds")` 显式覆盖默认值（审核者实读建表语句、列值、源码三处一致）。
**根因**: 写入方自带时间戳且用本机时区与 ISO 格式，没有沿用表默认值。
**影响面**: 按 UTC 读会把这两条的写入时点读错 8 小时；按字符串取 `MAX(updated_at)` 会被 T 格式行占住（'T' > ' '），得到错的「最新写入」。数值列不受影响。
**建议修法**: 写入方不再显式写 `updated_at`（交给默认值），或改写 `datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')`；历史 240 行是否改写走行情库正式写入链，归 Doctor／写者收敛方案定。
**预防门禁**: 向共用库写时间戳列前先看建表默认值；同一列只允许一种时区与格式。
**来源**: 2026-12-03 审核 subagent 报告（剑酒青丘 NOTE-20261203-002 核验 C 项）。
**✅ 落签（2026-12-04 · 独立审核 subagent）**: ① 实读 `scripts/fetch_kr_stocks.py:86-90` INSERT 列为 `(trade_date,code,symbol,name,kind,close,pct_chg,source,note)`，不含 `updated_at`；② 实跑 `python3 -m unittest tests.test_fetch_kr_stocks_utc -v` → Ran 2 tests OK；③ 实读 `~/Documents/Database/Market-Data/market_data.db`（只读）：KR_HYNIX、KR_SAMSUNG 各 14 行（含 trade_date 20261204）updated_at＝`2026-12-04 10:31:05`（UTC，＝02:31 PST，与库文件 mtime 12-04 02:31 吻合）；带 T 的旧行各 107 行、最晚 `2026-12-03T18:06:59`，早于修复（脚本 mtime 12-03 21:58），修后无新 T 行。附注：INSERT OR REPLACE 覆盖窗口内的旧行已随正常取数改成 UTC，原「历史 240 行」现剩 214 行 T 格式，历史行处置仍按原条归 Doctor／写者收敛方案。

