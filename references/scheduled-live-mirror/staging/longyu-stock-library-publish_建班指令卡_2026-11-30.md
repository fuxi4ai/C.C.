---
title: 龙鱼个股库云端发布班 · 建班指令卡（2026-11-30）
tags: [龙鱼, 定时任务, 托管页]
created: 2026-11-30
status: active
type: reference
---

# 龙鱼个股库云端发布班 · 建班指令卡

> 来由：Doctor 2026-11-30 选择窗裁「精简版上云」。托管页 Longyu Stock Library (Cloud) 原是 11-12 建的占位页，周更班一直推侧栏（定时会话没有 `update_artifact`，每周回落待推队列）。Code 侧已完成：拆分器 `brain/.tools/artifact_split_longyu.py`、首版发布（2026-12-01 06:43Z，version `1796107405-fb33`，数据 2026-11-22）、`hosted_assets.json`、`published.json`、`hosted-pages.json` 登记、周更班正文 `live/longyu-weekly-dualscorer/SKILL.md` 第 6 步改为「不推看板」。新建定时班与改云端提示词归 Cowork，Code 标签只备材料。

## 材料（本目录）

| 文件 | 用途 | 字符数 | sha256 前 16 位 |
|---|---|---|---|
| `longyu-stock-library-publish_prompt_2026-11-30.txt` | 新班 `longyu-stock-library-publish` 提示词 | 3971 | `5d5958d1c4030db3` |
| `longyu-weekly-dualscorer_看板推送段_2026-11-30_publish-split.txt` | 周更班云端提示词里「看板推送」段的替换文本 | 400 | `f3cd5d4d49c66d81` |

## 贴给 Cowork 交互会话的指令（整段）

1. 核材料：上表两个文件的字符数与 sha256 前 16 位逐一对上，不符就停，回报 Code 侧。
2. 读周更班 `trig_014MYYVKrXrYsXztFZgukbbE`（longyu-weekly-dualscorer）的设置与提示词：记下绑定设备、挂载文件夹、模型、权限模式、连接器；把现行提示词全文用 device_bash 写到 `~/Documents/Claude/brain/references/scheduled-live-mirror/live/longyu-weekly-dualscorer/_bak/cloud-prompt.bak_2026-11-30_publish-split.txt`，回读字符数与 sha 记下。
3. 新建定时班 `longyu-stock-library-publish`，设置照抄周更班（同一台 Mac、同样挂载 `/Users/lunarabbit/Documents`、同模型、同权限模式、同连接器），时刻＝每周日太平洋时间 06:00（`CRON_TZ=America/Los_Angeles 0 6 * * 0`），提示词＝`longyu-stock-library-publish_prompt_2026-11-30.txt` 全文。建完回读提示词 sha 应为 `5d5958d1c4030db3`，显式核对 folders 不为空（风险日报 AI 班曾因没传 folders 建成空挂载）；记下 trigger id。
4. 改周更班提示词：把第 2 步备份里的「## 看板推送」整段（从该标题到下一个「## 」标题之前，或到结尾）换成 `longyu-weekly-dualscorer_看板推送段_2026-11-30_publish-split.txt` 全文，其余一字不动；`update_trigger` 只改 prompt。回读新提示词＝「备份去掉旧段＋新段」机械拼接结果，全文相等。若备份里找不到「## 看板推送」标题，停，回报 Code 侧，不要自己改写。
5. 试跑（有条件）：先在 Mac 上看 `~/Documents/Database/龙鱼-标的分析库/_index/龙鱼个股库看板_暗.html` 的修改时间是否晚于 2026-11-28 22:00 PT（即本周周更班或其补跑已生成原件）。
   - 是 → 手动运行新班一次，跑完回读：简报一行（已发布 / 未变·跳过 / 失败）；`pending-artifact-push.jsonl` 是否有 `task` 为 `longyu-stock-library-publish` 的新行（有就抄 `fallback_reason`）；`longyu-stock-library/published.json` 的 sha 是否等于 `manifest.json` 的 `artifact_sha256`。
   - 否 → 不试跑（新班会等 20 分钟后登记「本周构建未完成」），以 2026-12-06（周日）06:00 PT 首次自然运行为准。
6. 在 `官方端适配指令卡-2026-11-04.md` 末尾追记一行：新班 trigger id、周更班提示词备份 sha 与改后 sha、试跑结果或「待 12-06 自然运行」（只追记）。

## 回退

- 周更班：把 `_bak/cloud-prompt.bak_2026-11-30_publish-split.txt` 全文用 `update_trigger` 写回，回读 sha 与第 2 步记录一致。正文 `SKILL.md` 用 `live/longyu-weekly-dualscorer/_bak/SKILL.md.bak_2026-11-30_publish-split` 覆盖回去。
- 新班：停用即可（停用、删除由 Doctor 定）。
- 托管页：上一版是占位页 `1794465455-3de3`，可在 claude.ai 版本历史里看到。

## 设计要点

- 与风险日报独立发布班同型：发布班从全新上下文开始，只读一页、读完由本会话自己发布，不派子代理；内容没变就跳过。
- 拆分器只读原件，失败一律不写产物（fail-closed）；精简版 17.4 万字符，低于已能稳定发出的风险日报主页（21.8 万，2026-12-01 发布成功）。
- 精简版保留：全部 131 只的卡片、分组、筛选、搜索、六维与二级子项、引擎实测、一句话判断、评分轨迹末条、持仓标的的定性研究摘要（首选动作、条件、观察点、触发器回访、方法候选计数）。去掉：近 20 日 K 线、定性研究六段全文、「持仓」标签页；页头有一行说明。
- 背景图作为托管页自带文件 `assets/c96e0501cf746a45.jpg` 已发好；发布班传不了资源文件，背景图若换了就登记待推，由交互会话补发并更新 `hosted_assets.json`。
- 周六 PT 22:00 周更 → 周日 06:00 发布，留 8 小时给打分班跑完；原件不晚于本周六 22:00 时等 20 分钟仍无则登记，不会静默停在旧版。
