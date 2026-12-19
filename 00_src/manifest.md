---
updated: 2026-12-19
---

# 00_src 全局来源台账（6 条 Lane 统一索引）

> **单一全局目录视图（[ADR 0018](../meta/adr/0018-src-epistemic-lanes.md)）**：本仓 `00_src/` 按**认知分工与证据天花板**分为 6 条 lane，替代原按格式归堆的 `web` lane。论文细账见 [papers/manifest.md](./papers/manifest.md)（32 篇），开源细账见 [open-source/README.md](./open-source/README.md)（17 项目）；下表统一登记全仓 **6 条 lane / 72 份在库材料**（其中 71 份 `admitted`/`probation` + 1 份 HN 社区讨论 `signal`）。

## 1. 六条 Lane 总览

| Lane | 数量 | 准入构成 | 证据天花板 | 入口 |
|---|---|---|---|---|
| `papers/` | 32 | 21 `admitted` + 11 `probation` | CHARTER §4 五门学术论文（PDF+card+digest） | [papers/manifest.md](./papers/manifest.md) |
| `open-source/` | 17 | 16 `admitted` + 1 `probation` | 源码 pin commit 审计（`已核（代码）`） | [open-source/README.md](./open-source/README.md) |
| `standards/` | 12 | 12 `admitted`（11 `normative` + 1 `informative`） | **N 层**：只定词/合格性/边界，不证效果 | [standards/README.md](./standards/README.md) |
| `production/` | 6 | 3 `admitted` + 2 `probation` + 1 `signal` | 企业生产案例（规模+失败披露，单公司限定） | [production/README.md](./production/README.md) |
| `engineering/` | 3 | 3 `admitted (probation)`（2026-12-17 G3 重裁） | CHARTER §4.4.4 一线实战工程实证（四红牌防软文） | [engineering/README.md](./engineering/README.md) |
| `conferences/` | 2 | 2 `probation` | 非 arXiv 顶会论文材料卡（ACL/EMNLP） | [conferences/README.md](./conferences/README.md) |

## 2. 四条材料卡 Lane 逐项台账（23 张 `.card.md`）

> 2026-12-17 G3 重裁：engineering 3 张卡由 `admitted` 降为 `admitted (probation)`（2027-05-28 到期）；2026-12-19 增补 `apache-ossie`（`standards/`, `standing: informative`）。材料卡构成：15 `admitted` + 7 `admitted (probation)` + 1 `signal`。
>
> `first_admitted` 取自历史 manifest/审计/轮次记录，而非首次 git 提交日期；`gate_checked` 只是最后一次过门日。D-09 为三张工程卡记录一次性例外，见 [decisions](../meta/records/decisions.md) D-08/D-09。

