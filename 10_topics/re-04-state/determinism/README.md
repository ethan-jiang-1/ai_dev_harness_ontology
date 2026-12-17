---
status: draft
updated: 2026-12-17
rq: [RQ3]
evidence: [E-07, E-09, E-17, E-41] # 原 E-06(2026-11-11) 与 2610.06255(2026-11-28) 已撤回
---

# 时刻 6 · 跨运行：快照隔离、写前对账与过程等效性

> **2026-11-28 源头质量对账（`E-41`）**：原纯概念文 `2610.06255`（0 实验）已于 2026-11-28 审计移出（[tombstone](../../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-06255)）；本页现役由三路实证/源码锚支撑：**① [`oxigraph`](../../../00_src/open-source/oxigraph-oxigraph/digest.md)**（`admitted` 代码核实：`Store::snapshot()` 消除并发读取漂移）；**② [`altk-evolve`](../../../00_src/open-source/agenttoolkit-altk-evolve/digest.md)**（`probation` 代码核实：`reconcile_decisions` 来源对账 + `PreparedWrites` 写前 SHA-256 收据）；**③ [`SLB`](../../../00_src/papers/2611.02395-solver-like-behavior/digest.md)**（`admitted`：`E-07/E-09` 过程与结果独立验证）。因仍缺**跨运行同任务重复试验的端到端实证通过率曲线**，本能力在交付物保持 `C 只能设计`。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | **3 条原有判断 + 3 路源码/实证组件边界（`E-41`）** |
| digest 吸收 | SLB 零关联 / 形式语言方差 / EvoMem stop 门 + `Oxigraph Snapshot` + `altk-evolve` 收据（见 [mechanism](./mechanism.md)） |
| 未发现 / 开放 | 3 条（缺跨运行实证一致性曲线，见下） |
| 下一步 | 3 条开放问题（见下） |
| 最后扫描 | **2026-11-28** |
| 覆盖 | 跨运行一致性/过程等效性/存储快照与写对账；不含单次落盘授权细节（[commit-gate](../../re-01-constraint/commit-gate/README.md)） |


## 位置

不在单次执行内部的任何时刻，而在两次执行之间。它约束的不是某一步，而是「同一输入应得同一结论」这个性质。

## 问题

同一份需求，两次转换得到不同本体；同一个数据集，两次分析得到不同结论。这类不一致在人工流程里可以靠评审收敛（`推测`）；在 AI 辅助时代，它变成工程问题：

> **如何保证同一输入，每次运行都收敛到等价产物？**

本仓库把跨运行确定性的底层工程控制拆为三段现役组件（`E-41`；原纯概念文 `2610.06255` 已于 2026-11-28 移出）：
1. **读一致性（`oxigraph` `admitted`）**：同一工作流用 `Store::snapshot()` 锁定存储视角，消除多步检索期间并发写造成的隐性非确定漂移。
2. **写前对账与锁内禁调 LLM（`altk-evolve` `probation`）**：通过 `reconcile_decisions` 拦截幻觉/伪造 ID 与 `PreparedWrites` SHA-256 提交（注意同进程 `PluginManager.reset()` 钩子覆盖陷阱与单进程限制）。
3. **过程与结果独立验证（`SLB` `E-07/E-09` `admitted`）**：防止“程序抄推理草稿错误答案（9.1% 继承率）”带来的假稳定性。

## 本体的两种用法（方向相反）

| 用法 | 方向 | 作用 |
|---|---|---|
| 本体作为**约束** | 生成时限制 | 缩小解空间，减少可选路径 |
| 本体作为**锚点** | 生成后比对 | 度量漂移，判定两次产物是否等价 |

常见讨论多讲前者；本页认为后者的价值被低估（`推测`）：**没有锚点就无法知道漂移发生了**，而漂移可能是缓慢且无声的。

## 漂移的可度量性

一个可操作的度量方式（设计提案，`推测`）：

1. 固定输入，跑 N 次（不同种子 / 不同温度 / 不同模型）。
2. 把每次产物投影到本体结构（概念集、关系集、约束集）。
3. 比较投影后的结构差异——不是比较自然语言文本。
4. 差异持续存在的部分，先按「输入未确定」处理，回到输入侧补信息；这是工作假设，不是已证结论。

第 4 步是关键：**一部分漂移是输入不完备的信号，而不是模型不稳。** 这是本页的操作假设（`推测`），不是 EvoMemState 的结论——EvoMemState 给的是状态结构与 stop 门，digest 没有报告跨运行重放。原类比来源 E-06（Diagnose Workflow）已于 2026-11-11 撤回，此步仅保留为工作假设（`推测`），不再挂 [E-06](../../conclusions.md) 作定锚。

## 开放问题

- 结构比对能否自动化到可用？需要本体提供可比较的投影。
- 逐次运行的一致性，与单次的正确性，孰先优化？
- 本体能否作为「测试集」——一组必须成立 / 必须不成立的事实对？

## 文件地图

本页即 dashboard（薄页，未拆 findings/frontier）；机制/实施见 [mechanism](./mechanism.md)。

| 想知道 | 去 |
|---|---|
| 三条不一致路径 / 锚点与归因规则 | [mechanism](./mechanism.md) 的「三条不一致路径」「锚点」「归因规则」 |
| SLB 量与准确率无关（+0.007/+0.005）、形式语言 0.03–0.20 / 方差 0.123 | [mechanism](./mechanism.md) 的「SLB」 |
| EvoMem stop 门（检索 <80% / 冲突 >20% / 无评分器） | [mechanism](./mechanism.md) 的 stop condition |
| SLB TCO 与决策线 | [mechanism](./mechanism.md) 的「组织/成本」 |
| 实施决策 / 数据/接口 / 第一个 sprint / 客户指标 | [mechanism](./mechanism.md) 的「实施与客户价值」 |
| 相邻主题 | [memory](../memory/README.md) · [trace](../../re-06-measure/trace/README.md) · [00-harness/context](../../00-harness/context.md) |
