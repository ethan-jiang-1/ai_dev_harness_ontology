---
status: draft
updated: 2026-12-19
rq: [RQ1, RQ2, RQ5]
---

# 执行形态：本体以什么方式被机器使用

> 第四根横切轴。派轴问「凭什么起作用」，时刻轴问「在哪一格」，形态轴问「机器拿它做了什么」。三根轴不能互相替代。

## 为什么要这根轴

中心问题的后半句是「以什么形式被执行」，但六派回答的是机制类型，`seams` 回答的是介入时刻。两者都装不下一个更基本的事实：同一份本体，可以只被塞进 prompt，也可以被编译成 SHACL 再求值；前者是「上下文」，后者是「执行」。**不区分形态，就会把「本体没被测量」和「本体被执行后无效」混成一句话。**

这根轴也是论文与开源项目的接点：论文常停在「提出机制」，代码能回答「机器到底跑没跑」。开源卡的 `execution_form` 是第一次把这个区分落到字段上；本页把它扩展到全部来源。

**一个换词检查（2026-11-09 历史快照，purge 前 26 来源，不是元分析）**：当时 26 个里 15 个的结论把「本体」换成「任意结构化上下文」仍然成立（`推测`，分类判断）；只有 3 个（MIOE、Ontology Catch、OA-RAG）的结论依赖 OWL/DL 语义。**这三篇已于 2026-11-11 移出**（[审计](../meta/records/audits/2026-11-11-source-purge.md)），此配比只作历史观察，现行配比按下表 18 来源重算。形态轴就是把「结构化上下文 + harness 位置」与「本体形态」说清楚。

## 五档

| 值 | 机器拿它做了什么 | 判据 |
|---|---|---|
| `engine` | 推理器/引擎直接求值：DL reasoner、SHACL、查询重写 | 有求解/求值调用；输出随本体变化 |
| `compiled` | 本体先被编译成约束/规则/状态结构，再由代码执行 | 有「本体 → 约束/规则」的转换步骤；转换物被求值 |
| `context` | 作为文本/结构化上下文注入，模型自行使用 | 进入 prompt/上下文；没有外部求值 |
| `label` | 只当标签表/schema/分类，不参与判定 | 本体只提供类型名/关系名 |
| `none` | 没有执行，或本体不是被测变量 | 概念/生成/评测/边界证据 |
| `unknown` | 读了但定不了级 | 只在证据不足时用，digest 要写为什么 |

**注意**：`compiled` 与 `engine` 的区别是「有没有一个显式的编译步骤」；`context` 不是「弱执行」，是「不执行，只供给」。不要把 `context` 当成 `engine` 的低配版——它们回答的是不同问题。

`engine` 是统称：代码核对发现它至少覆盖 OWL 2 QL 查询重写（ontop）、应用层 SHACL-AF 策略后过滤（trustgraph）、Rust 内核级 per-flake Deny-Overrides + W3C SHACL（`fluree/db`，`BUSL-1.1`）、SHACL 校验（semantica / pySHACL / TopQuadrant-shacl）与无推理 RDF 事务存储（oxigraph）等不同语义（原 `open-ontologies` 已于 2026-11-28 移出作历史参考）。计数时不要把它们合成一个「强执行」。

## 49 个来源的判定（2026-12-19 对账：32 论文 + 17 开源）

计数：`engine` 9（2 论文 + 7 开源） / `compiled` 16（11 论文 + 5 开源） / `context` 6（5 论文 + 1 开源） / `label` 1 / `none` 17（13 论文 + 4 开源）。与 [state](../meta/status/state.md) 一致。注：非 arXiv 顶会与一线工程实证卡（`00_src/conferences/` 与 `00_src/engineering/`：`IndusSpec-KG`、`HRKG-HD`、`MartinFowler`、`Anthropic`、`Stripe Evals` 等）与规范卡（`apache-ossie` 等）属材料卡 lane，未单列在本 49 篇 `execution_form` 字段内；2026-11-11 与 2026-11-28 移出源的形态判定随源撤回，见 [2026-11-11 清除审计](../meta/records/audits/2026-11-11-source-purge.md) 与 [2026-11-28 质量审计](../meta/records/audits/2026-11-28-source-quality-audit.md)，不再列。

