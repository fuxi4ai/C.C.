---
title: 司南 · GOTCHAS（已知坑）
tags: [司南, gotchas]
created: 2026-05-14
updated: 2026-12-01
status: active
type: resource
project: 司南
---

# 司南 · GOTCHAS（已知坑）

> 排查超过一轮的问题都该记录在这里。CC 遇到报错并解决后**立即**回写，无需 Doctor 提示。
> 本文件即权威（原写「实时操作日志在 `Projects/司南/GOTCHAS.md`」，该文件不存在 · 2026-11-05 审计订正）。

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

## [ERR-20261104-001] 官方壳 Code 标签与 Cowork 标签是两个执行面，适配卡只按 Cowork 写
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：指令卡 L32 已有「〇 · 执行面订正」节、L93 云端启用 22 为独立审核者 list_triggers 实读口径）
**优先级**: 🟡 中
**触发场景**: 2026-11-04 Doctor 在官方订阅的 Code 标签要求核查 Gateway→官方迁移，指令卡的注册表、skill、artifact 步骤均按 Cowork 写。
**错误信息**: Code 标签 `list_scheduled_tasks` 返回 0；`list_artifacts`（claude-artifacts）返回空；工具集无 `update_artifact`、`request_cowork_directory`；工具说明写明任务存于 `~/.claude/scheduled-tasks/`；24 个活班 prompt 中 16 个依赖 Cowork 工具或沙箱路径（镜像关键词扫描，未实跑）。
**解决方案**: Doctor 裁定班与看板留 Cowork；指令卡增「〇 · 执行面订正」节。Cowork 注册表现状仍待该标签实读。
**预防措施**: 切环境核查前先确认执行面（Cowork / Code / Gateway）；不用 Code 标签的注册表读数判定 Cowork；复原清单与沿革须按执行面区分。

## [ERR-20261104-002] 改 MCP config 的顺序给反：指令卡写「改完 ⌘Q 重启」，与已沉淀的「先退出→再改→再启动」冲突
**状态**: ✅ 已修复（2026-11-04 未参与实施的审核者 subagent 独立核验代签 · 签字分轨事务性项）
**优先级**: 🟡 中
**触发场景**: 2026-11-04 官方壳改 `ELEVENLABS_MCP_BASE_PATH`（→ `~/Documents/Claude/临时文件`）+ 补 `ELEVENLABS_MODEL_ID=eleven_v4`。CC 照 `references/scheduled-live-mirror/官方端适配指令卡-2026-11-04.md` 第三步第 3 项（「改完 ⌘Q 完全重启」）给出命令，Doctor 在 app 运行中改了 `~/Library/Application Support/Claude/claude_desktop_config.json`。
**错误信息**: 尚无报错；风险＝运行中的 app 退出时按内存副本回写 config，改动被完整复原（2026-09-23 Claude-3p 壳实证：改后新路径 0 命中、文件回到改前 2588 B）。改后实测落点仍为 `~/Documents` 根（未重启，属预期）。
**解决方案**: 正确顺序＝先 ⌘Q 退出 app → 回读 config（若被复原则重跑改配）→ 再启动 → 新一轮 TTS 实测落点＋播放。指令卡第三步第 3 项须按此序订正。
**预防措施**: 凡改长驻进程持有的配置文件，先退出消费方再改（同族：`海螺姑娘/architecture/决策记录.md` 2026-09-19 条坑 (a)、`permanent/经验库.md` 同族化归「默认先怀疑输入被回写」）；给 Doctor 改配命令前先 grep brain 该配置的既往坑。
**来源**: 2026-11-04 /resume 场（Doctor 指「brain 里找」后回查得出）
**进展（2026-11-04 10:36 PST · 实测）**: 退出后回读官方 config——改动仍在、**本次未复现回写 (a)**（12240B · BASE＝`临时文件` · MODEL_ID＝`eleven_v4`）；重启后 `output_directory="."` 实测落 `~/Documents/Claude/临时文件/`、play_audio 通过 ⇒ BASE＋白名单已切。未定：不传 model_id 时默认模型是否为 eleven_v4（Doctor 听感报「音色不对」，显式 v4 A/B 待 Doctor 回听）。指令卡第三步第 3 项顺序订正仍待做。
**进展（2026-11-04 10:4x PST）**: 显式传 `model_id=eleven_v4` 的 A/B 段 Doctor 回听「没问题」⇒ 音色差异来自默认模型，env `ELEVENLABS_MODEL_ID` 未作默认生效（原因未核；对策＝调用一律显式传 model_id，Settings 本已写明）。指令卡第三步第 3 项已按正确顺序订正并注执行结果；TODO 模式切换条 ⑥ 同步。待未参与实施的审核者独立核验后落签。

## [ERR-20261104-003] 混合方案（云端 14 班 + Gateway 留 10 班）与「两壳只能单开」冲突：官方 app 开着时 Gateway 班不跑
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：混合方案已被 Doctor 裁「留官方、推看板班也上云」取代，指令卡 L60 与 TODO.md L48 同载「Gateway 24 班已全停、云端已启用」，余项归 TODO L48）
**优先级**: 🔴 高
**触发场景**: 2026-11-04 迁移完整性检查（/resume 场 · 只读）。指令卡〇c 定「推看板 8 班＋巡检周班＋sessions 盘点留 Gateway」，同时云端 14 班绑本机 Mac、须官方 app 在线（device bridge）。brain 既有铁律「两壳只能单开」（`司南/Gateway-Official适配/Gateway-Official适配.md` 八律 #3、`回切操作卡.md` L45）。
**错误信息（硬证据 · 盘上 mtime 实读 UTC）**: Gateway 班今日产物全部停在 15:08–15:31（＝07:08–07:31 PST，烛阴日志自述「定时触发 07:09 PST，早于 cron 名义 10:00」＝开 app 补跑昨日漏班）：recap 课件入库 15:08 · 课件审核 15:08 · 句芒行情 15:08 · 烛照日报 15:13 · cockpit.db 15:19 · risk-daily.html 15:31。此后 cron 名义 09:00/09:30/10:00/11:00 PT 各班均无追加（日志「同日二次触发追加复核段」未见、mtime 未动）；guanxing Gateway 班（07:30 PT）当日无产物。⇒ 推断 07:3x PST 起 Gateway app 未运行（与官方 app 单开），留 Gateway 的 10 班当日起实际停摆。**单开的成因（app 级互斥 vs 习惯性单开）未核**。
**解决方案**: 待 Doctor 裁（方向性）：①实测两 app 能否同时常开；②若互斥，推看板 8 班需另择落点（如手动推/改看板形态/等平台给定时任务 update_artifact）或回到整壳切换；③回切操作卡补云端触发器回切段（现卡 10-21 版，零云端内容）。
**预防措施**: 混合部署前先核「两边调度器是否能同时在线」；切壳后首日按 cron 名义时刻抽查一班产物 mtime，别只看「班已启用」。另：Doctor 打开 Gateway app 去停班时，app 启动会先补跑漏班（今日 07:0x 实证）——写库类 6 班可能在停之前先补跑一次，与云端双写。
**来源**: 2026-11-04 /resume 场「继续迁移完整性检查」
**进展（2026-11-04 19:35 UTC）**: Doctor 确认两 app 不可能同开（单开成因＝app 级互斥，已核）。Doctor 裁「留官方，推看板班也上云」：推看板 8 班改为云端照跑、推送入待推队列 `brain/.tmp/pending-artifact-push.jsonl`、交互会话补推；云端启用 22（21 定时 + 1 按钮触发）；回切操作卡已补云端段。仍待：Doctor 停 Gateway 24 班、各班首跑核对、scheduler-weekly-audit / sessions-monthly-audit 无云端可行形态（暂停，/resume 兜底）。


