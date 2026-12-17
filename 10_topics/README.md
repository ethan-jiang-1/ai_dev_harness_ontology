---
status: draft
updated: 2026-12-17
---

# 10_topics：六派与四轴

> **Agent 写入门禁**：在 `10_topics/` 新增或修订判断前，必先读本目录 **[10_topics/AGENTS.md](./AGENTS.md)**（合格判断定义、归派三问、N/I/S 隔离与 L→E 五件套同步纪律）。
> **当前底座口径**：经 2026-11-11 清除与 2026-11-28 源头质量审计，全仓最新源材料与 `E/L/O` 精确计数以 [state.md](../meta/status/state.md) 与 [00_src/manifest.md](../00_src/manifest.md) 为唯一权威（本页不重复抄数；审计见 [2026-11-11](../meta/records/audits/2026-11-11-source-purge.md) 与 [2026-11-28](../meta/records/audits/2026-11-28-source-quality-audit.md)）。


流水线的第二个工位。材料在 `00_src/` 里被读懂，在这里被综合成**可引用的判断**。六派的结构主键是 `RE-01..RE-06`，目录为 `10_topics/re-NN-<派>/`；线索引见 [meta/status/registry.md](../meta/status/registry.md)。

分类轴是**本体凭什么起作用**，不是主题。每一派回答一个工程问题，流派差异在目录名上就能看出来。

## 0. 读者与写法：10_topics 是 Agent + 人的判断台

- **读者**：Agent 与人并重；人可读，但它不是最终文案。
- **写什么**：findings、compare、mechanism、frontier；把 `00_src/` 压成判断、对照、边界。
- **不写什么**：最终交付文案、通俗导读；这些在 `20_deliverables/`。
- **完成信号**：同一话题的判断、边界、缺口，人和 Agent 都能查到。
- **边界**：可用内部术语与证据等级；`20_deliverables/` 负责把它重写成读者语言。

## 四根轴

`10_topics/` 不是按一个维度切的。它有四条正交的轴：

| 轴 | 问什么 | 载体 |
|---|---|---|
| 派轴 | 本体凭什么起作用 | `re-01..re-06/` |
| 部件轴 | 本体接在机器的哪里 | [`00-harness/`](./00-harness/README.md) |
| 时刻轴 | 本体在哪个时刻介入 | [`seams.md`](./seams.md) |
| 形态轴 | 机器拿本体做了什么（引擎/编译/上下文/标签） | [`execution-forms.md`](./execution-forms.md) |

另有四个横切索引：[conclusions](./conclusions.md)（证据）、[objects](./objects.md)（地址/数）、[evidence-anchors](./evidence-anchors.md)（E 的承重数/条件 + digest 节）、[domains](./domains.md)（领域）。形态轴不是索引，是第四根轴。

派轴内部还可以再分**子主题**（`10_topics/re-NN-<派>/<子主题>/README.md`）；那不是第四条轴，是派轴的第二层。派 README 只做地图，详细机制在子主题。

六派不是六个等价的桶，而是 **4+1+1**：

- `00-harness`：回路本身（七个部件）
- `01-04`：回路内的四个介入点（约束 / 判定 / 知识 / 状态）
- `re-05-produce`：回路前（本体从哪来、怎么修）
- `re-06-measure`：回路外（有没有用、用哪把尺）

所以归派一句话是：**01-04 问时刻，05 问来源，06 问尺子；跨派按主效应归派并标双重身份。**

## 一句话地图（时刻轴）

```
        05 生产          03 知识          01 约束        02 判定     04 状态
      本体尚未存在  ──▶   供给上下文  ──▶   动作前拦截  ──▶  输出后校验  ──▶ 跨轮一致
      来源/精化/演化       投影/编译         可逆性/前置条件    漏检/误报      槽位/冲突

      └──────────────────────── 06 测量：这一切到底有没有用 ────────────────────────┘
```

