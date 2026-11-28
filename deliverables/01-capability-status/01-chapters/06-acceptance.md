---
status: draft
updated: 2026-11-12
parent: ../README.md
---

# 5. 验收与缺口

> 本章回答：距离与期待。 ｜ 读完你应该能：写出一页 go/no-go 前必须量什么。

### 5.1 距离：还差什么，差多远

| 缺口 | 现在有什么 | 补它需要什么 | 仓库内能否推进 | 量级（工程估算，非 E） |
|---|---|---|---|---|
| false-veto / 误拦率 | E-34/E-35/E-40 已补外部动作闸（POLAR 原锚仍 W-03） | 领域内 W-03 shadow 200–500 + 100 blocked 标注 + `StepSafe` 在线联合时延 | 部分：有评测方法；标签与在线串联仍需仓外 | 待本域标定 |
| 写路径授权 | **E-39 已补 `KAIROS` OS/HTTP 边界延迟提交 + `Guarded Commits` + `oxigraph`/`altk-evolve`** | 并发 hold≥2 排队调优、编码混淆外传防线、生产持久写指标 | 部分：架构与代码基线已备 | 试点级 |
| 独立复现 | 现役所有 E 均为 `已核`/`推测`，无 `已证`（现行在库计数见 [state.md](../../../meta/status/state.md)） | 仓库外复现记录 + `EXP-xxx` 指针 | 否 | 不确定 |
| 跨域效度 | **E-37 (`VeriGraph`/`GraphRail`) 与 E-38 (`HRKG-HD`) 已扩到表格科学/多跳 QA/长文档**，仍缺工业与开放域通用闭环 | 更多跨领域与长文档独立复现 | 部分：可继续 desk research | 数个来源 |
| 接地等级校准 | **E-37 已以 Typed DAG + 6 状态表替代模型自评（仍限表格与 QA 旁路）** | 跨领域 span/因果绑定检验与 `probation` 源满 6 月复查 | 部分：旁路已有基线 | 跨领域补正 |
| 第二个 read-path 实现 | `trustgraph`（post-filter）+ `sparql-llm`（VoID 词表校验） | 同构端点可比泄漏率/时延对照评测 | 部分：双代码均已入库 | 评测对账 |
| 跨运行确定性 | **E-41 已补 `oxigraph` 快照、`altk-evolve` 和解、`SLB` 基线与概念包络** | 跨 `N` 次端到端重放通过率与延迟开销曲线 | 部分：设计+组件就绪，实验需仓外 | 缺重放实验 |
| 单位成本 | 公式有，单价全空 | 人周价、审批分钟价、事故成本、token 单价 | 否，需业务输入 | 不是研究问题 |
| 多智能体共享本体 | 空白 | 可判定设计 + 证据 | 部分：可继续扫 | 无路径 |

> **不要把这些缺口变成交付前置。** 本仓库不设实验、不请求客户资产；缺口是研究地图，不是签核门（[ADR 0007](../../../adr/0007-no-external-asset-gate.md)）。
>


<a id="9-期待与数据需求验收规格"></a>
### 5.2 期待与数据需求（验收规格）

> 这一节不是结论，是**把期待写成可证伪的句子，再倒推需要什么数据**。数据缺在哪里，就回 `topics/` 或 `frontier` 补；不在交付物里补。所有数字都是「要量什么」，不是「已经量到」。这是验收规格（非 E）。
>
> **K 代号**：K0–K4 是论文条件代号，不是标准；X1/X2 用「原始点位 / 点位语义 / 知识投影文本」描述，K 只在括号里回查。定义见 [K 页](../02-reference/03-k-ladder.md)。

