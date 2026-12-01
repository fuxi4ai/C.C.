---
name: "brain-resume"
description: "Restore working context at the start of a session. Trigger when the user types `/resume` or says \"恢复上下文\", \"继续上次\", \"上次干到哪了\", \"接着昨天\". FIRST loads global collaboration preferences (Settings mirror — incl. addressing Doctor as 「您」) to close the G-X13 blind spot, then — if the ElevenLabs voice bridge is available — speaks a short spoken handoff, **then checks the scheduler snapshot's freshness (Step 0.6 — the second layer that catches a permanently stalled 巡检班; the first layer can only speak when there IS a next run)**, then reads the most recent 3 session logs from `~/Documents/Claude/brain/logs/` (**including folded month subdirectories `logs/YYYY-MM/`** — root-only listing silently under-reads around the 1st of each month), plus the active project's architecture overview and decisions, then outputs a structured handoff: last project worked on, key decisions, outstanding TODOs, and three suggested next steps."
---

# brain-resume — 恢复跨 session 工作上下文

## 触发

- `/resume`
- "恢复上下文" / "继续上次" / "接着昨天" / "上次干到哪了"

## 执行步骤

### Step 0 · 载入全局协作偏好（每次必做 · 堵 G-X13 盲区）

Cowork / `/resume` 起手**不自动载**全局协作偏好，极易漏「对 Doctor 一律用『您』」等全局规则（G-X13）。所以在做任何事之前，先读一眼镜像并认领：

```bash
cat ~/Documents/Claude/brain/permanent/全局偏好-Settings镜像.md
```

认领其中的全局条后再往下——尤其：**称呼 Doctor 一律用敬语「您」**、改既有资产 propose-then-confirm（范围限定：方向性/判断性/无既定最优解的修改走三步；方向+方案已批且无实质偏离不再二次确认；事务性/文件性/存在明确最佳解且无需人工判断的 TODO 适用常驻自动授权）、可逆优先（重要文件只归档不删，CC 本轮临时文件可清）、不在沙箱跑 git 写命令、需 Doctor 拍板的事（方向性决断）走 AskUserQuestion（正文给推荐/不推荐+理由）；事实性核查和事实性批复由未参与实施的审核者 subagent 自主进行（2026-09-17 Doctor 立）；**签字分轨（2026-09-19 Doctor 立 · 已进 Settings 块一）：事实性的签字/验收 → 开未参与实施的审核者 subagent 独立核验后落签，方向性 → 直接问 Doctor**、不选边不谄媚、裸数字＝实指。
镜像文件缺失则退读 `~/Documents/Claude/brain/permanent/Doctor协作偏好.md`。

**顺带查漂移**：Settings 的内容每轮都注入 CC 上下文，把注入的原文与镜像里的块逐行比对即可，发现不一致当场报、别默认哪边对。

### Step 0.5 · 起手开声（语音链路可用则先出一段 · 堵起手哑口盲区）

载完全局偏好后，若 ElevenLabs 桥接可用：**先**按默认音色——**Cowork 壳**用 Hiddleston-CN（voice_id `FVvcH2MAGGpovILJcXEv`）、**Code 标签**用 Sweet Goumang（`VNLlELapPTcQhldOfjgv` · 2026-11-10 Doctor 定，见 `~/.claude/CLAUDE.md` 对话朗读条）；两壳同参 `eleven_v4` · zh · stability 0.5 · speed 1.0；备选 C.C. `C7iLuTwlT58pHXVmnmWe`出一段 ≤150 字口语短版（「已恢复上下文」之类），`output_directory` 传 `.`（落 MCP 的 BASE＝`~/Documents/Claude/临时文件/`——2026-09-19 目录并轨后的落点），再往下做 resume。
**BASE 与播放白名单是同一个 env**（`ELEVENLABS_MCP_BASE_PATH`，见 `permanent/经验库.md` 源码实读）：BASE 改成新落点后，生成与 play_audio 同时切换。若播放报 `outside of allowed directory` ＝ 该 env 还没跟上落点——此时**先核 BASE 真值**（以报错里给出的允许目录为准），按其落点生成播放；**不要**为绕过它去重建已废弃的旧目录。链路不可用则静默跳过。播完即删（`rm` 被拦时走 `allow_cowork_file_delete` 申请，一次申请本会话内生效）。
语音无后台自动触发器、须每轮主动调 TTS——**起手这一下最易漏**（注意力全在 resume 正文），故在流程里显式固化。

