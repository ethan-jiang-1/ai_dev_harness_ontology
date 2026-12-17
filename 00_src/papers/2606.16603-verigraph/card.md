---
status: draft
source_type: preprint
reading: 已消化
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-06-15
liveness: "arXiv 2606.16603v1 (2026-06-15) + GitHub RUC-NLPIR/VeriGraph + 独立论文引用 (OpenAlex W7164908637)"
impact_evidence: "I3: 独立第三方引用 *Every Number Has a Receipt: Snapshot-Pinned Proof-Carrying...* (Venkata Manikanta Sangaraju, 非自引已核); I5: 公开实现 RUC-NLPIR/VeriGraph"
provenance_type: academic
region: China (Renmin Univ. of China)
venue: arXiv preprint
reliability: high
impact: medium
arxiv: "2606.16603"
title: "VeriGraph: Towards Verifiable Data-Analytic Agents"
authors: "Jiajie Jin, Zhao Yang, Wenle Liao, Yuyang Hu, Guanting Dong, Xiaoxi Li, Yutao Zhu, Zhicheng Dou"
pdf: 2606.16603-verigraph.pdf
home: 10_topics/re-02-judgment
subtopic: evidence
also_supports:
  - 10_topics/re-02-judgment/checker
  - 10_topics/re-06-measure/trace
evidence_role: execution-test
execution_form: compiled
updates:
  - 10_topics/re-02-judgment/evidence/README.md
  - 10_topics/re-02-judgment/sources.md
  - 10_topics/re-02-judgment/claims.md
---

# VeriGraph · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

针对数据分析 Agent 将确定性代码计算与自然语言语义推导混杂在线性轨迹里、导致结论无法审计的问题，强制代理通过 `compute / bind / infer` 三类图扩展原语在执行中显式构建异构证据 DAG，再用层次化图感知 RL 联合监督可执行性、推导边合法性与终端子图支持度。

## 问题与设定

4 项数据密集型基准（TableBench ~700 题、InfiAgent-DABench 257 题、DSBench 466 多表任务、DAB-Step Research 100 题），骨干为 `Qwen3-8B`（并测 `4B`/`14B`），对比直接推理与 ReAct / 专用数据代理（GPT-5.2/5.4、Claude-4.5-Sonnet/Opus、Qwen3-32B、DataMind、DeepAnalyze），并同时报任务分与 **Grounding Rate (GR)**（原子断言从终端证据图可恢复比例）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 异构证据 DAG（Compute/Ground/Derive）与可达性验证 | §3.1–§3.3（pp. 3–5） |
| 冷启动与三层复合奖励 `R_process + R_infer + R_outcome` | §3.4（pp. 6–7） |
| 4 基准主对比与 GR | Table 1（p. 6，本文行 `334–365`） |
| 训练阶段与奖励消融 / 图规模分析 | §4.4–§5（pp. 8–9） |

## 作者自述局限

- DAB-Step Research 报告将证据图序列化而非自由散文，在 LLM Format/Content 评分（`3.31/3.56`）上不如直接推理基线（`≥4.6`），反映对结构化输出存在格式惩罚（§4.2）。
- 仅 `Atomic SFT` 无 `Trajectory SFT` 时可学到表面高 GR（`95.01`）却不会解决任务（Overall 跌 `−35.90`，TableBench `6.22`）；而 `outcome-only RL` 会反过来拉低准确率与接地率（`65.35` Overall / `76.46` GR）（§4.4）。