| 来源 | 形态 | 依据（digest） | 备注 |
|---|---|---|---|
| trustgraph | `engine` | `policy/policy_filter.py` 自研 SHACL-AF 求值 | 应用层读路径后过滤；轴外位置 `read-path` |
| fluree/db | `engine` | Rust `fluree-db-policy/src/evaluate.rs` 逐 flake Deny-Overrides + W3C SHACL | 内核级读/写路径策略第二实现（`BUSL-1.1`）；`is_schema_flake` 读路径跳过 |
| ontop | `engine` | TBox 饱和 + 查询重写成 SQL | 供给/查询编译；轴外位置 `supply` |
| rdflib-pyshacl | `engine` | `Validator.run()` 执行 W3C SHACL Core/SPARQL/AF | `checker` 底座；`targeted=0` 仍默认 pass |
| topoteretes/cognee | `engine` | `RDFLibOntologyResolver` + `construct_data_points_and_edges_with_ontology` | `memory` 写入实体词表过滤（`strict` 不验边/公理） |
| Formal RV (2610.09793) | `engine` | `MonPoly`/`VeriMon` 执行 MFOTL 时序监视规格 | `action-gate`；需 `call ∧ answer` 绑定与时间戳 |
| NL2SHACL-Bench (2608.07530) | `engine` | `SHACL-SHACL` + `RDFGraphGen` + `SHACL2FOL` 验生成 SHACL | `re-05-produce`（`probation`）；验收生成物可执行性 |
| TopQuadrant/shacl | `engine` | Jena ARQ `ValidationUtil.validateModel` / `ValidationEngine` | `checker` 第二开源引擎；`focusNodes` 空默认跳过且 `DASH.FailureResult` 不进 `conforms` |
| oxigraph/oxigraph | `engine` | Rust RDF 1.1/1.2 + SPARQL 引擎，含 `Store::snapshot()` 与 ACID 事务 | `03/querying` & `04/determinism`；无 OWL/SHACL 推理 |
| Text2SQL Logical Design (2606.03145) | `compiled` | 语义等价逻辑视图（`+A`）/分区（`+P`）/描述性重命名（`+R`）薄逻辑层 | `03/projection`（`probation`）；BIRD/Spider-Union 最高 `+4.2pp` |
| CoeusBI (2606.15384) | `compiled` | 语义映射编译进 NL2SQL 检索约束 | 生产 BI 供给（内部报告） |
| UniDataAgent (2609.27257) | `compiled` | 语义层编译为 SQL/指标执行计划 | 生产数据代理 |
| cedar-for-agents | `compiled` | `SchemaGenerator` + `PolicyGenerator` 编译为 Cedar Schema 与策略 | `action-gate`；Default-Deny 拦截 MCP 调用 |
| openfga/openfga | `compiled` | `TypeSystem` 编译图模型驱动 ReBAC `Check`/`Expand` | `01/policy` 通用关系授权基准（`v2Check` 错降 `v1`），不消费本体 |
| AgentToolkit/altk-evolve | `compiled` | `reconcile_decisions` + `PreparedWrites` SHA-256 收据 + 事务边界 | `01/commit-gate` & `04/determinism`（`probation`）；同进程 `_authorize` 可绕过 |
| VeriGraph (2606.16603) | `compiled` | 运行期 Typed Provenance DAG（`bind/compute/infer`）+ 轨迹 SFT | `02/evidence` 4 表格基准 `73.68 / GR 87.61%` |
| GraphRail (2611.06662) | `compiled` | 0.5B 三元组分解 + 6 状态确定性核对表 | `02/evidence`（`probation`）；在线阻断反降 `3.0pp` |
| KAIROS (2610.18457) | `compiled` | OS/HTTP 边界精确值来源策略 + 延迟提交 hold 队列 | `01/commit-gate` AgentDojo `47.0%→2.7%`；`>=2` holds 实用率降 |
| Cordon (2606.17573) | `compiled` | 任务级语义事务：在线派生血缘 + Shadow-State 影子层 + Effect Outbox + I1–I9 提交校验 | `01/commit-gate`（EuroSys '27）45/45 提交前拦截；4.17ms 零残留回滚 |
| Guarded Commits (2610.00037) | `compiled` | 治理有向无环图校验与账本状态谓词重构 | `01/commit-gate`（`probation`）；无原生凭证开销 |
| sib-swiss/sparql-llm | `compiled` | `SparqlVoidShapesLoader` 编译 VoID 分区为静态字典 | `read-path`；发往端点前拦截幻觉 PREFIX/词表 |
| FIRME | `compiled` | product–topic 本体 + registry/规则融合 | 记忆对齐 |
| EvoMemState | `compiled` | 本体引导 relational state + 策略 | 记忆状态 |
| semantica | `compiled` | 本体 `to_shacl` → pyshacl | 离线/CLI；checker 组件 |
| OntologyBench (2612.10226) | `compiled` | 三层 Apache Ossie 格式（S/O/M）可执行验证 + 下游求解对比 | `05/generation` & `05/refinement`（`probation`）；gold `+8.2..+13.2pp`、self 易负迁移 |
| N&D | `context` | 本体塔投影成约 45k 字符文本进 prompt | 供给（`probation`） |
| AGENTS.md Smells (2606.15828) | `context` | 100 OSS 仓 `AGENTS.md`/`CLAUDE.md` 上下文配置异味挖掘 | `03/projection`（IEEE SCAM 2026）；`91%` 含异味、`62%` `Lint Leakage` |
| Same Context (2610.20959) | `context` | 离线语义层总结+画像投影进上下文 & 压缩窗外豁免 | `03`/`04`（`probation`）；防强调查者惰性与长循环 |
| AgentDebugX 论文 (2607.18754) | `context` | `AgentTrajectory` + 19 类分类表结构化引导 `DeepDebug` | `06` 归因基准与修复提示 |
| AgentDebugX 代码 | `context` | `taxonomy.py` + `core/rules.py` + `DiagnosePipeline` | `06` 开源实现（含局部启发规则） |
| Harness the Memory (2608.15008) | `context` | 统一受控 harness 内切换 11 类记忆底座（含扁平/图/蒸馏/激活） | `04/memory` & `06/metrics`（NeurIPS '26 E&D）；最优底座随任务体制翻转 |
| Glyph | `label` | 列描述 + 敏感本体打标；不产策略判定 | 标签/治理 |
| SWE-Explore (2606.07297) | `none` | 848 issues / 203 仓 / 10 语言代码仓探索基准（文件命中 vs 行召回） | `03/querying` & `06/metrics` harness 证据 |
| Harness Design (2609.20804) | `none` | 176 组受控编码 harness 部件消融（上下文管理 / 规划 / 动作空间），无本体变量 | `06/feasibility` harness 部件角色翻转实证 |
| SafeMCP (2606.01991) | `none` | `Qwen3-8B` 学习型世界模型动态工具裁剪（非符号本体契约） | 仿真安全对照基线 |
| Trust LLM Judges (2609.12002) | `none` | 测 LLM 裁判对强模型错案的能力依赖性放水（`r=0.83–0.98`）与 12 周漂移 | `re-02-judgment`（`probation`）边界证据 |
| Refusal Transfer (2610.28982) | `none` | 测文本拒答向工具模式迁移的系统失败 | `re-01-constraint` 存在论证标尺 |
| StepSafe (2610.20960) | `none` | RL 训练的 `4B/8B` 神经前缀风险分类器（无外部形式规则求值） | `01/action-gate` 时机补位；`10.9%` 危害轨迹全程漏检 |
| CAI | `none` | Table 1 ontology 是 `not measured` | 边界证据 |
| SLB | `none` | 「本体」是标注体系，不是域本体 | harness 证据 |
| Agents are Systems | `none` | 全文无本体变量 | harness 证据 |
| CASTON | `none` | 本体精化，未测下游执行 | 生产 |
| GGC | `none` | 选择性纠错；本体不在执行位 | 查询（`probation`） |
| Qlever | `none` | SPARQL 引擎；不做本体求值 | 工程线 |
| OPA | `none` | 通用策略引擎；Rego 不是本体 | 工程线 |
| Great Expectations | `none` | 数据质量断言；非本体 | 输出校验 |
| OpenLineage | `none` | lineage 元数据；非本体执行 | 治理 |
| Coding Agent Harness Anatomy (2609.00006) | `none` | 11 套生产编码运行时源码解剖（0/11 框架、0/11 向量检索代码、SKILL.md 9/11） | `03/querying` 生态参照（无 OWL/SHACL 本体变量） |
| A2A Boundary Failures (2610.19342) | `none` | 2,500+ 跨委托人私有状态 A2A 轨迹分类（20 模式 `A2-Failures`） | `06/failure-attribution` & `00-harness/orchestration` 边界尺子（`probation`） |