## [ERR-20261104-004] 经验索引只扫 brain/{项目}/GOTCHAS.md，漏掉 Projects/ 下的 canonical GOTCHAS，/resume 把开放条目报成 0
**状态**: ✅ 已修复（2026-11-04 Doctor 回复「ok」验收 · CC 代记；独立复验 PASS_WITH_LIMITS，限制见修法与会话报告）
**优先级**: 🟡 中
**触发场景**: 2026-11-04 夜 Code 标签 /resume 后重建经验索引，核对当日新条目时发现。
**硬证据/最小复现**: `.tools/build_experience_index.py` L118 取 `os.path.join(BRAIN, d, "GOTCHAS.md")`。重建后索引总览「白泽大宗：11 条（开放 0）」，`Projects/Financial/白泽大宗/GOTCHAS.md` 实有 12 条 `## [ERR`、状态行 🔄/⚠ 6 条；ERR-20261104-001（哨兵）在索引内命中 0。
**根因**: 生成器按 brain 目录枚举来源，未覆盖 canonical 落在 Projects/ 的项目。
**影响面**: 白泽大宗确认受影响；`Projects/` 下风险日报 3 条、星空 2 条、DVA 2 条、EAL 1 条是否已被 brain 侧覆盖未核。/resume 的「经验召回」会低报开放数。
**修复/建议修法**: 生成器增加 Projects/ 下 canonical GOTCHAS 来源，并处理与 brain 同名件的去重；属行为变更。已实施（首轮独立复验 FAIL 后补全）：生成器增 `PROJECT_SOURCES` 白名单（白泽大宗、白泽观星、风险日报、星空、海螺姑娘、EAL），解析 `[ID]`、`GOTCHA-NNN:`、`G-NNN —`、`- **EAL-… ·**` 四种条目；Projects 来源用 `project_status`（同行有开放词即判开放）；总览分列「开放／未标」；带状态行而未解析的标题写入索引头。DVA 历史副本、烛照九阴指针、PEC、O MY HTML 不纳入并在索引头写明。备份 `.tools/build_experience_index.py.bak_before_projsources_2026-11-04`，测试 `.tools/test_build_experience_index.py`。
**预防门禁**: 重建后看索引头 ⚠ 告警（来源缺失／解析为 0／未解析标题／编号重复），并对拍各来源条目数与索引条数；引用「开放 0」前先核该项目 canonical 位置。
**口径（2026-11-04 Doctor 裁）**: 「待 Doctor 提交、待班首跑」这类残留不算开放，生成器词表不扩；由状态行负责人更新状态行。
**来源**: 2026-11-04 Code 标签会话，实读生成器与两份 GOTCHAS。


## [ERR-20261104-005] 「停用 Gateway→镜像」只改了文档，`scheduler_snapshot.py` 每次运行仍覆盖 live/ 与 artifacts/
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS 代签 · 证据：scheduler_snapshot.py L493 MIRROR_ENABLED=False、两镜像函数提前返回，test_scheduler_snapshot_no_mirror.py 实跑 6/6 PASS）
**优先级**: 🔴 高
**触发场景**: 2026-11-04 夜核对适配未闭项。指令卡写明 `live/<班>/SKILL.md` 是云端班正文真源、须停用 Gateway→镜像，并作废了 1.1 的 rsync。
**硬证据/最小复现**: 旧版 `main()` 无条件调用 `mirror_live_tree()`（从 `~/Gateway-workspace/Scheduled` 覆盖 live/，并 unlink Gateway 没有的文件）与 `mirror_artifacts()`。20:50 快照自述「Artifacts：10 个（拷 4）」；工作区 4 个 artifacts/index.html 的 SHA 与 Gateway 全等。`test_scheduler_snapshot_no_mirror.py` 对旧版 5 项 FAIL。
**根因**: 裁定只落到指令卡与 rsync 命令，没有追到同样执行镜像的脚本（影响面未列全，G-X151 族）。
**影响面**: 20:50 那次运行未改动 live/（更新 0 · 移除 0），文件级与 Gateway 全等；更早的运行有没有冲掉未提交改动，无证据。一旦修改 live/，下一次 S1 就会把改动冲掉。README、定时任务清单与周班 prompt 里的 rsync 同样危险：本地文档已改，云端 prompt 须在 Cowork 核改。**停用的代价**：`_artifacts_manifest.txt` 冻结在 11-04 20:50，幽灵检测失效；`eal_gate_check.py` 判据 6 要求盘上文件与 manifest 一致，`render-event-attribution-artifact.mjs --write` 改动镜像后会 FAIL（读码推断，未实跑）；manifest 如何处理归 Cowork 侧（2026-11-04 Doctor：定时任务和 Artifacts 交给 Cowork）。
**修复/建议修法**: 增 `MIRROR_ENABLED=False`，两个镜像函数提前返回；面① 标题注明 Gateway 已冻结；回切卡补恢复步骤。备份 `.tools/scheduler_snapshot.py.bak_before_nomirror_2026-11-04`。
**预防门禁**: `.tools/test_scheduler_snapshot_no_mirror.py`（HOME 指向临时目录）。
**附带发现**: `test_scheduler_snapshot_staleness.py` 在本沙箱新旧版都报失败，因夹具落在 `/tmp` 下被判「日志落 /tmp」，非本次引入（独立审核者换 TMPDIR 后新旧版全过）。
**来源**: 2026-11-04 Code 标签会话。

