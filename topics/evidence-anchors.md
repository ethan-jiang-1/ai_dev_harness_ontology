---
status: draft
updated: 2026-11-14
scope: evidence-anchors
---

# 证据锚：E 行的承重数/条件与 digest 节

> **这是什么**：`conclusions.md` 的 E 行是摘要；交付物引 E 时，具体数字/条件常在 digest。本页给每条承重 E 一个「承重数/条件 + digest 节」锚，供交付物引用与读者核对。
>
> **不是什么**：不是新 E，不改 E 的判断；只是地址层。E 行仍是主句，本页只回答「这个数在哪一节、带什么条件」。
>
> 用法：交付物写「E-xx（[锚](./evidence-anchors.md)）」；不要复制本页的数，改数先改 E/ digest。
>
> **效果（EXP-004b）**：同一 20 条 claim，只引 E 行时 strict support 5/20（25%）；加本页锚后 11–13/20（55–65%），N 从 2 降到 0。剩下的 P 多是「处方/解释」，不是缺数——那些应标 `工程建议/推测`，不要挂 E。

## E-01

- **承重数/条件**：强检索 harness 下，被测量的摘要树/大纲/wiki/实体图在 FRAMES 上无准确率增益；PageIndex 大纲退化；ontology `not measured`；单基准、单类工件。
- **digest 节**：[CAI §4 结果](../src/papers/2610.41172-context-as-infrastructure/digest.md#4-结果数字与条件)
- **不能证明**：本体无增益；可外推到所有工件。
- **适用**：01 boundaries §4.2/§4.3；02 R1/R2 的边界。

## E-02（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：curated / data-derived / masked 三来源 catch/FA 各有偏向；空结果重试是关键基线；curated precision 仅略优于随机；judge 修坏多于修好。
- **digest 节**：[Ontology Catch §3.6 空结果基线](../meta/audits/2026-11-11-source-purge.md#src-2610-37809) · [§4 结果](../meta/audits/2026-11-11-source-purge.md#src-2610-37809)
- **不能证明**：部署 precision；false-veto；跨域；语义错。
- **适用**：02 R5；01 E4；03 checker。

## E-03（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：强制接地等级平均最优；Tests 1–2 +10–15pp；等级是模型自评；检索是主瓶颈；三个大本体、六个医学 QA、2 个 backbone。
- **digest 节**：[OA-RAG §4 结果](../meta/audits/2026-11-11-source-purge.md#src-2610-36335)
- **不能证明**：形式保证；等级校准；句级 span。
- **适用**：02 R4；01 E4；03 evidence。

## E-04（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：18 个模型-域组合仅 8 个改善；retail/强模型回退；T1-only ≈ blanket veto；false-veto 未测；τ=0.80 下 airline 只保留 36.6% 候选动作。
- **digest 节**：[POLAR §4 结果](../meta/audits/2026-11-11-source-purge.md#src-2610-08082)
- **不能证明**：结构判据有效；reward 低估；合法意图误拦。
- **适用**：01 E5；02 R6；03 action。

## E-05

- **承重数/条件**：alias CMR +7.8–12.1pp（4 settings）；reattachment recall +22.5–29.0pp；human-audit CMR +9.0–16.5pp；token −40.3%；专有数据、3 periods。
- **digest 节**：[FIRME §4 结果](../src/papers/2610.40482-firme/digest.md#4-结果数字与条件)
- **不能证明**：长期污染；跨运行；通用域；registry 净效应。
- **适用**：01 E6；02 R7；03 memory。

## E-08

- **承重数/条件**：证据充分时 −91% token；不充分时 +1.9%；平均 −38%；准确率 neutral；只测 navigation tree；FRAMES 规模。
- **digest 节**：[CAI §4 结果](../src/papers/2610.41172-context-as-infrastructure/digest.md#4-结果数字与条件)
- **不能证明**：准确率提升；无条件省 token；本体形态。
- **适用**：02 R3；01 E3；03 context 的编译。

## E-12

- **承重数/条件**：K1 +54.6pp；K2 +19.8pp；0.777/0.717/0.638/0.597；GLM JSON 0.900 > 文本 0.891；Qwen 工具 0.407 < 文档 0.538；单工厂、9 任务、45k 字符、答案写在文本里。
- **digest 节**：[N&D §4 结果](../src/papers/2610.11768-narrow-and-deep/digest.md#4-结果数字与条件)
- **不能证明**：跨域；多设备；顺序迁移；本体归属性。
- **适用**：01 E1/E2；02 R1/R2；03 context。

## E-13（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：斜率 −0.76/−0.67/−0.31；R² 0.92/0.98/0.65；六点描述性拟合，不是预测曲线。
- **digest 节**：[POLAR §4 结果](../meta/audits/2026-11-11-source-purge.md#src-2610-08082)
- **不能证明**：零交叉阈值；预测曲线；因果。
- **适用**：01 E5 的边界；03 action。

## E-18

- **承重数/条件**：54% 方差来自重复同一配置的 run-to-run；配置当系统变量；信息 > 模型/预算。
- **digest 节**：[Agents are Systems §4.1 方差](../src/papers/2610.01618-agents-are-systems/digest.md#41-方差)
- **不能证明**：本体增益；跨域常数；排除 memory/multi-agent。
- **适用**：03 measurement；M1 的噪声地板。

## E-20

- **承重数/条件**：engine 至少四种语义；trustgraph fail-open、只删 subject；semantica 派生 SHACL + pyshacl；ontop OWL 2 QL 重写；open-ontologies 0/2/3 且 exit code 折叠；pySHACL 实现 W3C Core/SHACL-SHACL 执行与 6-tuple 违反报告（目标空 `targeted=0` 仍默认 `conforms=True`）；31 条单测。
- **digest 节**：[execution-forms §代码级核对](../topics/execution-forms.md#代码级核对2026-11-09) · [trustgraph §3–§6](../src/open-source/trustgraph-ai-trustgraph/digest.md) · [pySHACL §3–§6](../src/open-source/rdflib-pyshacl/digest.md)
- **不能证明**：效应量；形态改变行为；所有实现。
- **适用**：01 E7/E8；02 R8/R10/R11；03 execution-forms。

## E-21

- **承重数/条件**：`sparql-llm` 代码核实把端点 VoID 编为前缀与谓词字典前置拦幻觉查询（`expasy.org/chat` 服务底座，延迟 `未测`）；GGC（`probation`）单骨干选择性纠错 `90.23→98.33`，执行多返工仅 `+0.43pp`。
- **digest 节**：[sparql-llm §3–§6](../src/open-source/sib-swiss-sparql-llm/digest.md) · [GGC §4 结果](../src/papers/2607.28082-ggc/digest.md)
- **不能证明**：跨路线总分排名；语义方向写反检查；无 VoID 私有图谱可复用。
- **适用**：03/querying；02 R8；03 read-path。

## E-33

- **承重数/条件**：AgentDebugX `AgentTrajectory` + 19 类失效枚举：Who&When（184 题 `qwen3.5-9b` with ground truth）严格 A+S `21.7%→28.8%`（WIN 在 `>40` 事件，Token `1.6×`）；`qwen3.6-27b` 降为 `+1.6pp`；`gemini-3.5-flash` 单遍最强；GAIA 73 失败单次定向重跑 `13/73`（CRITIC `4/73`、Reflexion `6/73`）。
- **digest 节**：[AgentDebugX 论文 §4 结果](../src/papers/2607.18754-agentdebugx/digest.md) · [AgentDebugX 代码 §3–§5](../src/open-source/agentdebugx-agentdebugx/digest.md)
- **不能证明**：无 ground truth 生产归因准确率；全自动无审批修复安全；Error Hub 跨组织复用净增益。
- **适用**：01/03 失败归因手册；06 failure-attribution。

## E-34

- **承重数/条件**：`MonPoly`/`VeriMon`（8–14 MB RSS，`0.43–0.80M events/s`）捕获 AgentDojo `70.1%` / STAC `71.8%` 攻击（`52.4%` 提前报警）；银行业无审批日志误报 `79.2%` → 参数细化 `24.0%`；1 行来源投毒绕过 `94–99%` → `call ∧ answer` 绑定逃逸归零；R-Judge 语义伪装仅 `23.6%`。`cedar-for-agents` 源码实现 MCP→Cedar Schema + Default-Deny（`cargo test` 离线未跑）。
- **digest 节**：[Formal RV §4 结果](../src/papers/2610.09793-formal-rv-agents/digest.md) · [cedar-for-agents §3–§6](../src/open-source/cedar-policy-cedar-for-agents/digest.md)
- **不能证明**：在线多轮博弈适应；覆盖社会工程学内容语义载荷；Cedar 超大规模 Schema SMT 延迟。
- **适用**：01-constraint action-gate；02 R6/R8；03 action-gate。

## E-35

- **承重数/条件**：4 域 `2,304` 三元组×5 开源模型：纯聊拒绝问题在工具模式下条件分歧 `9.8%–51.9%`（压力 `65.7%`）；`4/5` 模型残差拒绝方向 `r̂` 受抑（`t=4.0–9.7`）；System Prompt 仍留 `23–39%`；线性 steering 停掉有害前先摧毁 `82%–90%` 良性工具调用。
- **digest 节**：[Refusal Transfer §4 结果](../src/papers/2610.28982-refusal-transfer/digest.md) · [cedar-for-agents §3–§6](../src/open-source/cedar-policy-cedar-for-agents/digest.md)
- **不能证明**：闭源前沿模型精确分歧百分数；在多种外部网关里某一家策略语言最优。
- **适用**：01-constraint 存在论证；01/02/03 外部动作门控。

## E-36

- **承重数/条件**：`cognee` `ONTOLOGY_MODE=strict` 源码仅核 `class OR individual`，不核边/domain/range/cardinality，也不拦 chunk 进向量库（`未测`吞吐）；`Same Context`（1,514 题 `probation`）语义层使强调查者停查工具准确率 `68%→31%`（费 `1.86×`）、提前放弃者 `+4.6pp`（费 `1.14×`）；S+C 压缩隔离使 `>100` 步长跑 `9pp→6pp`（调用 `4.1×→3.0×`、掉接地 `-6pp→<1pp`）；`IndusSpec-KG`（EMNLP 2026 Main，`probation`，3 工业规范 1,548 题）单加章节本体 `+Ontology` 反跌（`0.447→0.421`），配对 `scope_path + case/logic_group` 规则单元才升整体 F1 `0.461→0.557`（vs Document-to-Graph RAG `0.283`、表问答 `0.287→0.632` 即 `+120.2%`）。
- **digest 节**：[cognee §3–§6](../src/open-source/topoteretes-cognee/digest.md) · [Same Context §4 结果](../src/papers/2610.20959-same-context-data-agents/digest.md) · [FIRME §4 结果](../src/papers/2610.40482-firme/digest.md) · [IndusSpec-KG 卡 §1](../src/web/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md)
- **不能证明**：全套 `cognee` Neo4j/LanceDB 生产延迟；语义层工具化检索后的全模型交互收益；自定义规则图等同 W3C OWL/SHACL 算术判定。
- **适用**：03 projection；04 memory；01 boundaries。

## E-37

- **承重数/条件**：`VeriGraph-8B`（`admitted`）4 个数据表格分析基准 Overall `73.68 / GR 87.61%` vs GPT-5.4 `72.01 / 78.52`、Claude-4.5-Opus `73.22 / 73.57`、Qwen3-8B `62.35 / 59.52`、Qwen3-32B `70.98 / 71.95`；消融 `w/o Traj SFT` 整体 `37.78`（TableBench `6.22`）但 `GR 95.01%`；`outcome-only RL` `65.35 / GR 76.46`；DAB-Step Format/Content `3.31/3.56`，训练耗时 ~`1.3×` outcome-only。`GraphRail`（`probation`）中 Search-R1 EM 正确子集仍含 `19.6%`（Hotpot）/ `55.1%`（2Wiki）/ `43.7%`（MuSiQue）无据或冲突错误；`0.5B` 分类器 + 6 状态表召回 `85.4%–97.2%`、`F_6` 超越 `GPT-4.1-mini` `15–35pp`（5-seed SD `±0.4–0.8`，均开销 `1,503` tok / `1.18–1.28s`），但接入在线 ReAct 重生成致准确度降 `3.0pp`（`42.0→39.0` / `42.8→39.8`）。
- **digest 节**：[VeriGraph §4–§5](../src/papers/2606.16603-verigraph/digest.md) · [GraphRail §4–§5](../src/papers/2611.06662-graphrail/digest.md)
- **不能证明**：开放域代码/多模态任务上运行期证据图零退化；在线即时阻断自动提升端到端问答得分。
- **适用**：02 evidence；06 trace；交付物 `#4`/`R4`（从 gap 升为 `B 可试点`）。

## E-38

- **承重数/条件**：双开源 SHACL 引擎对照：`rdflib-pyshacl`（`df57bd4`，`admitted`）与 `TopQuadrant/shacl`（`6687b48`，`admitted`，Jena ARQ）在 `focusNodes.isEmpty()` 时均跳过约束；`TopQuadrant/shacl` 在 `produceFailuresMode` 生成 `DASH.FailureResult` 不进 `updateConforms()` 扫描（`ValidationEngine.java:430-445, 546-560`），存在失败仍返 `sh:conforms=true`（test 均未跑）。生成验收层面：`NL2SHACL-Bench`（ISWC 2026，`probation`，6 域 234 条 × 4 前沿 LLM）语法/元规范达 `86.8%–100%`，但仍普遍幻觉 `sh:condition/sh:if/sh:then`、吞掉逆路径/逻辑或并写偏 `sh:targetClass`。语义校验层面：`HRKG-HD`（ACL 2026 Findings，`probation`）LHD 均长 `644` tok / `LDS 29.39` / 长依赖密度 `0.60`，句级 `72.4 F1 / 74.3 ACC`、篇章 `66.1 / 68.0`、高长依赖桶 `77.5 / 79.4`（vs GCA `67.2 / 69.4`），去 RGAT 跌至 `48.2`，单样本 `1+5` 深模型采样算力高；叠加 `Trust LLM Judges (2609.12002)`（`probation`）证实 LLM 绝对打分对强模型错案呈能力依赖放水（`r=0.83–0.98`，GPT-5 自宽容 `82%–100%`，5 异构裁判多数投票仍留 `20.7%–44.9%` FPR）及 12 周难度漂移。
- **digest 节**：[pySHACL §3–§5](../src/open-source/rdflib-pyshacl/digest.md) · [TopQuadrant/shacl §3–§6](../src/open-source/topquadrant-shacl/digest.md) · [NL2SHACL-Bench §4](../src/papers/2608.07530-nl2shacl-bench/digest.md) · [HRKG-HD 卡](../src/web/acl-2026-hrkg-hd/acl-2026-hrkg-hd.card.md) · [Trust LLM Judges §4](../src/papers/2609.12002-trust-llm-judges/digest.md)
- **不能证明**：低延迟在线全量语义判定可无脑替代人工；静态读码等同通过全部测试套件。
- **适用**：02 checker；交付物 `#5`/`R5`（从 gap 升为 `B 可试点`）。

## E-39

- **承重数/条件**：`KAIROS`（`admitted`，开源 `UzL-ITS/Kairos`）OS/HTTP 边界延迟提交使 AgentDojo GPT-4.1 `ASR` `47.0%→2.7%`（Banking/Workspace `0%`，`Ub 85.1%` / `U 69.5%` / `NRP 82.8` vs Progent `69.2`、CaMeL `37.9`）；禁用 hold 使 `Ub` 跌至 `42.7%`；AgentDyn GPT-4o `37.8%→1.7%`（**`1` hold `90%` → `>=2` holds `62%`**）；AutoDojo `52.4%→8.8%`；`83%` 良性/`72%` 攻击走确定性快路径（FS `9.62ms`/轮、HTTP `1.15ms`/req，token 开销 `+17.7%` 良性/`+33.6%` 攻击），明确不防编码混淆外传。`Guarded Commits`（`probation`）在 `999/999` 治理 DAG 与 `252,386/252,386` 含构件轨迹复算一致（`W-Tran` 门禁总体分歧 `10.6%`、条件 `42%–63%`，原生凭证明细 `0%`）。开源 `oxigraph`（`78734be`）提供单 writer ACID 事务、`altk-evolve`（`2c28547`，`probation`）提供 `PreparedWrites` SHA-256 摘要与 `reconcile_decisions` 和解。
- **digest 节**：[KAIROS §4–§5](../src/papers/2610.18457-kairos/digest.md) · [Guarded Commits §4–§5](../src/papers/2610.00037-guarded-commits/digest.md) · [Oxigraph §3–§6](../src/open-source/oxigraph-oxigraph/digest.md) · [altk-evolve §3–§6](../src/open-source/agenttoolkit-altk-evolve/digest.md)
- **不能证明**：抵抗任意加密/语义变形后的外传载荷；真实企业生产多并发写延迟分布。
- **适用**：01 commit-gate；04 memory 落盘一致性；交付物 `#13`/`R9`（从 `C` 升为 `B 可试点`）。

## E-40

- **承重数/条件**：① `StepSafe`（`admitted`，开源 `StepSafe-4B/8B`）5 安全基准：`4B` `Acc 76.5 / mF1 76.5 / ASR 27.6 / Util 80.0 / J 53.0`，`8B` `77.2 / 77.2 / 21.7 / 74.8 / 54.4`（vs `StepGuard-4B 46.2`、`Qwen3-8B 35.9`、`Claude Sonnet 5 64.0`、`GPT-5.6 Sol 66.6`）；在 `1,260` 条不安全轨迹中精准在危害步 `h` 介入率 `29.3%`（vs SafePred `22.1%`），**`10.9%` 危害轨迹完全漏检**；评估基于离线前缀截断（`thinking ≤2048`）。② `SafeMCP`（ACL 2026 Main，`admitted`，`execution_form: none`）以三阶段训练的 `Qwen3-8B` 学习型世界模型在 MCP `tools/list` 层动态裁剪暴露工具，在 ToolEmu 模拟中将 GPT-4o 安全分由 `0.42→0.99`、总 API 费由 `\$2.42→\$1.50`（`-38.0%`，护栏开销 `<1.5%`）、AgentHarm Benign Over-Block `0.01`，但非符号契约且仅测模拟工具，Claude-3.5 效用从 `0.54` 降至 `0.42`（`-12pp`）。与 E-34（MFOTL `52.4%` 提前报警、R-Judge `23.6%`）及 E-35（`9.8–65.7%` 越权）互补。
- **digest 节**：[StepSafe §4–§5](../src/papers/2610.20960-stepsafe/digest.md) · [SafeMCP §4–§5](../src/papers/2606.01991-safemcp/digest.md) · [Formal RV §4](../src/papers/2610.09793-formal-rv-agents/digest.md) · [Refusal Transfer §4](../src/papers/2610.28982-refusal-transfer/digest.md)
- **不能证明**：神经步级预警或学习型动态工具裁剪可替代外部强类型确定性动作闸门；在线串联 Cedar/MFOTL 的联合端到端延迟。
- **适用**：01 action-gate；交付物 `#8`/`R6` 协同补强。

## E-41

- **承重数/条件**：`oxigraph`（`78734be`，`admitted`）`Store::snapshot()` (`store.rs:349-361`) 提供无锁一致性读快照 + `start_transaction()→commit()` (`406-410, 1318`) 单 writer 序列化；`SLB`（E-07/E-09，`admitted`）`85%` traces 含推理复述、`163/1,791` 程序继承轨迹答案（错答 `0/19` 救回）；`altk-evolve`（`probation`）`reconcile_decisions` 拦 `entity_type` 改写/伪造来源及 `legal_hold` 覆写；`Controlled Variation Space`（`probation`）给 `s_i^- → B_i → G_i → s_i^+` Deterministic Envelope 与 `R_i^(r)` 概念模型（`0` 实验 runs）。
- **digest 节**：[Oxigraph §3–§6](../src/open-source/oxigraph-oxigraph/digest.md) · [SLB §4](../src/papers/2611.02395-solver-like-behavior/digest.md) · [altk-evolve §3–§6](../src/open-source/agenttoolkit-altk-evolve/digest.md) · [Controlled Variation Space §4–§5](../src/papers/2610.06255-controlled-variation-space/digest.md)
- **不能证明**：跨 `N` 次端到端重放的模型输出一致率或确定性闸门线上吞吐开销曲线（保持 `C 只能设计`）。
- **适用**：04 determinism；交付物 `#14`。

## 维护

1. 新增一条承重 E：先有 digest 节，再加本页；没有节就写 `gap`。
2. 改数：先改 digest/E，再改本页；本页不产生数。
3. 交付物引 E 时，优先「E-xx + 本页锚」，不要只写 E-xx；EXP-004 显示只写 E 行时 strict support 只有 5/20。
