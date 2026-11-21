---
status: draft
updated: 2026-11-14
parent: ../README.md
---

# 01 主体：能力条目

> 六组能力合并为一页；字段统一为「一句话 / 适用 / 证据 / 边界」。完整证据回 `data/` 与 E-xx。
>
> **内码**：A/B/C/D = 可先落地 / 可试点 / 只能设计 / 反向；X1–X9 = 9 条期待；E-xx = 跨派证据。**K0–K4 是论文条件代号（非标准）**；本页用人话：原始点位 / 点位语义 / 知识投影文本；对照见 [K 页](../02-sections/92-k-ladder.md)。
>
> **词源**：SHACL / SHACL-AF 的「约束 / 规则 / 三态」有 `N: W3C SHACL / SHACL-AF`；``OWL 2 QL`` 的 profile 语义有 `N: W3C OWL 2 Profiles`；「读路径过滤 / 动作闸 / 落盘授权 / 接地」没有标准锚，标 `local`。**标准只定词，效应量仍回 E-xx。**

| 能力 | 一句话 | 判定 |
|---|---|---|
| [点位语义 / 投影 / 编译](#knowledge) | 先对齐 tag 名/单位/质量码，再决定投影/编译 | A/B/B |
| [证据契约 / checker](#judgment) | `VeriGraph`/`GraphRail`（E-37）与双 SHACL+`HRKG-HD`（E-38）补正进入受控试点 | B / B |
| [动作前外部闸门（Cedar/MFOTL + StepSafe；可逆性支仍 W-03）](#constraint) | 模型在工具模式下会越权，`StepSafe` 仍漏 `10.9%`，必须外接 Cedar/MFOTL 物理阻断；可逆性分留 W-03 | B（可逆性支 gap） |
| [跨轮身份/记忆](#state) | 先 registry，再状态 | B |
| [读路径 / 查询重写](#read-path) | 有代码，但别扩大解释 | B/A |
| [写闸试跑 / 确定性与多智能体边界](#open-gaps) | `KAIROS`/和解写闸可试点（B）；确定性组件就位（C）；多智能体=`undetermined` | B / C；多智能体=`undetermined` |

<a id="knowledge"></a>

## 3.1 点位语义：最先做，也最像「肯定没问题」

> **一句话**：先把 tag 名、单位、质量码对齐；工程上可再加别名/槽位。 ｜ **适用**：封闭域、命名/单位是主要歧义。 ｜ **证据**：E-12（单工厂/9 任务）。 ｜ **边界**：跨域、多设备未测。


同一份工业知识，把原始点位（PLC 地址 + 原始整数）换成「tag 名 + 单位 + 质量码」，避坑率相对原始点位提高 54.6 个百分点；再把塔的投影文本放进上下文，只再加 19.8 个百分点（E-12）。这是已测各层里最大的一层增益，而且不需要建整座本体塔。

**机制（解释，`推测`）**：塔有 162 节点/42 tags/9 个任务；K0 给 agent 的是 PLC 地址 + 原始整数，K1 补 tag 名、单位、质量码（N&D §3.1/§3.3）。primary trap 主要是单位/别名/槽位对不上——答案写在 45k 字符的描述记录里，失败发生在「读错了那个数」，不是「不知道」。K1 把这类失败从查找/换算降成阅读理解，所以 +54.6pp 最大、最便宜；代价是它不解决跨设备/多站点。

**为什么先做**：它便宜、可回退、失败也不会造成伤害；它还是后面所有投影/编译/checker 的地基——名字和单位不对，后面的约束都建在沙上。

> **K 是什么**：K0–K4 是 N&D 论文的实验条件编号，**不是术语，也不是行业标准**；正文用「点位语义 / 知识投影文本」。原文的 K1 只指 tag 名/单位/质量码，**不含别名/槽位**——别名/槽位对齐是本仓库的工程扩展（`推测`）。完整对照见 [K 页](../02-sections/92-k-ladder.md)。

**距离**：单工厂、9 个任务、答案基本写在文本里。换域要重测；但它仍然是当前最值得先做的一步。


<a id="projection"></a>

## 3.2 知识投影文本：能试，但别把它当约束

同一座塔，投影成文本的 pooled element score 最高（0.777 > JSON 0.717 > 查询 0.638 > 检索 0.597），但不是普适排序：GLM-5.2 的 JSON 0.900 反超文本 0.891，Qwen 的工具 0.407 低于文档检索 0.538（E-12）。投影顺序本身是有效成分：打乱句序 0.777→0.685。

**机制（解释）**：投影是把塔的 45k 字符描述记录写成文本（原文说 prose + structured blocks）；它不含 16 个推导量（及假设）——那些在塔里、不在文本里。**固定分节是工程建议，不是论文的 K2 定义**；打乱句序会掉（见上），说明顺序本身是有效成分（N&D §3.2/§4）。

**能做什么**：让模型在封闭域、操作手册型知识上「知道得对」；9B 带投影 0.737 > 750B 不带 0.672，但区间约 0.3 宽，不能当普遍规律。

**不能做什么**：投影不承担拒绝逻辑。投影里写了规则，模型仍可能忽略；硬约束必须另进 01/02。强检索 harness 下，被测量的结构化工件没有可检出的准确率增益（E-01；但 ontology 在原文是 `not measured`，不能读成「本体无用」）。

**距离**：单工厂、9 任务、45k 字符；多设备/多站点、开放域检索、需要多跳推理的场景都未测。


<a id="compilation"></a>

## 3.3 证据编译：省的是预算，不是准确率

claim–leaf（主张-证据叶子）编译在证据充分时省 91% token，不充分时反而 +1.9%，平均 −38%；准确率 neutral；PageIndex 大纲在 FRAMES 规模实测为负（E-08/E-14）。盈亏平衡是条件性的：`p_h > 2% + c/(0.929Q)`；`c=10`、`Q=1000` 时门槛约 3.12%。

**机制**：claim–leaf 把「整段阅读」换成「claim + 逐字 span」：证据充分时，模型只读叶子，token 大降；证据不充分时，还要回退检索，反而更贵。所以平均是混合，不是「平均都能省」（E-08/E-14）。

**能做什么**：语料大、重复检索多、token 是硬成本时，把「读整段」换成「读 claim + 逐字 span」。

**不能做什么**：不能拿平均 −38% 当上线依据；它不是准确率项目；证据替换用检索轮次换 token，配对子集时延约 3×（仅 7 题）。

**距离**：先量自己的 `p_h`、miss penalty、`c`、`Q`；`p_h` 的 95% CI 下界 ≤ `p_min` 就不做（100–200 问只作 smoke，判门 1,600–2,000；标定见 [compilation mechanism](../../../topics/03-knowledge/compilation/mechanism.md#p_h-calibration)）。

<a id="judgment"></a>

## 3.4 输出证据契约：**B 可试点**（运行期 Typed DAG + 旁路三元组核对，E-37）

> **补证更新（2026-11-14）**：**`E-37`（`VeriGraph` `admitted` + `GraphRail` `probation`）**接替已撤回原锚 E-03：不再依赖模型自评接地等级，而是把工具调用与原始数据绑定成运行期 Typed Provenance DAG（`bind`/`compute`/`infer`）并用过程轨迹监督；在 4 个数据表格基准上 `VeriGraph-8B` 达 Overall `73.68 / GR 87.61%`（超越 GPT-5.4 `72.01 / 78.52`），且 `w/o Traj SFT` 会呈现 Overall 跌至 `37.78` 却带 `GR 95.01%` 伪高对齐。**注意**：`GraphRail` 0.5B 分类器+6 状态表只应放旁路监控，直连在线 ReAct 阻断会让准确率降 `3.0pp`（`42.0→39.0` / `42.8→39.8`）。
>
> **一句话**：以 Typed DAG + 轨迹 SFT 产出可回溯运行期证据图，后验小核对器放旁路告警（判 **B**）。 ｜ **适用**：表格数据分析与结构化抽取/问答旁路审计；开放域长文档未跨领域复现，禁用在线直连硬拦截。

**能做什么**：① 消除「只以 EM 判对却有 `19.6%–55.1%` 推理冲突/无据」的黑箱假象（Search-R1，E-37）；② 强制所有计算与推断节点回链至源表/源文档。

**不能做什么**：不能拿 `GR 95%` 代替整体任务准确率审查；`VeriGraph` DAB-Step Format/Content `3.31/3.56` 未封顶、训练耗约 `1.3×` outcome-only；不能把 `GraphRail` 直接串入在线 ReAct 打回循环。

**距离**：跨领域（非表格/复杂长文档）运行期图生成开销与在线联合重生成不降效机制仍待多机构复现。


<a id="checker"></a>

## 3.5 输出后 checker：**B 可试点**（双 SHACL 引擎防假阴 + 语义旁路审计，E-38）

> **补证更新（2026-11-14）**：**`E-38`**以双独立 W3C SHACL 开源引擎（`rdflib-pyshacl` + `TopQuadrant/shacl`，均 `admitted`）与长依赖矛盾检测（`HRKG-HD`，ACL 2026 Findings，`probation`）接替原锚 E-02（原 W-01 旧数值仍停用）。源码对比揭露两引擎同在 `focusNodes.isEmpty()` 时跳过约束返回通过，且 `TopQuadrant/shacl` `produceFailuresMode` 产生的 `DASH.FailureResult` 不进 `updateConforms()` 计算，导致**存在失败仍返 `sh:conforms=true`**。语义层面上，长混合文本（均长 `644` tok / `LDS 29.39`）须关系图注意+逆向验证（句级 `72.4 F1 / 74.3 ACC`，去 RGAT 跌至 `48.2`），但单样本 `1+5` 采样高成本；叠加 `2609.12002` LLM Judge 非线性失稳，单大模型裁判不可托底语义硬拒。
>
> **一句话**：结构层双引擎交叉 + `targeted > 0` + `DASH.FailureResult` 二次扫描（可试点 B），复杂跨句语义校验置离线旁路高险抽检。

**能做什么**：稳定筛出结构违规同时堵死「空靶/错码静默假通过」；在离线异步批量检查长文内部跨句逻辑矛盾（不直接走在线硬阻塞）。

**不能做什么**：不能单凭 `sh:conforms=true` 放行；不能假设 LLM Judge 在低延迟在线环境下稳定不漂移；`pySHACL`/`TopQuadrant` 仓内均只读码（`未测`）。

**距离**：目标域本机测试跑通、语义校验低延轻量化与长依赖稳定校准（跟踪 `probation` 转正）。

<a id="constraint"></a>

## 3.6 动作前外部闸门（Cedar / MFOTL + `StepSafe` 预警）：B 可试点（POLAR 可逆性支仍 `W-03` gap）

> **补证更新（2026-11-14）**：**`E-35`（Refusal Transfer Failure）**证明工具模式下模型仍以 **`9.8%–65.7%`** 调用禁用工具，增强拒绝方向会先摧毁 **`82%–90%`** 良性调用；**`E-40`（`StepSafe`，`admitted`）**进一步补齐步级时机坐标：`StepSafe-8B` 精准在危害步介入仅 **`29.3%`** 且仍有 **`10.9%`** 危害轨迹全程漏检（`ASR 21.7%`）——神经步级护卫仅作进入高危参数前的人工/复核预警，物理兜底必须交 **E-34（MFOTL + `cedar-for-agents` Default-Deny + `call ∧ answer` 绑定）**。原 POLAR 可逆性分支仍留 **[W-03](../02-sections/91-canonical.md#w-01)**，CASEL（E-15）仍作非本体参照。
>
> **一句话**：把动作边界移出 Prompt 与模型权重，交由外部强类型 Schema（Cedar Default-Deny）与带因果来源绑定的时序监视器（MFOTL `MonPoly`/`VeriMon`）裁决（判 **B**）。 ｜ **适用**：含不可逆写/导出/汇款 MCP 工具且能补齐 `timestamp / approval / call↔return provenance` 三元字段的系统；内容语义欺诈（R-Judge 23.6%）需另配判定。

> **词源**：「可逆性 / 动作闸」是 `local` 本仓库工作词，没有标准锚；ODRL 2.2 / XACML 3.0 只定策略表达与判定架构（`N: W3C ODRL 2.2` / `N: OASIS XACML 3.0`），不定「可逆」。


做法是用两层本体对工具调用打可逆性分、执行前剪枝。

**机制（代码 + 解释）**：POLAR 用 Layer A（T1–T5 类型化逆关系 + curator 权重）+ Layer B（每轮从 DB/工具记录重建的状态投影），对候选动作反向搜索 undo 序列；整条序列的分数是 `min φ(u)`，一步不可逆就把整条拉到 0；低于 τ 就 veto（τ 是论文参数，源已移出，只作机制示例）。

**能做什么**：在动作不可逆、代价高、模型能力弱于域要求、域规则可被查询成事实时，做 shadow 剪枝/审批。

**不能做什么**：不能证明「结构判据有效」；不能证明「护栏总是更好」；不能覆盖合法意图主导的场景；不能证明逆执行一定成功。

**重启前先量（协议，`工程建议`）**：

| 量什么 | 怎么量 | 停 |
|---|---|---|
| 误拦 | shadow 200–500 决策；100 条 blocked 人工标 harm/授权 | 标不出 harm → 只做只读 |
| 收益 | 同轨迹配对（上/不上闸）；task success 降幅 | 降 >2pp → 停 |
| 前沿 | 报 miss–false-block 前沿，**不设单点** | 只报单点 → 不接受 |
| 状态 | Layer B 投影准确率先测 | 投影不准 → 不做硬 veto |

**距离**：false-veto 标注、同轨迹配对、能力梯度阈值都没有；旧 E-13 的六点拟合与两份通用 guardrail 材料已移出，不能再引用。X5 的 false-veto 仍是 `unknown`。

<a id="state"></a>

## 3.7 跨轮身份/记忆：能试，但先锚身份

> **一句话**：先建 registry，再谈状态；别把 `strict` 开关当公理校验。 ｜ **适用**：跨期实体、冲突/失效要保留。 ｜ **证据**：E-05/E-17/E-36（含 `cognee` 源码与 `Same Context` `probation`）。 ｜ **边界**：专有数据；`cognee strict` 不验边/公理/chunk；false merge 传播未测。


本体在记忆系统里克制到只做对齐与印证条件：alias memory 让 final-period CMR（跨期匹配率）+7.8–12.1pp（4 settings）、reattachment recall +22.5–29.0pp、human-audit CMR +9.0–16.5pp、semantic matching token −40.3%（E-05）。EvoMemState 把记忆分成 Persistent Facts + Relational State + Reasoning State：Complete Retrieval 85.6%（与最好 baseline 相当），但 Acc@complete（完整答案准确率）70.8/68.5（+11.5/+31.2）；去掉状态层掉点（E-17）。

**机制（解释，`推测`）**：跨期记忆的失败主要是实体对不上（同一设备不同 tag/别名）和状态被当成事实。registry 先给实体一个稳定 ID，再让状态挂在这个 ID 上；否则 alias/merge 会把两条历史缝错。CMR 看跨期匹配，Acc@complete 看完整答案；两者不是一回事。**所以**：先 registry，再谈内容/检索。

**能做什么**：跨会话、跨期实体知识；需要保留冲突/失效；下游判断依赖历史一致性。

**不能做什么**：不保证跨运行确定性；文本 only、需训练信号；false merge 的长期污染未测；未匹配 ≠ 关系结束。

**距离**：先建 registry，再谈内容/检索；merge precision 与 CMR 一起看；没有自动回滚。

<a id="read-path"></a>

## 3.8 读路径过滤/查询重写：有代码，但别扩大解释

> **一句话**：read-path（`trustgraph` 权限 + `sparql-llm` VoID 查询校验）/ 查询重写（`ontop`）有代码，但别扩大解释。 ｜ **适用**：读侧可见性、SPARQL 前置校验、OBDA。 ｜ **证据**：E-20/E-21/E-22（代码级）。 ｜ **边界**：`trustgraph` fail-open/只删 subject；`sparql-llm` 不防语义方向写反且运行时延 `未测`；无端到端融合压测。

> **词源**：「读路径过滤」是 `local` 工作词，没有标准锚；SHACL-AF 只定规则/扩展机制（`N: W3C SHACL-AF`），OWL 2 Profiles 只定 profile 语义（`N: W3C OWL 2 Profiles`）；「会不会拦住」是效应问题，回 E-20，不引标准。


trustgraph 在查询结果返回前跑 SHACL-AF 策略，命中 `tg-pol:blocks` 的节点，其 subject 侧三元组被删除；它是读路径 best-effort gate，不是动作前闸门：target/rule 异常时 fail-open，且只删 subject 侧（E-20）。ontop 在查询编译时做 TBox 饱和 + 查询重写，把 SPARQL 变成 SQL；它是供给层执行器，不是判定器（E-20）。

**机制（read-path）**：trustgraph 的 `PolicyFilter` 是查询结果后的 SHACL-AF 求值器；`_triple_blocked` 只查 `triple.s`，所以只删 subject 侧；target/rule 异常 → 不命中 → 放行；无策略 → passthrough。它被设计成**可用性优先的可见性过滤**，不是授权闸（trustgraph digest §3/§6）。**所以**：object 方向泄漏和 fail-open 是设计范围，不是可修的 bug；要用它做安全，必须补第二实现/两侧约束/异常注入。**反例**：`?s ex:worksFor ?o` 中 `?o` 被 block、`?s` 可见时，`_triple_blocked` 只查 `?s`，这条三元组仍返回。

**机制（OBDA）**：ontop 在查询编译时做 TBox 饱和 + 重写（rewrite → unfold → SQL）；本体不是「在运行时拦」，而是「把查询改写成 SQL」。边界可判：只支持 OWL 2 QL；需要 DL 推理/事务写入就不适合（E-20）。**所以**：OBDA 是 A（可先落地），因为边界能写成验收；它不是闸，不要拿它做授权。

**能做什么**：读侧可见性/信息屏障；OBDA（本体驱动的数据访问）式「本体+映射→SQL」的查询回答。

**不能做什么**：不能当写授权，不能当动作闸，不能证明对象方向也受控；ontop 只支持 OWL 2 QL，不做 DL 推理。

**距离**：read-path 只有 1 个独立实现；需要第二个实现才决定是否升第七时刻。

<a id="open-gaps"></a>

## 3.9 落盘写闸试跑、跨运行确定性与多智能体边界

> **一句话**：进程外延迟提交闸已进 **B 可试点**（E-39）；跨运行确定性（E-41）仍在 **C 只能设计**；多智能体共享本体仍 `undetermined`。

- **落盘前授权（commit gate；B 可试点，E-39）**：`KAIROS`（开源 `UzL-ITS/Kairos`）在 Agent 进程外 OS 文件系统 / HTTP 代理边界实现延迟提交 + 精确值来源追踪（AgentDojo GPT-4.1 `ASR 47.0%→2.7%`，AgentDyn `37.8%→1.7%`，AutoDojo `52.4%→8.8%`，`83%` 良性走确定性快路径）；配合 `oxigraph` 单 writer ACID 事务与 `altk-evolve`（`probation`）SHA-256 `PreparedWrites` 摘要和解可构造写前防线。**受限边界**：禁用 hold 致 `Ub` 跌至 `42.7%`，而 `>=2` 并发挂起令任务实用率从 `90%→62%`；精确追踪不覆编码混淆外传；`altk-evolve` `_authorize` 依赖 Python 私有约定、同进程可绕过；`Guarded Commits` 显示现行平台原生凭证明细仍 `0%`。
- **跨运行确定性（C 只能设计，E-41）**：`oxigraph` `Store::snapshot()` 锁定无锁一致读、`altk-evolve` `reconcile_decisions` 拦截非法 `entity_type`/伪造来源、`SLB`（E-07/E-09）证明形式程序 `85%` 轨迹含推理复述不能仅靠末步重放、`Controlled Variation Space` 提出 `Deterministic Envelope` 分解（纯理论 `0` 实验）；尚缺端到端多次重复运行收敛与吞吐曲线，暂留 **C**。
- **多智能体共享本体**：`00-harness` 里唯一没有对应流派的部件；缺可判定设计与证据。**这是空白，不是遗漏。**

**为什么是这些档**：
- **commit 升 B 不是 A**：有开源边界参考实现与多基准 ASR 降幅，但 `>=2` 并发 hold 实用率降及混淆外传边界阻止全域自动化。
- **确定性是 C**：组件与和解逻辑已锚定，但跨轮记忆（E-17）不是跨运行重放，缺多轮漂移实测。
- **多智能体是空白不是 C**：没有可判定设计，也没有一手证据；C 至少有机制/设计。
