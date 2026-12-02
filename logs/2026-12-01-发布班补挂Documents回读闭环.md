---
title: 会话日志 2026-12-01 — 发布班补挂 Documents 回读闭环
tags: [log, 司南, 龙鱼五力, 风险日报]
created: 2026-12-01
updated: 2026-12-01
status: active
type: log
project: 司南
---

# 会话日志 — 2026-12-01（续）

**项目**：司南（云端定时班）· 龙鱼五力 · 风险日报
**主题**：Doctor 补挂 Documents 后回读运行日志，ERR-20261201-001 闭环（承接 [[2026-12-01-云端发布班挂载缺失根因与反转班改措辞]]）
**时长**：Code 标签，约 UTC 16:50–19:00

---

## 完成的工作

- **补挂（Doctor 操作）**：在 Mac 桌面 app 给 `longyu-stock-library-publish`、`risk-daily-publish-{ai,main,eal}` 逐一「Add folder」挂 Documents；给 `brain-dream-daily` 开「Require this computer」。16:56Z `list` 实读：dream 班 `bound_device` 已写入，4 个发布班平台层不变（仍 `FOLDERS_STATE_PRESENT`，平台层看不出设备侧）。
- **回读（实读 `get_run_log`）**：
  - 风险日报三班当天自然运行：ai `cse_0149oKHpqX6QpuGCNC9Gzyns`（17:31Z）、eal `cse_0149oKHr6M75HMkNWCPiPyxc`（17:40Z）、main `cse_0149oKHqYBpx3nevfxQ3XXQ6`（17:50Z）。首个 `device_bash` 都读到了 Mac 文件，拆分器 `split ok`、EXIT=0；sha 与 17:15:49Z 已发布的一致，按规则跳过发布。
  - 龙鱼班经 Doctor 批准，17:47Z 手动触发 `cse_0149oKHsvDTPgAWeoQThvSXX`：调用即时返回，未卡设备批准。首次 publish 因未看过线上版被拒，对比后重发成功，托管页 Version 3 `1796147331-68d7`（CC `get_artifact` 回读）；`published.json` sha＝manifest `d2b0f1ea…`；待推队列无该班行。
- **订正判据**：会话开头「The user connected … Documents」这句系统提示不能当挂载成功的标志。失败的试跑 `cse_0149oKHrSLtGXJKtLwWTxBXa` 也有这句，11-30 失败的 ai 班运行却没有。判据改为首个 `device_bash` 能否读到文件。这个错误由第一轮复核逮出。
- **复核与验收**：未参与实施的 subagent 两轮复核。第一轮 FAIL，指出上面那条判据，以及状态行时间写成 17:48Z；第二轮 PASS_WITH_LIMITS，盘上 sha/ts、待推队列、托管页版本、背景图 asset 逐项实读一致。运行日志部分它无法重放（加载不了 RemoteTrigger），由 Doctor 验收。
- **落盘**：司南 GOTCHAS ERR-20261201-001 改 ✅，补沿革、修复回读、复核、验收四段（先备份到 `司南/_bak/`）；TODO 两条追记；经验索引重建。
- **提交**：Doctor 终端 `78b314c9`、`4c84b691`，均已推送。

## 做出的决策

| 决策 | 原因 | 影响 |
|------|------|------|
| 风险日报三班用当天自然运行验证，不手动触发 | 自然运行 40 分钟内就到，不碰调度 | 无额外运行 |
| 龙鱼班手动跑一次（Doctor 批） | 自然运行要到 12-06 | 托管页提前更新到本周数据 |
| ERR-20261201-001 改 ✅（Doctor 验收） | 文件侧两轮复核 PASS_WITH_LIMITS，日志部分 Doctor 验收 | 条目闭环，经验索引开放项减一 |

## 未核 / 隐患

- 线上 index.html sha `75249d68…`（254130 字节）与本地 artifact.html `d2b0f1ea…`（253584 字节）不同。推断是服务端发布时改写了外层，未核。
- 风险日报三页 17:15:49Z 由谁发布：推断为构建班 `refresh-risk-daily` 自带发布，未核。
- dream 班待 12-02 12:30Z 自然运行回读。
- 其余 4 次失败运行开头有没有那句系统提示，本场未重读。

## 遗留问题 / 待办

- [ ] 已在 `brain/TODO.md`「云端班次 · 换机后收尾」追记：dream 班 12-02 自然运行后回读日志。
- [ ] 已在 `brain/TODO.md`「龙鱼个股库发布班首跑验收」：① 已满足，余 ②③。

## 相关笔记

- [[2026-12-01-云端发布班挂载缺失根因与反转班改措辞]] · [[2026-12-01-龙鱼发布班建班执行与首次试跑]]
- 司南 GOTCHAS ERR-20261201-001 · ERR-20261130-002；经验库 EXP-20261104-005-T；通用教训 G-X275
