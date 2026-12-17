---
status: draft
updated: 2026-11-14
quality: A
enabler: "原生 `bind` 运行时环境变量锚定 + 冷启动 36K 图扩展轨迹蒸馏与带小推理器边的 DAPO 复合奖励（训练展开约 1.3× outcome-only 开销）"
based_on: card.md
claims:
  - re-02-judgment/claims
  - 10_topics/conclusions#e-37
---

# VeriGraph：把「证据接地」从模型自评标签变成执行时构建的可达性证据 DAG

> **自包含**：原文正文已核（43 页，含附录；公开代码 `RUC-NLPIR/VeriGraph`，获独立论文引用 *Every Number Has a Receipt*）。证据等级为 `已核（论文实验）`。

## 0. 三句话

1. **它问什么**：为什么带代码解释器、能跑对最终答案的 ReAct 数据分析 Agent，仍然无法证明中间自然语言主张真实源自原始数据和执行结果？
2. **它怎么做**：在运行时用三类带类型动作原语（`compute` 执行计算节点、`bind` 从既有运行时变量接地绑定、`infer` 显式写入前置前提→推理注记→派生结论）构建异构**证据有向无环图（Evidence DAG）**，再以「过程执行分 + 派生边校检分 + 终端证据子图结果分」训练模型。
3. **它发现什么**：`VeriGraph-8B` 在 4 项数据基准总均分达到 `73.68`（压过 GPT-5.4 `72.01`、Claude-4.5-Opus `73.22` 与 Qwen3-32B ReAct `70.98`），同时把原子断言的证据可恢复率 **Grounding Rate (GR)** 推高至 **`87.61%`**（对比 Claude-4.5-Opus ReAct `73.57%`、CodeAct 等 `59–78%`），证明结构化证据接地不靠「把答案猜对」副产物实现，但单靠表面高 GR 也不保证做对任务（需与准确性联合评测）。

## 1. 它解决什么问题

线性 ReAct / CodeAct 轨迹把确定的数据计算（Python 变量、SQL 结果）和模型的自然语言归纳混在一起。即便答案对了，审计人员仍无法判断某个文字断言到底引自哪次查询、哪列数值，甚至出现「代码算错了或没用上，口头报告却蒙对或篡改结论」的问题。在仓内原 `E-03`（OA-RAG 模型自评接地标签）被撤回后，本篇提供了不靠「模型自己打分」的运行期证据图构建路线。

## 2. 术语

| 术语 | 用大白话说 |
|---|---|
| 异构证据 DAG | 由原始数据节点、解释器计算节点（Compute Edge）、变量绑定接地边（Ground Edge）和语义推导边（Derive Edge）组成的有向无环图；**可执行可追溯**定义为从结论节点向后均能连通原始数据 |
| `bind` 环境强约束 | 环境只接受「引用了真实存在之运行时变量/产物」的 `bind` 调用（`paper.md:410-411`）；不存在就结构拒收，因此不用靠 LLM 事后自评是否绑定 |
| Grounding Rate (GR) | 将最终回答拆成原子断言，衡量其中多少比例能从系统暴露出的终端证据工件中完整恢复 |

## 3. 它怎么做

- **数据与基准**：TableBench（~700 单表 QA）、InfiAgent-DABench（257 单 CSV）、DSBench（466 多表长上下文任务）、DAB-Step Research（100 文档+表联合研究任务）。
- **核心机制（§3.1–§3.4）**：
  1. 用 ~36K 条教师蒸馏样例作两段冷启动：先 `Atomic SFT` 学单个原语前置/后置条件，再 `Trajectory SFT` 学多轮图拼接；
  2. RL（DAPO）采用层次复合奖励 `R = R_process + R_infer + R_outcome`：执行成功奖计算骨架、`Verify(q, P_i, r_i, c_i) ∈ {-0.5, +1}` 奖惩推导边语义连贯性（`R_infer`）、LLM-judge 联合终端提取子图 `G*` 与答案给终端分（展开批推理校验开销控制在 `outcome-only` 的约 `1.3×`）。
