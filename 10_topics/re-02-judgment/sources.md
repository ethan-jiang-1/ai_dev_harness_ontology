---
status: draft
updated: 2026-12-19
---

# 02 判定派 · 证据源

> **三层读法**：N（规范性）见 [规范主干](../trunk.md)；本表是 I（资料性）/ S（线索）。定义性表述只引 N；效应只引 I；S 只进 `frontier.md`。


| 来源（digest） | 类型 | 阅读 | 支撑 | 备注 |
|---|---|---|---|---|
| [What Does an Ontology Catch digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809) | preprint | 精读 | 02-L1 / 02-L5 / 02-L6 / 02-L7 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809)（provenance）；三源 FP/FN；空结果基线（已撤回） |
| [OA-RAG digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36335) | preprint | 精读 | 02-L2 / 02-L8 / 02-L9 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36335)（provenance）；接地等级自评；检索瓶颈（已撤回） |
| [MIOE digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-38326) | preprint | 精读 | 02-L4 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-38326)（provenance）；主归 06，与 06 共享 |
| [open-ontologies digest（已移出）](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-oss-open-ontologies) | open-source（已移出） | 已读代码 | 原 checker F7/F8（历史对照） | [tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-oss-open-ontologies)；2026-11-28 审计移出；确定性 SHACL 双引擎现锚定 `pySHACL` + `TopQuadrant/shacl` |
| [Great Expectations digest](../../00_src/open-source/fivetran-great-expectations/digest.md) | open-source | 已读代码（一个 core expectation；未跑） | output-validation；02-L10 | [card](../../00_src/open-source/fivetran-great-expectations/card.md)（provenance）；无本体；`success` 布尔、无三态；只作输出校验 adjunct |
| [Can We Trust LLM Judges digest](../../00_src/papers/2609.12002-trust-llm-judges/digest.md) | preprint | 精读 | 02-L11, 02-L12 | [card](../../00_src/papers/2609.12002-trust-llm-judges/card.md)（provenance）；Microsoft+MIT（probation）；绝对评分能力依赖性宽松（r>=0.83）、分歧度多 judge 校准 |
| [pySHACL digest](../../00_src/open-source/rdflib-pyshacl/digest.md) | open-source | 已读代码（未跑测试） | 02-L13, E-20, E-25, E-27, E-38 | [card](../../00_src/open-source/rdflib-pyshacl/card.md)（provenance）；RDFLib W3C SHACL 参考执行器；两态 `conforms` 漏杀 `targeted=0`/伪词表 |
| [VeriGraph digest](../../00_src/papers/2606.16603-verigraph/digest.md) | preprint | 精读 | 02-L14, E-37 | [card](../../00_src/papers/2606.16603-verigraph/card.md)（provenance）；`admitted`（RUC+`RUC-NLPIR/VeriGraph`+独立引用）；运行时 `compute/bind/infer` 异构 DAG，4 基准 73.68 / GR 87.61% |
| [GraphRail digest](../../00_src/papers/2611.06662-graphrail/digest.md) | preprint (probation) | 精读 | 02-L15, E-37 | [card](../../00_src/papers/2611.06662-graphrail/card.md)（provenance）；SNU+Korea Univ.；0.5B/4B 抽三图+六态确定性规则表，揭 EM 正解轨迹含 19.6–55.1% 中间错 |
| [TopQuadrant/shacl digest](../../00_src/open-source/topquadrant-shacl/digest.md) | open-source | 已读代码（未跑） | 02-L16, E-20, E-38 | [card](../../00_src/open-source/topquadrant-shacl/card.md)（provenance）；`admitted` Jena SHACL 参考引擎（248★）；`focusNodes.isEmpty()` 同构假 pass + `DASH.FailureResult` 静默放行陷阱 |
| [HRKG-HD (ACL 2026 Findings)](../../00_src/conferences/acl-2026-hrkg-hd/acl-2026-hrkg-hd.card.md) | paper (probation) | 精读 | 02-L17, E-38 | 自包含卡（`00_src/conferences/acl-2026-hrkg-hd/`）；NUDT ACL Findings；LHD 长依赖 644 tokens/LDS 29.39；HRKG+RGAT+RV 篇级 F1 66.1（长依赖 77.5），多轮高延迟 |
| [A2A Boundary Failures digest](../../00_src/papers/2610.19342-a2a-boundary-failures/digest.md) | preprint (`probation`) | 精读 | 02/evidence 边界尺子 | [card](../../00_src/papers/2610.19342-a2a-boundary-failures/card.md)（provenance）；无代理主动核验对端陈述（`V1`），强制要求跨方证据血缘（主归 06） |
