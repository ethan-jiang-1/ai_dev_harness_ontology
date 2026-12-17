---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2+I3: AI 记忆/知识图谱基础设施头部项目；250+ 贡献者、33,293 stars、广泛企业生产采用"
liveness: last_push 2026-11-13
provenance_type: community
repo: topoteretes/cognee
url: https://github.com/topoteretes/cognee
commit: 4053f6cc5536757f26a3665eed95c50088e6dc0b
release:
license: Apache-2.0
scan_date: 2026-11-14
stars_at_scan: 33293
last_push: 2026-11-13
ontology_role: core
seam: memory
execution_form: engine
evidence_role: execution-test
home: 10_topics/re-04-state
subtopic: memory
also_supports: []
updates:
  - 10_topics/re-04-state/claims.md
  - 10_topics/re-04-state/sources.md
  - 10_topics/re-04-state/memory/README.md
  - 10_topics/conclusions.md
  - 10_topics/execution-forms.md
---

# topoteretes/cognee · 来源卡

> **这是来源卡，不是消化正文。** `ONTOLOGY_MODE=strict` 实机行为真相、调用链与接线契约在同目录 `digest.md`；符号索引在 `code-map.md`。

## 一句话

主流开源 AI 记忆与知识图谱引擎（33k+ stars），支持导入 OWL/RDF 本体规范记忆实体；经源码级审计发现其默认与 `strict` 本体模式**只做实体词典规范化与子图邻域过滤（不执行 domain/range/基数/互斥公理验证，也不拦截原始 chunk 入向量库）**。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | 本体解析基类与 RDF 加载：`cognee/modules/ontology/{base_ontology_resolver.py,rdf_xml/RDFLibOntologyResolver.py}`；图构图约束与规范化：`cognee/modules/ontology/construct_data_points_and_edges_with_ontology.py`；查询改写接地：`cognee/modules/ontology/query_grounding.py`；表结构对齐：`cognee/modules/ontology/schema_alignment.py` |
| 格式 | OWL / RDF（RDF/XML、Turtle 等，由 `detect_rdf_format` 识别并交 `RDFLib` 载入），支持与关系表 schema 对齐 |
| 谁生成、谁加载 | 调用方（或 `cognee-mcp` 接口）传入本体文件 URL/路径；`RDFLibOntologyResolver` 解析并调用 `build_lookup` 建内存索引，在认知管线入库与检索时注入 |
| 是否版本化 / 可回滚 | 会话/单次任务可传入独立本体；图存储与向量库之间存在异步分道落盘风险（未见原子事务级跨库回滚） |

## 调用点

- 入口（文件:符号）：
  - 本体图构建与 `strict` 过滤：`cognee/modules/ontology/construct_data_points_and_edges_with_ontology.py:construct_data_points_and_edges_with_ontology`、`canonicalize_extracted_graphs`、`_canonicalize_extracted_graph`、`ensure_ontology_usable_in_strict_mode`、`add_ontology_data_points_and_edges`
  - RDF 解析器：`cognee/modules/ontology/rdf_xml/RDFLibOntologyResolver.py:RDFLibOntologyResolver`（`build_lookup`, `find_closest_match`, `get_subgraph`, `_apply_reasoning`）
  - 查询与表对齐：`cognee/modules/ontology/query_grounding.py:ground_query`、`with_grounding_block`；`cognee/modules/ontology/schema_alignment.py:align_tables_with_ontology`
- 本体在哪一步被读入：在信息抽取完成之后、向图数据库写入节点与边之前（`_canonicalize_extracted_graph`）；同时在查询前调用 `ground_query` 给问题检索附加 `GroundedConcept`。
- 输入 / 输出：LLM 抽取的图节点/边 + 用户传入本体文件 → 经过正则化映射与节点存在性过滤的节点/边列表（入图数据库），以及用于检索提示的接地概念块。
- 失败时降级（拒绝 / 重试 / 忽略）：即使设为 `ONTOLOGY_MODE=strict`，若本体完全无法加载会由 `ensure_ontology_usable_in_strict_mode` 拒绝；但若加载成功，不匹配任何类或实体的抽取节点虽在图里被丢弃，**边关系名未检查、`rdfs:domain`/`range`/基数/互斥均不校验，且早已写入向量数据库的原始文本 Chunk 不会被同步撤回**。

## 证据入口

- tests：`cognee-mcp/tests/test_remember_ontology.py`（`test_api_multipart`, `test_session_rejects_ontology`, `test_local_resolves_for_default_user`, `test_mcp_forwards_ontology`，已读存在但本地缺完整向量/图数据库测试环境未跑，`reading: 已读代码`）
- benchmark：未定位专门针对本体严格模式误收/漏杀率的独立基准评测
- issue / 生产案例：33k+ stars 活跃企业记忆与 RAG 生态组件
- 能否最小复现（命令 + 期望结果）：需挂载完整依赖后跑 `pytest cognee-mcp/tests/test_remember_ontology.py`（本仓未运行）

## 与哪篇 digest 对照

| 论文/开源 digest | 机制 | 这里对应 / 缺失 |
|---|---|---|
| [FIRME digest](../../papers/2610.40482-firme/digest.md) | 跨期 Registry + 互证条件（克制使用本体做身份锚定） | `cognee` 实际落地的就是「类/实例名词匹配锚定」而非全逻辑推理——但对外文档命名（`strict`）容易让使用者误以为有逻辑校验 |
| [Same Context digest](../../papers/2610.20959-same-context-data-agents/digest.md) | 静态语义层在记忆中防循环，但未验证关系语义 | `ground_query` 注入概念提示正是 `context` 侧用法；图入库侧有词表接地，但缺关系逻辑约束验证 |
| [semantica digest](../semantica-agi-semantica/digest.md) / [E-20](../../../10_topics/conclusions.md) | 同标为 `engine` 的内部语义差距巨大 | 进一步证明 `execution_form: engine` 不是同质尺度：`pySHACL` 算逻辑形状、`cognee strict` 只算词表实体匹配 |

## 局限

- **`strict` 模式极易被营销/名称误读**：不检查关系类型是否符合 `domain/range`，不检查基数或 `owl:disjointWith`，且节点匹配类名或实例名均可放行。
- **双库状态割裂**：文本 chunks 与图三元组分道存储，本体 `strict` 丢弃图节点不会清理或重标已落盘的 chunk 向量检索结果。
- **未在本地跑通单测**：检索性能及大图匹配开销标 `未测`。

## 待办

- [x] pin commit（`4053f6cc5536`）
- [x] 通读 `RDFLibOntologyResolver.py`、`construct_data_points_and_edges_with_ontology.py` 与 `query_grounding.py`
- [ ] 在含图/向量服务环境中运行 `cognee-mcp/tests/test_remember_ontology.py` 验证 MCP 转发路径
- [x] 已完成 `code-map.md` 与 `digest.md`
