# ai_dev_harness_ontology

**研究 harness。本体是研究它的切口，不是目的。**

这个仓库不是一次性成文的文档，而是一条**持续运转的消化流水线**：材料进来 → 精读成卡 → 沉淀成主题 → 抽成交付物。本页给**人**做 router；材料在 `00_src`，**研究判断**（E/L）在 `10_topics`，**成品判断**在 `20_deliverables`（如 01 的 A/B/C/D），方法在 meta。**Agent 的唯一路由表在 [AGENTS](./AGENTS.md)**。

> **先读宪章**：[CHARTER](./CHARTER.md)。这是研究档案，不是软件项目；我们消化、组织、研究资料，交付物是文档，不是可运行系统。
>
> **2026-11-11 证据重置（持续更新）**：宪章 §4 素材准入已生效——未过门旧源已移出，当前活跃论文/开源/结论计数见 [state.md](./meta/status/state.md)。只有 `admitted`（含 probation）材料能撑 E/L/交付物；`signal` 只进 `frontier`（唯一留痕例外见 [CHARTER §5 EX-02](./CHARTER.md#5-唯一例外)）；源撤回后，引用它的判断同步失效。入口：[CHARTER §4](./CHARTER.md#4-素材准入material-gate) · [当前状态](./meta/status/state.md) · [术语基线 v0](./meta/status/term-baseline.md)。

---

## 0. 路由

| 想知道 | 去 |
|---|---|
| **宪章（最高约束）** | **[CHARTER](./CHARTER.md)** |
| 研究问题与假设 | [THESIS](./THESIS.md) |
| 术语（动笔前对齐） | [GLOSSARY](./GLOSSARY.md) |
| 六派地图、子主题、四轴 | [10_topics/README](./10_topics/README.md) |
| 规范主干（N/I/S） | [10_topics/trunk](./10_topics/trunk.md) |
| 跨主题结论（E-xx） | [10_topics/conclusions](./10_topics/conclusions.md) |
| 时刻 / 接缝 | [10_topics/seams](./10_topics/seams.md) |
| 执行形态（第四轴） | [10_topics/execution-forms](./10_topics/execution-forms.md) |
| 结构决策（为什么长这样） | [meta/adr/README](meta/adr/README.md) |
| 控制回路七部件 | [10_topics/00-harness](./10_topics/00-harness/README.md) |
| 材料、卡、消化 | [00_src/README](./00_src/README.md) |
| 落地成本 / 可行性 | [10_topics/re-06-measure/feasibility](./10_topics/re-06-measure/feasibility/README.md) |
| 交付物 | [20_deliverables](./20_deliverables/README.md) |
| 写作约定与字段规范 | [meta/README](./meta/README.md) · [schema](./meta/schema.md) |
| 当前目标与边界 | [current](./meta/status/current.md) |
| 当前计数与欠账 | [state](./meta/status/state.md) · [open-items](./meta/status/open-items.md) |
| 六条 RE 线索引 | [meta/registry](./meta/status/registry.md) |
| 授权与历史案卷 | [meta/records/decisions](./meta/records/decisions.md) · [历史流水](./meta/status/state-log.md) |
| 素材准入（G1–G5） | [CHARTER §4](./CHARTER.md#4-素材准入material-gate) |
| 术语基线 v0 | [meta/term-baseline](./meta/status/term-baseline.md) |
| 第一次接触（人，5 分钟） | [START](./20_deliverables/START.md) |
| 质量口径 / 最新评分 | [rubric v1.3](./meta/deliverables/quality.md) · [2026-12-17 复评](meta/records/workpapers/2026-12-17-quality-review-final.md) |
| 按需加载 | [meta/loading](./meta/workflow/loading.md) |

## 1. 一句话问题

模型能力外溢之后，同一模型在同一任务上仍然拉开差距——差距不在模型，在模型外围那一圈工程：上下文怎么给、状态怎么存、动作怎么放行、结果怎么验、过程怎么看得见。这一圈就是 **harness**。

本体在这个语境里反复被提起，但多停在「把业务语义注入提示词」。本仓库追问更靠工程的一层：

> **本体在 harness 的控制回路里，究竟以什么形式被执行？**

三条工作假设（2026-11-09 拆成可分别检验的子命题；细节与反驳条件见 [THESIS](./THESIS.md)）：

| # | 假设 | 若成立意味着 |
|---|---|---|
| P1a | 本体的价值在**约束与控制**；用准确率度量会低估它 | 「上本体提准确率」类论证应被降权 |
| P1b | **薄语义层**（命名/单位/槽位）先起量，深度结构的边际更小 | 先对齐词汇与单位，再谈本体深度 |
| P1c | 注入增益是**任务形态的函数**，不是普遍常数 | 不承诺跨域准确率增益 |
| P2 | **位置/形态**改变本体效果；不存在位置无关的收益 | 本体工程不能脱离 harness 单独立项 |
| P3a | 判定质量是**权衡**——漏检/误报/审批此消彼长 | 不存在单一向优的判定器 |
| P3b | 不存在单一向优的**本体来源** | curated / LLM / 数据挖掘各有偏向 |

## 2. 目录 = 流水线

一级目录不套 `docs/`：**目录名即地图**。前三个是流水线，其余是支撑。数字前缀就是顺序：`00_src/`（原料）→ `10_topics/`（判断）→ `20_deliverables/`（成品）（[ADR 0019](meta/adr/0019-numbered-pipeline-directories.md)）。

```
00_src/ ────digest────▶ 10_topics/ ────抽取────▶ 20_deliverables/
原文/分解                深度研究                  对外交付
PDF/card/digest          结论可被引用              只抽取不新增
```

| 工位 | 职责 | 完成信号 |
|---|---|---|
| [`00_src/`](./00_src/) | 一篇一目录：PDF + `paper.md` / `references.md` / `appendix.md` + `card.md` + `digest.md` + `figures/`（有图才建） | Agent 不读原文能取用事实/锚点 |
| [`10_topics/`](./10_topics/) | 按六派沉淀；派 README 是地图，子主题 README 是 dashboard | 结论带等级，冲突显式保留，gap/next 可见 |
| [`20_deliverables/`](./20_deliverables/) | 手册、Deck、图等对外物 | 读者不打开 `10_topics/` 能完成任务；细节可链 |

支撑目录：`meta/`（**治理层**：schema 字段 / rules 规则与流程 / workflow 加载与协作 / status 状态账本 / records 授权与审计案卷 / adr 结构决策 / `meta/deliverables` 交付物治理 / templates 模板 / plans 计划 / tools 自检 / archive 历史；入口 [meta/README](./meta/README.md)）。

**三条规矩**：判断顺流而下，证据逆流而上（`20_deliverables` 只从 `10_topics` 抽、不新增判断；被指错时先走上游补证，走 [AGENTS 的修复回路](./AGENTS.md)）；上游可以领先下游；每级自带台账。

**2026-11-11 起加一条硬约束**：只有 `admitted`（含 probation）材料能撑判断；`signal` 只进 `frontier`（唯一留痕例外见 [CHARTER §5 EX-02](./CHARTER.md#5-唯一例外)）；源撤回后，引用它的 E/L/交付段落同步失效。细则见 [CHARTER §4](./CHARTER.md#4-素材准入material-gate)。

### 2.1 三层信息流：各写给谁

> 三层不是“三套深浅”，是**三种读者**。细则见 [ADR 0010](meta/adr/0010-three-layer-information-flow.md)。

| 层 | 读者 | 写什么 | 不写什么 | 完成信号 |
|---|---|---|---|---|
| [`00_src/`](./00_src/) | **Agent** | 干货：思想、工程实践、事实、数字与条件、代码锚、失败模式；digest 自包含 | 面向人的导读、路线图、总结陈词 | Agent 不读原文就能取用一条事实/锚点 |
| [`10_topics/`](./10_topics/) | **Agent + 人** | 组织话题：findings、compare、mechanism、frontier；把 `00_src` 压成判断、对照、边界 | 最终交付文案、通俗导读 | 同一话题的判断/边界/缺口可查 |
| [`20_deliverables/`](./20_deliverables/) | **人** | **前浅后深（硬核置尾）、图文并茂**、按任务组织；前半屏场景与真图表建立直觉，硬核源码/实验边界与正式规格沉尾 | 让读者自己拼 `10_topics`；补丁横幅叠僵尸正文；正文内码墙；主观日历排期 | 读者不打开 `10_topics` 也能完成任务；全层级 `01..N` 连续编号；要细节时知道去哪 |

**一条链**：`00_src` 是原料，`10_topics` 是加工，`20_deliverables` 是成品。成品不要求读者回原料；可以给“细节/出处”链接，但**主路径必须自包含**。

## 3. 六派（RE-01..RE-06）

`10_topics/` 按**本体凭什么起作用**分六派；结构主键 `RE-01..RE-06`，目录名与 [registry](./meta/status/registry.md) 一一对应：

| 派 | 回答的问题 | 核心工程思想 |
|---|---|---|
| [RE-01 约束](./10_topics/re-01-constraint/README.md) | 怎么不让它做错事 | 安全是外部结构边界问题：动作前默认拒绝+因果绑定、落盘前进程外暂扣 |
| [RE-02 判定](./10_topics/re-02-judgment/README.md) | 怎么知道它做错了 | 判据必须外部且可度量 |
| [RE-03 知识](./10_topics/re-03-knowledge/README.md) | 怎么让它知道得对 | 投影 pooled 最高但非普适；编译只省预算、准确率 neutral |
| [RE-04 状态](./10_topics/re-04-state/README.md) | 怎么让它记得对 | 记忆是状态不是集合 |
| [RE-05 生产](./10_topics/re-05-produce/README.md) | 本体从哪来、怎么修 | 来源影响可信度（推测）；精化比新建常见（推测） |
| [RE-06 测量](./10_topics/re-06-measure/README.md) | 它到底有没有用 | 答对≠内部有本体；失败多归工作流 |

> 下表只做索引；“核心工程思想”以各派 README 为准，本页不复述细节。

六派是 **4+1+1**：`01-04` 回路内，`05` 回路前，`06` 回路外。底座是 [00-harness](./10_topics/00-harness/README.md)（控制回路七部件）。四轴说明、边界规则、强度谱见 [10_topics/README](./10_topics/README.md)；形态轴见 [execution-forms](./10_topics/execution-forms.md)。

## 4. 当前状态

**计数只记在 [state](./meta/status/state.md)，目标/边界在 [current](./meta/status/current.md)，欠账在 [open-items](./meta/status/open-items.md)，本页不抄数字。** 结构上：

- `00_src/` — 论文一篇一目录（PDF + 三份 MD + card + digest）；开源 pin commit；材料卡（标准 / 生产 / 工程 / 顶会四条 lane）+ [manifest](./00_src/manifest.md)。
- `10_topics/` — 六派成文；跨派结论见 [conclusions](./10_topics/conclusions.md)；形态轴见 [execution-forms](./10_topics/execution-forms.md)。
- `20_deliverables/` — 4 个子目录，两组视角：[01 现状](./20_deliverables/01-capability-status/README.md) / [02 工程实施](./20_deliverables/02-engineering-playbook/README.md) / [03 机制参考](./20_deliverables/03-mechanism-reference/README.md)（判断/做法/机制，谈你的项目）；[10 落地现状](./20_deliverables/10-production-landscape/README.md)（实证，谈世界；**已有正文与 E-28–E-32 锚点，持续补实证**）。每份的定位与边界见它自己的 `SCOPE.md`。原 04 合成走查已退役（[ADR 0015](meta/adr/0015-retire-04-and-renumber-05-to-10.md)）；原 7 章书稿计划已废弃，没有独立 handbook。

**素材准入**：移出源、撤回 E 与计数以 [state](./meta/status/state.md) 与两轮审计为唯一出处；本页不抄数字。**「现在最该做什么」只看 [current 的「当前目标」](./meta/status/current.md#当前目标下一步做什么)**，本页不另立优先级。最大的外部缺口是没有一条结论被独立复现；边界见 [current](./meta/status/current.md) 与 [open-items](./meta/status/open-items.md)。

自检：`python3 meta/tools/check_repo.py`（文件链/锚点、枚举、ID、清单、计数；见 [ADR 0005](meta/adr/0005-repo-self-check.md)）。

## 5. 怎么增长

本页只指路，不复制流程（流程复制一次就会漂一次）：

- 加论文/开源/材料卡 → [00_src/README](./00_src/README.md) §5；登记按 lane：papers → [papers/manifest](./00_src/papers/manifest.md)，open-source → [open-source/README](./00_src/open-source/README.md)，材料卡 → [00_src/manifest](./00_src/manifest.md) 与各 lane README。
- 加子主题/开刷新轮 → [process](meta/rules/process.md) + [round 模板](./meta/templates/topics/round-template/README.md) + [子主题模板](./meta/templates/topics/subtopic-template/README.md)。
- 改派判断 → 该派 `claims.md`；跨派才动 [conclusions](./10_topics/conclusions.md)。
- 交稿 → [gates](meta/rules/gates.md)，先跑 `python3 meta/tools/check_repo.py`。

纪律见 [AGENTS](./AGENTS.md)（写之后 / 护栏）；本页只指路，不复制流程。

## 版本、维护与许可

| 字段 | 值 |
|---|---|
| 版本 | 2026-12-17（draft） |
| 维护者 / owner | **TBD — owner 指定** |
| 引用 | 建议格式：`<repo URL TBD>`，访问日期；对外引用前确认最新 version |
| 许可 / 分发 | **TBD — owner 决定；未定前不对外分发** |

> 对外交付与外部验证的状态见 [EXECUTIVE-BRIEF](./20_deliverables/EXECUTIVE-BRIEF.md)；真人冷读与真实 pilot 尚未发生。
