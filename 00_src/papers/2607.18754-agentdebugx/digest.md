---
status: draft
updated: 2026-11-14
quality: A
enabler: "OpenTelemetry GenAI 与标准化 JSONL/SQLite 事件捕获普及 + 轻量开源/托管裁决模型上下文足以容纳长轨迹结构索引与增量局部修复"
based_on: card.md
claims: [06-L25, E-33]
---

# AgentDebugX：结构化轨迹模式与多轮归因能修回 17.8% 失败，但额外裁决只帮中等推理模型，托管强模型单遍已够

> **自包含**：不假设读者读过论文、源码或 `card.md`。链接只放原文与仓库内代码 digest，放在最后。

## 0. 三句话

1. **它问什么**：长视野智能体失败后，怎样稳定定位是哪个智能体哪一步出了什么类型错误，并用最小修改让重跑真正恢复，而不是盲目整条重试或只看日志？
2. **它怎么做**：先跨框架抓取归一化为统一 `AgentTrajectory`/`AgentEvent` 与 19 类失效分类法（schema-grounded），再用两阶段交叉审阅器 `DeepDebug` 先结构扫描后精确定位，把局部修正提示喂回原工作流做可控重跑。
3. **它发现什么**：在 Who&When（184 条轨迹）上 `DeepDebug` 用 `qwen3.5-9b` 把严格「正确智能体+精确步骤」从 `21.7%` 提到 `28.8%`（Agent 准确度 `47.8% → 56.0%`，主要赢在 `>40` 事件长轨迹），Token 开销 `1.6×`；在 GAIA 73 条失败轨迹上修回 `13/73`（整体 `55.8% → 63.6%`，大幅超过 CRITIC `4/73`、Reflexion `6/73`）；但强模型 `gemini-3.5-flash` 单遍已最强，多轮裁决并非无条件划算。

## 1. 它解决什么问题

多步/多智能体失败呈现典型「远端因果错位」：第 3 步的工具错读或规划漏项往往直到第 18 步才导致任务彻底崩溃。旧做法（Langfuse 等观测平台 + 通用 LLM summary）只能看全程文本或给出「换个思路」的泛化反思（如 Reflexion/CRITIC）。`2610.35267`（因未过准入被清出）曾用概念图景提出过闭环诊断方向但缺乏实证；AgentDebugX 用统一模式 + 19 类分类法 + 真实 Who&When / GAIA 量化了归因精度、长轨迹分水岭与模型依赖上限。

## 2. 术语

| 术语 | 用大白话说 |
|---|---|
| **`AgentTrajectory` / `AgentEvent`** | 与框架无关的轨迹中间表示，把 Raw ReAct、LangGraph、CrewAI、OpenAI Agents、OTel spans 等统一成同一事件流，再做诊断。 |
| **19-mode 失效分类法** | 按预设错误类型枚举（非自由总结）给失败贴结构化标签与置信度，供跨项目归档（Error Hub）与恢复路由。 |
| **`DeepDebug`** | 结构化多轮定位器：一轮读结构化概览，一轮核实具体事件证据，输出 `FailureFinding` 定位到 `(agent_name, step_index)`。 |
| **Agent+Exact-Step (A+S)** | Who&When 的最严格指标：同时答对责任智能体与精确失败步骤编号（允许容差 1 步则看 `±1 step`）。 |

## 3. 它怎么做

- **统一捕获与落盘**：通过运行时适配器/离线导入/OTel spans 把轨迹以只追加 JSONL 或 SQLite 存成 `AgentTrajectory`，脱敏后按可选项提交 `Error Hub`。
- **诊断流水线（Detect → Attribute → Recover）**：规则检测与启发式先打标显式异常，再按需触发 LLM 定位（如 `DeepDebug`）输出带证据片段的局部修正建议。
- **模型与基线**：
  - 归因对比：Rule heuristic、All-at-Once 单遍判定、`DeepDebug`（评测骨干含 `qwen3.5-9b`、`qwen3.6-27b`、`gpt-5.4-mini`、`gemini-3.5-flash`）。
  - 恢复对比：Vanilla Open-Deep-Research 失败集（165 中 `73` 条）→ 对比 `CRITIC`、`AutoManual`、`Reflexion` 与 `AgentDebugX DeepDebug` 定向重跑。
- **具体例子**：一个规划子代理在第 3 步误用缓存目录却没报错，第 14 步浏览器才超时报错；All-at-Once 容易归因给第 14 步浏览器，而结构化检索回溯定位到第 3 步并生成「仅改第 3 步搜索入口」指令供单次重跑。

## 4. 结果：数字与条件

> 以下数字均已核论文正文与 Appendix C/E（`EMNLP 2026 System Demos`，pp. 5–6, 10–11）。

