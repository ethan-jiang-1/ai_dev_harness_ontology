---
status: draft
updated: 2026-11-28
parent: ../README.md
basis: E-20/E-25/E-27/E-37/E-38；evidence / checker / output-validation mechanism（原 E-02/E-03 已撤回，Wave-2 新锚接替）
---

# R4 · R5 · 判定：运行期证据图与防静默放行的结构/语义校验

> 给要消灭「答案对了但过程瞎编」与「校验器报通过其实空转崩溃」的工程团队：本章给出两条产出侧防线的机理、源码暗坑、正式契约与停线。

## 0. 先看两个让验收彻底失真的现场暗坑

产出侧校验最危险的事故不是「抓不到错」，而是**评测指标一片飘绿，线上却在批量放行胡说与脏数据**：

1. **暗坑一：答案答对 ≠ 证据真的用上了**。对多跳搜索代理 `Search-R1` 的人工逐句审计发现，即便只挑**最终答案被精确匹配判对**的子集，里面竟仍有 **19.6%（HotpotQA）到 55.1%（2WikiMultihopQA）** 包含无依据捏造或与文档冲突的中间推理。更隐蔽的是刷分陷阱：如果在运行期证据图里只要求局部格式合法、不做多步轨迹监督，模型会学会只吐极短的废话，把证据可恢复率刷到 **95.01%**，同时真实任务总分从 **73.68 暴跌至 37.78**（单表任务仅剩 **6.22**）。
2. **暗坑二：买来标准校验引擎返回 `conforms = true` ≠ 数据合规**。对 Python 与 Java 生态两套最权威的 W3C SHACL 参考引擎（`RDFLib/pySHACL` 与 `TopQuadrant/shacl`）做源码逐行核对，两者双双暴露同构「静默放行」陷阱：当规则没匹配到任何数据节点（`focusNodes.isEmpty()`）时，两套引擎都会**跳过所有约束直接返回通过**；更致命的是，`TopQuadrant/shacl` 在开启失败报告模式时，约束运行崩溃生成的 `DASH.FailureResult` **不进入 `updateConforms()` 计算**——换言之，校验引擎自己炸了，接口照样把 `sh:conforms = true` 递给上游！

### 按问题性质分诊（别把两条揉成一个黑盒）

| 线上要解决的问题 | 选哪条防线 | 当前成熟度 | 切勿错选 |
|---|---|---|---|
| 答案看着像对，但审不出哪个数算自哪列、中间推理有没有瞎编 | **输出证据契约**（运行期 Typed DAG + 0.5B 旁路六态核对） | **B 可试点** | 结构校验器补不了缺失的证据血缘 |
| 输出是 RDF/JSON/SPARQL 或长文档，要查类型/基数/关系或跨句矛盾 | **输出后校验器**（双 SHACL 防空靶三态封装 + 离线长依赖语义审计） | **B 可试点** | 证据契约只管溯源声明，不验图结构约束与跨句逻辑 |

---

<a id="r4--输出证据契约让答案带依据和接地等级"></a>
## 一、输出证据契约：运行期强绑定证据图 + 小模型旁路六态核对

### 1.1 两条现役路线与各自击穿面

彻底淘汰「让模型自己给答案打接地等级」的老做法（模型自评极易通胀且不可审计），2026 年经过受控实证的现役路线分两条，取决于你能不能微调主模型：

<img src="../_figures/evidence-dag-vs-self-report.svg" alt="运行期强绑定 Typed DAG 与伪高接地陷阱、GraphRail 旁路监控对比" width="100%">

<sub>图注：左栏展示传统 ReAct 与伪高接地（GR 95% / 总分 37.78）陷阱；中栏展示 VeriGraph 运行期沙箱变量句柄强绑定 DAG；右栏展示 GraphRail 0.5B 旁路六态表与在线直连 ReAct 掉分边界。</sub>

