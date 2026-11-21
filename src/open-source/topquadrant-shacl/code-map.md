---
updated: 2026-11-14
commit: 6687b48bd2c81eda369f224598061f87dce0d425
---

# TopQuadrant/shacl · 代码地图

| 模块 | 文件 | 符号 | 职责 |
|---|---|---|---|
| 静态门面 | `src/main/java/org/topbraid/shacl/validation/ValidationUtil.java` | `validateModel` / `createValidationEngine` / `ensureToshTriplesExist` | 注入系统三元组、注册 `sh:Functions`、封装临时 `ShapesGraph` 并创建引擎 |
| 校验引擎核心 | `src/main/java/org/topbraid/shacl/validation/ValidationEngine.java` | `validateAll` / `validateShapes` / `validateNodesAgainstConstraint` / `updateConforms` / `setConfiguration` | 聚焦节点遍历、最大违例截断、`ExcludeMetaShapesFilter`、结果报告合并 |
| 执行器分派 | `src/main/java/org/topbraid/shacl/validation/ConstraintExecutors.java` | `SPARQLConstraintExecutor` 注册行 | 将 `SH.SPARQLConstraintComponent` 等约束组件分发至具体执行器 |
| SPARQL 约束 | `src/main/java/org/topbraid/shacl/validation/sparql/SPARQLConstraintExecutor.java` | `SPARQLConstraintExecutor` | 基于 Jena ARQ 执行 `sh:sparql` 约束 |
| 规则推导 | `src/main/java/org/topbraid/shacl/rules/RuleEngine.java` | `executeAll` | SHACL-AF 推理规则执行引擎 |
| 配置对象 | `src/main/java/org/topbraid/shacl/validation/ValidationEngineConfiguration.java` | `setValidateShapes` 等 | 控制元形状校验与跳过组件列表 |
