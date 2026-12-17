---
status: draft
updated: 2026-11-14
quality: B
based_on: card.md
commit: 6687b48bd2c81eda369f224598061f87dce0d425
claims:
  - re-02-judgment/claims
  - 10_topics/conclusions#e-20
  - 10_topics/conclusions#e-27
---

# TopQuadrant/shacl：Apache Jena 上的 W3C SHACL 参考引擎与 pySHACL 呈同构两态陷阱，但对执行异常用 `DASH.FailureResult` 显式区分

> **自包含**：只读静态源码审计于 pin `6687b48bd2c8`（未运行 `mvn test`）。证据等级为 `已核（代码）`。

## 0. 三句话

1. **它是什么**：TopQuadrant 开源、基于 Apache Jena ARQ 的 W3C SHACL 与 SHACL-AF Java 参考引擎（248★，Apache-2.0，最近提交 `2026-06-30`）。
2. **本体怎么被用**：`ValidationUtil.validateModel` 注入 SHACL/DASH/TOSH 系统元图并编译 `ShapesGraph`，再对目标节点逐约束执行 Core 与 `sh:sparql` 检验（归位 `re-02-judgment/checker`，`execution_form: engine`）。
3. **证据到哪**：已完整核对从入口 `ValidationUtil` 到 `ValidationEngine.updateConforms` 与异常分派的代码（`已核`）；但 `mvn test` 实测耗时与大规模图内存占用 `未测`。

## 1. 项目与维护状态

- 由 SHACL 规范核心起草方 TopQuadrant 维护（`Apache-2.0`），基于 Apache Jena，含 `394` 个 Java 源文件，作为 `pySHACL` 之外最权威的独立 W3C SHACL 实现之一。

## 2. 本体在哪

- 输入双方均为 Jena `Model`：`dataModel` 与 `shapesModel`；`ValidationUtil.ensureToshTriplesExist`（`ValidationUtil.java:79-91`）在缺少系统声明时自动用 `MultiUnion` 挂接 `SHACLSystemModel.getSHACLModel()`。
- 元校验开关：`ValidationEngine.setConfiguration`（`ValidationEngine.java:608-613`）当 `validateShapes=false` 时自动安装 `ExcludeMetaShapesFilter`，跳过元形状开销；为防静默假形状，工程侧可启用 `validateShapes=true`。

## 3. 调用链

1. `Tools/Validate.java` 或调用方调 `ValidationUtil.validateModel(dataModel, shapesModel, configuration)`。
2. `createValidationEngine` 注册 `sh:Functions`，构建包含数据图与随机 URI 命名 shapes 图的 Jena `Dataset`，生成 `ShapesGraph` 并返回 `ValidationEngine`。
3. `ValidationEngine.validateAll()` 拉取 `shapesGraph.getRootShapes()` 调 `validateShapes`。
4. 对每个 `Shape` 计算 `shape.getTargetNodes(dataset)`（可选叠 `focusNodeFilter`）；**若 `focusNodes.isEmpty()` 则直接跳过所有约束**（`ValidationEngine.java:546-560`）。
5. 命中节点则调 `validateNodesAgainstConstraint`，通过 `ConstraintExecutors` 分发给 Core 或 `SPARQLConstraintExecutor`；允许配置 `skippedConstraintComponent` 显式跳过特定组件（`ValidationEngine.java:579`）。
6. 结束时调 `ValidationEngine.updateConforms()`（`ValidationEngine.java:430-445`）：扫描 `report.listProperties(SH.result)`，**只检查是否存在 `RDF.type == SH.ValidationResult`** 来决定 `sh:conforms` 为 `true` 或 `false`。

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据 | 是，判据完全由 W3C SHACL `shapesModel` 与系统三元组定义 | `ValidationUtil.java:58-76` |
| 有阻断能力 | 输出标准 RDF `sh:ValidationReport`；阻断由外围网关消费报告执行 | `ValidationEngine.java:430-458` |
| 位置明确 | 是，`re-02-judgment/checker`（输出/发布后校验）或 `re-01-constraint/reasoning-gate` | 同 `E-20` 校验栈 |
| 对应接缝 | `checker` | — |
| 执行形态 | `engine`（图约束引擎直接遍历并运行 ARQ `sh:sparql`） | `ValidationEngine.java`、`SPARQLConstraintExecutor.java` |

