---
status: draft
updated: 2026-11-14
parent: ../README.md
---

# Canonical：01 的计数、阈值与现役口径

> **阈值与判定口径只在这里定义；其他页引用数值时不另立口径。** 本页只做对账与索引，不新增判断。

## 1. 计数

| 项 | 值 | 说明 |
|---|---|---|
| 能力行 | 14 | 13 行有 admitted 源或设计锚 + 1 行 gap（#11 推理期；#6 可逆性支仍注 W-03）；[map §2.2](../01-chapters/03-map.md#22-一张表) / [§2.2b](../01-chapters/03-map.md#22b-gap待新源1-行) |
| A 可先落地 | 3 | #1 点位语义（K1）、#9 OBDA、#10 离线/CI SHACL |
| B 可试点 | 8 | #2 投影、#3 编译、#4 证据契约（`VeriGraph`）、#5 checker（双 SHACL+旁路语义）、#6 外部动作闸（Cedar/MFOTL+`StepSafe`）、#7 记忆、#8 读路径、#13 进程外延迟提交闸（`KAIROS`） |
| C 只能设计 | 1 | #14 确定性（E-41 组件就位，缺多轮重放实验） |
| 非本体（参照） | 1 | #12 审批/多模式分配 |
| gap / 待新源 | 1 | #11 推理期条件验证（原锚 E-16 withdrawn；另 #6 可逆性支留 W-03） |
| 期待 | 9 | X1–X9（[acceptance §5.2](../01-chapters/06-acceptance.md#52-期待与数据需求验收规格)） |
| 知识条件 | 5 | K0–K4；01 主路径 K0–K2；**论文代号，非标准**；见 [K 页](03-k-ladder.md) |
| 13 个非 gap 行的证据等级 | 已核 8 / 代码 4 / 模拟 1 | 不含 1 个 withdrawn→gap 行（#14 含 `oxigraph`/`SLB` 已核组件 + 端到端推测） |
| 跨派结论 basis | 30+ | E-01–E-25、E-27、E-33–E-41；01 主路径只引仍 admitted 的 E |
| W 编号 | 7 行（W-07 不在本份用） | W-07（SFE-O）见 [02 canonical §1.1](../../02-engineering-playbook/04-appendices/06-canonical.md#w-table) |
| 反向条目 | 2 | [boundaries §4.3](../01-chapters/05-boundaries.md#43-反向在已测条件下不要做)；另 3 条原锚撤回，列“待新源”不作 D |
| 不能当前提 | 6 | [boundaries §4.2](../01-chapters/05-boundaries.md#42-还不能当工作前提) |
| 证据边界 | 5 | [boundaries §4.4](../01-chapters/05-boundaries.md#44-证据边界) |
| 能力组 | 6（合并为 1 页） | [capabilities](../01-chapters/04-capabilities.md) |
| 数据表 | 8 | [01 §数据表](../03-data/) |
| 决策记录 | 6 + 1 对照 | [decision-record](../01-chapters/07-decision-record.md) |

> **A/B/C 的计数只数有 admitted 源或设计锚的 12 行；#12 是非本体参照，不进分母；#11 是 withdrawn→gap（#6 可逆性子支另注 W-03），不进 A/B/C。** 与 README §0 的 C 桶（1 项）一致。

## 2. 阈值（X1–X9）

> **K 代号见 [K 页](03-k-ladder.md)**：K0–K4 是论文实验条件，不是行业标准。本表只写门槛。

| # | 期待 | 现役门槛 | 出处 | 没过怎么办 |
|---|---|---|---|---|
| X1 | 点位语义 vs 原始点位 | ≥ +10pp | E-12；本域工程门 | 停在点位语义，不做投影 |
| X2 | 知识投影文本 vs 点位语义 | ≥ +5pp；≤60k 字符 | E-12 | 停在点位语义 |
| X3 | 编译 | `p_h` 的 95% CI 下界 > `p_min = 2% + c/(0.929Q)`；p95 不超预算 | E-08/E-14 | 不编译；先 shadow 量 `p_h`（smoke 100–200，判门 1,600–2,000；[标定](../../../topics/03-knowledge/compilation/mechanism.md#p_h-calibration)） |
| X4 | checker | 结构：双 SHACL + `targeted > 0` + `DASH.FailureResult` 双检（假阴 0）；长依赖语义离线旁路审计 | E-38（`pySHACL`+`TopQuadrant`+`HRKG-HD`） | 单模型语义漂移或低延要求严 → 停在结构+旁路抽检 |
| X5 | 动作闸 | Cedar Default-Deny + MFOTL 时序与 `call ∧ answer` 因果绑定 + `StepSafe` 前缀预警（可逆性支仍 W-03） | E-34/E-35/E-40；E-15 参照 | 缺审批字段/未绑返值禁硬阻；`StepSafe` 仍漏 `10.9%` 禁替硬闸 |
| X6 | 记忆 | CMR 或 Acc@complete ≥+10pp；merge precision ≥90%（**90% 是预登记线，`推测`**） | E-05/E-17 | 不做 registry |
| X7 | 读路径 | object 方向 0 泄漏 | E-20 | 标单实现；不当授权 |
| X8 | 写路径 | 进程外 OS/proxy 边界（`KAIROS`）+ SHA-256 收据 + 和解校验；并发 hold `<2` 队列告警 | E-39 | 并发 hold`≥2` 实用率降 `62%` 或属编码外传风险场景 → 只读影子 |
| X9 | 确定性 | 组件可锁定（`Store::snapshot()`+和解+Envelope），缺跨 `N` 次重放通过率曲线 | E-41 | 标 C；先测多轮基线再承诺 |

### 2.1 补充：#10 离线/CI SHACL（不在 X1–X9 里）

| 项 | 值 | 出处 | 量不出时 |
|---|---|---|---|
| 负例检出 | 100% | E-20；[记录 3](../01-chapters/07-decision-record.md) | 不宣称三态通过 |
| 干净样本误报 | ≤5% | 同上 | 标 `untested` |
| 三态 | 0/2/3；读 JSON，不看 exit code | E-20：open-ontologies 把 `conforms:null` 映射成 exit 2 | 只能报「未检查完」 |
| 样本量 | **未定（gap）** | — | 先用你现有的负例集，记下条数 |

> **#10 是「本体被执行」但不在 agent 回路内**；它进表是因为能给 CI 一个可复算的通过/违反/未检查完，不是因为它改变了 agent 行为。

> **X7 的「object 0 泄漏」是验收值，不是 A/B 定档线。** 定档看 [map §2.1](../01-chapters/03-map.md#21-判定口径)：边界能不能写成一条你能执行的验收。

> `≥ +10pp` 与 `≥0.90` 是两种门：01 的 X1 用相对增益；02 的 R1 另有绝对门槛。**不要跨份混用**（见 [02 canonical §1](../../02-engineering-playbook/04-appendices/06-canonical.md#1-三处已对账的口径)）。

## 3. 高频数（只列口径，不重复解释）

| 值 | 指什么 | 出现处（引用，不复制） |
|---|---|---|
| +54.6pp | K0→K1（原始点位→点位语义），单工厂、9 任务 | E-12；X1 |
| +19.8pp | K1→K2（点位语义→知识投影文本），单工厂、9 任务 | E-12；X2 |
| 90% | R7 的 merge precision 线；不是所有设置都过 | E-05；X6 |

> **历史数与撤回依据集中到 [§5 W 表](#5-撤回与历史w-表)**；正文不再复述具体值，也不再逐句写「已撤回」。

## 4. 深度分层（L1/L2/L0）

| 层 | 条 | 说明 |
|---|---|---|
| **L1** | 点位语义（K1）、动作闸、read-path | ≥200 字机制箱：机制链 + 条件 + 反例 + 决策 |
| **L2** | 知识投影文本、编译、证据、checker、记忆、OBDA、离线、推理、commit、确定性 | 一句 why（≤180 字） |
| **L0** | #12 非本体 | 只有范围注，不是机制 |

> 不再报「14/14 都有 why」；报 **3 L1 / 10 L2 / 1 L0**。

## 5. 撤回与历史（W 表）

> **用途**：把「哪些依据没了、没了之后怎么重启」集中到一处。正文只写 `W-xx`，不再逐句解释撤回。
>
> **`重启前先量` 是测量设计（`工程建议`），不是效应量**；阈值是本仓库的工程默认，不是从论文搬来的结论。
>
> **标注人力（`推测`）**：W-01 200 题 × 2 人独立标 + 裁决 ≈ 3–5 人日；W-02 四个等级各 100–200 ≈ 6–10 人日；W-03 100 条 blocked ≈ 1–2 人日；W-06 20–50 条 ≈ 0.5–1 人日。**先算人力再开跑**。

<a id="w-01"></a>
| 编号 | 原依据 | 今天状态 | 不能再用 | 重启前先量（最小自测） | 详见 |
|---|---|---|---|---|---|
| **W-01** | E-02 Ontology Catch（checker） | **已于 2026-11-14 Wave-2 由 E-38 补正进 B（原 E-02 仍停用）** | catch/FA、空结果重试基线、precision、净修复 | 见 E-38（双 SHACL 防空靶/`DASH.FailureResult` + 旁路语义抽检）；若需域内净修复率仍按 **200 题分层**补测 | [capabilities §3.5](../01-chapters/04-capabilities.md#checker) |
| **W-02** | E-03 OA-RAG（grounding/证据契约） | **已于 2026-11-14 Wave-2 由 E-37 补正进 B（原 E-03 仍停用）** | 检索率、引用率、等级校准、调用/token | 见 E-37（`VeriGraph` DAG+轨迹监督 / `GraphRail` 旁路）；非表格开放域仍先测跨领域span检索率 | [capabilities §3.4](../01-chapters/04-capabilities.md#judgment) |
| **W-03** | E-04 POLAR（动作前可逆性闸） | withdrawn | 改善格数、T1-only、false-veto、τ 效应 | **shadow 200–500 决策**；100 条 blocked 人工标 harm/授权；同轨迹配对；报 miss–false-block 前沿（**不设单点**）。误拦率量不出、或合法意图主导场景，就不上硬 veto。 | [capabilities §3.6](../01-chapters/04-capabilities.md#constraint) |
| **W-04** | E-13 能力梯度 | withdrawn | 收益随能力下降的六点拟合、斜率 | **先 1 档 × 1 域 × 5 runs 看方向**；要写「能力阈值」再扩到 3 档 × 2 域。CI 跨零 → 只写「未检出」。 | [boundaries §4.4](../01-chapters/05-boundaries.md#44-证据边界) |
| **W-05** | E-16 OntoAct（推理期条件验证） | withdrawn | 三值条件的效应、无效干预率 | **≥100 条**带前提条件的决策；先测三值覆盖率（⊤/⊥/?）；? 比例 >30% 先补状态/观测，不谈效应。 | [map §2.2b](../01-chapters/03-map.md#22b-gap待新源1-行) |
| **W-06** | Commit Boundary（commit gate 概念架构） | **已于 2026-11-14 Wave-2 由 E-39 补正进 B（原概念文档仍移出）** | promotion 七条、三段式契约的「已核」 | 进程外 OS/proxy（`KAIROS`）+ `oxigraph`/`altk-evolve` 收据和解，盯住并发 hold`<2` 与编码盲区 | [capabilities §3.9](../01-chapters/04-capabilities.md#open-gaps) |
| **W-08** | 换词检查（2026-11-09，26 源） | 统计源已重置 | 分子/分母、比例 | **抽 20 条当前 claim**，逐条问「换成任意结构化上下文是否仍成立」；报比例 + 判定人 + κ。 | [boundaries §4.4](../01-chapters/05-boundaries.md#44-证据边界) |

> W 表是**补偿方案**：每一条撤回都配一个「怎么用你自己的数据重新得到答案」。没有这一列，撤回就只剩免责。

## 6. 维护规则

1. 改一个判定：先改 [map §2.1](../01-chapters/03-map.md#21-判定口径) 的规则或 `topics/` 的证据，再改本页计数；**不要在 case 里改标签**。
2. 改一个阈值：先改本页，再改 [acceptance](../01-chapters/06-acceptance.md)；引用页只写「见 canonical」。
3. 新增一个数：必须带对象、条件、等级；缺一项不进本页。
4. 发现两页不一致：以本页为准；本页也不确定，标 `undetermined` 并在 §2 登记。
5. 本页不产生 E/L；所有数都来自已有页或 `topics/`。
