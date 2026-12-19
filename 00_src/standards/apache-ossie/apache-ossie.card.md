---
status: draft
source_type: standard
standing: informative
reading: 精读
provenance: 原文正文
updated: 2026-12-19
admission: admitted
gate: standard-in-force
gate_checked: 2026-12-19
liveness: "Apache Incubator 2026-06-22 立项；2026-06-23..29 完成 DNS/邮件列表/Git/Issue 基础设施；2026-07..09 社区邮件列表收束四层架构（PR #246/#354）；仓库 HEAD b9777239dcd47f1024b2b1efa386e59d5edfb3d3（2026-12 抓取）"
impact_evidence: "I1: Apache Software Foundation Incubator 立项（incubator.apache.org/projects/ossie.html，2026-06-22，14 位 Committers + 4 位导师含 JB Onofré / Holden Karau / Zili Chen / Russell Spitzer）；I2: 前身为 Open Semantic Interchange（OSI），由 Snowflake / dbt Labs / Salesforce / BlackRock / RelationalAI 等多方发起并获 Databricks / Google 等参与；I5: Apache-2.0 公开规范仓 apache/ossie（含四层规范、core-spec v0.3.0.dev0、771 行 ontology/ontology.md 与 compliance suite 讨论），且已被独立学术基准 OntologyBench（arXiv:2612.10226）采用为三层 gold ontology 交换格式"
provenance_type: foundation
source: https://github.com/apache/ossie
author: Apache Ossie (incubating) PPMC / Justin Talbot, Will Pugh, Chris Eubank 等
published: 2026-06-22（入 Apache Incubator；前身 OSI 始于 2025-09）
home: 10_topics/re-05-produce
subtopic: representation
also_supports: [re-03-knowledge/projection]
updates:
  - 10_topics/trunk.md
  - 10_topics/re-05-produce/sources.md
  - 10_topics/re-03-knowledge/sources.md
---

# Apache Ossie (incubating) · 语义模型与本体交换规范（v0.3.0.dev0 Draft）

> **定位与证据天花板（N 层 / `standing: informative`）**：本卡覆盖 Apache Ossie（前身 Open Semantic Interchange / OSI）公开仓库 `apache/ossie`（pin commit `b9777239dcd47f1024b2b1efa386e59d5edfb3d3`）与 Apache Incubator 项目状态页（`incubator.apache.org/projects/ossie.html`）。规范仍为 `0.3.0.dev0` **DRAFT（未发布正式版，schema 可变）**，因此 `standing` 诚实标为 `informative`（资料性参考，不充当已定稿的行业强制标准）；按规范层天花板，**本卡只定义「分层与格式边界是什么」，绝不证明部署效果或 ROI**。
> 本地原文快照：[spec_layers.md](./spec_layers.md)、[core-spec.md](./core-spec.md)、[ontology.md](./ontology.md)（快照内指向未落盘文件的相对链接已改写为 pinned GitHub blob URL，正文未改）。

## 它主张什么

1. **四层可独立采纳的语义交换规范**：将企业语义层拆成 ① **Layer 1 Model Definition**（JSON/YAML 模型格式 + 可移植 SQL 表达式子集 `OSSIE_SQL_2026`）、② **Layer 2 Relational Query Interface**（基于 *Measures in SQL* 的 `AGG()` 指标求值，消除 fan-out / chasm-trap 重复计数）、③ **Layer 3 Wide Table Query Interface**（面向 AI agent 与 BI 工具的声明式宽表查询，语义归约到 Layer 2）、④ **Layer 4 Ontology**（`ontology/ontology.md` 771 行，覆盖 SQL 不易表达的 `EntityType`、`ValueType` 与 ontology mappings）。
2. **显式把 AI 上下文列为核心字段（§11 `AI Context Structure`）**：核心规范内建 `ai_context`（字符串或 `{instructions, synonyms, examples}` 结构化对象），用于让下游 AI agent 与 BI 共享同一套业务口径而非各写一套 prompt。
3. **非可移植方言与扩展显式隔离**：`0.3.0.dev0` 将旧键 `custom_extensions` / `dialects` 重命名为 `nonportable_extensions` / `nonportable_dialects`（破坏性变更，旧名拒绝）；任何厂商私有 SQL 方言均标为 opaque，消费方**可忽略**，避免把私有语法混进可移植层。