- **具体例子（Fig. 4c 补货案例，`p. 9`）**：结论「`Prioritize Warehouse A`」向上回溯到派生边 `c3: risk highest` ← `c2: gap = 2` & `c1: stockout in 4d` ← `bind(fmt(days), inv=120, dem=30 → days=4)` ← 原始 `WarehouseTable`，任一中间判断失实可直接定位至具体边或变量。

## 4. 结果：数字与条件

| 数字 | 条件 | 它意味着什么 |
|---|---|---|
| Overall **`73.68`** / GR **`87.61%`**（`VeriGraph-8B`） | 四基准聚合（Table 1, `p. 6`）；对比 ReAct 基线：GPT-5.4 `72.01 / 78.52`、Claude-4.5-Opus `73.22 / 73.57`、Qwen3-8B `62.35 / 59.52`、Qwen3-32B `70.98 / 71.95` | 8B 模型在开放数据表分析任务上同时追平/略超旗舰 ReAct 准确率，并把证据可恢复率拉高 **14–28pp** |
| **Prompt-Veri vs Trained VeriGraph** | §4.3 Fig. 3 右：同一提示模板下 `Prompt-Veri @ Qwen3-32B` GR 低于 `VeriGraph` 训练策略，仅高于平铺 CodeAct | 光在 Prompt 里要求输出证据图会提升一点格式意识，但**稳定产图仍须模型训练（或外部确定性图构建器分担）** |
| **w/o Traj SFT**：Overall `37.78`（`−35.90`）、TableBench `6.22`、**GR `95.01`** | §4.4 图 3 消融 | **核心警示指标设计发现**：只保局部原语合法会让模型「只说绝对能绑定的极少数废话」刷出 `95%` 接地率但交白卷——**GR 必须与任务完成率联合评估** |
| **Outcome-only RL**：Overall `65.35`（低于 SFT-only `70.42`）、GR `76.46`（低于 SFT-only `85.29`） | §4.4 同基座消融 | 只给终局答案奖励会直接诱导模型绕开证据图、退回隐式跳步（强化本仓 E-07 SLB 判断） |
| DAB-Step Content/Format `3.31 / 3.56` vs Direct GPT-5.4 `4.82 / 4.85` | Table 1（`p. 6`） | 把终端子图序列化汇报会吃散文偏好型 LLM judge 格式分，不可把表面文风低分误当证据差 |

## 5. 这些数字不能说明什么

- **只在数据分析与表格+文档域验证**：未测开源软件工程库修改、多轮客服审批或物理设备控制域。
- **推理 edge 验证依赖可作弊概率仍存在的小型外部 verifier（`Verify`）及 LLM-judge 对答案正确率评测**（§4.1 声明 QA/DA 正确性采用 LLM judge 辅以附录 D.4 一致性检查），非无误差人类金标。
- **`VeriGraph` 需要微调开源 4B/8B/14B 骨干（`Atomic+Traj SFT + DAPO`）**；直接把相同格式接口塞给未微调黑盒 API 模型的表现仅止于 `Prompt-Veri` 级别，不可直接把 `VeriGraph-8B` 分数外推为 Zero-shot Prompt 工程效果。

## 6. 工程上怎么用（本篇主角）

### 6.1 复刻顺序

1. **先把 `bind` 做成环境强校验原语**：不要让 LLM 输出「我认为引用了 A 变量」的口头脚注；所有绑定操作必须在沙箱/运行时检验引用对象 ID 与数值快照确实存在，不存在则结构性拒收重算。
2. **双尺合评（Accuracy × GR）**：上线验收严禁单独使用 Grounding Rate（防刷出 `95% GR / 6% 正确率` 的保守空转模型）。
3. **区分任务选路线**：若不能微调模型只做黑盒外挂校验，可改用 [GraphRail digest](../2611.06662-graphrail/digest.md) 的外置轻量 `0.5B/4B` 三元组提取器 + 确定性图匹配，而非指望主 Agent 靠 Prompt 自动输出完整 Evidence DAG。

