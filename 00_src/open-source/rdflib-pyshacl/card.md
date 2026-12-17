---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2+I3: RDFLib 官方 W3C SHACL 参考校验器；semantica、NL2SHACL-Bench 核心依赖；11+ 贡献者、374 stars"
liveness: last_push 2026-10-28
provenance_type: foundation
repo: RDFLib/pySHACL
url: https://github.com/RDFLib/pySHACL
commit: df57bd4390bd397811d7c2d3b7cf0e49cd21c189
release:
license: Apache-2.0
scan_date: 2026-11-14
stars_at_scan: 374
last_push: 2026-10-28
ontology_role: core
seam: checker
execution_form: engine
evidence_role: execution-test
home: 10_topics/re-02-judgment
subtopic: checker
also_supports: []
updates:
  - 10_topics/re-02-judgment/claims.md
  - 10_topics/re-02-judgment/sources.md
  - 10_topics/re-02-judgment/checker/README.md
  - 10_topics/conclusions.md
---

# RDFLib/pySHACL · 来源卡

> **这是来源卡，不是消化正文。** 调用链、执行引擎语义与接线契约在同目录 `digest.md`；符号索引在 `code-map.md`。

## 一句话

RDFLib 生态的 W3C SHACL（Core + SHACL-AF Rules + SHACL-JS）参考执行引擎；被 `semantica`、`NL2SHACL-Bench` 等大量 Python 本体与数据门控项目作为底层决定性验证核心。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | 运行时由调用方传入双/三图：`shacl_graph`（SHACL 规则/形状）、`ont_graph`（可选额外 RDFS/OWL 公理）、`data_graph`（待检实例数据）；代码在 `pyshacl/validator.py` |
| 格式 | RDF/SHACL（Turtle/JSON-LD/N-Triples 等 `rdflib` 支持格式），支持 SHACL-AF 规则扩展（`pyshacl/rules/__init__.py`）及可选 JS 扩展（`pyshacl/extras/js/rules.py`） |
| 谁生成、谁加载 | 外部工单/本体管线提供 `shacl_graph` 与 `ont_graph`；`Validator.__init__` 规范化加载，`Validator.mix_in_ontology` 可选把 `ont_graph` 混合注入（`inoculate`）进临时数据图 |
| 是否版本化 / 可回滚 | 引擎本身无状态；版本与快照全靠调用方自行 pin 输入图 URI 或 git SHA |

## 调用点

- 入口（文件:符号）：`pyshacl/validator.py:Validator`、`Validator.run`、`Validator.mix_in_ontology`、`Validator.make_executor`、`Validator.create_validation_report`；规则包在 `pyshacl/rules/__init__.py:gather_rules`、`apply_rules`；JS 规则在 `pyshacl/extras/js/rules.py:JSRule`
- 本体在哪一步被读入：在 `Validator.run` 第一步检查是否传入 `ont_graph`，通过 `mix_in_ontology()` 复制/接种（`inoculate`）到临时 `datagraph`，再执行可选 `pre_inference`（RDFS/OWLRL 展开），最后交给 `make_executor()` 逐个 Shape 遍历约束。
- 输入 / 输出：`(data_graph, shacl_graph, ont_graph)` → `(conforms: bool, results_graph: Graph, results_text: str)`。
- 失败时降级（拒绝 / 重试 / 忽略）：不自带「空 target 判定为 undetermined」的三态语义——若所有 Shape 的 target 匹配 `0` 个节点，`conforms` 仍返回 `True`；SHACL-AF 语法或扩展配置缺失会抛出运行时异常，需由调用外层封装成 fail-closed 与三态报告。

## 证据入口

- tests：`test/test_sht_validate.py`（W3C SHACL 官方一致性套件）、`test/test_dash_validate.py`、`test/test_oxigraph_parity.py`（已验证测试文件存在；本地缺少 pytest/oxigraph 完整依赖未运行，`reading: 已读代码`）
- benchmark：W3C SHACL Core/SPARQL 标准兼容测试套件
- issue / 生产案例：作为基础依赖服务 `semantica` 与学术评测基线 `NL2SHACL-Bench` 等大量数据校验栈
- 能否最小复现（命令 + 期望结果）：`pytest test/test_sht_validate.py`（本仓未执行）

## 与哪篇 digest 对照

| 论文/开源 digest | 机制 | 这里对应 / 缺失 |
|---|---|---|
| [semantica digest](../semantica-agi-semantica/digest.md) | 把 SHACL 当引擎依赖包装验证流程 | `pyshacl` 就是底层执行核心 |
| [NL2SHACL-Bench](../../papers/2608.07530-nl2shacl-bench/digest.md) | 评测模型自动写的 SHACL 语义是否真成立 | 暴露 `pySHACL` 遇到非标词 `sh:condition` 时若未先过元形状 `SHACL-SHACL` 验证会静默返回 `conforms=True` 的隐形漏洞 |
| [trustgraph digest](../trustgraph-ai-trustgraph/digest.md) | 自研单批流式 SHACL-AF 过滤 | `pySHACL` 是全量/图内批量引擎，面向结构输出检验（`checker`），不做流式多租户读写隔离 |

## 局限

- **两态返回值陷阱**：`conforms=True` 既可能表示「全合规」，也可能表示「Shape target 没匹配到任何节点（`targeted=0`）」或「LLM 写了标准里不存在的谓词属性被跳过」。
- **无内建运行时写门控语义**：只汇报 `(conforms, vg, v_text)`，是否拦截或回滚全靠外层 harness。
- **未在本地跑通单测**：W3C 一致性测例在大图下的性能延迟标 `未测`。

## 待办

- [x] pin commit（`df57bd4390bd`）
- [x] 核实 `Validator.run`、`mix_in_ontology`、`gather_rules`/`apply_rules` 与 `JSRule`
- [ ] 在独立环境中跑通 `test/test_sht_validate.py` 验证 W3C 套件耗时与内存开销
- [x] 已完成 `code-map.md` 与 `digest.md`
