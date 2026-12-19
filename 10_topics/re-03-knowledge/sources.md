---
status: draft
updated: 2026-12-19
---

# 03 知识派 · 证据源

> **三层读法**：N（规范性）见 [规范主干](../trunk.md)；本表是 I（资料性）/ S（线索）。定义性表述只引 N；效应只引 I；S 只进 `frontier.md`。


| 来源（digest） | 类型 | 阅读 | 支撑 | 备注 |
|---|---|---|---|---|
| [Narrow & Deep digest](../../00_src/papers/2610.11768-narrow-and-deep/digest.md) | preprint | 精读 | 03-L1 / 03-L7 / 03-L8 | [card](../../00_src/papers/2610.11768-narrow-and-deep/card.md)（provenance）；投影 pooled 分最高但非普适排序；9B 带投影 > 750B 不带（区间约 0.3 宽）；日志检索 4/80、H3 未支持 |
| [Context as Infrastructure digest](../../00_src/papers/2610.41172-context-as-infrastructure/digest.md) | preprint | 精读 | 03-L2 / 03-L5 / 03-L6 / 03-L10 | [card](../../00_src/papers/2610.41172-context-as-infrastructure/card.md)（provenance）；claim–leaf 省 token 条件性；PageIndex 在 FRAMES 规模为负；成本模型与 miss 敏感度 |
| [Grid Agents digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-03534) | preprint | 精读 | 03-L9 / 03-L11 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-03534)（provenance）；法规证据 + solver + 人；对最强 baseline 仅 +0.5pp；citation/strict-pass/签核契约（已撤回） |
| [ontop digest](../../00_src/open-source/ontop-ontop/digest.md) | open-source | 已读代码 | 03 frontier（供给型；无 L/F） | [card](../../00_src/open-source/ontop-ontop/card.md)（provenance）；本体+映射查询时编译成 SQL；最小示例跑通；不改 claims |
| [GGC digest](../../00_src/papers/2607.28082-ggc/digest.md) | preprint | 精读 | 03-L13 | [card](../../00_src/papers/2607.28082-ggc/card.md)（provenance）；答案集匹配 90.23→98.33；全量纠错 92.34；45% 相对全量纠错的墙钟；单 KG/单骨干 |
| [NLKGQ digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2609-14652) | preprint | 精读 | 03-L14 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2609-14652)（provenance）；完整 OWL 进上下文；3.1 上 89.9 Match/81.3 Exact；单 snapshot；Match 允许 superset（已撤回） |
| [KGVoyager digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2609-01780) | preprint | 精读 | 03-L15 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2609-01780)（provenance）；4 小 benchmark F1 +3.7pp（不是 4×）；成本 −38.3%；class index ~68% endpoint；rdf:type 限制（已撤回） |
| [Qlever digest](../../00_src/open-source/ad-freiburg-qlever/digest.md) | open-source | 已读代码 | 03 frontier（执行层 adjunct） | [card](../../00_src/open-source/ad-freiburg-qlever/card.md)（provenance）；SPARQL 1.1 引擎；不做 OWL/SHACL；NLKGQ/QRAKEN 使用；未在本仓跑 |
| [Same Context digest](../../00_src/papers/2610.20959-same-context-data-agents/digest.md) | preprint | 精读 | 03-L17, E-36（跨 04-L8） | [card](../../00_src/papers/2610.20959-same-context-data-agents/card.md)（provenance）；USC+Oracle+UPenn（probation）；语义层对强调查者停查降准 `68%→31%`、费 `1.86×` |
| [sparql-llm digest](../../00_src/open-source/sib-swiss-sparql-llm/digest.md) | open-source | 已读代码（未跑） | 03-L18, E-21 | [card](../../00_src/open-source/sib-swiss-sparql-llm/card.md)（provenance）；`expasy.org/chat` 生产 + TEXT2SPARQL #1；VoID 编译校验 (`read-path`) |
| [oxigraph digest](../../00_src/open-source/oxigraph-oxigraph/digest.md) | open-source | 已读代码（未跑） | querying 底座对照 / E-41 | [card](../../00_src/open-source/oxigraph-oxigraph/card.md)（provenance）；`admitted`（2,043★ Rust RDF）；`Store::snapshot()` 无锁读隔离 + ACID 事务，不做 OWL/SHACL |
| [AGENTS.md Smells digest](../../00_src/papers/2606.15828-agents-md-smells/digest.md) | conference (IEEE SCAM 2026) | 精读 | 03-L19, E-42 | [card](../../00_src/papers/2606.15828-agents-md-smells/card.md)（provenance）；`admitted`（UFMG+IFMG + Zenodo）；100 OSS 仓 91% 含配置异味、62% `Lint Leakage` |
| [SWE-Explore digest](../../00_src/papers/2606.07297-swe-explore/digest.md) | paper + public bench | 精读 | 03-L20, 06-L26, E-42 | [card](../../00_src/papers/2606.07297-swe-explore/card.md)（provenance）；`admitted`（SJTU+CUHK+UIUC）；848 issues / 203 仓 / 10 语言；文件命中 64–68% vs 行召回 14–19%，`CtxEff r=+0.950` |
| [Text2SQL Logical Design digest](../../00_src/papers/2606.03145-text2sql-friendly-logical-design/digest.md) | preprint (probation) | 精读 | 03-L21, E-12 | [card](../../00_src/papers/2606.03145-text2sql-friendly-logical-design/card.md)（provenance）；SFU+清华 DB 组；BIRD/Spider-Union `+A+P+R` 最高 +4.2pp，双源化 E-12 |
| [Coding Agent Harness Anatomy digest](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md) | preprint (`admitted`) | 精读 | 03/querying 生态参照（P1c/P2/RQ5） | [card](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/card.md)（provenance）；11 套生产编码运行时源码解剖（OpenAlex 37 cites）：0/11 通用框架、0/11 向量代码检索、`SKILL.md` 9/11 > MCP 8/11；`Claude Code` 为 2026-03 流传快照 |
| [OntologyBench digest](../../00_src/papers/2612.10226-ontologybench/digest.md) | preprint (`probation`) | 精读 | 03/projection 下游效用对照（主归 05） | [card](../../00_src/papers/2612.10226-ontologybench/card.md)（provenance）；HKUST+HKBU；gold 三层 Ossie 本体稳提 `+8.2..+13.2pp`（sig.），未接地自动本体 `0/5` 显著且负迁移 `-2.4pp` |
| [Apache Ossie (incubating) 材料卡](../../00_src/standards/apache-ossie/apache-ossie.card.md) | standard (`admitted`, `informative`) | 精读 | 03 宽表查询与 `ai_context` 规范参照（主归 `trunk`/05） | `0.3.0.dev0 DRAFT`，只作定义/分层边界锚，不证效应 |