### Step 0.6 · 巡检新鲜度与修复审计（2026-08-02 立 · 2026-08-29 自愈循环 v2 升级）

**先读修复审计**：`~/Documents/Claude/brain/permanent/_repair_audit.md` 尾段——存在状态 🔄/⚠️ 的行，在摘要里列出（未验修复不得静默；文件不存在＝尚无修复动作，正常）。

**再读巡检黄条（2026-09-22 Doctor 裁定「把 ⚠ 也列进简报」）**：快照面③ 的「应跑未跑 / 无法判定」⚠ 项（`launchd.staleness` 里 level≠red 的条目，例如「机器当时在睡眠/未运行」「日志落 /tmp 无法判定」）——**在摘要里单列并逐条列出**。

> **为什么挂在这里**：这些 ⚠ 先前只落在 `_scheduler_snapshot.md` 里，而**周班拿不到**——它在沙箱里跑不了巡检脚本，按自身 prompt 明文「报无法执行 + 贴命令 + 干净退出」，**走不到出简报的步骤**。故 ⚠ 的唯一有效送达口就是本步（唯一天然不定时会发生的人读通道）。**红条不在此重复**，它另有周班告警通道。

**查技能版本（2026-11-04 Doctor 立）**：跑 `python3 ~/Documents/Claude/brain/.tools/skill_release.py status --brief`。路径不存在时换成实际挂载的 brain 根目录。退出码非 0 时把输出那一行列进摘要（待发布、待上传、账号未核或检查出错）；云端或沙箱读不到账号目录属预期，不阻断。

再查快照新鲜度（含 triggered_by）：

```bash
python3 - <<'PY'
import json, datetime, pathlib, glob
# ⚠ 勿用 Path.home()：在 Cowork 沙箱里它解析到 /sessions/<session>（不是 /Users/<user>），
#    会**稳定误报**「快照不存在——巡检机制可能从未跑过」（2026-09-26 实际踩到一次，
#    实核后才排除）。按候选根逐个探，找到即用。
_c = [pathlib.Path.home()/"Documents/Claude/brain/permanent/_scheduler_snapshot.json"]
_c += [pathlib.Path(x) for x in glob.glob(
      "/sessions/*/mnt/Documents/Claude/brain/permanent/_scheduler_snapshot.json")]
p = next((x for x in _c if x.exists()), None)
if p is None:
    print(f"⚠ 定时任务快照不存在——巡检机制可能从未跑过（已探 {len(_c)} 个候选根）")
else:
    d = json.load(open(p, encoding="utf-8"))
    meta = d.get("_meta") or {}
    ts = meta.get("generated_at", "")
    tb = meta.get("triggered_by")
    try:
        dt = datetime.datetime.fromisoformat(ts)
        gap = (datetime.datetime.now(dt.tzinfo) - dt).days
        print(f"定时任务快照：{ts[:10]}（{gap} 天前）· triggered_by={tb or '旧快照无此字段'}")
        if gap > 8:
            print(f"⚠ 快照超期 {gap} 天 → 按自愈循环 F1 分臂：本场实核 scheduler-weekly-audit 的 lastRunAt——")
            print("   若也超 8 天 = F1a 周班停摆（只报告，由 Doctor 定）；")
            print("   若新鲜     = F1b 班内落盘失效（贴 S1 重跑命令恢复基线；S3 未装则提示装 S3）")
    except Exception:
        print(f"⚠ 快照时间戳解析不了：{ts!r}")
    # ⚠ 附报（2026-09-22 加 · Doctor 裁「把 ⚠ 也列进简报」）：面③ 的「应跑未跑/无法判定」
    #   黄条此前只落在 md 里、Doctor 看不到；本步是唯一会跑的人读通道，故在此附报。
    st = ((d.get("launchd") or {}).get("staleness")) or []
    yellow = [x for x in st if x.get("level") != "red"]
    if yellow:
        print(f"⚠ 巡检黄条 {len(yellow)} 条（← 摘要须逐条列出）：")
        for x in yellow:
            print(f"   · {x.get('label')} — {(x.get('issue') or '')[:130]}")
PY
```

