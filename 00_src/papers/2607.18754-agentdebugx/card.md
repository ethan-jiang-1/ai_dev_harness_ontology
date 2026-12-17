---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-07-21
liveness: EMNLP 2026 System Demonstrations (2026-10-24~29) + GitHub commit 2437c73c (2026-09-19)
impact_evidence: "I1: EMNLP 2026 System Demos (doi:10.18653/2026.emnlp-demos.52); I2: UIUC + Univ of Toronto + Google + Stanford; I4: cited_by=10 (OpenAlex 2026-11-14); I5: MIT OSS AgentDebugX/AgentDebugX"
provenance_type: academic
region: US / Canada (UIUC / Toronto / Google / Stanford)
venue: EMNLP 2026 System Demonstrations
reliability: high
impact: high
arxiv: 2607.18754
title: "AgentDebugX: An Open-Source System for Closed-Loop Agent Failure Attribution and Recovery"
authors: Haofei Yu, Kunlun Zhu, Jiaxuan You, et al.
pdf: 2607.18754-agentdebugx.pdf
home: 10_topics/re-06-measure
subtopic: failure-attribution
also_supports: [trace]
evidence_role: harness-evidence
execution_form: context
updates:
  - 10_topics/re-06-measure/failure-attribution/README.md
  - 10_topics/re-06-measure/trace/README.md
  - 10_topics/re-06-measure/claims.md
  - 10_topics/re-06-measure/sources.md
  - 10_topics/re-04-state/README.md
  - 10_topics/conclusions.md
---

# AgentDebugX · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

把工具智能体失败诊断做成跨框架可移植的 **Detect → Attribute → Recover → Rerun** 闭环：基于统一的 `AgentTrajectory`/`AgentEvent` 模式与 19 类可扩展失效分类法，通过多轮交叉裁决定位器 `DeepDebug` 找准出错的智能体与精确步骤并注入局部修正重跑，在 Who&When（184 条轨迹）和 GAIA 验证集（165 任务中的 73 条失败轨迹）上均显著优于单次 LLM 判断与盲目重跑。

## 问题与设定

- **问题**：智能体失败往往表现为一个最终错误结果，但根因藏在更早的某步某代理上；传统可观测工具只停在日志展示，缺乏系统化的根因归因与定向重跑恢复闭环。
- **结构对象**：便携式轨迹模式 `AgentTrajectory` / `AgentEvent`、19 类可扩展失败分类法、结构化 `FailureFinding` / `DiagnosticReport` 与去敏共享 `Error Hub`。
- **评估**：Who&When（184 条轨迹，"with ground truth" 设置）+ GAIA Validation（165 任务中 vanilla 基线的 73 条失败轨迹做单次局部修正重跑）；对比 All-at-Once、Rule Heuristic、REFLEXION、CRITIC、AutoManual。
- **对照代码**：开源仓库 [`AgentDebugX/AgentDebugX`](../../open-source/agentdebugx-agentdebugx/digest.md) 已单独入库并Pin commit `2437c73c3183`。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| Detect–Attribute–Recover–Rerun 与 `DeepDebug` 结构 | digest §3；原文 §2–3（pp. 2–4） |
| Who&When 归因准确率与长轨迹/成本权衡 | digest §4；原文 Table 2 / Fig. 3（pp. 5–6） |
| GAIA 73 条失败恢复对比 | digest §4；原文 Table 3（p. 6） |
| 评测协议与模型依赖消融 | digest §5；原文 Appendix C & E（pp. 10–11） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 2 | p. 5 | Who&When（n=184）归因主表（Agent / Exact / ±1 / A+S） | 文字摘自正文 |
| Fig. 3 | p. 5 | >40 事件长轨迹场景收益与 1.6x Token 开销 | 文字摘自正文 |
| Table 3 | p. 6 | GAIA 73 条失败轨迹的单次修复重跑对比 | 文字摘自正文 |

## 作者自述局限

- **显著模型依赖（Appendix C/E）**：DeepDebug 的多轮裁决在开源中小模型（如 `qwen3.5-9b`、`qwen3.6-27b`、`gpt-5.4-mini`）上有提升，但在强托管模型 `gemini-3.5-flash` 上单轮读图已经最强、额外多轮反而无增益甚至增加调用成本。
- Who&When 实验采用「提供任务标准答案作参考」协议（`with ground truth`），盲测场景尚未量化；Error Hub 跨任务复用尚未在基准中量化评估。
- GAIA 实验比较的是完整恢复配方对失败子集的重跑，并未完全隔离归因准确率对最终成功率的单独因果份额。

## 原文

- PDF：[2607.18754-agentdebugx.pdf](./2607.18754-agentdebugx.pdf)
- arXiv：https://arxiv.org/abs/2607.18754
- DOI：https://doi.org/10.18653/2026.emnlp-demos.52
- 代码：https://github.com/AgentDebugX/AgentDebugX （库内 digest：[agentdebugx-agentdebugx](../../open-source/agentdebugx-agentdebugx/digest.md)）
