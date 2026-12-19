---
status: draft
updated: 2026-12-19
parent: ../README.md
---

# Canonical：02 的唯一阈值、计数与现役口径

> **阈值与判定口径只在这里定义；其他页引用数值时不另立口径。** 本页只做对账与索引，不新增判断。当前盘点：**A=3（R1/R10/R11）/ B=8（R2/R3/R4/R5/R6/R7/R8/R9）/ C=0 / gap=1（R12，另 R6 可逆性子支留 W-03）**（不含 R0）。

## 1. 两处已对账的口径

| # | 冲突 | 现役唯一口径 | 历史/废弃写法 | 涉及页 |
|---|---|---|---|---|
| 1 | false-veto 单点 5% vs 审批上限 15% | 误拦率**不设拍脑袋单点**，在给定漏放预算下报漏放–误拦前沿；**线上人工审批率防疲劳上限为 `≤ 15%`** | 旧写法 `false-veto ≤ 5%` 已废除 | [04-constraint](../02-recipes/04-constraint-r06-r08-r09.md)、[04-rollout](../03-operations/04-rollout.md)、[03-cost](../03-operations/03-cost.md) |
| 2 | R1 验收门槛 | **预注册二选一**：绝对 `primary-trap avoidance ≥ 0.90` **或** 相对 `K1−K0 ≥ +10pp`，开跑前写死不混用 | 孤立写法「别名覆盖率 < 80%」已移除 | [02-knowledge](../02-recipes/02-knowledge-r01-r03.md)、[06-acceptance](../01-chapters/06-acceptance.md)、[03-case](03-case.md) |

## 1.1 撤回与接替清单（全仓统一 W 表）

> **标注人力参考（`推测`）**：R5 200 题 × 2 人 + 裁决 ≈ 3–5 人日；R4 抽检 ≈ 2–4 人日；R6 100 条 blocked ≈ 1–2 人日；R9 20–50 条 ≈ 0.5–1 人日。

<a id="w-table"></a>
| 编号 | 原依据 | 现行状态 | 停用项 | 接替锚点或重启自测要求 | 对应 |
|---|---|---|---|---|---|
| **W-01** | E-02 Ontology Catch | **已由 E-38 接替进 B（原 E-02 仍停用）** | 旧三来源 catch/FA、空结果重试比、precision、净修复 | 双 SHACL 防空靶/`DASH.FailureResult` + 旁路语义抽检；域内净修复率仍按 **200 题分层**补测 | R5 |
| **W-02** | E-03 OA-RAG | **已由 E-37 接替进 B（原 E-03 仍停用）** | 旧四档自评接地、旧医学问答数字 | `VeriGraph` 类型化证据图 + `GraphRail` 旁路；非表格开放域先测 span 覆盖与 20 条双标 | R4 |
| **W-03** | E-04/E-13 POLAR | **主力已由 E-34/E-35/E-40 接替**；可逆性子支仍 withdrawn | 18 格、T1-only、能力梯度斜率 | 主路径走 Cedar + MFOTL + 步级预警；探索可逆性子支须 **shadow 200–500 决策 + 100 条 blocked 标注** | R6 |
| **W-04** | E-16 OntoAct | withdrawn（空白） | 三值条件模拟效应、无效干预率 | **≥100 条**带前提决策测三值覆盖率（⊤/⊥/?）；? 比例 >30% 先补状态 | 边界 |
| **W-05** | Grid Agents | 移出（空白） | 99.9%、citation recall、旧时延 | **20–50 个 held-out**；citation precision 按域预注册、strict-pass 漏报 0、solver 版本可追 | R12 |
| **W-06** | Commit Boundary | **已由 E-39 接替进 B（原概念文档仍移出）** | 旧概念文档作「已核」实证 | 进程外 `KAIROS` 延迟提交 + `oxigraph`/`altk-evolve` 收据和解，盯住并发 hold `< 2` 与编码盲区 | R9 |
| **W-07** | SFE-O | 移出 | 「表达≠执行」旧实证评级与成本出处 | 成本按首个试点实录工时；表达≠执行按 R0 检查 4（shape + 负控）自验 | R0 |
| **W-09** | E-15 CASEL（纯合成审批模拟，2610.36570） | **2026-11-28 撤回（成本与严苛通过率参照由 E-42 接替）** | 7.02% HSR、8.7% 审批率、-30% 审批对比 | 按模型层级实测护栏 token 账单与严苛全过率（E-42）；审批率红线保留工程建议 `≤ 15%` | R6 / 03-cost |