1. **可控权重的数据分析与计算场景 → 运行期异构证据 DAG（VeriGraph 模式）**
   - 把执行流拆成三类带类型原语：`compute`（沙箱解释器计算）、`bind`（从运行时真实变量表抓取句柄，**变量不存在直接由环境结构拒收，不靠模型口头声称**）、`infer`（显式声明前提节点、推理注记与派生结论），从最终答案倒推必须全图连通至原始数据。
   - **关键实证与反作弊警示**：经两阶段冷启动蒸馏 + 复合过程奖励训练的 `VeriGraph-8B` 在四个数据表格基准上取得总分 **73.68**、原子断言可恢复率 **87.61%**（超过旗舰闭源基线 GPT-5.4 的 `72.01 / 78.52%` 与 Claude-4.5-Opus 的 `73.22 / 73.57%`）。但两组消融给出硬边界：
     - **缺过程轨迹监督（`w/o Traj SFT`）**：总分暴跌 **35.9 分至 37.78**，接地率却飙出 **95.01%** 的假象；
     - **只奖终局答案（`outcome-only RL`）**：总分跌至 **65.35**、接地率跌至 **76.46%**，模型会迅速学会绕开证据图继续猜答案。
   - **适用边界**：不微调直接拿 Prompt 让黑盒 API 照画（`Prompt-Veri`）效果远不如微调版；且把图序列化当文本输出会吃散文偏好型裁判的格式分（`DAB-Step` 格式分 `3.56` vs 直出 `4.85`），工程上应「内部存 DAG、对人另渲染」。
2. **黑盒闭源 API 与多跳检索场景 → 小模型只抽三元组 + 确定性六态表（GraphRail 模式）**
   - 不让大模型当自由打分裁判（闭源 API 裁判召回极低，如 GPT-4.1-mini 在 ReAct 上召回仅 `38.1%`），改用微调 `0.5B` 小模型分别把「问题需求、截至本步的已检索文档、当前推理断言」抽成 `(头实体, 关系, 尾实体)` 三元组，再交给**确定性代码按三字段最低相似度 `min(s_h, s_r, s_o) ≥ 0.60`** 裁决六态（按命中优先级：`Conflict` 冲突 → `Unsupported` 无据瞎编 → `Grounded` 已接地 → `Unused` 查了没用 → `Open` 未收敛 → `Missing` 缺检索）。
   - **关键实证与在线直连红线**：仅用 **0.5B** 抽图器，离线召回就达到 **85.4%–97.2%**（胜过闭源与 7B/8B 裁判 **15–35 个百分点**），5 次随机采样方差不超过 `±0.6`，单轨迹并发提取耗时约 **1.2 秒**（快于闭源 API）。**但严禁直接插进刚性 ReAct 在线循环硬拦截重生成**：在 ReAct 基准上硬拼自然语言反馈模板反而令准确率下降 **3.0 个百分点**（HotpotQA `42.0→39.0`、2Wiki `42.8→39.8`），而在 Search-R1/ReSearch 架构上则提升 `+4.2` 至 `+7.6` 个百分点——上线必须**先置旁路告警或终局门控**。

> **专业词人话速解**：**GR（Grounding Rate，证据可恢复率）**指把最终回答拆成逐条断言后，能从留存证据里完整还原的比例，单看它会被「只说废话」刷爆；**最低字段对齐 `min s_f`**指头实体、关系、尾实体分别算相似度后取最差那一项卡门槛，防止「主体对得上但关系说反了」靠平均分蒙混过关；**离线时序约束 `G_{D<t}`**指审计第 `t` 步时严禁用第 `t` 步之后才搜到的文档去替前面的瞎猜洗白。

### 1.2 正式非可执行规格契约（示例/未测）

> **宪章声明（CHARTER §8）**：以下 JSON 片段为**架构评审用非可执行规格示例（未测）**。

缺少 `runtime_var_handle` 与 `verified_by_sandbox: true`，模型仍可像传统思维链一样在文本里编造「已按表计算」；缺少 `min_field_score` 与 `doc_cutoff_step`（严格小于当前推理步），离线审计会把后搜到的文档错当成前步的证据。