**为什么这一步必须在 `/resume` 里**（而不是交给巡检班自己）：

> **巡检定时任务的东西，自己也是个定时任务。它坏了谁发现？**

巡检脚本内置了第一层自证（读上次快照，>8 天则报「巡检中断过 N 天」），但那**只在「有下一次跑」时才发得出声**。若周班彻底停摆，第一层永远不会被执行 —— 完全静默，正是它要消灭的病。

⇒ **定时的东西必须用不定时的东西兜底。** `/resume` 是唯一天然不定时、又必然会发生的检查点。同一处还顺带读修复审计（上段）——修复器越界与否的「人读通道」挂在这里。

**超期时怎么办（F1 分臂 · 白名单外一律只报告）**：按 `brain/permanent/巡检自愈循环-loop-engineering.md` §5.3 L2 修复表执行——F1a（周班停摆）只报告，不代跑不代修，由 Doctor 定；F1b（班内落盘失效）贴 S1 重跑命令（Doctor 终端）。其余任何修复动作必须落在自愈循环白名单内并写 audit 留痕，白名单外 fail-closed 只报告。

### Step 1 · 读最近 3 篇会话日志

```bash
ls -t ~/Documents/Claude/brain/logs/*.md \
      ~/Documents/Claude/brain/logs/[0-9][0-9][0-9][0-9]-[0-9][0-9]/*.md 2>/dev/null | head -3
```
把这 3 个文件全文读入。

> ⚠ **必须带上 `logs/YYYY-MM/` 子目录**：`meditation.fold_logs` 每月 1 号把上月日志折进子目录，月初根目录可能不足 3 篇——只扫根目录会在**每月 1 号前后静默读不满 3 篇**。刻意不用 `find` 全递归：那会把 `checkpoints/`（PRD）和 `checkups/`（体检报告）混进"最近会话日志"。

### Step 1.2 · Dream 状态（2026-11-19 立 · 配合 brain-dream）

```bash
bash -c 'shopt -s nullglob; B=~/Documents/Claude/brain
echo "上次运行: $(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get(\"last_run\",\"无\"))" $B/permanent/_dream_state.json 2>/dev/null || echo 无)"
c=$(grep -c "^- 状态：待批" $B/permanent/_dream_proposals.md 2>/dev/null); echo "待批提案: ${c:-0}"
f=( $B/logs/checkups/*_consolidate_Step2拟改动清单_*.md ); n=${#f[@]}; [ $n -gt 0 ] && echo "最近周清单: ${f[$((n-1))]}" || echo "最近周清单: 无"'
```

读出三项进摘要：上次 Dream 运行时间（取 `_dream_state.json`，报告文件在失败时也会写，不作准；超过 2 天单列一行告警）、提案队列里「待批」条数、最近一份 consolidate 拟改动清单（7 天内、且日志里没有 Doctor 批过该清单的记录，算待批）。

### Step 1.5 · 读经验索引定向检索（2026-09-03 经验系统改造第一阶段立 · 堵召回断点 · 2026-11-06 P3 瘦身：整文件 cat 改 grep 开放行）