## [ERR-20261104-006] 「先备份再覆盖」的固定名命令被判定「重跑也无妨」，重跑后旧版备份被冲掉
**状态**: ✅ 已修复（未参与实施的 subagent 独立核验代签 · 2026-11-05 · 判定：PASS_WITH_LIMITS）（2026-11-05 00:41 Doctor 终端已还原备份；实读 SHA-256 前 16 位 `98b4d81eff085d50`、4559 B，与重跑前记录一致；安装位 `860820684dff4a59`、9401 B 未动，与 portable 逐字节一致）
**优先级**: 🟢 低
**触发场景**: 2026-11-04 更新 `~/.claude/CLAUDE.md`。命令为 `cp 安装位 安装位.bak_2026-11-04 && cp portable 安装位`。CC 回报时写「末尾的 cp 重跑也无妨」，Doctor 随后重跑。
**硬证据/最小复现**: 重跑前备份 SHA-256 前 16 位为 `98b4d81eff085d50`（4559 B）；重跑后备份与安装位同为 `860820684dff4a59`（9401 B），mtime 同为 23:41:24。
**根因**: 备份目标是固定文件名，第二次执行时「安装位」已是新版，于是用新版覆盖旧备份。CC 只判断了覆盖安装位这一半是幂等的，漏看备份这一半。
**影响面**: 仅这一个备份文件。旧版内容未丢：`git show 06bb8e8:portable/claude-code/CLAUDE.md` 的哈希与字节数均与旧备份一致。安装位本身正确。
**修复/建议修法**: 从 `06bb8e8` 取回旧版写回备份文件（`~/.claude/` 不在 CC 写入范围，由 Doctor 终端执行）。
**预防门禁**: 给 Doctor 的备份命令用不覆盖写法（`cp -n`）或带时间戳的文件名；声称「可重跑」前，逐段核对命令每一步在第二次执行时的结果。
**来源**: 2026-11-04 Code 标签会话。

## [ERR-20261105-001] 内联型云端班改 prompt 不回写 `live/` 镜像：3 班镜像落后云端（scheduler-weekly-audit 双向分叉）
**状态**: ✅ 已修复（2026-11-05 · 未参与实施的审核者 subagent 独立复核后落签 · 详见下方复核行）
**优先级**: 🟡 中
**触发场景**: 2026-11-05 五维审计（双源漂移维度）：`list_triggers` 实读 24 班云端 prompt，与 `references/scheduled-live-mirror/live/<班>/SKILL.md` 去 frontmatter 逐行 diff。15 个内联型班中 12 班零差异，3 班有差。
**硬证据/最小复现**: ① `market-data-daily-update`：云端步骤 3/6/7 为 11-04 试跑订正（直连 api.tushare.pro、`--db`、`MARKET_DB`/`DOTENV` env），镜像 mtime 10-16 仍写已不存在的 `09-tushare-pro`/`01-scripts`；② `us-close-backfill`：云端「前置〇」已改官方云端口径，镜像仍写 `request_cowork_directory` + `/sessions/*/mnt/烛照九阴`；③ `scheduler-weekly-audit`：云端（updated 11-05T04:41Z）含「0. 云端任务体检」整节 + PushNotification 段，镜像（mtime 11-05 05:46Z，**晚于云端**）无这两段但独有 ERR-20261104-005 引用句——两侧各有对方没有的内容。
**根因**: 引用型 9 班的真源在镜像、改镜像即生效；内联型 15 班的真源在云端 prompt，`update_trigger` 改完没有「回写镜像」这一步（Step 0 系从 `.tmp/scheduler-audit-step0-draft-2026-11-04.md` 草稿贴上云，草稿未并入镜像）。
**影响面**: 镜像是「24 班操作说明（只读参考）」与 Doctor 终端 SHA 往返的基准；失真后按镜像跑必失败（①②），或审计对拍时误判（③）。
**修复/建议修法**: ①② 已于 2026-11-05 以云端实读文本覆盖镜像对应段（备份 `.bak_2026-11-05_auditfix`）。③ 两选项：(a) 以云端为真源覆盖镜像并把 ERR-20261104-005 句并入；(b) 把该班改成引用型（wrapper 指镜像），此后只改镜像——需 `update_trigger`，属调度变更禁手，归 Doctor。
**预防门禁**: 凡 `update_trigger` 改内联型班的 prompt，同一轮必须回写 `live/<班>/SKILL.md` 并跑一次 diff（可复用本次 `/tmp/cmp.py` 思路：去 frontmatter + 去统一前置段后 difflib）；长期解法＝内联型班逐步改引用型，消灭第二真源。
**来源**: 2026-11-05 五维审计（审计员 A 只读报告 + 主会话 `list_triggers` 实读回写）。
**独立复核（2026-11-05 · 未参与实施的审核者 subagent）**: PASS_WITH_LIMITS — 本批 A-D 共 18 项复验：28 份 .bak 齐、diff 无越界、新指向全部在盘、三套测试全绿、镜像两班与云端 prompt 逐段一致、台账 NF==9 且 ⑧⑨⑩⑪→㉒㉓㉔㉕ 无误，17 项 ✓；第 11 项中 3 处「历史叙述路径」被当死链误换致语义反转（`DVA/architecture/决策记录.md` L200 与 `permanent/经验库.md` L473 的孤儿路径 `~/Documents/Claude/Documents/Database/` 本是故意写错的历史实例、现与「多一层 /Claude/」自相矛盾；`白泽大宗/周日工作流-接手指南.md` L122 把现役单一真源 `Database/宏观-大宗商品/business_breakdown.db` 写成「已归档·不再使用」，正确指向应为 `data/archived/business_breakdown.db.项目本地遗留_20260615`），须从同名 .bak 回滚该 3 行；限制：① 镜像比对为逐段目视、非机器 difflib；② 索引总条数实跑 1156（声明 1155，差 1 条疑为本批后他处新增，无基线快照不可归因）；③ DVA 索引仍判 BUG-20260819-001 为 🔄 系 status_of 既有 mark 优先序（🔄 先于 ✅）、非本批回归，但 DVA「开放 4」因此虚高 ≥1；④ 「24 班」计数未逐一复核（list_triggers 现为 26 条含 1 条一次性提醒与 11-05 07:05 新建的 Sessions monthly audit）；⑤ us-close 镜像开头双 frontmatter 为既有、未在本批范围。状态行保持 🔄（③ scheduler-weekly-audit 分叉待 Doctor）。
**复核后处置（2026-11-05 · 实施者）**: 第 11 项 3 处语义反转已处理——`DVA/architecture/决策记录.md` L200 与 `permanent/经验库.md` L473 的故意记录的错位路径从 `.bak_2026-11-05_auditfix` 逐行回滚；`白泽大宗/周日工作流-接手指南.md` L122 改指归档实名 `data/archived/business_breakdown.db.项目本地遗留_20260615`（在盘）。此三处订正由实施者自做，未经第二轮独立复核。
**独立复核 ②（2026-11-05 · 未参与实施的审核者 subagent）**: PASS_WITH_LIMITS — 问答板 12 项执行批（1A·2A·3A·4A·5A·6ABC·7A·8A·9A·10A·11A·12A）逐项实读实跑全 ✓，无 FAIL 项；③ 镜像↔云端对拍 零差异（list_triggers 实取 trig_011UyLtY1qyiTT1YbdJ5Q6Hz prompt · updated_at 2026-11-06T04:49:21Z · 去前置段后与镜像去 frontmatter 正文 112 行逐行 difflib 零差异 · 镜像含「0. 云端任务体检」「PushNotification」「ERR-20261104-005」）；限制：① 12A STL-168 consumer 第 1 项所指 `渊图/architecture/决策记录.md` 在落签后又被 11-05 法案入图批顶部插入 8 行，现 sha256 前16 为 3383cc8f（受理时值 dd2aafc1 经去插入行重算可复现）、所引 L2793 现为 L2801——回执为时点快照、指针已漂；② 12A STL-169 `outcome_observed:true` 偏满：原行 evidence 预告的「Fuxi 回线后冻结体系复跑」尚未发生（仅「加仓侧研究引用」支满足），建议改 null、未改文件；③ 6B 原位残留除 11-04/11-05 命名件外另有 `references/scheduled-live-mirror/official_pre_sync_2026-10-21/**/SKILL.md.bak_*` 9 件（冻结快照目录内、未动）；④ 1A 星空 Projects 指针 frontmatter 含两行 `updated:` 重复键；白泽大宗并入段较 Projects 备份少末尾 1 个空行（strip 后逐字节相等）；⑤ 4A updatedfill 备份实数 58（含 .skills/portable brain-save 两件）非 56；⑥ 2A 云端 prompt 系由 list_triggers 返回 JSON 人工转录入 /tmp 再比，非程序直取。

