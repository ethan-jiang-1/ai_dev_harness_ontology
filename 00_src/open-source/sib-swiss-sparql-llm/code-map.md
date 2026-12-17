---
status: seed
updated: 2026-11-14
repo: sib-swiss/sparql-llm
commit: 16c9f3d61f3ec5cb2108bb51053a7c61083edae3
---

# sib-swiss/sparql-llm · 代码地图

> 只做定位：文件 / 符号 / 谁调用谁。**不贴代码、不写判断**；判断在 `digest.md`。
> 不写行号，以 `路径:符号` 为锚。

## 入口

| 入口 | 形态 | 说明 |
|---|---|---|
| `src/sparql_llm/mcp_server.py:get_mcp_app` | MCP server | 向外部 agent 暴露端点检索（`search_docs`）与辅助工具 |
| `src/sparql_llm/agent/nodes/validation.py:validate_output` | Agent 图节点 | 在执行查询前校验 LLM 回复中的所有 SPARQL 代码块 |
| `src/sparql_llm/validate_sparql.py:validate_sparql_with_void` | library 函数 | 核心 VoID 结构校验入口 |

## 本体相关文件

| 文件 | 符号 | 作用 | 被谁调用 |
|---|---|---|---|
| `src/sparql_llm/loaders/sparql_void_shapes_loader.py` | `SparqlVoidShapesLoader` | 从端点拉取 VoID 分区信息 | 索引构建 / `mcp_server.py` |
| `src/sparql_llm/loaders/sparql_void_shapes_loader.py` | `get_shex_dict_from_void`, `get_shex_from_void` | 把 VoID 转换为 ShEx 形状与分区字典 | `SparqlVoidShapesLoader` |
| `src/sparql_llm/loaders/sparql_examples_loader.py` | `SparqlExamplesLoader` | 提取示例查询 `QueryExample` 与类清单 | 检索索引构建 |
| `src/sparql_llm/mcp_server.py` | `search_docs`, `QueryExample`, `ClassSchema` | 面向模型上下文检索相关类与范例 | MCP 客户端 |
| `src/sparql_llm/validate_sparql.py` | `extract_sparql_queries`, `add_missing_prefixes`, `sparql_query_to_dict` | 提取、自动补齐前缀并解析查询结构 | `validate_sparql_in_msg` |
| `src/sparql_llm/validate_sparql.py` | `validate_sparql`, `validate_sparql_with_void`, `QueryValidationOutput` | 执行词表与类-谓词合法性检查，产出结构化校验报告 | `validate_sparql_in_msg`, `validate_output` |
| `src/sparql_llm/agent/nodes/validation.py` | `validate_output` | 封装错误回传并在代理流中阻止不合法 SPARQL 直接下发 | Agent 执行状态机 |

## 调用链

```
LLM output
  → validation.py:validate_output
    → validate_sparql.py:extract_sparql_queries
    → validate_sparql.py:validate_sparql_in_msg
        → add_missing_prefixes
        → sparql_query_to_dict
        → validate_sparql_with_void (VoID 字典比对)
        → QueryValidationOutput (合法 query 或错误列表)
```

## 测试与示例

| 路径 | 覆盖什么 | 怎么跑 |
|---|---|---|
| `tests/test_components.py` | Loader、解析及校验核心逻辑 | `pytest tests/test_components.py`（未运行） |
| `tests/test_mcp_routes.py` | MCP HTTP/SSE 路由与文档搜索工具 | `pytest tests/test_mcp_routes.py`（未运行） |

## 未定位

- `expasy.org/chat` 生产端 VoID 元数据自动发布管线与定期重建索引运维脚本位于下游仓库或端点部署侧，不在本仓中。