**先过新鲜度闸（2026-11-30 Doctor 批「丙：读写两侧都加」· 司南 ERR-20261130-003）**：召回之前先跑

```bash
python3 -B ~/Documents/Claude/brain/.tools/check_experience_index.py --fix
```

它把生成器预跑结果与正式索引逐行对拍（不看文件修改时间——换机复原会改写修改时间，G-X303），过期才正式重建。
- 输出「新鲜」：照常往下。输出「已正式重建」：摘要的经验召回行后加「（索引过期，已重建）」，并把 `permanent/经验索引.md`、`permanent/_exchange_index.md` 列进 git 待办。
- 退出码 1（重建后仍不一致）或 2（出错）：在摘要开头单列一行并附差异，召回照做但标「索引可能不全」。
- 沙箱里 brain 根不在 `~/Documents` 时加 `DOCS_DIR=<挂载的 Documents>`；生成器跑不了就标「新鲜度未核」，不阻断。

起因：11-27 至 11-30 之间没人重建、又有会话手改索引行，/resume 把司南开放 2 条报成 0。

**不再 `cat` 整个索引**（329KB，开放行只 ~90 条；实测召回 0/3 的根因是整文件读入后按项目过滤漏掉）。先按 Step 2 的规则从 Step 1 日志取活跃项目名 `P`（可多个、逐个跑），再只取**状态字段**为开放（🔄/⚠/⏳）的行：

```bash
IDX=~/Documents/Claude/brain/permanent/经验索引.md; P="{活跃项目名}"
# ① 活跃项目段开放行（含同前缀子段，如 渊图 + 渊图·DB实时坑库）
awk -v P="$P" '/^## /{on=(index($0,"## " P)==1)} on && /· (🔄|⚠|⏳) ·/' "$IDX"
# ② 通用教训段开放行前 10 条
awk '/^## /{on=($0=="## 通用教训")} on && /· (🔄|⚠|⏳) ·/' "$IDX" | head -10
```
- 匹配的是条目的**状态字段**（`· 🔄 ·` 形），不是正文里任意出现的 ⚠——文件头的状态闭集说明与「⚠ 编号重复」提示行不会混进来。
- 项目段开放行多于 10 条时只列前 10（ID+标题一行），其余只报计数；相关则按证据指针进 GOTCHAS 正文只读。
- 通用教训 10 条只做与当前任务类型相关的一行摘要提示，不逐条展开。
- 摘要加一行「**经验召回**：{项目} 开放 {N} 条 · 已载 {M} 条 · 通用教训开放 {K} 条」——N/K 现读现数（命令后接 `wc -l`），不凭印象。
- 索引缺失 → 提示「⚠ 经验索引不存在（运行 brain/.tools/build_experience_index.py 重建）」，不阻塞。
- 本场采用任何经验/Gotchas 条目 → 结束前按五阶段回执 append `permanent/_consumption_receipts.jsonl`（见 Step 3.5）。

### Step 2 · 识别活跃项目

从日志的 `project:` frontmatter、文件名主题、或正文中提取最近活跃的项目名（DVA / 龙鱼五力 / 渊图 / O MY HTML / PEC / 海螺姑娘 / 司南 / 烛照九阴 / 白泽大宗 / 剑酒青丘）。

若识别到，读：
```
~/Documents/Claude/brain/{项目名}/architecture/系统概览.md
~/Documents/Claude/brain/{项目名}/architecture/决策记录.md
~/Documents/Claude/brain/{项目名}/GOTCHAS.md
```

**⚠ 系统概览缺失是已知状态**（2026-11-06 实核余 **4** 个：MiroFish · 数灵转移 · 称象 · 宏观研究体系（2026-11-16 consolidate 实核：星空 11-13 已补建）；原写「8 个」为 2026-07-31 对表，剑酒青丘/烛照九阴/白泽大宗/风险日报已补建——动手前仍按 `ls -d */architecture/系统概览.md` 与项目总览重取差集）——缺了就明确报一行「⚠ {项目}/architecture/系统概览.md 不存在」，**不建、不猜、不静默跳过**。

