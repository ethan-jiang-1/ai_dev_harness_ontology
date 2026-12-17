---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-14
admission: admitted (probation)
gate_checked: 2026-11-28
first_admitted: 2026-11-14
published: 2026-10-24
liveness: EMNLP 2026 Main (Oct 24–29 2026) + HuggingFace IndusSpec-QA + GitHub Ontology-KG/ontology_based_kg_paper
impact_evidence: "I1: EMNLP 2026 Main Conference (pp. 33282–33311); 单机构 Hanyang Univ，<6 个月暂记 probation"
provenance_type: academic
region: South Korea (Hanyang Univ)
venue: EMNLP 2026 Main
reliability: high
impact: medium
source: https://github.com/Ontology-KG/ontology_based_kg_paper
author: Jiin Park, Hyuna Jeon, Yoonseo Lee, Misuk Kim (Hanyang University)
home: 10_topics/re-05-produce
subtopic: generation
updates:
  - 10_topics/re-05-produce/generation/README.md
  - 10_topics/re-05-produce/claims.md
  - 10_topics/re-05-produce/sources.md
  - 10_topics/re-03-knowledge/compilation/README.md
  - 10_topics/re-03-knowledge/claims.md
---

# Ontology-Based Knowledge Graphs for Industrial Standards with Scope-Aware Logical Rule Structuring · 材料卡

> **非 arXiv 顶会论文材料卡（`00_src/conferences/` 规则：本卡即完整消化正文，不另设 `digest.md`）。** 原文 PDF 见 [2026.emnlp-main.1456.pdf](./2026.emnlp-main.1456.pdf)，完整文本转换见 [emnlp-2026-indusspec-kg.md](./emnlp-2026-indusspec-kg.md)。目前处于 `<6` 月 **`admitted (probation)`** 试用期。

## 0. 三句话

1. **它解决什么问题**：工业规范文件（ASTM / API 等）里同名术语（如 `Grade 50`、`CE max`）在不同章节和表格中对应截然不同的适用条件与后果，直接喂全文（`LLM w/full doc`）或用普通文本分块/GraphRAG/纯句级三元组 KG 会全部把规则前提打碎或串台。
2. **它怎么做**：先按文档章节编号抽取显式层级的「章节概念作用域路径 $p_i$（`[has_child]` / `[mention]`）」，再用条件–后果递归模式（`case` 节点与保留逻辑括号优先级的 `logic_group` 节点，区分 `AND/OR`）将正文和二维表行–列规则抽取成规则感知图谱并合库，检索时限定在作用域边界内遍历（`Ontology-based MindMap / KG-Retriever`）。
3. **它发现什么**：在自建 8 名专家校验的三部真实工业规范基准 **IndusSpec-QA**（1,548 题：`ASTM A578/A578M`、`API_2W`、`ASTM A6/A6M`）上，加作用域本体将整体均值 `F1` 从纯规则 KG（`0.461`）、GraphRAG/LightRAG/HippoRAG2（平均 `0.283`）、全文直喂（`0.340`）大幅推升至 **`0.557`**；其中**表格类规则 QA 相比无本体 KG 暴涨 `+120.2%`（`0.287 → 0.632`，在 `A578` 表问答更达 `0.928`）**。

## 1. 一手核心数据与消融（已核正文 pp. 33286–33290 & App A–D）

| 切片与对比条件 | 实测核心指标（F1） | 意味着什么 |
|---|---|---|
| **IndusSpec-QA 三标准整体表现（Table 3, p. 33288, GPT-5-mini）** | `LLM-only` `~0`；`Text-only RAG` 均值 `0.257`；`Document-to-Graph RAG`（GraphRAG/LightRAG/HippoRAG2）均值 **`0.283`**；`LLM w/full doc` **`0.340`**（最长篇 A6/A6M 跌到 `0.273`）；`KG-based RAG`（无章节本体）均值 **`0.461`**；**`Ontology-based KG-RAG`** 均值 **`0.557`**（A578 `0.722` / API_2W `0.564` / A6/A6M `0.543`） | 通用文本图构建（GraphRAG/LightRAG 等）几乎拆不准规则条件边界；**先把规则文本/表格做成条件–后果图（+0.20）再加作用域层级本体限定范围（再 +0.10）**才是高收益阶梯 |
| **按问题类型拆解（§4.3.1, p. 33288）** | Ontology-based MindMap vs 无本体 MindMap：Rule `0.601 → 0.668`（+11.1%）、Multi-hop `0.515 → 0.573`（+11.3%）、**Table `0.287 → 0.632`（`+120.2%`）** | 收益最悬殊处在于**二维条件表格（Row/Col 条件 × Cell 值）**——表格脱离「所在章节+表名」几乎必定混淆 |
| **API_2W 结构消融（Table 5, p. 33289）** | `LLM w/full doc` `0.447` → **仅加章节结构本体 `+Ontology` `0.421`（反降）** → 仅加规则三元组 `+KG` `0.591` → **`+Ontology + KG` `0.612`** | **只有光秃秃的层次分类本体、没有拆清条文 `case/logic_group` 规则单元，比直接全文输入还略差**——本体骨架必须与细粒度规则表征成对构建 |
| **固定遍历图替换实验（App D.4, p. 33299）** | 保持遍历算法与预算完全不变，只把无本体图换成带作用域本体图，Table `+0.168`、Rule `+0.027`、Multi-hop `+0.065`，加权整体 **`+0.079 F1`**；再叠作用域引导遍历才拉出全量优势 | 证实收益不是调参魔术，既有表示层功劳（作用域消歧），也有遍历限域功劳 |

## 2. 边界、局限与工程落地要点

- **局限（原文 p. 33290 + 方法审视）**：
  1. 严重依赖文档本身有明确编号章节、显式表格与条件句，不直接外推到完全无结构的自由文本；
  2. 抽取端使用 LLM（`GPT-5-mini`）建图，建图准确率受模型抽取波动影响，本文未单独报人工抽样三元组抽取准确率；
  3. 本论文构建的 Graph 是自定义节点模型（`section concept + case + logic_group + entity`），**并非 W3C OWL/SHACL 形式推理或算术比较器**——它防止跨章节「规则串台（scope mixing）」（Table 4 中无本体 KG 把 S8 错连成 S9 返回 `10mm` 而非 `22mm`），但不做数值大小比较、单位换算自动求解。
  4. **基准指标限制**：主评价指标是带 `BERTScore/BLEU/ROUGE` 的 token F1，并非可执行的工单/合规模态判准。
- **工程可复用配方（`re-05-produce/generation` & `re-03-knowledge`）**：
  - **第一招**：抽工业规范/制度文件/合规政策进 KG 时，绝对禁止无作用域地抽裸三元组 `(Grade 50, has_CE_max, 0.39)`；每条规则必须连到根节点起的 `scope_path` 与 `case`/`logic_group`（保留 `A ∧ (B ∨ C)` 嵌套层级）。
  - **第二招**：先看 `+Ontology` 消融教训——**只画目录树/分类层不建规则单元，在检索问答上零正收益甚至反跌（`0.447 → 0.421`）**。
- **与本仓判断关系**：支撑 `re-05-produce/claims.md` 记入 **`05-L13`**（规则与表格类复杂文档入图必须以「作用域路径 + `case/logic_group` 条件组」成对生成，单独章节本体或普通 Document-to-Graph RAG 在多条件表规则上显著低于结构化规则图），并喂入 `re-03-knowledge` 说明作用域限定检索防串台价值。
