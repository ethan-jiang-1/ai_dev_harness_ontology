---
status: draft
updated: 2026-11-14
quality: A
based_on: card.md
commit: 16c9f3d61f3ec5cb2108bb51053a7c61083edae3
claims: [03-L18, E-21]
---

# sib-swiss/sparql-llm：把 VoID 元数据编译成前缀与谓词字典，在 SPARQL 执行前做读路径校验与错误回传

> **自包含**：不假设读者读过 README、card 或论文。所有结论限已读源码文件，**未跑本地单测**（标 `未测`）。
> **证据等级**：本卡基于一手代码阅读（`已核`），未运行实验（不标 `已证`）。

## 0. 三句话

1. **它是什么**：`sib-swiss/sparql-llm` 是 SIB 瑞士生物信息学研究所开发的 SPARQL 智能体基础设施（服务生产环境 `expasy.org/chat`），提供面向多端点的 MCP 工具、示例检索与 SPARQL 校验循环。
2. **本体怎么被用**：**编译执行（`compiled`）**。它不在运行时跑重型 OWL 推理器，而是把目标端点的 VoID 描述图预先编译成类/谓词分区字典和 ShEx 描述（`SparqlVoidShapesLoader`），在模型生成 SPARQL 后、发送给图数据库前执行前缀补全与结构/词表校验，出错则把可修复错误信息回喂模型。
3. **证据到哪**：`validate_sparql_with_void`、`validate_output`、`SparqlVoidShapesLoader` 与 `mcp_server.py` 主链已通读（`已核`）；拥有生产部署身份及 `tests/test_components.py`、`tests/test_mcp_routes.py` 测试集，但本仓未在本地环境运行测试（运行耗材/端点延迟为 `未测`）。

## 1. 项目与维护状态

- 仓库：`sib-swiss/sparql-llm`，`MIT` 协议，pin `16c9f3d61f3ec5cb2108bb51053a7c61083edae3`。
- 活跃度：4 位核心贡献者，`last_push: 2026-11-05`，134 stars；与生产端点 `expasy.org/chat` 及 TEXT2SPARQL 2026 #1 结果对应，符合 CHARTER §4 I2/I3 多维高影响准入。
- 定位差异：和 `ontop`（SQL 重写型 OBDA）不同，`sparql-llm` 面向原生 RDF/SPARQL 端点，解决 LLM 编造 URI、遗漏 `PREFIX` 或误用谓词方向等「读路径查询生成」常见问题。

## 2. 本体在哪

- **来源与格式**：不依赖手写 OWL TBox 文件，而是读取目标 SPARQL 端点暴露的 **VoID（Vocabulary of Interlinked Datasets）** 元数据图，配合 curated query examples 语料。
- **提取与编译组件**：
  - `src/sparql_llm/loaders/sparql_void_shapes_loader.py:SparqlVoidShapesLoader`：拉取端点 `classPartition` 与 `propertyPartition`，由 `get_shex_dict_from_void` 与 `get_shex_from_void` 转换为紧凑的人读/机检 ShEx 形态字典。
  - `src/sparql_llm/loaders/sparql_examples_loader.py:SparqlExamplesLoader`：加载历史高可信查询例子，构成 `QueryExample` 与 `ClassSchema` 供向量/关键词检索（`src/sparql_llm/mcp_server.py:search_docs`）。
- **变更流程**：目标端点更新 VoID 元数据后需重新加载构建检索/校验字典；代码中未见对 VoID 快照版本哈希的强校验机制（若端点 schema 与本地缓存漂移，需外部重建索引）。

## 3. 调用链

```
用户问题
  → src/sparql_llm/mcp_server.py:search_docs（检索相似 QueryExample 与 VoID ClassSchema 注入上下文）
  → LLM 生成带 SPARQL 代码块的回复
  → src/sparql_llm/agent/nodes/validation.py:validate_output
      → src/sparql_llm/validate_sparql.py:extract_sparql_queries（提取代码块中的查询）
      → src/sparql_llm/validate_sparql.py:validate_sparql_in_msg
          → add_missing_prefixes（按端点 prefix registry 补齐缺失 PREFIX）
          → sparql_query_to_dict（静态解析查询三元组模式与变量绑定）
          → validate_sparql_with_void / validate_sparql（核对三元组里的类与谓词是否存在于 VoID 分区及允许出边中）
          → 返回 QueryValidationOutput（含 valid 标记、补全后 SPARQL、缺失/非法词表误差清单）
  → 若存在错误 → 返回误差反馈给 LLM 节点重试重写（读路径阻断并发还修正信号）
  → 若通过 → 交由调用方或下游查询执行工具发送到 SPARQL 端点
```