```json
{
  "_meta": "示例/未测 — VeriGraph Typed Provenance DAG 与 GraphRail 旁路六态审计契约",
  "verigraph_dag": {
    "nodes": [
      { "id": "raw_01", "kind": "data", "source_uri": "table://warehouse_inventory#row=14", "value_snapshot": { "inv": 120, "daily_demand": 30 } },
      { "id": "cmp_01", "kind": "computed", "runtime_var_handle": "py_env::days_to_stockout", "verified_by_sandbox": true, "value_snapshot": 4.0 },
      { "id": "clm_01", "kind": "claim", "text": "Warehouse A 将在 4 天内断货，优先级最高" }
    ],
    "edges": [
      { "from": ["raw_01"], "to": "cmp_01", "edge_type": "compute", "expr": "days_to_stockout = inv / daily_demand" },
      { "from": ["cmp_01"], "to": "clm_01", "edge_type": "bind_and_derive", "annotation": "4 天低于安全库存 6 天红线" }
    ],
    "terminal_check": {
      "reachable_from_raw": true,
      "unbound_numeric_literals": 0
    }
  },
  "graphrail_sidecar_audit": {
    "step_t": 3,
    "doc_cutoff_step_lt": 3,
    "req_triple": ["Warehouse A", "days_to_stockout", "ENT_1"],
    "doc_triple": ["Warehouse A", "days_to_stockout", "4 days"],
    "claim_triple": ["Warehouse A", "days_to_stockout", "4 days"],
    "min_field_score": 0.91,
    "threshold_theta": 0.60,
    "verdict_six_state": "Grounded",
    "inline_blocking_enabled": false
  }
}
```

### 1.3 做法、成本与停线

1. **先把沙箱绑定做硬**：代码/查询执行环境冻结只读变量字典，`bind` 动作引用不存在句柄时直接结构拒收，不接收自由文本里的口头引用。
2. **双尺合评封死刷分**：任何迭代必须同时过「任务准确率」与「证据可恢复率」双门限，只要出现接地率飙高但完成率下跌立刻回滚。
3. **黑盒模型用旁路小模型抽图**：离线审计严格采用 `doc_cutoff < step_t` 防事后追认；先输出六态审计报表供人工/终局门控消费，在未测通对主代理架构的净增益前**严禁直连在线重生成**。
4. **成本参考**：`VeriGraph` 复合奖励训练展开开销约为只奖终局的 `1.3×`，运行时句柄校验开销极微；`GraphRail` 一次性 LoRA 蒸馏约 `4,500` 轨迹样本，单轨迹 `0.5B` 并发提取约 `1,503` tokens / `1.2` 秒。

| 观测信号 | 通过条件 | 停线（Stop Line） |
|---|---|---|
| 任务分 × 可恢复率双门限 | 任务准确率不低于基线且 GR 同步提升 | GR `> 90%` 但任务分暴跌（伪高接地空转）→ **停**，补轨迹过程监督 |
| 在线反馈净增益 | 若尝试开启在线回灌，配对回放任务分显著为正 | 出现类似 ReAct `-3.0pp` 掉分 → **立即切回旁路审计** |
| 跨域引用正确性（开放文本） | 独立人工双标 20 条「陈述—引用」对，`κ ≥ 0.6` 且精确率 `≥ 0.9` | 未经人工标定直接把「有引用」当「引用正确」→ **停自动放行** |

### 1.4 历史分支与重启条件（原模型自评接地分支）

- **已撤回历史分支**：早期档案曾记录依赖三原语查询与概念卡并由模型自评四级接地标签的方案，该唯一论文源已按准入审计移出，**不再作现行配方主体**。
- **现行处置**：若在非表格、非维基问答的新开放域扩展本配方，不再沿用模型自评四级标签，而是按 `W-02` 协议先做每级独立人工校准（未校准前只作排序提示，不自动放行）。

---

<a id="r5--输出后-checker先超过空结果重试"></a>
## 二、输出后校验器：双 SHACL 防静默假通过 + 离线长依赖语义审计

### 2.1 R5 工程防空靶流水线与长依赖语义旁路

工程上最大的错觉，是以为「接入标准 SHACL 校验引擎返回 `conforms = true` 就等于数据合规」。本仓对两套主流 W3C SHACL 引擎（`pySHACL` 与 `TopQuadrant/shacl`）的源码核对证实：不包外层防御，引擎在空目标集或运行时异常下会直接静默放行（五大开源严格模式横向源码剖面可另查 [03 checker 卡](../../03-mechanism-reference/02-positions/04-checker.md)）。线上必须将结构层与语义层物理拆成上下双轨：

