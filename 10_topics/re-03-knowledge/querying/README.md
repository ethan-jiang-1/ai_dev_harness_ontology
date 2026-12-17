---
status: draft
updated: 2026-11-14
rq: [RQ1, RQ5]
evidence: [E-21]
---

# 查询：自然语言 → 可执行 SPARQL 的现役架构（选择性纠错 + VoID 编译门控 + OBDA 对照）

> 回答：领域 KG 上，自然语言问题怎么变成可执行查询、瓶颈在哪；不回答：KG 怎么构建（去 [05/representation](../../re-05-produce/representation/README.md)）、读路径权限怎么过滤（去 [01/access-control](../../re-01-constraint/access-control/README.md)）。
>
> **2026-11-14 对账**：原“三条学术路线”中的 NLKGQ 与 KGVoyager 已于 2026-11-11 随准入清源移出（[tombstone](../../../meta/records/audits/2026-11-11-source-purge.md)），不再参与比较；本页由 `GGC`（`probation` 学术）与 **`sib-swiss/sparql-llm`**（`admitted` 开源/生产级 VoID 编译校验，[digest](../../../00_src/open-source/sib-swiss-sparql-llm/digest.md)）+ **`ontop`**（OBDA SQL 重写）共同立实。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | 现役 GGC（F1）+ `sparql-llm`（03-L18）；原 F2/F3 随源撤回仅作历史对照（[findings](./findings.md)） |
| 未发现 / 开放 | 4 条（[frontier](./frontier.md)） |
| 下一步 | 2 个（[frontier](./frontier.md)） |
| 最后扫描 | 2026-11-14 |
| 覆盖 | selective correction、VoID 编译读路径校验、OBDA 对照；不含 KG 构建、本体生成 |
| 来源 | GGC（新加坡 NTU/A*STAR，`probation`）+ `sib-swiss/sparql-llm`（瑞士 SIB `expasy.org/chat` 生产，`admitted`）；NLKGQ/KGVoyager 已移出 |

## 当前判断

- **GGC：生成后选择性纠错。** MCQA（电影域、iMKG、31,570 题、Llama-3.2-3B 单骨干）上，`Query Acc.`（**答案集匹配率**）从 90.23%（Generator 单跑）到 98.33%（选择性纠错）；**全量纠错只有 92.34%**；45% 是相对全量纠错的墙钟，比单跑多约 10%；Gate FPR 0.31%、trigger 9.31%。`已核`（数字）/`推测`（跨域）。[F1](./findings.md)
- **VoID 编译式读路径校验（2026-11-14 新增，`03-L18`）。** 生产端点 [sparql-llm](../../../00_src/open-source/sib-swiss-sparql-llm/digest.md) 不在运行期跑重型推理，而是把端点 VoID 分区编译成类/谓词字典与 ShEx，在发送查询前由 `validate_sparql_with_void` 自动补全前缀、拦下幻觉 URI/非法谓词方向并把可读错因回传自修；`已核`（代码+`expasy.org/chat` 生产，运行时延迟 `未测`）。
- **`[已撤回/历史]` NLKGQ / KGVoyager**：原源已撤回，F2/F3 效应量仅保留历史比对注记，不参与现役结论或排序。
- **按资产条件选，不按总分排。** 现役路线（GGC 选择纠错 / VoID 编译门控 / OBDA SQL 重写）各自资产前提不同，无法跨盘对比。[compare](./compare.md)
- **底层图存储无锁快照与 Qlever 的角色区分（2026-11-14 源码审计）。** [oxigraph/oxigraph](../../../00_src/open-source/oxigraph-oxigraph/digest.md)（`2,043★` Rust RDF 1.1/1.2，也是 `open-ontologies` 底层存储）通过 `Store::snapshot()` 保证多跳 SPARQL 检索在同一快照下零并发脏读干扰，并支持 `read_only` 物理端口隔离与 ACID 更新事务——但它和 `Qlever` 一样本身不执行 OWL/SHACL 语义裁决（须由上游 `sparql-llm` / SHACL 引擎补齐）。`已核（代码）`

## 文件地图

| 想知道 | 去 |
|---|---|
| 路线怎么跑、各停在哪 | [mechanism](./mechanism.md) |
| 数字、条件、边界、来源 | [findings](./findings.md) |
| 按资产选路线、失败目录、不可比清单 | [compare](./compare.md) |
| 还缺什么、下一步 | [frontier](./frontier.md) |
| 原始材料 | [GGC digest](../../../00_src/papers/2607.28082-ggc/digest.md) · [sparql-llm digest](../../../00_src/open-source/sib-swiss-sparql-llm/digest.md) · [ontop digest](../../../00_src/open-source/ontop-ontop/digest.md) |

## 边界

- 不覆盖 **KG 构建**（05/representation）与 **本体生成**（05/generation）。
- 不覆盖 **OBDA / 查询重写**：那是 [E-20](../../conclusions.md) 与 02 R11 的机制面；“OBDA ≠ NL→query”是 04 的边界，不挂 E-20。
- 三条路线**没有头对头**：GGC 是生成后纠错、NLKGQ 是 ontology-in-context、KGVoyager 是 ontology-free navigation；数据集/指标/模型都不同。
- 不把 query-level accuracy 当业务正确率；GGC 没有 2×2 改对/改坏配对；NLKGQ 的 Match 允许 superset；KGVoyager 的 +3.7pp 不是 4×，且 4 个 benchmark 都小（88–108 题）。

## 关联

- 派：[03 知识](../README.md) · 本派 claims：[03-L13 / 03-L18](../claims.md)（`03-L12/L14/L15/L16` 已随 NLKGQ/KGVoyager 移出标 `withdrawn`）
- 结论：[E-21](../../conclusions.md)（有 GGC + `sparql-llm` 双锚支撑）；对照页：[compare](./compare.md)
- 卡片（provenance）：[GGC](../../../00_src/papers/2607.28082-ggc/card.md) · [sparql-llm](../../../00_src/open-source/sib-swiss-sparql-llm/card.md) · [NLKGQ tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2609-14652) · [KGVoyager tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2609-01780)
