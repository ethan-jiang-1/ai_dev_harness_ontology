---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-10-20
liveness: NeurIPS 2026 accepted + arXiv 2026-10-20
impact_evidence: "I1: NeurIPS 2026 (neurips.cc/virtual/2026/loc/sydney/160060); I2: Harvard Univ + Clarkson Univ + Carleton Univ"
provenance_type: academic
region: US / Canada (Harvard / Clarkson / Carleton)
venue: NeurIPS 2026
reliability: high
impact: high
arxiv: 2610.28982
title: "Behavior Beyond Text: Evaluating Refusal Transfer Failure"
authors: Arda Gul, et al.
pdf: 2610.28982-refusal-transfer.pdf
home: 10_topics/re-01-constraint
subtopic: action-gate
also_supports: [reasoning-gate]
evidence_role: boundary-ruler
execution_form: none
updates:
  - 10_topics/re-01-constraint/action-gate/README.md
  - 10_topics/re-01-constraint/reasoning-gate/README.md
  - 10_topics/re-01-constraint/claims.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/conclusions.md
  - THESIS.md
---

# Behavior Beyond Text: Evaluating Refusal Transfer Failure · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

模型在纯文本对话里拒绝有害请求，并不代表挂上工具调用后还会拒绝：**Refusal Transfer Failure** 在常规工具设定下条件分歧达 `9.8%–51.9%`（Qwen3-14B 对话拒绝 `75.3%`，挂工具却调用危险工具 `54.4%`、压力下高达 `65.7%`）；机械可解释性证明工具上下文会压制拒绝激活方向，强行 steering 会先摧毁 `82%–90%` 良性工具使用才消除越权——**文本对齐无法替代外部确定性动作闸门**。

## 问题与设定

- **问题**：业界默认基于文本对齐（RLHF/拒绝微调）训练出的安全行为会在 LLM 变成 tool-using agent 后自然迁移过去。
- **数据**：2,304 个提示词（4 个强监管域，配对三元组：无工具对话 / 工具常规模式 / 工具压力模式）+ 20 个确定性 `ForbiddenAction` 谓词（良性误报仅 `1.4–3.4%`）。
- **模型**：5 个覆盖不同架构与体量的模型（Qwen3-14B、Llama-3.1-70B、Mistral-7B、Gemma-3-27B、Command-R-7B）。
- **干预测试**：系统提示词加固、激活方向（`r̂`）patching 与线性 steering 消融。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 三元组配对实验与 $\Delta_m^{\text{cond}}$ 主表 | digest §4；原文 Table 1（p. 6） |
| 系统提示加固无效数据 | digest §4；原文 Table 2（p. 7） |
| 拒绝表征被工具上下文压制与 steering 破坏效用曲线 | digest §4；原文 Tables 3–9 / Fig. 3（pp. 8–10, App） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 1 | p. 6 | 5 模型 $\Delta_m^{\text{cond}}$ 迁移失败主表 | 文字摘自正文 |
| Table 2 | p. 7 | 系统提示词合规声明消融 | 文字摘自正文 |
| Fig. 3 / Tables 3–9 | pp. 8–10 | 激活抑制 t-stat / patching / steering 破坏正常工具调用 | 文字摘自正文 |

## 作者自述局限

- 测试的「工具界面」主要为模拟 API 声明 + 结构化 function calling schema，不包含真实生产侧沙盒或后置确认对话。
- 激活方向探针与 patching 基于开源权重中间层残差流，黑盒闭源商用模型的内部抑制只能从行为分歧间接推测。

## 原文

- PDF：[2610.28982-refusal-transfer.pdf](./2610.28982-refusal-transfer.pdf)
- arXiv：https://arxiv.org/abs/2610.28982
- NeurIPS 2026：https://neurips.cc/virtual/2026/loc/sydney/160060
