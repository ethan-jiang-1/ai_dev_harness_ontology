---
updated: 2026-12-19
---

# 论文清单

**32 篇过门 / 20 篇移出**（2026-11-11 首轮清源；2026-11-14 Wave-1/2 补强；2026-11-28 上游提质审计清退 `2610.06255` 与 `2610.36570` 并引入 `2606.15828`/`2606.07297`/`2606.03145`；2026-11-29 `1+3 AGENTS.md` 工作流端到端验证定向补入 `2606.17573`〔EuroSys '27，admitted〕与 `2609.20804`〔4 机构 176 组受控消融，2026-12-19 补足 25 篇独立引用 I4 转 admitted〕；**2026-12-19 视野扩展扫描**增补 `2608.15008`〔NeurIPS '26 E&D，admitted〕、`2609.00006`〔11 系统源码解剖 + 37 cites，admitted〕、`2612.10226`〔OntologyBench，probation〕、`2610.19342`〔A2-Failures，probation〕）。这是全仓唯一的论文登记处（非 arXiv 会议论文 `IndusSpec-KG` 与 `HRKG-HD` 按规则入 [00_src 总账](../manifest.md)）。

> 旧口径“28 篇”“历史语料不回填”已作废。判定与理由见 [2026-11-11 来源清除审计](../../meta/records/audits/2026-11-11-source-purge.md) 与 [2026-11-28 上游信噪比审计](../../meta/records/audits/2026-11-28-source-quality-audit.md)。
> **21 篇 `admitted`、11 篇 `admitted (probation)`**；probation 到 **2027-05-11**（Wave-1/2 为 2027-05-14，2026-11-28 新进为 2027-05-28，2026-12-19 新进为 **2027-06-19**）补不到第二信号就移出。

## 过门（32）