## 2. 阈值总表（按 recipe，唯一权威定义）

| Recipe | 主指标 | 停线 / 门槛 | 出处 | 量不出时 | 为什么是这个数 | 什么会推翻 |
|---|---|---|---|---|---|---|
| R0 | 4+1+1 项检查 `PASS/FLAG/UNKNOWN` | 任一 `UNKNOWN` 当 `PASS`；自动本体 Join `< 0.80` 或 `T1 < 0.50` | 工程建议（O-T01）+ E-45/E-46（E-46 `probation`） | 改人工清单 | 最低准入集；编码运行时 0/11 用向量代码检索与通用框架 | 有对照研究 |
| R1 | primary-trap avoidance | 绝对 ≥ 0.90 **或** 相对 ≥ +10pp（预注册二选一） | 工程建议 + E-12（O-T02；单工厂 9 任务，4/9 K1 已触顶，修订版 rubric，κ=0.696/7 trial，probation） | 先做 K0 回放 | 绝对目标 vs 相对增益，两者不等价 | 跨域基线 |
| R2 | 相对薄层避坑增量 / 字符数 / 工具调用率 | ≥ +5pp；≤ 60k 字符；≤ 2 人周/月；强模型不现停查掉准 | 工程建议 + E-12/E-36（O-T03） | 先量 K1 基线 | E-12 投影约 45k（`probation`）；防 E-36 停查反噬 | 多设备/长文档 |
| R3 | token/问、p95 | `p_h` 的 95% CI 下界 > `p_min = 2% + c/(0.929Q)`；偏移覆盖 ≥ 50% | E-14 / O-F01（O-T04） | 先 shadow 量 `p_h`（smoke 100–200，判门 1,600–2,000） | 成本模型；`c=10, Q=1000` → **3.08%** | 自己的 `c`/`Q`/`p_h` |
| R4 **B** | 任务分 × DAG GR / 旁路召回 | 双门限同步提升；禁直连 ReAct 在线重生成（`-3.0pp`） | E-37（`VeriGraph`+`GraphRail`） | 仅表格/多跳测过，开放域先双标 20 条 | 防伪高接地（GR 95% / 总分 37.78） | 非表格长文档跨领域失败 |
| R5 **B** | 结构空靶/`DASH.FailureResult` 漏报=0；旁路矛盾 F1 | 双 SHACL + `meta_shacl_valid` + `targeted_focus_nodes > 0` + 负控必捕；语义仅旁路 | E-38（双 SHACL+`NL2SHACL`+`HRKG-HD`+`2609.12002`） | 结构确定、语义需 `1+5` 采样；禁单模型裁判托底 | 裁判对强模型错案放水 `r=0.83–0.98`，5 裁判 MV 仍留 20.7%–44.9% FPR | 引擎修空靶默认行为或低成本语义突破 |
| R6 **B** | Cedar Default-Deny、MFOTL 因果逃逸率（0%）、审批率 | 宿主三元字段 + `approval_id` 防重放；1 行注入逃逸 0%；**人工审批率 ≤ 15%（防疲劳红线）**；`StepSafe`/`SafeMCP` 仅降噪预警 | E-34/E-35/E-40（工程建议 15% 防疲劳线；ROI 参照见 E-42，原 E-15 已撤回见 W-09） | 先 shadow 200–500 决策 + 100 条 blocked 标注 | 防审批疲劳成橡皮图章；神经守卫漏 10.9% 禁替硬闸 | 域内漏放–误拦前沿或 W-03 新源 |
| R7 **B** | CMR、merge precision、Acc@complete、E15 与辅模型 token | 别名净增益 **≥ +5pp**；merge precision ≥ 90%；压缩外锁契约；索引 ≤ ~200 行/25KB + 回溯整合 + 单写者；新底座相对 `M2` 无净增益或时延 `>3×` 回退 | 工程建议 + E-05/E-17/E-36/E-43/E-44（O-T08） | 先量 merge precision 与 `NoMem`/`M2` | FIRME 实证 `+7.8–12.1pp`；SubMem `M5` 慢 `11–26×` 且顺序规划输 `M7` | 域/数据源/任务体制变 |
| R8 **B（受限）** | 主/宾语泄漏率、词表拦截率 | 泄漏 0（含宾语侧）；异常 fail-closed；端到端代理验证 | E-20/E-21/E-23（`trustgraph` + `fluree/db`，O-T09） | 标「尽力可见/专用账本」绝不称写授权 | `trustgraph` 只删 subject 且 fail-open；`fluree/db` 绑专用账本缺代理压测 | 通用低耦合 fail-closed 端到端实测 |
| R9 **B（受限）** | 边界 ASR、并发挂起效用、摘要和解 | 进程外凭证隔离；**并发 `HELD < 2`**；`hold_ttl_ms` 超时中止；事务内 0 次 LLM | E-39（`KAIROS`/`Guarded Commits`/`oxigraph`/`altk-evolve`） | 禁同进程 `_authorize` 兜底 | AgentDyn 并发 `≥ 2` 实用率 `90%→62%` 且盲于混淆外传 | 高并发无损调度或防混淆外传实证 |
| R10 **A** | 负例检出、干净误报、三态、S/M 物理门槛 | 负例 100%；干净误报 ≤ 5%；`targeted_focus_nodes > 0`；`dash_failure_results = []`；三态不折叠；自动本体解析 `≥ 90%` / `Join ≥ 0.80` / `T1 ≥ 0.50` | E-20/E-38/E-46（`pySHACL`/`TopQuadrant`/`semantica`/`OntologyBench` `probation`，O-T11） | 三态报不出就停 | 双引擎空目标默过；未接地自动本体易负迁移（`-2.4pp`） | 引擎原生三态规范化或二信号复核 |
| R11 **A** | 结果一致、时延、跨库泛化 | 与手写 SQL 一致；须跑去公理消融；需 DL/事务写入 → 停；`T3` 修复按 Cross-Unit held-out（噪声带 `±4.4pp`）判门 | E-20/E-46（O-T12；Ossie `informative` 草案对齐） | 需 DL/事务就停 | OWL 2 QL 只读重写，非写闸；`T3` held-out `0/9` 显著 | 需 DL/事务即换方案 |
| R12 **gap** | citation precision、strict-pass | **按 W-05 本域重测；原门槛作废** | Grid 已移出 | 20–50 held-out + 签核记录 | 换域必须重测 | 新过门受监管实证 |