时间轴从左到右：本体先被造出来（05），再被喂进上下文（03），在执行前拦截动作（01），在产出后校验（02），在轮次之间维持一致（04）。06 是绕在整条链外侧的尺子。

**这是时间轴的读法，不是目录顺序。** 目录顺序是派轴 01-06；编号是稳定标识，不是时间顺序。

## 六派对照

| 派 | 回答的问题 | 核心工程思想 | 介入时刻 | 约束强度 | 代表 |
|---|---|---|---|---|---|
| [RE-05 生产](./re-05-produce/README.md) | 本体从哪来、怎么修 | 语法合格 ≠ 语义可执行；规则图须作用域+逻辑组成对构建；精化比新建常见（推测） | 本体未存在时 | — | CASTON、NL2SHACL-Bench、IndusSpec-KG |
| [RE-03 知识](./re-03-knowledge/README.md) | 怎么让它知道得对 | 薄语义层先起量但非普适；静态总结会诱导强模型停查；编译只省预算；配置防 Lint Leakage | 供给时 | 弱 | N&D、2606.03145、CAI、Same Context、AGENTS.md Smells、SWE-Explore、sparql-llm |
| [RE-01 约束](./re-01-constraint/README.md) | 怎么不让它做错事 | 对话拒答在工具模式坍塌，必须由外置确定性闸门 + 因果源绑定 + 进程外延迟提交兜底 | 动作前 / 落盘前 / 读路径 | **强** | Refusal Transfer、Formal RV、KAIROS、StepSafe、Cedar、Fluree、TrustGraph、Glyph |
| [RE-02 判定](./re-02-judgment/README.md) | 怎么知道它做错了 | 判据必须外部且可度量；双 SHACL 引擎防空靶/错码；运行期证据图配轨迹监督；LLM 裁判有能力依赖放水 | 输出时 / 输出后 | 强 | VeriGraph、GraphRail、pySHACL、TopQuadrant/shacl、Trust LLM Judges、HRKG-HD |
| [RE-04 状态](./re-04-state/README.md) | 怎么让它记得对 | 记忆是状态不是集合；入口限体积、离线回溯轨迹验毒、Wiki+Search 协同、多写者分片 | 跨轮 / 跨运行 | 中 | EvoMemState、FIRME、Anthropic Agent Memory、cognee、oxigraph、altk-evolve |
| [RE-06 测量](./re-06-measure/README.md) | 它到底有没有用 | 54% 方差来自重复运行噪声；只看终态漏掉 SLB 与过程错；护栏 ROI 随模型层级翻转 | 旁路 | 元 | SLB、Agents Are Systems、AgentDebugX、MartinFowler Harness ROI、SWE-Explore |

底座另置于 [00-harness](./00-harness/README.md)：控制回路的七个部件，01-04 都是往这些部件上接。

### 派 × 时刻 × 部件

| 派 | 时刻 | 主要部件 |
|---|---|---|
| 01 约束 | 1 动作前 / 4 落盘前 | tools / governance |
| 02 判定 | 2 输出时 / 3 输出后 | verification / observability |
| 03 知识 | 供给（无时刻） | context |
| 04 状态 | 5 跨轮 / 6 跨运行 | memory |
| 05 生产 | 本体存在之前 | — |
| 06 测量 | 旁路 | — |

时刻表与选择规则见 [seams.md](./seams.md)；部件详情见 [00-harness/README.md](./00-harness/README.md)。

## 强度与覆盖率反向