**追记（2026-11-14 · 同根新形态 · ⚠️ 已知风险）**: 引用型班也会分叉——班 prompt 的「看板推送」覆盖段（2026-11-12 起）取代了正文 Stage 4 的 `update_artifact` 写法，但 `live/<班>/SKILL.md` 正文的旧写法没标注。硬证据：2026-11-14 Code 侧只读镜像即判「白泽周班推不上」，同日 Cowork 补推场也据镜像提出同一疑虑；`RemoteTrigger get trig_01Q6uYGehyN5tpEnazW5ht1U` 实读线上 prompt（updated_at 2026-11-13T05:18Z）才见覆盖段、证伪该判断。镜像正文仍含 `update_artifact` 的班共 8 个（baize-weekly-report 4 处 · zhuzhao-market-fetch-daily-report 3 · event-attribution-watch / longyu-weekly-dualscorer / refresh-asset-dashboard / refresh-risk-daily 各 2 · longyu-equity-thesis-weekly / xboard-daily-repush 各 1，grep 计数）。已处置：baize 镜像 Stage 4 ② 前加「已被云端班规覆盖」注（备份 `_bak/SKILL.md.bak_2026-11-14_stage4-push-note` · Doctor 终端提交 890a147）；其余 7 班未动。预防门禁：判断定时班会怎么跑之前，先 `RemoteTrigger get` 读线上 prompt 的覆盖段，不凭镜像正文下结论；班 prompt 加覆盖段时，同轮在镜像对应步骤前标注。来源：2026-11-14 白泽大宗会话（agents/白泽/logs/2026-11-14-待核验四态与持续性断更修复及看板重渲.md）。

## [NOTE-20261105-001] 状态行写「✅ 已闭 ← 原：🔄 已修待验」会被经验索引判为开放
**状态**: ✅ 已修复（2026-11-07 未参与实施的审核者 subagent 独立复验 PASS_WITH_LIMITS 代签 · 证据：备份 diff 改动面仅限 status_of 切分/2A 文案/30A 射程与 rc 2，自写 8 例 status_of 全对，test_build 23/23、test_parity 9/9，`--name damper` rc 0 / `--name zzz_not_exist` rc 2，DOCS_DIR 重建后司南 1104-001/003/005、龙鱼 0819-001、海螺 0708-001、烛照 1008-003/1104-001、风险 1103-001、DVA 0819-001、EAL G-020/021/024 索引均 ✅；限：默认射程改后 `check_skill_parity.py` 无参跑因 QA/gsap-frontend/handshake-consumer 无 portable 而 rc 1，project_status() 未改仍靠写法甲）
**沿革**: 🔄 已修待验（2026-11-07 Doctor 裁乙·改生成器，实施者自验 6/6，待独立复验）
**优先级**: 🟢 低
**触发场景**: 2026-11-05 五维审计重建索引后，`DVA/GOTCHAS.md` `BUG-20260819-001` 等条正文状态行为「✅ 已闭（2026-11-05 …）← 原：🔄 已修待验（…）」，索引仍判 🔄，DVA「开放 4」虚高 ≥1。
**硬证据/最小复现**: `.tools/build_experience_index.py` `status_of()`：取状态行后按 `("🔄","⚠","✅","⏳","📌")` 顺序逐个 `in` 判，🔄 先命中即返回；`project_status()` 同理（OPEN_TOKENS 先于 CLOSED_TOKENS），注释自述「同一行既有开放词又有闭合词时判开放：宁可多报，不低报」。
**根因**: 生成器把「状态行里出现过的词」当「当前状态」，而落签惯例喜欢在同一行保留旧状态作沿革（「← 原：🔄」）。两者各自合理、合起来必误判。
**影响面**: 所有在状态行内保留旧状态词的 ✅ 条目（DVA 至少 2 条）；/resume Step 1.5 的「开放 N 条」计数。
**修复/建议修法**: 甲 · 写法侧——落签时把旧状态移到下一行「**沿革**:」，状态行只留当前 mark（不改生成器、不改设计初衷）；乙 · 生成器侧——状态行若含「← 原」/「原：」分隔，只取分隔符之前的部分判 mark。二者取一，归 Doctor 裁；本条只登记。
**来源**: 2026-11-05 五维审计（审计员 D 发现 · 独立复核 ① 第 15 项确认非本批回归）。

