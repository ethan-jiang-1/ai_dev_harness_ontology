---
updated: 2026-11-14
commit: 8e4909c4ac5aa53f1915383713c07416280a7449
---

# openfga/openfga · 代码地图

| 层 | 文件 | 符号 | 职责 |
|---|---|---|---|
| API 入口 | `pkg/server/check.go` | `(*Server).Check` | 参数校验、鉴权、v2 实验开关与 v1 回退 |
| 命令装配 | `pkg/server/commands/check_command.go` | `NewCheckCommand` / `Execute` / `validateCheckRequest` | 绑定 `TypeSystem`、一致性缓存与 `contextual_tuples` 写入前校验 |
| 图求值内核 | `internal/graph/check.go` | `(*LocalChecker).ResolveCheck` | 关系元组图重写与并发展开，判环与深度上限控制 |
| 反向列举 | `pkg/server/commands/list_objects.go` | `(*ListObjectsQuery).Execute` / `ExecuteStreamed` | 求某主体有权访问的对象集合，含 shadow 比对模式 |
| 模型类型系统 | `pkg/typesystem/typesystem.go` | `TypeSystem` / `IsSchemaVersionSupported` | 强制执行 Schema `1.1`/`1.2`（拒绝 `1.0`），规范直接/间接地关系引用 |
| 全量校验工具 | `cmd/validatemodels/validate_models.go` | `ValidateAllAuthorizationModels` | 遍历库内已存授权模型并检验合法性 |