| Lane | 来源 | 日期 | `source_type` | 准入 | 落点 | 卡 |
|---|---|---|---|---|---|---|
| `engineering` | MartinFowler / Naresh Jain · Are Harnesses Worth the Cost? | 2026-10-13 | `engineering` | `admitted (probation)` | `06-L27 / E-42` | [card](./engineering/martinfowler-are-harnesses-worth-the-cost-2026/martinfowler-are-harnesses-worth-the-cost-2026.card.md) |
| `engineering` | Anthropic Engineering / Lance Martin · Components of Agent Memory | 2026-11-06 | `engineering` | `admitted (probation)` | `04-L13 / E-43` | [card](./engineering/anthropic-components-of-agent-memory-2026/anthropic-components-of-agent-memory-2026.card.md) |
| `engineering` | Stripe Engineering · Stripe Evals (`stripe/forge`) | 2026-11-19 | `engineering` | `admitted (probation)` | `06-L28 / E-42` | [card](./engineering/stripe-integration-evals-2026/stripe-integration-evals-2026.card.md) |
| `production` | 中泰证券 QCon 2026 | 2026-09-02 | `talk` | `admitted` | `E-28/E-29/E-30` | [card](./production/qcon-2026-zhongtai-ontology/qcon-2026-zhongtai-ontology.card.md) |
| `production` | 中泰证券 CCSA TC601 案例 | 2026-10-15 | `engineering` | `admitted` | `E-28/E-30/E-32` | [card](./production/modb-2026-zhongtai-ontology/modb-2026-zhongtai-ontology.card.md) |
| `production` | Snowflake Internal Context Layer | 2026-08-17 | `engineering` | `admitted (probation)` | `E-28/E-29/E-30` | [card](./production/snowflake-context-layer-2026/snowflake-context-layer-2026.card.md) |
| `production` | Sigma 2,883-Model Semantic Layer | 2026-10-27 | `engineering` | `admitted (probation)` | `E-28/E-29/E-30` | [card](./production/sigma-semantic-layer-2026/sigma-semantic-layer-2026.card.md) |
| `production` | Netflix Ontology-Driven Observability | 2026-10-16 | `engineering` | `admitted` | `E-28/E-29` | [card](./production/netflix-ontology-observability-2026/netflix-ontology-observability-2026.card.md) |
| `production` | HN · Netflix Observability 讨论 | 2026-10-19 | `engineering` | `signal` | `10` 社区线索（不升 E） | [card](./production/hn-netflix-ontology-observability/hn-netflix-ontology-observability.card.md) |
| `conferences` | HRKG-HD (ACL 2026 Findings) | 2026-07 | `paper` | `admitted (probation)` | `02-L17 / E-38` | [card](./conferences/acl-2026-hrkg-hd/acl-2026-hrkg-hd.card.md) |
| `conferences` | IndusSpec-KG (EMNLP 2026 Main) | 2026-10-24 | `paper` | `admitted (probation)` | `05-L13 / E-36` | [card](./conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md) |
| `standards` | W3C SHACL | 2017-07-20（在役） | `standard` | `admitted` | `E-20/E-25/E-38` | [card](./standards/w3c-shacl/w3c-shacl.card.md) |
| `standards` | W3C SHACL-AF | 2017-06-08（在役） | `standard` | `admitted` | `E-20/E-23` | [card](./standards/w3c-shacl-af/w3c-shacl-af.card.md) |
| `standards` | W3C OWL 2 Profiles | 2012-12-11（在役） | `standard` | `admitted` | `E-23` alias 规则 | [card](./standards/w3c-owl2-profiles/w3c-owl2-profiles.card.md) |
| `standards` | W3C ODRL 2.2 | 2018-02-15（在役） | `standard` | `admitted` | `E-24` | [card](./standards/w3c-odrl-2.2/w3c-odrl-2.2.card.md) |
| `standards` | OASIS XACML 3.0 | 2013-01-22（在役） | `standard` | `admitted` | `E-24` | [card](./standards/oasis-xacml-3.0/oasis-xacml-3.0.card.md) |
| `standards` | ISO/IEC 21838-1 | 2021（在役） | `standard` | `admitted` | `10_topics/trunk.md` | [card](./standards/iso-iec-21838/iso-iec-21838.card.md) |
| `standards` | OMG Commons Ontology Library | 2023/2025（在役） | `standard` | `admitted` | `10_topics/trunk.md` | [card](./standards/omg-commons/omg-commons.card.md) |
| `standards` | ODCS v3.1 | 2026（在役） | `standard` | `admitted` | `E-25` | [card](./standards/odcs-v3.1/odcs-v3.1.card.md) |
| `standards` | GB/T 43697-2024 | 2024-03-15（在役） | `standard` | `admitted` | `E-22/E-24` | [card](./standards/gbt-43697/gbt-43697.card.md) |
| `standards` | GB/T 35273-2020 | 2020-03-06（在役） | `standard` | `admitted` | `E-24` | [card](./standards/gbt-35273/gbt-35273.card.md) |
| `standards` | Google OKF v0.1 / v0.2 | 2026-06 / 07 | `blog` | `admitted` | `E-32` | [card](./standards/google-okf/google-okf.card.md) |
| `standards` | Apache Ossie (incubating) v0.3.0.dev0 | 2026-06-22（孵化） | `standard` | `admitted` | `trunk` / `05` / `03`（`informative`） | [card](./standards/apache-ossie/apache-ossie.card.md) |

## 3. 已淘汰黑名单

全部被移出/禁引源见 [meta/rules/excluded-sources.md](../meta/rules/excluded-sources.md) 及两轮审计报告（[2026-11-11](../meta/records/audits/2026-11-11-source-purge.md) · [2026-11-28](../meta/records/audits/2026-11-28-source-quality-audit.md)）。
