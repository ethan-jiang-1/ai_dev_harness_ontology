---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-12-19
admission: admitted
gate_checked: 2026-12-19
published: 2026-08-15
liveness: "Accepted at NeurIPS 2026 Evaluations and Datasets Track (arXiv:2608.15008v2, 2026-11-04); OpenAlex 9 citations (2026-12-19)"
impact_evidence: "I1: NeurIPS 2026 Evaluations and Datasets Track 录用（同行评审顶会）；I2: 5 所独立高校/研究机构联合署名（UIC、University of Washington、McGill University、MBZUAI、UCLA，15 位作者）；I5: 公开实现仓库 https://github.com/Jasonya/SubMem"
provenance_type: academic
region: USA / Canada / UAE
venue: NeurIPS 2026 Evaluations and Datasets Track
reliability: high
impact: high
arxiv: "2608.15008"
title: "Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents"
authors: "Wei-Chieh Huang, Weizhi Zhang, Yuchen Wu, Yankai Chen, Eric Hanchen Jiang, Wooseong Yang, Yiwei Yang, Henry Peng Zou, Hanrong Zhang, Ying Nian Wu, Haolun Wu, Kai-Wei Chang, Philip S. Yu, Xue Liu, Aylin Caliskan"
pdf: 2608.15008-harness-the-memory.pdf
home: 10_topics/re-04-state
subtopic: memory
also_supports: []
evidence_role: harness-evidence
execution_form: context
updates:
  - 10_topics/re-04-state/sources.md
  - 10_topics/re-06-measure/sources.md
---

# Harness the Memory (SubMem) · 来源卡

> **这是来源卡，不是消化正文。** 方法、指标、数字条件与工程配方全部在同目录 [`digest.md`](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

作者把记忆底座（memory substrate）作为单一受控变量放进统一 harness（`SubMem`），用 26 项性能与效率指标横评 11 类记忆底座（外部 8 类 + 内部 3 类）× 3 款骨干模型 × 4 套基准，证实**不存在全场景通吃的记忆底座**：对话长程事实 QA 与序列化智能体决策之间发生系统性最优翻转，且历史长度增长会触发第二轴（可扩展性）翻转。

## 问题与设定

- **受控实验框架**：固定其余 harness 组件，仅切换 11 种记忆底座（`M1` 稠密向量、`M2` 稀疏 BM25、`M3` Gist 摘要索引、`M4` 演化笔记、`M5` 双层图、`M6` 层次树、`M7` 蒸馏策略、`M8` 技能包、`M9` LoRA 权重、`M10` 全上下文、`M11` 片段聚类重预填）。
- **骨干与基准**：`Qwen3-8B`、`Qwen3-32B-AWQ`、`Gemma-4-26B-A4B-IT`；用户向 QA（`LoCoMo`、`LME-S`、`MAB` 的 LRU/TTL/CR）+ 代理向决策（`ALFWorld-unseen` 134 题、`BigCodeBench-Hard` 148 题）。
- **26 项指标**：覆盖准确率/成功率、检索召回、写/读/管理三阶段的辅助 LLM token 与 API 调用、端到端时延（`E15`）、存储开销等；并调研 2023–2026 共 52 个记忆系统（Table 3）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 11 类记忆底座（M1–M11）分类与写/读/管理操作 | §2–§3（pp. 2–4） |
| 52 个既有记忆系统评测盲区统计 | Table 3（p. 4–5） |
| 用户向 QA 主表（LoCoMo / LME-S / MAB） | Table 1（p. 5–6） |
| 代理向决策主表（ALFWorld-unseen / BigCodeBench-Hard） | Table 2（p. 6–7） |
| 局限与 Mem0/MemGPT/Zep 排除原因 | Limitations & Appendix B.5 |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
| Table 1 | pp. 5–6 | 3 款骨干 × 10 种底座在 LoCoMo/LME-S/MAB 上的 P4 与 E15 | 否 |
| Table 2 | pp. 6–7 | 3 款骨干 × 10 种底座在 ALFWorld-unseen / BigCodeBench-Hard 上的 TSR/Pass@1/E15 | 否 |
| Table 3 | pp. 4–5 | 52 个记忆增强 LLM 系统的基准与效率报告全景 | 否 |

## 作者自述局限

- 刻意排除 `MemGPT`、`Mem0`、`Zep` 出主受控对比（因它们的控制器策略超出单变量框架，且辅助 LLM 预算高 1–2 个数量级，仅放附录 B.5 成本分析）。
- `M8` / `M11` 是 `MemSkill` / `EpiCache` 的 harness 兼容近似；统一 harness 可能不利于依赖自有控制器的系统。
- 代理向基准为单次贪心运行（`ALFWorld-unseen` 134 题、`BigCodeBench-Hard` 148 题），小差值只作描述性参考（仅 `M7` vs `M2` 给出 exact McNemar `p=0.016`）。
- 用户向 `P4` 裁判使用 `GPT-4O-MINI`（同为辅模型），仅与同厂另外 3 个裁判核对、未与人类标注核对。
- 查询级路由器只在 `LoCoMo` 同对话训练分布内有效，未跨未见对话泛化。

## 原文

- 本地 PDF：[2608.15008-harness-the-memory.pdf](./2608.15008-harness-the-memory.pdf)
- arXiv：https://arxiv.org/abs/2608.15008
- 代码仓库：https://github.com/Jasonya/SubMem
