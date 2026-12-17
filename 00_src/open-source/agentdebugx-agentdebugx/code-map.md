---
status: seed
updated: 2026-11-14
repo: AgentDebugX/AgentDebugX
commit: 2437c73c3183e6b6495259dfbb12464a7f07f6b8
---

# AgentDebugX/AgentDebugX · 代码地图

> 只做定位：文件 / 符号 / 谁调用谁。**不贴代码、不写判断**；判断在 `digest.md`。
> 不写行号，以 `路径:符号` 为锚。

## 入口

| 入口 | 形态 | 说明 |
|---|---|---|
| `src/agentdebug/diagnose/pipeline.py:DiagnosePipeline` | library 主管线 | 通过 `local_default` 与 `run` 串联 Detect → Attribute → Recover |
| `src/agentdebug/rerun/workflow.py:RerunWorkflow` | library 重跑器 | 基于诊断结果评估并执行带修复提示的局部重跑 |
| `src/agentdebug/hub/bundle.py:pack_bundle` | library 归档工具 | 脱敏轨迹与清单打包进本地或远端 Error Hub |

## 本体相关文件

| 文件 | 符号 | 作用 | 被谁调用 |
|---|---|---|---|
| `src/agentdebug/schema/models.py` | `EventType`, `AgentEvent`, `AgentTrajectory`, `FailureMode`, `FailureFinding`, `DiagnosticAuditEntry` | 统一多框架事件轨迹 schema 与诊断数据结构 | 全系统各模块 |
| `src/agentdebug/schema/taxonomy.py` | `get_failure_mode`, `list_failure_modes` | 19 类失效模式分类定义与查表 | `analyzers.py`, `attribution.py` |
| `src/agentdebug/diagnose/detect/analyzers.py` | `HeuristicAnalyzer` | 组合规则包检测轨迹与单事件失效模式 | `DiagnosePipeline` |
| `src/agentdebug/diagnose/detect/rules/packs/core/rules.py` | `RepeatedToolCallRule`, `RepeatedStateRule`, `StepCountLimitRule`, `PrematureSuccessRule` | 确定性规则检测循环、超步与假成功 | `HeuristicAnalyzer` |
| `src/agentdebug/diagnose/attribute/attribution.py` | `Attributor`, `HeuristicAttributor`, `AllAtOnceAttributor`, `StepByStepAttributor`, `BinarySearchAttributor`, `CounterfactualAttributor`, `SBFLAttributor`, `EnsembleAttributor`, `NoFallback` | 多种步骤级根因定位策略与 `Blame` 构建 | `DiagnosePipeline.run` |
| `src/agentdebug/diagnose/recover/recovery.py` | `FixProposal`, `Recoverer`, `suggest_from_context`, `DeepDebugRecovery`, `CriticRecoverer`, `SelfRefineLoop` | 依据根因生成局部修复建议与恢复提示 | `DiagnosePipeline.run` |
| `src/agentdebug/rerun/workflow.py` | `RerunWorkflow`, `assess_rerun_capability`, `build_rerun_request`, `_requires_approval` | 检查回放能力与审批要求，生成重跑请求 | CLI / 实验编排器 |
| `src/agentdebug/hub/scrub.py` | `Scrubber`, `scrub_trajectory` | 隐私/密钥脱敏处理 | `bundle.py` |
| `src/agentdebug/hub/bundle.py` | `BundleManifest`, `Bundle`, `pack_bundle`, `unpack_bundle` | 诊断归档包封装与读取 | `backends.py` |
| `src/agentdebug/hub/backends.py` | `LocalHubBackend`, `GitHubBackend`, `HuggingFaceBackend` | 错误诊断库后端存取 | CLI / Hub 工具 |

## 调用链

```
Raw Trace → AgentTrajectory (schema/models.py)
  → DiagnosePipeline.run
      → DetectorStage / HeuristicAnalyzer (detect/analyzers.py + taxonomy.py)
      → Attributor (attribute/attribution.py) → AttributionResult (Blame)
      → Recoverer / suggest_from_context (recover/recovery.py) → FixProposal
  → RerunWorkflow (rerun/workflow.py) → assess_rerun_capability → build_rerun_request
  → Scrubber.scrub_trajectory → pack_bundle → LocalHubBackend / GitHubBackend
```

## 测试与示例

| 路径 | 覆盖什么 | 怎么跑 |
|---|---|---|
| `tests/test_diagnose_attribute.py` | 多策略根因归因定位逻辑 | `pytest tests/test_diagnose_attribute.py`（未运行） |
| `tests/test_hub.py` | 脱敏、打包与 Hub 后端读写 | `pytest tests/test_hub.py`（未运行） |
| `tests/test_rerun.py` | 重跑能力判断、审批标记与请求组装 | `pytest tests/test_rerun.py`（未运行） |

## 未定位

- 不同真实线上生产模型跑 `CounterfactualAttributor` 多步重跑时的实测延迟与费用统计未运行（`未测`）。