## 3. 计数总账（其他页引用这里）

| 项 | 值 | 权威出处 |
|---|---|---|
| recipe 总数 | 13（R0 准入 + R1–R12） | [02-recipes/README](../02-recipes/README.md) |
| 成熟度分布（不含 R0） | **A=3 / B=8 / C=0 / gap=1** | [01-overview](../01-chapters/01-overview.md) |
| 验收停线表 | **13 行 × 6 列** | [06-acceptance §6.1](../01-chapters/06-acceptance.md#51-验收与-stop按机制选尺) |
| 工程反模式 | **17 条（分 4 组）** | [05-boundaries](../01-chapters/05-boundaries.md) |
| 未闭合缺口 | **5 类** | [06-acceptance §6.2](../01-chapters/06-acceptance.md#52-还缺什么) |
| 开工前读者自检 | **5 组** | [06-acceptance §6.4](../01-chapters/06-acceptance.md#54-读者检查5-组) |
| 评审契约包 | **7 件（含物理分立双账本）** | [04-artifact-pack](04-artifact-pack.md) |

## 4. 高频数口径速查

| 值 | 精确含义与条件 | 出现处 |
|---|---|---|
| +54.6pp | K0→K1 primary-trap avoidance（单工厂，`probation`） | R1 / 01 |
| +19.8pp | K1→K2 投影增量（单工厂 9 任务，`probation`） | R2 / 01 |
| −38% | 编译平均 token 变化的混合值（−91% 与 +1.9% 混合，非上线依据） | R3 |
| 3.08% | `c=10, Q=1000` 时 `p_min = 2% + c/(0.929Q)` 的盈亏门槛 | R3 / 03-cost |
| ≤ 15% | 线上人工审批率防疲劳红线（工程建议） | R6 / 04-rollout / 06-acceptance |
| ≥ +5pp | R7 别名记忆净增益停线（对标 FIRME `+7.8–12.1pp` 实证区间） | R7 / 06-acceptance |

## 5. 维护规则

1. 改一个阈值或计数：先改本页，再同步所有引用页；其他页不另立口径。
2. 新增一个数：必须带对象、条件、等级与 `probation` 标注（若适用）；缺一项不进本页。
3. 本页不产生 E/L；所有证据数字必须可沿 [02-traceability](02-traceability.md) 追回上游 [conclusions](../../../10_topics/conclusions.md)。
