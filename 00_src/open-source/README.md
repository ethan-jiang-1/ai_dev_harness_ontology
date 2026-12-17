---
updated: 2026-12-17
---

# 00_src/open-source：真实开源实现

> 第三类源材料：不是论文（[papers](../papers/)），也不是标准/生产/工程/顶会材料卡（见 [00_src/README](../README.md)）；是**可读代码的真实项目**。
> 目的：回答「论文里的本体机制，在真实 harness 里到底怎么被用 / 被执行，还是只被塞进 prompt」。

## 目录约定

一个项目一个目录：`{org}-{repo}/`（全小写，`/` 换成 `-`）。

```
00_src/open-source/
├── README.md                  # 本页：候选池 + 选择标准 + 状态表
├── _scan-2026-11-09.md        # 扫描快照：方法、原始数字、未复核项
└── {org}-{repo}/
    ├── card.md                # 来源卡：repo/commit/license/本体在哪/调用点（短）
    ├── digest.md              # 代码阅读正文：自包含，下游唯一入口
    └── code-map.md            # 可选：文件/符号/调用链索引
```

- 模板在 [`meta/templates/src/`](../../meta/templates/src/)：`open-source-card.md` / `open-source-digest.md` / `open-source-code-map.md`。**本目录不再自带模板。**
- 规则（不 vendor、pin commit、digest 是入口、执行 vs 装饰）见 [00_src/README §1.1](../README.md#11-开源项目的规则open-source)；本页不重复，避免两处口径。
- **没有 `digest.md` 的项目不算入库**；只有卡的是候选/在读。

## 选择标准（先筛，不先读）

| 维度 | 问什么 |
|---|---|
| 本体中心性 | 本体/schema 是核心对象，还是只是 topic 标签/营销词 |
| 执行 vs 装饰 | 真的跑 SHACL/OWL/约束/查询重写/推理，还是只把本体塞进 prompt |
| harness 接缝 | 能挂到哪个时刻（action-gate / evidence / checker / commit-gate / memory / determinism）；不是接缝就写 `none` |
| 证据 | tests/benchmarks/issues/生产案例，不只看 README |
| 可研究性 | 能否定位到文件/符号；能否与在库过门研究对照 |
| 准入 | **CHARTER §4 五门**：`last_push` ≥ **2026-06-01**；180 天内有提交；≥2 名独立贡献者；有 release/tag |
| 影响力 | 采用/依赖/生产案例/标准地位，**≥2 个独立信号**；star 与 README 承诺不算信号 |

**排除项**：纯图检索（无 schema 约束/校验/推理）、闭源核心、README 承诺多于代码、star 异常但无提交历史。

## 状态表（2026-11-09 扫描 + 一轮代码复核）

扫描快照见 [`_scan-2026-11-09.md`](./_scan-2026-11-09.md)。**复核说明**：2026-11-09 已在 card 所 pin 的 commit 上，对 4 个本轮项目做只读代码核对（未跑测试）；关键路径与结论见各 `digest.md` 的「2026-11-09 代码核对」段，跨项目矩阵见 [execution-forms](../../10_topics/execution-forms.md#代码级核对2026-11-09)。标 `待核` 的路径仍需实际运行/复核。

> **准入**：首批 8 个项目的 `last_push` 为 2026-11-04/09，全部过 G1/G2；卡上有 `admission: admitted` 与 `impact_evidence`。新项目 `last_push` < 2026-06-01 不建卡；五门见 [CHARTER §4](../../CHARTER.md#4-素材准入material-gate)；现行名单与总数见 [00_src/manifest](../manifest.md) 与 [state](../../meta/status/state.md)。

### 本轮消化（17：8 本体/约束真执行 + 2 记忆锚定与收据 + 4 工程线 + 1 输出校验 + 1 lineage + 1 轨迹归因）

**筛选口径（2026-11-14 更新）**：**已撤销 `stars ≥ 1,000` 临时门槛**——星数只作参考、不作准入门；入选一律按 [CHARTER §4](../../CHARTER.md#4-素材准入material-gate) 五门 + 上方「选择标准」（真实代码执行 + 独立采用/生产使用/标准地位）判定。前轮已消化 13 个，本轮 Wave-2（2026-11-14）补入 4 个活跃项目（共 17 个，均 `reading: 已读代码`）。

| 项目 | stars | 本体在代码里做什么 | 接缝 | 为什么选它 / 要小心什么 |
|---|---:|---|---|---|
| [trustgraph-ai/trustgraph](https://github.com/trustgraph-ai/trustgraph) | 2,902 | 两处：`extract/kg/ontology/`（loader/selector/triple_converter，从配置服务加载 OWL-like 结构）+ `specs/ontology/trustgraph.ttl`；**`policy/policy_filter.py` 是自研 SHACL-AF 求值器**，对查询结果做策略过滤 | `read-path`（读路径授权）；commit-gate 未定位 | 唯一成规模的「agent + 本体」平台（30 贡献者、1,603 commits、28 个月）。**SHACL 是真执行，但不是 pyshacl**——grep 库名会漏，要读 `policy_filter.py` |
| [semantica-agi/semantica](https://github.com/semantica-agi/semantica) | 14,475 | `semantica/ontology/`（owl_generator / class_inferrer / competency_questions）；`run_shacl_validation()` 调 pyshacl；24 releases + strict-xfail CI | `checker`（输出后判定）；evidence 路径待核 | 影响最大，用来回答「高星是否真本体」；已核：pyshacl 与 OWL 生成是真代码。贡献者 100+（API 截断），承诺要逐条回代码 |
| [fluree/db](https://github.com/fluree/db) | — | `fluree-db-policy/src/evaluate.rs` + `fluree-db-api/src/authorization.rs` 在查询与事务内核逐 flake 执行 Deny-Overrides 策略（支持 `$value` 宾语与 `modify`/`assert`/`retract`），内置 W3C SHACL 套件 | `read-path`（内核级读路径与写路径授权） | 闭合 `E-23` 单实现空白（与 `trustgraph` 形成内核默认拒绝 vs 应用层 post-filter 鲜明对照）；注意 `BUSL-1.1` 商业源许可及 `is_schema_flake` 读路径默认放行边界 |
| [ontop/ontop](https://github.com/ontop/ontop) | 1,016 | OWL 2 QL 本体 + R2RML 映射 → SPARQL 重写成 SQL | `supply`（查询编译） | 2013 年至今的 OBDA 参考实现；「本体真被执行」的成熟形态，也可当 LLM 查询工具 |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | 12,452 | 无本体；Rego 策略引擎；把标签/属性当 JSON data | `none`（策略层 adjunct；不执行 KG 过滤） | 补 04 C.1 策略层；CNCF graduated；不消费 Glyph 标签、不解析 OWL/SHACL；与 trustgraph 无现成集成 |
| [ad-freiburg/qlever](https://github.com/ad-freiburg/qlever) | 940 | 无本体；RDF/SPARQL 引擎；完整 SPARQL 1.1 | `none`（B.3 执行层 adjunct） | 补 04 B.3 执行层；Text2SPARQL/QRAKEN 使用；940★ 低于临时门槛，按采用/工程价值例外；不做 OWL 推理 |
| [fivetran/great_expectations](https://github.com/fivetran/great_expectations) | 11,922 | 无本体；Expectation Suite + Validator 做表/列断言（`table.row_count` 等） | `checker`（输出后；不阻断） | 补 04 T5 输出校验；不是 OWL/SHACL；`success` 布尔、无三态；只读一个 core expectation，其余待核 |
| [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | 2,755 | 无本体；`RunEvent` + JSON facets 记录 lineage | `none`（旁路审计/观测） | 补 04 C.4 审计字段；`TestRunFacet.status` 是 pass/fail/skip，不等于三态；不是 gate |
| [sib-swiss/sparql-llm](https://github.com/sib-swiss/sparql-llm) | 134 | `SparqlVoidShapesLoader` 编译端点 VoID 分区为词表/ShEx；`validate_sparql_with_void` 与 `validate_output` 在发向端点前做读路径前缀/类谓词校验与报错回传 | `read-path`（读路径 SPARQL 校验门） | `expasy.org/chat` 真实生产 + TEXT2SPARQL 2026 #1；只检查端点词表可达性，不校验业务规则逻辑，也不管权限 |
| [RDFLib/pySHACL](https://github.com/RDFLib/pySHACL) | 374 | W3C SHACL Core + SHACL-AF（`gather_rules`/`apply_rules`）+ `JSRule` 参考执行器；`Validator.mix_in_ontology` 接种外部 `ont_graph` 后逐 Shape 校验 | `checker`（确定性输出校验引擎） | `semantica`/`NL2SHACL-Bench` 底层核心；原生只返两态 `conforms`，`targeted=0` 或伪词表会静默返回 `True`，必须配元检验与三态外框 |
| [AgentDebugX/AgentDebugX](https://github.com/AgentDebugX/AgentDebugX) | 72 | `AgentTrajectory`/`AgentEvent` + 19-mode taxonomy 约束 Detect→Attribute→Recover 归因，支持 `Scrubber` 脱敏与 `RerunWorkflow` 审批重跑 | `none`（事后失败归因与可控重跑底座） | EMNLP 2026 Demos 配套 MIT 实现；填补 `06/failure-attribution` 空白；本地未跑 pytest，耗时与花费标 `未测` |
| [cedar-policy/cedar-for-agents](https://github.com/cedar-policy/cedar-for-agents) | 60 | `SchemaGenerator`/`RequestGenerator` + `CedarAgentPolicyBuilder`/`PolicyGenerator` 把 MCP 描述编译为强类型 Cedar Schema 与 `permit`/`forbid` 动作网关；配 SMT 策略差分 | `action-gate`（Default-Deny 动作门控 + `policy` SMT 分析） | CNCF Cedar 官方套件；把拦截移出 LLM 权重与 Prompt；单步静态授权无法自防跨步间接注入，且离线未跑通 `cargo test` |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | 33,293 | `RDFLibOntologyResolver` + `construct_data_points_and_edges_with_ontology` 把抽取节点规范对齐进本体；`ground_query` 注入概念提示 | `memory`（记忆构图实体锚定） | 原按「纯图检索」误判淘汰，复查代码证实 `strict` 模式真做类/实例名校验；**但不查边关系/`domain`/`range`/互斥公理，且不拦截向量库 chunk** |
| [openfga/openfga](https://github.com/openfga/openfga) | 6,142 | Schema `1.1/1.2` `TypeSystem` 编译授权模型并在 `LocalChecker.ResolveCheck` 执行 ReBAC 元组图展开、判环与限流（不消费 OWL/SHACL） | `none`（策略层 ReBAC 图求值参照） | CNCF 项目；补足 `policy/frontier` 空白，提供不可变 `authorization_model_id` 与写前 `ValidateTupleForWrite`；环路/超深须防误读 `Allowed=false` |
| [TopQuadrant/shacl](https://github.com/topquadrant/shacl) | 248 | Apache Jena 上 W3C SHACL 参考引擎：`ValidationUtil.validateModel` 注入 SHACL/DASH/TOSH 元图并运行 Core/`sh:sparql`/SHACL-AF `RuleEngine` | `checker`（确定性输出校验第二引擎） | 与 `pySHACL` 存在同构 `targeted=0` 静默放行陷阱；`isProduceFailuresMode()` 异常写入 `DASH.FailureResult` **却不反转 `sh:conforms`**，须三态外包 |
| [oxigraph/oxigraph](https://github.com/oxigraph/oxigraph) | 2,043 | Rust W3C SPARQL 1.1/1.2 + RDF 四元组存储：`Store::snapshot` 无锁一致读、`Transaction::commit` ACID 写与 CLI `read_only` 写封禁（无 OWL/SHACL 语义） | `none`（图存储与原子提交底座） | `open-ontologies` 底层存储；提供零锁读一致性与写端 HTTP 隔离，但不查语义矛盾或审批凭证 |
| [AgentToolkit/altk-evolve](https://github.com/AgentToolkit/altk-evolve) | 138 | 记忆更新先过 `reconcile_decisions` 来源/类型校验与 `legal_hold` 继承，再封装 SHA-256 `PreparedWrites` 授权收据及 CPEX 同步钩子，然后进短 `transaction()`（`probation`） | `determinism`（状态写入对账与收据边界） | 防同进程非恶意绕过并锁死模型篡改归属；**但 `hooks/manager.py` 为进程全局单例**，第二客户端会重置合规插件 |

**状态（2026-11-28）**：17 个项目已消化（本轮移除 `fabio-rovai/open-ontologies`〔AI 密集提交、缺独立外部采用，移至下方淘汰/观察并记 [审计](../../meta/records/audits/2026-11-28-source-quality-audit.md)〕，补入 `fluree/db` 闭合 `read-path` 权限过滤第二实现；覆盖 `re-01-constraint` 动作门控/ReBAC 策略/双读路径、`re-02-judgment` `pySHACL`+`TopQuadrant/shacl` 双参考引擎、`re-03-knowledge` OBDA 与 VoID/Oxigraph 存储、`re-04-state` 实体词表锚定与 `altk-evolve` 对账收据、`re-06-measure` 轨迹失败归因与 lineage）；本地均已完成代码通读（`已读代码`），单测运行时延 `未测`。`1,000★` 门槛已撤销。

### 对照 / 依赖（不建目录，在 digest 里引用）

| 项目 | stars | 关系 |
|---|---:|---|
| [apache/jena](https://github.com/apache/jena) | 1,501 | 标准栈控制组（RDF/SPARQL/SHACL/推理）；「为什么难进 agent」的参照 |
| [monarch-initiative/ontogpt](https://github.com/monarch-initiative/ontogpt) | 1,089 | LinkML + ontology grounding，生成侧对照；约束的是抽取结构，不是执行判据 |
| [linkml/linkml](https://github.com/linkml/linkml) | 691 | 「轻 schema 路线」；ontogpt 的底座。若「OWL 太重」成主线，再升卡 |
| [owlcs/owlapi](https://github.com/owlcs/owlapi) | 945 | OWL 推理接口，ROBOT/Jena 的依赖 |
| [liveontologies/elk-reasoner](https://github.com/liveontologies/elk-reasoner) | 129 | OWL EL 推理内核（ROBOT 的 reasoner） |
| [RDFLib/OWL-RL](https://github.com/RDFLib/OWL-RL) | 181 | OWL2-RL 闭包；pySHACL `-i owlrl` 的 entailment 源 |
| [INCATools/ontology-development-kit](https://github.com/INCATools/ontology-development-kit) | 391 | ROBOT 的 CI 包装；生命周期流程对照 |
| [biolink/biolink-model](https://github.com/biolink/biolink-model) | 269 | ontogpt/semantica 生态的 schema |
| [dice-group/owlapy](https://github.com/dice-group/owlapy) | 115† | Python OWL + HermiT/ELK，回路内一致性检查的候选 |
| [coasys/ad4m](https://github.com/coasys/ad4m) | 103† | SHACL 门控图变更 + MCP；license 非标准、LLM 链路未核 |
| [ensaremirerol/shacl-rust](https://github.com/ensaremirerol/shacl-rust) | 5† | `shacl-mcp`：把 SHACL 包成 agent 工具；样本极小 |
| [zazuko/rdf-validate-shacl](https://github.com/zazuko/rdf-validate-shacl) | 126† | 纯 JS SHACL 引擎，可做输出闸门 |
| [neo4j-labs/neosemantics](https://github.com/neo4j-labs/neosemantics) | 972 | RDF/OWL/SHACL 进属性图的一条路 |
| [KRR-Oxford/DeepOnto](https://github.com/KRR-Oxford/DeepOnto) | 328 | 本体补全/嵌入 + DL 推理；学术候选 |
| [zjunlp/OneKE](https://github.com/zjunlp/OneKE) | 197 | schema 引导抽取的 agent；生成侧候选 |

### 候选待核（真实，但先不进第一批）

| 项目 | stars | 为什么先不进 |
|---|---:|---|
| [fabio-rovai/open-ontologies](https://github.com/fabio-rovai/open-ontologies) | 2,848 | **2026-11-28 移出（excluded）**：单人主导 + 680/1,080 提交来自 `claude` 账号、配套论文早于 2026-06、无独立外部生产采用（消除与 `utopia` 双标；[tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-oss-open-ontologies)） |
| [deeplethe/utopia](https://github.com/deeplethe/utopia) | 8,692 | `crates/utopia-ingest/src/ontology_rdf.rs` 真解析 OWL 构造；但 3 个月做到 8.7k 星、536/929 提交来自 `claude`——先看稳定性与真实用户 |
| [HelixDB/helix-foundry](https://github.com/HelixDB/helix-foundry) | 2,082 | `backend/ontology/` 是自建 Go schema，不是 RDF/OWL；1 个月，无独立使用证据 |
| [FengZhenfei/carrel](https://github.com/FengZhenfei/carrel) | 801 | `app/kb_pipeline/ontology.py` 是 680 行 LinkML 子集；0 个 `.ttl/.owl`，OWL/SHACL 被推到「plugin side」；2 人 |

### 淘汰（不建目录）

| 项目 | stars | 为什么不入选 |
|---|---:|---|
| [microsoft/graphrag](https://github.com/microsoft/graphrag) | 36,593 | 图检索（0 阶形态），本体最多是实体类型提示，不构成约束/校验/推理；一句话对照即可 |
| [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) | 40,608 | 同上；graph 是索引结构 |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 144,347 | 代码库知识图；star 量级异常，先不投入 |
| [neo4j-labs/llm-graph-builder](https://github.com/neo4j-labs/llm-graph-builder) | 5,301 | schema 引导抽取，但约束停在抽取阶段 |
| [getzep/graphiti](https://github.com/getzep/graphiti) | 32,652 | schema-typed 时序记忆，不是形式本体；留作 04 记忆接缝对照 |
| [neo4j-labs/graphrag-examples](https://github.com/neo4j-labs/llm-graph-builder) | — | 见上方 `llm-graph-builder`（2026-11-14 说明：`topoteretes/cognee` 已撤销“淘汰”改入本轮消化，见 [digest](./topoteretes-cognee/digest.md)） |

## 影响力：star 会骗人，采用不会

- **标准/推理类 star 低、采用广**：Jena 是 Apache 顶级项目；ROBOT/ODK 是 OBO Foundry 的发布链；pySHACL 月下载约 160 万；sparql-llm 只有 130 星，但有 expasy.org/chat 的生产部署与论文。
- **图检索类 star 高一个量级**：GraphRAG 3.6 万、cognee 3.3 万、graphiti 3.3 万。
- 这个落差本身就是证据：**社区注意力在「检索」，不在「执行」**——对应 P1/P2。
- 三个反信号：① `claude` 账号在多个高星本体项目里占大量提交（open-ontologies 680/1,080、utopia 536/929）；② 新项目 star 增速异常（utopia 3 个月 8.7k）；③ **SHACL 可以自研**——trustgraph 不用 pyshacl，而是在 `policy/policy_filter.py` 里自己实现 SHACL-AF 求值；只 grep `pyshacl` / `shacl.rs` 会误判。判断标准是「有没有 shape 求值 + 是否影响返回」，不是依赖清单。

## 先做哪几个

按 [开源消化计划](../../meta/archive/2026-11/open-source-digestion-plan.md) 的波次走，一次只动 1–2 个派：

1. **Wave 1（01 / 02）**：`trustgraph`（读路径策略链 + `tests/unit/test_policy`）。
2. **Wave 2（03）**：`semantica`（`run_shacl_validation` 最小示例）→ `ontop`（Docker 最小示例 + 查询重写）。
3. **Wave 3（05 / 01）**：`open-ontologies`（W3C SHACL 一条用例 + 变更/影响面）。
4. **Wave 4**：`jena` / `ontogpt` 只做对照段；跨派结论只在两个以上来源同向时动 `conclusions`；吸收矩阵记一行。
