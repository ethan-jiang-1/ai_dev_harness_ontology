---
status: draft
updated: 2026-11-14
quality: B
based_on: card.md
commit: 2c285478aec8941a2d707d60217f47daa6fc53dc
claims:
  - re-04-state/claims
  - 10_topics/execution-forms#代码级核对2026-11-14
---

# AgentToolkit/altk-evolve：真实开源记忆演进框架里的「对账隔离 + SHA-256 写收据」，与暴露的进程级全局钩子风险

> **自包含**：只读静态源码审计于 pin `2c285478aec8`（未运行 `pytest`）。证据等级为 `已核（代码）`。目前处于 `admitted (probation)`，须在 6 个月内补足外部独立采用信号。

## 0. 三句话

1. **它是什么**：开源多后端（Filesystem/Postgres/Milvus）Agent 自演进与长期记忆框架（138★、19 forks、9 contributors、PyPI `altk-evolve-core` v1.8.0），用于把反复失败或波动的运行轨迹提炼为结构化准则并安全回写记忆库。
2. **状态/契约怎么被用**：虽不消费 OWL/SHACL 本体，但实现了极严格的**写前状态保护链**：LLM 冲突消解结果必须通过类型/ID 对账，绑定来源证据与 `legal_hold`，生成带 SHA-256 摘要的 `PreparedWrites` 授权收据并过同步钩子闸门后，才能进入后端 `transaction()` 落盘（归位 `re-04-state/determinism` & `memory`，`execution_form: compiled`）。
3. **证据到哪**：已完整核对 `PreparedWrites`、`reconcile_decisions` 与 `hooks/manager.py` 的代码路径与注释自述边界（`已核`）；本地 `pytest` 与一致性实验效果待独立复现。

## 1. 项目与维护状态

- 仓库 `AgentToolkit/altk-evolve`（Apache-2.0），截至 `2026-11-14` 为 `138` stars、`19` forks、`9` 位贡献者、PyPI v1.8.0，`altk_evolve/` 与 `tests/` 工程规范完整。
- 重要区分：与之关联的论文 *Closing the Consistency Gap*（arXiv `2609.08832`，报告 AppWorld 5 次全胜一致性 `53% → +16pp`）因作者仅限单公司 IBM，暂不直接当作跨机构实证论文入库；**本卡片与消化文档仅据实审计开源仓库源码本身**。

## 2. 状态约束在哪

- **决策不变量**：`reconcile_decisions`（`altk_evolve/backend/reconciliation.py:74-89`）强校验模型返回的 `EntityUpdate` 不能修改 `entity_type`、不能凭空捏造不在 `incoming_by_id` 的来源 ID，违反直接抛 `EvolveException` 拒收。
- **来源降级门**：`existing_memory_metadata`（`reconciliation.py:51-55`）明确注释「缺关联源的遗留/自定义 prompt 更新不能授权保留」（置 `provenance_incomplete=True`），并强制继承既有 `legal_hold` 与隔离控制字段（`user_id`/`owner_id`/`agent_id`/`visibility`）以防模型提议覆盖归属权限。

## 3. 调用链

1. 上游抽取轨迹波动点与候选记忆更新后，调 `reconcile_decisions` 验证引用 ID 与合成 `memory_revision`。
2. 写入前先触发 `hooks/manager.py` 的 `dispatch_memory_pre_write` / `dispatch_memory_pre_metadata_patch`（深拷贝载荷防原地篡改；若有插件置 `continue_processing=False` 则立即抛 `MemoryPolicyViolation` 中止）。
3. Backend 通过 `prepare_updates()` 构造 `PreparedWrites`，用 `_digest()` 计算待写更新/预期旧态/metadata patches 的 SHA-256 哈希，并调用 `_authorize(backend, namespace_id)` 盖章 `_receipt`（`writes.py:38-50`）。
4. 进入 `BaseEntityBackend.transaction(namespace_id)` 落盘时，首先运行 `_assert_authorized(backend, namespace_id)` 校验摘要与边界未被串改，并在提交窗口内**严禁再调用任何模型或钩子逻辑**（`base.py:58-63`），若旧态版本并发冲突则抛 `ConcurrentEntityUpdate` 整体回滚。

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据 | 有结构/来源/合规插件三重外部约束，但非 OWL/SHACL 本体语言 | `reconciliation.py`、`writes.py`、`hooks/manager.py` |
| 有阻断能力 | 是：类型篡改、伪造 source ID、摘要串改、并发变更或插件拒批均抛异常阻断写入 | `EvolveException`、`MemoryPolicyViolation`、`ConcurrentEntityUpdate` |
| 位置明确 | 是，位于状态/记忆持久化边界（兼供 `re-04-state/determinism`、`memory` 与 `re-01-constraint/commit-gate` 实现参照） | `BaseEntityBackend.transaction` |
| 对应接缝 | `determinism` / 记忆写入边界 | — |
| 执行形态 | `compiled`（规则化的收据哈希 + 策略钩子管线，无外部独立推理机） | `PreparedWrites` |

