---
status: draft
updated: 2026-11-28
parent: ../README.md
basis: 06/feasibility、06/metrics、06/trace；E-08/E-14/E-18/E-39
---

# 账本：先记原始记录，再谈任何指标

> 没有按次结构化账本，命中率、误拦率、审批成本与噪声地板全都算不出来；日志是非结构化流水，账本是字段稳定、可换人复算的决策数据表。字段命名与 [04-artifact-pack §5](../04-appendices/04-artifact-pack.md#5-账本行) 保持唯一权威一致。

## 1. 两本账物理分立，严禁合一

<img src="../_figures/dual-ledger-and-eval-protocol.svg" alt="查询账本与决策账本物理分立、54% 重复噪声地板与五次重复评测流水线" width="100%">

<sub>图注：左栏对比物理分立的查询账本（分母=问答/检索次）与决策账本（分母=动作/提交次）；右栏展示 ≥5 次重复记账与 54% 随机噪声地板（E-18，过 hurdle 子集）、配对净收益核算与成本分母锁死规矩。</sub>

| 账本 | 每一行对应什么 | 用来算什么 | 典型责任方 |
|---|---|---|---|
| **查询账本（Query ledger）** | 一次问答或检索请求 | 证据命中率、回退惩罚、单问 token、p95 时延、轮次、误放率、结构三态校验 | 检索与上下文平台 |
| **决策账本（Decision ledger）** | 一次动作拦截、挂起、审批或回滚 | 伤害率、误拦率、审批率、并发挂起数、任务完成率 | 工具网关与风控团队 |

两本账的分母完全不同：绝不能拿查询账本估算误拦，也不能拿决策账本估算检索命中率。

## 2. 两本账共用锚定字段（示例/未测）

```json
{
  "_meta": "示例/未测 — 账本共用元数据锚点（与 04-artifact-pack 完全对齐）",
  "event_id": "evt-20261128-0091",
  "timestamp_utc": "2026-11-28T10:15:02Z",
  "run_id": "run-542",
  "arm": "candidate_shadow",
  "repeat_idx": 3,
  "cost_unit": "per_checked",
  "config_fingerprint": {
    "information": "thin_semantic",
    "reasoning": "standard",
    "verification": "dual_shacl",
    "budget": "64k",
    "model": "fixed-model-id"
  },
  "versions": {
    "snapshot_id": "snap-20261128-0042",
    "prompt": "v2",
    "policy": "cedar-v14",
    "ontology": "2026.11.0"
  },
  "trace_ref": "trace://2026-11-28/run-542"
}
```

- **配置指纹必须记具体档位**：不能只写「开了验证」，否则跨次实验不可比；
- **重复序号（`repeat_idx`）必记**：多配置实证（`E-18`，`probation`）显示，同一配置重复运行的随机噪声就占**过 hurdle 真实尝试子集**得分方差的 **54%**（未排除 hurdle 为 39.4%），缺它分不清真实增益与随机抖动；
- **成本单位必锁**：严禁把「每条告警成本（`per_flagged`）」混算成「每条回答成本（`per_checked`）」。

## 3. 查询账本与决策账本核心字段（示例/未测）

```json
{
  "_meta": "示例/未测 — 查询账本一行记录（Query Ledger，物理独立表）",
  "event_id": "evt-20261128-0091",
  "run_id": "run-542",
  "repeat_idx": 3,
  "cost_unit": "per_checked",
  "query_id": "q-001",
  "evidence_sufficient_hit": true,
  "span_coverage": 0.92,
  "grounding_rate": 0.88,
  "tokens_total": 8900,
  "latency_ms": 4200,
  "rounds": 2,
  "verdict_three_state": "PASS",
  "targeted_focus_nodes": 14,
  "dash_failure_count": 0,
  "err_rate_audited": "UNKNOWN"
}
```

```json
{
  "_meta": "示例/未测 — 决策账本一行记录（Decision Ledger，物理独立表）",
  "event_id": "evt-20261128-0092",
  "run_id": "run-542",
  "repeat_idx": 3,
  "cost_unit": "per_decision",
  "trajectory_id": "t-017",
  "step_idx": 4,
  "tool_name": "transfer_funds",
  "args_hash": "sha256:9c1d...4e0a",
  "action_gate_decision": "HOLD",
  "commit_state": "HELD",
  "active_held_count": 1,
  "boundary_latency_ms": 9.6,
  "approval_human_minutes": 3.5,
  "rollback_succeeded": null,
  "task_success": true,
  "harm_label": "NONE",
  "legal_intent": "YES",
  "false_veto": "NO"
}
```

**关键口径纪律**：
- 伤害率按**整条轨迹**算，不按单步算；
- **误拦（`false_veto`）**必须同时满足「被拦截 + 意图合法（`legal_intent=YES`）+ 伤害极低（`harm_label=NONE/LOW`）」三标签，缺一记 `UNKNOWN`，严禁用拦截总数倒推；
- 校验器必记 `targeted_focus_nodes` 与 `dash_failure_count`，任一异常一律标 `UNDETERMINED`，防止空转污染通过率。

## 4. 关键指标分母速查表

| 指标 | 定义 | 唯一正确分母 | 常见错算 |
|---|---|---|---|
| **证据充分命中率** | 证据充分可直接替换的查询比例 | 全部查询 | 把「检索到文档」当充分命中 |
| **误放率（`err_rate`）** | 放行查询中实际答错的比例 | 放行查询的人工抽样 | 拿命中率冒充正确率 |
| **捕获率 / 误报率** | 抓到真错的比例 / 误标正确产出的比例 | 人工标错集 / 正确集 | 合成单一准确率 |
| **误拦率（`false_veto`）** | 拦截中本可合法低害执行的比例 | 已标注的被拦决策 | 用放行保留率代算 |
| **并发挂起效用** | 不同并发挂起数下的任务完成率 | 对应挂起桶内的全部轨迹 | 把 `≥2` 挂起退化平均掉 |
| **主/宾语泄漏率** | 过滤后仍出现的敏感节点比例 | 应被阻断的全部敏感节点 | 只测主语方向忽略宾语方向 |

## 5. 合规保存与独立复算

- 原始查询与工具参数按敏感等级脱敏并存哈希，审批人仅存匿名哈希，保留期按业务合规与审计要求设定（常见 90–180 天）；
- 账本写入归平台，评测与风控读只读副本，严禁机制负责人既当运动员又当裁判员；
- **最小落盘启动顺序（以样本达标为出口）**：锁死四个口径 → 落表接入至少 200–500 条历史轨迹或回放样本 → 跑出基线分布与五轮噪声 → 抽检 100 条放行查询与 100 条拦截决策 → 换人按同一张表复算无偏差后才准进入试点评审。

**出处**：[feasibility](../../../10_topics/re-06-measure/feasibility/mechanism.md) · [metrics](../../../10_topics/re-06-measure/metrics/mechanism.md) · [trace](../../../10_topics/re-06-measure/trace/mechanism.md) · [结论总表](../../../10_topics/conclusions.md)（E-18 / E-39）

> 回 [02 目录](../README.md) ｜ 下一节 [02-evaluation](02-evaluation.md)
