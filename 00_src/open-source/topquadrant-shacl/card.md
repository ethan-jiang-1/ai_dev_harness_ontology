---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2/I3: W3C SHACL 基于 Apache Jena 的公开参考引擎，被产业/学术多工具（如 TopBraid/Jena 生态）长期引用与集成; I5: 394 Java 源文件与 W3C SHACL 一致性测试套件，10+ 贡献者"
liveness: "last_push 2026-06-30 (HEAD 6687b48bd2c8)"
provenance_type: community
repo: TopQuadrant/shacl
url: https://github.com/TopQuadrant/shacl
commit: 6687b48bd2c81eda369f224598061f87dce0d425
release: TopBraid SHACL API (Maven pom.xml)
license: Apache-2.0
scan_date: 2026-11-14
stars_at_scan: 248
last_push: 2026-06-30
ontology_role: core
seam: checker
execution_form: engine
evidence_role: mechanism-only
home: 10_topics/re-02-judgment
subtopic: checker
also_supports:
  - 10_topics/re-01-constraint/reasoning-gate
updates:
  - 10_topics/re-02-judgment/checker/README.md
  - 10_topics/re-02-judgment/claims.md
  - 10_topics/execution-forms.md
---

# TopQuadrant/shacl · 来源卡

> **这是来源卡，不是消化正文。** 只记能定位到文件/链接的事实；与 `pySHACL` / `fluree/db` 的执行语义对照见 [`digest.md`](./digest.md)，文件索引见 [`code-map.md`](./code-map.md)。

## 一句话

TopQuadrant 基于 Apache Jena 实现的开源 W3C SHACL 与 SHACL-AF 参考引擎，是独立于 Python `pySHACL` 之外的第二条工业级独立开源确定性 SHACL 校验器参考实现。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | `src/main/java/org/topbraid/shacl/validation/`、`src/main/java/org/topbraid/shacl/rules/`、`src/main/resources/`（内置 SHACL/DASH/TOSH 系统图） |
| 格式 | W3C SHACL Core + `sh:sparql` 约束 + SHACL-AF 规则（RDF Model / Turtle） |
| 谁生成、谁加载 | 调用方传入 `dataModel` + `shapesModel`；`ValidationUtil.createValidationEngine` 自动通过 `ensureToshTriplesExist` 合并 SHACL/DASH/TOSH 系统三元组并通过 `ShapesGraphFactory` 编译 Shapes |
| 是否版本化 / 可回滚 | Shapes 随入参 `Model` 每次构造或外部版本管理；引擎本身无状态缓存跨库版本 |

## 调用点

- 入口（文件:符号）：`src/main/java/org/topbraid/shacl/validation/ValidationUtil.java:validateModel` → `createValidationEngine` → `src/main/java/org/topbraid/shacl/validation/ValidationEngine.java:validateAll` → `validateShapes`
- 约束分派与 `sh:sparql`：`ValidationEngine.java:validateNodesAgainstConstraint` → `ConstraintExecutors.java` 注册的 `SPARQLConstraintExecutor`
- 规则推理入口：`src/main/java/org/topbraid/shacl/rules/RuleEngine.java:executeAll`（经 `RuleUtil` 或 `RulesEntailment` 调用）
- 失败与异常行为：未选中目标节点（`focusNodes.isEmpty()`）直接跳过且 `updateConforms()` 置 `sh:conforms = true`；执行器建构/运行异常时若开启 `isProduceFailuresMode()` 则写 **`DASH.FailureResult`**（而非 `SH.ValidationResult`），未开启则抛出运行时异常（`ValidationEngine.java:586-601`）

## 证据入口

- tests：`src/test/java/org/topbraid/shacl/ValidationExample.java`、`TestValidatorConfiguration.java`、`src/main/java/org/topbraid/shacl/testcases/InferencingTestCaseType.java`（离线未跑 Maven `mvn test`）
- CLI：`src/main/java/org/topbraid/shacl/tools/Validate.java`
