---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-12-17
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
published: 2026-07-24
liveness: ISWC 2026 accepted (v2 2026-08-22; Zenodo DOI 10.5281/zenodo.20082565 + GitHub)
impact_evidence: "I1: ISWC 2026 Resources Track (doi:10.1007/978-3-032-42026-8_23); 单机构 TUM 3 人，<6 个月暂记 probation（已有公开框架 DE-TUM/NL2SHACL-Framework & 数据集）"
provenance_type: academic
region: Germany (TUM)
venue: ISWC 2026 (Springer LNCS)
reliability: high
impact: medium
arxiv: 2608.07530
title: "NL2SHACL-Bench: A Benchmark Suite for Natural Language to SHACL Translation"
authors: Yuchen Zhou, Niels Bobet, Maribel Acosta
pdf: 2608.07530-nl2shacl-bench.pdf
home: 10_topics/re-05-produce
subtopic: generation
also_supports: [representation]
evidence_role: harness-evidence
execution_form: engine
updates:
  - 10_topics/re-05-produce/generation/README.md
  - 10_topics/re-05-produce/representation/README.md
  - 10_topics/re-05-produce/representation/consumability.md
  - 10_topics/re-05-produce/claims.md
  - 10_topics/re-05-produce/sources.md
  - 10_topics/re-02-judgment/checker/README.md
  - 10_topics/re-02-judgment/claims.md
  - 10_topics/execution-forms.md
---

# NL2SHACL-Bench · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

首次系统构建面向自然语言到 SHACL 约束形状翻译（NL2SHACL）的标准基准套件：涵盖 6 个跨域与专域数据集（240 条双人复核的 `(自然语言, 本体片段 O_i, 参考 SHACL)` 三元组，覆盖 21/33 个 SHACL Core 约束组件）与 7 个递进指标（三层语法/规范/词表有效性 + 结构匹配 + 基于 `RDFGraphGen` 采样验证的 ASER 与基于一阶逻辑工具 `SHACL2FOL` 定理证明的逻辑等价率 LER），评测 4 个前沿 LLM 后发现**语法有效已接近饱和（93.6–100%），但复杂路径、反路径及 `sh:or/sh:not` 组合约束的语义等价与目标声明依然薄弱，且 LLM 会自造 `sh:condition` 等幻觉词表**。

## 问题与设定

- **问题**：以往 SHACL 生成评估要么从现有本体/数据反向挖掘，要么闭源人工评判；而**文本图结构不同但逻辑等价**，字符串与图精确匹配根本测不出生成的 SHACL 到底能不能执行等价校验。
- **数据**：6 个子集（CHEMROF 74、Invoice 78、ePO 50、DCAT 20、DBpedia 10、SNIK 8），共 240 条经 GUI 双人两轮校准；评测实际运行 234 条 × 4 模型（每子集留最后 1 条作 1-shot 示例），总计 936 次生成。
- **模型**：Claude Opus 4.7、Gemini 3.1 Pro Preview、Qwen3.5-397B-A17B、GLM-5.1（one-shot + 显式输入精确本体片段 `O_i`）。
- **引擎链**：RDF 解析检验 → SHACL-SHACL 元形状规范校验 → W3C 词表合法性检验 → `RDFGraphGen` + 验证报告（ASER）+ `SHACL2FOL` 一阶定理证明双方向包含检查（LER）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 数据集 6 子集筛选统计 | digest §4；原文 Table 1（p. 8） |
| 7 个有效性/结构/语义指标定义（ASER vs LER 互补性） | digest §3；原文 §4.3（pp. 10–12） |
| 4 大模型 3 层有效性数据 | digest §4；原文 Fig. 6 & §5.2（p. 13） |
| 6 类典型语义错误模式（含 `sh:condition` 幻觉与 `targetClass` 漂移） | digest §4；原文 §5.2 & Table 2（pp. 14–16） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 1 | p. 8 | 6 子集规模与原始过滤统计（共 240 条） | 文字摘自正文 |
| Fig. 6 | p. 13 | 4 LLM 的 RDF / Spec / Vocab 有效性通过率 | 文字摘自正文与矢量轴标 |
| Table 2 | p. 16 | 6 类 LLM 生成 SHACL 的代表性语义错误模式 | 文字摘自正文 |

## 作者自述局限

- **未覆盖 `SHACL-SPARQL`**，且假设已精确提供关联本体术语切片 `O_i` 与同域 1-shot 示例——真实未给术语映射时的生成准确率会更低。
- **ASER 与 LER 各有盲区**：`RDFGraphGen` 基于参考形状抽样，测不出目标声明（`sh:targetClass`）写偏或额外过约束（over-specification，如多加 `sh:minCount 1`）；而 `SHACL2FOL` 一阶证明会在复杂组合基数和部分特征上超时返回 `Undetermined`（ePO 与 Invoice 上占比显著）。
- `120+` 初始公网 SHACL 仓库中因不可访问、缺配套本体或形状过少导致绝大多数被筛掉，说明野外 SHACL 本身可复用治理极稀缺。

## 原文

- PDF：[2608.07530-nl2shacl-bench.pdf](./2608.07530-nl2shacl-bench.pdf)
- arXiv：https://arxiv.org/abs/2608.07530
- 代码与框架：https://github.com/DE-TUM/NL2SHACL-Framework
- 数据集（Zenodo）：https://doi.org/10.5281/zenodo.20082565