### 6.2 成本与使能

| 成本 | 一次性/每次 | 量级与来源 |
|---|---|---|
| 36K 冷启动双阶段蒸馏与 DAPO 复合奖励训练 | 一次性 | 展开推理校验开销约 `outcome-only` 训练的 **1.3×**（§3.4 `p. 7` 实测） |
| 终端证据子图构造与运行时 `bind` 检查 | 每次推理 | 确定性内存引用校检开销极微；DAB-Step 平均图 ~`39.9` 节点（Fig. 4a）；具体单问端到端秒数与推理成本原文未报（`未知`） |

**为什么以前不行、现在行**：
- 能力阈值：`Qwen3-4B/8B` 级骨干经两阶段 SFT 后已足以稳定吐出类型化图展开原语（4B 越过普通 8B ReAct 基线，§5.2），`8B` 即达收益甜点。
- 工具使能：代码解释器运行时变量表作为一等产物保留，使 `bind` 可以做零模型成本的**存在性与值快照校验**。

### 6.3 何时用 / 何时别用

| 条件 | 用 | 别用 |
|---|---|---|
| 数表计算、多表联动分析、须可审计每笔派生判断来源 | ✓ 用（计算与语义分离 DAG） | — |
| 无法控制微调权重、仅允许调用封闭闭源 API 的场景 | — | ✗ 别直接抄 Prompt 当全解（改用外置步级图验证或受限工具返回值契约） |
| 需要自然流畅长篇散文交付物 | 先保留原始 DAG 底座再后处理渲染文本 | ✗ 别让图序列化结构直接迎合文风评分器 |

### 6.4 照做会踩的 3 个坑 + 检测信号

| 坑 | 检测信号 | 怎么绕 |
|---|---|---|
| 只考核 GR 不看任务得分，模型靠吐极短安全句偷懒 | `GR > 90%` 同时完成率崩塌（§4.4 `w/o traj SFT` 案例） | 必须强制 `Task Score ∧ GR` 双门限通过才晋级 |
| 只对终局答案加 RL 奖励，代理学会绕开证据图猜答案 | GR 与可追溯率回落到普通 ReAct 水平 | 在奖励与线上审计日志里加入 `R_process` 和推导边审查 |
| 允许模型自报数值而不经过运行环境变量句柄引用 | 计算结论与环境表格列无法回连（隐式 SLB 重演） | 代码环境冻结只读变量 ID 字典，未绑定句柄禁止进最终答案子图 |

### 6.5 工程配方（供 `02` / `R4` 抽取）

- **最小数据契约**：`EvidenceNode{id, type∈{data, computed, claim}, runtime_ref?, value_snapshot}` + `EvidenceEdge{src_ids, edge_type∈{compute, ground, derive}, expr_or_annotation}` + 终局校验谓词 `reachable_from_raw(answer_claim_id) == True`。

## 8. 与仓库判断的关系

- 记入 `re-02-judgment/claims.md` 与跨派 **`E-37`**（闭合原 `W-02` / `02/evidence` `#4`/`R4` 空白，推入受控 `B 可试点`）：证明运行期类型化证据 DAG（`compute`/`bind`/`infer`）与过程轨迹 SFT 监督可摆脱模型自评标签幻觉，但必须用 `Task Score ∧ GR` 双尺联合验收防 `95% GR / 6% 任务分` 刷榜。

## 9. 原文与代码

- arXiv: [2606.16603](https://arxiv.org/abs/2606.16603) · 官方仓库: [RUC-NLPIR/VeriGraph](https://github.com/RUC-NLPIR/VeriGraph)
- 原文分割见同目录 [paper.md](./paper.md)、[appendix.md](./appendix.md)