## 5. 证据与最小复现

- 单元测试位于 `tests/unit/test_hooks_seam.py`、`test_hooks_sync_timeout.py`、`test_client.py` 与 `tests/platform_integrations/`；本次仅作只读源码核验（`pytest` 运行与实测延迟 `未测`）。

## 6. 不能证明什么

- **同进程内防君子不防恶意代码**：`PreparedWrites` 文档明确自承其 SHA-256 收据防的是「公共提交路径误绕过或跨命名空间误混」，**防不住同一 Python 进程内恶意代码直接调用私有 `_authorize`**（`writes.py:24-28`）。因此高安全场景仍须依赖外部系统边界隔离（参见 `Kairos` 与 `Guarded Commits` 的凭据隔离 commit adapter）。
- **进程级全局插件重置漏洞（极其隐蔽的工程陷阱）**：`hooks/manager.py:34-44` 原文警告插件管理器是进程全局单例——当其他无关代码构造第二个 `EvolveClient` 时会调用 `PluginManager.reset()` 并**直接覆写甚至清空**先前客户端挂载的 PII 脱敏等合规插件！
- **不证明准则记忆本身能消除所有非确定性**：代码保证的是「记忆更新动作安全可追溯」，不能替推理阶段本身消除模型随机漂移。

## 7. 与仓库已有结论对照

| 对照对象 | 差异与补充 |
|---|---|
| `topoteretes/cognee`（E-36） | `cognee strict` 只做节点名称对齐，不验边语义也不拦向量写库；`altk-evolve` 虽无 RDF 本体，但在写入数据库前完整做了来源绑定、归属字段锁定与哈希收据隔离——**在「状态写入治理」上比绝大多数知识图谱记忆库严谨**。 |
| `Commit Boundary` / `Guarded Commits` | `PreparedWrites` 完美对应「先检验/生成不可篡改提交收据，再进入短原子存储事务且锁内禁止调用 LLM」的工程原型，只是停留在同进程 Python 边界。 |

## 8. 接线契约

| 字段 | 契约细节 |
|---|---|
| **输入契约** | `incoming` 带唯一源 ID 的实体清单 + `candidates` 当前态 + 模型提议 `EntityUpdate` 列表。 |
| **输出契约** | 授权写入时递增 `memory_revision` 并保留 `legal_hold`；缺失 source association 必须标 `provenance_incomplete=True`；违规直接抛异常（三态中缺失「待人工待决」队列，只作通过/抛错中止）。 |
| **幂等与版本** | 凭 `expected` 快照检查实现乐观并发控制（并发篡改抛 `ConcurrentEntityUpdate`），但重复生成准则内容需上层语义归并避免膨胀。 |
| **失败语义归谁** | 钩子/对账异常全为 fail-closed（绝不静默丢弃或放行）；唯一隐蔽 fail-open 风险在于**同进程多个 `EvolveClient` 初始化互相覆盖全局合规插件**。 |
| **无法测的量级** | 本地 `未测` AppWorld/多后端实际时延、轨迹波动消除率与准则库增长收敛曲线。 |

## 9. 代码地图

见同目录 [`code-map.md`](./code-map.md)。

## 10. 下一步

- 重点跟进 `altk-evolve` 独立第三方采用与 `hooks/manager` 多租户实例隔离修复进展（probation 复核窗截止 `2027-05-14`）。
