---
status: draft
updated: 2026-11-14
quality: A
based_on: card.md
commit: d3d320e5500d4baa946246a356c1aff7b0587f61
claims: [01-L24, E-34, E-35]
---

# cedar-policy/cedar-for-agents：把 MCP 工具契约编译成强类型 Cedar Schema 与 Default-Deny 动作门控

> **自包含**：不假设读者读过 README、card 或论文。所有结论依据已读源码路径，**离线未跑 `cargo test`**（标 `未测`）。
> **证据等级**：架构、生成规则与 fail-closed 语义为一手代码 `已核`；运行时性能与测试实际执行通过率 `未测`。

## 0. 三句话

1. **它是什么**：`cedar-policy/cedar-for-agents` 是 CNCF Cedar 团队开源的智能体/MCP 工具形式化授权工具链，覆盖三段：从 MCP 工具描述导出 Cedar Schema & 请求验证、用 Rust Builder 把角色/时间窗/限流/禁止环境/用户同意编译为 Cedar 策略、提供基于 SMT 的 MCP 策略分析工具。
2. **本体怎么被用**：**编译执行（`compiled`）**。模型永远不负责评判自己是否越权——它只输出参数调用 MCP；外部 `SchemaGenerator` 预先把服务描述与实体标签编译为强类型 Cedar Schema，`RequestGenerator` 在运行期把工具调用映射为标准授权请求，`CedarAgentPolicyBuilder` 生成的 `permit`/`forbid` 策略在工具执行前以 **Default Deny** 原则做物理裁决。
3. **证据到哪**：`SchemaGenerator`、`RequestGenerator`、`CedarAgentPolicyBuilder`、`PolicyGenerator` 与 `registerCedarAnalysisTools` 源码已核（`已核`）；附带完整 `authorization.rs` 与 `integration.rs` 集成测试套件（但本机离线无缓存 crate `serde` 导致 `cargo test` 未跑通，`reading: 已读代码`）。

## 1. 项目与维护状态

- 仓库：`cedar-policy/cedar-for-agents`，`Apache-2.0`，pin `d3d320e5500d4baa946246a356c1aff7b0587f61`。
- 活跃度：CNCF Cedar 官方组织维护，12 位贡献者，`last_push: 2026-11-13`，60 stars，属基金会级核心生态基础设施（过 CHARTER §4 I2/I3）。
- 核心价值：直接弥补 `re-01-constraint/policy` 与 `action-gate` 长期缺乏的「可执行策略编译与变更验证工具」实证锚点，并与 `2610.28982`（证明模型权重拒绝不可靠）形成完整的「理论边界 → 开源确定性网关」闭环。

## 2. 本体在哪

- **双态架构**：
  1. **静态 Schema 本体切片**（`rust/cedar-policy-mcp-schema-generator/src/generator/schema.rs:SchemaGenerator` / `SchemaGeneratorConfig`）：解析 MCP `ServerDescription` 里的 Tool 参数 schema 与注解（`mcp_principal`、`mcp_resource`、`mcp_context`、`mcp_action`），可选把嵌套对象编译为 Cedar EntityType 或 RecordType（`objects_as_records`）、可选纳入工具返回值结构（`include_outputs`），输出类型安全的 Cedar JSON Schema 片段。
  2. **授权规则 DSL 编译产物**（`rust/cedar-policy-agent-builder/src/{builder.rs,policy.rs}`）：通过 Fluent API 构建约束并生成标准 `.cedar` 策略文件，将自然语言无法稳固守住的边界（如角色越权、危险操作 `restrict`、环境封锁 `deny_in_env`、时窗 `time_window`、频次上限 `rate_limit`、用户显式 `consent`）固化为可静态检查的策略规则。

## 3. 调用链

```
[开发/上线期 Schema & 策略编译]
MCP ToolDescription (含实体/资源注解)
  → schema.rs:SchemaGenerator (按 SchemaGeneratorConfig 构造 Entity/Action Schema)
业务约束配置
  → builder.rs:CedarAgentPolicyBuilder (.restrict / .rate_limit / .time_window / .deny_in_env)
  → policy.rs:PolicyGenerator.generate_policies
      ├─ generate_role_policies
      ├─ generate_restriction_policies
      ├─ generate_rate_limit_policies
      ├─ generate_time_window_policies
      ├─ generate_env_denial_policies
      └─ generate_consent_policies
  → 可版本化的 Cedar Schema + PolicySet
  → (变更发布前可选审计) js/.../tools.ts:registerCedarAnalysisTools (`analyze-policies` / `compare-policy-sets`)

[运行期 Action-Gate 拦截]
LLM 产出 MCP Tool Call 请求
  → request.rs:RequestGenerator.generate_request (按 Schema 校验与类型封装为 Cedar Request；错型即拒)
  → Cedar Authorization Engine (Default Deny：无 permit 或任一 forbid 命中即阻断)
  → 放行执行真实工具 或 Fail-Closed 返回拒绝
```

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据（判据来自本体，不是模型自评） | **成立** | 判据完全来自外部强类型 Cedar Schema 与 `.cedar` 规则集（`PolicyGenerator` + `SchemaGenerator`） |
| 有阻断能力（违反可剪动作/拒输出/阻落盘） | **成立（Default Deny）** | 无匹配 `permit`、匹配任何 `forbid` 或请求不符合 Schema 均强制拒绝执行，天然 fail-closed |
| 位置明确（能指到回路某一时刻） | **成立** | **动作执行前（`action-gate`）** 物理阻断 MCP 工具调用，不依赖模型对话提示 |
| 对应六时刻或轴外位置 | **`action-gate`**（同时支撑 `policy` 分析层） | 直接落六时刻第一位，把权限判断从模型输出彻底移到外部授权网关 |
| 执行形态 | **`compiled`** | MCP 描述与开发者配置先编译为强类型 Cedar Schema + 策略 DSL，在毫秒级确定性求值机中运行 |