## 场景与 scope

- **立项背景**：前身 OSI 于 2025-09 启动；2026-06-22 进入 Apache Incubator 并更名 `Apache Ossie`（避开 Open Source Initiative 重名）。
- **四层职责边界（读自 `spec_layers.md`）**：
  - Layer 1 定义「模型是什么」（datasets / relationships / fields / metrics / `DataType` 10 种逻辑类型），不规定查询语言；
  - Layer 2 / 3 组合：Layer 3 宽表查询语义由等价的 Layer 2 SQL measures 查询定义，但不强制实现文本翻译；
  - Layer 4 独立工作流（`#ossie-ontology-wg`），区分 `EntityType`（须通过外部信息引用的现实对象）与 `ValueType`（带额外语义的数据类型，如 9 位数字 SSN），并提供与物理层对接的 mappings。
- **不覆盖范围**：不定义运行时授权/访问控制执行引擎，不定义 LLM agent 的动作闸门或跨轮记忆，也不保证生产准确率增益。

## 证据强度

- **一手还是转述**：一手。直读 `apache/ossie` `main` 仓库 `README.md`、`core-spec/spec_layers.md`（180 行）、`core-spec/spec.md`、`ontology/ontology.md`（771 行）及 `incubator.apache.org/projects/ossie.html`。
- **有数据吗**：有规范结构与版本演进事实（4 层、`DataType` 10 枚举、`0.3.0.dev0` 破坏性变更、14 名 Committers、4 名导师、2026-06-22..29 基础设施日期），**无**效果或生产 ROI 数据。
- **数据规模与场景**：基金会孵化期开放规范，截至 2026-12-19 仍处 DRAFT；独立外部实证见 [OntologyBench (2612.10226)](../../papers/2612.10226-ontologybench/digest.md)（109 个企业数据单元采用三层 Apache Ossie 格式）。
- **可复现吗**：仓库公开且 Apache-2.0 许可；HEAD commit `b9777239dcd47f1024b2b1efa386e59d5edfb3d3` 可复核。

## 与已有判断的关系

| 结论编号 | 关系 | 说明 |
|---|---|---|
| `10_topics/trunk.md` §4 | 补缺口 | 原记录「语义层——没有标准定义」；现已出现 Apache 孵化级多厂商规范草案（但仍为 `0.3.0.dev0 DRAFT` / `informative`，尚未构成定稿强制标准） |
| `E-12` / `E-32` | 边界参照 | 与 Google OKF（纯 Markdown + `type` 单必填的轻知识格式）形成对照：Ossie 覆盖强结构指标/SQL 表达式/实体-值类型映射四层 |
| `2612.10226`（OntologyBench） | 实证衔接 | `OntologyBench` 把 Ossie 三层（S/O/M）作为 109 个 gold ontology 载体，实测表明**格式合格不等于可用**：LLM 自动构造的 Ossie 仍缺物理层 S/M 接地 |

## 待核项

- [ ] `0.3.0` 正式 release 发布日期及 schema 冻结情况（当前 `0.3.0.dev0` 原文明确警告 `do not depend on this version in production`）。
- [ ] `core-spec/relational_semantics.md`、`wide_table_semantics.md` 与 `ontology/ontology.md` 第 2–3 节（`Ontologies` / `Ontology mappings`）的逐条字段核对。
- [ ] 至少 2 个独立生产引擎（如 Snowflake / dbt MetricFlow / Cube / Databricks）对 Ossie `0.3.0` 的双向导出/导入一致性实测报告。

## 喂到哪个主题

- `10_topics/trunk.md`（新增「语义层」孵化期规范锚，标 `informative`）
- `10_topics/re-05-produce/sources.md`（表示与映射格式）
- `10_topics/re-03-knowledge/sources.md`（宽表/指标查询接口与 `ai_context`）

## 原文摘录

> "Apache Ossie provides a single JSON- and YAML-based specification that any tool can read and write, addressing the semantic fragmentation common across today's data stack..."（`README.md`）

> "**DRAFT version** — in development, schema may change before 0.3.0 is released. **Version:** 0.3.0.dev0"（`core-spec/spec.md`）

> "Layer 3 is the declarative query interface for Ossie models... Measure correctness is inherited from Layer 2: a wide-table query is defined as equivalent to a SQL measures query..."（`core-spec/spec_layers.md`）
