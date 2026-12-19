---
status: draft
updated: 2026-12-19
---

# 05 生产派 · 证据源

> **三层读法**：N（规范性）见 [规范主干](../trunk.md)；本表是 I（资料性）/ S（线索）。定义性表述只引 N；效应只引 I；S 只进 `frontier.md`。


| 来源（digest） | 类型 | 阅读 | 支撑 | 备注 |
|---|---|---|---|---|
| [CASTON digest](../../00_src/papers/2610.21466-caston-refinement/digest.md) | preprint | 精读 | 05-L2 / 05-L5 / 05-L9 | [card](../../00_src/papers/2610.21466-caston-refinement/card.md)（provenance）；精化；high 6/6、pretrained 4/7、GPT-4o mini 5/16；medium 0/2、1/4、1/5 |
| [SFE-O digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37123) | preprint | 摘要级 | 05-L4 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37123)（provenance）；表示≠执行；三处数据矛盾（第三处 `possible`）（已撤回） |
| [OntoDoc digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-01276) | preprint | 精读 | 05-L6 / 05-L7 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-01276)（provenance）；假设层；completeness 3.43→3.84；无下游（已撤回） |
| [Peeling digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41785) | preprint | 摘要级 | 05-L3 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41785)（provenance）；表征挖掘；只在 MRL 嵌入、未测下游 |
| [Evontree digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2510-26683) | preprint | 摘要级 | 05-L3 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2510-26683)（provenance）；规则引导自演化；gap 1,396；增益仅报告值（`存疑`） |
| [ReX-GG digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41901) | preprint | 摘要级 | 05-L3 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41901)（provenance）；关系抽取；本体只当标签表（4 种关系） |
| [FIRME digest](../../00_src/papers/2610.40482-firme/digest.md) | preprint | 精读 | 05-L1 / lifecycle 工程发现 1–3 | [card](../../00_src/papers/2610.40482-firme/card.md)（provenance）；对齐/演化；观察级 source_indicator；`CMR=MMR×precision` |
| [OntoAct digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-21983) | preprint | 精读 | 05-L1 / lifecycle 工程发现 4 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-21983)（provenance）；只借写入准入；推理期机制归 01 |
| [What Does an Ontology Catch digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809) | preprint | 精读 | 05-L1 / 05-L8 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809)（provenance）；三源 catch/FA/precision；主归 02，与 05 共享 |
| [semantica digest](../../00_src/open-source/semantica-agi-semantica/digest.md) | open-source | 未读（已跑最小示例） | generation F7 | [card](../../00_src/open-source/semantica-agi-semantica/card.md)（provenance）；ontology → SHACL → pyshacl 跑通；派生 shapes 质量未测 |
| [open-ontologies digest（已移出）](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-oss-open-ontologies) | open-source（已移出） | 已读代码 | 原 lifecycle 判断 4（历史对照） | [tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-oss-open-ontologies)；2026-11-28 审计移出；离线 SHACL 校验由 `pySHACL` + `TopQuadrant/shacl` 承接 |
| [NL2SHACL-Bench digest](../../00_src/papers/2608.07530-nl2shacl-bench/digest.md) | conference (probation) | 精读 | 05-L11 / 05-L12 | [card](../../00_src/papers/2608.07530-nl2shacl-bench/card.md)；ISWC 2026；240 条 6 域 SHACL 生成与三层校验/ASER/LER 基准 |
| [IndusSpec-KG 材料卡](../../00_src/conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md) | conference (probation) | 精读 | 05-L13 | EMNLP 2026 Main；3 工业规范 1,548 题；作用域路径 + `case/logic_group` 规则图 |
| [pySHACL digest](../../00_src/open-source/rdflib-pyshacl/digest.md) | open-source | 已读代码（未跑） | 05-L12 / 02-L13 / E-20 | [card](../../00_src/open-source/rdflib-pyshacl/card.md)；W3C SHACL 执行/元验证底座（主归 02，供 05 消费验证） |
| [OntologyBench digest](../../00_src/papers/2612.10226-ontologybench/digest.md) | preprint (`probation`) | 精读 | 05/generation & refinement（P1b/P3b 补强） | [card](../../00_src/papers/2612.10226-ontologybench/card.md)（provenance）；HKUST+HKBU（109 企业单元 Apache Ossie 三层）；通用编码代理 > 专用工具（`0.588` vs `0.258`），T3 修复 held-out `0/9` 显著泛化 |
| [Apache Ossie (incubating) 材料卡](../../00_src/standards/apache-ossie/apache-ossie.card.md) | standard (`admitted`, `informative`) | 精读 | 05/representation 格式规范参照 | ASF Incubator 2026-06-22，`0.3.0.dev0 DRAFT` 四层（含 771 行 `ontology.md`）；只定结构/边界，不证效应 |

> 阅读列按各 `card.md` 的 `reading` 填：CASTON/OntoDoc/FIRME/OntoAct/Ontology Catch 为原文精读，SFE-O/Peeling/Evontree/ReX-GG 为摘要级（`provenance: 原文摘要`）；digest 的 E3 吸收深度不改变这个口径。`05-L1` 是政策判断（来源字段要进判定），`05-L8` 记录「偏向标签」的缺口；FIRME/OntoAct 只支撑 lifecycle 的来源落账与准入，不把它们的推理期机制搬进本派。