- **失败降级**：未通过 VoID 词表校验时，`validate_output` 不直接把非法查询发给后端，而是构造误差消息触发多轮改写；若目标端点没有 VoID 分区描述，字典为空时仅能退化到基础语法与前缀检查。

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据（判据来自本体，不是模型自评） | **成立** | 判据来自目标端点 VoID 的类-谓词分区字典与前缀注册表（`validate_sparql_with_void`） |
| 有阻断能力（违反可剪动作/拒输出/阻落盘） | **成立** | 拦截幻觉前缀、非法谓词或违背类分区的 SPARQL，阻止其发往后端并发出修复反馈（`validate_output`） |
| 位置明确（能指到回路某一时刻） | **成立** | 位于 LLM 产出 SPARQL 之后、发送给端点查询之前的**读路径门控** |
| 对应六时刻或轴外位置 | **`read-path`（轴外，读路径查询门控）** | 同 `trustgraph` 的策略过滤同在 `read-path` 轴外位置，但职责是查询正确性而非隐私权限 |
| 执行形态 | **`compiled`** | VoID 图经 `SparqlVoidShapesLoader` 编译为静态 dict / ShEx 视图后直接查表比对，不运行 OWL 推理机 |

## 5. 证据与最小复现

- **已有测试集**：仓库含 `tests/test_components.py`、`tests/test_mcp_routes.py`。
- **本地运行情况**：`reading: 已读代码`，未跑通本地 pytest（缺失全套线上环境及实时 VoID 测试端点），延迟、吞吐及误拒率均为 `未测`。
- **可撑什么 / 不能撑什么**：
  - 可撑：证明存在把 VoID 元数据**编译成读写前缀补全+谓词可达性前置校验**的成熟开源工程实现，支撑 `E-21` 在 Text2SPARQL 路线对比中补充「VoID 编译门控」生产锚点。
  - 不能撑：不证明其在无 VoID 图的私有图谱上有效；不证明多轮修复后的端到端任务准确率提升幅度（缺乏独立消融基准测量数据在手）；不承担权限/隐私拦截（`read-path` 职责分离）。

## 6. 不能证明什么

- **离线/静态词表匹配 ≠ 查询语义正确**：VoID 只验证「这个类可能有哪些谓词」，不保证 LLM 没把条件方向写反、没漏掉 `FILTER` 或没理解业务口径。
- **自动补前缀 ≠ 不越权**：`add_missing_prefixes` 若多词表同前缀冲突仍受前缀表优先级约束；且完全不包含访问控制规则。
- **服务生物信息端点成功 ≠ 通用企业数据库即插即用**：`expasy.org` 本身有维护良好的 VoID 与示例库，缺少 VoID 元数据的普通企业库不具备相同前提。

## 7. 与论文 digest 对照

| digest | 机制 | 代码里对应 | 缺什么 |
|---|---|---|---|
| [GGC digest](../../papers/2607.28082-ggc/digest.md) | 仅触发式 gate 对可疑结果纠错（不依赖外部 schema 前置校验） | `validate_output` / `validate_sparql_with_void` 是**无条件先跑编译字典校验** | `sparql-llm` 未实现 GGC 的「只对低置信输出抽查以省 45% 时钟延迟」触发策略；反过来 GGC 也没利用现成 VoID 做零延迟前置拼写拦截 |

## 8. 接线契约

| 字段 | 契约说明 |
|---|---|
| **输入契约** | 目标端点 URL（需暴露标准 VoID 三元组及示例库）+ LLM 原始输出消息字符串 / SPARQL 查询文本 + 前缀配置 |
| **输出契约** | `QueryValidationOutput` 结构化对象：校验通过布尔状态、自动补缀后的 SPARQL 文本、按三元组/前缀拆分的错误诊断列表（无三态 `undetermined`，未配置 VoID 时校验覆盖缩窄，调用方需自行区分「无 VoID 跳过」与「schema 完全匹配」） |
| **幂等与版本** | 纯读无状态校验（`validate_sparql_with_void` 幂等）；VoID 字典建索随外部端点变动刷新，目前无内在版本哈希校验机制，schema 变更时需触发外置索引重载 |
| **失败语义归谁** | VoID 缺失或语义错漏但词表合法归调用方/端点数据维护；语法或可检测词表错误由 `validate_output` 返回结构化反馈归还 Agent 回路重生成（默认拦截发往端点） |
| **无法测的量级** | `未测`：超大型本体（>10k classes）下的 VoID 加载内存、端到端平均重试轮次与查询延迟开销 |

## 9. 代码地图

见同目录 [code-map.md](./code-map.md)。

## 10. 下一步

- 回写 `10_topics/re-03-knowledge/claims.md` 记为 `03-L18`（VoID 编译校验的读路径实现特征与缺口），并补强 `E-21` 的 `admitted` 开源锚点（使 `re-03-knowledge/querying` 在清源后重新具备论文 + 生产级代码的双独立支撑）。
- 若需仓库外验证：可在本地构造缺前缀/错谓词 SPARQL 样例单跑 `validate_sparql_with_void` 验证零成本拦截率与误报率。
