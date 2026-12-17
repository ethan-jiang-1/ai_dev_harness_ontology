---
status: draft
deliverable_status: draft
updated: 2026-11-28
target: 架构师 / 研究者
basis: E-01, E-05, E-07–E-09, E-12, E-14, E-17–E-25, E-27, E-33–E-43, C-03, C-04（撤回清单见 04-evidence/01-ledger.md）
---

# 03 · 机制参考：六个位置、三根分类轴与证据边界

> **读者**：架构师 / 研究者 ｜ **回答**：为什么是这些位置与执行形态、证据边界在哪 ｜ **不回答**：具体怎么做（去 [02](../02-engineering-playbook/README.md)）、今天能做成什么（去 [01](../01-capability-status/README.md)）、业界实证现状（去 [10](../10-production-landscape/README.md)）。
>
> **状态**：`draft` ｜ **证据基座**：已同步至 `E-33..E-43`（含 `E-23/E-25/E-27`），撤回清单 W 表见 [04-evidence/01-ledger](04-evidence/01-ledger.md#w-table) ｜ **定性与红线**：[SCOPE.md](./SCOPE.md)。

## 30 秒结论

1. **约束强度不是好坏，是适用面更窄**：越靠近动作与提交端的硬机制，能直接阻断的失效类别越窄，但可核查性越强；定位必须查覆盖率矩阵，不查单轴直线。详见 [01-overview](01-chapters/01-overview.md#sec-0-3)。
2. **六个位置均已有 2026 活跃代码或实证锚点，但各自都有硬失效面**：动作端外部策略引擎防不了内容语义欺诈（R-Judge 23.6%）且缺前提字段即误报雪崩；校验端两套独立 SHACL 引擎同存空目标默认放行；提交端 OS/HTTP 延迟提交闸在并发挂起 ≥2 时实用率骤降（90%→62%）；跨运行确定性仍无法靠参数锁死。详见 [01-overview](01-chapters/01-overview.md#02-今天能确认什么机制行为不是效应验证)。
3. **尚待关闭的承重缺口是同本体跨位置对照与覆盖率实测（M1/M2）**：本份提供分类、因果机理与失效边界，不把架构推导包装成同题对照效应量。详见 [01-overview](01-chapters/01-overview.md#sec-0-3)。

## 目录（全层级 `01..N` 连续编号）

| 板块 | 用途 | 入口 | 路径 |
|---|---|---|---|
| **主线章节** | 机制摘要、主张读法与能确认什么 | [01-overview](01-chapters/01-overview.md) | `20_deliverables/03-mechanism-reference/01-chapters/01-overview.md` |
| | 阅读导览与时间路径 | [02-guide](01-chapters/02-guide.md) | `20_deliverables/03-mechanism-reference/01-chapters/02-guide.md` |
| | 主张类型、四轴、六位置与覆盖矩阵 | [03-map](01-chapters/03-map.md) | `20_deliverables/03-mechanism-reference/01-chapters/03-map.md` |
| | 边界、反例与可证伪条件 | [04-boundaries](01-chapters/04-boundaries.md) | `20_deliverables/03-mechanism-reference/01-chapters/04-boundaries.md` |
| | 验收、五条测量缺口（M1–M5）与数据需求 | [05-acceptance](01-chapters/05-acceptance.md) | `20_deliverables/03-mechanism-reference/01-chapters/05-acceptance.md` |
| | 与 01/02/10 的关系与维护约定 | [06-relations](01-chapters/06-relations.md) | `20_deliverables/03-mechanism-reference/01-chapters/06-relations.md` |
| **六个位置** | 位置卡总览与 01 上下文 → 06 提交 → 07 谱外 | [02-positions/](02-positions/README.md) · [01](02-positions/01-context.md) · [02](02-positions/02-memory.md) · [03](02-positions/03-evidence.md) · [04](02-positions/04-checker.md) · [05](02-positions/05-action.md) · [06](02-positions/06-commit.md) · [07](02-positions/07-outside.md) | `20_deliverables/03-mechanism-reference/02-positions/` |
| **横切分析** | 覆盖率矩阵 · 执行形态 · 测量标尺 | [01-coverage](03-across-positions/01-coverage.md) · [02-execution-forms](03-across-positions/02-execution-forms.md) · [03-measurement](03-across-positions/03-measurement.md) | `20_deliverables/03-mechanism-reference/03-across-positions/` |
| **证据台账** | 结论与 W 表 · 证据边界 · 证据缺口 | [01-ledger](04-evidence/01-ledger.md) · [02-boundaries](04-evidence/02-boundaries.md) · [03-gaps](04-evidence/03-gaps.md) | `20_deliverables/03-mechanism-reference/04-evidence/` |
| **查阅工具** | 术语 · Placement 五步 · 读者检查 · 模板 · Claim 走查 | [01-glossary](05-reference/01-glossary.md) · [02-placement](05-reference/02-placement.md) · [03-reader-checks](05-reference/03-reader-checks.md) · [04-templates](05-reference/04-templates.md) · [05-claim-walkthrough](05-reference/05-claim-walkthrough.md) | `20_deliverables/03-mechanism-reference/05-reference/` |

## 阅读顺序

| 时间 | 读什么 |
|---|---|
| 10 分钟 | 本页 → [01-overview](01-chapters/01-overview.md) → [02-placement](05-reference/02-placement.md) |
| 30 分钟 | [02-guide](01-chapters/02-guide.md) → [03-map](01-chapters/03-map.md) → [05-claim-walkthrough](05-reference/05-claim-walkthrough.md) → [04-boundaries](01-chapters/04-boundaries.md) → [01-ledger](04-evidence/01-ledger.md) |
| 评审/深读 | 位置卡（`01→07`）→ `03-across-positions/` → `04-evidence/` → `05-reference/` |

## 维护

- 计数、撤回清单与证据状态以 [04-evidence/01-ledger](04-evidence/01-ledger.md) 为准；改判断先改 `10_topics/`，再回写位置卡与台账。
- 术语来源读法见 [01-glossary](05-reference/01-glossary.md#term-sources)；早期历史长版《约束强度谱》已迁至 `meta/archive/2026-11/03-constraint-spectrum-legacy.md` 归档，不再作为现役正文。
- 本页只做索引；不新增判断，不复制正文。
