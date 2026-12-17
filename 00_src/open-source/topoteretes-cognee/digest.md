---
status: draft
updated: 2026-11-14
quality: A
based_on: card.md
commit: 4053f6cc5536757f26a3665eed95c50088e6dc0b
claims: [04-L9, E-20, E-36]
---

# topoteretes/cognee：热门 AI 记忆引擎的 `ONTOLOGY_MODE=strict` 只是实体词表锚定——不做属性定义域与公理验证，且向量块照旧入库

> **自包含**：不假设读者读过 README、card 或论文。结论均直接核自源码文件，**未跑本地全栈测试**（运行时延与存储开销标 `未测`）。
> **证据等级**：源码行为 `已核`；MCP 测试与大图吞吐 `未测`。

## 0. 三句话

1. **它是什么**：`topoteretes/cognee` 是当前星标最高的开源 AI 记忆与文档图谱引擎（33k+ stars），把非结构化文本拆为向量块（chunks）和知识图谱三元组，并宣称支持用 OWL/RDF 本体规范化记忆构建与查询接地。
2. **本体怎么被用**：**记忆写入锚定（`engine` / 实质是词表规范化）+ 查询侧概念提示（`query_grounding`）**。读源码可见：`construct_data_points_and_edges_with_ontology` 的严格模式仅对抽取节点匹配「本体里的某个类 OR 某个实例」并重写规范节点 ID；**完全不校验关系边谓词、`rdfs:domain`/`range`、基数或 `disjointWith` 公理，且图节点过滤丝毫不会阻止原始 chunk 向量写进检索库**。
3. **证据到哪**：`RDFLibOntologyResolver.py`、`construct_data_points_and_edges_with_ontology.py`、`query_grounding.py` 与 `schema_alignment.py` 核心源码已核（`已核`）；`cognee-mcp/tests/test_remember_ontology.py` 存在（本地未启动服务端运行）。**这一一手反查结果与 `E-05`/`E-20`/`2610.20959` 高度呼应：生产记忆引擎里的本体成功落地靠的是「实体 ID 锚定与查改提示」，而非「自由逻辑推理」；但把词表过滤命名为 `strict` 会给评估者造成「已被本体严格公理校验」的严重幻觉**。

## 1. 项目与维护状态

- 仓库：`topoteretes/cognee`，`Apache-2.0`，pin `4053f6cc5536757f26a3665eed95c50088e6dc0b`。
- 活跃度：250+ 贡献者，33,293 stars，`last_push: 2026-11-13`，属于真实企业与社区广泛集成的主流记忆栈底座（满足 CHARTER §4 I2/I3）。
- 研究价值：先前仓内多是学术记忆论文（FIRME / EvoMemState）；`cognee` 补上**真实高热度开源记忆系统在代码层面到底拿本体做了什么、没做什么**的直接观测锚点。

## 2. 本体在哪

- **解析层**：`cognee/modules/ontology/base_ontology_resolver.py:BaseOntologyResolver` 与 `cognee/modules/ontology/rdf_xml/RDFLibOntologyResolver.py:RDFLibOntologyResolver`（用 `detect_rdf_format` 自动判断 RDF 序列化并读进 `rdflib.Graph`，`build_lookup` 建立类与实例查表字典，`find_closest_match` 做名称近似匹配，`_apply_reasoning` 可选执行基础图展开）。
- **记忆构图约束层**：`cognee/modules/ontology/construct_data_points_and_edges_with_ontology.py` 中的 `canonicalize_extracted_graphs` / `_canonicalize_extracted_graph` 与 `add_ontology_data_points_and_edges`。
- **查询接地与表对齐**：`cognee/modules/ontology/query_grounding.py:ground_query` + `with_grounding_block` 把问题里的关键词锚定到本体概念（`GroundedConcept`）供检索提示；`schema_alignment.py:align_tables_with_ontology` 用于对齐关系表结构字段。

## 3. 调用链

```
[记忆写入路径]
输入文本 → LLM 抽取候选 Graph (Nodes + Edges) & 文本 Chunks（同步进向量库，不受本体门控阻断）
  → construct_data_points_and_edges_with_ontology
      ├─ 若 ONTOLOGY_MODE=strict → ensure_ontology_usable_in_strict_mode（验证本体已解析且非空；空/损坏则中止）
      → canonicalize_extracted_graphs → _canonicalize_extracted_graph
           ├─ 用 RDFLibOntologyResolver.find_closest_match 比对节点名与本体类/实例表
           ├─ 匹配成功 → 规范化为本体实体 ID / 类型；strict 下未匹配节点被丢弃
           ├─ **不检查关系名是否合法，不检查 domain/range/cardinality/disjointWith**
           └─ add_ontology_data_points_and_edges → 写入图存储与邻域子图（get_subgraph）

[记忆读取路径]
用户 Query
  → query_grounding.py:ground_query (用概念词表提取 GroundedConcept)
  → with_grounding_block（把锚定概念拼进查询上下文或检索引导）
```

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据（判据来自本体，不是模型自评） | **部分成立（仅限实体名归属词表，不含约束公理）** | `find_closest_match` 核对类或实例词表；不核关系语义与 SHACL/OWL 逻辑限制 |
| 有阻断能力（违反可剪动作/拒输出/阻落盘） | **半成立（仅剪图节点，不阻向量块与边关系）** | `strict` 丢弃无对应词表的图节点，但无效边名称与原文本 chunks 照样落盘检索 |
| 位置明确（能指到回路某一时刻） | **成立** | 记忆构建入图前（`memory` 写入对齐位置）+ 查询检索前（`read-path` 概念接地提示） |
| 对应六时刻或轴外位置 | **`memory`**（写入实体锚定） | `re-04-state/memory` 核心真实工程样例 |
| 执行形态 | **`engine`（仅做词表锚定+邻域展开，非逻辑推理校验器）** | `RDFLibOntologyResolver` 跑解析与查询邻域，但不跑逻辑一致性校验 |

