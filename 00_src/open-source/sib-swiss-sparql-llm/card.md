---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2+I3: SIB Swiss Institute of Bioinformatics 生产端点（expasy.org/chat）；TEXT2SPARQL 2026 #1；4 贡献者、134 stars"
liveness: last_push 2026-11-05
provenance_type: academic
repo: sib-swiss/sparql-llm
url: https://github.com/sib-swiss/sparql-llm
commit: 16c9f3d61f3ec5cb2108bb51053a7c61083edae3
release:
license: MIT
scan_date: 2026-11-14
stars_at_scan: 134
last_push: 2026-11-05
ontology_role: core
seam: read-path
execution_form: compiled
evidence_role: execution-test
home: 10_topics/re-03-knowledge
subtopic: querying
also_supports: []
updates:
  - 10_topics/re-03-knowledge/claims.md
  - 10_topics/re-03-knowledge/sources.md
  - 10_topics/re-03-knowledge/querying/README.md
  - 10_topics/conclusions.md
---

# sib-swiss/sparql-llm · 来源卡

> **这是来源卡，不是消化正文。** 调用链、执行形态定级与接线契约在同目录 `digest.md`；符号索引在 `code-map.md`。

## 一句话

面向真实生物信息 SPARQL 端点的 LLM 检索与生成校验库（SIB 瑞士生物信息学研究所，`expasy.org/chat` 生产使用），把端点 VoID 元数据编译成类/谓词与前缀表，在返回/执行前校验模型生成的 SPARQL 并回传结构化报错驱动自修。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | 运行时从目标 SPARQL 端点的 VoID 描述图与 ShEx/example 三元组动态加载：`src/sparql_llm/loaders/sparql_void_shapes_loader.py`、`src/sparql_llm/loaders/sparql_examples_loader.py` |
| 格式 | RDF/VoID（`void:classPartition` / `void:propertyPartition`）、ShEx 文本（`get_shex_from_void`）、SPARQL 示例三元组 |
| 谁生成、谁加载 | 端点维护方发布 VoID/ShEx 与 curated examples；`SparqlVoidShapesLoader` 与 `SparqlExamplesLoader` 加载进内存与向量检索索引 |
| 是否版本化 / 可回滚 | 跟随目标端点 VoID/示例快照刷新，代码中无本地 schema lock / 回滚机制（未定位本地快照 pin） |

## 调用点

- 入口（文件:符号）：
  - MCP 服务入口：`src/sparql_llm/mcp_server.py:get_mcp_app` / `search_docs`
  - 校验核心：`src/sparql_llm/validate_sparql.py:validate_sparql_with_void`、`validate_sparql`、`validate_sparql_in_msg`
  - Agent 校验节点：`src/sparql_llm/agent/nodes/validation.py:validate_output`
- 本体在哪一步被读入：启动建索阶段由 `SparqlVoidShapesLoader` 读取 VoID 转出 `shex_dict`（`get_shex_dict_from_void`）和类结构 `ClassSchema` 供检索与校验使用；生成后由 `validate_sparql_with_void` / `validate_output` 对照端点 class/property 字典检查模型产出的 SPARQL。
- 输入 / 输出：原始 LLM 输出文本或 SPARQL 字符串 + 端点 VoID dict/prefixes → `QueryValidationOutput`（缺前缀自动补全 `add_missing_prefixes`、未知谓词/不可达路径报错或通过）。
- 失败时降级（拒绝 / 重试 / 忽略）：校验发现未知类/属性或路径不匹配时返回可读错误提示回 agent 节点触发重写；缺前缀可尝试自动补全；若端点未暴露 VoID 描述则静态 schema 检查覆盖退化（依赖调用方是否配置）。

## 证据入口

- tests：`tests/test_components.py`、`tests/test_mcp_routes.py`（已检查文件存在；本地无完整测试环境未跑通，`reading: 已读代码`）
- benchmark：公开宣布获 TEXT2SPARQL 2026 第一名（详情待核论文/官方报告原文）
- issue / 生产案例：支撑 SIB `expasy.org/chat`（UniProt/OMA 等生物知识图谱生产问答）
- 能否最小复现（命令 + 期望结果）：`pytest tests/test_components.py`（需联网/依赖齐备，本仓未执行）

## 与哪篇 digest 对照

| 论文 digest | 机制 | 这里对应 / 缺失 |
|---|---|---|
| [GGC digest](../../papers/2607.28082-ggc/digest.md) | 仅触发式 SPARQL 纠错 gate，无静态端点 VoID schema 检查 | `sparql-llm` 直接按 VoID 编译字典在读路径前置拦错写查询，补齐 GGC 缺的生产级静态验证半边 |

## 局限

- **只管读路径 SPARQL 质量，不管权限与写操作**：VoID 校验防止「幻觉类/属性、错误方向边」，但完全不处理行级/节点级访问控制。
- **前提强依赖端点先发布规范 VoID 描述**：老旧或私有图库若无 `classPartition`/`propertyPartition`，`validate_sparql_with_void` 检查退化为纯语法与前缀补全。
- **本次未跑本地单测**，运行延迟与大规模 VoID（数千类）下的内存占用标 `未测`。

## 待办

- [x] pin commit（`16c9f3d61f3e`）
- [x] 定位 VoID 加载与 `validate_sparql_with_void` 调用链
- [ ] 在独立虚拟环境跑 `tests/test_components.py`（记录延迟与通过率）
- [x] 已完成 `code-map.md` 与 `digest.md`
