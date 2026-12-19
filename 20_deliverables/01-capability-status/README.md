---
status: draft
deliverable_status: draft
updated: 2026-12-17
target: 决策者 / 工程负责人
basis: E-01, E-05, E-07–E-09, E-12, E-14, E-17–E-25, E-27, E-33–E-43, C-01–C-04（撤回清单 W 表见 02-reference/02-canonical.md）
---

# 01 · 现状：本体接进 harness，今天能完成什么

> **读者**：决策者 / 工程负责人 ｜ **回答**：今天能做成什么、不能承诺什么 ｜ **不回答**：具体怎么做（去 [02](../02-engineering-playbook/README.md)）、为什么是这些位置（去 [03](../03-mechanism-reference/README.md)）。
> **状态**：`draft` ｜ **计数**：A=3 / B=8 / C=1 / 非本体=1 / gap=1（详见 [口径总表](02-reference/02-canonical.md)） ｜ **定性与红线**：[SCOPE.md](./SCOPE.md)。

## 30 秒结论

1. **最确定的角色是「可求值的约束与查询对象」，不是「更懂业务的提示词」**：有引擎或开严格模式不等于会拦、不等于校验公理、更不等于有授权；两套独立 SHACL 引擎还同存「空目标默认放行」陷阱。详见 [01-overview](01-chapters/01-overview.md#sec-0-2)。
2. **最大知识增益来自薄语义层**：工业单工厂 9 任务（5 读数解释 + 4 事故诊断，`probation`；4/9 任务在 K1 已触顶）中，点位语义单层相对裸点位 +54.6pp，再叠投影只额外 +19.8pp；对强推理模型硬塞汇总式说明书会诱发停查工具：**停查工具的回合**准确率 68%→31%，强模型 + 语义层这一整臂的总费用为 1.86×（不是停查回合内成本）。详见 [01-overview](01-chapters/01-overview.md#01-案例一个工厂的-9-个任务)。
3. **动作闸、证据图、结构校验器与进程外延迟提交闸均已进入可试点边界（B）**：外部动作授权不可被神经步级守卫替代（StepSafe-8B 仍漏检 `10.9%` 危害轨迹）；证据 DAG 与 SHACL 补上旁路/离线判定；进程外 OS/HTTP 写闸补上延迟提交（受并发 `≥2` 实用率降至 `62%` 与混淆载荷所限）；跨运行确定性仍停留在设计级（C），推理期无活跃实证仍为 gap。详见 [01-overview](01-chapters/01-overview.md#sec-0-2)。

> **实验条件注**：+54.6/+19.8pp 是单工厂 9 任务（5 读数解释 + 4 事故诊断，`probation`；4/9 在 K1 已触顶；作者-judge κ=0.696，仅 7 trial）的**修订版 rubric**（0.605→0.802）端点差；论文注册版为 0.698→0.842（原文只报告注册版 K1→K2，未单独给出注册版 K0→K1），对外审计/复现应使用注册版。两者是条件端点差，不是行业普适效应量。
>
> **术语 crosswalk**：01 的 A/B/C 是“现在能落到哪一步”的能力档位（A 可先落地 / B 可试点 / C 设计），不是 10 的证据准入等级；10 的 A 指一手生产复盘。两套标签不互相换算。
>
> **如果只做一件事**：先对齐点位语义（名称、单位、质量码），再建账本；见 [01-overview](01-chapters/01-overview.md#sec-0-4)。

## 目录（全层级 `01..N` 连续编号）

| 板块 | 用途 | 入口 | 路径 |
|---|---|---|---|
| **主线章节** | 一页摘要、案例、三条判断与计数 | [01-overview](01-chapters/01-overview.md) | `20_deliverables/01-capability-status/01-chapters/01-overview.md` |
| | 阅读导览与时间路径 | [02-guide](01-chapters/02-guide.md) | `20_deliverables/01-capability-status/01-chapters/02-guide.md` |
| | 能力矩阵、判定口径与九条核心判断 | [03-map](01-chapters/03-map.md) | `20_deliverables/01-capability-status/01-chapters/03-map.md` |
| | 六组能力条目详解 | [04-capabilities](01-chapters/04-capabilities.md) | `20_deliverables/01-capability-status/01-chapters/04-capabilities.md` |
| | 边界、反例与证据天花板 | [05-boundaries](01-chapters/05-boundaries.md) | `20_deliverables/01-capability-status/01-chapters/05-boundaries.md` |
| | 验收规格、期待与数据缺口 | [06-acceptance](01-chapters/06-acceptance.md) | `20_deliverables/01-capability-status/01-chapters/06-acceptance.md` |
| | 完整走一遍 A/B/C/D 决策记录 | [07-decision-record](01-chapters/07-decision-record.md) | `20_deliverables/01-capability-status/01-chapters/07-decision-record.md` |
| **查阅参考** | 术语与内码速查 | [01-glossary](02-reference/01-glossary.md) | `20_deliverables/01-capability-status/02-reference/01-glossary.md` |
| | 计数、阈值与撤回清单（W 表） | [02-canonical](02-reference/02-canonical.md) | `20_deliverables/01-capability-status/02-reference/02-canonical.md` |
| | 知识层级阶梯（K0–K4）来源与边界 | [03-k-ladder](02-reference/03-k-ladder.md) | `20_deliverables/01-capability-status/02-reference/03-k-ladder.md` |
| | 空表模板（决策/能力/期待） | [04-templates](02-reference/04-templates.md) | `20_deliverables/01-capability-status/02-reference/04-templates.md` |
| **数据底稿** | 8 张支撑数据与扫描底稿 | [03-data/](03-data/README.md) | `20_deliverables/01-capability-status/03-data/` |

## 阅读顺序

| 时间 | 读什么 |
|---|---|
| 10 分钟 | 本页 → [01-overview](01-chapters/01-overview.md) |
| 30 分钟 | [02-guide](01-chapters/02-guide.md) → [03-map](01-chapters/03-map.md) → [07-decision-record](01-chapters/07-decision-record.md) → [05-boundaries](01-chapters/05-boundaries.md) → [06-acceptance](01-chapters/06-acceptance.md) |
| 评审/深读 | [04-capabilities](01-chapters/04-capabilities.md) → [02-canonical](02-reference/02-canonical.md) → [01-glossary](02-reference/01-glossary.md) |

## 维护

- 计数与撤回口径以 [02-canonical](02-reference/02-canonical.md) 为准；改判定先改 [03-map §3.1](01-chapters/03-map.md#21-判定口径)。
- 术语来源读法见 [01-glossary](02-reference/01-glossary.md#term-sources) 与 [规范主干](../../10_topics/trunk.md)。
- 本页只做索引；不新增判断，不复制正文。