> 初判来自各 digest 的 §3/§4/§8；与卡片 `execution_form` 保持一致。改一档要同时改卡、本页与 digest 的判定段。4 个开源项目已在 pin commit 上做代码级核对，见下节。

## 代码级核对（2026-11-09）

在 card 所 pin 的 commit 上，把 4 个开源项目的执行路径读了一遍（只读代码，未跑测试）。四者都算「执行」，但语义不同：

| 项目（commit） | 位置 | 形态 | 代码实际做什么 | 不做什么 |
|---|---|---|---|---|
| trustgraph `184f622` | `read-path` | `engine` | `policy_filter.py` 从 `urn:graph:policy` 加载 SHACL-AF NodeShape；对候选节点跑 `sh:SPARQLTarget` + `sh:SPARQLRule`；`tg-pol:blocks` 默认 true；被 block 的 **subject 侧**三元组从查询结果删除；接在 `policy/triples/service.py` 返回前 | 不是动作前 gate；不做 OWL 推理；异常 fail-open；只删 subject 侧 |
| semantica `39cf721` | `checker` | `compiled` | `OntologyEngine.to_shacl` 从 ontology dict 派生 SHACL；`validate_graph`/`run_shacl_validation` 调 pyshacl，`inference="none"`；CLI `validate shacl` | 不在 agent loop 内自动调用；不做 OWL 推理；没有 catch/FA 测量 |
| ontop `964dbb7` | `supply` | `engine` | `QuestQueryProcessor` 构造时 `rewriter.setTBox(saturatedTBox)`；`reformulateIntoNativeQuery` 做 rewrite → unfold → SQL；`QuestStatement` 执行 | 不是 gate；不校验输出；不是 LLM agent |
| open-ontologies `375fbc4`（2026-11-28 已移出，历史对照） | `none`（原工具面对照） | `engine` | 原默认路径编为 SPARQL、`--verified` 走 `oo-shacl`；因单作者 AI 高占比提交且无外部生产采用已移出 `00_src/`，不再作现役锚点 | 历史对照 |