### Step 3 · 扫 TODO（2026-11-06 P3 瘦身：不读整段，过滤后只列 10 条）

`TODO.md` 待办段 145KB、百余条，整段读入只会挤掉真正要看的。按「到期 ≤7 天 ∪ 活跃项目 ∪ 阻断方＝CC」过滤，列前 10 条，其余只报计数：

```bash
python3 - {活跃项目名 可多个} <<'PY'
import re, sys, datetime, pathlib
ACTIVE = sys.argv[1:]
txt = (pathlib.Path.home()/"Documents/Claude/brain/TODO.md").read_text(encoding="utf-8")
sec = txt.split("\n## 待办", 1)[1].split("\n## ", 1)[0]
items = re.findall(r"(?m)^- \[ \] .*(?:\n(?!- \[|## ).*)*", sec)
today = datetime.date.today(); soon = today + datetime.timedelta(days=7)
def ymd(s):
    m = re.search(r"(20\d\d)-(\d\d)-(\d\d)", s or "")
    return datetime.date(*map(int, m.groups())) if m else None
def md(m, d):
    try: return datetime.date(today.year, int(m), int(d))
    except ValueError: return None
hit, rest, old = [], [], 0
for it in items:
    head = it.splitlines()[0]
    g = re.search(r"（[^）]*挂", head); hung = ymd(g.group(0)) if g else None
    due = "到期" in head or any(dd and today <= dd <= soon for dd in
          [md(m, d) for m, d in re.findall(r"(?<![\d-])(\d\d)-(\d\d)(?!\d)", it)])
    proj = any(a in head[:40] for a in ACTIVE)
    cc = bool(re.search(r"待 CC|由 CC|CC 侧|阻断方[:：=]\s*CC", it)) and "待 Doctor" not in head
    (hit if (due or proj or cc) else rest).append(head[:120])
    if hung and (today - hung).days > 30: old += 1
for h in hit[:10]: print(h)
print(f"—— 命中 {len(hit)} 条，列前 {min(10, len(hit))}；另有 {len(items) - min(10, len(hit))} 条未列、{old} 条挂起超 30 天（共 {len(items)} 条）")
PY
```
- 粗筛口径（TODO 无结构化字段，**不做清洗**）：「挂起日」取标题括号里的 `YYYY-MM-DD 挂`；「到期」＝条目内任一 `MM-DD` 落在今日起 7 天内，或标题含「到期」；「活跃项目」＝标题前 40 字含项目名；「阻断方＝CC」＝条目含「待 CC / 由 CC / CC 侧」且标题不含「待 Doctor」。
- 摘要只列命中前 10 条的标题；末行照抄脚本输出的「另有 N 条未列、M 条挂起超 30 天」，不自己数。
- 要看全量时再 `sed -n '/^## 待办/,/^## /p' ~/Documents/Claude/brain/TODO.md`，不默认读。

### Step 3.5 · 五阶段消费回执检查（2026-09-03 经验系统改造第一阶段立）

