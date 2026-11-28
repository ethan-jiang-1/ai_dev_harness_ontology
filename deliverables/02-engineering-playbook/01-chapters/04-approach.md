---
status: draft
updated: 2026-11-28
parent: ../README.md
---

# 4. 方法总览：参考架构、配方选型与开源避坑账

> 本章先用一张端到端参考架构图和三条典型业务路线帮你 2 分钟选准配方，再给门禁推进节奏，最后把十三条配方全表与十三个活跃开源项目的源码避坑核对留在文末方便架构评审随查。

## 4.1 端到端参考架构（按需装配，不强制全选）

<img src="../_figures/reference-architecture.svg" alt="02 端到端参考架构：按需装配单一接缝" width="100%">

<sub>图注：每个箭头都必须落成显式数据契约（逐接口字段见 [01-interfaces](../04-appendices/01-interfaces.md)）；离线 CI 校验、只读查询重写与超 40 步离线排障（AgentDebugX）均物理剥离在主实时回路之外。</sub>

### 三条最常见的起步路线（按你的业务对号入座）

| 你的业务场景 | 第一步先做什么 | 达标后再加什么 | 千万别干的事 |
|---|---|---|---|
| **工业设备与运维问答** | 准入体检（R0）→ 薄点位语义（R1） | 薄层还不够再加受控投影（R2）与双 SHACL（R5） | 一上来造整座本体塔，或直接放开写回 |
| **受监管工程与合规核算** | 准入体检（R0）→ 离线 CI 校验（R10）+ 人工签核链 | 补齐外部求解器与本域校准集 | 只靠文本投影不接求解器与人工签核 |
| **跨期客户与主数据治理** | 准入体检（R0）→ 实体注册表与双层状态（R7） | 高危合并接进程外延迟提交旁路（R9） | 允许记忆引擎无审批自动合并主数据 |

## 4.2 按门禁推进的三阶段路线（看证据过门，不看日历硬切）

工程推进以**数据、标注与演练达标**为切换条件，绝不因为「排期到了第几周」就跳过校准硬上线：

| 阶段 | 核心动作 | 必交产物 | 放行到下一阶段的硬门槛 |
|---|---|---|---|
| **阶段 0：准入与基线** | 过完四项准入体检；搭按次账本（token、时延、拦截、审批、回滚）；跑通无本体对照基线 | 体检报告、账本字段表、≥5 次重复基线噪声地板 | 四项体检无未决项；基线分布与噪声带可复算 |
| **阶段 1：单接缝旁路试跑** | 对齐薄点位语义，只挑一条与主事故绑定的配方开旁路模式，不开启硬阻断 | 旁路回放日志、误拦与漏检初标、人时开销记录 | 样本量过本域最低门槛（如 100 条拦截标注或命中率置信下界），净收益不被均值掩盖 |
| **阶段 2：扩样核停线与演练** | 扩样标注非对称代价，**现场演练一次真实回滚与降级开关**，形成准入/止损纪要 | 准入评审纪要、已演练回滚记录、审批具名责任人清单 | 误拦/误挂起/延迟全在停线内；任一红线击穿即止损回退 |

**配套运维章**：[01-ledger](../03-operations/01-ledger.md) · [02-evaluation](../03-operations/02-evaluation.md) · [03-cost](../03-operations/03-cost.md) · [04-rollout](../03-operations/04-rollout.md) · [05-domains](../03-operations/05-domains.md)

---

<a id="4-九条工程做法r1r9"></a>
<a id="4-十二条工程做法r0r12"></a>
<a id="31-十二条工程做法r0r12"></a>
## 4.3 深入：全套配方总表（R0 准入体检 + 12 条工程配方 R1–R12，共 13 条）

完整十字段配方见 [`02-recipes/`](../02-recipes/README.md)，每条配方与上游证据的逐条映射见 [02-traceability](../04-appendices/02-traceability.md)。现行盘点为 **可先落地（A）=3 / 可试点（B）=8 / 只能设计（C）=0 / 缺实证（gap）=1**（不含前置准入体检）。

