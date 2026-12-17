---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2/I3: CNCF 托管项目、全球多组织广泛生产采用（Auth0/Okta 等）与 559+ forks; I5: 493+ Go 源文件与完整 check/listObjects 集成测试，10+ 核心贡献者"
liveness: "last_push 2026-11-10 (HEAD 8e4909c4ac5a)"
provenance_type: foundation
repo: openfga/openfga
url: https://github.com/openfga/openfga
commit: 8e4909c4ac5aa53f1915383713c07416280a7449
release: CNCF main (Go 1.26 / schema 1.1–1.2)
license: Apache-2.0
scan_date: 2026-11-14
stars_at_scan: 6142
last_push: 2026-11-10
ontology_role: adjunct
seam: none
execution_form: compiled
evidence_role: boundary-ruler
home: 10_topics/re-01-constraint
subtopic: policy
also_supports:
  - 10_topics/re-01-constraint/access-control
updates:
  - 10_topics/re-01-constraint/policy/frontier.md
  - 10_topics/re-01-constraint/policy/README.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-01-constraint/claims.md
---

# openfga/openfga · 来源卡

> **这是来源卡，不是消化正文。** 只记能定位到文件/链接的事实；调用链与接线契约见同目录 [`digest.md`](./digest.md)，文件索引见 [`code-map.md`](./code-map.md)。

## 一句话

CNCF 托管的 Zanzibar 风格 ReBAC（关系图基于属性的访问控制）授权引擎；被 `policy/frontier.md` 长期列为「图策略真实执行」候选，用于对照 XACML/ODRL 抽象标准与 OPA 通用 JSON 策略层。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | `pkg/typesystem/typesystem.go`、`cmd/validatemodels/validate_models.go` |
| 格式 | OpenFGA Authorization Model DSL / Protobuf（Schema `1.1` / `1.2`，非 OWL/RDF/SHACL） |
| 谁生成、谁加载 | 服务端经 `WriteAuthorizationModel` 写入持久存储并由 `TypeSystem` 编译构图加载 |
| 是否版本化 / 可回滚 | 是：按不可变 `authorization_model_id` 版本化，`CheckRequest` 可显式 pin 模型版本 |

## 调用点

- 入口（文件:符号）：`pkg/server/check.go:(*Server).Check` → `pkg/server/commands/check_command.go:(*CheckQuery).Execute` → `internal/graph/check.go:(*LocalChecker).ResolveCheck`
- 策略模型加载与校验：`pkg/server/commands/check_command.go:validateCheckRequest` 消费 `typesystem.TypeSystem`，CLI 批量校检见 `cmd/validatemodels/validate_models.go:ValidateAllAuthorizationModels`
- 输入 / 输出：`(store_id, authorization_model_id, tuple_key(user, relation, object), contextual_tuples, context, consistency)` → `(Allowed bool, CycleDetected bool)` 与 `DatastoreQueryCount` 等元数据
- 失败时降级：实验性 `ExperimentalWeightedGraphCheck` 出非超时错时回退至 v1 `Check`（`pkg/server/check.go:78-84`）；图遍历超深返 `ErrResolutionDepthExceeded`，遇到环路则置 `CycleDetected: true` 并返回 `Allowed: false`

## 证据入口

- tests：`tests/check/check.go`（`assertCheck` / `assertListObjects`）、`internal/check/check_test.go`、`internal/graph/check_test.go`（离线未运行 `go test`）
- benchmark：`pkg/server/commands/list_objects_test.go:BenchmarkListObjects`（未本地运行）
