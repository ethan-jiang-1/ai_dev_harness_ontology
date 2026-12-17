---
status: draft
updated: 2026-11-14
quality: A
based_on: card.md
commit: df57bd4390bd397811d7c2d3b7cf0e49cd21c189
claims: [02-L13, E-20, E-25, E-27]
---

# RDFLib/pySHACL：W3C SHACL 参考执行引擎——决定性检验可靠，但两态输出会把「未命中/伪词表」折叠成合规

> **自包含**：不假设读者读过 README、card 或论文。结论基于已核源码阅读；**本地未跑单测**（规模性能标 `未测`）。
> **证据等级**：代码结构与路径 `已核`；本地复现与延迟测量 `未测`。

## 0. 三句话

1. **它是什么**：`RDFLib/pySHACL` 是 Python 生态事实标准的 W3C SHACL 参考验证引擎，实现了 Core 约束、SHACL-SPARQL、SHACL-AF 规则推导（`gather_rules` / `apply_rules`）及实验性 JS 规则（`JSRule`）。
2. **本体怎么被用**：**确定性引擎执行（`engine`）**。支持在检验前把外部 `ont_graph`（OWL/RDFS 分类体系）通过 `Validator.mix_in_ontology` 接种进数据图副本，再做可选预推理（OWLRL/RDFS）与全图 SHACL Shape 约束遍历求值，产出标准 W3C 报告图。
3. **证据到哪**：`Validator.run`、`mix_in_ontology`、`make_executor`、`create_validation_report` 与 `rules` 模块已代码核验（`已核`）；仓库内含 `test_sht_validate.py` 等 W3C 一致性测试套件（因本机缺依赖未运行）。**其最大工程警示已与 `NL2SHACL-Bench`（`2608.07530`）互相印证：原生态仅返两态 `conforms: bool`，会把「Shape 没打中任何数据节点」或「非法/自定义 `sh:` 谓词被静默跳过」一律报告为 `True`（过检）**。

## 1. 项目与维护状态

- 仓库：`RDFLib/pySHACL`，`Apache-2.0`，pin `df57bd4390bd397811d7c2d3b7cf0e49cd21c189`。
- 活跃度：11+ 位活跃贡献者，374 stars，`last_push: 2026-10-28`，属 Foundation/生态核心基座设施。
- 定位：不内置 LLM 调用或代理循环，专门给 `re-02-judgment/checker`、RAG 数据入库门或自动化生成套件（如 `semantica`、`NL2SHACL-Bench`）充当底层**确定性裁判发动机**。

## 2. 本体在哪

- **双源分离设计**：引擎把待检实例（`data_graph`）、形状约束（`shacl_graph`）和背景术语本体（`ont_graph`）清晰拆成三路图输入。
- **如何发生作用**：
  1. `pyshacl/validator.py:Validator.mix_in_ontology`：若传入 `ont_graph`，根据配置决定直接就地改写或克隆 `data_graph` 后用 `inoculate` 把类的层级公理混入临时图，以免污染原始输入。
  2. `Validator.run`：紧接着依据 `inference` 参数跑可选 `_run_pre_inference`（让 `rdfs:subClassOf` 等父类约束能传给子类节点）。
  3. 之后进入主验证与（`advanced=True` 时的）`pyshacl/rules/__init__.py:gather_rules` + `apply_rules` 规则推演阶段。

## 3. 调用链

```
外部调用（data_graph, shacl_graph, ont_graph, options）
  → pyshacl/validator.py:Validator.run
      ├─ 若 ont_graph 非空 → mix_in_ontology()（克隆 data_graph 并 inoculate 本体定义）
      ├─ 若 inference != 'none' 且非 remote sparql_mode → _run_pre_inference（RDFS/OWLRL 展开）
      ├─ 可选 advanced 模式 → pyshacl/rules/__init__.py:gather_rules / apply_rules（含 JSRule/SPARQLRule 迭代推断新三元组）
      └─ make_executor() → 构造 SHACLExecutor 逐 Shape 求值所有约束组件
  → pyshacl/validator.py:create_validation_report
  → 输出 (conforms: bool, results_graph: Graph, results_text: str)
```

- **失败路径关键点**：
  - 当传入 `sparql_mode=True` 同时设置预推理选项时，抛出 `ReportableRuntimeError` 显式拒绝（不可在远程图端点上静默降级）。
  - 但当 `shacl_graph` 中的 `sh:targetClass` 在 `data_graph` 里匹配到 0 个实例，或 Shape 含未知的扩展属性（未过元数据检验时）时，引擎按 W3C 规范视为「无违规触发」，直接返回 `conforms=True`。

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据（判据来自本体，不是模型自评） | **成立** | W3C SHACL `shacl_graph` + 可选 `ont_graph` |
| 有阻断能力（违反可剪动作/拒输出/阻落盘） | **有条件成立（给信号不自作主张）** | 输出强确定性的 `conforms=False` 与精确到节点/谓词的 `ValidationReport`，供调用 harness 决定阻断或返工 |
| 位置明确（能指到回路某一时刻） | **成立** | `re-02-judgment/checker`（输出/数据落盘前的确定性裁判引擎） |
| 对应六时刻或轴外位置 | **`checker`** | 典型输出判定位置，补齐代码级「参考引擎行为」基准 |
| 执行形态 | **`engine`** | 完整图内存推理与约束遍历执行器（支持 SHACL Core / AF / JS / SPARQL 模式） |