**这是派强度谱**，不是时刻谱。时刻谱见 [seams.md](./seams.md)；部件谱见 [00-harness/README.md](./00-harness/README.md#约束强度谱)。三张谱不要混。

这是全仓库最重要的一张图，也是六派为什么必须分开的理由：

```
约束强度   弱 ────────────────────────────────────────▶ 强
覆盖率     广 ◀───────────────────────────────────────── 窄
          03 知识     04 状态      02 判定     01 约束
```

强度越高，能判定的范围越窄。上下文注入能覆盖一切，但什么都管不住；落盘前授权只覆盖极少数动作，但一旦触发不可绕过。

两条推论：

1. **「本体提升准确率」几乎都发生在弱端**（03 知识派）。强端改善的是「是否可用」，用准确率度量它必然得出「无增益」——这正是 [C-03](./conclusions.md#冲突) 记录的那条方法论问题。
2. **中间空档最缺研究**：大量中间产物（计划、草稿、中间结论）既没判定也没授权，直接流向下一步。

这张图目前是**组织假设**，不是 E 编号结论；现役分散锚点在 E-01、E-12、E-34、E-35、E-39、E-42（原约束端 E-04、E-13 已于 2026-11-11 撤回，原 E-15 已于 2026-11-28 撤回）。把它当强结论引用前，先看 [conclusions](./conclusions.md) 的等级。

## 派与派的边界

分类要能用，边界必须能判。四条规则：

| 边界 | 判据 |
|---|---|
| 01 约束 vs 02 判定 | 前者问「动作能不能做」，后者问「产出对不对」 |
| 02 判定 vs 03 知识 | 前者是**外部判据**在事后把关，后者是**内部供给**在事前铺路 |
| 03 知识 vs 04 状态 | 前者管「这一轮看到什么」，后者管「下一轮还记得什么」 |
| 05 生产 vs 04 状态 | 前者造本体，后者用本体；本体来源与本体用法是两件事 |

跨派的工作（既提方案又做测量）**按主效应归派**，并在派内 README 标「双重身份」。例如 CAI 主效应在 03，同时是 06 最重要的尺子。

## 归派三问（新论文/新项目先答）

1. **它改变的是动作、产出、记忆，还是供给？** 动作前/落盘前 → 01；输出时/输出后 → 02；跨轮 → 04；只喂上下文 → 03；造/修本体 → 05；只量效果 → 06。
2. **它有外部判据、且能改变走向吗？** 只有判据、不能阻断 → 知识注入（03）或表示（05）；只有阻断、没有外部判据 → 硬编码规则，不是本体闸门。
3. **阻断发生在哪一格？** 动作前 → `action-gate`；输出后 → `checker`；落盘前 → `commit-gate`；检索结果返回前 → 轴外位置 `read-path`（暂记 01/commit-gate 的读路径）；推理期条件 → `reasoning-gate`。

例：一篇「用 SHACL 校验工具调用参数并在执行前阻断」的论文 → 01/action-gate；只校验产出 → 02/checker；只把 SHACL 当表示/编译产物、不阻断 → 05/representation；只过滤检索结果 → 01/commit-gate 的读路径 + `seam: read-path`。

## 怎么读这一层

任务路由（做什么→去哪）在 [AGENTS](../AGENTS.md)；从交付物倒查证据在 [meta/loading §从交付物倒查](../meta/workflow/loading.md#从交付物倒查反向加载)。本页只管派与轴的地图。横切索引四个：找跨派结论 → [conclusions](./conclusions.md)；找本派判断 → 该派 `claims.md`；找 E 的承重数/条件 → [evidence-anchors](./evidence-anchors.md)；找地址/对象 → [objects](./objects.md)。

## 论文进库的前置

先转换、再建卡、再消化；`references.md` / `appendix.md` 默认不读。流程与低噪声三件套见 [00_src/README §1/§5](../00_src/README.md)，本页不复述。

## 证据准入：只从 admitted 源取判断

`10_topics/` 的判断只能建立在 `00_src/` 里 `admission: admitted`（含 `admitted (probation)`）的材料上。这是 [CHARTER §4](../CHARTER.md#4-素材准入material-gate) 在判断层的落地。

| 源的状态 | 在 10_topics 里怎么用 |
|---|---|
| `admitted` / `admitted (probation)` | 可撑 `L-xx` / `E-xx`；引 `digest.md`，不引 `card.md` 当内容 |
| `signal` | 只作 `frontier.md` 的线索；**不写进 claims/README/子主题，不撑 E** |
| `excluded` / `withdrawn` | 不引用；已有引用删掉或降级 |

- 一条判断的唯一支撑被降级/移出 → 该判断同步降为 `推测` 或撤回；**不许“结论保留、出处换掉”**。
- 多源支撑里有一源不合格 → 先看剩下的是否还够；不够就降级，并在 `claims.md` 记一条。
- 交付物里的判断必须能追到 admitted 源；追不到的按 `推测` 处理或删。
- 撤回清单以 [2026-11-11 来源清除审计](../meta/records/audits/2026-11-11-source-purge.md) 与 [2026-11-28 源头质量审计](../meta/records/audits/2026-11-28-source-quality-audit.md) 为唯一出处，本页不维护副本。

## 三层来源：N 主干 / I 补充 / S 线索

> 清掉噪声之后，剩下的来源要分层，不能混着用。**主干是规范（N），补充是资料（I），线索是信号（S）。**

| 层 | 是什么 | 能做什么 | 不能做什么 | 在哪 |
|---|---|---|---|---|
| **N 规范性** | 标准、规范、权威本体 | 定义词、定合格性、写边界 | 证明效果、给阈值 | `00_src/standards/*` 标准卡；[规范主干](./trunk.md) |
| **I 资料性** | 论文、工程报告、开源代码 | 给效应量、数据、代码锚、失败模式 | 定义词（定义要回 N 或标 local） | `00_src/papers/*`、`00_src/open-source/*`；各派 `sources.md` |
| **S 线索** | 只在候选队列里的信号 | 提示「有人在说」 | 进 claims/README/交付物；当证据 | 各派 `frontier.md` |

- **主干索引**：[10_topics/trunk.md](./trunk.md) 列出已入卡的 normative 标准（ISO/IEC 21838、OMG Commons、W3C SHACL/SHACL-AF/OWL 2/ODRL、OASIS XACML、GB/T 43697/35273、ODCS），以及它们**不能**定义什么。
- **三层不是三等**：N 管「词对不对」，I 管「效果有没有」，S 管「还有谁在说」。三层都要，但不能互换。
- 各派 `sources.md` 顶部已加「N/I/S 三层读法」；N 指 [trunk](./trunk.md)，I/S 在表内。


## 怎么增长

一篇新论文进库时，先按 4+1+1 判：

- 01-04：**它改变了本体在哪个时刻的行为？** 答得出来就归派。
- 05：**它改变的是本体的来源/精化方式吗？**
- 06：**它改变的是尺子吗？**

答不出来，说明它还没被消化。

每派根目录有四个文件：`README.md`（地图与硬证据，只在判断被改变时改写）、`frontier.md`（活页：前沿问题、信号源、检索式、候选队列、入档判据）、`claims.md`（本派局部结论 `L-xx`）、`sources.md`（本派卡片索引）。方法见 [meta/rules/process.md](../meta/rules/process.md)。

派内可以再有**子主题目录**：`10_topics/re-NN-<派>/<子主题>/README.md`。派 README 只做地图与硬证据；子主题 README 放详细机制。子主题按子机制/子问题命名，不按来源类型；成立条件与素材类型规则见 [ADR 0003](../meta/adr/0003-subtopics-and-source-types.md)。

**本页只做索引**：各派内部结构见各派 README 的「本目录怎么长」。新增子主题只改该派目录，不要求改本页；只有新派/跨派关系变化才动这里。

子主题的薄页合并门槛见 [ADR 0008](../meta/adr/0008-thin-subtopics-merge-audit.md)。

新派不轻易开——先在 [conclusions](./conclusions.md#悬空结论未归派) 记为「悬空结论」，累积三条以上再按 [process](../meta/rules/process.md) 走 ADR + [registry](../meta/status/registry.md) 立 RE 线。横切的领域差异集中在 [domains](./domains.md)，不单独成派。
