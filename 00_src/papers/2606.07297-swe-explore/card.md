---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-28
admission: admitted
gate_checked: 2026-11-28
published: 2026-06-05
liveness: arXiv 2606.07297 (2026-06-05) + public GitHub Qiushao-E/SWE-Explore-Bench + HuggingFace dataset
impact_evidence: "I2: SJTU + CUHK + UIUC + Xinjiang Univ multi-institution (11 authors, Xiaodong Gu / Shilin He); I5: public benchmark & evaluation harness github.com/Qiushao-E/SWE-Explore-Bench + HuggingFace SWE-Explore-Bench/SWE-Explore-Bench (848 instances / 203 repos / 10 languages)"
provenance_type: academic
region: China / US / Hong Kong (SJTU / CUHK / UIUC)
venue: arXiv preprint
reliability: high
impact: high
arxiv: "2606.07297"
title: "SWE-Explore: Benchmarking How Coding Agents Explore Repositories"
authors: "Shaoqiu Zhang, Yuhang Wang, Jialiang Liang, Yuling Shi, Wenhao Zeng, Maoquan Wang, Shilin He, Ningyuan Xu, Siyu Ye, Kai Cai, Xiaodong Gu"
pdf: 2606.07297-swe-explore.pdf
home: 10_topics/re-03-knowledge
subtopic: querying
also_supports: []
evidence_role: harness-evidence
execution_form: none
updates:
  - 10_topics/re-03-knowledge/claims.md
  - 10_topics/re-06-measure/claims.md
  - 10_topics/conclusions.md
---

# SWE-Explore · 来源卡

> **这是来源卡，不是消化正文。** 完整数字、条件、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

将代码仓探索与上下文定位从最终补丁修复中剥离出来，构建覆盖 **848 条真实 issue / 203 个开源仓 / 10 种编程语言**的 **SWE-Explore** 基准，证实当前前沿 coding agent 虽然能找对 **64%–68%** 的目标文件，但行级召回率（`Rec_l`）仅 **14%–19%**；上游上下文效率（`CtxEff`）与下游修复率高度相关（`r = +0.950`），且**漏掉核心证据比混入适量冗余代码更具破坏性**。

## 问题与设定

- **数据规模**：848 条多语言真实 issue（10 种语言、203 个非测试均规模 759 文件 / 179.6K 行的仓库），每题真值核心上下文平均 4.3 文件 / 4.7 区域 / 1,578 行（由验证通过轨迹反推）。
- **对照对象**：经典检索（BM25 / TF-IDF / RAG / Potion）、通用 coding agent（OpenHands / Mini-SWE-Agent / Codex / Claude Code / AweAgent）与专用定位器（AutoCodeRover / LocAgent / CoSIL / OrcaLoca）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 基准真值规模与仓库统计 | §3.2 Table 2（p. 5） |
| 限域上下文下的下游修复率（各探索器） | §4 Table 3（p. 7） |
| 上游探索指标与下游修复率相关性 | §4 Table 4（p. 7） |
| 同 Scaffold 不同模型探索对照 | §4 Table 5（p. 8） |
| 同模型（GPT-5.4）不同探索器对照 | §4 Table 6（p. 8–9） |
| 缺核心证据 vs 注入噪声降解曲线 | §4 Fig. 5（p. 11） |

## 作者自述局限

- 固定上下文行预算下的受限验证环境不等同于完全自由多轮探索；简单子集在 `α=0`（空上下文）出现回弹提示流行开源仓存在预训练记忆效应，解读空基线需谨慎。

## 原文与代码

- 本地 PDF：[2606.07297-swe-explore.pdf](./2606.07297-swe-explore.pdf)
- arXiv：https://arxiv.org/abs/2606.07297
- 代码与数据：https://github.com/Qiushao-E/SWE-Explore-Bench · https://huggingface.co/datasets/SWE-Explore-Bench/SWE-Explore-Bench
