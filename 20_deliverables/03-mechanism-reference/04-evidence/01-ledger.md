---
status: draft
deliverable_status: draft
updated: 2026-12-19
section: evidence-ledger
evidence: [E-01, E-02, E-03, E-04, E-05, E-06, E-07, E-08, E-09, E-10, E-11, E-12, E-13, E-14, E-15, E-16, E-17, E-18, E-19, E-20, E-21, E-22, E-23, E-24, E-25, E-27, E-33, E-34, E-35, E-36, E-37, E-38, E-39, E-40, E-41, E-42, E-43, E-44, E-45, E-46, C-03, C-04]
---

# 证据台账：每条结论支持哪个位置与边界

> 03 的每一条规范判断都必须能回查到本页；等级只有「已核 / 已核（代码）/ 推测 / 存疑」，本仓最高等级为已核（无跨企业独立复现）。标有 `probation` 的来源处于 6 个月观察期（需补第二独立信号后转正），引用时必须保留该限定。

## 1. 按位置索引

| 位置 | 现役主证据 | 边界与辅助证据 | 历史撤回（停用） |
|---|---|---|---|
| **context** | E-12（双域同向）、E-14 | E-01、E-08、E-36、E-42（AGENTS.md 异味 / SWE-Explore）、E-45（11 套生产运行时）、E-46（`probation` 物理接地） | — |
| **memory** | E-05、E-17、E-36、E-43、E-44 | E-18（probation，运行噪声） | — |
| **evidence** | **E-37**（VeriGraph + GraphRail `probation`） | E-01（强检索边界） | 原 E-03（W-02，已接替） |
| **checker** | **E-20、E-25、E-27、E-38**（双 SHACL + NL2SHACL/HRKG-HD/裁判放水 `probation`） | E-33（离线轨迹归因） | 原 E-02（W-01，已接替） |
| **action** | **E-34、E-35、E-40**（Cedar + MFOTL + 拒答失效 + StepSafe + SafeMCP） | **E-42**（非本体护栏 ROI 与严苛通过率悬崖） | 原 E-04/E-13/E-15/E-16（W-03/W-04/W-09） |
| **commit** | **E-39**（Cordon + KAIROS + Oxigraph + Guarded Commits/altk-evolve `probation`） | E-20（旧实现否定证据） | 原 Commit Boundary（W-06，已接替） |
| **read-path** | E-20、E-21（GGC `probation`）、E-22、E-23（`trustgraph` + `fluree/db`）、E-24 | — | — |
| **determinism** | **E-41**（Oxigraph + SLB + altk-evolve `probation`；多轮实证空白） | E-07、E-09、E-17、E-18 | — |

## 2. 现役主力结论逐条台账

