---
status: draft
updated: 2026-11-14
quality: A
based_on: card.md
commit: 2437c73c3183e6b6495259dfbb12464a7f07f6b8
claims: [06-L25, E-33]
---

# AgentDebugX/AgentDebugX：用统一轨迹 Schema 与三段定位（Detect→Attribute→Recover）把多智能体失败归因从泛化自省拆成可测工序

> **自包含**：不假设读者读过 README、card 或论文。源码结构已核，**本地未跑 pytest**（运行时指标标 `未测`）。
> **证据等级**：源码模块与协议路径 `已核`；本地单元测试执行 `未测`；论文端基准实效见 [2607.18754 digest](../../papers/2607.18754-agentdebugx/digest.md)。

## 0. 三句话

1. **它是什么**：`AgentDebugX/AgentDebugX` 是 EMNLP 2026 Demos 论文（`2607.18754`）的配套开源工程，构建了「轨迹规范化 Schema + 19 类失效分类学 + 检测/归因/修复三段管线 + 脱敏 Error Hub + 可控重跑器」。
2. **本体怎么被用**：**结构化分类体系与上下文（`adjunct` / `context`）**。它不用本体校验数据公理，而是用刚性的 `AgentTrajectory`/`AgentEvent` 与枚举失效分类表（`taxonomy.py`）规范杂乱的智能体日志和 LLM 裁判输出，防止「模型写一段模糊总结就当根因」，再配合局部证据切片喂给归因器（启发式、二分查找、SBFL 或反事实重放）。
3. **证据到哪**：`DiagnosePipeline`、`HeuristicAnalyzer`、`HeuristicAttributor`/`BinarySearchAttributor`/`CounterfactualAttributor`/`SBFLAttributor`、`DeepDebugRecovery`、`RerunWorkflow` 与 `Scrubber` 已代码定位（`已核`）；测试文件齐全但未在本仓运行（`reading: 已读代码`）。与论文结合，直接填补 `re-06-measure/failure-attribution` 因撤源留下的实证空缺（`06-L25`, `E-33`）。

## 1. 项目与维护状态

- 仓库：`AgentDebugX/AgentDebugX`，`MIT` 协议，pin `2437c73c3183e6b6495259dfbb12464a7f07f6b8`。
- 活跃度：UIUC/Toronto/Google/Stanford 团队维护，5 贡献者，72 stars，`last_push: 2026-10-20`，论文获 10 次引用（过 CHARTER §4 I1–I3）。
- 架构定位：`seam: none`——它是面向「事后可观测与失败归因（`re-06-measure/failure-attribution` & `trace`）」的**外围评测与恢复底座**，而非推理/动作执行前拦门器。

## 2. 本体在哪

- **中间表示与 19 类分类法**：
  - `src/agentdebug/schema/models.py`：定义跨框架通用事件流（`EventType`, `AgentEvent`, `AgentTrajectory`）、失效模式描述符（`FailureMode`）、单步/全程检出（`FailureFinding`）及可审计条目（`DiagnosticAuditEntry`）。
  - `src/agentdebug/schema/taxonomy.py`：`list_failure_modes` 与 `get_failure_mode` 暴露结构化失效词汇表，约束检测与归因器只产可归档的枚举 ID，而非自由文本吐槽。
- **检测规则包**：`src/agentdebug/diagnose/detect/rules/packs/core/rules.py` 实现零 LLM 成本的确定性模式检测（如 `RepeatedToolCallRule`, `RepeatedStateRule`, `StepCountLimitRule`, `PrematureSuccessRule`）。

## 3. 调用链

```
多框架日志（LangGraph / CrewAI / ReAct / OTel） → 归一化 AgentTrajectory
  → src/agentdebug/diagnose/pipeline.py:DiagnosePipeline.run
      1. [Detect 阶段] HeuristicAnalyzer.analyze / StepCompressor & GradedContextBuilder
         → 基于 core/rules.py 与分类词典生成初步 DiagnosticReport
      2. [Attribute 阶段] Attributor 协议实现（可选多种策略）：
         - HeuristicAttributor / AllAtOnceAttributor / StepByStepAttributor
         - BinarySearchAttributor / CounterfactualAttributor / SBFLAttributor / EnsembleAttributor
         → 定位根因步骤 Blame(agent_name, step_index, CorrectedAction)
      3. [Recover 阶段] recovery.py:suggest_from_context / DeepDebugRecovery
         → 产出具体局部修复方案 FixProposal
  → [可控重跑] rerun/workflow.py:RerunWorkflow
      → assess_rerun_capability（判定目标执行器是否支持增量回放）
      → _requires_approval（检查重跑是否触及不可逆/需审批动作）
      → build_rerun_request（组装最小局部修复上下文发起重跑）
  → [脱敏归档] hub/scrub.py:Scrubber.scrub_trajectory → pack_bundle → LocalHubBackend / GitHubBackend
```

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据（判据来自本体，不是模型自评） | **部分（属度量分类法，非领域真值判据）** | `taxonomy.py` 与 `core/rules.py` 提供规则和分类结构，但语义对错归因仍靠 LLM Judge 或回放验证 |
| 有阻断能力（违反可剪动作/拒输出/阻落盘） | **不适用于首轮执行（仅管控重跑审批与脱敏）** | 仅在 `RerunWorkflow` 内评估重跑边界，不阻断原线上代理循环 |
| 位置明确（能指到回路某一时刻） | **事后观测回路外** | 工作于轨迹落盘之后（`re-06-measure/failure-attribution`） |
| 对应六时刻或轴外位置 | **`none`（评测/归因度量设施）** | 不属于 `action-gate` 等六时刻，属 `re-06-measure` |
| 执行形态 | **`context`**（局部确定规则检测 + 分类法结构化提示 LLM 归因） | 检测/归因主要用分类表引导提示与结构扫描；`core/rules.py` 为辅助启发式规则 |

