---
status: draft
updated: 2026-11-14
quality: B
based_on: card.md
commit: 8e4909c4ac5aa53f1915383713c07416280a7449
claims:
  - re-01-constraint/claims
  - 10_topics/conclusions#e-24
---

# openfga/openfga：CNCF ReBAC 图策略引擎给了真实关系展开与模型版本锚，但不读 OWL/SHACL 本体也不执行 KG 写授权

> **自包含**：只读静态源码审计于 pin `8e4909c4ac5a`（未联网运行 `go test`）。证据等级为 `已核（代码）`。

## 0. 三句话

1. **它是什么**：CNCF 托管的 Zanzibar 风格 ReBAC（关系图访问控制）授权服务，通过不可变 `AuthorizationModel` 类型系统与关系元组（tuples）执行 `Check`、`Expand` 和 `ListObjects`。
2. **本体怎么被用**：**不使用 W3C OWL / RDF / SHACL 本体**；策略 schema 依赖自带类型图 `typesystem.TypeSystem`（Schema `1.1` / `1.2`），在检查时编译求值关系路径，归位 `re-01-constraint/policy` 参照工具（`seam: none`、`execution_form: compiled`）。
3. **证据到哪**：已完整核对 `Check`、图求值深度/环路防护与 `ListObjects` 代码路径（`已核`）；测试与吞吐基准在本次只读审计中`未测`。

## 1. 项目与维护状态

- 仓库：`openfga/openfga`（Apache-2.0），截至 `2026-11-14` 为 `6,142` stars、`559` forks、CNCF 托管、Go `1.26` 模块工程（`go.mod`）、最近提交 `2026-11-10`。
- 与仓内原 `OPA`（[open-policy-agent/opa](../open-policy-agent-opa/digest.md)）同属策略引擎 adjunct：OPA 消费任意 JSON + Rego，OpenFGA 专攻「对象—关系—主体」多层嵌套图的传递可达性与集合重写（union/intersection/exclusion）。

## 2. 本体/策略模型在哪

- 类型定义：`pkg/typesystem/typesystem.go:IsSchemaVersionSupported` 明确当前仅允许 Schema `1.1` 与 `1.2`；每套授权模型在写入时经过结构验证并分配不可变 `authorization_model_id`。
- 运行时输入检查：`pkg/server/commands/check_command.go:validateCheckRequest` 对查询 `tupleKey` 执行宽松 relation 校验，但对请求携带的 `contextual_tuples` 调用与写入接口同等严格的 `validation.ValidateTupleForWrite`。

## 3. 调用链

1. 请求到达 `pkg/server/check.go:(*Server).Check`，验证参数并鉴权。
2. 如开启特性开关 `ExperimentalWeightedGraphCheck`，优先调用 `v2Check`；**若 `v2Check` 返回非超时错（如权重图无法表达 exclusion 模型），静默回退至 v1 `Check`** 保证兼容性（`check.go:78-84`）。
3. v1 路径入 `pkg/server/commands/check_command.go:CheckQuery`：根据 `ConsistencyPreference` 决定是否读取缓存失效时间戳（`check_command.go:110-112`），将 `TypeSystem` 与带限流的 `datastoreWithTupleCache` 注入 `context`，调用 `LocalChecker.ResolveCheck`。
4. `internal/graph/check.go:(*LocalChecker).ResolveCheck` 递归展开直接关系、userset 与 tuple-to-userset，命中递归环置 `CycleDetected: true`，超深则报错 `ErrResolutionDepthExceeded`（`check.go:414-423`）。

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据（判据来自外部策略模型） | 是，策略与元组独立于 LLM 与 Prompt | `pkg/typesystem/typesystem.go`、`check_command.go:validateCheckRequest` |
| 有阻断能力 | 只返 `Allowed: true/false` 决策信号；实际阻断靠上游网关强制拦截 | `check_command.go:CheckResult` |
| 位置明确 | 是，属于外部策略求值服务（`re-01-constraint/policy` 邻接参照） | 与 `E-24` 策略层定位一致 |
| 对应接缝 | `none`（策略求值器 adjunct；需与动作网关或存储拦截器联动才成闸门） | — |
| 执行形态 | `compiled`（Authorization Model 编译成关系图并可缓存） | `internal/graph/check.go` |

