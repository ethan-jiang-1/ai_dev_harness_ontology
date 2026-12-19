---
status: draft
updated: 2026-12-19
---

# 04 状态派 · 证据源

> **三层读法**：N（规范性）见 [规范主干](../trunk.md)；本表是 I（资料性）/ S（线索）。定义性表述只引 N；效应只引 I；S 只进 `frontier.md`。


| 来源（digest） | 类型 | 阅读 | 支撑 | 备注 |
|---|---|---|---|---|
| [FIRME digest](../../00_src/papers/2610.40482-firme/digest.md) | preprint | 精读 | 04-L2, 04-L3, 04-L5, 04-L6, 04-L7 | [card](../../00_src/papers/2610.40482-firme/card.md)（provenance）；alias memory；false merge；三层评估 |
| [EvoMemState digest](../../00_src/papers/2611.03743-evomemstate/digest.md) | preprint | 精读 | 04-L1, 04-L2；determinism（stop 门借用） | [card](../../00_src/papers/2611.03743-evomemstate/card.md)（provenance）；两状态；概念图/层级修订 |
| [Commit Boundary digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407) | preprint | 精读 | identity/F4（写侧授权；未列为 04-Lx） | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407)（provenance）；概念架构、无实现；false-defer 未测 |
| [SLB digest](../../00_src/papers/2611.02395-solver-like-behavior/digest.md) | preprint | 精读 | determinism（SLB 量/继承/形式语言；E-07/E-09） | [card](../../00_src/papers/2611.02395-solver-like-behavior/card.md)（provenance）；单次生成、无跨运行重放 |
| [Before Blaming digest（已移出）](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-35267) | preprint | 精读 | —（原 E-06 已撤回） | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-35267)（tombstone）；position paper、单案例，仅作历史对照 |
| [Same Context digest](../../00_src/papers/2610.20959-same-context-data-agents/digest.md) | preprint (probation) | 精读 | 04-L8 / 03-L17 / E-36 | [card](../../00_src/papers/2610.20959-same-context-data-agents/card.md)；5 基准 1,514 题 CET 全消融；S+C 压缩豁免防死循环 |
| [cognee digest](../../00_src/open-source/topoteretes-cognee/digest.md) | open-source | 已读代码（未跑） | 04-L9 / E-20 / E-36 | [card](../../00_src/open-source/topoteretes-cognee/card.md)；33k+ stars 记忆引擎；`strict` 仅核类/实例词表，不验公理也不拦向量 chunk |
| [Controlled Variation Space（已移出）](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-06255) | preprint（已移出） | 精读 | 原 04-L10（已撤回） | [tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-06255)；2026-11-28 审计因 0 实验纯概念文移出 `00_src/` |
| [altk-evolve digest](../../00_src/open-source/agenttoolkit-altk-evolve/digest.md) | open-source (probation) | 已读代码（未跑） | 04-L11, E-39, E-41 | [card](../../00_src/open-source/agenttoolkit-altk-evolve/card.md)；`reconcile_decisions` + `PreparedWrites` SHA-256 收据 + 全局钩子风险；`pytest` 未测 |
| [oxigraph digest](../../00_src/open-source/oxigraph-oxigraph/digest.md) | open-source | 已读代码（未跑） | 04-L12, E-41 | [card](../../00_src/open-source/oxigraph-oxigraph/card.md)；`admitted`；`Store::snapshot()` 消除多跳查询并发脏读漂移 + `start_transaction()/commit()` |
| [Anthropic Agent Memory 卡](../../00_src/engineering/anthropic-components-of-agent-memory-2026/anthropic-components-of-agent-memory-2026.card.md) | engineering (`admitted (probation)`) | 精读 | 04-L13, E-43 | Anthropic Engineering（2026-11-06，含全文快照）；Pokémon Red 413 vs 9 文件、Claude Code 200 行/25KB 硬限、Dreaming 核对原始 transcript、Stainless Wiki+Search 61%、多写者分片 57/57 |
| [Harness the Memory (SubMem) digest](../../00_src/papers/2608.15008-harness-the-memory/digest.md) | paper (NeurIPS 2026 E&D, `admitted`) | 精读 | 04/memory 横评基座（P2 / E-43 参照） | [card](../../00_src/papers/2608.15008-harness-the-memory/card.md)（provenance）；UIC/UW/McGill/MBZUAI/UCLA + `Jasonya/SubMem`；11 底座 × 26 指标统一 harness，双层图 QA/代码领跑但慢 `11–26×`，蒸馏策略 `M7` 在 ALFWorld 压过扁平与图结构 |
| [Coding Agent Harness Anatomy digest](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md) | preprint (`admitted`) | 精读 | 04/memory 生态参照（主归 03） | [card](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/card.md)（provenance）；Observation 5（持续记忆取代压缩成上下文前沿）、`lineage compaction` 与 `Active-Memory` 子代理 |