## 5. 证据与最小复现

- **已有测试集**：`cognee-mcp/tests/test_remember_ontology.py`（检验 multipart 上传本体、session 拦截规则、MCP 转发路径）。
- **代码审计发现**（`已核`）：
  1. `ensure_ontology_usable_in_strict_mode` 防住了「开了 strict 却没载入有效本体」的空跑；
  2. `_canonicalize_extracted_graph` 只看节点能否在类或实例集合里匹配（**`class OR individual`**），对关系名无检查，也无 OWL domain/range 或 SHACL 校验；
  3. 文本 Chunk 照旧留存向量库（即严格模式防不了未在本体内定义的关系陈述或文本块在混合检索中被召回）。
- **本地未跑通**：全套需要 Neo4j/LanceDB/Kuzu 等存储环境，**运行耗时与实测误差率标 `未测`**。

## 6. 不能证明什么

- **开了 `ONTOLOGY_MODE=strict` ≠ 记忆库满足业务约束**：如果你期望本体拦截「A 员工不能同时有两个冲突部门归属」或「价格属性不能连到人名上」，`cognee` 的严格模式**根本不查这些**（必须外接 `pySHACL` 等判定器）。
- **图上过滤掉了废节点 ≠ RAG 回答不会幻觉**：原生文本块已在向量库里，只要检索阶段召回文本 chunk，未经过本体校验的陈旧或非法关系描述依旧能直接进 LLM 上下文。

## 7. 与论文/开源 digest 对照

| digest | 机制 | 代码里对应 | 缺什么 |
|---|---|---|---|
| [FIRME digest](../../papers/2610.40482-firme/digest.md) | 跨期 Registry + 互证条件（明确主张本体只做对齐锚定、不做推理） | `_canonicalize_extracted_graph` 与 `find_closest_match` 做的是同类实体的跨文档归一化 | 缺失 FIRME 的跨期历史衰减状态机与双模态互证审计字段（如 merge precision / MMR 拆报指标） |
| [Same Context digest](../../papers/2610.20959-same-context-data-agents/digest.md) | 静态语义层在记忆与检索间防止长循环失忆 | `query_grounding.py:ground_query` / `with_grounding_block` 提供检索语义提示 | 没有把本体契约锚定在工作记忆压缩豁免槽（属于记忆侧而非会话压缩框设计） |
| [pySHACL digest](../rdflib-pyshacl/digest.md) | 全套 W3C SHACL 形状、基数与类型约束执行 | 无；两者属于互补关系 | 缺少入图前的形状约束验证门（`conforms`） |

## 8. 接线契约

| 字段 | 契约说明 |
|---|---|
| **输入契约** | 文档/事件文本流 + RDF/OWL 本体文件（需可通过 `detect_rdf_format` 识别）；`ONTOLOGY_MODE` 开关 |
| **输出契约** | 写入侧：经过节点 ID 规范化的图节点/边（strict 下剪除未命中类/实例表节点）+ 无条件写入的向量 chunks；读取侧：`GroundedConcept` 上下文拼装块 |
| **幂等与版本** | 文本近似匹配（`find_closest_match`）受当前导入本体词汇表与嵌入/相似度阈值影响；升级本体词表或重命名类后，旧图实体 ID 与新抽取实体可能发生分裂或错并，需重跑对齐 |
| **失败语义归谁** | **Strict 加载失败时 Fail-Closed**（`ensure_ontology_usable_in_strict_mode` 拒绝缺失或空本体）；**语义公理违反及 Chunk 泄露归调用方责任**（组件默认放行未知关系边及原生 chunk） |
| **无法测的量级** | `未测`：超万类大型本体下 `build_lookup` / `find_closest_match` 构图耗时与模糊匹配假阳性率 |

## 9. 代码地图

见同目录 [code-map.md](./code-map.md)。

## 10. 下一步

- 记入 `10_topics/re-04-state/claims.md` 为 `04-L9`（主流开源记忆引擎 `cognee` 的 `strict` 本体模式实为「实体词表锚定 + 图节点过滤」，不含 domain/range/公理检查也不拦截向量块，验证「记忆里的本体默认起对齐作用」同时警示名称幻觉），并同 `FIRME`（`2610.40482`）、`2610.20959`、`2610.11768` 共锚 `E-36`（静态投影与记忆锚定的能力边界）及 `E-20`（`engine` 内部语义分化）。
- 若要强化入库质量：在 `add_ontology_data_points_and_edges` 前接入 `pySHACL` 做实体级基数/必填字段门控（三态封装）。
