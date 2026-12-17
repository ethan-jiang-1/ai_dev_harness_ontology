---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-12-17
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
impact_evidence: "I5: IBM AgentToolkit 开源项目 altk-evolve-core (PyPI v1.8.0, 138★, 19 forks, 9 贡献者, Apache-2.0, 418 Python 文件+unit/integration tests); I2/I3 待补充独立外部生产采用或顶会引用 (<6 月 probation)"
liveness: "last_push 2026-10-28 / API 活跃 2026-11-13 (HEAD 2c285478aec8)"
provenance_type: community
repo: AgentToolkit/altk-evolve
url: https://github.com/AgentToolkit/altk-evolve
commit: 2c285478aec8941a2d707d60217f47daa6fc53dc
release: altk-evolve-core v1.8.0 (pyproject.toml)
license: Apache-2.0
scan_date: 2026-11-14
stars_at_scan: 138
last_push: 2026-10-28
ontology_role: adjunct
seam: determinism
execution_form: compiled
evidence_role: mechanism-only
home: 10_topics/re-04-state
subtopic: determinism
also_supports:
  - 10_topics/re-04-state/memory
  - 10_topics/re-01-constraint/commit-gate
updates:
  - 10_topics/re-04-state/determinism/README.md
  - 10_topics/re-04-state/memory/README.md
  - 10_topics/re-04-state/sources.md
  - 10_topics/re-04-state/claims.md
---

# AgentToolkit/altk-evolve · 来源卡

> **这是来源卡，不是消化正文。** 只记能定位到文件/链接的事实；与 `Guarded Commits` 的写前对账机制对照见 [`digest.md`](./digest.md)，文件索引见 [`code-map.md`](./code-map.md)。
> **注记**：其配套论文 *Closing the Consistency Gap*（arXiv `2609.08832`，IBM Research）因仅单公司信号，暂只作为前沿文献对照线索记入 `frontier.md`；本目录仅采信与核对开源实现 `AgentToolkit/altk-evolve` 的真实代码。

## 一句话

IBM 开源 Agent Lifecycle Toolkit 中的轨迹自演进记忆引擎：通过结构化冲突对账（`reconcile_decisions`）、SHA-256 `PreparedWrites` 提交收据与 CPEX `pre_write` 策略钩子，限制「模型抽取的记忆/准则」直接覆写持久化状态。

## 本体/状态结构在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | `altk_evolve/schema/`（`core.py`, `conflict_resolution.py`, `guidelines.py`, `provenance.py`, `policy.py`）、`altk_evolve/backend/`（`base.py`, `reconciliation.py`, `writes.py`） |
| 格式 | Pydantic 模型化的 `RecordedEntity` / `EntityUpdate` / 规则 Guideline + `provenance` 来源列表 + `legal_hold` 锁与 `memory_revision` |
| 谁生成、谁加载 | 抽取/自省模块产生候选更新，经 `reconcile_decisions` 绑定输入源 ID 并校验后包装成 `PreparedWrites`，由 `BaseEntityBackend` 在 `transaction()` 内落盘 |
| 是否版本化 / 可回滚 | 是：递增 `memory_revision`，`ConcurrentEntityUpdate` 乐观并发检查；写前钩子可抛 `MemoryPolicyViolation` 中止 |

## 调用点

- 决策对账与来源强制：`altk_evolve/backend/reconciliation.py:reconcile_decisions` / `existing_memory_metadata`（阻止未绑定来源的遗留/自定义更新授权保留，`lines 51-55, 74-90`）
- 写前密码学绑定收据：`altk_evolve/backend/writes.py:PreparedWrites._digest` / `_authorize` / `_assert_authorized`（在进入原子事务前校检 `(backend, namespace_id, sha256_digest)` 一致性，`lines 38-55`）
- 策略钩子闸门：`altk_evolve/hooks/manager.py:dispatch_memory_pre_write` / `dispatch_memory_pre_metadata_patch`（`continue_processing=False` 时显式抛 `MemoryPolicyViolation`，不静默丢弃；但插件管理器为**进程级全局单例**，`lines 34-44`）

## 证据入口

- tests：`tests/unit/test_hooks_seam.py`、`tests/unit/test_hooks_sync_timeout.py`、`tests/unit/test_client.py`、`tests/platform_integrations/`（离线未跑 `pytest`）
