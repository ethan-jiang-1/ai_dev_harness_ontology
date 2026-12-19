---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-19
admission: admitted (probation)
gate_checked: 2026-12-19
first_admitted: 2026-12-19
published: 2026-12-07
liveness: "arXiv:2612.10226v1 (2026-12-07); OpenAlex 2 citations (2026-12-19); GitHub code & HuggingFace dataset live"
impact_evidence: "I2: 2 所独立高校联合署名（HKUST + HKBU，16 位作者）；I5: 公开代码仓库 https://github.com/HKUST-KnowComp/OntologyBench 与公开数据集 https://huggingface.co/datasets/Eason-nuo/OntologyBench（109 个真实企业数据单元 × 三层 Apache Ossie gold ontology + 311 审计问题）；发表 <6 个月且尚无顶会录用，按 CHARTER §4.4.3 保守记 probation（2027-06-19 前补顶会/独立引用第二强信号）"
provenance_type: academic
region: Hong Kong (HKUST / HKBU)
venue: arXiv preprint
reliability: high
impact: high
arxiv: "2612.10226"
title: "OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data"
authors: "Yisen Gao, Boyi Zhang, Hong Ting Tsang, Runyu Zhou, Qiqi Wu, Lijinfen Wan, Qidi Kong, Minho Joh, Jinyu Wu, Jiawei Zhou, Haoyu Huang, Zhongwei Xie, Yufei Li, Qiao Xiao, Jiaxin Bai, Yangqiu Song"
pdf: 2612.10226-ontologybench.pdf
home: 10_topics/re-05-produce
subtopic: generation
also_supports: [refinement]
evidence_role: execution-test
execution_form: compiled
updates:
  - 10_topics/re-05-produce/sources.md
  - 10_topics/re-03-knowledge/sources.md
  - 10_topics/re-06-measure/sources.md
---

# OntologyBench · 来源卡

> **这是来源卡，不是消化正文。** 方法、指标、数字条件与工程配方全部在同目录 [`digest.md`](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

作者以 **109 个真实企业数据单元**与经数据验证的三层 **Apache Ossie 格式** gold ontology（Semantic `S` / Ontology `O` / Mapping `M`）构建闭环基准 **OntologyBench**（构图 `T1` → 利用 `T2` → 反馈修复 `T3`），证实：**人工验证 gold ontology 稳定提分 `+8.2..+13.2pp` 且开销极低**，但 LLM 自动建出的本体客观最高仅 `0.588`、下游无显著收益且常因物理层接地错误引发**负迁移**，而反馈驱动修复（`T3`）在未见问题与未见库上**0/9 达到统计显著泛化**。

## 问题与设定

- **数据来源**：4 套公开真实企业数据源共 109 个单元（`BI-Bench` 83 个 Power BI 项目/868 CSV/94 题、`FDABench` 10 个关系库/118 题、`RelBench`、`KramaBench` 99 题；T2 合计 311 道经审计分析题；另在 gold 构建阶段检出 124 条原基准缺陷参考答案）。
- **三层格式**：严格采用 Apache Ossie 三层结构（S 语义物理层 / O 概念本体层 / M 概念-物理映射层），22,368 项可执行结构检查 100% 通过。
- **大规模运行**：1,308 次 T1 构建运行、9,641 次 T2 下游求解尝试、9 组 T3 修复配置 × 4 种 harness（`Claude Code`、`Codex`、`Auto Ontology`、`OGDA`）× 4 款 LLM（`Claude Opus 5.5`、`GPT-6.1-sol`、`DeepSeek-V4.1-Flash`、`GLM-5.3-Flash`）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 四源规模与 gold ontology 三层统计 | Tables 1–2（pp. 3–4） |
| T3 拆分（Train 50 / Held-out Same-Unit 20 / Cross-Unit 44） | Table 4（p. 5） |
| T1 十一项客观指标定义（S/M/O） | Table 5（p. 6） |
| T1 分源与分层成绩 | Tables 6–7（pp. 7–8） |
| T2 主结果（none vs self vs gold）与跨构建器/跨模型迁移 | Tables 8–10（pp. 8–9） |
| T2 计算开销与 T3 修复前/后客观及泛化结果 | Tables 11–12 & §7.1（pp. 9–11） |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
| Tables 6–7 | pp. 7–8 | 4 harness × 3 LLM 的 T1 分层得分（S/M/O） | 否 |
| Table 8 | p. 8 | 311 题 T2 主表（gold +8.2..+13.2 sig. vs self ns） | 否 |
| Table 11–12 | pp. 9–10 | T2 时延/token 开销与 T3 修复质量变化 | 否 |

## 作者自述局限

- T3 阶段未见单元上的随机重跑噪声带达 **`±4.4 pp`**（95%），导致全部 9 组 held-out 变动落入噪声带内；
- gold ontology 虽通过 22,368 项可执行验证与人工复核，仍依赖公开企业数据集中存在的 4 个源分布，未必覆盖百万级字段的超大型生产数据湖；
- `T1` 部分主观指标由双 LLM 裁判给出（另附 11 项客观可执行指标交叉核对）。

## 原文

- 本地 PDF：[2612.10226-ontologybench.pdf](./2612.10226-ontologybench.pdf)
- arXiv：https://arxiv.org/abs/2612.10226
- 代码仓库：https://github.com/HKUST-KnowComp/OntologyBench
- 数据集：https://huggingface.co/datasets/Eason-nuo/OntologyBench