| # | 准入 | arXiv | 短标题 | 页 | 归位 | 文件 | 卡片 | 消化 |
|---|---|---|---|---|---|---|---|---|
| 1 | admitted (probation) | 2607.28082 | GGC | 18 | 03/querying | [pdf](./2607.28082-ggc/2607.28082-ggc.pdf) | [✓](./2607.28082-ggc/card.md) | [✓](./2607.28082-ggc/digest.md) |
| 2 | admitted | 2609.10430 | Glyph | 10 | 01/access-control | [pdf](./2609.10430-glyph/2609.10430-glyph.pdf) | [✓](./2609.10430-glyph/card.md) | [✓](./2609.10430-glyph/digest.md) |
| 3 | admitted (probation) | 2610.01618 | Agents Are Systems | 28 | 06/metrics | [pdf](./2610.01618-agents-are-systems/2610.01618-agents-are-systems.pdf) | [✓](./2610.01618-agents-are-systems/card.md) | [✓](./2610.01618-agents-are-systems/digest.md) |
| 4 | admitted (probation) | 2610.11768 | Narrow and Deep | 28 | 03/projection | [pdf](./2610.11768-narrow-and-deep/2610.11768-narrow-and-deep.pdf) | [✓](./2610.11768-narrow-and-deep/card.md) | [✓](./2610.11768-narrow-and-deep/digest.md) |
| 5 | admitted | 2610.21466 | CASTON | 5 | 05/refinement | [pdf](./2610.21466-caston-refinement/2610.21466-caston-refinement.pdf) | [✓](./2610.21466-caston-refinement/card.md) | [✓](./2610.21466-caston-refinement/digest.md) |
| 6 | admitted | 2610.40482 | FIRME | 20 | 04/memory | [pdf](./2610.40482-firme/2610.40482-firme.pdf) | [✓](./2610.40482-firme/card.md) | [✓](./2610.40482-firme/digest.md) |
| 7 | admitted | 2610.41172 | Context as Infrastructure | 13 | 03/compilation | [pdf](./2610.41172-context-as-infrastructure/2610.41172-context-as-infrastructure.pdf) | [✓](./2610.41172-context-as-infrastructure/card.md) | [✓](./2610.41172-context-as-infrastructure/digest.md) |
| 8 | admitted | 2611.02395 | Solver-Like Behavior | 28 | 06/trace | [pdf](./2611.02395-solver-like-behavior/2611.02395-solver-like-behavior.pdf) | [✓](./2611.02395-solver-like-behavior/card.md) | [✓](./2611.02395-solver-like-behavior/digest.md) |
| 9 | admitted | 2611.03743 | EvoMemState | 30 | 04/memory | [pdf](./2611.03743-evomemstate/2611.03743-evomemstate.pdf) | [✓](./2611.03743-evomemstate/card.md) | [✓](./2611.03743-evomemstate/digest.md) |
| 10 | admitted | 2606.15384 | CoeusBI | 12 | 06/feasibility | [pdf](./2606.15384-coeusbi/2606.15384-coeusbi.pdf) | [✓](./2606.15384-coeusbi/card.md) | [✓](./2606.15384-coeusbi/digest.md) |
| 11 | admitted | 2609.27257 | UniDataAgent | 4 | 06/feasibility | [pdf](./2609.27257-unidataagent/2609.27257-unidataagent.pdf) | [✓](./2609.27257-unidataagent/card.md) | [✓](./2609.27257-unidataagent/digest.md) |
| 12 | admitted | 2606.01991 | SafeMCP | 25 | 01/action-gate | [pdf](./2606.01991-safemcp/2606.01991-safemcp.pdf) | [✓](./2606.01991-safemcp/card.md) | [✓](./2606.01991-safemcp/digest.md) |
| 13 | admitted | 2607.18754 | AgentDebugX | 10 | 06/failure-attribution | [pdf](./2607.18754-agentdebugx/2607.18754-agentdebugx.pdf) | [✓](./2607.18754-agentdebugx/card.md) | [✓](./2607.18754-agentdebugx/digest.md) |
| 14 | admitted (probation) | 2608.07530 | NL2SHACL-Bench | 18 | 05/generation | [pdf](./2608.07530-nl2shacl-bench/2608.07530-nl2shacl-bench.pdf) | [✓](./2608.07530-nl2shacl-bench/card.md) | [✓](./2608.07530-nl2shacl-bench/digest.md) |
| 15 | admitted (probation) | 2609.12002 | Trust LLM Judges | 16 | 02/checker | [pdf](./2609.12002-trust-llm-judges/2609.12002-trust-llm-judges.pdf) | [✓](./2609.12002-trust-llm-judges/card.md) | [✓](./2609.12002-trust-llm-judges/digest.md) |
| 16 | admitted | 2610.09793 | Formal RV Agents | 14 | 01/action-gate | [pdf](./2610.09793-formal-rv-agents/2610.09793-formal-rv-agents.pdf) | [✓](./2610.09793-formal-rv-agents/card.md) | [✓](./2610.09793-formal-rv-agents/digest.md) |
| 17 | admitted (probation) | 2610.20959 | Same Context Data Agents | 36 | 03/projection | [pdf](./2610.20959-same-context-data-agents/2610.20959-same-context-data-agents.pdf) | [✓](./2610.20959-same-context-data-agents/card.md) | [✓](./2610.20959-same-context-data-agents/digest.md) |
| 18 | admitted | 2610.28982 | Refusal Transfer | 18 | 01/action-gate | [pdf](./2610.28982-refusal-transfer/2610.28982-refusal-transfer.pdf) | [✓](./2610.28982-refusal-transfer/card.md) | [✓](./2610.28982-refusal-transfer/digest.md) |
| 19 | admitted | 2606.16603 | VeriGraph | 10 | 02/evidence | [pdf](./2606.16603-verigraph/2606.16603-verigraph.pdf) | [✓](./2606.16603-verigraph/card.md) | [✓](./2606.16603-verigraph/digest.md) |
| 20 | admitted (probation) | 2611.06662 | GraphRail | 8 | 02/evidence | [pdf](./2611.06662-graphrail/2611.06662-graphrail.pdf) | [✓](./2611.06662-graphrail/card.md) | [✓](./2611.06662-graphrail/digest.md) |
| 21 | admitted | 2610.18457 | KAIROS | 15 | 01/commit-gate | [pdf](./2610.18457-kairos/2610.18457-kairos.pdf) | [✓](./2610.18457-kairos/card.md) | [✓](./2610.18457-kairos/digest.md) |
| 22 | admitted (probation) | 2610.00037 | Guarded Commits | 10 | 01/commit-gate | [pdf](./2610.00037-guarded-commits/2610.00037-guarded-commits.pdf) | [✓](./2610.00037-guarded-commits/card.md) | [✓](./2610.00037-guarded-commits/digest.md) |
| 23 | admitted | 2610.20960 | StepSafe | 30 | 01/action-gate | [pdf](./2610.20960-stepsafe/2610.20960-stepsafe.pdf) | [✓](./2610.20960-stepsafe/card.md) | [✓](./2610.20960-stepsafe/digest.md) |
| 24 | admitted | 2606.15828 | Configuration Smells in AGENTS.md | 11 | 03/projection | [pdf](./2606.15828-agents-md-smells/2606.15828-agents-md-smells.pdf) | [✓](./2606.15828-agents-md-smells/card.md) | [✓](./2606.15828-agents-md-smells/digest.md) |
| 25 | admitted | 2606.07297 | SWE-Explore | 20 | 03/querying | [pdf](./2606.07297-swe-explore/2606.07297-swe-explore.pdf) | [✓](./2606.07297-swe-explore/card.md) | [✓](./2606.07297-swe-explore/digest.md) |
| 26 | admitted (probation) | 2606.03145 | Text-to-SQL Friendly Logical Design | 13 | 03/projection | [pdf](./2606.03145-text2sql-friendly-logical-design/2606.03145-text2sql-friendly-logical-design.pdf) | [✓](./2606.03145-text2sql-friendly-logical-design/card.md) | [✓](./2606.03145-text2sql-friendly-logical-design/digest.md) |
| 27 | admitted | 2606.17573 | Cordon: Semantic Transactions | 14 | 01/commit-gate | [pdf](./2606.17573-cordon-semantic-transactions/2606.17573-cordon-semantic-transactions.pdf) | [✓](./2606.17573-cordon-semantic-transactions/card.md) | [✓](./2606.17573-cordon-semantic-transactions/digest.md) |
| 28 | admitted | 2609.20804 | Harness Design for Coding Agents | 43 | 06/feasibility | [pdf](./2609.20804-harness-design-coding-agents/2609.20804-harness-design-coding-agents.pdf) | [✓](./2609.20804-harness-design-coding-agents/card.md) | [✓](./2609.20804-harness-design-coding-agents/digest.md) |
| 29 | admitted | 2608.15008 | Harness the Memory (SubMem) | 54 | 04/memory | [pdf](./2608.15008-harness-the-memory/2608.15008-harness-the-memory.pdf) | [✓](./2608.15008-harness-the-memory/card.md) | [✓](./2608.15008-harness-the-memory/digest.md) |
| 30 | admitted | 2609.00006 | Coding Agent Harness Anatomy (11 Systems) | 83 | 03/querying | [pdf](./2609.00006-coding-agent-harness-anatomy/2609.00006-coding-agent-harness-anatomy.pdf) | [✓](./2609.00006-coding-agent-harness-anatomy/card.md) | [✓](./2609.00006-coding-agent-harness-anatomy/digest.md) |
| 31 | admitted (probation) | 2612.10226 | OntologyBench | 29 | 05/generation | [pdf](./2612.10226-ontologybench/2612.10226-ontologybench.pdf) | [✓](./2612.10226-ontologybench/card.md) | [✓](./2612.10226-ontologybench/digest.md) |
| 32 | admitted (probation) | 2610.19342 | A2A Boundary Failures (A2-Failures) | 20 | 06/failure-attribution | [pdf](./2610.19342-a2a-boundary-failures/2610.19342-a2a-boundary-failures.pdf) | [✓](./2610.19342-a2a-boundary-failures/card.md) | [✓](./2610.19342-a2a-boundary-failures/digest.md) |

