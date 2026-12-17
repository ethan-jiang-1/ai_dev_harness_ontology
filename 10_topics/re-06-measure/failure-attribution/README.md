---
status: draft
updated: 2026-11-14
rq: [RQ2]
evidence: [E-33]
---

# 失败出在哪一环：先诊断工作流

> 一个任务失败了，最常见的归因是「模型不够强」。这个归因不可证伪，也不可操作。这里问「失败出在角色/变量的哪一环」。
>
> **2026-11-14 补证对账**：本页此前因 Diagnose（原 E-06，position paper）与 Multi-agent（2610.36325）撤回成为薄页。**现已由 `AgentDebugX`（[EMNLP 2026 Demos 论文](../../../00_src/papers/2607.18754-agentdebugx/digest.md) + [MIT 开源实现](../../../00_src/open-source/agentdebugx-agentdebugx/digest.md)，`admitted`）补上实证底座（`E-33` / `06-L25`）**。下文中五角色/七变量部分保留为历史诊断词典参考（`推测`），其旧数字不作活证据。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | 7 条（[findings](./findings.md)） |
| 未发现 / 开放 | 4 条（[frontier](./frontier.md)） |
| 下一步 | 4 个候选（[frontier](./frontier.md)） |
| 最后扫描 | 2026-11-08 |
| 覆盖 | NL→本体接地 DSL 的失败归因；含 D-15 医学鉴别诊断的跨域类比（非迁移证据）；不含机制/过程指标（见同派子页） |

## 当前判断

### 一、结构化轨迹归因与定向重跑（E-33，已核实证）

- **结构化轨迹 Schema + 局部定位比通用反思高 `2.2×–3.2×`，但只在长轨迹和中等模型划算。** `AgentDebugX` 将异构日志归一化为 `AgentTrajectory`/`AgentEvent` + 19 类失效分类法（`taxonomy.py`），先由确定性 `HeuristicAnalyzer` 零成本扫描，再触发两轮 `DeepDebug`：Who&When（184 题 `qwen3.5-9b`）严格「责任智能体+精确步骤」`21.7%→28.8%`（Agent `47.8%→56.0%`，主要赢在 `>40` 事件长轨迹），Token 开销 `1.6×`（`8.1K→12.8K`）；GAIA 73 条失败轨迹定向重跑修回 `13/73`（整体 `55.8%→63.6%`，vs CRITIC `4/73`、Reflexion `6/73`）。`已核`（EMNLP Demos + MIT 源码，pytest 本地 `未测`）
- **模型分化上限与人类门控红线。** `qwen3.6-27b` 多轮增益收窄到 `+1.6pp`（`36.4%→38.0%`）；顶级托管长上下文模型（`gemini-3.5-flash`）单遍已最强、多轮不升；恢复重跑高风险动作仍须经 `RerunWorkflow._requires_approval` / 外部策略闸门审批，不能盲目全自动回放。`已核`（论文 + 源码）

### 二、五角色/七变量诊断词汇（历史参考，不作活证据）

> 下列出自 Diagnose / Multi-agent（均已撤回）；原标「已核」一律降为 `推测`（框架/历史参考，不作活证据）。

- **失败多归工作流，不归模型。** 输入不足、上下文缺失、模板/词汇缺口、校验弱、非局部修复都能造成同样表现。`推测`（框架）
- **五角色 + 七变量是可操作的诊断词汇。** 每个 case 填表：变量/证据/高摩擦/重设计杆/负责人。`推测`（框架）
- **校验弱 → 非局部修复 → 新错误。** 根因在 harness，不在模型；换更强判定器可能比换更强模型更有效。`推测`
- **归因前先分桶。** 映射失败、候选截断、本体覆盖缺口、排序错是四类不同失败；混在一起会把「没进池」记成「排错」。`推测`（分桶口径；D-15 实测 8.7% unmapped，D-11 给候选截断 10–20 的工程线）
- **聚合指标会掩盖 case-level。** Top-1、Top-3 与 case-level 必须同报；D-15 的聚合只 +2.5pp，个案 0.340→1.0，50% 完整度下 Top-3 反降 26.3→24.2。`推测`（单基准）
- **这是 position paper。** 单案例、无量化；不能写成「七变量已验证能预测失败」。`推测`

## 文件地图

| 想知道 | 去 |
|---|---|
| 五角色/七变量/钻井例子 | [mechanism](./mechanism.md) |
| 四条判断的证据/边界 | [findings](./findings.md) F1–F4 |
| 映射失败/候选截断/Top-1·Top-3 与 case-level | [findings](./findings.md) F5–F7；[mechanism](./mechanism.md) 的「数据/接口」「客户指标」 |
| 还缺什么、下一步 | [frontier](./frontier.md) |
| 原始论文 | [AgentDebugX 论文 digest](../../../00_src/papers/2607.18754-agentdebugx/digest.md) · [AgentDebugX 代码 digest](../../../00_src/open-source/agentdebugx-agentdebugx/digest.md) · 已撤回历史参考：[Diagnose digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-35267) · [Multi-agent digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36325) |

> 编号沿用 [digest ledger](../../../meta/archive/2026-11/full-audit/digest-ledger.md)：D-11 = Diagnose，D-15 = Multi-agent。

## 边界

- **不是实证。** 单案例、无跨系统实验；七变量非正交/非穷尽。
- **不是可打分 rubric。** 目前靠定性判断；不同实践者可能给不同 profile。
- **不预测重设计效果。** 需要前后对照。
- **口径是本页自定的。** 语义充分率/首次通过率/返工轮次/人审工时/κ 的公式，D-11 只给指标名、没给公式；跨团队比较前先对齐（`推测`）。
- **F5–F7 来自 D-15 单基准与 D-11 工程线**，不是本主题的实测；换算到 NL→本体归因仍需实验。

## 关联

- 派：[06 测量](../README.md) · 结论：[E-33](../../conclusions.md)（[原 E-06 已于 2026-11-11 撤回](../../conclusions.md)）
- 相邻：[metrics](../metrics/README.md) · [trace](../trace/README.md)
- 判定：[00-harness/verification](../../00-harness/verification.md) · [02 判定](../../re-02-judgment/README.md)
