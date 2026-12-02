---
title: 构建班 refresh-risk-daily · EAL 星空退役换 prompt 指令卡（2026-12-02）
tags: [风险日报, 定时任务, 托管页]
created: 2026-12-02
status: done
type: reference
---

# 构建班 refresh-risk-daily · EAL 星空退役换 prompt

> 来由：2026-12-02 Doctor 令「EAL 事件星空」标签页退役。构建器与拆分器已改为只出主页、AI 两页；`risk-daily-publish-eal`、`EAL starfield rebuild` 两班已在 Code 侧停用（RemoteTrigger 回读 enabled=false）。构建班云端 prompt 的「看板推送」段仍写三页；不换也不出错（EAL 目录 manifest 与 published 同为 `cc4695ea`，会判「未变·跳过」），换掉是为了让 prompt 与现状一致。改 prompt 需可信设备重签，归 Cowork。

## 材料

| 文件 | 字符数 | sha256 前 16 位 |
|---|---|---|
| 现行 prompt 备份 `live/refresh-risk-daily/_bak/cloud-prompt.bak_2026-12-02_eal-tab-retire.txt` | 4659 | `3020911b8eca0bb4` |
| 新 prompt `staging/refresh-risk-daily_cloud-prompt_2026-12-02_eal-retire.txt` | 4492 | `a2f04d3aa237d57e` |

新旧差异只在「看板推送」段（含开头一句原件体量的描述）：删 EAL 星空一行表格，三页改两页，拆分器预期输出去掉 `· eal …`，处理顺序与简报去掉 EAL。其余逐字不变。

## 贴给 Cowork 交互会话的指令

1. 核新 prompt 文件字符数与 sha 前 16 位，不符就停。
2. 读构建班 `trig_01KGQ1PpMg9GZQVrQymJotak` 的 prompt，应为 `3020911b8eca0bb4`；不是就停，回报 Code 侧（说明有人改过）。
3. `update_trigger` 只改 prompt，换成新文件全文；回读应为 `a2f04d3aa237d57e`。

## 与 11-25 建班卡第 5 步的关系

11-25 卡第 5 步要把构建班换成 `refresh-risk-daily_cloud-prompt_2026-11-25_publish-split.txt`（构建班不再发布，交给独立发布班）。若 Doctor 届时选那条路，就不用本卡；但那份 prompt 里仍写「三张托管页由三个独立发布班负责」，换前要先把它改成两页两班。

## 回退

把备份全文用 `update_trigger` 写回，回读应为 `3020911b8eca0bb4`。

## 执行记录

2026-12-02 Cowork 按本卡三步执行：换前线上 `3020911b8eca0bb4`，换后回读 `a2f04d3aa237d57e`，prompt 由 Mac 重签；排期、启用、绑定设备未动。Code 侧 RemoteTrigger get 独立回读一致。
