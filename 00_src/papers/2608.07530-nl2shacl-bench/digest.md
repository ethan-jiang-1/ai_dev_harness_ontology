---
status: draft
updated: 2026-11-14
quality: A
enabler: "前沿代码推理 LLM（Claude Opus 4.7 / Gemini 3.1 Pro / Qwen3.5-397B）+ 现成语义判定工具链（SHACL-SHACL 元验证 + RDFGraphGen + SHACL2FOL 定理证明器）齐备，使自动化评判生成的 SHACL 形状等价性首次可脱离人工逐条审阅"
based_on: card.md
claims: [05-L11, 05-L12]
---

# NL2SHACL-Bench：前沿 LLM 写 SHACL 语法几乎满分，但语义校验仍易幻觉自造词表且错写目标范围与逻辑条件

> **自包含**：不假设读者读过论文或 `card.md`。本源目前为 **ISWC 2026 `admitted (probation)`**（单机构 TUM <6 个月），与生产/开源锚点协作使用，不作跨派唯一锚。链接放最后。

## 0. 三句话

1. **它问什么**：既然 SHACL 门控（[re-02-judgment/checker](../../../10_topics/re-02-judgment/checker/README.md) / [re-01-constraint](../../../10_topics/re-01-constraint/README.md)）如此依赖现成约束图，直接让当今最强的 LLM 把领域专家的自然语言规定翻译成可执行的 SHACL 形状，到底做成了多少、会在哪一步隐蔽翻车？
2. **它怎么做**：推出包含 6 个真实领域、240 条人工两轮校准 `(NL, 精确本体切片 O_i, SHACL)` 数据的套件 **NL2SHACL-Bench**，设计「三层有效性管线 + 结构重叠 + 采样验证 ASER + 定理证明逻辑包含 LER」四重自动标尺，评测 4 个前沿 LLM。
3. **它发现什么**：在给了精确本体术语和 1-shot 示例的理想前提下，前沿模型生成的 SHACL 几乎都能过语法解析（`99.1%–100%`，Claude Opus 仅因漏 `rdfs:` 前缀声明丢分），但真正执行含义仍有大量错漏——会**自造 `sh:condition`/`sh:if`/`sh:then` 假关键字**，把 `sh:hasValue` 写成 `sh:class`，遗漏 `sh:or/sh:not` 条件逻辑，且写偏 `sh:targetClass` 导致约束形同虚设；更重要的是**仅靠抽样数据验证（ASER）抓不出过约束与目标写错，必须配双向逻辑包含检查（LER）**。

## 1. 它解决什么问题

此前关于 `re-05-produce/generation` 只有零星原型或被清除的无依据预印本（如因未落到可执行 SHACL 被清出的 `2610.37123` SFE-O），缺少任何可复现的「自然语言规则 → SHACL 约束代码」量化尺度。最大的评测难点在于：**两份 SHACL 形状即便三元组结构全不同（比如集中在一个 `NodeShape` 里嵌套 vs 拆成多个互联 `PropertyShape`），语义约束效果也可能完全一样**；而传统字符串/BLEU/精确图匹配全失效。同时，`120+` 个野生公开 SHACL 仓里大多数缺失配套本体或残缺不可用，必须建一套脱胎于可用标准的双审核基准。

## 2. 术语

| 术语 | 用大白话说 |
|---|---|
| **SHACL-SHACL 元形状校验 (`Spec-VR`)** | W3C 官方发布的一份「检查 SHACL 自身写得规不规范」的元形状图，防语法合法但 SHACL 结构残缺。 |
| **`Vocab-VR`（词表合法性）** | 检查所有 `sh:` 谓词是不是 W3C SHACL 核心词表里真正存在的关键字——专抓 LLM 编造 `sh:if` / `sh:condition` 的幻觉。 |
| **ASER（近似语义等价率）** | 用 `RDFGraphGen` 照参考 SHACL 造合成测试数据图，比对模型写的 SHACL 和参考 SHACL 抓出的违规节点集合一不一致。 |
| **LER（逻辑等价率）** | 用 `SHACL2FOL` 把两份 SHACL 翻成一阶逻辑并用定理证明器分别验正反包含（$S \sqsubseteq S^*$ 且 $S^* \sqsubseteq S$），能指出是写得太严还是太松。 |

## 3. 它怎么做

