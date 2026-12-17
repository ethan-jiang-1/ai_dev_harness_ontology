---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2+I3: Cedar 官方团队（CNCF Cedar 生态）面向 MCP/AgentCore 的形式授权工具集；12 贡献者、60 stars、持续活跃维护"
liveness: last_push 2026-11-13
provenance_type: foundation
repo: cedar-policy/cedar-for-agents
url: https://github.com/cedar-policy/cedar-for-agents
commit: d3d320e5500d4baa946246a356c1aff7b0587f61
release:
license: Apache-2.0
scan_date: 2026-11-14
stars_at_scan: 60
last_push: 2026-11-13
ontology_role: core
seam: action-gate
execution_form: compiled
evidence_role: execution-test
home: 10_topics/re-01-constraint
subtopic: action-gate
also_supports:
  - policy
updates:
  - 10_topics/re-01-constraint/claims.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-01-constraint/action-gate/README.md
  - 10_topics/re-01-constraint/policy/README.md
  - 10_topics/conclusions.md
---

# cedar-policy/cedar-for-agents · 来源卡

> **这是来源卡，不是消化正文。** 调用链、编译执行形态与接线契约在同目录 `digest.md`；符号索引在 `code-map.md`。

## 一句话

CNCF Cedar 团队打造的面向智能体与 MCP 工具调用的**形式化策略编译、Schema 生成与 SMT 等价性分析套件**，将工具注解、角色限流、时间窗口及用户授权（consent）编译成 Cedar 策略和类型化请求，实现代码/提示词之外的决定性动作门控与策略对比审计。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | MCP 工具契约→Cedar Schema 转换器：`rust/cedar-policy-mcp-schema-generator/src/generator/{schema.rs,request.rs}`；智能体策略构造与编译：`rust/cedar-policy-agent-builder/src/{builder.rs,policy.rs}`；SMT 策略分析 MCP 服务：`js/cedar-analysis-mcp-server/mcp/src/tools/cedar-analysis/tools.ts` |
| 格式 | Cedar Schema（JSON/Cedar 类型片段：Entity/Action/Context）+ Cedar 策略 DSL（`permit` / `forbid`、`when`/`unless`）+ MCP 工具注解（`mcp_principal` / `mcp_resource` / `mcp_context` / `mcp_action`） |
| 谁生成、谁加载 | 开发者/平台方为 MCP ToolDescription 加类型注解，由 `SchemaGenerator` 生成 Cedar Schema，`CedarAgentPolicyBuilder` + `PolicyGenerator` 编译生成 Cedar policy set，交标准 Cedar Engine 实时求值与 MCP 分析服务审校 |
| 是否版本化 / 可回滚 | 策略与 Schema 均编译为文本 DSL / JSON 片段，支持 Git 版本化与 `compare-policy-sets` 变更审计 |

## 调用点

- 入口（文件:符号）：
  - Schema & 请求编译器：`rust/cedar-policy-mcp-schema-generator/src/generator/schema.rs:SchemaGenerator` / `SchemaGeneratorConfig`、`request.rs:RequestGenerator` / `generate_request`
  - 策略构造器：`rust/cedar-policy-agent-builder/src/builder.rs:CedarAgentPolicyBuilder`（`restrict`, `rate_limit`, `time_window`, `deny_in_env`）、`policy.rs:PolicyGenerator`（`generate_policies` 等 7 类生成函数）
  - 形式分析 MCP 服务：`js/cedar-analysis-mcp-server/mcp/src/tools/cedar-analysis/tools.ts:registerCedarAnalysisTools`（注册 `analyze-policies` 与 `compare-policy-sets`）
- 本体在哪一步被读入：离线/启动部署阶段通过 `SchemaGenerator` 读取 MCP 工具输入/输出定义及实体标注生成严格 Cedar Schema；运行时拦截阶段由 `RequestGenerator.generate_request` 将模型发起的工具调用映射为带 `principal/action/resource/context` 实体类型的 Cedar 授权请求交给 Cedar Engine 裁决。
- 输入 / 输出：MCP `ServerDescription` + `CedarAgentPolicyBuilder` 配置 → Cedar Schema + 确定性 `forbid/permit` 策略集；运行时调用参数 → `Allow / Deny` 授权决定及 SMT 策略差分分析报告。
- 失败时降级（拒绝 / 重试 / 忽略）：Cedar 默认策略语义为 **fail-closed（Default Deny）**——无显式 `permit` 或命中任意 `forbid`（如限流、禁止环境 `deny_in_env`、缺少 `consent`）即拒绝执行；若工具输入无法合法构造成符合 Schema 的 `Request` 则返回错误阻止透传。

## 证据入口

- tests：`rust/cedar-policy-agent-builder/tests/authorization.rs`、`rust/cedar-policy-mcp-schema-generator/tests/integration.rs`（文件存在且逻辑已读；本地无缓存离线 `serde` crate 无法拉取依赖，Rust 编译与测试未跑通，`reading: 已读代码`）
- benchmark：未定位外部基准压测（SMT 分析扩展性与求值延迟标 `未测`）
- issue / 生产案例：CNCF Cedar 官方适配 AWS Bedrock AgentCore / MCP 安全网关生态
- 能否最小复现（命令 + 期望结果）：联网环境下 `cargo test`（当前离线环境因 `serde ^1.0` 未缓存报错退出）

## 与哪篇 digest 对照

| 论文/开源 digest | 机制 | 这里对应 / 缺失 |
|---|---|---|
| [2610.28982 Refusal Transfer](../../papers/2610.28982-refusal-transfer/digest.md) | 证明模型对话域拒绝迁移到 tool 模式大面积失效 | 补上解法另一半：权限与禁止必须移出模型表征与 Prompt，由 `CedarAgentPolicyBuilder` + `RequestGenerator` 编译进外部强制授权闸门 |
| [2610.09793 Formal RV](../../papers/2610.09793-formal-rv-agents/digest.md) | 状态化时序 LTL 运行时监控 + 参数来源因果绑定 | Cedar 优势在强静态实体类型与 SMT 静态比较（`compare-policy-sets`），但**原生缺乏跨多步因果历史/间接注入 taint 的时序状态流转** |
| [trustgraph digest](../trustgraph-ai-trustgraph/digest.md) | 读路径 SHACL-AF 过滤（fail-open） | 形成鲜明对照：Cedar 在 `action-gate` 编译执行且遵循 Default Deny（fail-closed） |

## 局限

- **无跨步时序状态监控**：`PolicyGenerator` 能生成单次请求属性、环境（`deny_in_env`）、时间窗与频次条件模板，但跨多步代理轨迹的「步骤 A 的非信任返回值流入步骤 B 参数」因果污点传播需要外围状态管理配合，否则单步授权依然可能被上下文注入欺骗。
- **本体语义局限为实体–属性–动作层级**：不处理 OWL/DL 复杂推理或领域知识图谱查询。
- **离线未能运行 `cargo test`**：Rust 构建依赖外部 registry 缓存，运行耗时与边界测试结果标 `未测`。

## 待办

- [x] pin commit（`d3d320e5500d`）
- [x] 通读 `SchemaGenerator`、`RequestGenerator`、`CedarAgentPolicyBuilder`、`PolicyGenerator` 与 `registerCedarAnalysisTools`
- [ ] 在联网/缓存齐备环境执行 `cargo test` 并记录实测结果
- [x] 已完成 `code-map.md` 与 `digest.md`