## [ERR-20261130-001] 巡检班「云端任务体检」判据对平台挂起失明：device_absent 挂起时 enabled 被置 false，四条判据全部绕过
**状态**: 🔄 已应用到线上班待首个周班回读（2026-12-04 Cowork 整篇替换 scheduler-weekly-audit prompt；CC 经 RemoteTrigger get 独立回读：线上 6705 字、sha256 `8c1a2c3c14a0`，与 `临时文件/scheduler-weekly-audit_prompt_new_2026-12-04.md` 逐字节相等，enabled=true、cron `0 20 * * 0` 未动，updated_at 2026-12-05T06:12:32Z）（原：🔄 改法已出、待 Doctor 应用到线上班（2026-12-04 Doctor 问答板 12A：取甲＋乙并加绑定检查——判据 (a) 改为「suspension_reason 或 ended_reason 非空，不论 enabled」；新增「enabled、挂了 Mac 文件夹而 bound_device_uuid 为空＝绑定丢失（G-X311）」，返回无该字段时跳过并记 binding_check=unavailable；新增 3b「enabled=false 且两个原因都空＝主动停用不报」。线上现文 `trig_011UyLtY1qyiTT1YbdJ5Q6Hz` updated_at 2026-12-01T01:49:45Z、6180 字、sha256 90b99d4a1490…，新文 6705 字、sha256 8c1a2c3c14a0…，两份全文在 `~/Documents/Claude/临时文件/scheduler-weekly-audit_prompt_{live,new}_2026-12-04.md`。新判据对当前 19 班试算 0 误报，对 device_absent 与丢绑定两个负向样例均命中。应用后由 CC 用 RemoteTrigger get 回读 sha 相符，再待首个周班（周日 20:00 PT）回读 `_cloud_trigger_health.json` 带 binding_check 字段）（原：🔄 待修复（判据改法待 Doctor 裁；巡检班 prompt 改动走 Doctor 终端 SHA 往返）））
**等待**: 首个周班（2026-12-06 周日 20:00 PT）后回读 `_cloud_trigger_health.json` 带 binding_check 字段、无误报，由未参与实施的审核者落签（复查 2026-12-07）
**优先级**: 🟡 中
**触发场景**: 2026-11-30 换机后核查：28 个云端班次中 19 个处于 `enabled=false` ＋ `suspension_reason=device_absent`（平台到点找不到绑定设备即停用，各班 `updated_at` 与排期时刻吻合），最早自 11-28 起停摆；巡检班 `Scheduler weekly audit` 自身也在其列。
**硬证据/最小复现**: ① `list_triggers` 实读 19 班字段：`enabled=false`、`suspension_reason="device_absent"`、`last_run.status=ROUTINE_RUN_STATUS_SUCCEEDED`；② 云端巡检班 prompt「0. 云端任务体检」第 2 步四条判据：(a) `enabled=true` 且 `suspension_reason` 非空；(b) `last_run.status` 非 SUCCEEDED；(c) `enabled=true`、日频/周频且 `last_fired_at` 缺失或超 8 天；(d) `enabled=true` 且 `next_run_at` 早于当前 1 小时以上——(a)(c)(d) 均以 `enabled=true` 为前提，(b) 因 last_run 均为 SUCCEEDED 不命中；③ `list_triggers` 工具说明：`suspension_reason` 非空＝平台暂挂，`suspension_reason` 与 `ended_reason` 都空才是用户手动停用。
**根因**: 判据假设「平台挂起时 enabled 仍为 true、挂起原因非空」，实际平台挂起会把 enabled 置 false；判据把 `enabled=false` 整体当成用户主动停用而跳过，恰好排除了最该报的状态。
**影响面**: 所有因设备离线／换机被平台挂起的云端班次，巡检静默不报；巡检班自身被挂起时整条告警链失效，只剩 /resume 快照新鲜度这一层兜底。
**修复/建议修法**: 甲 · 判据 (a) 改为「`suspension_reason` 非空（不论 enabled）」；乙 · 另加一条「`enabled=false` 且 `suspension_reason` 或 `ended_reason` 非空」单列为平台停用；丙 · /resume 的兜底同步加一次 `list_triggers` 挂起扫描。取舍归 Doctor。
**预防门禁**: 改判据后用一条 `enabled=false`＋`device_absent` 的负向样例验证必报。
**同族**: 「告警的触发条件恰好排除最隐蔽的形态」——通用教训 G-X71「单点缺陷修完必须扫『同一成因还产出过什么』——尤其当它是靠告警发现的，因为告警本身可能有盲区」（历史层）同族，跨项目第二例 → 应升格通用教训（待 /consolidate，不自行闭环）。
**来源**: logs/2026-11-30-换机后云端班次重绑与启用.md（`list_triggers` 实读 ＋ 云端巡检班 prompt 实读）。

## [ERR-20261130-002] 换机后新旧 Mac 同名：「Require …」开关显示开启却仍绑旧机；关开重绑会清空班次 folders
**状态**: 📌 常驻（2026-12-04 未参与实施的审核者核为平台行为：平台按设备 ID 绑定、开关只显示机器名，重绑时 folders 未必沿用，本仓改不了（本条「根因」节）；处置流程已写明（换机后逐班关开开关、当场核 folders、以 `list_triggers` 与首班实际产出验收）；本次换机波及的班次已恢复：同文件 ERR-20261201-001 状态 ✅（四个发布班补挂后运行实读），`brain-dream-daily` 已绑设备，`permanent/_dream_state.json` 的 last_run 为 2026-12-03T12:43:46Z · 90 天复核 2027-03-04）（原：⚠️ 已知风险（平台行为，非本仓可修；处置流程见下））
**优先级**: 🟡 中
**触发场景**: 2026-11-30 换机（新旧机同名「月兔的MacBook Air」、本地主机名同为 `yuetudeMacBook-Air`）。开关显示开启，Run now 却报「没有需要的机器」；Doctor 在新机 app 关开开关后绑定生效，但班次 `folders` 被清空。
**硬证据**: ① `list_triggers` 实读：15:42–15:46Z 重绑的 9 班中 7 班变为 `folders_state=FOLDERS_STATE_NONE`、`folders=[]`（另 2 班保留）；12-01 01:36–01:50Z 第二轮重绑后 risk-daily-publish-eal 由 PRESENT 变 NONE，Longyu equity thesis weekly、Xboard daily repush 亦为 NONE，Refresh risk daily 仍 NONE，Baize weekly report 丢失 `Documents/Claude/Artifacts` 一项；② 重绑后 11-30 17:00–18:05Z 触发的班次 brain 下无任何产出（含课件入库班必写的日志）；③ 历史回执「prompt re-signed by 月兔的MacBook Air」与旧机 `host = yuetudeMacBook-Air.local`，新旧同名可证。
**根因**: 平台按设备 ID 绑定，开关只显示机器名；重绑时文件夹放行按设备重新取，未必沿用原 `folders`（保留与否的规律未明）。
**影响面**: 所有绑定本机的云端班次；folders 为空的班次照常触发、平台记 SUCCEEDED，但会话内无挂载、静默无产出。
**处置流程**: 换机 → 新机 app 逐班关开「Require this computer」→ 每班当场核 `folders` 是否仍为 `~/Documents`（白泽周报另含 `Documents/Claude/Artifacts`）→ 不在则补 → 以 `list_triggers` 回读 folders_state 与首班实际产出为验收。`last_run` 运行秒数不可作判据（11-28 有实产出的班也只记 2–3 秒）。
**来源**: logs/2026-11-30-换机后云端班次重绑与启用.md · 同日 ERR-20261130-001。
**追记（2026-12-01 · Code 标签 · 实读运行日志）**: `brain-dream-daily`（`trig_01PZU9bKngpB7yDrCuNUdHQ3`）换机后没有重绑：`bound_device` 为空。12-01 02:11Z、12-01 12:36Z 两次运行都只跑了约 17–21 秒，会话里连 `mcp__remote-devices__*` 工具都没有（ToolSearch 返回「No matching deferred tools found」），判「挂载缺失」后推送通知、零产出。11-28 02:48Z 那次运行跑了约 4 分钟，`_dream_state.json` 的 last_run 也停在 11-28T02:52Z，两者吻合。另一种失败形态见 ERR-20261201-001 追记：班已绑定设备，平台层 folders 也是 PRESENT，但设备侧 `connectedFolders` 为空。

