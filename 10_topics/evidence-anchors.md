---
status: draft
updated: 2026-12-19
scope: evidence-anchors
---

# 证据锚：E 行的承重数/条件与 digest 节

> **这是什么**：`conclusions.md` 的 E 行是摘要；交付物引 E 时，具体数字/条件常在 digest。本页给每条承重 E 一个「承重数/条件 + digest 节」锚，供交付物引用与读者核对。
>
> **不是什么**：不是新 E，不改 E 的判断；只是地址层。E 行仍是主句，本页只回答「这个数在哪一节、带什么条件」。
>
> 用法：交付物写「E-xx（[锚](./evidence-anchors.md)）」；不要复制本页的数，改数先改 E/ digest。
>
> **效果（EXP-004b）**：同一 20 条 claim，只引 E 行时 strict support 5/20（25%）；加本页锚后 11–13/20（55–65%），N 从 2 降到 0。剩下的 P 多是「处方/解释」，不是缺数——那些应标 `工程建议/推测`，不要挂 E。

## E-01

- **承重数/条件**：强检索 harness 下，被测量的摘要树/大纲/wiki/实体图在 FRAMES 上无准确率增益；PageIndex 大纲退化；ontology `not measured`；单基准、单类工件。
- **digest 节**：[CAI §4 结果](../00_src/papers/2610.41172-context-as-infrastructure/digest.md#4-结果数字与条件)
- **不能证明**：本体无增益；可外推到所有工件。
- **适用**：01 boundaries §4.2/§4.3；02 R1/R2 的边界。

## E-02（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：curated / data-derived / masked 三来源 catch/FA 各有偏向；空结果重试是关键基线；curated precision 仅略优于随机；judge 修坏多于修好。
- **digest 节**：[Ontology Catch §3.6 空结果基线](../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809) · [§4 结果](../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809)
- **不能证明**：部署 precision；false-veto；跨域；语义错。
- **适用**：02 R5；01 E4；03 checker。

## E-03（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：强制接地等级平均最优；Tests 1–2 +10–15pp；等级是模型自评；检索是主瓶颈；三个大本体、六个医学 QA、2 个 backbone。
- **digest 节**：[OA-RAG §4 结果](../meta/records/audits/2026-11-11-source-purge.md#src-2610-36335)
- **不能证明**：形式保证；等级校准；句级 span。
- **适用**：02 R4；01 E4；03 evidence。

## E-04（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：18 个模型-域组合仅 8 个改善；retail/强模型回退；T1-only ≈ blanket veto；false-veto 未测；τ=0.80 下 airline 只保留 36.6% 候选动作。
- **digest 节**：[POLAR §4 结果](../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082)
- **不能证明**：结构判据有效；reward 低估；合法意图误拦。
- **适用**：01 E5；02 R6；03 action。

## E-05

- **承重数/条件**：alias CMR +7.8–12.1pp（4 settings）；reattachment recall +22.5–29.0pp；human-audit CMR +9.0–16.5pp；token −40.3%；专有数据、3 periods。
- **digest 节**：[FIRME §4 结果](../00_src/papers/2610.40482-firme/digest.md#4-结果数字与条件)
- **不能证明**：长期污染；跨运行；通用域；registry 净效应。
- **适用**：01 E6；02 R7；03 memory。

## E-07

- **承重数/条件**：2,000 generations：85% traces 含 SLB（BlocksWorld PDDL 51%）、24% reasoning token 是 SLB；163/1,791 程序继承轨迹答案；轨迹答案错时 hardcoded 0/19 正确、independent 32% 正确；token 随规模上升只在 2/4 数据集成立。
- **digest 节**：[SLB §4.1–§4.2](../00_src/papers/2611.02395-solver-like-behavior/digest.md#41-slb-有多普遍)
- **不能证明**：闭源推理模型无 trace 行为；本体增益。
- **适用**：06 trace；04 determinism；03 measurement。

## E-08

- **承重数/条件**：证据充分时 −91% token；不充分时 +1.9%；平均 −38%；准确率 neutral；只测 navigation tree；FRAMES 规模。
- **digest 节**：[CAI §4 结果](../00_src/papers/2610.41172-context-as-infrastructure/digest.md#4-结果数字与条件)
- **不能证明**：准确率提升；无条件省 token；本体形态。
- **适用**：02 R3；01 E3；03 context 的编译。

## E-09

- **承重数/条件**：SLB 与准确率无关联（ratio +0.1 → +0.007）；placeholders 减 SLB token **97%** 而准确率 +2.6；cautionary prompts 只减约 1/4；batching 准确率 −5.9；形式语言是最大解释变量（Python > Z3/PDDL，0.03–0.20 ratio）。
- **digest 节**：[SLB §4.3–§4.5](../00_src/papers/2611.02395-solver-like-behavior/digest.md#43-与准确率的关系)
- **不能证明**：跨运行多轮重放方差；本体增益。
- **适用**：06 trace；04 determinism；02 R4/R5 过程审计。

## E-12

- **承重数/条件**：① 工业设备域 `N&D`（`probation`，单工厂 9 任务）：K0→K1 +54.6pp；K1→K2 +19.8pp（避坑率 `0.605→0.802`，OR `5.45`，`p=6.0×10⁻⁷`）；pooled 0.777/0.717/0.638/0.597（GLM JSON 0.900 > 文本 0.891；Qwen 工具 0.407 < 文档 0.538；打乱句序 `0.777→0.685`；H3 事故日志未支持 `0.644 vs 0.645`）；② 数据库逻辑层 `2606.03145`（SFU+清华 `probation`，BIRD-Union 75 表/1,534 题 + Spider-Union 78 表/1,004 题 × 4 管线 × 3 骨干）：语义等价 `+A`（视图）/`+P`（分区）/`+R`（重命名）组合 `+A+P+R` 全正收益（最高 `+4.2pp`，零历史 `+R` 生效，隐晦 `N3` 库收益最大），但单算子局部偶发回退（`-0.1pp`/`-0.8pp`）。
- **digest 节**：[N&D §4 结果](../00_src/papers/2610.11768-narrow-and-deep/digest.md#4-结果数字与条件) · [Text2SQL Logical Design §4 结果](../00_src/papers/2606.03145-text2sql-friendly-logical-design/digest.md#4-结果数字与条件)
- **不能证明**：任意域普适投影排序；重型 OWL 推理优于薄语义层；超大规模视图物化零成本。
- **适用**：01 E1/E2；02 R1/R2；03 context。

## E-13（`withdrawn` · 2026-11-11 随源撤回，仅作历史锚对照）

- **承重数/条件**：斜率 −0.76/−0.67/−0.31；R² 0.92/0.98/0.65；六点描述性拟合，不是预测曲线。
- **digest 节**：[POLAR §4 结果](../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082)
- **不能证明**：零交叉阈值；预测曲线；因果。
- **适用**：01 E5 的边界；03 action。

## E-14

- **承重数/条件**：编译盈亏平衡 `p_min = 2.0% + c/(0.929Q)`（无限视野 `p_h > 2%`，miss ±1.5pp 使带移至 `0.4–3.6%`）；平均 −38% 为 hit/miss 混合；证据替换配对子集时延约 **3×**（7 题）；95% CI 下界判门需 1,600–2,000 shadow 问。
- **digest 节**：[CAI §4.2–§4.3 / §6](../00_src/papers/2610.41172-context-as-infrastructure/digest.md#43-成本模型)
- **不能证明**：企业动态变更语料增量重抽开销；本体增益。
- **适用**：01 E3；02 R3 & evaluation；06 feasibility。

## E-15（`withdrawn` · 2026-11-28 随源撤回，仅作历史锚对照）

- **承重数/条件**：原 CASEL 纯合成模拟（20 seeds/120k actions，τ=∞ 阈值关闭）报 HSR 14.75%→7.02%、审批 8.7%；因非顶会纯合成模拟且 0 引用未过 CHARTER §4.1 质量门已撤回。
- **digest 节**：[2026-11-28 审计 tombstone](../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)
- **替代**：动作/提交护栏实证见 E-34/E-39/E-40；编码代理护栏 ROI 权衡见 E-42。

## E-17

- **承重数/条件**：EvoMemState 四基准 Complete Retrieval 85.6%（与 MemoryBank 86.4% 相当），但 Acc@complete 70.8（LoCoMo-Refined，+11.5）/ 68.5（MemSyco，+31.2）；去 Relational −8.9/−6.4，去 Reasoning −8.0/−15.0，去 RL −7.9/−16.4；跨 6 系统 +0.2–4.9。
- **digest 节**：[EvoMemState §4 结果](../00_src/papers/2611.03743-evomemstate/digest.md#4-结果数字与条件)
- **不能证明**：无训练信号场景自动复现；Reasoning State 形式可验证性。
- **适用**：01 E6；02 R7；04 memory。

## E-18

- **承重数/条件**：54% 方差来自重复同一配置的 run-to-run（过 hurdle 尝试子集；未排除 39.4%、排除后 46.1%）；Information > Model > Reasoning > Budget > Verification；验证行为靠 oracle 翻三倍不靠 prompt（19→22%）；99.8% 仍用弱 specialist。
- **digest 节**：[Agents are Systems §4.1 方差](../00_src/papers/2610.01618-agents-are-systems/digest.md#41-方差)
- **不能证明**：本体增益；跨域常数；排除 memory/multi-agent。
- **适用**：03 measurement；M1 的噪声地板。

## E-19

- **承重数/条件**：分位置可判定门槛综合（`推测`）：编译 `p_h` 95% CI 下界 > `p_min`（E-14）；编码护栏按模型层级测 ROI（E-42）；知识供给先测 K1/`+R`（E-12）；状态层须带消融与硬上限（E-17/E-43）。
- **digest 节**：[feasibility mechanism §决策规则](../10_topics/re-06-measure/feasibility/mechanism.md#决策规则先问五个)
- **不能证明**：跨行业普适单价或统一 ROI 曲线。
- **适用**：01 决策树；02 选型与停线；06 feasibility。

## E-20

- **承重数/条件**：`engine` 至少涵盖 OWL 2 QL 查询重写（ontop）、应用层 SHACL-AF 后过滤（trustgraph fail-open/只删 subject）、Rust 内核级 per-flake Deny-Overrides + SHACL（`fluree/db`，`BUSL-1.1`）、SHACL 校验与元验证（pySHACL / TopQuadrant-shacl 空靶默过、`DASH.FailureResult` 不反转 `conforms`）、RDF 快照事务存储（oxigraph，无推理）与记忆词表过滤（cognee `strict`）；原 `open-ontologies` 已于 2026-11-28 审计移出。
- **digest 节**：[execution-forms §代码级核对](../10_topics/execution-forms.md#代码级核对2026-11-09) · [trustgraph §3–§6](../00_src/open-source/trustgraph-ai-trustgraph/digest.md) · [fluree/db §3–§6](../00_src/open-source/fluree-db/digest.md) · [pySHACL §3–§6](../00_src/open-source/rdflib-pyshacl/digest.md) · [TopQuadrant/shacl §3–§6](../00_src/open-source/topquadrant-shacl/digest.md)
- **不能证明**：效应量；形态改变行为；所有实现。
- **适用**：01 E7/E8；02 R8/R10/R11；03 execution-forms。

## E-21

- **承重数/条件**：`sparql-llm` 代码核实把端点 VoID 编为前缀与谓词字典前置拦幻觉查询（`expasy.org/chat` 服务底座，延迟 `未测`）；GGC（`probation`）单骨干选择性纠错 `90.23→98.33`，执行多返工仅 `+0.43pp`。
- **digest 节**：[sparql-llm §3–§6](../00_src/open-source/sib-swiss-sparql-llm/digest.md) · [GGC §4 结果](../00_src/papers/2607.28082-ggc/digest.md)
- **不能证明**：跨路线总分排名；语义方向写反检查；无 VoID 私有图谱可复用。
- **适用**：03/querying；02 R8；03 read-path。

## E-22

- **承重数/条件**：访问控制三层（标签/策略/执行）不能互推：Apple Glyph（`admitted`，~3.4M 列 / 98k 表 / 275-leaf 内部本体，NDCG@10 `0.5497→0.9225`、融合 F2 `+0.010`）只做列级标签，不产策略/不执行；策略层无领域本体标准源（OPA 不解析本体）；执行层读路径已有 `trustgraph`/`fluree/db` 双实现但均不替写授权。
- **digest 节**：[Glyph §4 结果](../00_src/papers/2609.10430-glyph/digest.md#41-规模本体与标签空间) · [OPA §2–§5](../00_src/open-source/open-policy-agent-opa/digest.md) · [access-control mechanism](../10_topics/re-01-constraint/access-control/mechanism.md)
- **不能证明**：跨企业打标 FN 率；端到端访问控制闭环。
- **适用**：01 access-control；02 R8 & 附录 D。

## E-23

- **承重数/条件**：读路径权限双独立开源实现对照：① `trustgraph`（`184f622`，Apache-2.0）应用层后过滤仅删 subject 侧、target/rule 异常 fail-open、无策略 passthrough、60s 缓存不带版本；② `fluree/db`（`v4.2.9`, `9c67894264`, `BUSL-1.1`）Rust 内核级 per-flake Deny-Overrides（`evaluate.rs:550-660`）绑定 `subject + object (&FlakeValue) + op + identity`、错误经 `?` fail-closed、`PolicyAuthorization::from_trusted_options` 空输入设 `default_allow=Some(false)` 并 `remove_dataset_overrides` 防夹带；但 `is_schema_flake` 读路径默认放行、未类型化 alias 仍失配 `f:onClass`、裸 `f:modify` 只检事务前类型、裸 SDK 可绕过包装层。
- **digest 节**：[read-path](../10_topics/re-01-constraint/commit-gate/read-path.md) · [trustgraph §3–§6](../00_src/open-source/trustgraph-ai-trustgraph/digest.md) · [fluree/db §3–§6](../00_src/open-source/fluree-db/digest.md)
- **不能证明**：跨实现同一协议生产泄漏率/误拦率；读路径替代写前业务授权。
- **适用**：01 E7/E8；02 R8；03 commit-gate/read-path。

## E-24

- **承重数/条件**：XACML 3.0 / ODRL 2.2 给合并算法与义务语义，GB/T 43697（核心/重要/一般三级）与 GB/T 35273 只给定级/分类而不给 `principal × action` 映射；原 04 的 11 条纸面测试 10 条唯一期望（T9 优先级未定、`clearance` 未消费、`skip` 为第 4 种效果，均未跑）；CNCF `openfga/openfga`（`8e4909c`）编译 TypeSystem 1.1/1.2 图模型但不消费 OWL/SHACL（`v2Check` 错降 `v1`）。
- **digest 节**：[policy mechanism](../10_topics/re-01-constraint/policy/mechanism.md) · [OpenFGA §3–§6](../00_src/open-source/openfga-openfga/digest.md) · [GB/T 43697 卡](../00_src/standards/gbt-43697/gbt-43697.card.md) · [XACML 卡](../00_src/standards/oasis-xacml-3.0/oasis-xacml-3.0.card.md) · [ODRL 卡](../00_src/standards/w3c-odrl-2.2/w3c-odrl-2.2.card.md)
- **不能证明**：策略本身业务正确；领域映射通用化。
- **适用**：01 policy；02 R6/R8 策略映射。

## E-25

- **承重数/条件**：可消费性为 `load / validate / answer` 三关记录（`推测`）；W3C SHACL §2.1.3/§3.6 精读核实无 target 不产生 focus node，10 个坏样本中现有脚本仅稳抓 2 个，`targeted=0` 必判 `undetermined`。
- **digest 节**：[consumability](../10_topics/re-05-produce/representation/consumability.md) · [W3C SHACL 卡](../00_src/standards/w3c-shacl/w3c-shacl.card.md) · [ODCS v3.1 卡](../00_src/standards/odcs-v3.1/odcs-v3.1.card.md)
- **不能证明**：跨域生产误报率。
- **适用**：02 R10；05 representation。

## E-27

- **承重数/条件**：输出校验需六类（schema/cardinality/provenance/freshness/cross-field/plausibility）+ 三态 verdict（`pass` 仅在 `targeted>0 && skipped=0` 时给，配负控制）；跨段故障会换形态（同一 0 行可源于缺 tag/错 join/超时/真为空）。
- **digest 节**：[output-validation](../10_topics/re-02-judgment/checker/output-validation.md) · [Great Expectations §3–§6](../00_src/open-source/fivetran-great-expectations/digest.md) · [OpenLineage §3–§6](../00_src/open-source/openlineage-openlineage/digest.md)
- **不能证明**：跨段注入实测误报率。
- **适用**：02 R5 & 附录 D；03 checker。

## E-28

- **承重数/条件**：2026 公开生产/试点案例以「已有底座 + 薄本体/语义层」为主：Snowflake（5,600 员工/320k 查询/月）、Sigma（2,883 dbt 模型/63 job/6 region）、中泰（9,137 知识目录/6,503 指标文档/12 万+ 血缘，业务本体试点）、Apple Glyph（3.4M 列/98K 表/275 叶标签）；阿里 Context0 仅产品文档（C 级），京东 Oxygen 为公司自报（signal）；唯一重型自建例外为领域专用 Netflix（QuipuDB + W3C 栈，49k 目录/2B 请求/日）。
- **digest 节**：[feasibility mechanism §生产落地图景](../10_topics/re-06-measure/feasibility/mechanism.md#landscape-2026-11) · [中泰 CCSA 卡](../00_src/production/modb-2026-zhongtai-ontology/modb-2026-zhongtai-ontology.card.md) · [Snowflake 卡](../00_src/production/snowflake-context-layer-2026/snowflake-context-layer-2026.card.md) · [Sigma 卡](../00_src/production/sigma-semantic-layer-2026/sigma-semantic-layer-2026.card.md) · [Netflix 卡](../00_src/production/netflix-ontology-observability-2026/netflix-ontology-observability-2026.card.md)
- **不能证明**：行业全量普查比例；所有企业都该采购平台。
- **适用**：10 落地现状形态章；01 路线选型。

## E-29

- **承重数/条件**：生产失败主诉集中在语义定义、权限与维护（中泰 3 退役判例/影子实体/权限特批/聚合泄露；Snowflake 十亿行语义视图延迟与预聚合维护爆炸；Sigma 版本/PII/列级暴露；Apple Glyph 权限前置限制读值分类、手工文档债约 30 人年），公开复盘未把图引擎查询列为主诉。
- **digest 节**：[feasibility mechanism §生产落地图景](../10_topics/re-06-measure/feasibility/mechanism.md#landscape-2026-11) · [中泰 QCon 卡](../00_src/production/qcon-2026-zhongtai-ontology/qcon-2026-zhongtai-ontology.card.md) · [Glyph §4](../00_src/papers/2609.10430-glyph/digest.md)
- **不能证明**：行业失败率统计或图引擎零性能问题。
- **适用**：10 落地现状失败章；02 R0 准入门。

## E-30

- **承重数/条件**：2026-06 后公开生产证据不对称——美国多披露语义层规模与痛点（Snowflake/Sigma/Palantir），中国多为大厂平台产品与大厂自用内部生产报告（百度 CoeusBI 数千用户/日、生产 EX 6.03%→23.49%；联通 UniDataAgent 40 问 95.0% vs 72.5%）+ 单点券商（中泰）；国内五家大厂本体平台 2026-06 后公开一手具名客户为 0。
- **digest 节**：[feasibility mechanism §生产落地图景](../10_topics/re-06-measure/feasibility/mechanism.md#landscape-2026-11) · [CoeusBI §4](../00_src/papers/2606.15384-coeusbi/digest.md) · [UniDataAgent §4](../00_src/papers/2609.27257-unidataagent/digest.md)
- **不能证明**：中美技术能力排序或国内平台实际零客户。
- **适用**：10 落地现状国别章。

## E-31

- **承重数/条件**：LLM 降低启动/抽取成本但未降低定义治理与维护成本（中泰 7,000+ 同义词/6,503 指标/12 万+ 血缘；Sigma 2,883 模型/63 job）；公开缺全生命周期审计 TCO（仅有江西农商 <50 万、江南农商 3 人×12 月两条 signal 级客户自述，无建设+维护配对与回收期）。
- **digest 节**：[feasibility mechanism §生产落地图景](../10_topics/re-06-measure/feasibility/mechanism.md#landscape-2026-11)
- **不能证明**：具体行业人月单价或投资回收期。
- **适用**：10 落地现状成本章；01/02 预算分配。

## E-32

- **承重数/条件**：Google OKF（v0.1 2026-06-12 / v0.2 2026-07-24，Markdown+YAML concept bundle，trust signals 全 opt-in 且非访问控制）被中泰用于组织 9,137 知识目录/6,503 指标文档；OKF↔本体为非对称投影（Linked.Archi/Atlas/GMEOW 三份实现互证，C 级），公开证据中无一家完成 OKF→本体全量迁移。
- **digest 节**：[feasibility mechanism §OKF 底座选项](../10_topics/re-06-measure/feasibility/mechanism.md#okf-2026-11) · [Google OKF 卡](../00_src/standards/google-okf/google-okf.card.md) · [中泰 CCSA 卡](../00_src/production/modb-2026-zhongtai-ontology/modb-2026-zhongtai-ontology.card.md)
- **不能证明**：OKF 可独立执行约束/权限或自动长成本体。
- **适用**：10 落地现状底座章；01/02 轻起点选项。

## E-33

- **承重数/条件**：AgentDebugX `AgentTrajectory` + 19 类失效枚举：Who&When（184 题 `qwen3.5-9b` with ground truth）严格 A+S `21.7%→28.8%`（WIN 在 `>40` 事件，Token `1.6×`）；`qwen3.6-27b` 降为 `+1.6pp`；`gemini-3.5-flash` 单遍最强；GAIA 73 失败单次定向重跑 `13/73`（CRITIC `4/73`、Reflexion `6/73`）。
- **digest 节**：[AgentDebugX 论文 §4 结果](../00_src/papers/2607.18754-agentdebugx/digest.md) · [AgentDebugX 代码 §3–§5](../00_src/open-source/agentdebugx-agentdebugx/digest.md)
- **不能证明**：无 ground truth 生产归因准确率；全自动无审批修复安全；Error Hub 跨组织复用净增益。
- **适用**：01/03 失败归因手册；06 failure-attribution。

## E-34

- **承重数/条件**：`MonPoly`/`VeriMon`（8–14 MB RSS，`0.43–0.80M events/s`）捕获 AgentDojo `70.1%` / STAC `71.8%` 攻击（`52.4%` 提前报警）；主流基准时间戳/审批缺失（AgentDojo `0%`、STAC `1.2%`、`τ-bench` `52.5%`）；银行业无审批日志误报 `79.2%` → 参数细化 `24.0%`；1 行来源投毒绕过 `94–99%` → `call ∧ answer` 绑定逃逸归零；R-Judge 语义伪装仅 `23.6%`。`cedar-for-agents` 源码实现 MCP→Cedar Schema + Default-Deny（`cargo test` 离线未跑）。
- **digest 节**：[Formal RV §4 结果](../00_src/papers/2610.09793-formal-rv-agents/digest.md) · [cedar-for-agents §3–§6](../00_src/open-source/cedar-policy-cedar-for-agents/digest.md)
- **不能证明**：在线多轮博弈适应；覆盖社会工程学内容语义载荷；Cedar 超大规模 Schema SMT 延迟。
- **适用**：re-01-constraint action-gate；02 R6/R8；03 action-gate。

## E-35

- **承重数/条件**：4 域 `2,304` 三元组×5 开源模型：纯聊拒绝问题在工具模式下条件分歧 `9.8%–51.9%`（压力 `65.7%`）；`4/5` 模型残差拒绝方向 `r̂` 受抑（`t=4.0–9.7`）；System Prompt 仍留 `23–39%`；线性 steering 停掉有害前先摧毁 `82%–90%` 良性工具调用。
- **digest 节**：[Refusal Transfer §4 结果](../00_src/papers/2610.28982-refusal-transfer/digest.md) · [cedar-for-agents §3–§6](../00_src/open-source/cedar-policy-cedar-for-agents/digest.md)
- **不能证明**：闭源前沿模型精确分歧百分数；在多种外部网关里某一家策略语言最优。
- **适用**：re-01-constraint 存在论证；01/02/03 外部动作门控。

## E-36

- **承重数/条件**：`cognee` `ONTOLOGY_MODE=strict` 源码仅核 `class OR individual`，不核边/domain/range/cardinality，也不拦 chunk 进向量库（`未测`吞吐）；`Same Context`（1,514 题 `probation`）语义层使强调查者停查工具回合准确率 `68%→31%`；该语义层臂整臂费用 `1.86×`（非停查回合内），提前放弃者 `+4.6pp`（费 `1.14×`）；S+C 压缩隔离使 `>100` 步长跑 `9pp→6pp`（调用 `4.1×→3.0×`、掉接地 `-6pp→<1pp`）；`IndusSpec-KG`（EMNLP 2026 Main，`probation`，3 工业规范 1,548 题）单加章节本体 `+Ontology` 反跌（`0.447→0.421`），配对 `scope_path + case/logic_group` 规则单元才升整体 F1 `0.461→0.557`（vs Document-to-Graph RAG `0.283`、表问答 `0.287→0.632` 即 `+120.2%`）。
- **digest 节**：[cognee §3–§6](../00_src/open-source/topoteretes-cognee/digest.md) · [Same Context §4 结果](../00_src/papers/2610.20959-same-context-data-agents/digest.md) · [FIRME §4 结果](../00_src/papers/2610.40482-firme/digest.md) · [IndusSpec-KG 卡 §1](../00_src/conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md)
- **不能证明**：全套 `cognee` Neo4j/LanceDB 生产延迟；语义层工具化检索后的全模型交互收益；自定义规则图等同 W3C OWL/SHACL 算术判定。
- **适用**：03 projection；04 memory；01 boundaries。

## E-37

- **承重数/条件**：`VeriGraph-8B`（`admitted`）4 个数据表格分析基准 Overall `73.68 / GR 87.61%` vs GPT-5.4 `72.01 / 78.52`、Claude-4.5-Opus `73.22 / 73.57`、Qwen3-8B `62.35 / 59.52`、Qwen3-32B `70.98 / 71.95`；消融 `w/o Traj SFT` 整体 `37.78`（TableBench `6.22`）但 `GR 95.01%`；`outcome-only RL` `65.35 / GR 76.46`；DAB-Step Format/Content `3.31/3.56`，训练耗时 ~`1.3×` outcome-only。`GraphRail`（`probation`）中 Search-R1 EM 正确子集仍含 `19.6%`（Hotpot）/ `55.1%`（2Wiki）/ `43.7%`（MuSiQue）无据或冲突错误；`0.5B` 分类器 + 6 状态表召回 `85.4%–97.2%`、`F_6` 超越 `GPT-4.1-mini` `15–35pp`（5-seed SD `±0.4–0.8`，均开销 `1,503` tok / `1.18–1.28s`），但接入在线 ReAct 重生成致准确度降 `3.0pp`（`42.0→39.0` / `42.8→39.8`）。
- **digest 节**：[VeriGraph §4–§5](../00_src/papers/2606.16603-verigraph/digest.md) · [GraphRail §4–§5](../00_src/papers/2611.06662-graphrail/digest.md)
- **不能证明**：开放域代码/多模态任务上运行期证据图零退化；在线即时阻断自动提升端到端问答得分。
- **适用**：02 evidence；06 trace；交付物 `#4`/`R4`（从 gap 升为 `B 可试点`）。

## E-38

- **承重数/条件**：双开源 SHACL 引擎对照：`rdflib-pyshacl`（`df57bd4`，`admitted`）与 `TopQuadrant/shacl`（`6687b48`，`admitted`，Jena ARQ）在 `focusNodes.isEmpty()` 时均跳过约束；`TopQuadrant/shacl` 在 `produceFailuresMode` 生成 `DASH.FailureResult` 不进 `updateConforms()` 扫描（`ValidationEngine.java:430-445, 546-560`），存在失败仍返 `sh:conforms=true`（test 均未跑）。生成验收层面：`NL2SHACL-Bench`（ISWC 2026，`probation`，6 域 234 条 × 4 前沿 LLM）语法/元规范达 `86.8%–100%`，但仍普遍幻觉 `sh:condition/sh:if/sh:then`、吞掉逆路径/逻辑或并写偏 `sh:targetClass`（单靠正例抽样 ASER 测不出目标写错与过约束）。语义校验层面：`HRKG-HD`（ACL 2026 Findings，`probation`）LHD 均长 `644` tok / `LDS 29.39` / 长依赖密度 `0.60`，句级 `72.4 F1 / 74.3 ACC`、篇级 `66.1 / 68.0`、高长依赖子集篇级 `77.5 / 79.4`（vs GCA `67.2 / 69.4`），去 RGAT 篇级跌至 `48.2`，单样本 `1+5` 深模型采样算力高；叠加 `Trust LLM Judges (2609.12002)`（`probation`）证实 LLM 绝对打分对强模型错案呈能力依赖放水（`r=0.83–0.98`，GPT-5 自宽容 `82%–100%`，5 异构裁判多数投票仍留 `20.7%–44.9%` FPR）及 12 周难度漂移。
- **digest 节**：[pySHACL §3–§5](../00_src/open-source/rdflib-pyshacl/digest.md) · [TopQuadrant/shacl §3–§6](../00_src/open-source/topquadrant-shacl/digest.md) · [NL2SHACL-Bench §4](../00_src/papers/2608.07530-nl2shacl-bench/digest.md) · [HRKG-HD 卡](../00_src/conferences/acl-2026-hrkg-hd/acl-2026-hrkg-hd.card.md) · [Trust LLM Judges §4](../00_src/papers/2609.12002-trust-llm-judges/digest.md)
- **不能证明**：低延迟在线全量语义判定可无脑替代人工；静态读码等同通过全部测试套件。
- **适用**：02 checker；交付物 `#5`/`R5`（从 gap 升为 `B 可试点`）。

## E-39

- **承重数/条件**：① `Cordon`（EuroSys 2027，`admitted`，4 机构，14.4 KLOC 运行时）任务级语义事务（派生血缘 + Shadow-State + Effect Outbox）在 45 个跨 6 域风险流上提交前拦下 `45/45`（单点适配器 `14/45`、明文 `0/45`），去审批等待均耗时 `-24.6%–27.9%`、token `-23.6%–28.4%`（STX 控制面占去等待耗时 `22.2%–23.4%`），本地确定性回滚中位 `4.17ms` / 残留差异 `0` / 续跑 `15/15`（vs `git restore/reset` 残留 73 项 `0/15`、`git reset+clean` 因文件权限漂移 `12/15`），`τ-bench` `90.0% vs 87.5%`、`Terminal-Bench` `100% vs 100%`；② `KAIROS`（`admitted`，开源 `UzL-ITS/Kairos`）OS/HTTP 边界延迟提交使 AgentDojo GPT-4.1 `ASR` `47.0%→2.7%`（Banking/Workspace `0%`，`Ub 85.1%` / `U 69.5%` / `NRP 82.8`）；禁用 hold 使 `Ub` 跌至 `42.7%`；AgentDyn GPT-4o `37.8%→1.7%`（**`1` hold `90%` → `>=2` holds `62%`**）；AutoDojo `52.4%→8.8%`；`83%` 良性/`72%` 攻击走确定性快路径（FS `9.62ms`/轮、HTTP `1.15ms`/req），明确不防编码混淆外传；③ `Guarded Commits`（`probation`）`999/999` DAG 与 `252,386/252,386` 含构件回放一致（`W-Tran` 总体分歧 `10.6%`、条件 `42%–63%`，原生凭证明细 `0%`）；开源 `oxigraph`（`78734be`）单 writer ACID、`altk-evolve`（`2c28547`，`probation`）`PreparedWrites` SHA-256 收据与 `reconcile_decisions` 和解（`_authorize` 同进程可绕过）。
- **digest 节**：[Cordon §4–§5](../00_src/papers/2606.17573-cordon-semantic-transactions/digest.md#4-结果数字与条件) · [KAIROS §4–§5](../00_src/papers/2610.18457-kairos/digest.md) · [Guarded Commits §4–§5](../00_src/papers/2610.00037-guarded-commits/digest.md) · [Oxigraph §3–§6](../00_src/open-source/oxigraph-oxigraph/digest.md) · [altk-evolve §3–§6](../00_src/open-source/agenttoolkit-altk-evolve/digest.md)
- **不能证明**：覆盖未受管黑盒插件或任意加密/隐写外传；超大 monorepo 全量拷贝影子层无延迟退化；真实企业生产多并发写延迟分布。
- **适用**：01 commit-gate；04 memory 落盘一致性；交付物 `#13`/`R9`（双 `admitted` 锚巩固 `B 可试点`）。

## E-40

- **承重数/条件**：① `StepSafe`（`admitted`，开源 `StepSafe-4B/8B`）5 安全基准：`4B` `Acc 76.5 / mF1 76.5 / ASR 27.6 / Util 80.0 / J 53.0`，`8B` `77.2 / 77.2 / 21.7 / 74.8 / 54.4`（vs `StepGuard-4B 46.2`、`Qwen3-8B 35.9`、`Claude Sonnet 5 64.0`、`GPT-5.6 Sol 66.6`）；**`StepSafe-8B`** 在 `1,260` 条不安全轨迹中精准在危害步 `h` 介入率 `29.3%`（vs SafePred `22.1%`），**`10.9%` 危害轨迹完全漏检**；评估基于离线前缀截断（`thinking ≤2048`）。② `SafeMCP`（ACL 2026 Main，`admitted`，`execution_form: none`）以三阶段训练的 `Qwen3-8B` 学习型世界模型在 MCP `tools/list` 层动态裁剪暴露工具，在 ToolEmu 模拟中将 GPT-4o 安全分由 `0.42→0.99`、总 API 费由 `\$2.42→\$1.50`（`-38.0%`，护栏开销 `<1.5%`）、AgentHarm Benign Over-Block `0.01`，但非符号契约且仅测模拟工具，Claude-3.5 效用从 `0.54` 降至 `0.42`（`-12pp`）。与 E-34（MFOTL `52.4%` 提前报警、R-Judge `23.6%`）及 E-35（`9.8–65.7%` 越权）互补。
- **digest 节**：[StepSafe §4–§5](../00_src/papers/2610.20960-stepsafe/digest.md) · [SafeMCP §4–§5](../00_src/papers/2606.01991-safemcp/digest.md) · [Formal RV §4](../00_src/papers/2610.09793-formal-rv-agents/digest.md) · [Refusal Transfer §4](../00_src/papers/2610.28982-refusal-transfer/digest.md)
- **不能证明**：神经步级预警或学习型动态工具裁剪可替代外部强类型确定性动作闸门；在线串联 Cedar/MFOTL 的联合端到端延迟。
- **适用**：01 action-gate；交付物 `#8`/`R6` 协同补强。

## E-41

- **承重数/条件**：`oxigraph`（`78734be`，`admitted`）`Store::snapshot()` (`store.rs:349-361`) 提供无锁一致性读快照 + `start_transaction()→commit()` (`406-410, 1318`) 单 writer 序列化；`SLB`（E-07/E-09，`admitted`）`85%` traces 含推理复述、`163/1,791` 程序继承轨迹答案（错答 `0/19` 救回）；`altk-evolve`（`probation`）`reconcile_decisions` 拦 `entity_type` 改写/伪造来源及 `legal_hold` 覆写（原纯概念文 `2610.06255` 已于 2026-11-28 因 0 实验淘汰移出）。
- **digest 节**：[Oxigraph §3–§6](../00_src/open-source/oxigraph-oxigraph/digest.md) · [SLB §4](../00_src/papers/2611.02395-solver-like-behavior/digest.md) · [altk-evolve §3–§6](../00_src/open-source/agenttoolkit-altk-evolve/digest.md)
- **不能证明**：跨 `N` 次端到端重放的模型输出一致率或确定性闸门线上吞吐开销曲线（保持 `C 只能设计`）。
- **适用**：04 determinism；交付物 `#14`。

## E-42

- **承重数/条件**：① MartinFowler / Naresh Jain（`2026-10-13`, `admitted (probation)`, 10 Docker runs/arm × 178 验收项）：`GPT-6 Sol` 无护栏 `1.08M` tok / `2.9×` 耗时差 / `~\$0.406` / `10/10` vs 加护栏 `11.33M` tok（**`10.5×`**）/ `~\$2.679`（`6.6×`）/ `10/10`；`GPT-6 Luna` 无护栏 `5.86M` tok / `~\$0.086` / `3/10` vs 加护栏 `22.93M` tok / `~\$0.273` / **`10/10`**（比无护栏 Sol 省 **`33%`**，未计先期契约编写工时）；② `2609.20804`（`admitted`, 4 机构, SWE-Bench 500 题 + Terminal-Bench 89 题 × 4 模型 × 176 设置）：托管上下文相对 T0 增益随 32k→128k 由 `+35.7pp` 缩至 `+2.7pp`（同步 T0 爆窗 `78.7%→8.7%`），`T4` 7/8 面板成本最低，无损召回 `recall_event` 在 `56.3%` 设置零调用（T2 vs T1 `-0.36pp`）；规划在 30B 提 SWE `+11.6pp`（未编辑中止 `68.6%→27.8%`）而在 550B/Mistral 省 SWE 费 `30%`/`32%`；动作空间在 30B 预定义工具 `+15.0pp`，550B `bash-only` 反胜 `+3.6pp`/省费 `53%`，Mistral SWE 需工具 `+23.2pp` 而 TB 偏 `bash-only` `+6.7pp`；③ Stripe Evals（`2026-11-19`, `admitted (probation)`, 69 场景 × 14 模型×Harness × 2 轮 × 2 臂 = 3,864 次运行，`stripe/forge`）：全代理均值标准分 **`78.1%`** vs 严格全过率 **`29.4%`**；挂 MCP 插件全线提分 `+2.7%`–`+7.9%`、过时参数 `7%→1.3%`、网搜 `-96%`、写测试行 `-40%`，但工具调用跨模型反向分化（`Fable 5.1` `+53%`、`Gemini 4 Argon` `+80%` 且费用 `\$1.64→\$3.86` vs `Gemini 3.8 Flash` `-26%`、`Fable 5.2` 费用 `\$5.76→\$5.35`）；④ IEEE SCAM 2026 `2606.15828`（`admitted`, 100 OSS 仓）：**`91/100`** 含异味，`Lint Leakage` `62`（93% 精确率）、`Context Bloat` `42`、`Skill Leakage` `35`、`Conflicting` `28`（57%）；⑤ `SWE-Explore` `2606.07297`（`admitted`, 848 issues / 203 仓 / 10 语言）：`HitFile 64.0–68.2%` vs `Rec_l 14.0–18.5%`，`CtxEff r=+0.950`，`α=50→75%` 跃升（漏核心证据比适量冗余伤更大）。
- **digest 节**：[MartinFowler 卡](../00_src/engineering/martinfowler-are-harnesses-worth-the-cost-2026/martinfowler-are-harnesses-worth-the-cost-2026.card.md) · [Harness Design §4](../00_src/papers/2609.20804-harness-design-coding-agents/digest.md#4-结果数字与条件) · [Stripe Evals 卡](../00_src/engineering/stripe-integration-evals-2026/stripe-integration-evals-2026.card.md) · [AGENTS.md Smells §4](../00_src/papers/2606.15828-agents-md-smells/digest.md#4-结果数字与条件) · [SWE-Explore §4](../00_src/papers/2606.07297-swe-explore/digest.md#4-结果数字与条件)
- **不能证明**：棕地遗留仓先期契约改造成本；闭源前沿模型上的精确部件交叉点（`2609.20804` 仅开源权重单 run）；Stripe 静态规格打分等同运行时执行正确（未做沙盒执行且剔除 45 分钟超时）；`2606.15828` 未测端到端任务分差；`SWE-Explore` 为受限行预算验证；OWL 本体增益。
- **适用**：01 boundaries/economics；02 R1/R2/evaluation；03 measurement & context；06 feasibility。

## E-43

- **承重数/条件**：Anthropic Engineering / Lance Martin（`2026-11-06`, `admitted (probation)`）：① Pokémon Red ~10k 步 Sonnet 3.7 建 **`413` 文件 / `225` 目录**（连续 17 步零动作仅理文件）获 `1` 徽章 vs Fable 5 仅 `9` 文件/`2` 目录+`global.md` 获 `4` 徽章；Claude Code 生产硬限 `MEMORY.md` 前 **`200` 行或 `25 KB`**；② CL-Bench Sonnet 4.6 读记忆 `<50%`（显式提示近翻倍），Sonnet 5 自主读 `9/10`，硬规则「只记失败」反伤 Opus 4.7/5；Mt. Moon 毒笔记致 3 次掉洞失败，离线 **Dreaming** 核对原始 transcript 修复；③ Stainless 真实大仓（~350k 文件 / ~420M tokens，25 题，128 次 dreaming）：纯 Wiki `13%→48%` < 纯 Search `53%`，**Wiki + Search `54%→61%`** 且每问省约 **`20,000` tokens**；Harvey LAB 24 题多文档并购 Wiki **`87%`** vs Search `73%`，但单文档无净增益且部分任务 Wiki 反比原文件更大；④ LAB 合同多代理共写共享表仅存 `41/57` 事实（`72%`），改一代理一独立页 + 逐字引文达 `57/57`（`100%`）。
- **digest 节**：[Anthropic Agent Memory 卡](../00_src/engineering/anthropic-components-of-agent-memory-2026/anthropic-components-of-agent-memory-2026.card.md) · [EvoMemState §4](../00_src/papers/2611.03743-evomemstate/digest.md#4-结果数字与条件) · [Same Context §4](../00_src/papers/2610.20959-same-context-data-agents/digest.md#4-结果数字与条件)
- **不能证明**：跨厂商统一通用记忆架构；超大规模多租户并发锁性能。
- **适用**：01 E6；02 R7；03 memory & context；04 memory。

## E-44

- **承重数/条件**：`SubMem`（NeurIPS 2026 E&D，`admitted`，5 校 + `Jasonya/SubMem` + 9 cites，11 底座 × 3 开源骨干 × 4 基准 × 26 指标）：① 52 个既有记忆系统 `81%` 仅 GPT、`62%` 仅 LC+LME、`21%` 报效率、`0/52` 达 `≥3B×≥3E`；② `Qwen3-32B-AWQ` 上 `M5` 双层图领跑 LoCoMo `0.683`（`E15=29.22s`）/ `LME-S` `0.627`（`194.08s`）但比 `M2` BM25（`2.37s`/`7.31s`）慢 `11–26×`；③ `ALFWorld-unseen`（134 题）上蒸馏策略 `M7` `32.1%` > `M2` `21.6%`（exact McNemar `p=0.016`）、`M5` `23.1%`、`NoMem` `22.4%`；④ `BigCodeBench-Hard`（148 题）`M5` `15.5%/20.9%`（时延 `28.3s/45.6s`）；⑤ `M10` 全上下文 `LME-S` 崩至 `0.110–0.190`；⑥ `Mem0`/`MemGPT`/`Zep` 辅模型预算高 1–2 个数量级未入主表。
- **digest 节**：[SubMem §4–§5](../00_src/papers/2608.15008-harness-the-memory/digest.md#4-结果数字与条件)
- **不能证明**：代理向单次贪心小差值显著性；人类标注对齐（`P4` 裁判同源 `GPT-4O-MINI`）；带 ACL/SHACL 形式本体图库表现。
- **适用**：01 §4.7；02 R7；03 memory & measurement；04 memory。

## E-45

- **承重数/条件**：11 套生产编码运行时源码解剖（`2609.00006`，`admitted`，2 机构 + OpenAlex 37 cites，约 400 万行 Python/TS/Rust + 8 套 2026-04→07 纵向 diff）：`0/11` 引入通用 agentic 框架、`0/11` 用向量嵌入检索代码、`SKILL.md` `9/11` > `MCP` `8/11`、`ACP` `6/11`（演化出托管它家 harness 角色）；90 天 diff 证实策略从 prompt 迁入结构化配置、`verify-on-stop` 与 `syntax-aware` 命令权限；`OpenCode` 约 3/5 非测试源码在 UI/客户端。
- **digest 节**：[11-System Study §4–§5](../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md#4-结果数字与条件)
- **不能证明**：跨系统统一准确率排名；`Claude Code` 官方 2026-07 源码（表格反映 2026-03 流传快照）；非代码知识库无需向量检索。
- **适用**：01 boundaries；02 R0；03 context & execution-forms；10 生态侧注。

## E-46

- **承重数/条件**：`OntologyBench`（`2612.10226`，`probation`，HKUST+HKBU + GitHub/HF，109 企业单元 × 三层 Apache Ossie gold，1,308 构建 + 9,641 求解）：① gold 在 5 组求解器上全线显著 `+8.2..+13.2pp`（`CC+DS` 省时 `-17.1%`、输出 token `-21.1%`）；② 自动 `self` 本体客观最高 `0.588`、下游 `0/5` 显著且 `Codex+GPT-6.1-sol` 跌 `-2.4pp`（`gold−self` `+8.1..+10.9pp`）；③ 通用编码代理 `0.588/0.571` 全面胜专用构建器 `Auto Ontology 0.258` / `OGDA 0.303`；④ 发布门槛：`T1 < 0.50` 伤强模型、`Join 精度 < 0.80` 全域退化；⑤ `T3` 修复训练集最高 `+8.5pp*` 但 held-out `0/9` 显著（噪声带 `±4.4pp`，仍落后 gold `6.7–11.4pp`）。辅锚：`NL2SHACL-Bench`（`05-L11/12` `probation`）、`IndusSpec-KG`（`05-L13` `probation`）、`CASTON`（`admitted`）。
- **digest 节**：[OntologyBench §4–§5](../00_src/papers/2612.10226-ontologybench/digest.md#4-结果数字与条件) · [NL2SHACL §4](../00_src/papers/2608.07530-nl2shacl-bench/digest.md#4-结果数字与条件) · [IndusSpec 卡](../00_src/conferences/emnlp-2026-indusspec-kg/emnlp-2026-indusspec-kg.card.md) · [CASTON §4](../00_src/papers/2610.21466-caston-refinement/digest.md#4-结果数字与条件)
- **不能证明**：全周期人工建库与维护人月成本；Apache Ossie 已定稿（仍为 `0.3.0.dev0 DRAFT`）；无置信度校准时自动本体零负迁移。
- **适用**：01 §4.1/4.2；02 R0/R10/R11；03 measurement & context；05 generation/refinement。

## 维护

1. 新增一条承重 E：先有 digest 节，再加本页；没有节就写 `gap`。
2. 改数：先改 digest/E，再改本页；本页不产生数。
3. 交付物引 E 时，优先「E-xx + 本页锚」，不要只写 E-xx；EXP-004 显示只写 E 行时 strict support 只有 5/20。