| 编号 | 等级与准入期 | 核心结论摘要 | 支撑位置 | 绝对不能证明什么 |
|---|---|---|---|---|
| **E-01** | 已核 | 强检索框架下，摘要树、大纲、百科与实体图在 FRAMES 无准确率增益，大纲退化；原文未测本体 | context 边界 | 本体无增益 |
| **E-05** | 已核 | 本体做实体对齐与印证；注册表加别名复用使跨期 CMR +7.8–12.1pp、人工审计 CMR +9.0–16.5pp / 召回 +22.5–29.0pp、匹配 token −40.3%（`no-alias` 仍含规范 ID 回退） | memory | 跨域泛化、错合污染幅度、零对齐基线、跨运行一致 |
| **E-07 / E-09** | 已核 | 85% 形式化轨迹存在提前算答与复述，163/1,791 程序继承轨迹答复（错答 0/19 救回）；占位符减 97% 冗余 | measurement / determinism | 输出正确即推理有效 |
| **E-08 / E-14** | 已核 | 导航树在证据充分时省 91% token、不充分 +1.9%（均值 −38%），盈亏依赖命中率阈值 `p_min` | context 编译 | 无条件省钱或提准确率 |
| **E-12** | 已核（双域同向；N&D 与 `2606.03145` 均处 **probation**） | 单工厂 9 任务（5 读数+4 事故；4/9 在 K1 已触顶；修订版 rubric；κ=0.696/7 trial）薄点位语义 +54.6pp、投影 +19.8pp（打乱句序 pooled element score `0.777→0.685`）；数据库逻辑模式面向 AI 重构（`2606.03145`，2,538 题跨 4 管线 3 骨干）全组合 `+A+P+R` 全正提准最高 +4.2pp（单算子偶发 -0.1/-0.8pp） | context 供给 | 无条件跨域普适、文本永远优于结构化或工具 |
| **E-17** | 已核 | 记忆是状态非事实堆砌；关系态与推理态分离把完整检索下答对率提 +11.5/+31.2pp | memory | 无训练信号、跨模态、跨运行一致 |
| **E-18** | 已核 · **probation** | 8,640 次运行中过 hurdle 有效尝试方差 54% 来自同配置随机噪声；验证行为靠外部真值预言机（oracle 翻三倍）不靠提示（19%→22%） | measurement 噪声地板 | 本体增益、跨域常数、无真值生产工具同等翻三倍 |
| **E-19** | 推测 | 是否值得落地按位置分别算审批预算/命中阈值/薄层止损与消融，不靠笼统口号 | 横切决策规则 | 单机制定量效应 |
| **E-20** | 已核（代码） | `engine` 含多种互不等价语义；执行≠健全≠授权；外壳折叠三态；双 SHACL 引擎空靶默过 | execution-forms / checker | 全生态实现、部署误报率 |
| **E-21** | 已核 / 代码（GGC **probation**） | 读路径双机制：`sparql-llm` 编译期 VoID 拦截幻觉词表；`GGC`（probation）选择性纠错 90.23→98.33%，相对全量纠错省 45% 耗时（剩约 55%，比单跑 +10%） | read-path | 跨路线总排序、语义方向写反 |
| **E-22 / E-24** | 已核 / 代码 | 访问控制分标签/策略/执行三层不可互推；标准不自带企业角色映射；`openfga` 错降级 `v1` | read-path / policy | 端到端访问控制或零泄漏 |
| **E-23** | 已核（代码） | 读路径权限过滤已具双独立实现：`trustgraph` 只查 `triple.s`（宾语方向不删）、异常 fail-open、60s 缓存无版本；`fluree/db`（`v4.2.9`，`BUSL-1.1`）图内策略缺省默认拒绝但强绑专用账本且缺代理集成压测 | read-path 源码边界 | 读路径可授权、通用代理端到端泄漏率 |
| **E-25** | 推测 | 可消费性是 load / validate / answer 三关记录而非产物属性；`targeted=0` 必须是 undetermined 而非 pass | checker / 建用门槛 | 跨企业生产误报率（fixture 未全跑） |
| **E-27** | 推测 | 输出校验需六类（schema/cardinality/provenance/freshness/cross-field/plausibility）加三态，且每条规则配负控制防空转 | checker 设计规格 | 跨段注入实测、生产误报率 |
| **E-33** | 已核 / 代码 | `AgentDebugX` 统一轨迹 + 19 类枚举把精确步归因由 21.7%→28.8%、定向修回 13/73，增益集中 >40 步长轨迹 | 离线归因旁路 | 替代在线动作闸、自动无审批回放 |
| **E-34** | 已核 / 代码 | `cedar-for-agents` 默认拒绝 + MFOTL（70.1%/71.8% 拦截，52.4% 提前，因果配对把单行注入逃逸 94–99%→0%；单条支付规则 BFR 44.0%→24.0%，5 条通用规则合计 79.2%） | action | R-Judge 内容语义欺诈（仅 23.6%）；缺时间戳/审批基准 |
| **E-35** | 已核 | 纯对话可拒请求挂工具后仍有 9.8%–51.9%（施压 65.7%） 越权；强化提示仍漏 23%–39%；权重强拦先毁 82%–90% 良性调用 | action 物理必要性 | 策略引擎间性能排序 |
| **E-36** | 已核 / 代码（Same Context / IndusSpec-KG **probation**） | `cognee strict` 只锚节点词表不验边与公理；静态说明书诱使强模型停查（68%→31%，费 1.86×）；压缩外锁契约把死循环 9pp→6pp、调用 4.1×→3.0×、掉接地分 -6pp→<1pp；`IndusSpec-KG` 证明单加目录树反跌（0.447→0.421），作用域配规则单元才推表问答 +120.2% | memory / context | 记忆引擎内建公理验证、无差别静态注满有效 |
| **E-37** | 已核（GraphRail **probation**） | `VeriGraph` 类型化证据图+轨迹 SFT 达 73.68 / GR 87.61%（去轨迹 SFT 跌至 37.78 却呈伪高 GR 95.01%）；`GraphRail` 在 Search-R1 的 EM 判对输出（每基准 500 条人工标注子集）中抓出 19.6%–55.1% 隐性冲突，但直连 ReAct 重生成反跌 3.0pp（Search-R1/ReSearch 为 +4.2–7.6pp） | evidence | 开放长文域泛化、在线重生成普适净收益 |
| **E-38** | 已核 / 代码（NL2SHACL / HRKG-HD / 2609.12002 **probation**） | 双 SHACL 引擎同存空目标默过，`TopQuadrant` `DASH.FailureResult` 不反转 `conforms`；`NL2SHACL-Bench` 语法 86.8%–100% 仍幻觉 `sh:condition` 与漂移 `targetClass`；`HRKG-HD` 长依赖 72.4 F1 但单条 1+5 采样；`2609.12002` 证 LLM 裁判对强模型错案系统放水（r=0.83–0.98，GPT-5 自宽容 82%–100%，5 裁判 MV 仍留 20.7%–44.9% FPR）与 12 周难度漂移 | checker | 在线低延迟语义阻断、单/多 LLM 裁判托底零漏放 |
| **E-39** | 已核 / 代码（Guarded Commits / altk-evolve **probation**） | `Cordon`（EuroSys '27）任务级语义事务（派生血缘 + 影子态 + 发件箱）在 45 风险流提交前拦截 45/45（单点适配器 14/45）、本地回滚中位 4.17ms 零残留续跑 15/15（vs Git 残留 73 项 0/15）；`KAIROS` 进程外边界将 AgentDojo ASR 47.0%→2.7%（FS 9.62ms / HTTP 1.15ms），禁用 hold 实用率跌至 42.7%，AgentDyn（GPT-4o）并发挂起 ≥2 实用率 90%→62% 且盲于混淆外传；`Guarded Commits` 999/999 回放一致（任务转移门控分歧 42%–63%、原生凭证明细 0%）；`oxigraph` ACID；`altk-evolve` `_authorize` 同进程可绕过 | commit | 未受管黑盒插件与混淆外传防护、大仓 CoW 并发压测、生产级长期误挂起率 |
| **E-40** | 已核 | 学习型前置守卫与外部确定性硬闸不可互替：`StepSafe-8B` 精准危害步仅 29.3%、全程漏检 10.9%（ASR 21.7%–27.6%）；`SafeMCP`（ACL 2026，`Qwen3-8B` 学习型世界模型动态工具裁剪）在 ToolEmu 模拟将 GPT-4o 安全分 0.42→0.99、费 -38.0%（误杀 0.01），但非符号本体契约且仅测仿真、强模型 Claude-3.5 效用降 12pp | action 时机与前置降噪层 | 独立阻断不可逆动作、替代外部符号授权 |
| **E-41** | 已核 / 代码（altk-evolve **probation**） | 读快照（`oxigraph`）与和解（`altk-evolve`）已就位，结合 SLB 证明锁终态无法保可重放；端到端多轮重放对比实证仍为空白 | determinism | 跨运行确定性已可落地 |
| **E-42** | 已核（工程实测 + 论文；MartinFowler/Stripe Evals 工程卡 2026-12-17 G3 重裁为 **probation**） | 编码代理护栏与通用部件成本–严苛通过率前沿：重型护栏救弱模型（3/10→10/10）却令强模型耗 10.5× token 零增量；`2609.20804` 176 组受控消融证实上下文管理主防窄窗溢出（32k→128k 增益 +35.7→+2.7pp）、无损召回 56.3% 零调用（-0.36pp）、规划与动作空间随模型强弱翻转（550B 规划省 30%、bash-only 省 53%）；Stripe Evals 3,864 次运行均分 78.1% vs 严苛通过 29.4%（插件引跨模型工具调用 +53%/+80% vs -26%）；91% 开源 `AGENTS.md` 含异味需把确定规则下沉工具；`SWE-Explore` 证 `CtxEff r=+0.950` 与文件/行定位落差 | action / context / measurement 参照 | 本体专属净增益、闭源多 run 交叉点、生产人工审批疲劳 |
| **E-43** | 已核（工程实证；Anthropic Agent Memory 工程卡 2026-12-17 G3 重裁为 **probation**） | 生产级编码代理记忆工程边界（Anthropic 2026-11-06）：常驻记忆索引须限额约 200 行 / 25KB 防稀释；后台整合（Dreaming）须对照原始对话记录防静默幻觉漂移；Wiki+检索达 61% 胜无结构记忆；多代理须按单写者分片维护 | memory | 跨组织通用阈值、替代外置公理校验 |
| **E-44** | 已核（NeurIPS '26 E&D） | `SubMem` 11 底座 × 3 开源骨干 × 26 指标：52 既有系统仅 21% 报效率、0/52 达 ≥3B×≥3E；`M5` 双层图领跑 QA（0.683/0.627）但比 `M2` 慢 11–26×；`ALFWorld` 上 `M7` 32.1% 胜 `M2` 21.6%（p=0.016）；`BigCodeBench-Hard` 上 `M5` 15.5%/20.9%；`M10` 长窗崩至 0.110–0.190 | memory / measurement | 形式本体图库表现、代理向多次重复显著性、人类对齐裁判 |
| **E-45** | 已核 | 11 套生产编码运行时源码解剖（~400 万行）：0/11 通用框架、0/11 向量代码检索、`SKILL.md` 9/11 > `MCP` 8/11、`ACP` 6/11，90 天 diff 示策略迁入配置与退出钩子 | context / execution-forms | 同基准准确率对比、Claude Code 官方 2026-07 源码、非代码库无需向量 |
| **E-46** | 已核（三锚 **probation** + `CASTON` `admitted`） | `OntologyBench` 109 企业单元（Apache Ossie 三层）：gold +8.2–13.2pp（`CC+DS` 省时 -17.1%）、自动 `self` 0/5 显著（`-2.4pp`）、通用编码代理 0.588/0.571 > 专用 0.258/0.303、`T1<0.50`/`Join<0.80` 退化、`T3` 未见集 0/9 显著（噪声 ±4.4pp） | context / generation / measurement | 人工建库全周期人月、Apache Ossie 正式定稿、自动本体零负迁移 |
| **C-03 / C-04** | 冲突（非等级） | 按机制类型选尺（任务账 vs 风险账）；强检索无增益与薄投影增益因投影对象不同而并存 | measurement / context | 已裁决结论 |