## 5. 证据与最小复现

- **官方套组**：`test/test_sht_validate.py`（W3C SHACL Test Suite）、`test/test_dash_validate.py`、`test/test_oxigraph_parity.py`。
- **本地状态**：仅静态通读核验 `validator.py` 与规则调度链（`已核`），本仓未装完整 Python 依赖，**未运行测试套件**（测试耗时与大图扩展性能标 `未测`）。
- **可撑 / 不可撑**：
  - 可撑：提供最权威的 W3C SHACL 执行引擎语义锚点——**清晰证实「引擎忠于 W3C 两态规范 (`conforms=True/False`)」与「工程生产所需三态 (`pass/fail/undetermined`)」之间存在结构鸿沟**（直接支撑 `E-25`、`E-27`）。
  - 不可撑：不能代替针对特定领域本体编写负控制样本（negative control）；也不负责在百万节点规模下验证亚秒级在线闸门延迟。

## 6. 不能证明什么

- **`conforms=True` ≠ 安全/合规**：如果不先对 `shacl_graph` 跑元形状验证（`shacl-shacl` / 词表白名单），也不校验 `targeted_nodes > 0`，`pyshacl` 对「漏目标的废形状」或「LLM 编造的 `sh:if` 伪形状」都会微笑放行返回 `True`。
- **包含推理选项 ≠ 完全语义推理**：预推理仅覆盖选定的 RDFS/OWLRL 片段，并不支持任意算术/跨系统状态约束，且在 `sparql_mode=True` 远程模式下显式禁用。

## 7. 与论文/开源 digest 对照

| digest | 机制 | 代码里对应 | 缺什么 |
|---|---|---|---|
| [NL2SHACL-Bench](../../papers/2608.07530-nl2shacl-bench/digest.md) | `Spec-VR` + `Vocab-VR` + `LER` 评估 LLM 写的 SHACL | `pySHACL` 充当底层 `Validator` 执行器 | `pySHACL` 原生接口不直接向调用方汇总 `targeted_count` 或未知词表警告（需上层封装 `E-27` 的负控与三态检查） |
| [trustgraph](../trustgraph-ai-trustgraph/digest.md) | 流式批次 SHACL-AF 读路径过滤 | `pySHACL` 有 `gather_rules` / `apply_rules` 完整 SHACL-AF 实现 | 定位不同：`pySHACL` 为全量校验器，`trustgraph` 为省流式批次代价而自研轻量求值器并引入了 fail-open 缺口 |
| [output-validation](../../../10_topics/re-02-judgment/checker/output-validation.md) | 三态契约：`targeted=0` 必须是 `undetermined` | `Validator.create_validation_report` 输出规范 RDF 报告图 | 默认不输出 `targeted=0` 警告标记，需由上层检查结果集或构造正/负控制夹具补齐 |

## 8. 接线契约

| 字段 | 契约说明 |
|---|---|
| **输入契约** | `data_graph` + `shacl_graph` + 可选 `ont_graph`（均需合法 RDF 序列化或 `rdflib.Graph`）；若启用预推理 (`rdfs`/`owlrl`) 且图大，需控制图大小与推理范围；`sparql_mode` 下禁用 `inference` |
| **输出契约** | 三元组 `(conforms: bool, results_graph: Graph, results_text: str)`；**只有两态（Pass/Fail），无原生 `undetermined` 态**——`target=0` 或空形状均返回 `True`；需调用方外加 `shacl-shacl` 元检验 + `targeted>0` 门控避免「虚空通过」 |
| **幂等与版本** | 给定相同三图与 options 时完全确定幂等；`inplace=False` 时会克隆副本保证不污染调用方原始 `data_graph`；`shacl_graph` 升级或 `ont_graph` 改变时，同一数据可能翻转为违规 |
| **失败语义归谁** | 格式错误或远程模式开了推理会直接抛异常由调用方拦截（fail-closed）；但**靶点匹配 0 节点或非标 `sh:` 谓词导致的静默放行算调用方契约漏洞（本质上是配置态下的语义 fail-open）** |
| **无法测的量级** | `未测`：超十万三元组在启用 `owlrl` 预推理或 `iterate_rules=True` 下的延迟峰值与 OOM 阈值 |

## 9. 代码地图

见同目录 [code-map.md](./code-map.md)。

## 10. 下一步

- 记入 `10_topics/re-02-judgment/claims.md` 为 `02-L13`（SHACL 执行引擎虽能提供确定性校验语义，但原生两态契约会掩盖「`targeted=0`/自造伪词表」错误，必须与 `E-25`/`E-27` 三态外层包装成对使用），并互证 `E-20` 与 `2608.07530`。
- 若做仓库外验证：构造 1 条带 `sh:condition` 的非法 SHACL + 1 条无匹配实例的合法 SHACL 验证 `Validator.run` 默认返回值与元校验差距。