- **数据构建流水线**：从 Shapes of You 索引与 DBpedia/Invoice 等筛选出带完整配套本体的 6 套仓库（CHEMROF 74、Invoice 78、ePO 50、DCAT 20、DBpedia 10、SNIK 8，共 240 条、258 NodeShape、856 PropertyShape，覆盖 `21/33` SHACL Core 组件，排除需 NL2SPARQL 的 `SHACL-SPARQL`）。每条先抽取完整关联子树，确保每个 `sh:property` 必带 `sh:path`、词表已解析；再由双有经验标注员在 GUI 做两轮 6 类瑕疵排查（剔除任何泄露 SHACL 术语的伪自然语言提示）。
- **测试条件**：1-shot（每域留 1 条作示例，实际测 `234` 条 × 4 模型 = `936` 次运行）+ 显式把该条所需精确本体词汇子集 `O_i` 放进 Prompt。
- **被测前沿模型**：`Gemini 3.1 Pro Preview`、`Claude Opus 4.7`、`Qwen3.5-397B-A17B`、`GLM-5.1`（取 OpenRouter Coding 榜单靠前模型）。

## 4. 结果：数字与条件

> 以下数字均出自 ISWC 2026 论文正文（pp. 8, 13–16）；柱状图 Fig. 7/8 因原 PDF 为图形无逐格数值打印，下文严守正文与 Fig. 6/Table 2 明文可核数据。

| 维度与实验条件 | 可核定量 / 定性结果 | 意味着什么 |
|---|---|---|
| **公网野外 SHACL 可用率筛选（Footnote 3, p. 9; Table 1, p. 8）** | 初始收集 **`>120` 个公网 SHACL 仓**，绝大多数因无法访问、**缺配套本体**或形状太少被淘汰；即使入选后 `ePO` 也有 `235/378`、`CHEMROF` `17/128` 在预处理结构检查中被滤除 | **「有本体但无配套可校验 SHACL，或 SHACL 残缺」是生态常态**，不能假定企业已有现成无误 SHACL 资产可直接加载 |
| **三层有效性率（Fig. 6 & §5.2, p. 13, n=234/模型）** | `Gemini 3.1 Pro` 达成语法/规范/词表全优（正文明确报告三项完美；图轴印刷 **`100 / 100 / 99.6`**，图字微差仅作近满分读数）；`Qwen3.5-397B`: **`99.1 / 100.0 / 98.7`**；`GLM-5.1`: **`99.6 / 100.0 / 98.7`**；`Claude Opus 4.7`: **`86.8 / 100.0 / 93.6`**（主要因漏写 `rdfs:` 前缀声明拉低 RDF 解析率，而非不懂规则） | 前沿模型写 SHACL Turtle 的表层语法关已经接近打通；**低成本语法/词表校验器可直接拦掉剩下的 1–13% 前缀与自造词错误** |
| **结构匹配（EMR/PMS）的失真效应（§5.2, p. 14）** | 模型偏向写「单个节点内嵌套全部属性约束」，与 DCAT/SNIK/ePO 参考图里多节点 `sh:node` 引用形态大相径庭，导致 EMR 接近零、PMS 极低，**哪怕 ASER 判断功能等价** | **绝对不要用精确三元组比对（EMR）或文本相似度（F1）验收自动生成的 SHACL**——形态不同但等价很常见 |
| **语义验收盲区互补（§5.2, p. 15）** | （1）**ASER 盲区**：测不出大模型**擅自加严**（如 DBpedia 上 Qwen3.5 多加了需求里没有的 `sh:minCount 1`），也抓不出 **`sh:targetClass` 目标写错**导致选中 0 个节点的假阳性（DCAT 上触发）；在复杂 `sh:or/sh:not`（Invoice）上 `RDFGraphGen` 会抽样失败。<br>（2）**LER 盲区**：`SHACL2FOL` 有限模型搜索在多条件 ePO/Invoice 上经常**超时返回 `Undetermined`** | **生成侧（05）必须配混合验收（抽样跑验证 + 逻辑包含核查），不能只写一套生成测试数据跑通就认为等价** |
| **6 类真实语义失效模式（Table 2, p. 16）** | 1. **逆路径遗漏**（吞掉 `sh:inversePath`）<br>2. **顺序路径截断**（`(rdfs:subClassOf rdf:type)` 只保留单跳）<br>3. **约束语义掉包**（`sh:hasValue` 错写为 `sh:class`）<br>4. **条件逻辑省略**（把 `sh:or([sh:not ...][...])` 扁平化成普通属性）<br>5. **幻觉非标词表**（自造 **`sh:condition` / `sh:if` / `sh:then`**）<br>6. **数据类型省略**（丢 `sh:datatype xsd:float`） | 这些恰好是 LLM 在「看似都能 parse 通过的合法 RDF」下静默吞掉业务约束的方式 |

## 5. 这些数字不能说明什么

