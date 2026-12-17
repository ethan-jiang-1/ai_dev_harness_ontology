---
status: draft
deliverable_status: draft
updated: 2026-12-17
target: 工程负责人 / 架构师
basis: E-01, E-05, E-07–E-09, E-12, E-14, E-17–E-25, E-33–E-43, C-03（撤回清单见 04-appendices/06-canonical.md）
---

# 02 · 工程实施：把本体接进 harness 的做法

> **读者**：工程负责人 / 架构师 ｜ **回答**：拿本体做某件事，具体怎么做 ｜ **不回答**：值不值得做（去 [01](../01-capability-status/README.md)）、为什么是这些位置（去 [03](../03-mechanism-reference/README.md)）。
> **状态**：`draft` ｜ **计数**：A=3（R1/R10/R11）/ B=8（R2–R9）/ C=0 / gap=1（R12，不含 R0） ｜ **定性与红线**：[SCOPE.md](./SCOPE.md)。
> **证据映射**：正文不内嵌 `E` 编号；每条配方的主 E、mechanism 与「不能证明」在 [02 追溯表](04-appendices/02-traceability.md)，反查从这里进。

## 30 秒结论

1. **先定错、再选配方**：先回答错误是否可逆、是否会扩散、判定事实是否拿得到；先过准入体检（R0），再挑一条配方落地。详见 [01-overview](01-chapters/01-overview.md#02-主线)。
2. **点位语义是最大单层增益**：工业单工厂 9 任务（`probation`；4/9 在 K1 已触顶）中，点位语义单层 +54.6pp，再叠投影只额外 +19.8pp（修订版 rubric）；先做薄语义层，不要先建塔，更不要向强推理模型硬塞汇总式语义层（停查回合 68%→31%，费用 1.86×）。详见 [01-overview](01-chapters/01-overview.md#sec-0-3)。
3. **约束与判定全链已进入可试点边界（B）**：外部 Cedar 动作授权、MFOTL/OS 进程外延迟提交闸、Typed DAG 证据图、双引擎防空靶 SHACL 校验均已有 2026 活跃代码与实测锚点；受监管高风险域（R12）仍无活跃实证，保持 gap。详见 [01-overview](01-chapters/01-overview.md#04-一页结论)。

> **条件注**：+54.6/+19.8pp 是单工厂 9 任务、**修订版 rubric**（注册版 0.698→0.842；修订版 0.605→0.802）下的端点差；4/9 在 K1 已触顶，作者-judge κ=0.696 仅 7 trial。它是条件观测，不是行业普适效应量；对外复现应用注册版 rubric；O-F14 的加法分解未做交互检验，端点差不可直接相加。
>
> **如果只做一件事**：先过 R0 准入，再建账本并统一名字/单位；见 [01-overview](01-chapters/01-overview.md#sec-0-5)。

## 目录（全层级 `01..N` 连续编号）

| 板块 | 用途 | 入口 | 路径 |
|---|---|---|---|
| **主线章节** | 工程摘要、案例、主线与三条判断 | [01-overview](01-chapters/01-overview.md) | `20_deliverables/02-engineering-playbook/01-chapters/01-overview.md` |
| | 阅读导览与时间路径 | [02-guide](01-chapters/02-guide.md) | `20_deliverables/02-engineering-playbook/01-chapters/02-guide.md` |
| | 五步法、定错与选位置/形态 | [03-map](01-chapters/03-map.md) | `20_deliverables/02-engineering-playbook/01-chapters/03-map.md` |
| | R0–R12 配方索引、开源选型与参考架构 | [04-approach](01-chapters/04-approach.md) | `20_deliverables/02-engineering-playbook/01-chapters/04-approach.md` |
| | 边界、反模式与不能证明什么 | [05-boundaries](01-chapters/05-boundaries.md) | `20_deliverables/02-engineering-playbook/01-chapters/05-boundaries.md` |
| | 验收指标、停线条件与缺口 | [06-acceptance](01-chapters/06-acceptance.md) | `20_deliverables/02-engineering-playbook/01-chapters/06-acceptance.md` |
| **工程配方** | R0 + 12 条工程配方（共 13 条）总览与按顺查表 | [02-recipes/](02-recipes/README.md) | `20_deliverables/02-engineering-playbook/02-recipes/README.md` |
| | 01 准入体检（R0）· 02 知识（R1–R3）· 03 判定（R4–R5）· 04 约束（R6/R8/R9）· 05 状态（R7）· 06 离线/OBDA（R10–R11）· 07 受监管（R12） | [01](02-recipes/01-readiness-r00.md) · [02](02-recipes/02-knowledge-r01-r03.md) · [03](02-recipes/03-judgment-r04-r05.md) · [04](02-recipes/04-constraint-r06-r08-r09.md) · [05](02-recipes/05-state-r07.md) · [06](02-recipes/06-offline-obda-r10-r11.md) · [07](02-recipes/07-regulated-r12.md) | `20_deliverables/02-engineering-playbook/02-recipes/` |
| **运维闭环** | 账本 · 评测 · 成本 · 上线 · 领域映射 | [01-ledger](03-operations/01-ledger.md) · [02-evaluation](03-operations/02-evaluation.md) · [03-cost](03-operations/03-cost.md) · [04-rollout](03-operations/04-rollout.md) · [05-domains](03-operations/05-domains.md) | `20_deliverables/02-engineering-playbook/03-operations/` |
| **附录与查阅** | 接口 · 追溯 · 端到端示意 · 2026 契约包 · 术语 · 口径与 W 表 | [01-interfaces](04-appendices/01-interfaces.md) · [02-traceability](04-appendices/02-traceability.md) · [03-case](04-appendices/03-case.md) · [04-artifact-pack](04-appendices/04-artifact-pack.md) · [05-glossary](04-appendices/05-glossary.md) · [06-canonical](04-appendices/06-canonical.md) | `20_deliverables/02-engineering-playbook/04-appendices/` |

## 阅读顺序

| 时间 | 读什么 |
|---|---|
| 10 分钟 | 本页 → [01-overview](01-chapters/01-overview.md) → [01-readiness-r00](02-recipes/01-readiness-r00.md) |
| 40 分钟 | [02-guide](01-chapters/02-guide.md) → [03-map](01-chapters/03-map.md) → R0 体检 → 挑一条配方 → [04-artifact-pack](04-appendices/04-artifact-pack.md) |
| 评审/深读 | [05-boundaries](01-chapters/05-boundaries.md) → [06-acceptance](01-chapters/06-acceptance.md) → [06-canonical](04-appendices/06-canonical.md) → [05-glossary](04-appendices/05-glossary.md) |

## 维护

- 计数与阈值以 [06-canonical](04-appendices/06-canonical.md) 为准；改配方先改 `02-recipes/`，再同步 [04-approach](01-chapters/04-approach.md) 与 [06-canonical](04-appendices/06-canonical.md)。
- 术语来源读法见 [05-glossary](04-appendices/05-glossary.md#term-sources)。
- 本页只做索引；不新增判断，不复制正文。
