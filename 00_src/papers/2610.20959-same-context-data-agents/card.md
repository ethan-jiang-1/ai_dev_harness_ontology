---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-17
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
published: 2026-10-14
liveness: arXiv v2 2026-10-22
impact_evidence: "I2: USC + Oracle AI + UPenn（<6 个月暂记 probation；7 模型 × 8 CET 全组合 × 5 基准 1,514 长视野任务实证）"
provenance_type: academic
region: US (USC / Oracle AI / UPenn)
venue: arXiv preprint
reliability: high
impact: high
arxiv: 2610.20959
title: "Same Context, Different Agents: A Behavioral Study of Semantic Layers, Multi-Agent Orchestration and Memory Compaction in Data Agents"
authors: Zhivar Sourati, Marianne Menglin Liu, Zheng Wang, Rongguang Wang, Sai Ashish Somayajula, Tao Sheng, Kyu J. Han, Sujith Ravi, Dan Roth
pdf: 2610.20959-same-context-data-agents.pdf
home: 10_topics/re-03-knowledge
subtopic: projection
also_supports: []
evidence_role: harness-evidence
execution_form: context
updates:
  - 10_topics/re-03-knowledge/projection/README.md
  - 10_topics/re-03-knowledge/claims.md
  - 10_topics/re-03-knowledge/sources.md
  - 10_topics/re-04-state/memory/README.md
  - 10_topics/re-04-state/claims.md
  - 10_topics/re-04-state/sources.md
  - 10_topics/conclusions.md
---

# Same Context, Different Agents · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

首次把三大上下文工程技术（CET）——**语义层（Semantic Layer，包含本体+画像+关联）**、**多代理编排（Orchestration）**、**记忆压缩（Compaction）**——放到同一框架全 8 种开/关组合上，用 7 个 LLM 跑 5 大异构数据基准（1,514 个长视野任务）证明：**CET 效果根本不是技术本身固定属性，而取决于模型默认行为习性（调查者 / 抢答者 / 提前放弃者）**——对抢答者编排猛涨 `+22.8pp`（`4×` 费用），对放弃者语义层涨 `+4.6pp`（仅 `1.14×` 费用）；但**对本来就会查的强模型（Investigators），三种 CET 全部使其准确率下降或持平（最高跌 `-5.0pp`）且全都推高账单**（语义层使强模型把导览当答案、停止使用工具的回合准确率从 `68% → 31%`；记忆压缩必须放在语义层外并用语义层锚定，才能避免死循环）。

## 问题与设定

- **问题**：学术与工程常单独夸赞语义层、编排或上下文压缩各能提多少分，从不问它们在同一块有限 prompt 上互相干扰什么，也不看它们对最强模型是不是反成负优化。
- **三大干预（2³=8 组合）**：（1）`Semantic Layer`（离线由模型生成本体+数据画像+表连接路径，按问题注入首步上下文并可检索）；（2）`Orchestration`（无工具 planner 拆分任务给专科子代理并由 verifier 审签）；（3）`Compaction`（每步重写边界工作记忆，**语义层单独置于工作记忆之外防重写丢失**）。
- **基准（1,514 长任务）**：KramaBench（104）、DataClaw（492）、FDABench Report（218）、FDABench Choice（320）、HybridDeepResearch（380）。
- **模型（7 个聚类成 3 群）**：Investigators（Claude Opus 5.5 / GPT-6 Astra / Sonnet 5.5）、Premature Answerers（GPT-5.5 / GPT-5.4）、Early Stoppers（Gemini 2.5 Flash / GLM-4.7-Flash）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 3 类行为群聚类与基线基准分 | digest §3–4；原文 §4.1 Table 1（p. 4） |
| 8 种 CET 组合全表 + 费用倍数 + 过程分反差 | digest §4；原文 §4.2 Figs. 4–5 / Table 2（pp. 5, 8） |
| 语义层让强模型「停查工具（68%→31%）」反效果与压缩循环机制 | digest §4；原文 §4.4–4.6 Fig. 7（pp. 6–8） |
| 成本、超参、行为指标细表 | 原文 Appendices A–M（pp. 12–37） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 1 & Fig. 4 | pp. 4–5 | 3 类模型基线成绩与单 CET 准确率–成本二维箭头图 | 文字摘自正文 |
| Fig. 5 & Fig. 7 | pp. 5, 7 | 任务需求交叉矩阵与语义层「省调用却停查且涨价」对比 | 文字摘自正文 |
| Table 2 | p. 8 | 7 模型 × 8 CET 全组合平均分总表 | 文字摘自正文 |

## 作者自述局限

- 只测了 3 种 CET 各自的单一典型实现；语义层本身为模型离线归纳生成的文本导览，而非带强静态 SHACL/OBDA 运行时强校验；在固定配置而非按行为自适应切换下评估。
- 主要面向「异构数据发现与问答」（文件+SQL+文档+Web），并未涵盖纯粹软件修改或数学证明等其他工作流。

## 原文

- PDF：[2610.20959-same-context-data-agents.pdf](./2610.20959-same-context-data-agents.pdf)
- arXiv：https://arxiv.org/abs/2610.20959