## 3. 历史撤回与接替清单（全仓统一 W 表）

<a id="w-table"></a>
> **W 表只作历史追溯**：下表“停用项”里的旧数值保留用于追 tombstone，不得作为现役证据或效果承诺；现役判断只看活跃 E/L 与交付物。

| 编号 | 已撤回原源 | 现状 | 停用项 | 接替锚点或重启自测要求 | 对应位置 |
|---|---|---|---|---|---|
| **W-01** | E-02 Ontology Catch | **已由 E-38 接替** | 旧三来源 catch/FA、空结果重试比、裁判修坏比 | 结构校验由双 SHACL + 负控制接替；上线前仍须本域 200 题分层测漏检/误报 | [04-checker](../02-positions/04-checker.md) |
| **W-02** | E-03 OA-RAG | **已由 E-37 接替** | 旧四档自评接地与医学问答数字 | 由 VeriGraph 类型化证据图与 GraphRail 旁路核查接替 | [03-evidence](../02-positions/03-evidence.md) |
| **W-03** | E-04 / E-13 POLAR | **主力已由 E-34/E-35/E-40 接替**；可逆性子支留空白 | 旧 18 格、T1-only、能力梯度斜率 | 动作前由 Cedar + MFOTL + StepSafe/SafeMCP 接替；探索可逆性子支须 200–500 条旁路实测 | [05-action](../02-positions/05-action.md) |
| **W-04** | E-16 OntoAct | **仍为空白** | 旧三值条件模拟数字 | 重启前须 ≥100 条带前提真实决策测三值覆盖率 | [07-outside](../02-positions/07-outside.md) |
| **W-05** | Grid Agents | **不入库**（公司技术报告、无独立采用） | 旧电网格约束引用 | 工业高危写闸按 E-34/E-39 走外部硬闸与旁路灰度 | [05-action](../02-positions/05-action.md) |
| **W-06** | Commit Boundary | **已由 E-39 接替** | 旧概念论文实证引用 | 由 KAIROS + Guarded Commits + Oxigraph + altk-evolve 接替；单类变更先测 20–50 条误挂起 | [06-commit](../02-positions/06-commit.md) |
| **W-09** | E-15 CASEL（2610.36570） | **2026-11-28 清退（非本体护栏成本参照由 E-42 接替）** | 7.02% HSR、8.7% 审批率、-30% 审批模拟对比 | 按模型层级实测护栏 token 账单与严苛全过率（见 E-42） | [05-action](../02-positions/05-action.md) |

> 其余已撤回背景条目（`E-06` 诊断归因已由 `E-33` 接替；`E-10` / `E-11` / `E-26` 无替代硬定论）统一在 [上游结论表](../../../10_topics/conclusions.md) 留痕，不再进入交付物正文。

> 回 [03 目录](../README.md) ｜ 看 [02-boundaries](02-boundaries.md) ｜ 看 [03-gaps](03-gaps.md)
