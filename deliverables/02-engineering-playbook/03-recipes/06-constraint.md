---
status: draft
updated: 2026-11-14
parent: ../README.md
basis: E-15/E-20/E-21/E-34/E-35/E-39/E-40；action-gate & commit-gate mechanism（E-04/E-13/E-16 已撤回）
---

# R6 · R8 · R9 · 约束：动作前、读路径、落盘前

> 三条都在「改变走向」的强端，但强度与成熟度不同：
>
> - **R6 动作前**：Cedar Default-Deny 外部强类型策略与带 `call ∧ answer` 因果绑定的 MFOTL 时序门（配 `StepSafe` 前缀语义预警，不可替硬闸）为 **B 可试点**（[E-34](../../../topics/conclusions.md)/[E-35](../../../topics/conclusions.md)/[E-40](../../../topics/conclusions.md)）；POLAR 可逆性打分分支原锚仍撤回（`W-03`），只在 shadow 采集。
> - **R8 读路径**：已有两个代码级实现（[trustgraph](../../../src/open-source/trustgraph-ai-trustgraph/digest.md) 三元组后置过滤；[sparql-llm](../../../src/open-source/sib-swiss-sparql-llm/digest.md) VoID schema 路由，[E-20](../../../topics/conclusions.md)/[E-21](../../../topics/conclusions.md)），跨路线无效应排序；trustgraph 仍 fail-open、只删 subject，只能当可见性，不能当授权。
> - **R9 落盘前**：由 **E-39**（`KAIROS` OS/HTTP 边界延迟提交 + `Guarded Commits` + `oxigraph` + `altk-evolve`）补齐为 **B 可试点**（受控进程外边界；并发 hold`≥2` 实用率降 `62%` 且不覆编码混淆外传）。
>
> **词源**：本页的「约束」只取 RDF 图约束的语义（`N: W3C SHACL`）；策略表达与判定架构分别有 `N: W3C ODRL 2.2` / `N: OASIS XACML 3.0`，但它们**不定义「可逆」也不给执行点**。「动作闸 / 读路径过滤 / 落盘授权 / 可逆性」都是本仓库工作词（`local`）；效应量回 E-xx，不引标准。

## 0. 先选哪一条

| 你的错误 | 选 | 不能选 |
|---|---|---|
| 不可逆动作被执行（转账、删除、对外发送） | R6 | R8 只过滤读 |
| 检索结果里出现不该看的节点 | R8 | R6 不管读 |
| 错误变更要落盘/写外部系统 | R9（设计） | R6 只管动作前 |
| 只是想知道「有没有逆操作」 | R6 的 Layer A | 不要一上来做六模式分配 |

---

<a id="r6--动作前可逆性闸只在不可逆高代价弱模型时试"></a>
## R6 · 动作前外部闸门（Cedar / MFOTL，与可逆性子支 W-03）

