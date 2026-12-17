---
status: draft
source_type: preprint
reading: 已消化
provenance: 原文正文
updated: 2026-11-14
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
published: 2026-09-02
liveness: "arXiv 2610.00037v1 [cs.DB] (2026-09-02 submitted / 2026-10 announced)"
impact_evidence: "I2: MPI-SWS + MIT CSAIL + Purdue 三机构数据库/系统学者联合出品 (<6 月、无公开代码仓或独立引用暂记 probation，待补 I1/I3/I5)"
provenance_type: academic
region: Germany / USA
venue: arXiv preprint
reliability: medium
impact: medium
arxiv: "2610.00037"
title: "Guarded Commits: Transactional Human Approvals for LLM Workflows"
authors: "Laurent Bindschaedler, Ferdi Kossmann, Chunwei Liu, Jason Mohoney"
pdf: 2610.00037-guarded-commits.pdf
home: 10_topics/re-01-constraint
subtopic: commit-gate
also_supports:
  - 10_topics/re-01-constraint/policy
  - 10_topics/re-04-state/determinism
evidence_role: harness-evidence
execution_form: compiled
updates:
  - 10_topics/re-01-constraint/commit-gate/README.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-01-constraint/claims.md
---

# Guarded Commits · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

针对人类审批与 Agent 运行时凭证分离（人点了外部 UI 按钮、日志写了谁同意，但执行提交的 Agent 持有行动凭证且未在提交点核验证据与策略绑定）的问题，提出把审批提升为一等工作流状态：在不可逆外部动作执行前，通过追加式账本（ledger）写入带内容寻址工件哈希与策略版本的决议记录，并由**凭证隔离的提交适配器（credential-confined commit adapter）**统一核验执行路径覆盖率、账本前缀锁定、工件身份与重用边界。

## 问题与设定

以追溯重放（trace reconstruction）+ 合成 DAG 故障注入验证为主（非线上活体系统实时对照）：
1. **合成工作流计划验证器**：`999` 个含缺闸、错闸类型或未覆盖分支的合成无环工作流 DAG（Faulted vs Unfaulted）。
2. **三类公开历史轨迹集（共 `271,035` 条轨迹）**：`W-PR`（`33,056` 条 GitHub PR 评审轨迹）、`W-Tran`（`236,532` 条 Wikimedia 翻译编辑轨迹）、`W-Sugg`（`1,447` 条 CoAuthor 写作建议轨迹），检验内容寻址重放一致率与策略重用（Cache-only vs Cache+rules）的免审率/分歧率权衡。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 五要素 Guarded Commit 契约、账本决议记录与凭证隔离适配器 | §§2–4（pp. 2–6） |
| 合成 DAG 验证器、工件哈希往返与策略扫描主表 | Table 2（p. 8） |
| Avoidance–Disagreement 曲线与 W-Tran 规则分歧归因 | §5.2–§5.3 / Fig. 2（pp. 8–9） |
| 痕迹重放局限与与真实权限凭证分离讨论 | §§6–7（pp. 9–10） |

## 作者自述局限

- **仅限历史痕迹重建（Trace Reconstruction Only）**：公开轨迹中**原生加密凭证证明在三大数据集均占 `0%`**，本文没有线上运行时的真实延迟测试，也未做实时人类实验对比（摘要 & Table 2）。
- **证明的是“合规路径覆检”，而非“审查质量”**：提交适配器只核对某条轨迹确实带着规定策略版本经过了批准闸口和同一内容哈希，**无法证明人类审阅人看懂了代码或治理策略本身没错**（§6）。
- **工件缺失边角**：`W-Tran` 上有 `7.9%`（即覆盖率 `92.1%`）轨迹因源转储目标为空而无法完成哈希绑定，证明下游工程落地仍强依赖强契约化的快照落盘。
- **规则豁免带来的高压分歧**：在 `W-Tran` 上加一条“文档/机翻旁路规则”虽把免人工率提高 `+8.21pp`（总 `25.0%`），却把与原审决定的分歧率推至 `10.6%`（被免除条目内条件分歧率约 `~42%`–`63%`）。

## 原文

- arXiv: https://arxiv.org/abs/2610.00037