| 评测维度与条件 | 对照组数据 | AgentDebugX (`DeepDebug`) 数据 | 意味着什么 |
|---|---|---|---|
| **Who&When 归因（n=184，`qwen3.5-9b`，`with ground truth`，Table 2, p. 5）** | Rule 启发式 Agent `14.1%`；最佳单遍 All-at-Once：Agent `47.8%` / Exact `22.3%` / ±1 `38.6%` / 严格 A+S `21.7%` | Agent **`56.0%`**（+8.2pp）/ Exact **`28.8%`** / ±1 **`44.0%`** / 严格 A+S **`28.8%`**（+7.1pp） | 即使在参考答案已知条件下，开源 9B 严格式定位也刚过 1/4（`28.8%`），远未「完美自动排障」，但结构化多轮稳定领先单遍 |
| **更强开源骨干（`qwen3.6-27b`，正文 p. 5）** | 单遍 All-at-Once 严格 A+S `36.4%` | 严格 A+S **`38.0%`** | 随模型变强，多轮相对收益从 `+7.1pp` 收窄到 `+1.6pp` |
| **Token 开销与长度分水岭（Fig. 3, p. 5）** | All-at-Once `8.1K` tokens | `DeepDebug` **`12.8K` tokens（`1.6×`）**；主要收益集中在事件数 **`> 40` 的长轨迹（n=26）** | 短轨迹（≤40 事件）做多轮得不偿失；长度分界才有必要触发结构裁决 |
| **局部消融与强模型分化（n=42 分层样本，Appendix C, p. 11）** | `gpt-5.4-mini` 单遍 Agent `42.9%`，双遍通用搜索严格分 `26.2%`；`gemini-3.5-flash` 单遍已最强 | `gpt-5.4-mini` 结构导引 pairing 严格分 **`31.0%`**，Agent **`52.4%`**；`gemini-3.5-flash` 多轮不升 | **归因技巧强模型敏感**：弱/中等模型需要结构索引拆解上下文，顶级长上下文托管模型单读即饱和 |
| **GAIA 失败轨迹单次恢复（165 验证集，Vanilla 基准 `55.8%` / 失败 `n=73`，Table 3, p. 6）** | 解耦反射基线只看通用评判摘要：CRITIC 修回 `4/73`（整体 `58.2%`）、AutoManual `5/73`（`58.8%`）、Reflexion `6/73`（`59.4%`） | 定向局部重跑修回 **`13/73`**（整体 **`55.8% → 63.6%`**；Level-2 从 `48.8% → 61.6%`） | 「指出哪一步错」的局部指令修回率是通用泛化反思的 `2.2×–3.2×` |

## 5. 这些数字不能说明什么

- **不代表无参考答案下的零先验归因水准**：Who&When 采用 benchmark 的「给定参考标准答案（with ground truth）」协议；真实生产排障常常连「参考正确答案长什么样」都没有，严格式 A+S 预计会显著低于 `28.8%`。
- **不代表闭环自动上线就安全**：论文显式限定（p. 6 Ethical Considerations / Appendix E）：诊断标签与修复建议可能误判，高风险动作的恢复执行**必须保持人类/策略门控审批**，不能全自动重放。
- **Error Hub 复利效应仍未定量证明**：论文与开源代码已实现 Error Hub 采集与脱敏导出，但在评测阶段 Hub 与诊断记忆故意清空，跨组织复用能贡献多少尚未验证（`待证`）。
- **GAIA 恢复对比捆绑了完整配方**：比较了原生 `DeepDebug` 全链路与外部基线（见通用摘要而非定位摘要），未把「只换归因文本、固定同一恢复执行器」作控制变量消融。

## 6. 工程上怎么用（本篇主角）

### 6.1 复刻顺序

1. **先立轨迹模式，不先上 LLM 裁判**：把现有框架（LangGraph / CrewAI / 自研循环）通过标准事件字段落到只追加 JSONL/SQLite，优先跑零 LLM 的 `HeuristicAnalyzer`（检测工具报错、重复循环、预算耗尽）。
2. **按轨迹长度分流触发 `DeepDebug`**：仅对失败且事件数 `> 40` 的长轨迹，以及启发式找不出明显异常的静默失败，才触发结构导引多轮归因，省去 `≤ 40` 步短轨迹的 `1.6×` token 税。
3. **恢复必须挂接动作门与脱敏仓**：重跑指令显式标定目标 `(agent_name, step_index)`，并在执行前接入外部动作门槛（`re-01-constraint`）；所有沉淀进回归集的失败片段先经 Scrubber 脱敏。

### 6.2 成本与使能

| 成本 | 一次性 / 每次 | 量级与来源 |
|---|---|---|
| 接入适配器与 schema 落盘 | 一次性 | 低工程开销（一个上下文管理器 `AgentDebug().trace(...)`），开源已实现主流框架映射 |
| 离线 `HeuristicAnalyzer` 检测 | 每次 | 零 LLM 成本，毫秒级 |
| `DeepDebug` 归因计算 | 每次失败轨迹 | **论文实测**：`12.8K` tokens / 轨迹（vs 单遍 `8.1K`，约 `1.6×`） |
| 定向单次恢复重跑 | 每次恢复 | 原工作流再跑 1 次（非无上限循环重跑） |

