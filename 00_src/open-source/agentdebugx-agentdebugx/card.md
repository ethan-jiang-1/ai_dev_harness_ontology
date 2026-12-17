---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I1+I2+I3: EMNLP 2026 System Demos 官方开源（UIUC+Toronto+Google+Stanford）；arXiv 2607.18754 被引 10 次；5 位贡献者、72 stars"
liveness: last_push 2026-10-20
provenance_type: academic
repo: AgentDebugX/AgentDebugX
url: https://github.com/AgentDebugX/AgentDebugX
commit: 2437c73c3183e6b6495259dfbb12464a7f07f6b8
release:
license: MIT
scan_date: 2026-11-14
stars_at_scan: 72
last_push: 2026-10-20
ontology_role: adjunct
seam: none
execution_form: context
evidence_role: harness-evidence
home: 10_topics/re-06-measure
subtopic: failure-attribution
also_supports:
  - trace
updates:
  - 10_topics/re-06-measure/claims.md
  - 10_topics/re-06-measure/sources.md
  - 10_topics/re-06-measure/failure-attribution/README.md
  - 10_topics/conclusions.md
---

# AgentDebugX/AgentDebugX · 来源卡

> **这是来源卡，不是消化正文。** 调用链、三阶段归因与重跑机制在同目录 `digest.md`；符号索引在 `code-map.md`。

## 一句话

配合 EMNLP 2026 Demos 论文（[2607.18754](../../papers/2607.18754-agentdebugx/digest.md)）的多智能体失败诊断、根因归因与可控重跑引擎：先用统一 `AgentTrajectory`/`AgentEvent` 与 19 类失效分类表（taxonomy）归一化多框架日志，再通过启发式规则 / LLM 裁判 / 反事实与 SBFL 归因定位出错智能体与步骤并支持隔离脱敏归档。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | 轨迹中间表示与 19 类失效分类体系：`src/agentdebug/schema/{models.py,taxonomy.py}`；确定性规则与三段诊断管道：`src/agentdebug/diagnose/{pipeline.py,detect/analyzers.py,attribute/attribution.py,recover/recovery.py}` |
| 格式 | Pydantic 结构化轨迹模型（`AgentTrajectory`, `AgentEvent`）+ 预设失效分类枚举（`FailureMode`, `FailureFinding`）+ 脱敏诊断包（`Bundle`, `BundleManifest`） |
| 谁生成、谁加载 | 捕获适配器归一化原始 OTel/ReAct/LangGraph 日志成标准 `AgentTrajectory`，诊断时由 `get_failure_mode` / `list_failure_modes` 加载 taxonomy 约束分类与归因输出 |
| 是否版本化 / 可回滚 | 打包成含清单 `BundleManifest` 的诊断归档目录（`pack_bundle` / `unpack_bundle`），支持 `LocalHubBackend` 与 `GitHubBackend` 归档与回放审计 |

## 调用点

- 入口（文件:符号）：
  - 主诊断流水线：`src/agentdebug/diagnose/pipeline.py:DiagnosePipeline`（`local_default`, `run`）
  - 检测与归因器：`src/agentdebug/diagnose/detect/analyzers.py:HeuristicAnalyzer`；`src/agentdebug/diagnose/attribute/attribution.py:HeuristicAttributor` / `BinarySearchAttributor` / `CounterfactualAttributor` / `SBFLAttributor`
  - 修复与可控重跑：`src/agentdebug/diagnose/recover/recovery.py:suggest_from_context` / `DeepDebugRecovery`；`src/agentdebug/rerun/workflow.py:RerunWorkflow`（`assess_rerun_capability`, `build_rerun_request`）
  - 脱敏与 Error Hub：`src/agentdebug/hub/scrub.py:Scrubber`（`scrub_trajectory`）；`src/agentdebug/hub/bundle.py:pack_bundle`；`src/agentdebug/hub/backends.py:LocalHubBackend`、`GitHubBackend`
- 本体在哪一步被读入：`DiagnosePipeline.run` 把归一化轨迹送入检测器、归因器与恢复器时，各步均受 `taxonomy.py` 的失效分类与 `models.py` schema 约束输出结构化的 `FailureFinding`、`Blame` 与 `FixProposal`。
- 输入 / 输出：`AgentTrajectory` → `DiagnosePipelineResult`（检出发现 + 归因定位 `(agent, step)` + `FixProposal` + 重跑审批评估）与脱敏后归档包。
- 失败时降级（拒绝 / 重试 / 忽略）：无回放执行器（LiveRunner）能力或涉及外部副作用操作时，`assess_rerun_capability` / `_requires_approval` 显式标记需要审批或不可自动重跑，而非盲目重试；LLM 归因不可用时可在显式配置模式下使用规则/启发式降级（或使用 `NoFallback` 显式暴露报错）。

## 证据入口

- tests：`tests/test_diagnose_attribute.py`、`tests/test_hub.py`、`tests/test_rerun.py`（共 40+ 个测试文件存在且路径核验；本地缺 `pytest` 环境未跑通，`reading: 已读代码`）
- benchmark：论文端在 Who&When（184 轨迹）与 GAIA 73 失败轨迹上定量评估（见论文 digest）
- issue / 生产案例：开源诊断基础设施，论文引用 10 次
- 能否最小复现（命令 + 期望结果）：`pytest tests/test_diagnose_attribute.py tests/test_hub.py tests/test_rerun.py`（本仓未执行）

## 与哪篇 digest 对照

| 论文 digest | 机制 | 这里对应 / 缺失 |
|---|---|---|
| [2607.18754 AgentDebugX](../../papers/2607.18754-agentdebugx/digest.md) | 论文报 DeepDebug 跨框架诊断 + 重跑恢复 | 代码具体实现了 `HeuristicAnalyzer`、`StepByStep`/`BinarySearch`/`Counterfactual`/`SBFL` 等多类归因器，以及 `Scrubber` 隐私脱敏与 `_requires_approval` 审批门 |

## 局限

- **不是运行时拦截器，而是事后离线/重跑诊断工具（`seam: none`）**：不阻止首次任务执行中的越权，只负责「事后找谁错 + 局部提示重跑」。
- **失效分类是封闭 schema（taxonomy），不是 OWL/SHACL 逻辑推理器**（`ontology_role: adjunct`）：不校验领域业务事实是否违背知识公理。
- **未在本地跑通单测**：多归因器并发延时与 LLM 归因花费标 `未测`。

## 待办

- [x] pin commit（`2437c73c3183`）
- [x] 核实 `DiagnosePipeline`、检测/归因/修复模块及 `Scrubber`/`RerunWorkflow` 符号
- [ ] 在独立环境执行 `pytest tests/test_diagnose_attribute.py tests/test_rerun.py`
- [x] 已完成 `code-map.md` 与 `digest.md`