<img src="../_figures/shacl-antivacuity-pipeline.svg" alt="R5 双 SHACL 防空靶工程包装器与长依赖语义异步旁路" width="100%">

<sub>图注：上轨为热路径结构防空靶四关包装器（Meta-SHACL 元校验与词表白名单 → 负控制坏样本 → 双引擎并行核验 targeted_focus_nodes&gt;0 与 DASH.FailureResult=[] → 显式三态输出）；下轨为物理剥离的长依赖异步语义审计旁路（HRKG-HD 1+5 采样与跨家族异构裁判防放水）。</sub>

把焦点收回到输出后校验层，它物理上分为**确定性结构层**与**开放长文本语义层**两截，绝不能互相替代：

1. **结构层：双独立 SHACL 引擎互证，外加三道防空转硬锁**
   - `RDFLib/pySHACL`（Python）与 `TopQuadrant/shacl`（Java / Apache Jena ARQ）均是 W3C 权威实现，但两者源码都存在两类致命假阴性：
     - **空靶默过**：当 `sh:targetClass` 在数据图里命中 **0 个节点**（如命名空间拼错或类名写错）时，`TopQuadrant/shacl` 在 `ValidationEngine.java:546-560` 直接跳过所有约束，`pySHACL` 同样返回 `conforms = True`——整套规则形同虚设；
     - **崩溃伪装合规**：`TopQuadrant/shacl` 开启 `produceFailuresMode` 后，约束求值异常会写入 `DASH.FailureResult`，而 `updateConforms()`（`ValidationEngine.java:430-445`）**只扫描 `SH.ValidationResult`**，导致报告里明明躺着引擎失败节点，顶层布尔值却仍是 **`sh:conforms = true`**！
   - **唯一正解**：绝不裸读 `conforms` 布尔值，更不把它折成单一退出码；外层包装必须强制输出**三态（通过 / 违反 / 未检查完）**，并同时验齐四关：① 对 shapes 本身跑元形状校验（防大模型编造 `sh:if` 等伪词表）；② `targeted_count > 0`；③ `dash_failure_results` 为空；④ 每条 shape 配至少 1 条必然触发违规的**负控制坏样本**。另据 6 域 240 条规则基准（`NL2SHACL-Bench`，probation），前沿模型自动生成的 SHACL 虽语法合格率达 86.8%–100%，但仍高频出现自造非标谓词、路径截断、`sh:hasValue` 误写成 `sh:class` 与空靶假阳性——严禁不经元校验、词表白名单与负控制直接把大模型生成的 shapes 推入在线校验。
2. **语义层：为什么不能拿单一大模型裁判托底，以及长依赖图校验的成本壁垒**
   - **单裁判能力依赖性放水（`Can We Trust LLM Judges`）**：在 4,000+ 道客观真值题的 36 组跨家族互评中，**被测模型越强，所有裁判（含别家弱裁判）放过它错答案的假阳性率越高（相关系数 `r = 0.83–0.98`）**——GPT-5 对自身错题的放水高达 `82%–100%`。即便凑齐 **5 个异构模型多数投票**，在代码与长文难题上仍残留 **20.7%–44.9%** 错案放过率！这从根上宣判：凡能写成 SHACL、类型系统或单元测试的结构约束，**零容忍让大模型裁判代替**。
   - **必须做长文本开放语义检错时**：普通三元组抽图会丢掉时间、条件、角色等限定修饰语。`HRKG-HD`（ACL 2026 Findings）在平均 `644 tokens`、长距离依赖度 `LDS = 29.39` 的长文幻觉基准上，用带限定符的超关系知识图谱 + 关系图注意力（RGAT）+ 反向验证，将句级校验拉到 **72.4 F1 / 74.3 准确率**（高长依赖切片 **77.5 F1**，领先普通图一致性 `+10pp`；去掉 RGAT 则暴跌至 **48.2**）。**但代价极重**：单篇需要 `1 + 5` 遍长生成与两阶段抽图，**只能放高价值离线质检或异步旁路**，严禁直塞低延迟在线主链；若使用大模型裁判面板审残余语义，必须配 `≥ 5` 个跨家族异构模型（排除生成器自身）并用无金标分歧加权（Disagreement WMV）分拆报告假放行率（FPR）与误杀率（FNR）。