## 5. 证据与最小复现

- 仓库内置集成套件：`tests/check/check.go`（`assertCheck`、`assertListObjects`）、`internal/graph/check_test.go`（含环路与深度超限断言）与 `list_objects_shadow_test.go`（v1/v2 shadow 结果对比）。
- 本次审计只读源码，未在本地执行 `go test ./...` 或 `BenchmarkListObjects`（延迟/QPS `未测`）。

## 6. 不能证明什么

- **不证明能消费 OWL/SHACL 或自动同步 KG schema**：若知识图谱实体/属性变更，必须另建编译器把 RDF/业务关系映射成 OpenFGA TypeSystem 与 WriteTuples 同步流。
- **不证明「无策略误放」或写授权已闭环**：若调用方忽略 `err != nil`（如 `ErrResolutionDepthExceeded` / `ThrottledError`）而仅读取默认的零值 `Allowed=false`，或缓存一致性设成最终一致却用于高危写前检查，仍会产生一致性漏洞。
- **不替 `policy/frontier` 解决 `E-24` 领域映射**：`user/relation/object` 三元组仍需团队按业务定义（对应 `E-24` 的 principal×action 映射工程）。

## 7. 与仓库已有结论对照

| 对照对象 | 差异与补充 |
|---|---|
| `open-policy-agent/opa`（E-22 adjunct） | OPA 强在通用 JSON/属性判断（ABAC）但无内置关系图传递索引；OpenFGA 强在图级关系传递与 `ListObjects` 反查，但不适合复杂数值/时间条件表达式。 |
| `E-24`（XACML/ODRL 纸面标准） | 补足开源可运行的图级策略引擎参照；OpenFGA 有明确的 `authorization_model_id` pin 机制，且内置了 shadow 比对与 `CycleDetected` 分离。 |
| `trustgraph` 读路径（E-23） | `trustgraph` 直接删减 SPARQL 结果三元组；OpenFGA 只答单个 `(user, relation, object)` 或列举对象 ID，无法直接下推过滤任意多跳 SPARQL 子图。 |

## 8. 接线契约

| 字段 | 契约细节 |
|---|---|
| **输入契约** | `StoreID`、`AuthorizationModelID`（建议必 pin，避免读到旧草稿版）、`TupleKey(user, relation, object)`、`ContextualTuples`（会做写校验）、`ConsistencyPreference`（写前高危场景需传 `HIGHER_CONSISTENCY` 绕过缓存）。 |
| **输出契约** | `CheckResult{Allowed, CycleDetected, DatastoreQueryCount, WasThrottled, DispatchThrottled}` + `error`；三态需由调用方从 `(Allowed, CycleDetected, err)` 组合解析，**切勿在 `err != nil` 时把 `Allowed:false` 当「明确拒绝」或当「非环失败」**。 |
| **幂等与版本** | 只读 `Check`/`ListObjects` 幂等；`AuthorizationModel` 不可变递增版本。 |
| **失败语义归谁** | 图展开超深或存储限流返回 error/ThrottledError，明确拒绝策略执行必须靠调用方 fail-closed 处理；`v2Check` 仅在非超时兼容错时内部静默退回 v1。 |
| **无法测的量级** | 本地 `未测` QPS/P99 与大规模 tuple 扇出耗时。 |

## 9. 代码地图

见同目录 [`code-map.md`](./code-map.md)。

## 10. 下一步

- 若未来接入 RAG/Agent 文档级权限，可在仓库外按 `ConsistencyPreference_HIGHER_CONSISTENCY` 与 OpenFGA CEL 条件对照延迟，不在仓内写部署代码。
