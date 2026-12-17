---
status: seed
updated: 2026-11-14
repo: cedar-policy/cedar-for-agents
commit: d3d320e5500d4baa946246a356c1aff7b0587f61
---

# cedar-policy/cedar-for-agents · 代码地图

> 只做定位：文件 / 符号 / 谁调用谁。**不贴代码、不写判断**；判断在 `digest.md`。
> 不写行号，以 `路径:符号` 为锚。

## 入口

| 入口 | 形态 | 说明 |
|---|---|---|
| `rust/cedar-policy-mcp-schema-generator/src/generator/schema.rs:SchemaGenerator` | Rust library | 从 MCP 服务描述编译生成强类型 Cedar Schema |
| `rust/cedar-policy-agent-builder/src/builder.rs:CedarAgentPolicyBuilder` | Rust library | Fluent Builder 构造角色、限流、时间窗与禁止环境策略 |
| `js/cedar-analysis-mcp-server/mcp/src/tools/cedar-analysis/tools.ts:registerCedarAnalysisTools` | MCP server 工具集 | 暴露 `analyze-policies` 与 `compare-policy-sets` |

## 本体相关文件

| 文件 | 符号 | 作用 | 被谁调用 |
|---|---|---|---|
| `rust/cedar-policy-mcp-schema-generator/src/generator/schema.rs` | `SchemaGenerator`, `SchemaGeneratorConfig` | 解析工具注解/输入输出模型并生成 Cedar EntityType / ActionType Schema | CLI / 集成平台 |
| `rust/cedar-policy-mcp-schema-generator/src/generator/request.rs` | `RequestGenerator`, `generate_request` | 把运行时工具调用参数类型校验并转换为标准 Cedar Authorization Request | MCP 拦截中间件 / 测试 |
| `rust/cedar-policy-agent-builder/src/builder.rs` | `CedarAgentPolicyBuilder`, `BuilderError`, `restrict`, `rate_limit`, `time_window`, `deny_in_env` | 收集动作级授权意图与错误校验 | 上层应用构造代码 |
| `rust/cedar-policy-agent-builder/src/policy.rs` | `PolicyGenerator`, `generate_policies`, `generate_role_policies`, `generate_restriction_policies`, `generate_rate_limit_policies`, `generate_time_window_policies`, `generate_env_denial_policies`, `generate_consent_policies` | 按类型编译生成 Cedar 语法的 `permit`/`forbid` 策略块 | `CedarAgentPolicyBuilder` |
| `js/cedar-analysis-mcp-server/mcp/src/tools/cedar-analysis/tools.ts` | `registerCedarAnalysisTools` | 注册并执行 SMT 等价性与可达性分析（`analyze-policies`, `compare-policy-sets`） | MCP 分析客户端 |

## 调用链

```
[编译与审计]
MCP ServerDescription → SchemaGenerator → Cedar Schema
约束规则 → CedarAgentPolicyBuilder → PolicyGenerator.generate_policies → .cedar PolicySet
  └→ registerCedarAnalysisTools (analyze-policies / compare-policy-sets)

[运行拦截]
LLM Tool Call → RequestGenerator.generate_request → Cedar Engine (结合 Schema + PolicySet) → Allow / Deny
```

## 测试与示例

| 路径 | 覆盖什么 | 怎么跑 |
|---|---|---|
| `rust/cedar-policy-agent-builder/tests/authorization.rs` | `PolicyGenerator` 产出策略的授权与拒绝行为 | `cargo test`（当前离线环境缺依赖未跑） |
| `rust/cedar-policy-mcp-schema-generator/tests/integration.rs` | MCP Schema 推导与请求转换集成校验 | `cargo test`（未跑） |

## 未定位

- 外部代理框架中实时注入 `time_window`/`rate_limit` 计数器的宿主存储实现属于集成业务方而非本策略包内。