```bash
tail -5 ~/Documents/Claude/brain/permanent/_consumption_receipts.jsonl
```
- **已得终态**的回执不计未闭——终态有两种形态（缺一不可，否则 append-only 台账里的结算对下游不可见，即 `G-X118`）：① 原行自标 `closed: true`，或 `consumer_verified` / `outcome_observed` 为真；② **结算行**认领（本行含 `settles: "_consumption_receipts.jsonl L{行号}"` 且自身 `closed: true`）。
- **⚠ 射程（2026-09-28 补 · 实测踩过）**：本节只在**原始回执行**里数未闭。**结算行**（`settle_id` 以 `STL-` 起头）、**修正行**（`kind: "correction_void"`）与**补全行**（`kind: "correction_patch"` · `FIX-` 起头 settle_id）都是**动作行**、本身不是回执 ⇒ **一律不计入未闭**；修正行可**作废**某条结算行（其 `corrects` 指该结算行 `settle_id`），此时被作废的结算行**不再**构成终态；补全行**不构成作废**（不设 `corrects`，`patches` 仅作指向）。⇒ 缺此管辖时，修正行会从第 4 天起被当成新未闭，**未闭数会自发放大**。**⚠ 口径定案（2026-10-03 Doctor 三裁 · AskUserQuestion 全取推荐）**：①「被作废结算行不再构成终态」**只约束终态识别、不改计数归属**——其覆盖的原行随之失去终态覆盖、**归入未闭**（若无其他终态证据）；② 超期未闭**批量清账**＝逐条补结算行认领（`settles: L{行号}` · 自身 `closed: true`），**不改原行**；③ 结算行编号**探底必须全量对全集**（禁 `tail` 截断——2026-10-03 夜 `STL-086` 两度撞号均源于截断探底／进位缺陷，由旧修正行作废显形后才被逮出）。
- 有未闭回执（不属上述终态、且超 3 天）→ 摘要单列一行「⚠ 未闭回执 {N} 条」。
- **写侧（根因条）**：本场读取经验后落盘**终态行**还是留悬空，看**有没有下游可验的东西**，**不是**看本场有没有产出——两条判据差别是实打实的（2026-09-28 夜场按「无新产物」误关 9 条，8 条其实有已落盘产物、只差下游还没读，全部退回）：① **本场无落盘产物** ⇒ 终态行（`closed: true` · `consumer_verified` / `outcome_observed` 留 null ＋ 一句说明），这类行没有可供下游核验的对象，留着只会让未闭集合单调上升；② **本场有落盘产物** ⇒ **留未闭**，直到真出现下游消费证据再升级——**有产物就是有供下游核验的对象，此时「消费者＝本场自身」不成立**。⚠ 这条**不放松**下述绑定要求：若声称已被下游消费，仍须给真实 consumer 证据，不得为求闭环而冒领。
- 本场采用的每条经验，结束时按实际 append 一行（五态：retrieved→selected→encoded→consumer_verified→outcome_observed）——**只记录实际证明到的阶段，可以停在中间阶段**（jsonl append-only，不回头改旧行）。
- **落字段前先过判别力一问（2026-11-15 Doctor 批 · `通用教训.md` G-X190 追记）**：给 `consumer_verified` / `outcome_observed` 落 true、或把一项写进 `consumer` 之前，逐项问「**假设这件产物从未被任何人读过或用过，这条观测还会不会出现？**」——会出现就不得用（例：Doctor 终端的提交、产物自身在盘、同场日志的记载）。evidence 里凡写了「推断」「不能单独证明」的，对应布尔字段留 null、对应条目不进 `consumer`。触发＝`FIX-STL-169`（2026-11-05）与 `STL-171`／`STL-172`／`STL-174`（2026-11-15）同型两次复发，均由独立复核逮出。
- **consumer_verified 绑定要求（2026-09-04 Doctor 立）**：必须绑定**实际 consumer + canonical reads + 绝对路径 + SHA-256**；日志、索引生成成功或实施者声明不能代替消费端回读。
- **outcome_observed 绑定要求（2026-09-04 Doctor 立）**：必须绑定**后续真实任务结果**；一次同环境成功、文件存在或正常路径通过，不能直接升格为长期有效经验。
- 适度工程：低风险、可逆的普通整理不强制制造回执；新增门禁必须对应已有失败或高风险边界（G-X166）。

### Step 4 · 输出结构化摘要

