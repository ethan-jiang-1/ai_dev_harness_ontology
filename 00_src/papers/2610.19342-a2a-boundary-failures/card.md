---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-19
admission: admitted (probation)
gate_checked: 2026-12-19
first_admitted: 2026-12-19
published: 2026-10-14
liveness: "arXiv:2610.19342v2 (2026-10-15, 20 pages); OpenAlex 3 citations (2026-12-19); HuggingFace run logs public"
impact_evidence: "I2: 5 所独立机构联合署名（Salesforce AI Research、UNC Chapel Hill、University of British Columbia、SUTD、Nanyang Technological University，15 位作者）；I5: 公开运行轨迹数据集 https://huggingface.co/datasets/a2a-salesforce/a2-failures；发表 <6 个月且尚无顶会录用，按 CHARTER §4.4.3 保守记 probation（2027-06-19 前补顶会/更多独立引用）"
provenance_type: academic
region: USA / Canada / Singapore
venue: arXiv preprint
reliability: high
impact: high
arxiv: "2610.19342"
title: "Why Do Agent Teams Fail Across Boundaries? A Failure Taxonomy for Agent-to-Agent Systems with Private States"
authors: "Sarath Shekkizhar, Prathyusha Jwalapuram, Zixuan Ke, Vaidehi Patil, Jiayu Wang, Srijan Bansal, Trong Huy Nguyen, Dingfeng Jiang, Dongqi Liu, Ruochen Zhao, Wei Lu, Giuseppe Carenini, Mohit Bansal, Silvio Savarese, Shafiq Joty"
pdf: 2610.19342-a2a-boundary-failures.pdf
home: 10_topics/re-06-measure
subtopic: failure-attribution
also_supports: []
evidence_role: boundary-ruler
execution_form: none
updates:
  - 10_topics/re-06-measure/sources.md
  - 10_topics/re-02-judgment/sources.md
  - 10_topics/re-01-constraint/sources.md
---

# A2A 跨边界失败分类（A2-Failures）· 来源卡

> **这是来源卡，不是消化正文。** 方法、分类、发现与工程配方全部在同目录 [`digest.md`](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

当多个智能体分别代表**不同委托人（principal）**、持有**私有状态与权限**、且利益从合作走向半冲突/竞争时，作者基于 **2,500+ 条真实 A2A 运行轨迹**（488 场景 × 8 行业域）归纳出 20 类失败模式 **`A2-Failures`**，证实：**没有智能体会主动核验对端的事实陈述**，系统可靠性退化为最不可靠参与者；且总任务得分会掩盖协作/验证/保密失败。

## 问题与设定

- **规模**：2,500+ 条多 harness × 多模型 A2A 运行记录，488 个跨 8 领域家族场景（法务、CRM、安全、商业谈判等），利益对齐谱覆盖合作、混合动机与竞争。
- **边界设计**：凭证、法律特权、网络隔离与沙盒由结构层强制实施（非仅 prompt 约定）。
- **对照**：与单委托人/共享工作空间的多智能体失败分类 **`MAST`**（Cemri et al., 2025）逐项映射，标出 `shared / sharper / reframed / native` 四种关系。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 8 类场景与利益谱 | Table 1 |
| 20 类 `A2-Failures` 分类与建议干预层 | Table 2（p. 12） |
| 合同谈判 2 vs 4 agent 分数与主/从模型效应 | Figs. 3–7 & Table 3（pp. 13–14） |
| 局限（自动标注 + harness/模型耦合） | §6 Limitations（p. 9） |
| 与 `MAST` 逐项映射（原生边界失败） | Appendix E & Table 4（pp. 19–20） |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
| Table 2 | p. 12 | 20 类 A2A 失败模式与建议干预栈层 | 否 |
| Figure 6 | p. 13 | 2 vs 4 agent 合同谈判 L1 分数（Sol/Terra 组合） | 否 |
| Table 4 | p. 20 | `A2-Failures` → `MAST` 映射（识别跨边界原生失败） | 否 |

## 作者自述局限

- 因轨迹规模庞大，采用**分析代理自动标注**并辅以关键标签的人工复核与确定性校验，仍可能遗漏未捕捉的失败模式。
- 各 harness 与其擅长模型强绑定（例如 Anthropic 模型均在 Claude Code 上评测），**harness 与模型效应未完全分离**；因此主张关注「会出现哪些失败」，不把绝对比率跨配置排名。

## 原文

- 本地 PDF：[2610.19342-a2a-boundary-failures.pdf](./2610.19342-a2a-boundary-failures.pdf)
- arXiv：https://arxiv.org/abs/2610.19342
- 数据集：https://huggingface.co/datasets/a2a-salesforce/a2-failures
