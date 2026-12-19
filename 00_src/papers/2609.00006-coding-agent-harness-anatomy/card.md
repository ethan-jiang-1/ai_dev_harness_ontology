---
status: draft
source_type: preprint
reading: 精读
provenance: 原文正文
updated: 2026-12-19
admission: admitted
gate_checked: 2026-12-19
published: 2026-07-15
liveness: "arXiv:2609.00006v1 (2026-07-15, 83 pages, second edition extending April 2026 8-system snapshots); OpenAlex 37 citations (2026-12-19)"
impact_evidence: "I2: 2 所独立机构联合署名（Inclusive Brains + Wavestone AI Lab，4 位作者）；I4: OpenAlex 37 次独立引用（2026-12-19，显著超出 ≥10 引用门槛；且已被同窗论文 arXiv:2610.36114 正文引用为 11-harness 语料基准）"
provenance_type: academic
region: France (Inclusive Brains / Wavestone AI Lab)
venue: arXiv preprint
reliability: high
impact: high
arxiv: "2609.00006"
title: "Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents -- A Source-Code Study of Eleven Systems"
authors: "Paul Barbaste, Tristan Darrigol, Germain Vu, Tom Wiltberger"
pdf: 2609.00006-coding-agent-harness-anatomy.pdf
home: 10_topics/re-03-knowledge
subtopic: querying
also_supports: []
evidence_role: harness-evidence
execution_form: none
updates:
  - 10_topics/re-03-knowledge/sources.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-04-state/sources.md
  - 10_topics/re-06-measure/sources.md
---

# Harness Engineering: 11 个编码 Agent 运行时源码解剖 · 来源卡

> **这是来源卡，不是消化正文。** 方法、观察、模式与工程配方全部在同目录 [`digest.md`](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

作者对 **11 个生产级编码 agent harness**（及第 12 个元 harness `Omnigent`）进行约 400 万行代码的源码级解剖，并在其中 8 个系统上做 **2026-04 → 2026-07 季度纵向 diff**，得出核心论断：**coding harness 已从工具演化为平台**；且全语料存在两个零例外空缺——**0/11 引入通用智能体框架**、**0/11 用向量嵌入检索代码**。

## 问题与设定

- **语料**：4 家大模型厂商原生系统（`Claude Code` TS、`Codex CLI` Rust、`Gemini CLI` TS、`Mistral Vibe` Python）+ 7 个开源系统（`OpenHands`、`Aider`、`Mini-SWE-Agent`、`Hermes`、`Pi`、`OpenCode`、`OpenClaw`）+ 对比元 harness `Omnigent`（Databricks）。
- **方法**：7 个标准子系统分解（循环、工具、上下文/记忆、安全、多智能体编排、扩展面、传输/UI）+ 季度源码快照对比。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 11 系统总表与各自标志性能力 | Table 4（p. 11–12） |
| 外层循环（loop engineering）与 `verify-on-stop` | §6（pp. 12–16） |
| 上下文管理与记忆（`lineage compaction` 等 4 策略） | §9 |
| 安全与 OS 沙盒投入 | §10 |
| 多智能体协议放置（ACP / A2A / JSONL RPC） | Table 14 |
| 平台化转向与 2026-04→07 纵向 diff | §14.5 |
| 局限、18 条设计建议与 90 行最小脚手架 | §§15–16 |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
| Table 4 | pp. 11–12 | 11 套系统语言、规模、工具数、沙盒、标志性能力对照 | 否 |
| Table 14 | 编排章 | 主代理↔子代理通信与协议角色（ACP/A2A/专有 RPC） | 否 |

## 作者自述局限

- **来源披露限定**：`Claude Code` 列采用流传的 **2026-03 源码快照**（非官方开源发布），2026-07 实际发布二进制（`2.1.206`）可能已变更。
- 纵向 diff 只覆盖 1 个季度（2026-04 → 2026-07，8 套重钉系统），更长半衰期与平台经济学仍待后续季度追踪。
- 本文是源码结构解剖，**不是**跨系统的同任务基准准确率评测。

## 原文

- 本地 PDF：[2609.00006-coding-agent-harness-anatomy.pdf](./2609.00006-coding-agent-harness-anatomy.pdf)
- arXiv：https://arxiv.org/abs/2609.00006