## [ERR-20261130-003] 经验索引 11-27 后没重建，三天内新登记的条目 /resume 看不到；其间还有会话直接手改索引行，让它看起来是新的
**状态**: ✅ 已修复（2026-11-30 Doctor 验收通过 · 功能修复；独立复核两轮 PASS_WITH_LIMITS · 提交 `435a4be7`；烛照九阴两条格式缺口不在本条修复范围，另行裁定）
**沿革**: 🔄 待修复（2026-11-30 登记，重建能补回的漏收当场补上）→ 🔄 已修待验（同日 Doctor 裁「丙：读写两侧都加」，机制实施、自测通过）
**优先级**: 🟡 中
**触发场景**: 2026-11-30 晚 /resume：Step 1.5 报司南开放 0 条，但 `司南/GOTCHAS.md` 里 ERR-20261130-001 是 🔄、-002 是 ⚠；索引里这两个编号出现 0 次。
**硬证据/最小复现**: ① 旧索引头写「生成：2026-11-27 19:23」，可 git 记录里它在 11-30 被提交了三次（`df97e3ed` 06:19、`d0937134` 17:51、`e4b5fd84` 18:09），三次都没有重跑生成器：`df97e3ed` 提交 11-27 那次的生成结果时，又手工插入了 G-X303 一行（`git log -S` 定位）；后两次每次只改这一行（标题、状态 🔄→✅）。② 逐个 commit 数「条目行/头部条数」：`df97e3ed^` 1452/1452，`df97e3ed` 起 1472/1471，错位从手插那一次开始；正式重建后两者一致（不含本条为 1478，登记本条后重跑为 1479）。③ 重建后 G-X303 这一行换成生成器的写法；另补回 6 条（司南 ERR-20261130-001/002、EAL-T006～T009，`git diff` 实读）。G-031 状态从 🔄 变 ✅ 不是重建补漏，而是 EAL 仓里别的会话尚未提交的并发改动（独立复核 `git diff` 实读），那边如果回退，索引会再次过期。④ 调用方实查：`grep build_experience_index` 只在 brain-consolidate（canonical 改动获批后重跑）和 brain-resume（索引缺失时提示）里出现；GOTCHAS 自动登记合同和 brain-save 都不要求重建。
**根因**: 索引是生成出来的视图，但登记 GOTCHAS 和存档都不会触发重建，只有 /consolidate 和人工跑才会，所以两次重建之间登记的条目对 /resume 不可见。会话想让索引「跟上」时，图省事直接手改索引行，这违反「派生产物不得手工局部拼补」：头部时间不动、条数对不上、写法和生成器不一致，而 git 提交时间是新的，反而掩盖了漏收。
**影响面**: /resume Step 1.5 的召回和开放计数（本次司南报 0，实际 2）；`_exchange_index.md` 对侧预警同样滞后；所有在两次重建之间登记或改状态的条目。**重建也补不回的另一类缺口**（独立复核发现）：`烛照九阴/GOTCHAS.md` 第 1178 行 `ERR-20261125-001`（🔄）和第 1191 行 `ERR-20261128-001`（🔄 已修待验），标题写成 `### ERR-… · 标题`，没有方括号，生成器解析不到。前者之所以在索引里搜得到，是因为另一个来源有同号条目，跨来源撞号把漏收遮住了。这是生成器早就存在的格式缺口，和这次没重建无关，修生成器解析还是改来源格式属功能性改动，另行裁定。
**修复/建议修法**: 本次已备份并重建（`permanent/_bak/经验索引.md.bak_2026-11-30_rebuild-missing-1130`、`_exchange_index.md` 同名备份）。机制候选：甲 · GOTCHAS 自动登记合同和 brain-save 收尾里加一步「登记后跑生成器」（生成器幂等，代价是每次多改两个派生文件，并发会话可能互相覆盖头部时间）；乙 · /resume Step 1.5 先比较索引头的生成时间和各来源里最新的登记日（按条目编号里的日期取，不按文件修改时间），索引更旧就先重建再召回（只在读侧加，写侧不变）；丙 · 甲＋乙。不管选哪个，都明令禁止手改索引行。
**修复（2026-11-30 · Doctor 裁丙 · 实施者自验 · 待独立复核）**: 新增 `.tools/check_experience_index.py`：用生成器 `--out` 预跑，再和正式两件产物逐行对拍（只忽略「> 生成：」时间行），过期退 1，`--fix` 过期才正式重建并复查。这比修法乙原定的「比较登记日」更严：同日登记、改状态、手改索引行都能查出，也不依赖修改时间。写侧：`permanent/GOTCHAS与经验沉淀规则.md` 加「登记后同步索引」一段，brain-save 加 Step 4.7（v3.13）；读侧：brain-resume Step 1.5 召回前先过闸。两个 skill 已用 `skill_release.py release` 同步 portable 并重新打包，status 11/11。回归测试 `.tools/test_check_experience_index.py` 11 项全过（含来源修改时间拨回 1970 仍能查出过期）；把时间行规则改成忽略全部行的变异体有 5 项失败。
**独立复核 ①（2026-11-30 · 未参与实施的 subagent）**: PASS_WITH_LIMITS，没有发现把过期误判成新鲜的情况；指出 5 个测试缺口（另有 5 个变异体测试照样全过），以及未预期的异常会退 1、被读成「过期」。
**复核后处置（实施者）**: 检查器把未预期的异常统一转为退 2，预跑缺产物显式报错；测试补到 18 项（后又补「改头部说明行」一项，共 20 项检查；只改对侧索引、调换条目顺序、改非条目行、重建后仍不一致、预跑缺产物退 2、预跑目录不残留），全过；复核指出的 5 个漏网变异体现在分别有 1–2 项失败。
**预防门禁**: 召回前确认索引头的生成时间不早于来源 GOTCHAS 的最新登记日。登记日按条目编号里的日期取，**不按文件修改时间取**：换机复原时 tar 会改写修改时间（G-X303），比如 `烛照九阴/GOTCHAS.md` 的修改时间是 11-27 18:56，文件里却有 11-28 登记的条目，按修改时间判断就会漏掉（修法乙同样受此约束）。要改索引里的某条状态，只改 canonical 再重跑生成器，不直接动索引。
**同族**: 全局规则「单一真源与发布链：派生产物不得手工局部拼补」；通用教训 G-X296（同一生成器的状态判读问题，根因不同）。
**来源**: 2026-11-30 晚 Code 标签 /resume →「重建并查原因」场（git log/show 实读、`--out` 预跑与正式重建 diff 实读）。
**追记（2026-11-30 · 影响面里的格式缺口 · Doctor 批「改生成器解析」· 实施者自验）**: `.tools/build_experience_index.py` 的 brain 分支新增无方括号编号标题解析（`### ERR-… · 标题`，排除已有分支处理的 GOTCHA-NNN／G-NN 和模板占位），方括号条目的正文也在这类标题处截断，防止前一条吞掉后一条的状态行（烛照九阴 NOTE-20261119-001 原先就吞了这两条，碰巧状态同为 🔄，所以没显形）。另加一道告警：brain 来源里带编号又带状态行、却没被解析成条目的标题，在索引头列出，同类写法再出现就不会静默漏收。预跑与正式索引逐行对比，只多出烛照九阴 ERR-20261125-001、ERR-20261128-001 两条（1479→1481，烛照九阴开放 13→15），其余条目一字未变。`test_build_experience_index.py` 新增 9 项，全部通过；改动前的生成器跑新测试有 5 项失败。备份在 `.tools/_bak/*.bak_2026-11-30_nobracket-parse`。顺带发现（不在本次范围，未改）：Projects 分支开头会把 `SOURCE_WARNINGS` 清空，brain 分支的「编号重复」告警因此从不显示；放开后会冒出 PEC 全表索引 10 条同号告警（G-01～G-11 中除 G-06）。**独立复核（2026-11-30 · 未参与实施的 subagent）**: PASS_WITH_LIMITS，全字段比对无回归（现有条目只有 NOTE-20261119-001 的内部正文被截短，状态与触发字段不变）；按复核意见补了 3 项测试（H3 截断、H2 写法、brain 状态判法），告警也排除只含 NNN 的占位，索引头覆盖说明加上新格式。已知理论风险：将来若有 `### SOX-NDX — …` 这类普通小节会被误收成条目；无方括号条目若带 `###` 子节，子节后的状态行读不到。
**状态**: 🔄 已修待验（格式缺口修复属功能修复，待独立复核与 Doctor 验收；本条主体机制已于同日验收 ✅，见上方状态行）
**状态**: ✅ 已修复（2026-11-30 Doctor 验收通过格式缺口修复 · 独立复核 PASS_WITH_LIMITS · 提交 `ad7ebe01`；本条主体与格式缺口均已闭）

