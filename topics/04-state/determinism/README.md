---
status: draft
updated: 2026-11-14
rq: [RQ3]
evidence: [E-07, E-09, E-17, E-41] # 原 E-06 已于 2026-11-11 撤回
---

# 时刻 6 · 跨运行：受控变体包络、快照隔离与过程等效性

> **2026-11-14 升级（`E-41`）**：此前本页仅凭 `SLB`（单次轨迹）和设计提案撑住边界，现已补入三路真实机制锚：**① [`Controlled Variation Space`](../../../src/papers/2610.06255-controlled-variation-space/digest.md)**（`probation` 概念包络模型：工作态与权威态隔离 + `π_i` 流程等效验收 + 防改测 `c7`）；**② [`oxigraph`](../../../src/open-source/oxigraph-oxigraph/digest.md)**（`admitted` 代码核实：`Store::snapshot()` 消除并发读取漂移）；**③ [`altk-evolve`](../../../src/open-source/agenttoolkit-altk-evolve/digest.md)**（`probation` 代码核实：`reconcile_decisions` 来源对账 + `PreparedWrites` 写前 SHA-256 收据）。目前仍缺**跨运行同任务重复试验的端到端实证通过率曲线**，故本能力在交付物仍定级 `C`（组件与边界就位、实证待补）。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | **3 条原有判断 + 3 条物理组件/包络边界（`E-41`）** |
| digest 吸收 | SLB 零关联 / 形式语言方差 / EvoMem stop 门 + `Controlled Variation Space` + `Oxigraph Snapshot` + `altk-evolve` 收据（见 [mechanism](./mechanism.md)） |
| 未发现 / 开放 | 3 条（缺跨运行实证一致性曲线，见下） |
| 下一步 | 3 条开放问题（见下） |
| 最后扫描 | **2026-11-14** |
| 覆盖 | 跨运行一致性/过程等效性/存储快照与写对账；不含单次落盘授权细节（[commit-gate](../../01-constraint/commit-gate/README.md)） |


## 位置

不在单次执行内部的任何时刻，而在两次执行之间。它约束的不是某一步，而是「同一输入应得同一结论」这个性质。

## 问题

同一份需求，两次转换得到不同本体；同一个数据集，两次分析得到不同结论。这类不一致在人工流程里可以靠评审收敛（`推测`）；在 AI 辅助时代，它变成工程问题：

> **如何保证同一输入，每次运行都收敛到等价产物？**

**2026-11-14 核心转向（[Controlled Variation Space](../../../src/papers/2610.06255-controlled-variation-space/digest.md)）**：受 GPU 数值归约与动态批处理影响，即使冻结 `temp=0`，要求 LLM 两次吐出逐字/逐代码结构相同的产物也是伪命题；正确工程问题是将非确定推理关进**变体空间 `B_i`（工作态）**，在前固定不变的**流程投影 `π_i` 与只读退出门 `G_i`（含反篡改条件 `c_7`）**验收后，才晋升为权威流程状态 `s_i^+` 并存盘结构化审计工件 `R_i`。

本仓库把它拆为四段实体控制（`E-41`）：
1. **读一致性（`oxigraph` `admitted`）**：同一工作流用 `Store::snapshot()` 锁定存储视角，消除多步检索期间并发写造成的隐性非确定漂移。
2. **包络隔离与流程等效验收（`Controlled Variation Space` `probation`）**：允许 `B_i` 内产生多条代码/命名路径，但退出校验与依存白名单目录强制对 Agent 只读。
3. **写前对账与锁内禁调 LLM（`altk-evolve` `probation`）**：通过 `reconcile_decisions` 拦截幻觉/伪造 ID 与 `PreparedWrites` SHA-256 提交（注意同进程 `PluginManager.reset()` 钩子覆盖陷阱与单进程限制）。
4. **过程与结果独立验证（`SLB` `E-07/E-09` `admitted`）**：防止“程序抄推理草稿错误答案（9.1% 继承率）”带来的假稳定性。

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

## 另一类不一致：冗余与错误继承

形式化求解中存在一种典型模式：模型在推理轨迹里已经把答案算出来了，程序里又重算一遍（冗余）；少数情况下，程序直接继承轨迹中的答案，包括错误答案（继承）。

> 一手数字（[SLB digest](../../../src/papers/2611.02395-solver-like-behavior/digest.md) §4.1–4.2；规模增长见原文 §1）：85% 轨迹含 SLB、24% 推理 token 是 SLB；但 77–89% 程序仍独立重算，只有 163/1,791（≈9.1%）继承轨迹答案（47 hardcoded / 88 partly fixed / 28 steered）。SLB token 在 Meeting Planning 上随实例规模增长（最小题→最大题近三倍），Calendar/BlocksWorld 不增长（原文 §1）；轨迹答案错时，继承会把错误带进输出，继承路径上的形式化保证随之失效。`已核` → [E-07](../../conclusions.md) / [E-09](../../conclusions.md)

工程含义（`推测`）：**「形式化 → 求解」这条链上，形式化产物的正确性必须被独立验证**，不能因为走了求解路径就默认可靠。

## 失效模式（本页归纳，`推测`）

- **把多样性当噪声。** 多次运行不一致被当作模型随机性接受，而不检查输入侧是否有缺口。
- **用文本相似度度量收敛。** 语义等价但表述不同的产物被判为不一致，反之亦然。
- **锚点本身漂移。** 本体升级后，历史产物无法与新版锚点比对。
- **无回滚。** 一次错误的约束收紧可能污染后续运行，且无法定位是哪一版引入的。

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
| 相邻主题 | [memory](../memory/README.md) · [trace](../../06-measure/trace/README.md) · [00-harness/context](../../00-harness/context.md) |
