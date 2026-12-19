---
status: draft
updated: 2026-12-19
---

# 06 测量派 · 证据源

> **三层读法**：N（规范性）见 [规范主干](../trunk.md)；本表是 I（资料性）/ S（线索）。定义性表述只引 N；效应只引 I；S 只进 `frontier.md`。


| 来源（digest） | 类型 | 阅读 | 支撑 | 备注 |
|---|---|---|---|---|
| [MIOE digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-38326) | preprint | 精读 | 06-L1 / 06-L10 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-38326)（provenance）；MDAS；部分分离（已撤回） |
| [Diagnose digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-35267) | preprint | 精读 | 06-L2 / 06-L6 / 06-L7 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-35267)（provenance）；五角色/七变量；position paper（已撤回） |
| [SLB digest](../../00_src/papers/2611.02395-solver-like-behavior/digest.md) | preprint | 精读 | 06-L3 / 06-L8 / 06-L9 | [card](../../00_src/papers/2611.02395-solver-like-behavior/card.md)（provenance）；SLB 本体；placeholders |
| [CAI digest](../../00_src/papers/2610.41172-context-as-infrastructure/digest.md) | preprint | 精读 | 06-L4 | [card](../../00_src/papers/2610.41172-context-as-infrastructure/card.md)（provenance）；过程指标 |
| [Ontology Catch digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809) | preprint | 精读 | 06-L4 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809)（provenance）；FP/FN 曲线 |
| [Agents Are Systems digest](../../00_src/papers/2610.01618-agents-are-systems/digest.md) | preprint | 精读 | 06-L5 / 06-L11 / 06-L12 | [card](../../00_src/papers/2610.01618-agents-are-systems/card.md)（provenance）；54% 方差；验证工具 |
| [OpenLineage digest](../../00_src/open-source/openlineage-openlineage/digest.md) | open-source | 已读规范（一个 facet；未跑） | metrics/propagation；06-L17 | [card](../../00_src/open-source/openlineage-openlineage/card.md)（provenance）；`TestRunFacet.status` pass/fail/skip；`skip` ≠ undetermined；旁路审计 |
| [AgentDebugX 论文 digest](../../00_src/papers/2607.18754-agentdebugx/digest.md) | conference (EMNLP 2026 Demos) | 精读 | failure-attribution；06-L25 / E-33 | [card](../../00_src/papers/2607.18754-agentdebugx/card.md)；Who&When 184 题 + GAIA 73 失败定向恢复 `13/73` |
| [AgentDebugX 代码 digest](../../00_src/open-source/agentdebugx-agentdebugx/digest.md) | open-source (MIT) | 已读代码（未跑） | failure-attribution / trace；06-L25 / E-33 | [card](../../00_src/open-source/agentdebugx-agentdebugx/card.md)；`DiagnosePipeline` + 19 类分类法 + `RerunWorkflow` + `Scrubber` |
| [SWE-Explore digest](../../00_src/papers/2606.07297-swe-explore/digest.md) | paper + public bench | 精读 | metrics；06-L26 / E-42 | [card](../../00_src/papers/2606.07297-swe-explore/card.md)；848 issues / 203 仓 / 10 语言；`CtxEff r=+0.950`、文件命中 vs 行召回断层 |
| [MartinFowler Harness ROI 卡](../../00_src/engineering/martinfowler-are-harnesses-worth-the-cost-2026/martinfowler-are-harnesses-worth-the-cost-2026.card.md) | engineering (`admitted (probation)`) | 精读 | feasibility；06-L27 / E-42 | MartinFowler.com / Naresh Jain（2026-10-13，含全文快照）；10 Docker runs/arm × 178 验收项，前沿模型 10.5× token 零增量 vs 低价模型 3/10→10/10 |
| [Stripe Evals 卡](../../00_src/engineering/stripe-integration-evals-2026/stripe-integration-evals-2026.card.md) | engineering (`admitted (probation)`) | 精读 | metrics / feasibility；06-L28 / E-42 | Stripe Engineering（2026-11-19，含全文快照 + `stripe/forge`）；69 场景 × 14 模型×Harness（3,864 runs）：均值 78.1% vs 严格全过 29.4%、MCP 插件全线提分但跨模型调用分化 +80% vs -26% |
| [Harness Design for Coding Agents digest](../../00_src/papers/2609.20804-harness-design-coding-agents/digest.md) | preprint (admitted) | 精读 | feasibility / metrics；06-L29 / E-42 | [card](../../00_src/papers/2609.20804-harness-design-coding-agents/card.md)；UMass/Emory/UNCC/Zoom 4 机构 176 组受控消融（SWE-Bench 500 题 + Terminal-Bench 89 题 × 4 模型）：防爆窗增益衰减、可逆召回 56.3% 零调用、规划强弱翻转、bash-only 能力×任务交叉 |
| [A2A Boundary Failures digest](../../00_src/papers/2610.19342-a2a-boundary-failures/digest.md) | preprint (`probation`) | 精读 | 06/failure-attribution & `00-harness/orchestration` | [card](../../00_src/papers/2610.19342-a2a-boundary-failures/card.md)（provenance）；Salesforce+UNC+UBC+SUTD+NTU（2,500+ A2A 轨迹 / 20 类失败模式 + HF 开源日志）；总分盲于跨边界失败 |
| [Harness the Memory (SubMem) digest](../../00_src/papers/2608.15008-harness-the-memory/digest.md) | paper (NeurIPS 2026 E&D, `admitted`) | 精读 | 06/metrics（效率/辅模型成本归因，主归 04） | [card](../../00_src/papers/2608.15008-harness-the-memory/card.md)（provenance）；盘点 52 系统仅 21% 报效率、0/52 达 ≥3B×≥3E；建立 26 项度量套件 |
| [Coding Agent Harness Anatomy digest](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md) | preprint (`admitted`) | 精读 | 06/feasibility 生态参照（主归 03） | [card](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/card.md)（provenance）；11 系统源码规模差 3 数量级但循环复杂度不预测基准分 |
| [OntologyBench digest](../../00_src/papers/2612.10226-ontologybench/digest.md) | preprint (`probation`) | 精读 | 06/metrics 噪声与闭环度量（主归 05） | [card](../../00_src/papers/2612.10226-ontologybench/card.md)（provenance）；11 项客观指标 + T3 held-out `±4.4pp` 重跑噪声带基线 |
