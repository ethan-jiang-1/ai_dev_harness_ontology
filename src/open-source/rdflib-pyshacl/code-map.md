---
status: seed
updated: 2026-11-14
repo: RDFLib/pySHACL
commit: df57bd4390bd397811d7c2d3b7cf0e49cd21c189
---

# RDFLib/pySHACL · 代码地图

> 只做定位：文件 / 符号 / 谁调用谁。**不贴代码、不写判断**；判断在 `digest.md`。
> 不写行号，以 `路径:符号` 为锚。

## 入口

| 入口 | 形态 | 说明 |
|---|---|---|
| `pyshacl/validator.py:Validator` | library 核心类 | 封装校验配置、双图/三图加载、预推理调度与报告生成 |
| `pyshacl/validator.py:Validator.run` | library 主方法 | 串联 `mix_in_ontology`、`_run_pre_inference`、`make_executor` 产出结果 |

## 本体相关文件

| 文件 | 符号 | 作用 | 被谁调用 |
|---|---|---|---|
| `pyshacl/validator.py` | `Validator.mix_in_ontology` | 调用 `mix_graphs`/`inoculate` 把 `ont_graph` 注入临时数据图 | `Validator.run` |
| `pyshacl/validator.py` | `Validator.make_executor` | 组装执行参数（`advanced_mode`、`sparql_mode`、`focus_nodes` 等）创建 `SHACLExecutor` | `Validator.run` |
| `pyshacl/validator.py` | `Validator.create_validation_report` | 汇总 `ValidationResult` 三元组为标准 W3C 报告图与可读文本 | `Validator.run` |
| `pyshacl/validator.py` | `assign_baked_in` | 管理预置本体/元形状图资源 | 内部初始化 |
| `pyshacl/rules/__init__.py` | `gather_rules`, `apply_rules` | 在 `advanced_mode` 下收集并执行 SHACL-AF 推导规则（`SPARQLRule`/`TripleRule`） | `SHACLExecutor` |
| `pyshacl/extras/js/rules.py` | `JSRule` | 支持 SHACL-JS 脚本规则扩展执行 | `gather_rules` / `apply_rules` |

## 调用链

```
(data_graph, shacl_graph, ont_graph)
  → Validator.run
    → mix_in_ontology (inoculate / mix_graphs)
    → _run_pre_inference (RDFS / OWLRL 可选)
    → gather_rules / apply_rules (SHACL-AF 可选)
    → make_executor → SHACLExecutor 逐 Shape 求值
  → create_validation_report
  → (conforms: bool, results_graph, results_text)
```

## 测试与示例

| 路径 | 覆盖什么 | 怎么跑 |
|---|---|---|
| `test/test_sht_validate.py` | W3C 官方 SHACL Test Suite 一致性测试 | `pytest test/test_sht_validate.py`（未运行） |
| `test/test_dash_validate.py` | DASH 扩展规范测试 | `pytest test/test_dash_validate.py`（未运行） |
| `test/test_oxigraph_parity.py` | 与 Oxigraph 后端对齐性校验 | `pytest test/test_oxigraph_parity.py`（未运行） |

## 未定位

- 不同大图规模下各 `inference` 模式与 `iterate_rules` 的内存/耗时基准测试未在本地实测（`未测`）。
