---
status: draft
updated: 2026-12-19
---

# 05 生产派 · 局部结论

> 本页是本派的局部判断账本。跨派/对外引用的结论升到 [conclusions](../conclusions.md) 的 E-xx；`05-Lx` 只在本派内使用。

| ID | 判断 | 等级 | 证据 | 备注 |
|---|---|---|---|---|
| 05-L1 | 来源影响可信度；来源标记要进判定 | 推测 | 分析；E-02（已撤回）；generation/F5 | E-02 已撤回，三源漏检/误报不同作历史示例；按来源加权是否降误判未测 |
| 05-L2 | 精化可自动化到小规模：CASTON high-confidence 6/6 接受；pretrained ensemble 4/7（57.1%）；GPT-4o mini 5/16（31.3%） | 已核 | CASTON Table 1 | 单一本体/单一公理类型/6 条；medium 见 05-L9；GPT-4o mini 行同时换 embedding 与 LLM |
| 05-L3 | （半判断）四条生成路线都没测下游可消费性；「完备本体」无操作定义，故不作「完备 vs 候选」比较 | 推测 | generation/F1、F3 | 可检验的只有前半（未测下游）；后半是空转，已收窄 |
| 05-L4 | SFE-O 单域：OWL 2 表达力够，但执行不在 OWL 内（数值不求解、约束未落 SHACL、外部服务在外） | withdrawn | SFE-O；representation/F2 | 2026-11-11 源移出；待重写。「表示不是瓶颈」只到该文；跨域、第二档是否够用、三档成本差未测 |
| 05-L5 | 「精化瓶颈在定位与验证」是本仓库的工作假设，不是 CASTON 的测量 | 推测 | refinement/F6 | 旧版循环引证：证据就是 refinement 页；CASTON 未拆定位/验证、未报 recall@30/@10 |
| 05-L6 | 生成说明时先写 assumptions 再写 description 提升完整性：win 54–61%（LLM judge）；completeness 3.43→3.84 | withdrawn | OntoDoc Table 4–6 | 2026-11-11 源移出；待重写。151 terms/3 KGs；无下游任务；DBpedia 上 naive accuracy/clarity 更高 |
| 05-L7 | 说明质量 ≠ 可消费性：OntoDoc 没有测下游任务；文档变好不代表判定器/用户能用 | withdrawn | OntoDoc；generation/F3 | 2026-11-11 源移出；待重写。作者也未声称；四篇都没有可消费性评测 |
| 05-L8 | 「专家覆盖窄/维护贵、LLM 语义漂移、数据挖掘把常见当应然」在生成路线的 digest 中没有测量，不能当来源排序依据 | 推测（缺口；原 E-02 已撤回） | generation/F4；generation/frontier G5 | E-02 已撤回；维护成本、漂移未测，来源偏向不作活结论 |
| 05-L9 | medium 接受率 0–25%，但不是全 mixed：default 0/2、pretrained 1/4、GPT-4o mini 1/5；medium 一律人审 | 已核 | CASTON Table 1 | default 的 2 条全 mixed；另两组各有 1 条被接受；每组 2–5 条 |
| 05-L10 | 可消费性 = load/validate/answer 三关记录；现有 build_report 只覆盖 load/validate 的一部分；10 个坏样本只有 2 个被稳定抓住 | 推测（读文件/标准） | representation/consumability；04 A.5 | 未跑 S1–S6/S9/S10；ODCS/LinkML 待入库 |
| 05-L11 | 前沿 LLM 翻译自然语言规则到 SHACL 的表层 RDF/元形状合格率已达 `86.8–100%`，但语义仍普遍出现 6 类静默失效：逆/顺序路径截断、`sh:hasValue` 错为 `sh:class`、`sh:or/sh:not` 扁平化、幻觉非标 `sh:condition`/`sh:if`/`sh:then` 及遗漏数据类型 | 已核（单基准，probation） | [NL2SHACL-Bench digest](../../00_src/papers/2608.07530-nl2shacl-bench/digest.md) | 234 条 × 4 前沿模型（n=936）在给全精确 `O_i` + 1-shot 理想前提下测得；现实全库检索下预计更低 |
| 05-L12 | 自动生成的 SHACL 禁止用精确三元组比对（EMR≈0）或单向采样验证（ASER）单独验收：ASER 测不出擅自加严过约束或 `sh:targetClass` 选空假阳性，必须叠加 `Vocab-VR`（非标 `sh:` 白名单）与 `SHACL2FOL` 逻辑包含检查（LER） | 已核（单基准，probation） | [NL2SHACL-Bench digest](../../00_src/papers/2608.07530-nl2shacl-bench/digest.md)；[pySHACL digest](../../00_src/open-source/rdflib-pyshacl/digest.md) | 亦揭示生态基线现状：`>120` 个公网公开 SHACL 仓因缺配套本体/残缺被淘汰 |
| 05-L13 | 复杂工业规范/制度文件入 KG 必须「章节作用域路径 + `case/logic_group` 规则单元」成对构建；在 IndusSpec-QA 上该结构比无本体规则 KG 整体升至 F1 `0.557`（表类 QA `+120.2%`，`0.287→0.632`），仅加目录分层 `+Ontology` 无规则拆解反而略跌（`0.447→0.421`） | 已核（单基准，probation） | [IndusSpec-KG 材料卡](../../00_src/conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md) | 通用 Document-to-Graph RAG 均值仅 `0.283`；注意该结构防 scope mixing，非 W3C OWL/SHACL 算术判定器 |
| 05-L14 | **物理层接地决定自动本体是助力还是毒药**：`OntologyBench`（109 真实企业单元 × 三层 Apache Ossie gold，22,368 项验证通过）实测人工验证 gold 本体在全部 5 组求解器上显著提分 **`+8.2..+13.2pp`** 且低开销（`-17.1%..+11.2%` 时延）；但自动构建 `self` 本体客观最高仅 **`0.588`**、下游 `0/5` 显著并在 `Codex+GPT-6.1-sol` 负迁移 **`-2.4pp`**（`Join 精度 < 0.80` 全域退化、总体 `< 0.50` 伤强模型）；能写代码自检的通用编码代理全面优于专用建本体工具（`0.588` vs `0.258/0.303`）；`T3` 无时限失败反馈修复在未见集 **`0/9` 显著泛化**（重跑噪声带 **`±4.4pp`**） | 已核（多机构闭环基准，probation） | [OntologyBench digest](../../00_src/papers/2612.10226-ontologybench/digest.md)；[Apache Ossie 卡](../../00_src/standards/apache-ossie/apache-ossie.card.md)（格式参照）；**已组合升 E-46** | HKUST+HKBU + GitHub/HF `probation`（2027-06-19 到期）；未测人工建库与维护人月成本；Ossie 仍为 `0.3.0.dev0 DRAFT` |

> **跨页说明**：generation 原 frontmatter `evidence: [E-05]` 是错挂——E-05 属 FIRME/re-04-state，已改为空。原引 `E-02`（Ontology Catch）已于 2026-11-11 随源撤回，相关条目 `05-L8` 已标 `推测`；`E-05` 仍为 FIRME。
