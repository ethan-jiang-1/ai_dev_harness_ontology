---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-10-06
liveness: ACM CCS 2026 Workshop (CPSIoTSec '26, Nov 15-19 2026) + open GitHub
impact_evidence: "I1: peer-reviewed ACM CCS 2026 Workshop CPSIoTSec '26 (doi:10.1145/3847353.3847499); I2: Clone Systems + International Hellenic Univ + Univ of Thessaly + Aristotle Univ of Thessaloniki"
provenance_type: academic
region: Greece (Clone Systems / IHU / UTh / AUTH)
venue: ACM CCS 2026 Workshop (CPSIoTSec '26)
reliability: high
impact: high
arxiv: 2610.09793
title: "Formal Runtime Verification for Tool-Using LLM Agents"
authors: Nikolaos Kekatos, Panagiotis Katsaros, Alexios Lekidis, et al.
pdf: 2610.09793-formal-rv-agents.pdf
home: 10_topics/re-01-constraint
subtopic: action-gate
also_supports: [policy]
evidence_role: execution-test
execution_form: engine
updates:
  - 10_topics/re-01-constraint/action-gate/README.md
  - 10_topics/re-01-constraint/policy/README.md
  - 10_topics/re-01-constraint/claims.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-06-measure/trace/README.md
  - 10_topics/conclusions.md
  - 10_topics/execution-forms.md
---

# Formal Runtime Verification for Tool-Using LLM Agents · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、判断、工程用法都在同目录 [digest.md](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

把无修改的形式化时序监控引擎（MonPoly / DejaVu / Isabelle 验证内核 VeriMon，基于度量一阶时序逻辑 **MFOTL**）挂在工具调用轨迹外部，无需改模型即可检查跨步骤权限前提与时间窗约束：通用 5 条策略可检出 70.1% AgentDojo 与 71.8% STAC 成功攻击，但会因基准缺显式审批造成 29.3% 误报；绑定参数来源后把银行业误报从 44.0% 压到 24.0%，但同时揭穿一条新攻击面——**朴素来源谓词可被单行目录注入毒化 94–99% 逃逸，唯有升级为调用–返回配对绑定才将逃逸降到 0.0%**。

## 问题与设定

- **问题**：单步/无状态拦截规则既拦不住跨多步拼接的无害工具链攻击（STAC），又无法区分「查过通讯录并经批准的转账」和「突然转账给未核实收款人」。
- **引擎**：离线重放工具日志并规范化为逻辑事件，输入无修改的一阶时序监视器 `MonPoly`（并用 `DejaVu` 与 Isabelle/HOL 形式化验证过的内核 `VeriMon` 交叉验证语义一致）。
- **数据与规模**：`AgentDojo`（6,680 攻击轨迹 + 123 良性 GPT-4o 轨迹，及 22 个模型汇总）、`STAC`（483 攻击链）、`R-Judge`（571 记录）、`τ-bench`（1,980 轨迹用作审批事件基准对比），外加合成时序验证集 `AgentTrace-T`。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 规范化事件与 5 条通用/参数化 MFOTL 策略 | digest §3；原文 §3–4（pp. 3–5） |
| AgentDojo / STAC / R-Judge / τ-bench 数字 | digest §4；原文 Tables 1, 2, 4, 5（pp. 4–7） |
| 来源毒化攻击（94–99% 翻转）与调用–返回配对修复（0.0%） | digest §4；原文 §5.2 Table 3（p. 6） & App B.5 |
| 工具分类敏感性与 MonPoly 吞吐（0.8M ev/s, ≤14 MB RSS） | 原文 App B.3–B.4（pp. 12–13） |

## 图表索引

| 图/表 | 页码 | 说明 | 已提取 |
|---|---|---|---|
| Table 1–2 | pp. 4–5 | 通用 vs 参数化 MFOTL 检出率与良性误报率 BFR | 文字摘自正文 |
| Table 3 | p. 6 | 来源毒化与加固（Call-Answer Provenance Binding）对比 | 文字摘自正文 |
| Table 4–5 | pp. 6–7 | 四大公开基准的审批事件/时间戳就绪度审计 | 文字摘自正文 |

## 作者自述局限

- **只能覆盖「结构/时序前提类」风险，对纯内容语义类风险无效**（R-Judge 上仅检出 23.6%，因恶意代码载荷或欺骗内容本身不违反工具调用时序结构）。
- 当前评估是离线轨迹重放（因公共数据集普遍无真实时间戳和审批标记，`AgentDojo` 甚至 0/6,899 次显式审批），在线阻断需改造运行底座记录结构化前提字段。

## 原文

- PDF：[2610.09793-formal-rv-agents.pdf](./2610.09793-formal-rv-agents.pdf)
- arXiv：https://arxiv.org/abs/2610.09793
- DOI：https://doi.org/10.1145/3847353.3847499
- 代码：https://github.com/nikos-kekatos/formal-rv-tool-using-llm-agents