| # | 期待（可证伪） | verdict（2026-11-11 修订） | 支持它需要的数据 | 现在的证据 | 缺口 | 没过怎么办 |
|---|---|---|---|---|---|---|
| X1 | 在目标域，点位语义相对原始点位（论文 K1 vs K0）的 primary-trap avoidance ≥ +10pp | `supported（限定）` | 3 个代表性任务的 K0/K1 回放，同一模型；primary-trap 标注 | E-12 单工厂 +54.6pp | 跨域；目标域基线 | 停在点位语义，不做投影；先查单位/别名覆盖 |
| X2 | 知识投影文本相对点位语义（论文 K2 vs K1）的增益 ≥ +5pp，且投影 ≤60k 字符 | `supported（限定）` | K1/K2 回放；字符数；维护人日；顺序消融 | E-12 +19.8pp，单工厂 9 任务 | 跨域；多设备；顺序迁移 | 停在点位语义；不投影 |
| X3 | 目标流量上 `p_h` 的 95% CI 下界 > `p_min = 2% + c/(0.929Q)`（c=每次编译成本，Q=每问 token 预算），且 p95 不超预算 | `conditional` | `p_h`、miss penalty、`c`、`Q`、p95、轮次；shadow 1,600–2,000 | E-08/E-14 公式；[e3 数据表](../03-data/e3-compilation.md) | 自己的流量分布 | 不编译；先 shadow 量 `p_h`、`c`、`Q`（smoke 100–200；[标定](../../../topics/03-knowledge/compilation/mechanism.md#p_h-calibration)） |
| X4 | checker 结构零假阴（`targeted > 0` 与 `DASH.FailureResult` 双检）+ 离线长依赖语义审计 | `supported（限定，结构/离线；开放域语义待旁路）` | 双引擎测试矩阵；`focusNodes` 非空率；语义采样成本 | E-38（`pySHACL`+`TopQuadrant`+`HRKG-HD`） | 开源测试与在线低延语义裁决 | 止步结构/离线门；禁用单 Judge 托底 |
| X5 | 动作闸外部强类型/因果时序拦截 + 神经前缀语义复核，harm 降且良性调用不崩 | `supported（限定，外部强类型/时序闸门）` | `timestamp/approval/call↔return`Trace；shadow 200–500/blocked；可逆性分按 W-03 | E-34/E-35/E-40；E-15 参照 | 本域 false-veto 与串联时延 | 不上仅靠 Prompt/权重拒答；`StepSafe` 禁替硬闸 |
| X6 | 记忆层 CMR 或 Acc@complete 相对基线 ≥ +10pp，merge precision ≥90% | `supported（限定）` | registry on/off；200 incoming units；CMR/merge precision/Acc@complete | E-05/E-17/E-36；[e6 数据表](../03-data/e6-memory.md) | 自己的域；false merge 传播 | 不做 registry；先修抽取 |
| X7 | 读路径过滤在 object 方向也不泄漏 | `supported（限定）`（存在）/ **`unknown`**（object） | 第二个 post-filter 实现；object 方向用例；异常 policy 用例 | E-20/E-21；[e7/e8 代码](../03-data/e7-e8-code.md) | 第二个 post-filter 实现 | 标「单实现」；不当授权 |
| X8 | 进程外 OS/proxy 写闸（`KAIROS`）压低越权落盘，并发 hold 队列可控且摘要和解可追 | `supported（限定，进程外 OS/proxy 边界）` | 边界截获率、并发 hold≥2 比例、SHA-256 收据与和解日志 | E-39（`KAIROS`/`Guarded Commits`/`oxigraph`/`altk-evolve`） | 并发多 hold 实用率恢复、混淆外传防护 | 收紧 hold 上限（`<2`）；禁依赖同进程 `_authorize` |
| X9 | 跨运行产物收敛可度量（固定读快照+和解+Deterministic Envelope 重放） | **`unknown`（组件已定锚 E-41，重放曲线缺）** | 同一输入重复 `N` 次运行；投影/状态漂移归因；吞吐曲线 | E-41（`oxigraph`+`SLB`+`altk-evolve`+`2610.06255`） | 跨 `N` 次重放对比实测数据 | 保持 `C 只能设计`；先采集多轮基线 |

**怎么用**：每条期待都是一次 go/no-go 的候选；先量「支持它需要的数据」那一列，量不出来就写「未知」，不要用「通用经验」补。

**第一轮底稿**：[`data/`](../03-data/) 里有 e3/e4/e5/e6/e7-e8 数据表与 [P0 源扫描](../03-data/p0-source-scan.md)。它们是工作底稿，不是交付正文；正式引用仍走 E-xx。

**详细执行计划**：[plan.md](../../../meta/archive/2026-11/plans/01-capability-status.md)（覆盖审计、现有 digest 回抽、需要新 `src/` 的来源、WBS、排期、DoD、停止规则）。

<a id="8-与另外两份交付物的关系"></a>