## [ERR-20261201-001] 新建发布班首次手动试跑零产出：平台记 SUCCEEDED，盘上无产物、无待推登记、托管页未前进，会话在第 2 步拆分器之前即停
**状态**: ✅ 已修复（2026-12-01 Doctor 验收：Doctor 约 16:56Z 在桌面 app 给 4 个发布班补挂 Documents，17:31–17:50Z 四班运行实读均已挂上；文件侧两轮独立复核 PASS_WITH_LIMITS，运行日志部分由 Doctor 验收）
**沿革**: 🔄 待修复（12-01 登记）→ 根因已核（设备侧未授权文件夹）→ 已修待验（补挂后回读）→ ✅（Doctor 验收）
**优先级**: 🟡 中
**触发场景**: 2026-12-01 交互会话按建班指令卡第 5 步试跑龙鱼个股库发布班 `longyu-stock-library-publish`（`trig_01CMXxL5488hU9xpjLGmrhnc`）。08:09Z 调 `fire_trigger`，调用在设备运行批准处阻塞到 08:47Z 才返回「run approved」；会话 08:47:22Z 开跑。
**硬证据/最小复现**: ① `list_triggers` 实读 last_run：fired 08:47:22Z、finished 08:47:25Z、`ROUTINE_RUN_STATUS_SUCCEEDED`；② 至 09:22Z（35 分钟）`brain/.tmp/artifact-publish/longyu-stock-library/` 下 manifest.json、published.json 未重写（published ts 仍 06:43:25Z）、`pending-artifact-push.jsonl` 无 `task=longyu-stock-library-publish` 行、`get_artifact` 版本仍 `1796107405-fb33`；③ 对照：交互会话 09:22Z 以整挂 Documents 同构路径手跑拆分器 `split ok · artifact 173829 chars sha d2b0f1ea · source sha a0e50762`、exit 0，assets 与 hosted_assets 一致——拆分器与新数据无碍。拆分器失败按提示词会登记待推，而待推无行，推断会话停在第 1 步或某个需人工批准的工具上（推断，未核）。独立复核（未参与实施的 subagent）PASS_WITH_LIMITS。
**根因**: 未核。候选：甲 · 会话里某一步要等人工批准（提示词要求按失败登记，但会话可能卡住而非失败）；乙 · 会话自带 `Artifact` 工具不可用（该班 mcp_connections 只有 Claude_Docs、Claude_Code_Remote，靠平台默认注入；11-12 体检记录在场，本班未实测）；丙 · 会话中途中断。
**影响面**: 12-06 首次自然运行若同样停摆，托管页停在旧数据且**无任何告警**：平台记 SUCCEEDED，不登记待推，巡检班「云端任务体检」只看平台层（同族 ERR-20261130-001）。同型独立发布班（风险日报三班）11-26 起稳定发布，可作对照。
**修复/建议修法**: 先看转录定根因；若为乙则在提示词开头加「先 ToolSearch 确认 Artifact 可用，不可用即走第 8 步登记」；若为甲按卡住点改步骤。不论哪种，均建议在第 1 步之前先往 pending 写一行「已开工」心跳、完成后标记，以便零产出可被发现（改法属功能性，待 Doctor 裁）。
**预防门禁**: 新建定时班的验收以产出三处（产物、待推、线上版本）为准，平台 SUCCEEDED 与运行秒数不作判据（同 ERR-20261130-002、EXP-20261104-005-T ③）。
**同族**: ERR-20261130-001（告警判据失明）、ERR-20261130-002（folders 清空后静默无产出）——同为「平台成功、业务零产出、无告警」，本仓第三例 → 应升格通用教训（待 /consolidate，不自行闭环）。
**来源**: logs/2026-12-01-龙鱼发布班建班执行与首次试跑.md · `references/scheduled-live-mirror/官方端适配指令卡-2026-11-04.md` 2026-12-01 两条追记。

