---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-28
admission: admitted
gate_checked: 2026-11-28
published: 2026-06-14
liveness: IEEE SCAM 2026 Research Track + arXiv v5 (2026-07-30) + Zenodo replication package (doi:10.5281/zenodo.20600327)
impact_evidence: "I1: IEEE SCAM 2026 Research Track (peer-reviewed); I2: UFMG (Marco Tulio Valente group) + IFMG multi-institution; I5: public Zenodo replication dataset doi:10.5281/zenodo.20600327"
provenance_type: academic
region: Brazil (UFMG / IFMG)
venue: IEEE SCAM 2026 Research Track
reliability: high
impact: high
arxiv: "2606.15828"
title: "Configuration Smells in AGENTS.md Files: Common Mistakes in Configuring Coding Agents"
authors: "Hélio Victor F. dos Santos, Vitor Costa, João Eduardo Montandon, Luciana Lourdes Silva, Marco Tulio Valente"
pdf: 2606.15828-agents-md-smells.pdf
home: 10_topics/re-03-knowledge
subtopic: projection
also_supports: []
evidence_role: harness-evidence
execution_form: context
updates:
  - 10_topics/re-03-knowledge/claims.md
  - 10_topics/re-03-knowledge/projection/mechanism.md
  - 10_topics/conclusions.md
---

# Configuration Smells in AGENTS.md Files · 来源卡

> **这是来源卡，不是消化正文。** 完整数字、局限与工程配方见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

通过灰文献综述与对 **100 个流行开源仓库**的 `AGENTS.md` / `CLAUDE.md` 文件实证挖掘，建立首个面向 AI coding agent 配置文件的「六类配置异味（Configuration Smells）」目录，证实 **91/100** 的真实配置文件至少存在一种异味，其中把本该由确定性 Linter/Formatter 执行的规则塞进自然语言文档（**Lint Leakage**，62 例、人工核对精确率 93%）最为泛滥。

## 问题与设定

- **对象**：100 个流行开源项目中的 `AGENTS.md` / `CLAUDE.md` 配置文件（基于 14 篇一线工程文档与 PR 综述归纳六类异味 + 自动启发式/LLM 检测器 + 作者人工核验误报率）。
- **六类异味**：`Context Bloat`、`Skill Leakage`、`Lint Leakage`、`Blind Reference`、`Init Fossilization`、`Conflicting Instructions`。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 六类配置异味定义与来源文献 | §IV Table I（p. 4–5） |
| 100 个真实开源仓检出率与人工核验精确率 | §VI Table II（p. 6） |
| 最常泄露进配置文档的技能类别 | §VI Table III（p. 6） |
| 异味共现关联规则（Apriori） | §VII Table IV & Fig. 13（p. 8–9） |
| 效度威胁（含 LLM 检测器局限） | §VIII（p. 8–9） |

## 作者自述局限

- 仅测量配置异味在 100 个流行开源仓中的**存在率与共现模式**，未直接跑端到端 coding agent 基准对照来量化“去掉异味后任务成功率提升几个百分点”。
- 其中四类语义异味依赖 LLM 检测器初筛 + 单作者人工核验误报（`Conflicting Instructions` 精确率仅 `57%`）。

## 原文与数据

- 本地 PDF：[2606.15828-agents-md-smells.pdf](./2606.15828-agents-md-smells.pdf)
- arXiv：https://arxiv.org/abs/2606.15828
- 复现数据包：https://doi.org/10.5281/zenodo.20600327
