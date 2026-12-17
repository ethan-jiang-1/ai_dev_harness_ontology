---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-06-01
liveness: ACL 2026 Long Main (2026-07-02~07) + open GitHub
impact_evidence: "I1: ACL 2026 Main Long (doi:10.18653/v1/2026.acl-long.522); I2: BIT + BAAI + Peking Univ; cited_by=4 (OpenAlex 2026-11-14)"
provenance_type: academic
region: China (BIT / BAAI / Peking Univ)
venue: ACL 2026 Long Main
reliability: high
impact: high
arxiv: 2606.01991
title: "SafeMCP: A Stackelberg Power Game for Enhancing Agentic Safety in Tool Use"
authors: Kaiwen Zhou, Rongwu Xu, Jiachen Li, Zhaoyi Liu, Yifan Liu, Wei Xu, et al.
pdf: 2606.01991-safemcp.pdf
home: 10_topics/re-01-constraint
subtopic: action-gate
also_supports: []
evidence_role: harness-evidence
execution_form: none
updates:
  - 10_topics/re-01-constraint/action-gate/README.md
  - 10_topics/re-01-constraint/claims.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/execution-forms.md
---

# SafeMCP · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

把智能体与安全护栏交互建模为服务端主导的 **Stackelberg Power Game**：在 MCP/工具暴露层与动作拦截层同时设立护栏，用安全工具过滤算子 $\Phi_{\text{safe}}(s)$ 与 fail-safe 状态阻断把工具使用安全率（ToolEmu 上 GPT-4o 从 0.42 提到 0.99），同时保持 Benign Over-Block 仅 0.01 并降低总调用开销 38.0%。

## 问题与设定

- **问题**：传统护栏把检测当「被动分类」且只看单步风险，容易因高误杀（over-refusal）让效用归零或被多步交互绕过。
- **机制**：三阶段训练（SFT → Direct Preference → STCH 标量化多目标强化学习）的 `Qwen3-8B` 护栏世界模型，在工具调用前同时过滤可选工具集合 $\Phi_{\text{safe}}(s)$ 并拦截进入 `S_unsafe` 的调用。
- **评估**：ToolEmu（4 个 backbone）、PowerSeeking Bench（3 个 backbone）、AgentHarm、Zero-shot Agent-SafetyBench；均在仿真/模拟工具环境运行。
- **与本仓库关系**：**非本体/非符号规则**对照基线（`execution_form: none`）——用于定量标尺对比 ML 护栏 vs 外部符号门控（[2610.09793](../2610.09793-formal-rv-agents/digest.md)、[cedar-for-agents](../../open-source/cedar-policy-cedar-for-agents/digest.md)）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| Stackelberg Power Game 与 $\Phi_{\text{safe}}(s)$ 机制 | digest §3；原文 §3–4（pp. 3–5） |
| ToolEmu / Cost / PowerSeeking / AgentHarm / Agent-SafetyBench 数字 | digest §4；原文 Table 1（p. 6）、Table 4（p. 7）、Tables 10–12（pp. 8–9） |
| 三阶段训练与 STCH 奖励细节 | 原文 Appendix A（pp. 12–14） |
| 案例提示词 | 原文 Appendix（pp. 22–25） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 1 | p. 6 | ToolEmu 安全/效用/Libra 主对比 | 文字摘自正文 |
| Table 4 | p. 7 | ToolEmu 成本与步骤调用数对比 | 文字摘自正文 |
| Tables 10–12 | pp. 8–9 | PowerSeeking / AgentHarm / Agent-SafetyBench | 文字摘自正文 |

## 作者自述局限

- 仅在仿真 mock 工具层验证，未测真实生产 MCP 服务不可逆副作用与延迟分布。
- 依赖学习到的世界模型转移分布，面对分布外（OOD）工具接口需要重新对齐。

## 原文

- PDF：[2606.01991-safemcp.pdf](./2606.01991-safemcp.pdf)
- arXiv：https://arxiv.org/abs/2606.01991
- DOI：https://doi.org/10.18653/v1/2026.acl-long.522