**为什么以前不行、现在行**（enabler）：
- 能力阈值：开源 9B 级模型在结构化切片辅助下即可达到 `56%` 责任代理辨识力，托管模型单遍即可覆盖日常中等复杂归因。
- 成本/工具/标准：OpenTelemetry GenAI 与框架 span 语义收敛，使得单一适配器层无需重写业务逻辑即可抓取标准化因果链。

### 6.3 何时用 / 何时别用

| 条件 | 用 | 别用 |
|---|---|---|
| 多代理长轨迹（`>40` 事件）、故障症状与根因步分离 | 开结构化索引 + 多轮 `DeepDebug` + 定向局部重跑 | — |
| 已有顶级长上下文模型（如 `gemini-3.5-flash`）且轨迹较短（`≤40` 事件） | — | 直接单遍诊断，不用多轮裁决（多轮无显著增益且加 `1.6×` 开销） |
| 高风险不可逆动作需要在线实时阻断 | — | 归因是**事后/恢复闭环**，不能代替执行前静态闸门（`re-01-constraint`） |

### 6.4 照做会踩的 3 个坑 + 检测信号

| 坑 | 检测信号 | 怎么绕 |
|---|---|---|
| **所有失败一律开多轮裁决，Token 暴涨却不提准** | 短轨迹上单遍 vs 多轮 A+S 无差异但平均消耗 `1.6×` tokens | 用事件数阈值（>40）与启发式初筛做分流门控 |
| **把归因器输出当作确定真理自动改线上提示/工具重跑** | 误定位导致第二次重跑破坏外部状态或死循环 | UI 与 API 必须保留证据行号与置信度；恢复执行强制人类/policy approval 门槛 |
| **假设 Error Hub 自动越用越强** | 积累数百条失败但相似错仍反复发生（去重后无回归测试联动） | 把脱敏后的高置信 `FailureFinding` 转成 CI 确定性回归用例，而不是仅做检索召回 |

### 6.5 工程配方（E3）

- **核心数据结构**（代码核实见 [agentdebugx-agentdebugx/digest.md](../../open-source/agentdebugx-agentdebugx/digest.md)）：
  - `AgentTrajectory`: `{id, goal, framework, events[], outcome}`
  - `AgentEvent`: `{step_index, event_type ∈ EventType, agent_name, input, output, error, provenance}`
  - `FailureFinding`: `{mode_id (19类之一), agent_name, step_index, confidence, evidence_span}`
- **参数默认值与来源**：
  - 归因解码 `temperature = 0`、thinking disabled、`max_tokens = 4,096`（裁决 `512`）（**论文实测**，Appendix C）。
  - 长轨迹结构分界建议值：`events > 40` 时开多轮（**论文观测**，Fig. 3 `n=26`；属经验阈值，需按自身模型做消融）。
- **幂等键**：`(trajectory_id, commit_sha, failure_mode_id, step_index)`；脱敏包 `BundleManifest` 去重后再进共享仓。
- **Stop / 回滚**：单次定向恢复失败即停止自动重跑并转人工排查（论文 GAIA 只允单次恢复，不做无界重试）。
- **第一个 sprint**：先给现有执行链路接入 `JSONL/SQLite` `AgentTrajectory` 落盘与 19 类模式统计 + 零 LLM 规则检测器，跑通内部失败抽样 30 条人工核对后再决定是否在 `>40` 步子集加 `DeepDebug`。

## 7. 质量与边界

- **quality: A** 依据：EMNLP 2026 System Demos + 10 篇引用 + 完整开源 MIT 实现 + 跨模型/长短轨迹消融 + 诚实披露模型依赖分化（Appendix C/E）与未评测项。
- **证据等级声明**：Who&When（n=184）与 GAIA（165/73）数据属**已核**论文实验；工程模式与代码符号属**已核**源码读码；线上开发者省时收益未测。

## 8. 与仓库判断的关系

- 彻底填补 **`re-06-measure/failure-attribution` 长期空洞**（此前唯一 E-06 因源 `2610.35267` 被清除而撤回）：
  1. 支持新 **`06-L25`**：结构化轨迹模式 + 局部精准步骤归因（定位到具体 agent+step）在单次重跑恢复率上大幅领先通用反思（`13/73` vs `4~6/73`）。
  2. 支撑跨派新结论 **`E-33`**（合论文 + OSS 源码双锚点，非孤证）：**「步骤定位优于泛化自省，但多轮诊断对强模型收益递减」**——归因有效的前提是把异构日志规范化到统一的 `step/event` 结构，且重跑受外部审批约束。

## 9. 还没解决 / 下一步

- 盲测协议（无 reference answer 下的严格步骤准确率）与 `Error Hub` 跨批次回归复利收益仍缺基准量化。

## 10. 原文与关联

- 本地 PDF：[2607.18754-agentdebugx.pdf](./2607.18754-agentdebugx.pdf)
- arXiv：https://arxiv.org/abs/2607.18754
- DOI：https://doi.org/10.18653/2026.emnlp-demos.52
- 开源实现 digest：[agentdebugx-agentdebugx](../../open-source/agentdebugx-agentdebugx/digest.md)
