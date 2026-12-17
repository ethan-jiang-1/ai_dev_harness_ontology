---
updated: 2026-12-17
---

# 20_deliverables：交付（索引与维护规则）

> **两页分工**：首次读者请走 5 分钟叙事入口 [START.md](./START.md)；Agent 改/建交付物前必先读本目录 **[20_deliverables/AGENTS.md](./AGENTS.md)**（只抽不增红线、品控五条实操核对单与四步收口）；本页是四份总索引与结构契约（[CHARTER](../CHARTER.md)：交付物是文档而非软件；定位权威以各份 `SCOPE.md` 为准，见 [ADR 0014](../meta/adr/0014-deliverable-scope-single-home.md)）。

流水线的第三个工位：把 `10_topics/` 里已站得住的判断重组为**对外可用的成品**。`01–03` 谈「你的项目」，`10` 谈「业界真实落地」（纯实证，两组分架，不排成第 4 步）；2026-11-11 撤回清单见 [清查审计](../meta/records/audits/2026-11-11-source-purge.md)，收口记录见 [工作底稿索引](../meta/records/workpapers/README.md)。

## 0. 读者与写法：20_deliverables 是给人的成品

- **读者**：人（落地团队、评审、决策者），不是 Agent 检索层。
- **写法节奏（前浅后深、硬核置尾）**：前半屏用 **15 秒真实场景微剧场 + 一句话白话类比 + 真图表 SVG** 建立直觉，让读者迅速看懂「管什么、别踩啥坑」；把硬核源码行号、实验消融细节、正式非可执行规格与「不能证明什么」集中沉到每章/每卡尾部深潜区，兼顾深入浅出与工程深度。
- **不写什么**：让读者自己拼 `10_topics`；顶层多层免责墙；补丁横幅叠已撤回僵尸正文；正文内码墙（`> 2.0/1k`）；主观日历排期（`Week 0..3 / 90 天试点`）。
- **细节与视觉**：可以链 `10_topics/`，但要标“可选/出处”；**主路径必须自包含**；凡新建/修改 SVG 均须实渲目视核验零文字重叠裁切。
- **完成信号**：读者不打开 `10_topics` 能照着做；要硬核细节时在章末与引用处一眼找得到。

<img src="./_figures/three-layers.svg" alt="三个层次的阅读顺序" width="100%">

## 抽取规则

