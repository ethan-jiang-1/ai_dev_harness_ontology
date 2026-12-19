---
status: draft
updated: 2026-12-17
---

# plans：推进计划（现行唯一）

> **边界判据（[ADR 0016](../adr/0016-unify-meta-structure.md)）**：有 `plan_status`、有目标与验收条件、需要推进的计划放这里；没有状态机的评估报告、冷读记录、缺口盘点、评分结果放 [meta/records/workpapers/](../records/workpapers/README.md)。计划不构成判断（判断进 `10_topics/`），不进对外阅读路径。

## 规则

1. **现行至多一份**：全仓同时只能有一份 `plan_status: active` 的计划（由 [check_repo.py](../tools/check_repo.py) 强校验）。开新计划前，先把旧计划收口为 `completed` 或 `abandoned`。
2. **完成后进冷库**：状态变为 `completed` / `abandoned` 后，在收口批次将其移入 [meta/archive/YYYY-MM/plans/](../archive/2026-11/README.md)，不在本目录堆满历史计划。
3. **不另立“现在该做什么”**：全局优先级看 [current.md](../status/current.md#当前目标下一步做什么)，常设规则看 [AGENTS](../../AGENTS.md) 与 [CHARTER](../../CHARTER.md)，不在计划正文里新增常设规则。

## 命名与必填字段

文件名：`YYYY-MM-DD-<slug>.md`

| 字段 | 取值 | 说明 |
|---|---|---|
| `plan_status` | `active` / `completed` / `abandoned` | 计划专用状态；**不要用文档 `status`** |
| `updated` | `YYYY-MM-DD` | 最后一次实质修订 |
| `scope` | 短标签 | 覆盖范围 |

## 当前计划

> **当前 `plan_status: active` 计划数：1** — [2026-12-19 Harness 基础加固与减熵计划](./2026-12-19-harness-foundation-uplift.md)（P0 止血 → P1 门禁模块化与硬检 → P2 源健康审计与索引减熵 → P3 移交 owner 裁决项）。此前收口的 [2026-12-17 Harness 质量整改与评分提升计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md) 与 [2026-12-17 框架迁移与审计修复推进计划](../archive/2026-12/plans/2026-12-17-absorb-sdlc-eval-governance.md) 均已移入 [2026-12 归档](../archive/2026-12/README.md)。新立项前请先查阅 [current.md](../status/current.md#当前目标下一步做什么)。

> 2026-11-09 至 2026-11-28 已完成的 27 份历史计划（含已收口的 IA 整改、内容补强、Wave-2、交付物提质与上游源头去噪提质计划）已归档至 [archive/2026-11/plans/](../archive/2026-11/README.md#2026-11-已归档计划)。