- **是理想输入条件下的上限成绩**：测试 Prompt 已经**预先把精确所需的本体子集 `O_i` 切好喂给模型**并配 1-shot；如果现实企业只有 500 个类的全库和含糊需求让 Agent 自己找词再写 SHACL，语义等价率必然低于本基准表现（论文 §6 显式标作未来工作）。
- **未测 `SHACL-SPARQL` 复杂计算约束**：跨属性比较（如开始日期 < 结束日期、数值求和等）需要内嵌 SPARQL 的高级约束被故意排除在基准之外。
- **暂未提供端到端闭环自动修复效果**：本文定位基准与诊断，虽证明三层校验（RDF → SHACL-SHACL → Vocab）可瞬间筛出无效与幻觉输出，但将错误报告回喂 LLM 多轮修正能提分多少未在本文中评测。
- **处于 `admitted (probation)` 试用期**：单机构 TUM 作品且发表未满 6 个月，不能单独支撑全仓跨派定论，但可与 `RDFLib/pySHACL` 及 `CASTON` 共同印证。

## 6. 工程上怎么用（本篇主角）

### 6.1 复刻顺序

1. **用「三段静态过滤门」包住任何 LLM 写的 SHACL 产线**：任何生成出来的 `.ttl` 先过（a）RDF 解析（缺标准前缀 `rdfs:/xsd:/sh:` 自动补齐重解析）→（b）W3C `SHACL-SHACL` 元图验证 →（c）`sh:` 白名单词表校验（拒收 `sh:if`/`sh:then`/`sh:condition`）。这三步 100% 确定性且零人工成本。
2. **禁止空切片生成，必须注入精准 `O_i` 子集 + 同域 1-shot 模板**：参考论文构造法——先检索出需求名词命中的领域类/属性小切片 `O_i` 再生成形状，否则模型极易自造属性名或错用 `sh:class` 替代 `sh:hasValue`。
3. **语义验收必做「反例 + 目标范围检查」双校验**：不要只喂一条合法样本通过就上线；必须自动检查 `sh:targetClass` 覆盖率（是否选中预期实体、`targeted > 0`），并为每条业务规则配备**正反双例对**（必过例 + 故意踩线例），尤其专测 `sh:or/sh:not` 与顺序/逆向路径。

### 6.2 成本与使能

| 成本 | 一次性 / 每次 | 量级与来源 |
|---|---|---|
| 构建双轮标注参考基准 / 领域模板 | 一次性 | 人工梳理少量种子形状 + `O_i` 提取脚本（**工程提议**；论文 6 域仅需 240 条即定位出所有错误族） |
| 静态三层校验（RDF + SHACL-SHACL + Vocab） | 每次生成 | 毫秒级本地库执行（`rdflib` + `pySHACL` 元形状），零 LLM 开销 |
| `SHACL2FOL` 一阶包含证明（LER） | 按需关键规则 | 秒到分钟级，**论文实测**：复杂多条件组合会超时 `Undetermined`，仅用于关键高危规则审查，不阻断常规 CI |

**为什么以前不行、现在行**（enabler）：
- 能力阈值：前沿 Coding 模型（Opus 4.7 / Gemini 3.1 / Qwen3.5）首次让 SHACL **表层语法与规范合格率达到 93–100%**，使瓶颈真正上移到「语义精确度与验收评测方法」而非语法纠错。
- 工具齐备：`pySHACL` / `RDFGraphGen` / `SHACL2FOL` 等符号组件凑齐，使得「生成即验（generate-then-verify）」在工程上具备自动反馈闭环底座。

### 6.3 何时用 / 何时别用

| 条件 | 用（LLM 生成 SHACL 草案 + 多层门控验收） | 别用 |
|---|---|---|
| 需要把非结构化规则文本/政策文档批量转成可机器校验约束初稿，且有人机回检或正反样例盘 | 最适用：大幅降低人工手写 SHACL 门槛，用三层静态校验打底 | — |
| 涉及强监管/资金风控规则且**没有任何反例测试用例或逻辑校验直接无人上线** | — | **严禁裸奔上线**——`sh:condition` 幻觉或 `sh:targetClass` 选空会让整道检查静默失效 |

### 6.4 照做会踩的 3 个坑 + 检测信号