### 2026-11-28 源头审计增补开源源码核对

| 项目（commit） | 位置 | 形态 | 代码实际做什么 | 不做什么 |
|---|---|---|---|---|
| `fluree/db` `9c67894`（`v4.2.9`, `BUSL-1.1`） | `read-path` | `engine` | Rust 内核 `fluree-db-policy/src/evaluate.rs:550-660` 逐 flake 执行 Deny-Overrides，绑定 `subject`/`object (&FlakeValue)`/`op`/`identity`，异常经 `?` 传播（fail-closed）；`PolicyAuthorization::from_trusted_options` 空输入置 `default_allow=Some(false)` 并 `remove_dataset_overrides` 防夹带；内建 W3C SHACL 写前校验 | `is_schema_flake` 读路径默认放行；未类型化 alias 失配 `f:onClass`；裸 `f:modify` 只检事务前类型；绕过 `PolicyAuthorization` 调裸 SDK 可放行；`BUSL-1.1` 非 OSI 开源；未跑 `cargo test` |

**四条代码级判断（2026-11-09 基线，已核（代码）；`open-ontologies` 已于 2026-11-28 移出仅留历史对照，读路径已由上方 `fluree/db` 闭合双实现）**：

1. **`engine` 不是一种语义。** ontop 是 OWL 2 QL 的 TBox 饱和 + 查询重写；semantica 是 SHACL 校验且 `inference="none"`；trustgraph 是 SHACL-AF 策略求值；原 `open-ontologies`（已移出）是 SHACL→SPARQL 或 verified Core；`fluree/db` 是内核级 per-flake Deny-Overrides + W3C SHACL。五者都叫「执行」，只有 ontop 动 TBox 蕴含。
2. **执行 ≠ 健全。** trustgraph 在 target/rule 异常时返回 False/None，无策略直接放行；且 `_triple_blocked` 只查 `triple.s`。`fluree/db` 虽内核默认拒绝，但 `is_schema_flake` 读路径默认放行且裸 SDK 可绕过。
3. **执行 ≠ 授权。** 原 `open-ontologies`（已移出）虽有真求值器、影响报告与 `enforce` CI 规则门，但没有单次写授权/commit gate；semantica 是 CLI 校验，不在回路内；`trustgraph` 与 `fluree/db` 均属读路径过滤，不能替代独立写前业务审批授权（见 E-39）。
4. **三态在接口上会被折叠。** 原 `open-ontologies`（已移出）的 `oo-shacl` exit 3（undetermined）进入 wrapper 后变成 `conforms: null`、外层 `gate_exit_code` 映射为 exit 2 与解析失败同码；`TopQuadrant/shacl` 的 `DASH.FailureResult` 亦不反转 `sh:conforms=true`——这是「执行形态」之外的共性接口层陷阱。

