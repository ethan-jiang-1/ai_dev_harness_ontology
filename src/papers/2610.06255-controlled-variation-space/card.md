---
status: draft
source_type: preprint
reading: 已消化
provenance: 原文正文
updated: 2026-11-14
admission: admitted (probation)
gate_checked: 2026-11-14
published: 2026-10-05
liveness: "arXiv 2610.06255v1 [cs.SE] (2026-10-05)"
impact_evidence: "I2: Findustrial GmbH + Munich Univ. of Applied Sciences 学研跨界合作 (<6 月且为概念设计论文章节无独立实证基准，暂记 probation，待补 I1/I3/I5)"
provenance_type: academic
region: Austria / Germany
venue: arXiv preprint
reliability: medium
impact: medium
arxiv: "2610.06255"
title: "LLM Non-Determinism in Deterministic Processes: A Controlled Variation Space for Constraining the Propagation of Non-Determinism"
authors: "Paul Darius Mandl, Peter Mandl, Martin Häusl"
pdf: 2610.06255-controlled-variation-space.pdf
home: topics/04-state
subtopic: determinism
also_supports:
  - topics/01-constraint/commit-gate
  - topics/02-judgment/checker
evidence_role: mechanism-only
execution_form: none
updates:
  - topics/04-state/determinism/README.md
  - topics/04-state/sources.md
  - topics/04-state/claims.md
---

# Controlled Variation Space · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

针对传统软件流程期望“同输入得同状态”而 LLM 在实际服务中受浮点数值效应、动态批处理等因素无法实现完全逐 token 复现的矛盾，提出**受控非确定性（Controlled Non-Determinism）与确定性包络（Deterministic Envelope）**：不再执着于强迫模型两次输出字节一致，而是将非确定执行装入受限变体空间 `B_i`，前置固定目标投影 `π_i`、退出检查规则 `C_i` 与外部不可变测试防线，只有通过 `G_i` 验收的结果才允许晋升为权威流程状态 `s_i^+`。

## 问题与设定

**概念架构与合规软件开发场景推演（纯概念与流程建模，无实跑 LLM 基准实验）**：
- 以支付 API 添加 IBAN 校验需求（`REQ-142`：非法 IBAN 返回 HTTP `422`）为典型案例（§IV，pp. 6–8），演示受控输入状态 `s_i^-`（commit + 需求版本 + 规则）、变体空间 `B_i`（编码 agent 修改代码/测试但作为工作态隔离）、流程相关投影 `π_i`、退出检查 `G_i`（含条件 `c1..c7`，其中 `c7` 核验验收测试自身未被篡改）及追溯运行工件 `R_i^(r)` 的端到端机制。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 确定性包络模型 `s_i^- -> B_i -> G_i -> s_i^+` 与七类组件 | §§II–III（pp. 2–6） |
| 外部不可补偿副作用与阶段隔离讨论 | §III-F / §III-G（pp. 6–7） |
| 合规软件开发 IBAN 实例与条件 `c1..c7` | §IV / Table II（pp. 6–8） |
| 八项工程设计准则（DG1–DG8）与局限 | §§V–VI（pp. 8–10） |

## 作者自述局限

- **无实证基准评估（Conceptual Only）**：论文仅建构正式化流程概念并以合规编码示例说明，没有跑多模型对比测试集，也没有量测包络引入的实际成本与通过率数字。
- **覆盖上限取决于投影 `π_i` 与条件 `C_i`**：包络只保证 `π_i` 所投影的属性和 `C_i` 所验条件跨运行一致；被 `π_i` 忽略或未入 `C_i` 的隐蔽副作用（如潜在可维护性债务、漏测分支）仍会跨过出口闸流入权威状态（§VI）。
- **尚无通用自动推导 `π_i` 的方法**：如何从自然语言业务需求无漏提取最小充分流程投影 `π_i`，目前只能依赖已有测试/接口契约/安全扫描与人工补充，尚无通用算法（§VI）。
- **外部不可逆副作用限制包络尺寸**：一旦允许变体空间内部向外部世界发送无回滚写操作，整个“工作态/权威态”隔离即告失效，因此包络必须把外部写操作推到退出闸之后或前置拦截（§III-F）。

## 原文

- arXiv: https://arxiv.org/abs/2610.06255