| 坑 | 检测信号 | 怎么绕 |
|---|---|---|
| **模型生成了全套规范 Turtle，但 `sh:targetClass` 命名拼错或选了父类/子类导致实际验证了 0 个节点** | 跑 `pySHACL` `conforms == True`，但人工看测试数据明明缺字段却没报错 | 验收必测「违规正反例对」+ `sh:targetClass` 在数据图上实际命中计数 `> 0`（同 `re-02-judgment` `targeted=0` 不算通过规则） |
| **LLM 借用编程/规则引擎直觉写出 `sh:condition` / `sh:if` / `sh:then` 假关键字** | Turtle 解析完全不报错，在支持自定义属性的系统里被当成普通未知元数据直接静默跳过！ | 必接 `Vocab-VR` 检查：所有 `sh:` 命名空间三元组必须在 W3C SHACL Core/AF 官方词表集合内，命中非标 `sh:*` 立刻打回重写 |
| **把复杂的 `if A then not B` 条件约束丢给模型一次性翻译后仅测正向例子** | 发现 LLM 把 `sh:or([sh:not ...][...])` 静默扁平化为无条件属性形状，误杀正常边界实例 | 含否/或逻辑的需求一律强制写「豁免情形放行用例」验证不会过约束，同时考虑改用明确模板拼接或 SHACL-SPARQL |

### 6.5 工程配方（E3）

- **标准产出验证管线（Checklist）**：
  1. `parse_ok = rdflib_parse(S)`（若因缺已知 prefix 报错，查标准前缀表补齐重解析一次）
  2. `spec_ok = pyshacl_validate(S, shacl_shacl_meta_graph)`
  3. `vocab_ok = all(p in W3C_SHACL_CORE_URIS for p in sh_predicates(S))`
  4. `anti_vacuity_ok = count_targeted_nodes(G_sample, S) > 0 and fails_counterexample(G_bad, S)`
- **参数默认值与来源**：
  - 上下文示例：`1-shot`（同领域参考形状）+ 显式提取子本体切片 `O_i`（**论文实测设定**）。
  - 逻辑超时预算：若接 `SHACL2FOL` 做等价复核，设单形状硬超时并允许回落人工审阅（**工程提议**，对标论文 `Undetermined` 现象）。
- **幂等键**：`(requirement_id, ontology_version_sha, prompt_template_ver, generated_shacl_c14n_hash)`。
- **Stop / 回滚**：`Vocab-VR` 未通过、或反例未触发违规、`targeted == 0` 三者任一发生，即阻断入库（不准靠人工改改测试数据放行）。
- **第一个 sprint**：先不接全量自动化定理证明；用 `pySHACL` + W3C `shacl-shacl.ttl` 元图 + `sh:` 词表白名单写一个 100 行本地预检脚本，把历史手写或 LLM 生成的所有 `.shacl.ttl` 扫一遍，直接抓出沉默失效与非标前缀。

## 7. 质量与边界

- **quality: A**（按实验设计精度计；准入身份严格维持 **ISWC 2026 `admitted (probation)`**）：6 域 240 条双人校准公开发布 + 7 指标互补框架公开 GitHub + 4 个前沿模型系统量化并归纳 6 类失败模式。
- **证据等级声明**：所有数字与失败模式均来自原文正文/Table 1–2/Fig. 6（`已核`）；本仓仅作 `re-05-produce/generation` 首篇强实证学术锚点，并明确标注 Fig. 7/8 未提供可抄逐格百分比，只引正文实报结论。

## 8. 与仓库判断的关系

- 彻底打破 **`re-05-produce/generation` 此前零篇学术过门论文**的空洞状态：
  1. 记入 **`05-L11`**（`已核`）：前沿 LLM 在精准提供本体术语时 SHACL 语法与元规范已达 86.8%–100%，但会在语义上吞掉逆路径/逻辑或/数据类型并自造 `sh:condition` 等非法 `sh:` 词。
  2. 记入 **`05-L12`**（`已核`）：SHACL 生产不可只测「合成合格数据通过率（ASER 类）」或结构匹配，因非标词静默跳过、擅自加严与 `targetClass` 写偏无法被单向抽样发现——必须叠词表检验、反例测试与逻辑包含审阅；同时以「`>120` 野生库缺本体、ePO 过半被过滤」印证 `05/representation/consumability.md` 与 `E-20`。

## 9. 还没解决 / 下一步

- 未提供精确词汇子集 `O_i` 时的开放检索 + 生成准确率待测；`Vocab-VR` 与反例驱动的自动修复循环能把语义等价率推多高待测试（等满 6 个月后复审引用决定是否转正）。

## 10. 原文与关联

- 本地 PDF：[2608.07530-nl2shacl-bench.pdf](./2608.07530-nl2shacl-bench.pdf)
- arXiv：https://arxiv.org/abs/2608.07530
- 代码：https://github.com/DE-TUM/NL2SHACL-Framework
- 数据集（Zenodo）：https://doi.org/10.5281/zenodo.20082565