## 移出（20）

| arXiv | 短标题 | 理由 | 审计 |
|---|---|---|---|
| 2510.26683 | Evontree | G1 过期（2025-10） | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2510-26683) |
| 2607.22868 | What Can Be Enforced | 单作者；无 I1–I3 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2607-22868) |
| 2609.01780 | KGVoyager | 单机构；匿名仓库 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2609-01780) |
| 2609.14652 | NLKGQ | 单作者；无采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2609-14652) |
| 2610.06255 | Controlled Variation Space | 0 实验纯概念推演（违背 §4.4.3） | [tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-06255) |
| 2610.08082 | POLAR | 单机构；无代码/采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082) |
| 2610.16838 | Same Operation | 单机构；无采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-16838) |
| 2610.21983 | OntoAct | 单机构；模拟 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-21983) |
| 2610.35267 | Diagnose Workflow | position paper；quality C | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-35267) |
| 2610.36325 | Ontology multi-agent | 单机构；单域 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36325) |
| 2610.36335 | OA-RAG | 单机构；无代码/采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36335) |
| 2610.36570 | CASEL | 非顶会纯模拟、0 引用、单腿撑 E-15 | [tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570) |
| 2610.37123 | SFE-O | 质量 C；约束未落 SHACL | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37123) |
| 2610.37407 | Commit Boundary | 单作者；质量 C | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407) |
| 2610.37809 | Ontology Catch | 单机构；无代码/采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809) |
| 2610.38326 | MIOE | 单机构；有代码但无独立使用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-38326) |
| 2610.41785 | Peeling Matryoshka | 单作者；L1 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41785) |
| 2610.41901 | ReX-GG | L1；无采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41901) |
| 2611.01276 | OntoDoc | 单机构；无采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-01276) |
| 2611.03534 | Power System Agentic | 公司报告；无独立采用 | [tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-03534) |

## 核验状态

| 项 | 状态 |
|---|---|
| 32 篇 ID 有效、PDF 可下载 | 已核（2026-11-07 / 11-09 / 11-12 / 11-14 / 11-28 / 11-29 / **12-19**） |
| 32 篇标题与首页一致 | 已核（PDF 首页标题比对） |
| 32 篇建卡 + digest | 全部；深度见各卡 |
| 20 篇移出 | 已核（2026-11-11 / 2026-11-28）；原文在 git 历史 |
| 准入判定 | **21 admitted + 11 probation**（2026-12-19 `2609.20804` 转 admitted，同日视野扩展新入 2 admitted + 2 probation）；依据见 [2026-11-28 审计](../../meta/records/audits/2026-11-28-source-quality-audit.md)、[2026-12-19 雷达底稿](../../meta/records/workpapers/2026-12-19-expansion-radar.md) 与各自卡 |