## 5. 证据与最小复现

- 仓库内含 `ValidationExample.java`、`TestValidatorConfiguration.java` 与 `InferencingTestCaseType.java`；本次只读源码审计未配置 JDK/Maven 联网跑单测（性能/W3C 通过率 `未测`）。

## 6. 不能证明什么

- **同构空靶失真（关键发现）**：与 `pySHACL` 一样，当图内无匹配 `targetNode`（`focusNodes.isEmpty()`）或约束组件被配置跳过时，`updateConforms()` 仍会写入 `sh:conforms = true`（`ValidationEngine.java:430-445, 556`）。
- **异常≠一定降级为 `conforms=false`**：当开启 `SHACLPreferences.isProduceFailuresMode()` 时，约束运行异常产生 **`DASH.FailureResult`**；而 `updateConforms()` **仅识别 `SH.ValidationResult`**！若调用方只读 `sh:conforms` 而不扫 `DASH.FailureResult`，系统会把「校验引擎内部崩溃」当成 **`sh:conforms = true` 放行**！
- **不支持自动修复**：发现违例仅生成报告，不改写 LLM 输出或 data graph。

## 7. 与 `pySHACL` / `fluree/db` 对照

| 维度 | `RDFLib/pySHACL` | `TopQuadrant/shacl`（本仓） | `fluree/db`（`BUSL-1.1`） |
|---|---|---|---|
| 语言生态 | Python / RDFLib | Java / Apache Jena ARQ | Rust（内嵌语义账本引擎） |
| `sh:sparql` 支持 | 支持 | 完整支持（`SPARQLConstraintExecutor`） | SHACL 写前数据校验 + 内核级策略查询求值 |
| `targeted=0` 默认行为 | 静默 `conforms=True` | 静默 `sh:conforms = true`（`line 556`） | 策略层支持 `default_allow=false` 拒绝兜底，SHACL 层按 W3C 规范 |
| 运行时约束异常表达 | Python 抛异常 | 可生成 `DASH.FailureResult`，**但不反转 `sh:conforms`**（须另检） | 策略求值错误沿 Rust `?` 向上传播（fail-closed） |
| 元形状自检 | 支持 `meta_shacl=True` | `validateShapes=true` + `ExcludeMetaShapesFilter` 控制 | 内建词表/账本约束（历史参照 `open-ontologies` 已于 2026-11-28 移出 `00_src/`） |

## 8. 接线契约

| 字段 | 契约细节 |
|---|---|
| **输入契约** | Jena `Model dataModel`、`Model shapesModel`、`ValidationEngineConfiguration`（建议显式 `setValidateShapes(true)` 与禁用跳过关键约束）。 |
| **输出契约** | RDF `sh:ValidationReport`。消费侧**必须同时检查三件事**才能得到 `02/E-27` 三态：① `sh:conforms`；② 报告中是否出现 `DASH.FailureResult`；③ 外部前置统计 `targeted_shapes > 0`（`0` 则输出 `undetermined`，不可放行）。 |
| **幂等与版本** | 仅对只读快照求值时幂等；`shapesModel` 版本需由上游外置。 |
| **失败语义归谁** | 取决于 `isProduceFailuresMode()`：默认不开启则异常上抛（fail-closed 前提）；一旦开启 `FailureResult` 模式，**若调用方不另查 `DASH.FailureResult` 则变为静默 fail-open**。 |
| **无法测的量级** | 本地 `未测` Java JVM 吞吐、大数据集规则迭代耗时。 |

## 9. 代码地图

见同目录 [`code-map.md`](./code-map.md)。

## 10. 下一步

- 作为 `checker`（R5）与离线/CI（R10）的第二工业引擎锚点进入 `re-02-judgment/claims.md` 与 `10_topics/execution-forms.md`。
