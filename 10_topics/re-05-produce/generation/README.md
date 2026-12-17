---
status: draft
updated: 2026-11-14
rq: [RQ2, RQ3]
evidence: []
---

# 生成：本体从哪来

> 多数本体文献默认本体已经存在；真实项目第一步往往是「造一个」。这里问「来源怎么影响可信度、生成物怎么被消费」，不负责精化（[refinement](../refinement/README.md)）。
>
> **2026-11-14 对账**：旧四篇来源 OntoDoc / ReX-GG / Peeling / Evontree（及 SFE-O）均已撤回（[黑名单](../../../meta/rules/excluded-sources.md)），其旧结论只作历史/机制参考（`推测`）。**本次新补两条顶会生成实证（均处 `<6` 月 `admitted (probation)`）**：[NL2SHACL-Bench](../../../00_src/papers/2608.07530-nl2shacl-bench/digest.md)（ISWC 2026，NL→可执行 SHACL 约束生成与校验）与 [IndusSpec-KG](../../../00_src/conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md)（EMNLP 2026，作用域+规则图生成），与代码侧 `semantica` / `pySHACL` 校验路径衔接。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | 7 条（[findings](./findings.md)） |
| 未发现 / 开放 | 6 条（[frontier](./frontier.md)） |
| 下一步 | N1–N4（[frontier](./frontier.md)） |
| 最后扫描 | 2026-11-09 |
| 覆盖 | 本体/说明的生成路线；不含精化、表示、生命周期 |

## 当前判断

- **NL→可执行 SHACL：语法几乎过关，语义仍须「白名单 + 正反例/逻辑包含」多层门控（`05-L11` / `05-L12`，`probation`）。** NL2SHACL-Bench（234 条 × 4 前沿 LLM，给精确本体切片 `O_i` + 1-shot）实测：语法与 SHACL-SHACL 元验证已达 `86.8–100%`，但语义仍出现 6 类静默失效（自造 `sh:condition`/`sh:if`/`sh:then` 假词表、把 `sh:hasValue` 写成 `sh:class`、扁平化 `sh:or/sh:not`、截断逆向/顺序路径及 `sh:targetClass` 选空）；且精确三元组匹配（EMR≈0）与单靠抽样验证（ASER）均不可靠，须配 `Vocab-VR` 与 `SHACL2FOL`（LER）。另野生公网 `>120` 个 SHACL 仓多数因缺配套本体被滤除。
- **规范类文档入 KG：「作用域路径 + `case/logic_group` 规则单元」必须成对生成（`05-L13`，`probation`）。** IndusSpec-KG（3 部工业规范 1,548 题）实测：加作用域本体把 Rules KG 均值 F1 推至 `0.557`（表格 QA `0.287→0.632`，`+120.2%`），通用 Document-to-Graph RAG 仅 `0.283`；**但单加目录分层 `+Ontology` 不拆 `case/logic_group` 规则反而跌至 `0.421`（低于全文 `0.447`）**。
- **旧四条路线可消费性缺口（历史机制参考，`推测`）。** 四篇已撤回生成文未测下游判定器消费；**代码侧已有消费路径**（`semantica`：ontology → SHACL → `pySHACL`，F7），结合上述 `NL2SHACL-Bench` 三层门控方能验明生成物可用。`推测`
- **先写 assumptions 再写描述，提升完整性。** OntoDoc：win 54–61%（LLM judge 偏好消融），completeness 3.43→3.84；没有下游任务；DBpedia 上 naive 的 accuracy/clarity 反而更高。`推测`（限 OntoDoc；人工 11 人只评 OntoDoc、无 baseline 盲评）
- **可消费性评估缺失。** 判定器能否加载/解释/复现生成结构，四条路线都没有测；工程侧已有跑通的消费链路（semantica，F7），但质量/覆盖仍未测。`推测`（缺口，限四篇）
- **四条路线各有可核边界，但没有跨路线排序。** 专家手工（SFE-O）的瓶颈在执行/集成（数值不在 OWL 求解、约束未落 SHACL 只是文档）；LLM 路线里 OntoDoc 只产出说明、不测下游，ReX 的本体只当标签表（4 种关系）、不参与判定；表征挖掘只在 MRL 嵌入上；规则自演化要 15 个种子且只覆盖 subclass/synonym。`推测`（分项）／把来源排成「谁更窄、谁更漂」是 `推测`
- **训练侧注入：explicit 掉点可核，implicit/mix 增益只到报告值。** Evontree 报告的 +3.1/+3.7 与 +0.9/+1.1 仅按报告值引用；digest Table 3 的均值与 Δ 行不可复算（Llama3 mix 均值 61.0 反而低于 raw 62.5），两者都不得当净增益或相对百分比（F6 的 `存疑`）。explicit 模板注入在 QA 与安全面都掉；implicit/mix 报告无显著安全下降。`推测`（explicit 掉点，限 Evontree；两模型单域自评）／`存疑`（implicit/mix 增益，仅报告值）
- **来源字段是 E3 建议，来源权重没有测过。** `provenance_triples`/`generator_version`/`evidence_span` 出自 digest 的工程配方（E3），不是论文报告的产物字段（`推测`）；论文侧只有 OntoDoc 的 assumption 引用 triple 编号、ReX 的匿名互评隐藏模型名、Evontree 的 `ConfirmValue` 分级。没有一篇测过按生成者身份加权；「判定器不知道约束是谁写的」`推测`。

## 文件地图

| 想知道 | 去 |
|---|---|
| 四条路线怎么跑、证据、失效模式 | [mechanism](./mechanism.md) |
| 接口/参数/成本/stop/客户指标（从 digest 吸收的 4 条工程发现；schema 是 E3 建议、成本/收益决策框架是 E4，均非论文产物） | [mechanism](./mechanism.md)「工程发现 1–4」（接口、参数、成本、stop 与客户指标） |
| F1–F7 的证据/等级/边界 | [findings](./findings.md) |
| 还缺什么、下一步 | [frontier](./frontier.md) |
| 原始论文 | [NL2SHACL-Bench digest](../../../00_src/papers/2608.07530-nl2shacl-bench/digest.md) · [IndusSpec-KG 材料卡](../../../00_src/conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md) · [pySHACL digest](../../../00_src/open-source/rdflib-pyshacl/digest.md) · 已撤回历史参考：[OntoDoc digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2611-01276) · [ReX-GG digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41901) · [Peeling digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-41785) · [Evontree digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2510-26683) · [SFE-O digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37123) |
| 研究提示词与输出 | [prompt.md](./prompt.md)；run 记在 `runs/`（有 prompt 才建） |

## 边界

- **不保证可消费。** 说明/结构生成后，判定器能否加载未测（F1/F3）。
- **不保证来源可信。** 四篇没有报告带来源权重的成品 schema；`provenance_triples`/`generator_version`/`evidence_span` 是 E3 建议（`推测`），按来源加权没有测过（F5）。
- **不解决维护。** 增量重生成只有 OntoDoc 明确未实现；同步/版本管理在 [lifecycle](../lifecycle/README.md)。
- **不做路线排名。** 四条路线证据强度不同，跨路线同口径比较不存在（F4）。

## 关联

- 派：[05 生产](../README.md) · 本派结论：[05-L3 / 05-L7](../claims.md)（其中 `05-L7` 已随 OntoDoc 撤回；生成/可消费性缺口暂无直接 `E-xx`）
- 相邻：[refinement](../refinement/README.md) · [representation](../representation/README.md)
- 判定：[02 checker](../../re-02-judgment/checker/README.md)