> 以上 4 条已收进 [E-20](./conclusions.md)（`已核（代码）`）；不升 `已证`，因为没有跑测试和对照实验。

### 2026-11-14 增补 5 开源源码核对

| 项目（commit） | 位置 | 形态 | 代码实际做什么 | 不做什么 |
|---|---|---|---|---|
| `cedar-for-agents` `d3d320e` | `action-gate` | `compiled` | `SchemaGenerator` + `PolicyGenerator` 将 MCP 工具签名与限流/时窗/禁用环境编译为 Cedar Schema 与 `.cedar` Default-Deny 门 | 不追查跨步工具返回因果污染（须配 `2610.09793` MFOTL）；未连网跑 `cargo test` |
| `rdflib-pyshacl` `df57bd4` | `checker` | `engine` | `Validator.run()` 执行 W3C SHACL Core/SPARQL/AF 校验并返 6-tuple 违规详情，支持 SHACL-SHACL 元验证 | **空靶默认过（`targeted=0` 返 `conforms=True`）**；默认不开 RDFS/OWL 推理 |
| `sib-swiss/sparql-llm` `16c9f3d` | `read-path` | `compiled` | `SparqlVoidShapesLoader` 编译 VoID 分区为前缀与谓词字典，`validate_output` 发往端点前拦截幻觉 URI 并回传修正 | 不校验语义方向写反（如 `<` vs `>`）；无 VoID 退化为纯语法校验 |
| `topoteretes/cognee` `4053f6c` | `memory` | `engine` | `RDFLibOntologyResolver` + `_canonicalize_extracted_graph` 仅核对节点是否命中 `class OR individual` 并丢弃未命中节点 | **`strict` 不核边谓词/`domain`/`range`/基数，也不拦原生 text chunks 写进向量检索** |
| `AgentDebugX` `2437c73` | `none`（归因旁路） | `context` | `DiagnosePipeline` 归一化轨迹成 `AgentTrajectory` + 19 类枚举，`HeuristicAnalyzer` 初筛后由 `DeepDebug` 局部定位并受 `RerunWorkflow._requires_approval` 门控重跑 | 事后恢复不能替代在线 `action-gate`；未本地跑 pytest |

### 2026-11-14 Wave-2 再增 4 开源源码核对

| 项目（commit） | 位置 | 形态 | 代码实际做什么 | 不做什么 |
|---|---|---|---|---|
| `openfga/openfga` `8e4909c` | `policy` | `compiled` | `TypeSystem` 验证 Schema `1.1/1.2` 并驱动 `LocalChecker.ResolveCheck` 做带环与深度限制的图求值 | 不消费 OWL/SHACL 本体；`v2Check` 遇特定错误静默降级 `v1Check`（`check.go:78-84`）；未跑 `go test` |
| `TopQuadrant/shacl` `6687b48` | `checker` | `engine` | Apache Jena ARQ 上运行 `ValidationEngine` 对 RDF 数据图做 W3C SHACL-Core/SPARQL/DASH 求值 | **`focusNodes.isEmpty()` 跳过约束，且 `DASH.FailureResult` 不进 `updateConforms()`，致有失败仍返 `sh:conforms=true`**；未跑 `mvn test` |
| `oxigraph/oxigraph` `78734be` | `supply` / `determinism` | `engine` | Rust RDF/SPARQL 存储引擎，`Store::snapshot()` 提供无锁并发一致性读，单 writer `start_transaction()→commit()` 序列化 ACID 写 | 不做 OWL/RDFS/SHACL 逻辑推理与策略求值；未跑 `cargo test` |
| `AgentToolkit/altk-evolve` `2c28547` | `commit-gate` / `determinism` | `compiled`（`probation`） | `reconcile_decisions` 拦截变更 `entity_type`/伪造来源与 `legal_hold`；`PreparedWrites` 计算 SHA-256 摘要并在无 LLM 事务窗提交 | `_authorize` 与 `PluginManager.reset()` 依赖同进程约定（同进程 Python 代码可绕过）；未跑 `pytest` |

## 执行链：求值、决策、执行、授权、审计