## 5. 证据与最小复现

- **已有测试集**：`rust/cedar-policy-agent-builder/tests/authorization.rs`（授权规则命中与拦截测试）、`rust/cedar-policy-mcp-schema-generator/tests/integration.rs`（Schema/Request 生成端到端集成测试）。
- **本地验证记录**：静态通读上述核心源码确认结构与接口完整（`已核`）；因沙盒离线环境未缓存 Rust crate（`serde ^1.0`），`cargo test` 构建中断，运行测试耗时与 SMT 比较延时为 `未测`。
- **可撑 / 不可撑**：
  - 可撑：证明存在把 MCP 工具边界编译成**强类型 Schema + Default-Deny 动作网关 + SMT 策略差分分析**的成熟工业级代码范式，支撑 `E-35`（用确定性外部权限门控替代失败的权重迁移/Prompt 抑制）和 `E-34`（结合结构契约输入约束工具调用）。
  - 不可撑：不测量抗间接入侵对抗注入率（需结合调用链因果历史追踪）。

## 6. 不能证明什么

- **单步授权合规 ≠ 跨步数据流/间接注入免疫**：即使单次工具调用的 `principal/action/resource` 完全合法，如果其中文本参数携带了上一步恶意网页返回并被错误采信的指令（参见 `2610.09793` 的 `call ∧ answer` 因果束缚发现），单步静态授权照样放行。
- **SMT 策略相等 ≠ 业务意图正确**：`compare-policy-sets` 只检查两版策略的集合等价/包含关系；如果最初的 Role–Action 授权映射（见 `E-24`）本身给太宽，形式证明也照常通过。

## 7. 与论文/开源 digest 对照

| digest | 机制 | 代码里对应 | 缺什么 |
|---|---|---|---|
| [2610.28982 Refusal Transfer](../../papers/2610.28982-refusal-transfer/digest.md) | 实证 LLM 对话安全拒绝在工具模式下系统坍塌 | 给出对应解法：`PolicyGenerator` + Cedar Engine 把拦截彻底移出 LLM 内部表征 | Cedar 需要人为事前把高危能力拆解成明确的 Action/Entity 与角色权限矩阵 |
| [2610.09793 Formal RV](../../papers/2610.09793-formal-rv-agents/digest.md) | 带跨步因果记忆（LTL/Monitor）的动态约束引擎 | `time_window` 与 `rate_limit` 只在策略里写条件字段，状态维护在上下文输入端 | 缺失多步轨迹级自动状态维护与外部数据来源污点追踪 (`trust_boundary`) |
| [E-24 Policy Layer](../../../10_topics/re-01-constraint/policy/mechanism.md) | 强调领域标准只给分类等级，映射要自写 | `CedarAgentPolicyBuilder` 承担工程映射编排，并额外给出 `analyze-policies` 检验不冲突 | 需要调用方把真实系统用户的身份/角色上下文安全写入 `RequestGenerator`（不能由 LLM 自填） |

## 8. 接线契约

| 字段 | 契约说明 |
|---|---|
| **输入契约** | 编译期：MCP `ServerDescription` 含类型/注解与角色限流策略配置；运行期：由运行时框架（**严禁 LLM 伪造身份字段**）构造的 Principal/Environment Context + 模型拟执行的 Tool 名称与参数 |
| **输出契约** | 编译期产出标准 Cedar JSON Schema 与 `.cedar` PolicySet；运行期产生清晰二元授权决定（Allow/Deny）及拒绝原因诊断，或 Schema 不合法报错阻止转发 |
| **幂等与版本** | 策略编译完全确定幂等；策略/Schema 文本化适于 Git pin 与上线前跑 `compare-policy-sets` 核对权限漂移（防升级后意外扩权） |
| **失败语义归谁** | **Fail-Closed**：未声明 `permit`、任一 `forbid` 命中、参数违背 Schema 类型约束或请求构造报错均默认拒绝调用（安全性优先）；若业务方把上下文 `environment`/`principal` 错信成 LLM 可篡改文本则属上层集成漏洞 |
| **无法测的量级** | `未测`：超多 MCP Tools（如 >500 个工具 Schema 合并）时的 SMT `compare-policy-sets` 分析延迟与单次 `RequestGenerator` 解析开销 |

## 9. 代码地图

见同目录 [code-map.md](./code-map.md)。

## 10. 下一步

- 记入 `10_topics/re-01-constraint/claims.md` 为 `01-L24`（`cedar-for-agents` 把 MCP 工具边界编译成强类型 Schema 与 Default-Deny 网关并附带 SMT 差异检验，构成 `action-gate` 的标准编译型实现），并与 `2610.28982`、`2610.09793` 共锚 `E-34`、`E-35`。
- 关注跨步因果污点补强：探讨如何在 `RequestGenerator` 输入 `context` 中注入类似 `2610.09793` 的上游来源可信标记。