1. **主路径面向人，出处可选。** 正文不要求读者打开 `10_topics/`；细节/出处可在附录引 E-xx 或链 `10_topics/`，标“可选”。不直接引 `00_src/`；未经消化的材料不能以成品面貌流出。
2. **不新增判断。** 交付物里不允许出现 `10_topics/` 中不存在的结论。抽取时发现的缺口，回到 `00_src/` 或 `frontier`，不在交付物里补。
3. **每条可反查。** 交付物的每个要点都要能指回主题文档或结论编号。做不到，说明它还没被消化。
4. **标注可信度。** 已核与推测必须区分开——对外物最容易犯的错是把推测写成既成事实。
5. **定义引 N，效应引 I，线索只进 frontier。** 规范主干（标准能定义什么/不能定义什么）见 [10_topics/trunk.md](../10_topics/trunk.md)；交付物首现的定义要指 N 或标 `local`。
6. **只抽 admitted 源支撑的判断。** 每个要点必须沿 E/L → digest 追到 `admission: admitted`（含 probation）的材料；追不到的删掉或标 `推测`，不能靠“行业普遍认为”补位。源被撤回的，对应段落同步失效；撤回与清退的原始依据是 [2026-11-11 清除审计](../meta/records/audits/2026-11-11-source-purge.md) 与 [2026-11-28 质量审计](../meta/records/audits/2026-11-28-source-quality-audit.md)，当前计数以 [state](../meta/status/state.md) 为准。
7. **正文遵守交付物内容品控五条。** 零顶层免责墙 + **前浅后深（硬核置尾）**、禁补丁横幅叠僵尸正文、反脱牙与正文内码 `< 2.0/1k`、`CHARTER §8` 合规非可执行正式规格 + 零保姆日历排期、核心主体章配经实渲目视核验的真图表 SVG——细则见 [conventions 交付物内容品控五条](../meta/rules/conventions.md#交付物内容品控五条)。

## 子目录：01–03 = 3 层（判断 / 操作 / 依据）；10 = 落地现状（实证）

前三层回答「判断 / 操作 / 依据」，谈的是**你的项目**；10 回答「业界真实落地怎么样」，谈的是**世界**。两组的视角不同，不排成一条阅读序列。另有共用的 10 分钟入口 [START.md](./START.md)（不属于任何一组，四份都从它进门）。

> 原 04（合成走查）已退役：它教人从「建塔」那一步开始，而 01/10 都说那一步不是起点。判据打捞进 `10_topics` 与 02 附录 D，见 [ADR 0015](../meta/adr/0015-retire-04-and-renumber-05-to-10.md)。

| 子目录 | 回答什么 | 形态 | 状态 | 依据 |
|---|---|---|---|---|
| [01-capability-status](./01-capability-status/README.md) | 哪些能落地、哪些能试点、哪些只能设计；距离多远 | 判断 + 能力矩阵（现行计数见 [01 概览](./01-capability-status/01-chapters/01-overview.md)） | draft | 活跃跨派结论（见 [01 canonical](./01-capability-status/02-reference/02-canonical.md)） |
| [02-engineering-playbook](./02-engineering-playbook/README.md) | 选位置/形态、R0 准入 + 12 条配方（R1–R12）、契约包、运维与停线 | 步骤 + 接口 + 验收（现行计数见 [02 概览](./02-engineering-playbook/01-chapters/01-overview.md)） | draft | 活跃跨派结论 + 各派 mechanism（见 [02 追溯表](./02-engineering-playbook/04-appendices/02-traceability.md)） |
| [03-mechanism-reference](./03-mechanism-reference/README.md) | 为什么是六个位置、三根分类轴怎么分、15 条边界 | 入口 + 六张位置卡 + 谱外卡 + 三张横切页 + 证据台账（旧长版已迁入 `meta/archive/2026-11/`） | draft | 活跃跨派结论 + [10_topics/README](../10_topics/README.md)（见 [03 台账](./03-mechanism-reference/04-evidence/01-ledger.md)） |
| [10-production-landscape](./10-production-landscape/README.md) | 业界真实落地现状、成本收益、靠谱与否有无证据 | 实证现状（**8 条 A 类 admitted/probation 生产证据 + 15+ 条 C/signal 线索；五类价 + 两条客户自述投入；五平台外部采用、失败率、TCO 配对仍缺**） | draft | 真实生产/业界证据（CHARTER §4.4）+ Google OKF 格式卡 |

> **实证与合成分界**：10 只收真实生产证据（CHARTER §4），缺证据标 gap；合成示例已退役（ADR 0015），仓库内不再有「照着建一遍」的样例。工作底稿在 [meta/records/workpapers/](../meta/records/workpapers/README.md)，推进计划在 [meta/plans/](../meta/plans/README.md)。定位详见 [meta/deliverable-scope](../meta/deliverables/scope.md)。

## 导读：先读哪份、按什么顺序

**一句话**：01 判断值不值得做；02 决定怎么做；03 查凭什么；10 看业界实际怎么样。

### 按任务

| 你手上是什么 | 先读 | 再读 | 不用读 |
|---|---|---|---|
| 只有一个模糊想法 | [01 §0](./01-capability-status/01-chapters/01-overview.md#0-一页结论) + 本页图 | [01 地图](01-capability-status/01-chapters/03-map.md) | 02 `recipes/`、03 `positions/` |
| 有一个具体任务 | [01 地图](01-capability-status/01-chapters/03-map.md)（A/B） | [02 地图](02-engineering-playbook/01-chapters/03-map.md) → [02 主体](02-engineering-playbook/01-chapters/04-approach.md)（R0 + 一条 recipe） | 03 附录、`00_src/` |
| 要评审/说服别人 | [03 地图](03-mechanism-reference/01-chapters/03-map.md) + [证据边界](03-mechanism-reference/01-chapters/04-boundaries.md) | [01 验收](01-capability-status/01-chapters/06-acceptance.md) + [02 边界](02-engineering-playbook/01-chapters/05-boundaries.md) | `00_src/` 原文 |
| 要落地一个接缝 | [02 地图](02-engineering-playbook/01-chapters/03-map.md) → [R0 + recipe](02-engineering-playbook/01-chapters/04-approach.md) | [02 运行](02-engineering-playbook/03-operations/01-ledger.md) + [02 验收](02-engineering-playbook/01-chapters/06-acceptance.md) | 01 全篇 |
| 要查某条判断的边界 | [03 地图](03-mechanism-reference/01-chapters/03-map.md) + 对应 position | [03 证据](03-mechanism-reference/04-evidence/01-ledger.md) | 02 全篇 |

### 按时间

| 时间 | 读什么 | 得到什么 |
|---|---|---|
| 10 分钟 | 本页图 + [01 §0](./01-capability-status/01-chapters/01-overview.md#0-一页结论) + [02 §0](./02-engineering-playbook/01-chapters/01-overview.md#0-一页结论) | 知道四份分工与「先做什么」 |
| 1 小时 | 01 地图 + 02 地图 + 02 主体（R0） | 能选一个接缝/一条 recipe |
| 半天 | 01–03 的 0–6 + 10 | 能写 go/no-go 与边界评审 |

### 每份的阅读顺序

- **01**（[GUIDE](01-capability-status/01-chapters/02-guide.md)）：0 → [地图](01-capability-status/01-chapters/03-map.md) → [能力条目](01-capability-status/01-chapters/04-capabilities.md)（A→B→C→D）→ [边界](01-capability-status/01-chapters/05-boundaries.md) → [验收](01-capability-status/01-chapters/06-acceptance.md) → [关系](#关系与维护)。
- **02**（[GUIDE](02-engineering-playbook/01-chapters/02-guide.md)）：0 → [地图](02-engineering-playbook/01-chapters/03-map.md) → [R0 + 一条 recipe](02-engineering-playbook/01-chapters/04-approach.md) → [边界](02-engineering-playbook/01-chapters/05-boundaries.md) → [验收](02-engineering-playbook/01-chapters/06-acceptance.md) → [关系](#关系与维护)。
- **03**（[GUIDE](03-mechanism-reference/01-chapters/02-guide.md)）：0 → [地图](03-mechanism-reference/01-chapters/03-map.md) → [位置卡](03-mechanism-reference/02-positions/README.md)（context→…→commit→outside）→ [横切页](03-mechanism-reference/03-across-positions/03-measurement.md) → [边界](03-mechanism-reference/01-chapters/04-boundaries.md) → [验收](03-mechanism-reference/01-chapters/05-acceptance.md) → [关系](03-mechanism-reference/01-chapters/06-relations.md)。

**反向加载**：从 [01 §5.2](01-capability-status/01-chapters/06-acceptance.md#52-期待与数据需求验收规格)/[plan](../meta/archive/2026-11/plans/01-capability-status.md)、[02 §3.1](02-engineering-playbook/01-chapters/04-approach.md#31-十二条工程做法r0r12)、[03 §2.3](03-mechanism-reference/01-chapters/03-map.md#23-六个位置一页表) 出发，按 [meta/loading 的三条反向链](../meta/workflow/loading.md#从交付物倒查反向加载) 走；不要从 `00_src/papers/manifest.md` 开始扫。

## 统一阅读结构

01–03 内容不同，但**对读者的骨架是同一套**；全仓交付物内部实行**零跳号 `01..N` 连续编号**（[ADR 0017](../meta/adr/0017-deliverable-structural-slimming.md)），主线章节统一在 `01-chapters/`，查阅参考独立成目录。10 是实证报告，用 `01-chapters/01..11` 单线性问题链，不套 01–03 的条目骨架。

| 节 | 回答什么 | 01 现状 | 02 工程 | 03 机制 |
|---|---|---|---|---|
| **01 一页结论** | 一句话是什么、给谁、最重要三句 | `01-chapters/01-overview.md` | 同左 | 同左 |
| **02 导读** | 先读哪份、按任务/时间怎么走 | `01-chapters/02-guide.md` | 同左 | 同左 |
| **03 地图** | 本份的核心框架（矩阵 / 五步法 / 四轴六位置） | `01-chapters/03-map.md` | 同左 | 同左 |
| **主体** | 逐项：能力 / recipe / 位置卡 | `01-chapters/04-capabilities.md` | `01-chapters/04-approach.md` + `02-recipes/`（`01..07`） | `02-positions/`（`01..07`） |
| **边界** | 证据等级、不能证明、反例/反模式 | `01-chapters/05-boundaries.md` | `01-chapters/05-boundaries.md` | `01-chapters/04-boundaries.md` |
| **验收** | 指标、stop、缺口、期待与数据需求 | `01-chapters/06-acceptance.md` | `01-chapters/06-acceptance.md` | `01-chapters/05-acceptance.md` |
| **关系与维护** | 与另外两份的关系、附录、更新规则 | [本页](#关系与维护) | 同左 | `01-chapters/06-relations.md` |

**同构不等于同文**：01 的主体是「能力条目」，02 是「recipe 条目」，03 是「位置卡」；三类条目都必须有 **一句话 / 适用 / 证据等级 / 边界 / 去哪** 这五个字段。

### 目录契约（全层级 `01..N` 连续编号，Check 15 机检守门）

| 角色 | 01 现状 | 02 工程 | 03 机制 |
|---|---|---|---|
| 索引 | `README.md`（只放摘要/目录/阅读顺序） | 同左 | 同左 |
| 主线章节 | `01-chapters/`（`01..07`） | `01-chapters/`（`01..06`） | `01-chapters/`（`01..06`） |
| 条目主体 | `01-chapters/04-capabilities.md` | `02-recipes/`（`01..07`） | `02-positions/`（`01..07`） |
| 运维/横切支撑 | — | `03-operations/`（`01..05`） | `03-across-positions/`（`01..03`） |
| 证据/工作底稿 | `03-data/` | `04-appendices/02-traceability.md` | `04-evidence/`（`01..03`） |
| 附录与查阅 | `02-reference/`（`01..04`） | `04-appendices/`（`01..06`） | `05-reference/`（`01..05`） |

**10 的契约**：`01-chapters/` 连续 11 章（`01..11`）+ 本份 `_figures/`，不设主体/支撑子目录——它是一条线性实证问题链。

## 关系与维护

**一句话**：01 告诉你「值不值得做」，02 告诉你「怎么做」，03 告诉你「凭什么这么说、说到哪为止」；10 告诉你「业界实际怎么样」。01–03 与 10 是**两个视角**，不排成一条阅读链。

| 交付物 | 回答 | 读者 | 形态 |
|---|---|---|---|
| [01 现状](./01-capability-status/README.md) | 今天能做成什么、不能承诺什么 | 决策者/工程负责人 | 判断 + 矩阵 |
| [02 工程实施](./02-engineering-playbook/README.md) | 拿本体做某件事，具体怎么做 | 工程负责人/架构师 | 步骤 + 接口 + 验收 |
| [03 机制参考](./03-mechanism-reference/README.md) | 为什么是这些位置/形态，证据边界在哪 | 架构师/研究者 | 参考 + 边界 |
| [10 落地现状](./10-production-landscape/README.md) | 业界真实落地如何、靠谱与否有无证据 | 决策者/研究者 | 实证现状（已有正文） |

**维护规则（01–03、10 共用）：**

- 新判断先回 `10_topics/` 的 claims/E，再改交付物；交付物不新增判断。结构性修改后跑 `python3 meta/tools/check_repo.py`。
- 01：A/B/C/D 是交付层排序，不是 E；`03-data/` 与 `meta/records/workpapers/` 是工作底稿，不构成稳定判断。
- 02：先改 `02-recipes/`，再回 README 与 `04-approach.md` 索引；02 不新增 E。
- 03：canonical 在 `02-positions/` 与 `03-across-positions/`；旧长版约束强度谱已归档至 `meta/archive/2026-11/03-constraint-spectrum-legacy.md`；`H`/`D` 必须始终带标记。
- 10：只收 admitted 生产证据（CHARTER §4）；C/signal 只进 `01-chapters/11-sources.md` 与案例台账的「线索」列，不撑结论。

**规则**：README 只做索引；全层级目录与文件实行零跳号 `01..N` 连续编号（见 [ADR 0017](../meta/adr/0017-deliverable-structural-slimming.md)）。图件按归属存放在共享 [`_figures/`](./_figures/README.md) 或各份交付物自己的 `_figures/` 下，统一用 SVG；鼓励在 `START.md` 与各份核心正文/配方/位置卡直接嵌入高可读性机制图与数据对照图（禁止孤儿图、禁文字溢出，由 `check_repo.py` Check 11 守门）。

## 期待 → 数据（验收规格）

01–03 的验收章（01/02 为 `01-chapters/06-acceptance.md`，03 为 `01-chapters/05-acceptance.md`）都有一节「期待与数据需求」：把交付物要回答的问题写成**可证伪的期待**，再倒推「支持它需要什么数据、现在有什么、缺什么」。

它的作用不是承诺结果，而是让缺口显形：**量不出「支持它需要的数据」，就说明这条期待还停在推测。** 这是交付物的验收规格（非 E），不是新结论；数据回 `10_topics/` 或 `frontier` 补，不在交付物里补。

01 的详细执行计划见 [plan.md](../meta/archive/2026-11/plans/01-capability-status.md)。历史的上游订货与对象产线记录（reverse-gap-plan / hard-objects-plan / wiring-plan，均已执行）见 [已归档计划](../meta/archive/2026-11/README.md#2026-11-已归档计划)；其中的倒查补证方法已升为常设[修复回路](../AGENTS.md)。

## handbook 的去留（2026-11-09）

**没有独立的 handbook。** 原《本体在 harness 里如何被执行》7 章、4–6 万字的书稿计划已废弃：

- 书稿没有独立角色——01–03 与 10 已经把「判断/操作/依据/现状」分开，再写一本会把它们混回去。
- 第四章缺一手失败复盘、第六章缺按机制分派的度量方案、第七章是案例不是对照；按仓库规则，写不动的地方是研究没做完，不应在交付物里绕过去。
- 主线「价值不在知道更多，而在让不该发生的事不发生」接近 P1a，但 E-01 的 ontology 是 `not measured`、原 E-04 已撤回（其结构贡献本就未隔离）；附录已把它收窄为「强端不是更好，是更窄」。

原第三章曾短暂保留为长版附录，现已随 03 位置卡全面升级迁入 [历史归档](../meta/archive/2026-11/03-constraint-spectrum-legacy.md)。原大纲与规划已删除，git 历史保留；不再有第四个 `handbook/` 目录。

## 外部验证包（owner 使用，不是第五份手册）

- [EXECUTIVE-BRIEF.md](./EXECUTIVE-BRIEF.md)：两页决策简报；owner / 许可 / 外部验证状态均为 TBD。
- [OWNER-VALIDATION-PACK.md](./OWNER-VALIDATION-PACK.md)：外部冷读 10 题、反馈表、outcome 指标与外部验证待办。
- [PILOT-CHARTER.md](./PILOT-CHARTER.md)：窄试点章程（R1 + R10 优先，R5/R6/R9 只 shadow），含 9–15 人日、宿主集成 checklist、样本量下限与停线。

> 这三个文件是 owner 发起的验证/试点工具，不进入四份手册的编号结构；不代表已有人类验证或真实试点。

## 质量评估（维护者用）

评估 01–03 与 10 时**只用一套口径**：[交付物质量评分卡](../meta/deliverables/quality.md)（十二维 + 五条硬门槛 + 测量协议 + 使用纪律；维度定义不在本页复述）。评分不自动改 `status`；报告落 `meta/records/workpapers/YYYY-MM-DD-quality-review.md`，同维度比上次 ±1 才写 delta。

**现行分（唯一口径）**：2026-12-17 Phase 1 独立代理复评（HEAD `d19f8e7`，[workpaper](../meta/records/workpapers/2026-12-17-harness-quality-review.md)；agent proxy，不是人类验证）：`01=83.6` / `02=82.8` / `03=85.8` / `10=88.6`，G1–G5 全过；03/10 达标，01/02 未达目标。更早的 2026-11-28 自评报告列出的 86.4/87.8/84.8/91.0 按其自身格值复算应为 86.6/85.6/83.4/90.2，已在[旧报告](../meta/records/workpapers/2026-11-28-quality-review.md)追加更正；以 [quality_score.py](../meta/tools/quality_score.py) 复算为准。外部真人冷读未做，`deliverable_status` 仍是 `draft`；Phase 2 修复后的分数待再复评。

## 待做

| 交付物 | 形态 | 状态 | 依据 |
|---|---|---|---|
| [一页图：约束强度谱与失效覆盖矩阵](./03-mechanism-reference/_figures/constraint-spectrum-matrix.svg) | 图 | **已画（2026-11-28）** | [03 地图](03-mechanism-reference/01-chapters/03-map.md#24-强度覆盖率直线是摘要矩阵是操作定义) + [01-coverage](03-mechanism-reference/03-across-positions/01-coverage.md)（H/D，不是 E 结论） |
| Deck：给工程团队的 30 分钟 | 幻灯片 | 待做 | 02 §0 一页结论、§3.1 R 索引、§3.4 参考架构 |
| 案例页：一个端到端示例 | Markdown | 示意已写；真实场景待补 | [02 附录 C](02-engineering-playbook/04-appendices/03-case.md)；标 illustrative，不是部署 |

## 交付阶段（`deliverable_status`）

| 状态 | 含义 |
|---|---|
| `draft` | 结构在改 |
| `stable` | 结构冻结，可对外 |
| `frozen` | 内容冻结，仅随新证据被动修订 |

文档本身的 `status` 仍用 `seed / draft / stabilized / superseded`；`deliverable_status` 只表示交付阶段。见 [schema](../meta/schema.md#1-文档与来源字段)。

## 一条判据

交付物做不出来的地方，就是研究没做完的地方。

如果某一章反复卡住，说明 `10_topics/` 里对应结论还是「推测」——回去补证据，而不是在交付物里绕过去。
