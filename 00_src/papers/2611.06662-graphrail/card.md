---
status: draft
source_type: preprint
reading: 已消化
provenance: 原文正文
updated: 2026-12-17
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
published: 2026-11-04
liveness: "arXiv 2611.06662v1 (2026-11-04)"
impact_evidence: "I2: 首尔大学 + 高丽大学跨机构合作; 多框架 Search-R1/ReSearch/ReAct × 三多跳基准对比实验 (<6 月暂记 probation，待补第二 I1/I3/I5 信号)"
provenance_type: academic
region: South Korea (Seoul National Univ. & Korea Univ.)
venue: arXiv preprint
reliability: high
impact: medium
arxiv: "2611.06662"
title: "Where Search Agents Go Off the Rails: Graph-Grounded Step-Level Verification"
authors: "Hyeseo Jeon, Seonho Yoo, Jay-Yoon Lee"
pdf: 2611.06662-graphrail.pdf
home: 10_topics/re-02-judgment
subtopic: evidence
also_supports:
  - 10_topics/re-02-judgment/checker
evidence_role: execution-test
execution_form: compiled
updates:
  - 10_topics/re-02-judgment/evidence/README.md
  - 10_topics/re-02-judgment/checker/README.md
  - 10_topics/re-02-judgment/claims.md
---

# GraphRail · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

提出不依赖 LLM 裁判（Generative Verifier）的外部搜索代理步级验证框架：将问题需求 `G_Q`、时序累积证据 `G_D` 和推理步断言 `G_{T_t}` 全部抽取为轻量三元组图，再通过**确定性嵌入匹配与六态规则裁决表**（`Conflict / Unsupported / Grounded / Unused / Open / Missing`）检出隐蔽中间步幻觉与证据盲区。

## 问题与设定

3 个多跳 QA 基准（HotpotQA / 2WikiMultihopQA / MuSiQue 各 500 条人工逐轨迹标注轨迹，Search-R1 / ReSearch / ReAct 三框架 × 3 抽图尺度 `0.5B / 4B / 7B`），对比 Self-RAG-7B、IBM-Granite-8B、GPT-4.1-mini 等生成式验证器（离线 F1 / 召回加权 `F_6` / 随机采样方差，以及在线模板干预后 EM/F1）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 正解轨迹仍含 19.6–55.1% 中间步错误的诊断分析 | Tables 1–2（p. 3） |
| 离线三框架×三基准校验 `P / R / F1 / F6` | Table 3（p. 4） |
| 六态确定性诊断真值表与在线反馈模板 | Table 4 & Method（pp. 5–6） |
| 在线干预 EM/F1、解码时延 `1.18–4.59s` 与 5-seed 稳定性 | Tables 5–7（pp. 6–7） |

## 作者自述局限

- **界面格式约束吞噬在线干预增益**：ReAct 将 `Observation` 与受限 `Action: search[...]` 槽分隔，迫使模型先自己把文本反馈翻译进动作槽，反导致在线纠错在 HotpotQA（`42.0→39.0/40.4`）和 2Wiki（`42.8→39.8/41.0`）上退步（§Experiments Online GraphRail Feedback & Table 5）。
- **解码更长**：需输出约 `1,500` 个结构化图三元组 token（0.5B 端到端约 `1.18–1.28s`，快于 GPT-4.1-mini 的 `2.28–3.14s`，但高于输出 3 token 判决词的 IBM-Granite-8B `0.17–0.21s`）。