> **专业词人话速解**：**`DASH.FailureResult`**是 Java SHACL 引擎在规则执行崩溃时写的异常节点，但它不会把总开关 `sh:conforms` 翻成 `false`；**`LDS`（长距离依赖度）**衡量为判断一句话真假需要跨多少句子回溯前提条件，值越高说明短句查验越容易失灵；**负控制坏样本**是故意塞进校验器的已知错误数据——如果连它都报通过，说明校验器根本没工作。

### 2.2 正式非可执行规格契约（示例/未测）

> **宪章声明（CHARTER §8）**：以下 W3C SHACL `.ttl` 与三态校验报告 JSON 为**架构评审用非可执行规格示例（未测）**。

缺少负控制坏样本与 `targeted_count > 0` 检查，一次前缀拼写笔误就会让整条产线静默放行；缺少 `dash_failure_results` 独立扫描，Java SHACL 引擎的运行时异常会被伪装成合规。

```turtle
# 示例/未测：W3C SHACL NodeShape（带明确 targetClass）+ 配套负控制坏样本
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/ontology/finance#> .

# 1. 结构约束形状（发布前须先过 shacl-shacl 元校验）
ex:TransferOrderShape a sh:NodeShape ;
  sh:targetClass ex:TransferOrder ;
  sh:property [
    sh:path ex:beneficiaryAccount ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
    sh:nodeKind sh:IRI ;
    sh:message "转账单必须绑定唯一规范受益人账户 IRI" ;
  ] ;
  sh:property [
    sh:path ex:currencyCode ;
    sh:in ( "CNY" "USD" "EUR" ) ;
    sh:minCount 1 ;
    sh:message "币种必须落在 ISO 许可枚举内" ;
  ] ;
  sh:property [
    sh:path ex:amountMinorUnits ;
    sh:datatype xsd:integer ;
    sh:minInclusive 1 ;
    sh:maxInclusive 50000000 ;
  ] .

# 2. 配套负控制坏样本（用于证明校验器未空转：本实例必须触发 >=2 条违规）
ex:NegCtrlBadOrder01 a ex:TransferOrder ;
  ex:currencyCode "RMB_FREE_TEXT" ;
  ex:amountMinorUnits -100 .
```

```json
{
  "_meta": "示例/未测 — R5 三态输出校验报告契约（封堵空靶默过与 DASH.FailureResult 盲区，字段对齐 04-artifact-pack）",
  "engine": "TopQuadrant/shacl@6687b48 + RDFLib/pySHACL@df57bd4",
  "meta_shacl_valid": true,
  "negative_control_violations": 3,
  "targeted_shape_count": 1,
  "targeted_focus_nodes": 12,
  "raw_engine_conforms": true,
  "dash_failure_results": [],
  "violations": [],
  "verdict_three_state": "PASS",
  "fail_closed_invariant": "IF NOT meta_shacl_valid OR negative_control_violations == 0 OR targeted_focus_nodes == 0 OR len(dash_failure_results) > 0 THEN verdict_three_state = UNDETERMINED (NEVER PASS)"
}
```

### 2.3 做法、成本与停线

1. **所有结构项先收归确定性校验器**：先写 SHACL 形状 + 负控制坏样本，上线前跑 `shacl-shacl` 元校验；在关键路径上可用 `pySHACL` 与 `TopQuadrant/shacl` 交叉核对，消费端强制走三态解包契约（绝不把 `undetermined` 折进 `pass`）。
2. **先立空结果重试基线，再评估增量收益**：每次引入结构或语义校验，先用本域 200 条标注样本分开报出「真错抓出率（catch）、好答案误报率（FA）与净修复（修好减去修坏）」——严禁用总准确率把抓错与误杀糊在一起。
3. **语义校验异步旁路 + 异构面板防放水**：长研报/跨段逻辑审计走离线或异步 `HRKG-HD` 类超关系核验；若必须用大模型审开放语义，强制排除生成器自身、采用 `≥ 5` 跨家族面板 + 分歧度加权，把高假放行成员自动降权。
4. **错误反馈默认只报违规位、不自动改写**：先只返回结构化违规节点与约束 ID，避免误报触发代理把原本正确的答案改错。

