---
status: draft
updated: 2026-12-19
parent: ../README.md
---

# Canonical：01 的计数、阈值与现役口径

> **阈值与判定口径只在这里定义；其他页引用数值时不另立口径。** 本页只做对账与索引，不新增判断。

## 1. 计数

| 项 | 值 | 说明 |
|---|---|---|
| 能力行 | 14 | 13 行有 admitted 源或设计锚 + 1 行 gap（#11 推理期；#6 可逆性支仍注 W-03）；[map §2.2](../01-chapters/03-map.md#22-一张表) / [§2.2b](../01-chapters/03-map.md#22b-gap待新源1-行) |
| A 可先落地 | 3 | #1 点位语义（K1）、#9 OBDA、#10 离线/CI SHACL |
| B 可试点 | 8 | #2 投影、#3 编译、#4 证据契约（`VeriGraph`/`GraphRail`）、#5 checker（双 SHACL+旁路语义）、#6 外部动作闸（Cedar/MFOTL+`StepSafe`/`SafeMCP`）、#7 记忆、#8 读路径、#13 进程外延迟提交闸（`KAIROS`） |
| C 只能设计 | 1 | #14 确定性（E-41 组件就位，缺多轮重放实验） |
| 非本体（参照） | 1 | #12 编码代理护栏成本–严苛通过率参照（E-42：MartinFowler + Stripe Evals） |
| gap / 待新源 | 1 | #11 推理期条件验证（原锚 E-16 withdrawn，记 W-04；另 #6 可逆性支留 W-03） |
| 期待 | 9 | X1–X9（[acceptance §6.2](../01-chapters/06-acceptance.md#62-验收规格写-gono-go-前必须量出的九条数据x1x9)） |
| 知识条件 | 5 | K0–K4；01 主路径 K0–K2；**论文代号，非标准**；见 [K 页](03-k-ladder.md) |
| 13 个非 gap 行的证据等级 | 已核 9 / 代码 4 | 不含 1 个 withdrawn→gap 行（#14 含 `oxigraph`/`SLB` 已核组件 + 端到端推测；#12 为工程实测） |
| 跨派结论 basis | 36 活跃（全表 46 条含 10 条撤回） | E-01–E-25、E-27、E-33–E-46；01 主路径只引活跃 E |
| 反向条目（D 档） | **4** | [boundaries §5.3](../01-chapters/05-boundaries.md#43-反向在已测条件下不要做) |
| 不能当前提 | **6** | [boundaries §5.2](../01-chapters/05-boundaries.md#42-还不能当工作前提) |
| 证据边界声明 | **3** | [boundaries §5.4](../01-chapters/05-boundaries.md#44-证据边界) |
| 能力组 | 6（合并为 1 页） | [capabilities](../01-chapters/04-capabilities.md) |
| 数据表底稿 | 8 | [01 §数据表](../03-data/) |
| 决策记录 | 6 + 1 对照 | [decision-record](../01-chapters/07-decision-record.md) |

> **A/B/C 的计数只数有 admitted 源或设计锚的 12 行；#12 是非本体参照，不进分母；#11 是 withdrawn→gap（#6 可逆性子支另注 W-03），不进 A/B/C。**

## 2. 阈值（X1–X9）

> **K 代号见 [K 页](03-k-ladder.md)**：K0–K4 是论文实验条件，不是行业标准。本表只写门槛。

| # | 期待 | 现役门槛 | 出处 | 没过怎么办 |
|---|---|---|---|---|
| X1 | 点位语义 vs 原始点位 | 绝对 ≥ 0.90 **或** 相对 ≥ +10pp（预注册二选一，与 02 R1 同一规则） | E-12（`probation`）；E-46（`OntologyBench` `probation` 印证物理接地门槛）；本域工程门 | 停在点位语义，不做投影 |
| X2 | 知识投影文本 vs 点位语义 | ≥ +5pp；≤ 60k 字符；强模型不现停查掉准 | E-12 / E-36（`probation`） | 停在点位语义 |
| X3 | 编译 | `p_h` 的 95% CI 下界 > `p_min = 2% + c/(0.929Q)`；p95 不超预算 | E-08/E-14 | 不编译；先 shadow 量 `p_h`（smoke 100–200，判门 1,600–2,000） |
| X4 | checker | 结构：双 SHACL + `targeted > 0` + `DASH.FailureResult` 双检（假阴 0）；长依赖语义离线旁路审计 | E-38（`pySHACL`+`TopQuadrant`+`NL2SHACL`/`HRKG-HD`/`2609.12002` `probation`） | 禁单模型裁判托底；停在结构 + 旁路抽检 |
| X5 | 动作闸 | Cedar Default-Deny + MFOTL 因果绑定 + `approval_id` 防重放 + 审批率 ≤ 15% + `StepSafe`/`SafeMCP` 仅降噪预警（可逆性支留 W-03；原 E-15 已撤回见 W-09） | E-34/E-35/E-40（成本–严苛通过率见 E-42） | 缺审批字段/未绑返值禁硬阻；预警禁替硬闸 |
| X6 | 记忆 | CMR 或 `Acc@complete` 达标（R7 别名净增益 ≥ +5pp）；merge precision ≥ 90%（工程建议）；索引预算 ≤ ~200 行/25KB + 回溯整合；跨体制必报写/读/管理辅模型 token 与 `E15` | E-05/E-17/E-36/E-43/E-44 | 回滚别名表，退回精确主标识或 `M2` 廉价基线 |
| X7 | 读路径 | object 方向 0 泄漏；异常 fail-closed；端到端代理回路验证 | E-20/E-23（`trustgraph` + `fluree/db`） | 仅作尽力可见或专用账本内控；不当写授权 |
| X8 | 写路径 | 进程外 OS/proxy 边界（`KAIROS`）+ SHA-256 收据 + 和解校验；并发 hold `< 2` 告警 | E-39（`Guarded Commits`/`altk-evolve` `probation`） | 并发 hold `≥ 2` 实用率降 `62%` 或属编码外传风险 → 只读影子 |
| X9 | 确定性 | 组件可锁定（`Store::snapshot()` + 和解 + SLB 基线），缺跨 `N` 次重放通过率曲线 | E-41 | 标 C；先测多轮基线再承诺 |

### 2.1 补充：#10 离线/CI SHACL（不在 X1–X9 里）

| 项 | 值 | 出处 | 量不出时 |
|---|---|---|---|
| 负例检出 | 100% | E-20/E-38；[记录 3](../01-chapters/07-decision-record.md) | 不宣称三态通过 |
| 干净样本误报 | ≤ 5% | 同上 | 标 `untested` |
| 三态与防空靶 | `PASS / FLAG / UNDETERMINED`；读结构化报告 + `targeted > 0` + 扫描 `DASH.FailureResult`，不裸读 boolean/exit code | E-20/E-38：`pySHACL` 与 `TopQuadrant/shacl` 空目标默过且失败节点不翻总布尔值 | 只能报「未检查完」 |
| 样本量 | **未定（gap）** | — | 先用现有负例集，记下条数 |

> X1 与 02 R1 使用同一**预注册二选一**门槛（绝对 ≥ 0.90 或相对 +10pp，开跑前锁死）；01 的 X1 是程序级期待，02 的 R1 是配方级放行门，但读数必须同源，不得一页用相对、另一页换绝对。3 任务 × 5 轮只作冒烟，正式样本量按本域方差另算。

## 3. 高频数（只列口径，不重复解释）

| 值 | 指什么 | 出现处 |
|---|---|---|
| +54.6pp | K0→K1（原始点位→点位语义），单工厂、9 任务（`probation`） | E-12；X1 |
| +19.8pp | K1→K2（点位语义→知识投影文本），单工厂、9 任务（`probation`） | E-12；X2 |
| 90% | R7 的 merge precision 工程通过线；不是所有设置都过 | E-05；X6 |

<a id="5-撤回与历史w-表"></a>
## 4. 撤回与接替清单（全仓统一 W 表，与 02 / 03 完全对齐）

> **用途**：把「哪些依据没了、没了之后怎么重启」集中到一处，全仓 `01 / 02 / 03` 共用同一套 `W-01..W-08` 编号映射。
>
> **标注人力参考（`推测`）**：W-01 200 题 × 2 人 + 裁决 ≈ 3–5 人日；W-02 抽检 ≈ 2–4 人日；W-03 100 条 blocked ≈ 1–2 人日；W-06 20–50 条 ≈ 0.5–1 人日。

<a id="w-01"></a>
| 编号 | 原依据 | 今天状态 | 不能再用 | 重启前先量（最小自测） | 详见 |
|---|---|---|---|---|---|
| **W-01** | E-02 Ontology Catch（checker） | **已由 E-38 接替进 B（原 E-02 仍停用）** | catch/FA、空结果重试基线、precision、净修复 | 见 E-38（双 SHACL 防空靶/`DASH.FailureResult` + 旁路语义抽检）；域内净修复率按 **200 题分层**补测 | [capabilities §4.5](../01-chapters/04-capabilities.md#checker) |
| **W-02** | E-03 OA-RAG（grounding/证据契约） | **已由 E-37 接替进 B（原 E-03 仍停用）** | 检索率、引用率、等级校准、调用/token | 见 E-37（`VeriGraph` DAG + 轨迹监督 / `GraphRail` 旁路）；开放域先双标 20 条 | [capabilities §4.4](../01-chapters/04-capabilities.md#judgment) |
| **W-03** | E-04 / E-13 POLAR（动作可逆性闸与能力梯度） | **主力已由 E-34/E-35/E-40 接替**；可逆性子支与能力梯度斜率仍 withdrawn | 18 格、T1-only、能力梯度六点斜率、τ/φ/γ_m 效应 | **shadow 200–500 决策** + 100 条 blocked 标 harm/授权，报 miss–false-block 前沿 | [capabilities §4.6](../01-chapters/04-capabilities.md#constraint) |
| **W-04** | E-16 OntoAct（推理期条件验证） | withdrawn（空白） | 三值条件模拟效应、无效干预率 | **≥100 条**带前提决策测三值覆盖率（⊤/⊥/?）；? 比例 > 30% 先补状态 | [map §2.2b](../01-chapters/03-map.md#22b-gap待新源1-行) |
| **W-05** | Grid Agents（受监管电网基准） | 移出（对应 02 R12 gap） | 99.9%、citation recall、旧时延 | 20–50 个 held-out 测引用精度、严格重放零漏报与人工签核耗时 | [02 R12](../../02-engineering-playbook/02-recipes/07-regulated-r12.md) |
| **W-06** | Commit Boundary（commit gate 概念架构） | **已由 E-39 接替进 B（原概念文档仍移出）** | promotion 七条、三段式契约的「已核」 | 进程外 OS/proxy（`KAIROS`）+ `oxigraph`/`altk-evolve` 收据和解，盯并发 hold `< 2` 与编码盲区 | [capabilities §4.9](../01-chapters/04-capabilities.md#open-gaps) |
| **W-07** | SFE-O（02 R0 成本旧锚） | 移出（见 02 canonical） | 「表达≠执行」旧实证评级 | 成本按首个试点实录工时；表达≠执行按 R0 检查 4 自验 | [02 canonical](../../02-engineering-playbook/04-appendices/06-canonical.md#w-table) |
| **W-08** | 换词检查（2026-11-09，26 源） | 统计源已重置 | 旧分子/分母、比例 | 抽 20 条当前 claim 核查是否依赖本体语义；报比例 + 判定人 + κ | [boundaries §5.4](../01-chapters/05-boundaries.md#44-证据边界) |
| **W-09** | E-15 CASEL（纯合成审批模拟，2610.36570） | **2026-11-28 撤回（非本体参照已由 E-42 工程实测接替）** | 7.02% HSR、8.7% 审批率、-30% 审批对比 | 真实环境按模型层级实测护栏 token 账单、严苛全过率与人工审批率（见 E-42） | [map §3.2](../01-chapters/03-map.md#22-一张表) |

## 5. 维护规则

1. 改一个判定：先改 [map §3.1](../01-chapters/03-map.md#21-判定口径) 的规则或 `10_topics/` 的证据，再改本页计数。
2. 改一个阈值：先改本页，再改 [acceptance](../01-chapters/06-acceptance.md)；引用页只写「见 canonical」。
3. 新增一个数：必须带对象、条件、等级与 `probation` 标注（若适用）；缺一项不进本页。
4. 本页不产生 E/L；所有数都来自已有页或 `10_topics/`。