## 5. 证据与最小复现

- **已有测试集**：40+ 单测/集成测试文件，包括 `tests/test_diagnose_attribute.py`、`tests/test_hub.py`、`tests/test_rerun.py`、`tests/test_taxonomy_manifest.py`、`tests/test_trajdebug_pipeline.py`。
- **本地核验状态**：已完成核心代码、数据模型与多归因策略定位核对（`已核`）；本仓无 `pytest` 环境未运行测试套件（**各归因策略本地实跑耗时/token 花费标 `未测`**，实验数字引自配对论文 `2607.18754`）。
- **可撑 / 不可撑**：
  - 可撑：证明存在把异构多智能体轨迹标准化并对接「启发规则扫描 + 二分/反事实归因 + 重跑审批隔离」的成熟代码体系，与论文 `2607.18754` 共同构成 `re-06-measure/failure-attribution` 的双锚点实证（`E-33`）。
  - 不可撑：不证明单靠内置启发规则能独立覆盖语义型错判；也不证明托管前沿强模型开启多轮 `DeepDebug` 比单遍划算（论文反例显示 `gemini-3.5-flash` 单遍更优）。

## 6. 不能证明什么

- **把失败贴上 19 类标签之一 ≠ 模型能力之外的原因已被完全修复**：分类标签解决的是「结构化归纳与路由去向」，若环境本身缺少外部权限隔离或确定性校验，归因再准仍需要上游修复 `re-01-constraint` / `re-02-judgment`。
- **存在 `NoFallback` 与 `RerunWorkflow` ≠ 生产安全隔离完整**：重跑时的 `_requires_approval` 能否真正拦住危险工具取决于下游 `LiveRunner` 是否接入权限闸门。

## 7. 与论文/开源 digest 对照

| digest | 机制 | 代码里对应 | 缺什么 |
|---|---|---|---|
| [2607.18754 AgentDebugX](../../papers/2607.18754-agentdebugx/digest.md) | Who&When 归因、GAIA 重跑 13/73、强弱模型效益分化 | 完整对应 `DiagnosePipeline`、`DeepDebugRecovery`、`RerunWorkflow` 与多种 `Attributor` | 代码额外多了 `Scrubber` 脱敏、`Error Hub` 包规范与 `SBFLAttributor`/`BinarySearchAttributor` 工程选项，论文正文未展开全部变体基准对比 |
| [SLB digest](../../papers/2611.02395-solver-like-behavior/digest.md) | 强调必须检查推理轨迹而非只看最终产出 | `AgentTrajectory`/`AgentEvent` 把全轨迹拆成带证据步的事件流 | 暂无针对 formalizer「程序复述轨迹算出来的错答案」的专用检测规则 |

## 8. 接线契约

| 字段 | 契约说明 |
|---|---|
| **输入契约** | 支持原生适配器格式的多智能体轨迹日志（须保留清晰的 step 顺序、agent 归属、tool call/response 负载）+ 可选目标环境 `LiveRunner` 重跑回调 |
| **输出契约** | `DiagnosePipelineResult`（含 `FailureFinding[]`、主归因 `(agent, step)` 与 `FixProposal`）；经 `Scrubber` 脱敏后的 `Bundle` 归档目录 |
| **幂等与版本** | 离线检测分析（`HeuristicAnalyzer`）确定幂等；`pack_bundle` 输出带明确 `BundleManifest` 版本元信息；LLM 归因与真实 `RerunWorkflow` 重跑取决于底层模型非确定性与外部环境可变状态 |
| **失败语义归谁** | **配置可控（`NoFallback` vs 启发降级）**；重跑前置门 `assess_rerun_capability` 与 `_requires_approval` 对高风险或不支持半途接管的环境显式拒止自动回放（fail-closed） |
| **无法测的量级** | `未测`：`CounterfactualAttributor` 在超长轨迹（>100 步）上多次反事实重跑的真实 API 账单倍数与壁钟时间 |

## 9. 代码地图

见同目录 [code-map.md](./code-map.md)。

## 10. 下一步

- 回写 `10_topics/re-06-measure/claims.md` 记为 `06-L25`，与 [2607.18754 digest](../../papers/2607.18754-agentdebugx/digest.md) 共同升华跨派结论 **`E-33`**（彻底填补 `re-06-measure/failure-attribution` 因原 E-06 撤回产生的长期研究空白）。
- 若要在仓库外复现单测：安装包依赖后执行 `pytest tests/test_diagnose_attribute.py tests/test_hub.py tests/test_rerun.py`。