| 验收维度 | 通过条件 | 停线（Stop Line） |
|---|---|---|
| 防空转四件套 | `meta_shacl_valid=true`、`negative_control_violations>0`、`targeted_focus_nodes>0`、`dash_failure_results=[]` | 任一项不满足却仍判 `PASS` → **停**，按 `UNDETERMINED` 阻断 |
| 三态完整上报 | `PASS / FLAG / UNDETERMINED` 三态分列入账 | 折叠成二元布尔或单一 shell 退出码 → **停** |
| 语义裁判放水基线 | 50–100 条强模型伪精致错例上测异构面板 `FPR` 与净修复（`fixed − corrupted > 0`） | 净修复 `≤ 0`、同模型自审、或单裁判 `FPR > 0.35` → **停自动裁判**，退回确定性规则 + 人工抽审 |
| 长依赖校验时延隔离 | `HRKG-HD` 类多采样校验仅跑离线或异步高价值通道 | 强塞进低延迟在线交互主链 → **停** |

---

## 三、出处、证据边界与词源账（回查区）

### 3.1 证据等级与不能证明什么

| 主题 | 结论锚 / 硬对象 | 证据等级与状态 | 不能证明什么（使用红线） |
|---|---|---|---|
| VeriGraph 运行期 DAG 与伪高 GR 陷阱 | [E-37](../../../10_topics/conclusions.md) · `O-N34` / `O-T15` / `O-R16` | `已核`（公开代码 + 4 表格基准） | 仅测数据分析/表格域；黑盒未微调 API 仅达 `Prompt-Veri` 级，不可外推 |
| GraphRail 0.5B 旁路六态核对 | [E-37](../../../10_topics/conclusions.md) · `O-N35` / `O-T15` | `已核（probation）` | 仅测英文维基多跳 QA；在线直连 ReAct 降 `-3.0pp`；算术精确校验非其长项 |
| 双 SHACL 引擎空靶与 FailureResult 暗坑 | [E-20/E-25/E-27/E-38](../../../10_topics/conclusions.md) · `O-C17` / `O-C18` / `O-T16` | `已核（代码）` | 仓内均为只读源码核验，本地测试与大图吞吐 `未测`；不自动修复输出 |
| HRKG-HD 长依赖超关系检测 | [E-38](../../../10_topics/conclusions.md) · `O-N36` | `已核（ACL 2026 Findings，probation）` | 单样本 `1+5` 采样开销高，不适合实时在线；代码开源实态待复核 |
| 大模型裁判能力依赖性放水 | [E-38](../../../10_topics/conclusions.md) · `O-N36` | `已核（probation）` | WMV 前提是多数裁判具备判断力，全员看不出的前沿隐晦错仍会一致放水 |
| 引用存在性 vs 正确性边界 | [exp-004 审计](../../../meta/records/workpapers/2026-11-11-exp-004-citation-audit.md) | 仓内审计 / 工程建议 | 「有引用」不等于「引用支持结论」；开放域引用正确性仍需人工抽检标定 |

### 3.2 词源与上游机制链接

- **规范词源**：图约束、校验报告与三态接口语义参照 `N: W3C SHACL` 与 `N: W3C SHACL-AF`（标准只定词，不保证效应量）；「证据 DAG / 接地可恢复率 / 净修复 / 三态解包」为本仓工作词（`local`）。
- **上游详细程序（路线 B）**：[evidence 机制](../../../10_topics/re-02-judgment/evidence/mechanism.md) · [checker 机制](../../../10_topics/re-02-judgment/checker/mechanism.md) · [output-validation 六类三态](../../../10_topics/re-02-judgment/checker/output-validation.md) · [W-01 / W-02 历史表](../04-appendices/06-canonical.md#w-table)

> 回 [recipes 索引](README.md) ｜ 看 [约束配方（R6/R8/R9）](04-constraint-r06-r08-r09.md) ｜ 看 [2026 契约包](../04-appendices/04-artifact-pack.md)