**追记（2026-12-01 · Code 标签「查发布班停摆根因」场 · 实读运行日志）**: Code 标签的 `RemoteTrigger`（`list_runs` / `get_run_log`）能读云端班的会话日志，上一场「看不到转录」的缺口就此补上。
- **根因（实读）**：试跑会话 `cse_0149oKHrSLtGXJKtLwWTxBXa` 第一次调 `device_bash` 即报「No folders are connected to this device for the current session」，`get_device_info` 返回 `connectedFolders: []`、`Documents` 标「requiresGrantBeforeListing」。会话按前置段判「本轮挂载缺失」后停：待推清单也在同一个挂载里，所以写不进去；会话两次调用 `PushNotification`，结果均为「Mobile push requested」。原列的甲（等人工批准）、乙（缺 Artifact 工具）、丙（中途中断）**三条候选都不成立**；原文「无任何告警」也不成立，班确实推送过手机通知，只是没有落盘留痕，巡检看不到。
- **两层文件夹不是一回事（实读 · 机制属推断）**：平台层 `derived_state.folders_state=FOLDERS_STATE_PRESENT`、`folders=["/Users/lunarabbit/Documents"]`，会话开头也收到「The user connected … Documents」的系统提示；但设备层 `connectedFolders` 是空的。报错原文给出的补法是桌面 app 的「Add folder」按钮，或 `device_request_folder_access`（要人工批准，无人值守会卡住）。推断：设备侧授权要在 Mac 的桌面 app 里给，`create_trigger` 带 `folders` 只写了平台层。
- **影响面扩大（实读；eal 11-30、main 11-28 两次运行未读）**：`risk-daily-publish-ai` 在 `list_runs` 里能看到的 3 次运行（11-26 07:39Z、11-28 02:47Z、11-30 17:39Z）**全是同一个报错**。`risk-daily-publish-eal` 11-28 02:47Z 那次也是同一个报错（会话 02:47:49Z 结束），11-30 那次没有读日志。`risk-daily-publish-main` 11-30 17:50Z 那次也是同一个报错（实读），11-28 那次没有读日志。这期间风险日报托管页确实有更新，每个 `published.json` 只留最新一条：`risk-daily-ai-alarm/` 最新是 12-01 02:10Z，`risk-daily/` 最新是 12-01 07:29Z，`risk-daily-eal-starfield/` 最新是 11-28 02:55:58Z，这个时刻在 eal 班那次会话结束之后。构建班 `refresh-risk-daily` 也会写 `published.json`，所以单看这个文件分不出是谁发的，来源未核。ai 班可以排除，因为它的运行全部报错（实读）。原文「同型独立发布班（风险日报三班）11-26 起稳定发布，可作对照」：对三班都不成立，依据是各班读过的运行日志（实读）。
- **修法（待 Doctor）**：在 Mac 的桌面 app 里，给 `longyu-stock-library-publish` 和 `risk-daily-publish-{ai,main,eal}` 四个班逐一用「Add folder」挂上 `Documents`，再手动跑一次，回读日志里 `connectedFolders` 不为空才算修好。风险日报三班每天触发，11-30 的实际触发时刻是 17:39Z–17:50Z（PT 09:39–09:50），不修就继续空跑。
- **预防门禁补一条**：新建或重绑的班，验收除了看产出三处，还要用 `get_run_log` 读首跑日志，确认第一次调 `device_bash` 没有报错；平台层 `folders_state=PRESENT` 不算挂载成功的证据。
- **验收（2026-12-01 · Doctor）**：本追记与 ERR-20261130-002 的 dream 追记，经 Doctor 验收通过（事实部分）。未参与实施的 subagent 两次都加载不了 `RemoteTrigger`，无法独立重放，所以由 Doctor 直接验收；实施者的自验已在同场完成。本条状态仍是 🔄 待修复：修法要 Doctor 在桌面 app 里补挂文件夹，修好后用 `get_run_log` 回读确认才能闭环。

**修复回读（2026-12-01 · Code 标签 · 实读运行日志）**：Doctor 在 Mac 桌面 app 给 4 个发布班逐一「Add folder」挂 Documents，并给 `brain-dream-daily` 开「Require this computer」（16:56Z 平台 `bound_device` 已写入）。之后 4 次运行用 `RemoteTrigger get_run_log` 实读：
- 判据是 `device_bash` 能否读到 Mac 文件，不是开头那句系统提示：4 次会话的首个 `device_bash` 都成功读到 `$HOME/mnt/Documents` 下的快照或原件，不再报「No folders are connected」。会话开头那句「The user connected the following folder … "/Users/lunarabbit/Documents"」不能当挂载成功的标志：这 4 次都有；失败的试跑 `cse_0149oKHrSLtGXJKtLwWTxBXa` 也有（`connectedFolders` 照样为空）；失败的 ai 班 11-30 `cse_0149oKHoT9Qg8SX32fJA1Yj4` 却没有（实读；其余 4 次失败运行的开头本场未重读）。
- `risk-daily-publish-ai` `cse_0149oKHpqX6QpuGCNC9Gzyns`（17:31Z 自然运行）、`-eal` `cse_0149oKHr6M75HMkNWCPiPyxc`（17:40Z）、`-main` `cse_0149oKHqYBpx3nevfxQ3XXQ6`（17:50Z）：拆分器 `split ok` EXIT=0；manifest 与 published.json 的 sha 相等（ai `ad02fa85…`、eal `cc4695ea…`、main `bcdcb5a6…`），published ts 都是 17:15:49Z，按「内容未变」正常跳过发布。17:15:49Z 那次写入出自谁（推断为构建班 `refresh-risk-daily` 自带发布）未核。
- `longyu-stock-library-publish` `cse_0149oKHsvDTPgAWeoQThvSXX`（Doctor 批准后 CC 17:47Z 手动触发，这次调用即时返回、未卡设备批准）：拆分器 `split ok` · sha `d2b0f1ea` · records 131；首次 publish 因未看过线上版被拒，会话对比后原样重发成功 → 托管页 Version 3 `1796147331-68d7`（CC 用 `get_artifact` 回读一致），`published.json` sha＝manifest `d2b0f1ea…`，ts 17:48:57Z（CC 本机 cat 回读一致）。
- 结论（实读）：「Add folder」修好了设备侧授权，原推断成立。线上 `assets/c96e0501cf746a45.jpg` 仍在（独立复核者 `list_files` 实读，sha 与 hosted_assets.json 一致）；未核：线上 index.html sha `75249d68…`（254130 字节）与本地 artifact.html `d2b0f1ea…`（253584 字节）不同，推断为服务端发布时改写外层包装或 title，未核，故「published sha＝manifest」只证明本地链自洽；dream 班要到 12-02 12:30Z 自然运行才能确认。
- **复核（2026-12-01 · 未参与实施的 subagent，两轮）**：第一轮 FAIL（指出「失败运行均无此提示」与前条追记矛盾、时间范围写成 17:48Z），实施者重读试跑与 11-30 ai 班日志后订正；第二轮 PASS_WITH_LIMITS：盘上 sha／ts、待推队列、托管页版本与背景图逐项实读一致。限制：subagent 加载不了 `RemoteTrigger`，运行日志部分（各会话首个 `device_bash` 成功、`split ok`）无法独立重放，待 Doctor 验收后才能改 ✅。
- **验收（2026-12-01 · Doctor）**：修复回读的运行日志部分经 Doctor 验收通过，状态改 ✅。dream 班（ERR-20261130-002）不在本条范围，待 12-02 12:30Z 自然运行回读。
