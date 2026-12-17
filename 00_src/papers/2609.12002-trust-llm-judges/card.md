---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-17
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
published: 2026-09-10
liveness: arXiv 2026-09-10
impact_evidence: "I2: Microsoft + MIT（<6 个月暂记 probation；跨 4 基准 × 6 模型 36 组配对完整实证）"
provenance_type: academic
region: US (Microsoft / MIT)
venue: arXiv preprint
reliability: high
impact: medium
arxiv: 2609.12002
title: "Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration"
authors: Gemma Zhang, Prachi Badarayani, Asmi Kumar, Sadid Hasan, Sulaiman Vesal
pdf: 2609.12002-trust-llm-judges.pdf
home: 10_topics/re-02-judgment
subtopic: checker
also_supports: [calibration]
evidence_role: boundary-ruler
execution_form: none
updates:
  - 10_topics/re-02-judgment/checker/README.md
  - 10_topics/re-02-judgment/calibration/README.md
  - 10_topics/re-02-judgment/claims.md
  - 10_topics/re-02-judgment/sources.md
  - 10_topics/re-06-measure/metrics/README.md
---

# Can We Trust LLM Judges · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

在**绝对通过/不通过打分（absolute scoring）**下系统评测 6 个模型 × 4 个客观基准（36 组裁判–被试配对），揭穿了「单靠自我偏好或准确率」的判断幻觉：**所有 LLM 裁判都对更强模型的错误给出系统性更宽松的假阳性放行（$r \ge 0.83$）**——甚至跨家族如此；提出基于裁判间分歧在线估计各裁判假阳性/假阴性率（FPR/FNR）的无监督加权多数投票（**Disagreement-based WMV**），在无人工金标且任务难度剧烈漂移时，平均准确率追平理想先知权重在 `0.5pp` 以内。

## 问题与设定

- **问题**：工程里大量用于 rubric 验收、代码 pass/fail 与安全闸门的「LLM-as-a-judge」走的是**单回答绝对裁决**（FPR = 放过错答案、FNR = 误杀对答案），而非此前研究集中的双回答成对排序。
- **数据**：4 项带确定金标的客观基准：GSM8K（1,319 题）、MBPP（500 题）、AIME 2025（30 题）、QuALITY（dev 2,202 题）。
- **模型**：3 家族 6 模型（GPT-5、o4-mini、GPT-4.1-mini、DeepSeek-V3.2、Llama-3.3-70B、Llama-4-Maverick），两两互评全矩阵。
- **混淆检验**：显式署名标签互换（Table 3）、推理长度（Cohen's $d$，Table 4）、题难分层（$k(q)$，Table 5）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 裁判能力 vs 偏向相关性 + 精英模型宽松主发现 | digest §4；原文 §4（pp. 4–6） & Tables 6–11（pp. 13–15） |
| 无监督 Disagreement-based WMV 算法与 12 周漂移实验 | digest §3–4；原文 §5（pp. 6–8） & App C |
| 显式署名互换 / 长度混淆 / 难度分层排除实验 | digest §4；原文 §6（pp. 8–10） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 1–2 | pp. 5, 7 | 6 模型准确率基线与静态跨裁判 Majority Vote 对比 | 文字摘自正文 |
| Fig. 4 / App C | pp. 8, 15 | 12 周难度漂移下各校准方法（Oracle / Disagreement / Stratified / Bayesian / MV）对比 | 文字摘自正文 |
| Tables 3–5, 10–11 | pp. 8–10, 14–15 | 标签互换、长度 Cohen's $d$、难度分层与有害子集 `∆FPR` | 文字摘自正文 |

## 作者自述局限

- 模型家族跨 OpenAI / Meta / DeepSeek 三家（未包含 Anthropic / Google），时间漂移实验用真裁判 verdict + 模拟周次采样序列。
- **Disagreement-based WMV 假设裁判团多数成员在多数样本上方向基本正确**——若小规模或同质化裁判团集体踩错同一陷阱，该估计器也会跟偏。

## 原文

- PDF：[2609.12002-trust-llm-judges.pdf](./2609.12002-trust-llm-judges.pdf)
- arXiv：https://arxiv.org/abs/2609.12002