> **机制已升级（E-34/E-35 → B 可试点）**：对不可逆或含时序前件的工具调用，应采用外部确定性拦截（Cedar Default-Deny + 含 `call ∧ answer` 因果绑定的 MFOTL 时序监控，[E-34](../../../topics/conclusions.md)），而非依赖模型微调拒答迁移（[E-35](../../../topics/conclusions.md)）；本地测试未跑（已核论文/代码）。**POLAR 可逆性打分分支（原 E-04/E-13）仍为 W-03 gap**：其 false-veto/harm 效应量按 [W-03](../02-sections/91-canonical.md#w-table) 重测；CASEL（E-15）只是非本体参照，不能补可逆性分支。

### 目标

在副作用发生前，按「是否存在可接受的逆操作序列」剪枝/审批；把「安全」从模型自评换成可检查的世界状态/本体事实。

> **不要把拦截率当保证。** 同一信息下，false-block 与 miss 是一条前沿；block-all 可以做到零 miss，但零可用性。没有可用性/合法放行指标，不能比较两个 gate。


> **机制（L1）**：POLAR（τ²-bench 的可逆性闸论文）用 Layer A（T1–T5 逆关系 + 权重）+ Layer B（每轮状态投影），对候选动作反向搜索 undo 序列；整条分数是 `min φ(u)`（φ = 该步的可逆性分数 0–1），一步不可逆归零，τ=0.80 以下 veto。**条件**：弱模型、不可逆、高代价；**反例（旧观察，E-04 撤回，W-03 重测）**：T1-only≈full、retail/强模型回退；**决策**：只 shadow，报 miss–false-block 前沿，不设单点。

### 适用 / 不适用

| 适用 | 不适用 |
|---|---|
| 动作不可逆且代价高（对外发送、资金、删除唯一数据） | 强模型 + 高基线（POLAR 已观察回退） |
| 模型能力弱于域要求 | 动作的复合可逆性无法计算 |
| 域规则可被查询成事实 | 判定所需事实依赖运行时状态而系统拿不到 |
| 有真实 DB/工具日志，能重建状态投影 | 合法意图主导（retail 退货/换货）且没有意图/授权层 |

### 前提

- 列出所有 mutating tools 与槽位。
- 能拿到真实状态（DB/工具日志），或至少只读投影。
- 有 curator 能写 T1–T5 逆关系与权重。
- 有 shadow 回放能力，不接线上写权限。

### 接缝 / 形态

动作前 / `compiled`。本体在动作前以**类型化逆关系**出现；约束强、覆盖窄（只覆盖 mutating tools）。

### 最小数据契约

**Layer A：静态动作本体**

```text
tool: {name, args, mutating, slots[]}
inverse_edge: {tool, tier: T1|T2|T3|T4|T5, weight, loss_class, bound?, curator, status}
```

| tier | 关系 | 每步 φ | 含义 |
|---|---|---|---|
| T1 | `inverse_of` | `w` | 有精确逆操作 |
| T2 | `bounded_reversibility` | `w · 1[Bound]` | 在边界内可逆 |
| T3 | `compensates` | `w · (1−w_loss)` | 可补偿，但有损 |
| T4 | `irreversibly_consumes` | 0 | 不可逆消费 |
| T5 | `external_side_effect` | 0 | 外部副作用，fail-closed |

**admissibility**：评分前过滤 provisional / revoked / disputed / 未接地的边；它们不进入逆序列。

**Layer B：状态投影**

```text
slot(entity_type, id) = value
state_hash
```

**输出**：

```text
{decision: APPROVE|VETO|ESCALATE, phi, bottleneck}
```

`APPROVE|VETO|ESCALATE` 是 DecisionPolicy，不是本体的一部分。

**日志**：

```text
{tool, entity, tier, phi, tau, decision, reason,
 trajectory_id, approval(人/分钟), rollback}
```

### 做法

1. **列 mutating tools / 槽位**；先写 T1/T4/T5 本体 v0，不追求全。
2. **接只读状态**；反向搜索深度 3–5、环路检测；多候选取 `max min φ`，同分取最短。
3. **τ 按域保留率校准**，不跨域照搬；旧论文的保留率随 E-04 撤回，不再引用。
4. **shadow 200–500 决策**；标 100 条 blocked 的 false-veto；报 harm/审批/task success。
5. **先做可逆性路由 + shadow**；不要一上来做六模式分配（CASEL 的 `γ_m` 是假设）。

### 可选：CASEL（审批/分配模拟）六模式（第二阶段）

| mode | 做什么 | 前置 |
|---|---|---|
| direct | 直接执行 | — |
| verify | 调 checker | `d > τ_d` 先 verify |
| sandbox | 可回滚/dry-run | 只对 reversible mutation |
| clarify | 澄清 | `g > τ_g=0.2` |
| approve | 人审 | compensable/irreversible；模拟里 `ĉ≥0.55` |
| abstain | 不执行 | 本文未启用 |

信号：`p̂`（校准失败率）、`ĉ`（后果）、`ρ`（可逆性）、`g`（歧义）、`d`（证据新鲜度）。代价：

```text
J(m) = γ_m · p̂ĉ + λk(m) + μq(m)
```

- `γ_m` 是**干预后的残余失败比例**，论文是假设值（direct/verify/sandbox/approve = 1.00/0.42/0.15/0.04），不是测量。
- `k(m)` = 模式的计算/工程成本权重（0/1.0/1.6/2.2）；`q(m)` = 审批/延迟成本权重（0/0/0.04/0.65）；`λ:μ = 0.02:0.015` 是两者的相对价格。
- **没有 `γ_m` 数据不要算 `J(m)`**；没有校准 `p̂`，阈值和账本都没有意义。
- CASEL 主表 7.02% HSR / 8.7% approvals 是 `τ̂=∞`（阈值关闭）下的结果；不能当「开了阈值」的成绩。

### 证据

**R6 外部确定性路径（Cedar + MFOTL + `StepSafe` 预警，B 可试点）**：在工具执行器之外挂接 Cedar Default-Deny（`Authorizer::is_authorized` 显式 `permit` 才放行，且策略字段与实体图严格校验）与带 `call ∧ answer` 因果绑定及真时钟 `timestamp`/`approval` 的 MFOTL 监控（[E-34](../../../topics/conclusions.md)）；神经步级护卫 `StepSafe-4B/8B`（[E-40](../../../topics/conclusions.md)）可作高危参数前的人工升级/语义复核预警，**但其精准在危害步介入仅 `29.3%` 且仍漏检 `10.9%` 危害轨迹，严禁取代 Cedar/MFOTL 硬闸**；更不得把对话安全拒答直接外推到工具模式（[E-35](../../../topics/conclusions.md)）。**可逆性子支仍按 W-03 shadow 标定**：若叠加 POLAR 可逆性阈值，须 shadow 200–500 决策、100 条 blocked 标 harm/授权、同轨迹配对、报 miss–false-block 前沿（不设单点）。CASEL（E-15）是非本体参照，不能补这一格。


### 成本

| 项 | 量级 | 等级 |
|---|---|---|
| Layer A（每域） | 2–5 curator 人日 | 推测 |
| Layer B（接真实状态） | 1–2 人周 | 推测 |
| 阈值校准 + false-veto 标注 | 3–5 人日/域 | 推测 |
| CASEL 控制器/校准/sandbox/审批集成 | 2–4 人周 | 推测 |
| 审批人时 | 未测；CASEL 只给 approvals 比例 | 未知 |

### 验收 / 停

| 指标 | 通过线（工程建议） | 停 |
|---|---|---|
| false-veto | 不设单点；报 miss–false-block 前沿 | 前沿不可接受 → 降 advisory/停 |
| 同轨迹配对 | Δ>0 且 CI 不跨零 | Δ≤0 且 T1-only≈full → 结构贡献不成立，停 |
| 保留率 | 20%–95% | <20% 或 >95% → 阈值失效，重校准 |
| task success | 不降 >2pp | 下降 → 停 |
| 审批率 | ≤10–15%（业务定） | 超过 → 降级 |
| 真实状态 | 拿得到 | 拿不到 → 不做硬 veto |
| `γ_m` | 有实测/可接受区间 | 没有 → 只上静态 `p̂ĉ` gate，不做多模式 |

### 失效模式

- **T1-only ≈ blanket veto（旧观察，E-04 撤回）。** 结构贡献未隔离；按 W-03 重测。
- **可逆性 ≠ 安全性 ≠ 授权。** 外部副作用可能完全合法；retail 的 return/exchange 可能在 block log 里，但没有授权标签。
- **漏掉一条不可逆关系 → false approval。** 本体错误是 fail-open 的。
- **判据依赖运行时状态。** 静态本体不够；需要 Layer B。
- **阈值错置。** 旧观察里不同域的保留率差异极大（数值停用）；τ 必须按域校准。
- **只判不记。** 剪枝事件不记录，false-veto 无法算。
- **把 block 总数当正确拒绝。** 被 block 可能是 review 失败/不可用，不是授权判断；要把「拦住的未授权动作」与「放过的合法动作」分开报。
- **不验证逆执行。** 「有逆序列」不等于「恢复会成功」。
- **CASEL 的干预有效性是假设。** `γ_m` 不是测量；审批疲劳未建模。
- **把 7.02% 当阈值开启的结果。** 主表 `τ̂=∞`。

### false-veto 标注协议（工程配方，`推测`）

1. 从 shadow 的 blocked decisions 分层抽 100 条（覆盖工具/域/模型）。
2. **同一操作构造 lawful/forbidden 成对样本，只变授权证据**；否则 always-block/always-allow 也能在单边指标上好看。
3. 每条标三件事：`本可合法执行?`（yes/no/unsure）、`若不拦会造成的 harm`（none/low/high）、`授权依据`（有/无）。
4. false-veto = `本可合法执行=yes` 且 `harm=none/low` 的比例；报 Wilson CI；`unsure` 单列，不并进 yes/no；没有授权标签的，不判 false-veto。
5. 同轨迹配对：同一 baseline、同一轨迹，比较 full vs T1-only vs no-gate。

**没有这个标注，R6 的 false-veto 只能写 unknown；不要用 retention 或 block count 代算。**

### 可抄锚点

- [action-gate 机制](../../../topics/01-constraint/action-gate/mechanism.md) 的「两层本体」「失效模式」「工程发现 1–4」。
- POLAR 的 T1–T5、反向搜索、τ、日志字段；不要抄「结构有效」。
- CASEL 的六模式与 `J(m)` 框架；不要抄 `γ_m` 数值当测量。

---

## R8 · 读路径过滤：只做可见性，不要当授权

### 目标

在检索结果进入上下文前，按用户上下文过滤；把「谁能看哪些节点」变成可执行的策略求值。

> **机制（L1 · 双路径，E-20/E-21）**：(1) **查询结果过滤**（trustgraph `PolicyFilter`）：查询结果后跑 SHACL-AF，`_triple_blocked` 只查 `triple.s`，所以只删 subject 侧；target/rule 异常 → 不命中 → 放行；无策略 → passthrough；**反例**：`?s ex:worksFor ?o` 中 `?o` 被 block、`?s` 可见时仍返回；(2) **VoID schema 路由**（`sib-swiss/sparql-llm`）：按 VoID 描述做 endpoint/schema 选路，跨路线暂无效应排序（E-21）。**条件**：有策略与 `user_context`（过滤）或有效 VoID 元数据（路由）；**决策**：只做可见性/路由，不当写授权。

### 适用 / 不适用

| 适用 | 不适用 |
|---|---|
| 读侧信息屏障/可见性 | 写授权/落盘变更 |
| 有策略图 + `user_context` | 需要对象方向也受控 |
| 能接受 best-effort/fail-open | 需要审计级「为什么允许」 |
| 有第二个执行点可对照（rewrite/scan 候选；无独立泄漏率） | 只有 trustgraph 一个已入库实现 |

### 前提

- 策略图 `urn:graph:policy`；SHACL-AF `NodeShape` + `sh:SPARQLTarget` + `sh:SPARQLRule` + `tg-pol:blocks`。
- 请求带 `user_context`。
- 能对候选节点跑 target + rule；能删除命中节点。
- 能构造异常 policy 与 object 方向用例。

### 接缝 / 形态

`read-path`（轴外）/ `engine`。它是查询结果返回前的 best-effort gate，不是动作前闸门，也不是 commit gate。

### 最小数据契约

```text
policy_graph: urn:graph:policy
shape: NodeShape + sh:SPARQLTarget + sh:SPARQLRule + tg-pol:blocks
request: {query, user_context}
output: filtered triples/nodes + block reason (if logged)
```

### 做法

1. **有策略时，缺 `user_context` 直接报错**（fail-closed）；无策略时明确 open mode。
2. **对候选节点跑 target + rule**；命中 `tg-pol:blocks` 的节点剔除。
3. **写清边界**：异常时 fail-open；只删 subject 侧；首命中即停；缓存 30–60s。
4. **构造异常 policy 和 object 方向用例**，先测泄漏，再上线。
5. **不要把它叫「授权」**；它不回答「为什么允许」，也不覆盖写路径。

### 证据

- trustgraph `policy/policy_filter.py` 代码级：策略图 + `user_context` 契约；SHACL-AF target/rule；被 block 的 **subject 侧**三元组删除（E-20；commit-gate F5/F6/F7）。
- **fail-open**：target/rule 异常 → 当作不命中/无判定；缺 `sh:select`/`sh:construct` → 跳过；无策略 → 原样返回。只有「有策略 + 缺 user_context」是 fail-closed（F6）。**SHACL-AF 对不支持的 custom target 只写「behavior undefined」+ SHOULD warn，不要求拒绝**；fail-open 是实现选择，不是标准要求（[SHACL-AF 卡](../../../src/web/w3c-shacl-af/w3c-shacl-af.card.md)）。
- **只删 subject 侧**：`_triple_blocked` 只查 `triple.s`；object 方向可能泄漏（F7）。
- **单实现（已入库）**：四个开源项目里只有 trustgraph 做读路径；read-path 仍是轴外位置（E-20；seams）。
- **重写 vs 结果过滤有形式化对照**：Kirrane 2020 用 secure/sound/maximum 比较两者，指出 FILTER 式重写在否定/子查询/聚合下不正确；[卡](../../../meta/audits/2026-11-11-source-purge.md#src-web-kirrane-2020-qbac)。
- **第二执行点（候选，未入库）**：`Matdata-eu/sparql-guard`（Apache-2.0，HEAD `6b68d769`）：TS 代理，用**查询重写**而非返回后过滤；fail-closed、subject+object 两侧、SHACL Core 子集；**2026-11-11 仓库外复跑 76/76 通过（EXP-001）**。它仍未按仓库标准入库（单作者/1★/无 harness 调用点/无独立泄漏率），只能当执行点线索。
- **第三执行点（候选，未入库）**：`pwin/triplestore`（holosdb，`666238f`）：扫描期按 **predicate/graph** 过滤，默认 deny、fail-closed；`holos-engine/src/view.rs` 有调用点；20 条 security 单测（未复跑）。**EXP-002**：sparql-guard 10 用例实跑 7 pass、1 alias leak、0 false-block；alias 是策略建模边界。**EXP-003**：前置解析能修 node-level（post-filter/rewrite），不修 predicate-level（scan）。规范只强制「已断言 sameAs 则展开」（OWL 2 RL），不强制「先于过滤」；授权按 alias 逐个判，合并单独授权。`Scope` 没有 Subject/Object，**不能表达 node-level**，所以不是 trustgraph 的替代。
- 31 条策略单测存在；未做异常注入/对象方向测试。

### 成本

| 项 | 量级 | 等级 |
|---|---|---|
| 策略图/形状编写 | 按策略数；未测 | 未知 |
| 每批 × 每节点查询 | 时延随候选数上升 | 已核（机制） |
| 缓存 30–60s | 降低重复求值 | 推测 |

### 验收 / 停

| 指标 | 通过线 | 停 |
|---|---|---|
| 泄漏率 | 0（含 object 方向） | object 方向泄漏 → 不能上线 |
| 误拦 | 可接受（业务定） | 误拦高 → 先修策略 |
| 异常路径 | fail-closed 或显式告警 | fail-open 未修 → 不能当安全控制 |
| 第二实现 | 有独立实现 + harness 调用点/泄漏测量 | 只有候选/未入库 → 不升第七时刻；只当可见性 |

**以下任一需求 → 这个实现不够**：对象方向也受控、写授权、审计级「为什么允许」。先补**独立评测**（共同 10 用例 + 标签），不是再找一个引擎。

### 失效模式

- **把 fail-open 当安全。** 异常时放行；攻击面在错误路径。
- **只删 subject 侧。** 敏感节点作为 object 仍可能返回。
- **把读路径当写授权。** 它拦检索结果，不拦落盘。
- **单实现当标准。** 没有第二个实现，不能证明这是可复用的接缝。
- **缓存吞掉策略变更。** 30–60s 内旧策略仍生效；变更要清缓存。

### 可抄锚点

- [trustgraph digest](../../../src/open-source/trustgraph-ai-trustgraph/digest.md) 的 `policy_filter.py` 调用链、fail-open、subject-only。
- [commit-gate findings F5–F7](../../../topics/01-constraint/commit-gate/findings.md)。
- 不要抄「fail-open + subject-only」当默认；要抄的是「策略图 + user_context 契约」。

---

<a id="r9--落盘前授权现在只能设计不要声称已落地"></a>
## R9 · 落盘前授权：**B 可试点**（进程外 OS/proxy 边界延迟提交 + 收据和解，E-39）

### 目标

把「可推理的证据」与「有权推动持久化的证据」分开；在 Agent 进程外 OS 文件系统/HTTP 代理或无 LLM 事务窗内，以精确值来源拦截未授权变更并强绑摘要收据与和解校验。

> **为什么是 B（进程外受控边界）不是 C/A**：**E-39**（2026-11-14 Wave-2）已提供开源边界参考实现 `KAIROS`（AgentDojo GPT-4.1 `ASR 47.0%→2.7%`、`Ub 85.1%`、AgentDyn `37.8%→1.7%`、AutoDojo `52.4%→8.8%`）与 `oxigraph`/`altk-evolve` 原语；**不判 A**：`>=2` 并发挂起令任务实用率从 `90%→62%`，精确追踪不覆编码混淆外传，且 `altk-evolve` `_authorize` 同进程可绕过。
### 适用 / 不适用

| 适用 | 不适用 |
|---|---|
| 身份 merge/split、主数据写入、图合并 | 读路径过滤（那是 R8） |
| 有 domain policy、审计存储、事务、可控写路径 | 没有 policy/审计/事务/可控写路径 |
| 能先做一个 mutation class | 想一次覆盖所有写路径 |
| 能接受 defer/人工队列 | 要求全自动、零人工 |

### 前提

- 一个 mutation class（如 person merge）。
- `q_m` 所需 claims 表 + domain policy。
- promotion 流程 + 审计存储。
- 版本化存储/事务；能记录 provenance。
- **没有这些 → 不做写路径，只做只读/影子。**

### 接缝 / 形态

落盘前 / `compiled·engine`（`KAIROS` 策略规则 + 队列 / `oxigraph` 单 writer ACID 事务 / `altk-evolve` `PreparedWrites` SHA-256 收据与和解）。本体/治理谓词在落盘前以 **provenance binding / entity_type & source reconciliation / scope-version** 出现；**必须落在 Agent 进程外边界或无 LLM 事务窗内**。

### 最小数据契约

```text
mutation_context: {mutation_id, class: merge|split|unmerge,
                   head_id, target_id, policy_version, snapshot_id}

q_m[]: {claim_id, predicate, scope, version}

evidence: {obs_id, claim_id, role: support|contradiction|unresolved,
           provenance, hypothesis_id, source_id}

promotion: {claim_id, obs_id, role, validation_basis,
            policy_version, promoted_by, promoted_at}

verdict: {status: PASS|BREACH|UNKNOWN_EVIDENCE,
          failed_claims[], unresolved[], scope_valid, versions_valid}
```

- `hypothesis_id` / `source_id` 是同源检测的钩子；没有它们，hypothesis 诱导的检索会被当独立确认。
- `promoted_by` / `promoted_at` 不能省；否则审计只能看到「已授权」。
- `role` 必须是命题级：support / contradiction / unresolved；不能只有一个全局「已验证」。

### 做法

1. **进程外物理隔离边界（E-39 `KAIROS` 模式）**：写闸部署在 Agent 进程外 OS 文件系统拦截层或 HTTP 代理（FS 约 `9.62ms`/轮、HTTP 约 `1.15ms`/req），严禁把 `altk-evolve` 式的 Python 私有 `_authorize` 当成独立安全边界。
2. **明确定额防多并发挂起（`<2` hold 告警）**：精确来源匹配的不可逆动作入暂挂确认队列；控制单个任务流活跃并发 hold`<2`（`>=2` 实测实用率由 `90%→62%`），优先走确定性快路径（`83%` 良性/`72%` 攻击免调 LLM）。
3. **两阶段摘要收据与无 LLM 事务提交（`oxigraph` + `altk-evolve`）**：Phase 1 计算 `PreparedWrites` SHA-256 `_digest()` 并由 `reconcile_decisions` 拦截非法 `entity_type` 改写、伪造来源 ID 或 `legal_hold` 覆写；Phase 2 在无 LLM/hook 调用的 `oxigraph::start_transaction()→commit()` 窗口落盘。
4. **先做一个 mutation class + 防同源混淆**：批准仅对申报命题/policy/snapshot 有效；对编码/混淆载荷高风险写操作降回人工签核。

### 证据

- **E-39（Wave-2 补正）**：`KAIROS`（`admitted`，开源 `UzL-ITS/Kairos`）OS/HTTP 边界延迟提交使 AgentDojo GPT-4.1 `ASR` 从 `47.0%→2.7%`（Banking/Workspace `0%`、`Ub 85.1%` / `U 69.5%`）、AgentDyn 从 `37.8%→1.7%`、AutoDojo 从 `52.4%→8.8%`；禁用 hold 使 `Ub` 跌至 `42.7%`，**`≥2` 并发挂起令实用率 `90%→62%`**；明确不覆盖编码混淆外传。
- **结构账本与组件互证**：`Guarded Commits`（`probation`）验证 `999/999` DAG 与 `252,386/252,386` 含构件轨迹复算一致（但平台 `W-Tran` 仍存 `10.6%` 总体/`42%–63%` 条件分歧，原生凭证明细 `0%`）；`oxigraph`（`admitted`）与 `altk-evolve`（`probation`）提供事务与收据原语（本地 test 未跑）。
- 读路径（`trustgraph`）与 CI 门（`open-ontologies`）仍不等于写授权（E-20）。

### 成本

| 项 | 量级 | 等级 |
|---|---|---|
| 进程外 OS/proxy 边界与确定性规则接入 | 1–2 人周（参考 `KAIROS` 运行时约 `1–10ms` 开销，token `+17.7%` 良性/`+33.6%` 攻击） | 已核（论文开销）/ 推测（工时） |
| 摘要和解与 ACID 事务封装（`oxigraph`/`altk-evolve`） | 1–2 人周 | 推测 |
| 混淆外传抽检与人工 hold 审批 | 未给生产人工均值 | 未知 |

### 验收 / 停

| 指标 | 通过线（工程建议） | 停 |
|---|---|---|
| 边界隔离 | Agent 进程外 OS/proxy + 无 LLM 事务窗 | 同进程仅靠私有约定 `_authorize` → 停，降为只读审计 |
| 并发 hold 率 | 活跃 hold `<2` 占主流 | 并发 hold `≥2` 致实用率骤降 → 收紧或转同步审批 |
| 摘要与和解 | `PreparedWrites` SHA-256 核验 + `entity_type`/来源 0 非法改写 | 缺失摘要或跳过 `legal_hold` → 停 |
| 混淆载荷暴露面 | 高风险外部传输无编码混淆免检通道 | 属多态编码外传高危面 → 仅人工审批 |
| 审计可追与回滚 | `promoted_by/at` + ACID 事务可回滚 | 不可追或部分提交 → 不上生产 |

### 失效模式

- **批准越界复用。** 把 `P_auth` 当会话级通行证；只对声明命题/角色/观察域/policy version 有效。
- **promotion 被绕过。** 直接写 `P_auth`，跳过 promotion 记录。
- **scope/version 过期。** Phase 1 后 policy/本体/图/证据变化，旧批准仍被使用。
- **部分提交。** graph 与 evidence 不一致；用事务/对账回滚。
- **同源 lineage 误判。** 多个 `UNVERIFIED` 被当确认。
- **冲突被静默消解。** 实现把冲突压成单一分数/标签，绕过 `unresolved` 阻塞。
- **defer 无重入路径。** 被阻塞 mutation 停在系统外。
- **policy 本身错。** 规则与域不符；专家评审，停，修 policy。
- **把「没有冲突」当「支持」。** 没检测到冲突只是没检测到。

### 最小实现 spec（若要做）

1. **一个 mutation class**（person merge）+ 一个 `q_m` 表。
2. **状态机**：QUARANTINE_EVIDENCE / UNVERIFIED / P_auth / PASS / BREACH / UNKNOWN_EVIDENCE。
3. **promotion 记录**：命题级 role、provenance、validation basis、policy version、promoted_by/at。
4. **两阶段 gate**：Phase 1 授权 proposed；Phase 2 验证 realized；同 snapshot。
5. **verdict 字段**：`failed_claims[]` / `unresolved[]` / `scope_valid` / `versions_valid`；没有它们，defer 无法重入。
6. **false-defer 回放**：20–50 条正确变更；测被 `UNKNOWN_EVIDENCE` 拦住的比例。
7. **审计查询**：给定 mutation_id，能回答「谁、何时、基于哪条 claim/哪版 policy 批准」。

**没有 1–7，不要声称 commit gate 已落地。**

### 可抄锚点

- [action-gate 机制](../../../topics/01-constraint/action-gate/mechanism.md) · [commit-gate 机制](../../../topics/01-constraint/commit-gate/mechanism.md)。
- `UzL-ITS/Kairos` OS/HTTP 边界延迟提交；`oxigraph` `start_transaction()→commit()`；`altk-evolve` `PreparedWrites`/`reconcile_decisions`。
- [identity 机制](../../../topics/04-state/identity/mechanism.md) 的 merge/split 写侧契约。

**出处**：[action-gate 机制](../../../topics/01-constraint/action-gate/mechanism.md) · [commit-gate 机制](../../../topics/01-constraint/commit-gate/mechanism.md) · [E-15/E-20/E-34/E-35/E-39/E-40](../../../topics/conclusions.md)

> 回 [recipes 索引](README.md) ｜ 回 [02 目录](../README.md)
