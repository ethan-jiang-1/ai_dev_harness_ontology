---
status: seed
updated: 2026-11-14
repo: topoteretes/cognee
commit: 4053f6cc5536757f26a3665eed95c50088e6dc0b
---

# topoteretes/cognee · 代码地图

> 只做定位：文件 / 符号 / 谁调用谁。**不贴代码、不写判断**；判断在 `digest.md`。
> 不写行号，以 `路径:符号` 为锚。

## 入口

| 入口 | 形态 | 说明 |
|---|---|---|
| `cognee/modules/ontology/construct_data_points_and_edges_with_ontology.py:construct_data_points_and_edges_with_ontology` | library 认知管线核心 | 结合已加载本体构造并过滤图谱节点与边 |
| `cognee/modules/ontology/query_grounding.py:ground_query` | library 检索辅助 | 将用户查询接地到本体概念（`GroundedConcept`） |
| `cognee/modules/ontology/schema_alignment.py:align_tables_with_ontology` | library 结构对齐 | 将关系数据库表/字段映射到本体概念 |

## 本体相关文件

| 文件 | 符号 | 作用 | 被谁调用 |
|---|---|---|---|
| `cognee/modules/ontology/base_ontology_resolver.py` | `BaseOntologyResolver` | 定义本体解析与查询抽象基类 | `RDFLibOntologyResolver` |
| `cognee/modules/ontology/rdf_xml/RDFLibOntologyResolver.py` | `RDFLibOntologyResolver`, `detect_rdf_format`, `build_lookup`, `find_closest_match`, `get_subgraph`, `_apply_reasoning` | 加载 OWL/RDF、建类/实例字典索引、执行模糊名匹配与子图拉取 | `construct_data_points_and_edges_with_ontology` / 管线服务 |
| `cognee/modules/ontology/construct_data_points_and_edges_with_ontology.py` | `ensure_ontology_usable_in_strict_mode`, `canonicalize_extracted_graphs`, `_canonicalize_extracted_graph`, `add_ontology_data_points_and_edges` | 校验严格模式可用性；把抽取实体对齐到本体词表并写入图库（不校验关系公理，不触碰向量块） | 认知抽取任务 (`cognify`) |
| `cognee/modules/ontology/query_grounding.py` | `ground_query`, `with_grounding_block`, `GroundedConcept` | 解析问题关联的本体概念并附加到检索上下文 | 查询检索流水线 |
| `cognee/modules/ontology/schema_alignment.py` | `align_tables_with_ontology`, `authority_for` | 对齐关系表字段与本体术语权属 | 关系数据源接入手续 |

## 调用链

```
[入库]
源文本 → 抽取图节点/边 & 向量 chunks (分道写向量库)
  → construct_data_points_and_edges_with_ontology
    → ensure_ontology_usable_in_strict_mode
    → canonicalize_extracted_graphs → _canonicalize_extracted_graph
        → RDFLibOntologyResolver.find_closest_match (仅查 class/individual)
    → add_ontology_data_points_and_edges (入图库；向量库 chunks 保持不变)

[查询]
Query → query_grounding.py:ground_query → with_grounding_block → 检索引擎
```

## 测试与示例

| 路径 | 覆盖什么 | 怎么跑 |
|---|---|---|
| `cognee-mcp/tests/test_remember_ontology.py` | `test_api_multipart`, `test_session_rejects_ontology`, `test_local_resolves_for_default_user`, `test_mcp_forwards_ontology` | `pytest cognee-mcp/tests/test_remember_ontology.py`（未运行） |

## 未定位

- `find_closest_match` 在海量多义词实体表下的精确召回率与误合并率无公开消融报告。
