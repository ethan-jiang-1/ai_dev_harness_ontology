---
status: draft
deliverable_status: draft
updated: 2026-11-14
target: 决策者 / 工程负责人
basis: E-01, E-05, E-07–E-09, E-12, E-14, E-15, E-17–E-25, E-27, E-33–E-41, C-01–C-04（E-02–04/06/10–11/13/16/26 已撤回，W 表见 91-canonical）
---

# 01 · 现状：本体接进 harness，今天能完成什么

> **读者**：决策者 / 工程负责人 ｜ **回答**：今天能做成什么、不能承诺什么 ｜ **不回答**：具体怎么做（去 02）、为什么是这些位置（去 03）。
>
> **状态**：`draft` ｜ **计数**：A=3 / B=8 / C=1 / 非本体=1 / gap=1 ｜ **证据重置与补证**：W 表见 [canonical §5](02-sections/91-canonical.md#5-撤回与历史w-表)；2026-11-14 Wave-2 补入 E-21/E-33–E-41，闭环证据契约（#4→B）、checker（#5→B）与进程外边界延迟提交闸（#13→B）。
>
> **本页只做索引**。正文从 [00-overview](02-sections/00-overview.md) 开始；判定规则在 [02-map §2.1](02-sections/02-map.md#21-判定口径)。**改/建前必读 [SCOPE.md](./SCOPE.md)**（初心/定性/边界/红线/发挥空间）。

## 30 秒结论

1. 最确定的角色是「可求值的约束/查询对象」，不是「更懂业务的提示词」；有引擎或开 `strict` ≠ 会拦 ≠ 校验公理 ≠ 有授权（E-20、E-36），且双独立 SHACL 引擎同存「空靶默认 `conforms=True`」陷阱（E-38）。详见 [overview §0.2](02-sections/00-overview.md#sec-0-2)。
2. 最大知识增益来自薄语义层：点位语义 +54.6pp，投影只再加 +19.8pp（E-12；单工厂/9 任务）；对强推理模型乱塞大段汇总式语义层反会诱发停查工具（`68%→31%`，E-36）。详见 [overview §0.1](02-sections/00-overview.md#01-案例一个工厂的-9-个任务)。
3. 动作闸、证据契约、结构 checker 与进程外延迟提交闸均已达 `B 可试点`（受控边界）：外部 Cedar/MFOTL 动作闸不可被神经步级守卫替代（`StepSafe` 仍漏检 `10.9%` 危害轨迹，E-34/E-35/E-40）；`VeriGraph` 证据 DAG 与双 SHACL 引擎补上 `#4/#5`（仅旁路/离线边界），`KAIROS`/`oxigraph`/`altk-evolve` 补上进程外 OS/proxy 写闸 `#13`（仍受并发 hold`≥2` 实用率降至 `62%` 与混淆载荷盲区所限，E-39）；`#14` 跨运行确定性（E-41）保留 `C`、`#11` 推理期（`W-05`）保留 `gap`。详见 [overview §0.2](02-sections/00-overview.md#sec-0-2)。

> 如果只做一件事：先对齐点位语义（tag 名/单位/质量码），再建账本；见 [overview §0.4](02-sections/00-overview.md#sec-0-4)。

## 目录

> 编号规则：目录号（`02-sections`）= 书里的第几块；文件号（`02-map`）= 第几章/第几页；同号不同层正常。若预览器不解析相对链接，按「路径」列在文件树里打开（目录行给出目录）。

| 用途 | 读 | 路径 |
|---|---|---|
| 现状摘要、案例、三条判断、A/B/C/D 表 | [00-overview](02-sections/00-overview.md) | `deliverables/01-capability-status/02-sections/00-overview.md` |
| 怎么读、按什么顺序 | [01-GUIDE](02-sections/01-GUIDE.md) | `deliverables/01-capability-status/02-sections/01-GUIDE.md` |
| 能力矩阵、判定口径、X1–X9 verdict | [02-map](02-sections/02-map.md) | `deliverables/01-capability-status/02-sections/02-map.md` |
| 六组能力条目 | [03-capabilities](03-capabilities/README.md) | `deliverables/01-capability-status/03-capabilities/README.md` |
| 边界、反例、证据边界 | [04-boundaries](02-sections/04-boundaries.md) | `deliverables/01-capability-status/02-sections/04-boundaries.md` |
| 验收、期待与数据需求 | [05-acceptance](02-sections/05-acceptance.md) | `deliverables/01-capability-status/02-sections/05-acceptance.md` |
| 决策记录（把 A/B/C/D 走一遍） | [09-decision-record](02-sections/09-decision-record.md) | `deliverables/01-capability-status/02-sections/09-decision-record.md` |
| 术语与内码 | [90-glossary](02-sections/90-glossary.md) | `deliverables/01-capability-status/02-sections/90-glossary.md` |
| 计数、阈值、W 表 | [91-canonical](02-sections/91-canonical.md) | `deliverables/01-capability-status/02-sections/91-canonical.md` |
| K0–K4 来源 | [92-k-ladder](02-sections/92-k-ladder.md) | `deliverables/01-capability-status/02-sections/92-k-ladder.md` |
| 空表模板 | [93-templates](02-sections/93-templates.md) | `deliverables/01-capability-status/02-sections/93-templates.md` |
| 数据表（工作底稿） | [09-data/](09-data/) | `deliverables/01-capability-status/09-data/` |

## 阅读顺序

| 时间 | 读什么 |
|---|---|
| 10 分钟 | 本页 → [overview §0.2–§0.4](02-sections/00-overview.md) |
| 30 分钟 | [01-GUIDE](02-sections/01-GUIDE.md) 的五页路径：overview → map §2.1 → decision-record → boundaries §4.3 → acceptance §5.2 |
| 评审/深读 | 04-boundaries → 05-acceptance → 91-canonical → 90-glossary |

## 维护

- **计数以 [91-canonical](02-sections/91-canonical.md) 为准**；本页不重复计数细节。
- 改判定：先改 [02-map §2.1](02-sections/02-map.md#21-判定口径)，再改 canonical 与 overview。
- 术语来源：`N:` / `local` 的读法与标准清单见 [90-glossary §0](02-sections/90-glossary.md#term-sources) 与 [规范主干](../../topics/trunk.md)。
- 本页只做索引；不新增判断，不复制正文。