```
**上次工作**：{项目名} · {日期}

**经验召回**：{项目} 开放 {N} 条 · 已载 {M} 条 · 通用教训开放 {K} 条（Step 1.5）

**Dream**：上次 {日期} · 待批提案 {N} 条 · 本周 consolidate 清单 {待批/无}（Step 1.2）

**关键决策**（最多 3 条）：
- ...

**遗留待办**（Step 3 过滤后前 10 条内挑最多 5 条 · 末行「另有 N 条、M 条超 30 天」照抄）：
- [ ] ...

**建议下一步**（3 条具体动作）：
1. ...
2. ...
3. ...

需要我从哪一项开始？
```

**若 Step 0.6 报了超期或异常，摘要开头单列一行**，别埋进正文——它是机制级问题，比任何单个待办都优先。

**git 待办直接贴命令块（2026-09-02 Doctor 立）**：摘要「建议下一步」凡涉及 git commit/push 待办——先核仓况：`.git/logs/HEAD` 尾部看末次 commit，`.git/refs/heads/` 与 `refs/remotes/` 对拍判 push（`refs` 里没有就查 `.git/packed-refs`）；未提交面按环境取探针——**Code 标签 / Mac 原生**跑 `git --no-optional-locks -c core.quotepath=off -C <仓> status --short -uall`（逐文件列出，中文路径不转义）；**Cowork / 云端沙箱**禁 git，跑 `python3 ~/Documents/Claude/brain/.tools/repo_state.py --root <仓>`，路径不存在时换成实际挂载的 brain 根目录（改动与删除按内容比对；未跟踪的 ignore 判定是简化版，可能偏多，须标「简化判定」；看不到已暂存的改动）。**禁止用 `find -newermt` 或任何 mtime 判「干净」**：修改时间早于末次 commit 的未提交改动它看不到（G-X83）。已同步且工作区干净的**不再提**；确有待提交的**直接构造命令块贴出**（≥2 仓合并一个 code block 分段连发），不问「要不要贴」；命令块只列能认定归属的文件，并逐文件写明，定时班产物或来源不明的改动只报仓名、数量与样例，不批量 `git add`。

## 边界

- `logs/` 为空 → "brain 还没有会话日志。要不要我读 `permanent/项目总览.md` 给您看 8 个项目的整体状态？"
- 识别不到项目 → 只输出全局摘要，问 Doctor 想进入哪个项目
- **不**一次性读项目全部文档——只读 architecture/系统概览/决策记录/GOTCHAS
- 所有路径用绝对 `~/Documents/Claude/brain/...`
- Step 0 全局偏好每次起手必载，不因"上次读过"跳过（会话间不延续）
- resume 起手第一轮默认开声（语音链路可用时）；不可用静默跳过
- **Step 0.6 按自愈循环 F1 分臂**：F1a 只报告不动手；F1b 贴 S1 命令（Doctor 终端）——不代跑巡检脚本（沙箱读不到 live 树，跑不了）、不代 commit；白名单外修复动作一律只报告（白名单与 audit 要求见 `permanent/巡检自愈循环-loop-engineering.md`）
- **git 待办先核后贴、直接贴不问**（2026-09-02 Doctor 立）：先按「git 待办」段的探针核仓况（禁用 mtime 判干净），已同步且干净不提；有待提交直接贴命令块（多仓合一 code block 分段连发），不问「要不要贴」

## 相关

- `permanent/巡检自愈循环-loop-engineering.md`（巡检治理四合一现状版 · 2026-09-17 合并：快照机制 §2/悖论两层解法 §4/白名单 F1-F5 §5.3/audit §5.4/永不自动清单 §6）
- `permanent/定时任务巡检机制.md`（archived 底稿 · 已并入现状版）
- `.tools/scheduler_snapshot.py` · `permanent/_scheduler_snapshot.{json,md}`
- 周班 `scheduler-weekly-audit`（周日 20:00 PDT · 静默运行 · 异常才弹系统通知）

