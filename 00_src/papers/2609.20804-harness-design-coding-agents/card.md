---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-19
admission: admitted
gate_checked: 2026-12-19
first_admitted: 2026-11-29
published: 2026-09-17
liveness: arXiv v1 (2026-09-17) + HN technical discussion & Hugging Face Papers (2026-09/10) + OpenAlex 25 independent citations (2026-12-19)
impact_evidence: "I2: 4 independent institutions (UMass Amherst, Emory University, UNC Charlotte, Zoom Video Communications; Hamed Zamani & Fei Liu groups) with 176-setting 2-benchmark controlled ablation; I4: 25 independent citations (OpenAlex W7213605503, 2026-12-19; 25 distinct first authors, 40 institutions, no overlap with original 9 authors) — second independent signal, G3 pass; 2026-12-19 upgraded from admitted (probation) to admitted"
provenance_type: academic
region: US (UMass Amherst / Emory / UNC Charlotte / Zoom)
venue: arXiv preprint
reliability: high
impact: medium
arxiv: "2609.20804"
title: "An Empirical Study of Harness Design for Coding Agents"
authors: "Run-Ze Fan, Zihao Zhang, Simin Ma, Yebowen Hu, Shouju Wang, Kaiqiang Song, Fei Liu, Hamed Zamani, Xiaoyang Wang"
pdf: 2609.20804-harness-design-coding-agents.pdf
home: 10_topics/re-06-measure
subtopic: feasibility
also_supports: [metrics]
evidence_role: harness-evidence
execution_form: none
updates:
  - 10_topics/re-06-measure/sources.md
  - 10_topics/re-06-measure/claims.md
  - 10_topics/re-06-measure/feasibility/mechanism.md
  - 10_topics/conclusions.md
  - 10_topics/evidence-anchors.md
  - 10_topics/objects.md
  - 10_topics/execution-forms.md
---

# An Empirical Study of Harness Design for Coding Agents · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程配方全部在同目录 [`digest.md`](./digest.md)；下游默认只读 digest。
> **转正注（2026-12-19）**：本文 2026-11-29 按 CHARTER §4.4.3 以 `admitted (probation)` 入池（当时缺第二独立信号）。2026-12-19 复核 OpenAlex：25 篇独立引用（25 位不同第一作者、40 个机构、与原 9 位作者无重叠）满足 I4 的「≥10 个独立引用」；与 I2 合并过 G3，转 `admitted`。仍未确认顶会接收（I1）或公开复现代码（I5）；单 run、开源权重等限制仍在。详见 [I4 引用审计](../../../meta/records/audits/2026-12-19-harness-design-i4-citations.md)。

## 一句话（作者主张）

固定编码智能体的执行循环与底盘后，在 4 模型 × 2 基准 × 176 组匹配设置上独立消融**上下文管理、显式规划脚手架、动作空间（预定义工具集 vs 纯 Bash）**三大 harness 部件，证明不存在普适最优 harness——每个部件的净收益随上下文预算、模型能力档位与任务类型发生系统性方向翻转。

## 问题与设定

- **模型**：同族能力阶梯 `Nemotron-3`（30B / 120B / 550B）+ 跨族对照 `Mistral-Medium-3.5-128B`（SGLang BF16，`temp=0`）。
- **基准与规模**：`SWE-Bench Verified`（500 题 Python 仓库修补）+ `Terminal-Bench 2.1`（89 题端到端命令行任务）；5 种上下文策略（T0–T4）× 4 档窗口预算（32k/64k/96k/128k）+ T4/128k 下规划与动作空间单因素消融 = **176 组实验设置**，配对精确 McNemar 检验 + BH FDR 控制（`q < 0.05`）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 三大可变部件与固定底座（安全门/编辑后静态诊断/卡死检测） | §2.1–§2.4 & Fig. 2 & Tables 1–2 & Alg. 1（pp. 3–6） |
| SWE-Bench Verified 全部 88 组成功率与成本 | Table 3（p. 7） |
| Terminal-Bench 2.1 全部 88 组成功率与成本 | Table 4（p. 8） |
| 规划开关对轮次/工具调用/输入 token 的百分比变化 | Table 5 & Fig. 6（p. 11） |
| 轨迹阶段分解、未编辑中止率与动作粒度（re-patch/edit lines） | §4 & Tables 6–7 & Figs. 8–9（pp. 12–14） |
| 作者自述局限 | Limitations（p. 16） |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
| Fig. 2 / Alg. 1 | pp. 4–5 | 编码 harness 循环与 T4 两阈值分阶段压缩流程 | 否 |
| Tables 3–4 | pp. 7–8 | SWE-Bench（500 题）与 Terminal-Bench（89 题）全量消融表 | 否 |
| Tables 5–7 | pp. 11, 13–14 | 规划与动作空间改变轨迹长度、止停与编辑粒度的机制数据 | 否 |

## 作者自述局限

- 仅测试各自部件的一种具体实现（如单套规划提示词、固定 0.6/0.85 软硬阈值）；动作空间消融是「工具集 + 提示词 + 写前必读状态追踪 + 编辑后自动 ruff/pyflakes 诊断」的整包接口对比，未拆离工具数与诊断钩子的单独效应。
- 规划与动作空间仅在 `T4/128k` 下做单因素消融（未跑全因子交叉）；每设置仅跑 1 次（单 run，无多 run 方差），且 Terminal-Bench 仅 89 题导致多数单格未达 McNemar 显著。
- 模型覆盖 4 个开源权重模型（不含闭源前沿模型），且 SWE-Bench 限于 Python；跨模型交叉点需迁移前重测。

## 原文

- PDF：[2609.20804-harness-design-coding-agents.pdf](./2609.20804-harness-design-coding-agents.pdf)
- arXiv：https://arxiv.org/abs/2609.20804
- 公开代码：论文正文未附自研 harness 公开仓库 URL（仅引用 LangGraph / Harbor / OpenCode）。