| 配方 | 一句话定位 | 接缝与形态 | 主力证据 | 成熟度 | 完整配方 |
|---|---|---|---|---|---|
| **R0** | 开工前四项准入体检（命名单位、声明、覆盖、落点） | 准入前置 | E-12 / E-20 | 必做前置 | [01-readiness-r00](../02-recipes/01-readiness-r00.md) |
| **R1** | 对齐字段名、单位与质量码；薄层够用即停 | 供给 / context | E-12 | **A** | [02-knowledge-r01-r03](../02-recipes/02-knowledge-r01-r03.md#r1--点位语义先把-tag-名和单位对齐) |
| **R2** | 固定分节知识投影；弱模型补知识，强模型防停查 | 供给 / context | E-12 / E-36 | **B** | [02-knowledge-r01-r03](../02-recipes/02-knowledge-r01-r03.md#r2--知识投影文本把领域知识写成文本固定分节是工程建议) |
| **R3** | 证据编译：只买声明加逐字偏移，先算盈亏命中线 | 供给 / compiled | E-08 / E-14 | **B** | [02-knowledge-r01-r03](../02-recipes/02-knowledge-r01-r03.md#r3--证据编译只买-claim--逐字-span) |
| **R4** | 运行期类型化证据图配旁路六态核查，禁直连重生成 | 输出时 / compiled | E-37 | **B** | [03-judgment-r04-r05](../02-recipes/03-judgment-r04-r05.md#r4--输出证据契约让答案带依据和接地等级) |
| **R5** | 双 SHACL 引擎防空目标静默放行，长依赖语义走旁路 | 输出后 / engine | E-20 / E-38 | **B** | [03-judgment-r04-r05](../02-recipes/03-judgment-r04-r05.md#r5--输出后-checker先超过空结果重试) |
| **R6** | 外部 Cedar 默认拒绝 + 因果绑定 MFOTL + 步级预警 | 动作前 / compiled·engine | E-34 / E-35 / E-40 | **B**（可逆支 gap） | [04-constraint-r06-r08-r09](../02-recipes/04-constraint-r06-r08-r09.md#r6--动作前可逆性闸只在不可逆高代价弱模型时试) |
| **R7** | 实体注册表、双层状态与压缩区外锁契约，不信严格模式 | 跨轮 / compiled·engine | E-05 / E-17 / E-36 | **B** | [05-state-r07](../02-recipes/05-state-r07.md) |
| **R8** | 读路径可见性过滤或 VoID 词表校验，绝不当写授权 | read-path / engine·compiled | E-20 / E-21 / E-22 | **B**（受限） | [04-constraint-r06-r08-r09](../02-recipes/04-constraint-r06-r08-r09.md#r8--读路径过滤只做可见性不要当授权) |
| **R9** | 进程外 OS/代理延迟提交 + SHA-256 收据 + 单写者事务 | 落盘前 / compiled·engine | E-39 | **B**（受限） | [04-constraint-r06-r08-r09](../02-recipes/04-constraint-r06-r08-r09.md#r9--落盘前授权b-可试点进程外-osproxy-边界延迟提交--收据和解e-39) |
| **R10** | 离线与 CI 阶段 SHACL 门禁，强制保留未判定第三态 | 离线 / compiled | E-20 | **A** | [06-offline-obda-r10-r11](../02-recipes/06-offline-obda-r10-r11.md#r10--离线ci-shacl把没检查完做成第三态) |
| **R11** | OWL 2 QL 查询重写为原生 SQL，只读供给不作闸门 | supply / engine | E-20 | **A** | [06-offline-obda-r10-r11](../02-recipes/06-offline-obda-r10-r11.md#r11--obda-查询重写本体在查询编译时被执行) |
| **R12** | 受监管域：法规证据 + 外部求解器 + 人工签核 | 供给+输出+人 | 原源已撤回 | **gap** | [07-regulated-r12](../02-recipes/07-regulated-r12.md) |

## 4.4 深入：十三个直接施工参考开源实现——能抄什么，绝不能抄什么

全仓共完成 17 个活跃开源项目的固定 commit 只读源码核对（本表聚焦 13 个直接对接配方的核心实现；另有 OPA、Qlever、Great Expectations 与 OpenLineage 4 个配套策略/引擎参照，完整清单见 [03 执行形态表](../../03-mechanism-reference/03-across-positions/02-execution-forms.md)）。**源码可运行绝不等于机制在你的业务域有效**：

| 开源项目 | 接缝位置 | 能借鉴的设计 | 必须避开的源码陷阱 |
|---|---|---|---|
| **cedar-for-agents** | action-gate | MCP 工具强类型 Schema 导出、默认拒绝策略与差分分析 | 单步授权不管跨步数据流污点，须配时序监控与企业角色映射 |
| **rdflib-pyshacl** | checker | W3C SHACL Core/SPARQL 校验与 SHACL-SHACL 元验证 | 目标集为空时默认返回通过；默认不开推理 |
| **TopQuadrant/shacl** | checker | Jena ARQ 完整 SHACL 与 DASH 引擎 | 同存空目标跳过；失败结果节点不反转总布尔值 |
| **open-ontologies** | checker（CI） | JSON 三态输出与蕴含差异影响报告 | 仅作 CI 门非单次写授权；外壳退出码会折叠未判定态 |
| **semantica** | checker | 本体到 SHACL 的自动派生链路 | 离线 CLI 工具非在线拦截，默认关推理 |
| **oxigraph** | commit / determinism | 无锁读快照与单写者 ACID 事务提交 | 纯 RDF 事务存储，不含本体推理与业务写授权 |
| **altk-evolve**（probation） | commit / memory | SHA-256 摘要收据与实体类型/来源和解 | 授权标志仅靠 Python 约定同进程可绕过；双客户端重置会清空全局插件 |
| **openfga** | policy（通用） | 编译期 ReBAC 图类型校验（带环与深度上限） | 不解析 OWL/SHACL 公理；新版检查遇错会静默降级旧版 |
| **trustgraph** | read-path | 策略图加用户上下文契约与 SHACL-AF 过滤 | 异常默认放行、只删主语侧、缺第二独立实现 |
| **sib-swiss/sparql-llm** | read-path | 编译期 VoID 分区词表拦截幻觉前缀与谓词 | 不查业务语义方向写反；依赖端点维护 VoID 图 |
| **topoteretes/cognee** | memory | 节点级实体词表归一化与查询概念提示 | 严格模式不验边谓词与公理，也不拦原生文本进向量库 |
| **ontop** | supply | TBox 饱和与 SPARQL 到 SQL 展开重写 | 只读数据访问层，不是闸门也不校验产出 |
| **AgentDebugX** | 离线归因旁路 | 统一轨迹结构、19 类失效枚举、启发初筛加审批重跑 | 事后恢复绝不能替在线动作闸；短轨迹或顶级强模型无需多轮 |
