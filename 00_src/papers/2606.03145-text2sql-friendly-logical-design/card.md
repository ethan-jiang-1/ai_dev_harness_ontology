---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-17
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-28
published: 2026-06-02
liveness: arXiv 2606.03145v1 (2026-06-02)
impact_evidence: "I2: Simon Fraser University + Tsinghua University (Jiannan Wang DB group) multi-institution; multi-benchmark controlled ablation on BIRD-Union (1,534 pairs/75 tables) + Spider-Union (1,004 pairs/78 tables) × 4 pipelines × 3 backbones (<6 个月暂记 probation，待补顶会录用/公开代码/独立引用第二信号)"
provenance_type: academic
region: Canada / China (SFU / Tsinghua)
venue: arXiv preprint
reliability: high
impact: high
arxiv: "2606.03145"
title: "The Case for Text-to-SQL Friendly Logical Database Design"
authors: "Shi Heng Zhang, Zhengjie Miao, Jiannan Wang"
pdf: 2606.03145-text2sql-friendly-logical-design.pdf
home: 10_topics/re-03-knowledge
subtopic: projection
also_supports: [querying]
evidence_role: execution-test
execution_form: compiled
updates:
  - 10_topics/re-03-knowledge/claims.md
  - 10_topics/re-03-knowledge/projection/mechanism.md
  - 10_topics/conclusions.md
---

# Text-to-SQL Friendly Logical Database Design · 来源卡

> **这是来源卡，不是消化正文。** 完整数字、条件、局限与工程配方见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

当数据库 Schema 的主要消费者从人类程序员变成阅读文本的 LLM 时，应把「LLM 友好的逻辑设计」列为一等优化目标；在不改变底层数据库语义的前提下，仅通过三类语义等价的薄逻辑变换——**抽象视图（`+A`）、工作负载分区（`+P`）、描述性重命名（`+R`）**——即可跨 4 条主流 Text-to-SQL 管线与 3 款骨干模型稳定提升执行准确率（最高 **`+4.2pp`**），且在无历史样本的零样本模式下 `+R` 仍直接生效。

## 问题与设定

- **基准**：BIRD-Union（合并 11 库、75 表、1,534 题，刻意剥离外部 evidence 与列描述，迫使模型直面复杂且命名隐晦的 Schema）与 Spider-Union（合并 19 库、78 表、1,004 题，命名较干净）。
- **管线与模型**：4 条管线（BaseSQL、DIN-SQL、MAC-SQL、CSCSQL-Qwen2.5-Coder-7B）× 3 款骨干（GPT-4.1-mini、Gemini 2.5-flash-lite、GPT-5.4-mini），并测 0%/50%/100% 历史工作负载消融。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 三类等价变换算子（`+A`/`+P`/`+R`）与框架 | §§3–5 Fig. 1–6, Table 1（pp. 3–8） |
| BIRD-Union 4 管线主结果 | §6.2 Table 2（p. 9） |
| Spider-Union 4 管线主结果 | §6.2 Table 3（p. 9） |
| 3 款骨干模型鲁棒性对照 | §6.3 Table 4（p. 10） |
| 0%/50%/100% 历史工作负载消融 | §6.4 Fig. 7（p. 10–11） |
| 按数据库命名自然度（`N1–N3`）与 Join 难度分解 | §6.5 Table 5, Fig. 8–11（p. 11–12） |

## 作者自述局限

- 收益并非在所有数据库与算子组合上单调一致（部分域/模型组合上单个算子会轻微回退，如 `Gemini 2.5-flash-lite` 在 BIRD-Union 单用 `+A` 为 `-0.1pp`，`BaseSQL 50% Hist` 在 Spider-Union 单用 `+P` 为 `-0.8pp`），未来仍需自适应路由以防域级回退；超大规模库的动态视图物化代价未测。

## 原文

- 本地 PDF：[2606.03145-text2sql-friendly-logical-design.pdf](./2606.03145-text2sql-friendly-logical-design.pdf)
- arXiv：https://arxiv.org/abs/2606.03145