> 2026-11-09：把 E-20 的四个项目放在同一条链上。这是**分析框架（`推测`）**，不是新 E；它只回答「机器算出了什么」与「机器有没有权改变世界」的区别。

| 层 | 问什么 | 典型输出 | E-20 里的例子 | 这一层的失败 |
|---|---|---|---|---|
| 求值 evaluate | 本体算出了什么？ | 蕴含/违反/查询结果/重写查询 | ontop 的 TBox 饱和 + 查询重写；semantica 的 `to_shacl` + pyshacl；trustgraph 的 SHACL-AF；`fluree/db` 的内核策略与 SHACL | 求值错、`inference="none"` 不展开、skip、fail-open |
| 决策 decide | 通过/违反/未检查完？放行/拒绝/升级？ | pass / flag / unknown；approve / veto / escalate | trustgraph 的 `tg-pol:blocks`；`fluree/db` Deny-Overrides；TopQuadrant `DASH.FailureResult` | 第三态被折叠、策略缺失、unknown 并进 pass |
| 执行 enforce | 真的改变走向了吗？ | 删/拦/拒/放；CI 失败 | trustgraph 删除 subject 侧三元组；`fluree/db` 内核裁剪；`cedar-for-agents` Default-Deny（原 `open-ontologies` 已移出） | 只删 subject、fail-open、只做报告 |
| 授权 authorize | 谁有权推动写？证据够不够？ | PASS / BREACH / UNKNOWN_EVIDENCE；promotion / hold | 受控试点锚点已现（`Cordon` 任务级语义事务 + `KAIROS` 进程外延迟提交 + `Guarded Commits`/`altk-evolve` 收据和解，E-39）；通用生产授权仍薄 | 并发 hold 退化、同进程 `_authorize` 可绕过、false-defer、批准越界复用 |
| 审计 audit | 为什么允许/拒绝？能重放吗？ | 影响报告、JSON 三态、promotion 记录 | `Cordon` 不可变恢复日志、`Guarded Commits` 决议账本、JSON 保留第三态（原 `open-ontologies` 已移出） | 日志不可追、shell 退出码丢第三态 |

三条读法（`推测`，框架不是 E）：

1. **求值 ≠ 执行。** 一个 engine 可以只算不拦：ontop 把 SPARQL 重写成 SQL，semantica 只在 CLI 里校验；也可以算了才拦：trustgraph 在查询返回前删除被 block 的 subject 侧三元组。
2. **执行 ≠ 授权。** CI 规则门、读路径过滤都不是单次写授权（`trustgraph`/`fluree/db` 与已移出的 `open-ontologies` 均无单次业务写审批授权）。不能因为「有 enforce」就说「已授权」。
3. **授权 ≠ 正确。** commit gate 只保证按 contract 执行，不保证 policy 本身对；policy 错时，gate 会把错误执行得更一致。

这条链不增加新位置：它把六位置里的 `checker`/`action`/`commit` 与轴外 `read-path`/`supply` 放在同一张工序图上。位置与形态仍按 [seams](./seams.md) 与本文「五档」判。

## 它改变了什么

1. **把「本体有没有用」拆成「哪种形态、在哪一格」**。`engine`/`compiled` 才谈得上执行；`context` 谈的是供给；`label` 只是命名。但 `engine` 内部至少四种语义（见代码核对），不能把「有引擎」当成一个强度刻度。
2. **解释了 E 层的配比**。E 层里有多条来自 `none` 形态的来源（E-01/E-07/E-08/E-09/E-14/E-18/E-42；原 E-15 已撤回），它们支撑的是 harness/度量命题，不是「本体执行」命题。
3. **它给了一个可证伪的问题，但不强制现在做实验**。同一接缝、同一内容、只换形态的消融是一个未来问题；需要时另立，不设默认实验线。
4. **执行链把「求值/决策/执行/授权/审计」分开。** 四个项目分别落在不同层；同一 `engine` 可能只求值不执行，执行也可能没有授权（E-20）。这张链不增加新位置，只防止把「有引擎」读成「会拦/有授权」。

## 开放问题

- `engine` 与 `compiled` 的边界在工程上是否稳定？有的系统把编译藏在启动阶段。
- 形态差异能否解释效应量差异？目前只有跨来源的弱对照。
- 同一形态在不同接缝上是否可迁移？这是 RQ2 的下一刀。
- 「执行」是否必须可阻断？SHACL 报告不阻断，算不算执行？本页按「机器求值」算 `engine`，但是否改变走向另由 `seam` 判断。
