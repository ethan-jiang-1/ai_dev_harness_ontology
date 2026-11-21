---
status: draft
updated: 2026-11-14
parent: ../README.md
---

# 5. 验收与缺口

> **2026-11-14 Wave-2 证据更新**：R4（E-37 `VeriGraph`+`GraphRail` 旁路）、R5（E-38 双 SHACL+旁路 `HRKG-HD`）、R6（E-34/E-35/E-40 Cedar/MFOTL+`StepSafe`）、R9（E-39 `KAIROS`+`oxigraph`+`altk-evolve`）均已恢复为 **B 可试点**（W 表仅 **W-05 / R12** 与 **W-03 / POLAR 可逆性分支** 仍保持 gap）。当前可验收/试跑的是 R1–R11。


> 本章回答：怎么验收、什么时候停、还缺什么。 ｜ 读完你应该能：写出一页 go/no-go memo。

### 5.1 验收与 stop：按机制选尺

| 机制 | 主指标 | 过程指标 | 反事实 | 停线 | 出处（O/E） | 量不出时 |
|---|---|---|---|---|---|---|
| R0 | 四项检查 pass/flag/unknown | 修复清单 | 无检查直接上 | 任一 unknown 当 pass | 工程建议（O-T01） | 改人工清单；不宣称 pass |
| K1 | primary-trap avoidance | token | K0 | 剩余 trap 与深知识无关 → 停 | 工程建议 + E-12（O-T02） | 先做 K0 回放；量不出就停在 K1 |
| 投影 | primary-trap/element | 字符数/维护人日 | K1 | <5pp、>60k、>2 人周/月 | 工程建议 + E-12（O-T03） | 先量 K1 基线；<5pp 就停 |
| 编译 | token/问、p95 | `p_h`/miss、`c`、`Q` | 词法检索 | `p_h` 的 CI 下界 ≤ `p_min` | E-14 / O-F01（O-T04） | 先 shadow 量 p_h（smoke 100–200，判门 1,600–2,000；[标定](../../../topics/03-knowledge/compilation/mechanism.md#p_h-calibration)）；量不出就不编译 |
| evidence（B · 表格/QA 旁路） | Typed DAG `GR` + 轨迹忠实度 + 旁路 6 状态召回 | 过程轨迹 SFT、来源回链、`1,503` tok 旁路成本 | 无 DAG / 仅 outcome RL / 在线直连阻断 | 在线 `GraphRail` 重生成致精度降（`-3pp`）或 `w/o Traj` 伪高 GR → 禁直连在线 | E-37（`VeriGraph`+`GraphRail`；原 E-03 withdrawn） | 开放域只置旁路监控 |
| checker（B · 结构/离线旁路） | 结构 0 空靶漏报 + 旁路长依赖矛盾检出 | `targeted > 0`、`DASH.FailureResult` 双检、负控制 | 单引擎 / 单一 LLM Judge | 空靶默认通过、无负控制、在线低延场景硬挂 `1+5` 采样 → 停 | E-38（`pySHACL`+`TopQuadrant`+`HRKG-HD`+`2609.12002`） | 结构保底、语义退离线抽检 |
| action（B · 外部确定性策略/MFOTL+`StepSafe`；可逆性支留 W-03） | Cedar Default-Deny、`call ∧ answer`（MFOTL）、`StepSafe` 预警、harm | Cedar `Authorizer` 无默认放行；MFOTL `timestamp/approval` | 不上外部闸 / 只靠微调或步级守卫 | 未标 blocked 就开硬 veto；以 `StepSafe` 替硬闸（漏 `10.9%`） | E-34/E-35/E-40；E-04/E-13 withdrawn；E-15 参照 | 先同轨迹 shadow 200–500 + 标 blocked |
| memory | CMR、merge precision、Acc@complete、结构摘要隔离 | 抽取层误差、`S+C` 摘要外保存、`Store::snapshot()` | 不做 registry / S+C 放压缩区内 | precision <90% | E-05/E-17/E-36/E-41（O-T08） | 先量 merge precision；<90% 停 |
| read-path | 泄漏率、误拦、VoID 选路率 | 延迟 | 不过滤 / 仅靠向量检索 | fail-open 未修/object 方向未测；跨路线无排序 | E-20/E-21（O-T09） | 仍条件性 B（双实现）；不升第七时刻 |
| commit（B · 进程外 OS/proxy 边界） | 边界越权拦截、并发 hold 队列长度、摘要和解 | SHA-256 `PreparedWrites`、`entity_type`/来源和解、FS/HTTP 延迟 | 直接写盘 / 同进程 `_authorize` | **并发 hold `≥2`**（实用率 `90%→62%`）或混淆载荷高风险 → 收紧为人工影子 | E-39（`KAIROS`/`Guarded Commits`/`oxigraph`/`altk-evolve`） | 收紧 hold `<2`；禁同进程约定 |
| 离线 SHACL | 负例检出、干净误报 | checked/passed/undetermined | 无 CI | 三态折叠/覆盖不明 | E-20（O-T11） | 三态报不出就停 |
| OBDA | 查询结果一致、时延 | 映射/本体版本 | 手写 SQL | 需要 DL/事务写入 | E-20（O-T12） | 需 DL/事务写入就停 |
| 受监管 **gap** | citation precision、strict-pass 违规 | 人签核分钟 | 人工流程/只做检索 | 原 Grid 已移出；不设门槛 | Grid 移出 | 先找新源；不设门槛 |

> `出处` 只许三类：`E-xx`（结论）、`O-xx`（地址：公式/代码/表）、`工程建议`。O 不是结论，是「这条 E/建议的数在哪」（[ADR 0009](../../../adr/0009-object-layer.md)）。标 `gap` 的行不进验收，只作方向。


### 5.2 还缺什么

| 缺口 | 现在有什么 | 缺什么 | 对 02 的影响 |
|---|---|---|---|
| false-veto（可逆性子支） | E-34/E-35/E-40 已补 Cedar/MFOTL+`StepSafe`；POLAR 仍 W-03 | 通用生产 false-veto 标定 + `StepSafe` 在线联合时延 | R6 主路径可试点（B）；可逆性子支仍待 W-03 |
| 写路径授权 | **E-39 已补 `KAIROS` OS/proxy 边界、`oxigraph` ACID 与 `altk-evolve` SHA-256 和解** | 并发 hold`≥2` 调度退化（`62%`）恢复、混淆外传覆盖、生产指标 | R9 升为进程外边界 **B 试点** |
| 第二 read-path | 已补 [sparql-llm](../../../src/open-source/sib-swiss-sparql-llm/digest.md)（VoID 路由，E-21），现共双代码实现 | 同构端点可比基准下的跨路线效果与泄漏率/时延 | R8 升为双实现条件性 B；仍不升第七时刻 |
| 证据契约与跨领域验证 | **E-37 已以 `VeriGraph` Typed DAG + `GraphRail` 旁路补齐表格/多跳 QA 试点** | 跨领域（开放域/代码）运行期图成本与在线无退化阻断 | R4 升 **B 试点**（禁直连重生成） |
| 输出后语义稳定校验 | **E-38 已以双 SHACL 引擎 + `HRKG-HD` + `2609.12002` 补齐结构/离线旁路** | 开源本机实跑、`1+5` 采样降本、单 Judge 漂移抑止 | R5 升 **B 试点**（结构+旁路） |
| 独立复现 | 现役 E-01–E-41 无一为 `已证` | 仓库外复现 + EXP 指针 | 所有效应量仍是 `已核`/`推测` |
| 单位成本 | 公式有，单价空 | 人周价/审批分钟价/事故成本 | 不能出 build/buy 点估计 |
| 跨运行确定性 | **E-41 已补 `oxigraph::snapshot()`、和解、`SLB` 基线与概念包络** | 跨 `N` 次重放对比实测曲线 | 保持 C，不写成 R |
| 多智能体共享本体 | 空白 | 可判定设计 + 证据 | 不写成 R |

**这些不是本交付物的前置**；它们是下一步研究/工程的方向。


<a id="13-期待与数据需求验收规格"></a>
### 5.3 期待与数据需求（验收规格）

> 这一节不是结论，是**每条 recipe 的验收规格**：把「做完应该看到什么」写成可证伪的句子，再倒推要量什么。数据缺在哪里，就回 `topics/` 或 `frontier` 补。这是验收规格（非 E）。

| Recipe | 期待（可证伪） | 支持它需要的数据 | 现在的来源 | 缺口 |
|---|---|---|---|---|
| R0 | 四项检查能预测「能不能执行」 | 30–60 分钟检查 + 后续失败记录 | 工程配方 | 无对照 |
| R1 K1 | 绝对 `primary-trap avoidance ≥0.90` **或** 相对 `K1−K0 ≥+10pp`（预注册一个，不要混用） | K0/K1 回放；3 任务；trap 标注 | E-12 | 跨域 |
| R2 投影 | K2 相对 K1 ≥ +5pp，且 ≤60k 字符、维护 ≤2 人周/月 | K1/K2 回放；字符；维护工时；顺序消融 | E-12 | 跨域；多设备 |
| R3 编译 | `p_h` 的 95% CI 下界 > `p_min`，p95 不超预算 | `p_h`/miss/`c`/`Q`/p95/span 覆盖；shadow 1,600–2,000 | E-14；[标定](../../../topics/03-knowledge/compilation/mechanism.md#p_h-calibration) | 自己的流量 |
| R4 证据契约 **B** | 运行期 Typed DAG 轨迹监督 + `GraphRail` 旁路告警，无伪高 GR 假象 | 轨迹 SFT 数据、DAG `bind/compute/infer` 记录、旁路 `1,503` tok 成本 | E-37（`VeriGraph`+`GraphRail`） | 开放域/非表格泛化与在线无掉点阻断 |
| R5 checker **B** | 双 SHACL `targeted > 0` + `DASH.FailureResult` 零漏报 + 离线长依赖语义审计 | `pySHACL`/`TopQuadrant` 交叉结果、负控制、`1+5` 采样预算 | E-38（双 SHACL+`HRKG-HD`+`2609.12002`） | 开源本地复测、在线低延语义轻量化 |
| R6 动作闸 **B**（外部 Cedar/MFOTL+`StepSafe`；可逆性留 W-03） | 显式策略/MFOTL 守规率与 `StepSafe` 前缀复核协同 | 策略规则、因果/时序 trace、`StepSafe` 联合时延与 blocked 标签 | E-34/E-35/E-40（E-04/E-13 withdrawn；E-15 参照） | 通用 false-veto 标定；可逆性阈值 |
| R7 记忆 | CMR/Acc@complete ≥ +10pp，merge precision ≥90%，`S+C` 隔离提升 | registry on/off；摘要外状态对照；`Store::snapshot()` 读隔离 | E-05/E-17/E-36/E-41 | 自己的域；传播；关系/属性严格校验 |
| R8 读路径 | 泄漏率 0（含 object 方向），VoID 选路可核，误拦可接受 | 跨路线可比评测；异常/对象用例；延迟 | E-20/E-21 | 跨路线效应排序；object 侧过滤 |
| R9 落盘授权 **B** | 进程外 OS/proxy 写闸压低越权，并发 hold `<2` 且摘要/来源和解可追 | `KAIROS` 边界拦截率、hold 队列分布、`PreparedWrites` SHA-256 收据 | E-39（`KAIROS`/`Guarded Commits`/`oxigraph`/`altk-evolve`） | 并发多 hold 实用率（`62%`）、混淆外传 |
| R10 离线 SHACL | 负例 100% 检出、干净误报 ≤5%、三态可报 | 负例集；派生 vs 手写；CI | E-20 | 派生 shapes 质量 |
| R11 OBDA | 查询结果与手写 SQL 一致；有/无本体消融可解释 | 映射/本体/查询集；SQL 日志 | E-20 | agent 集成/规模 |
| R12 受监管 **gap** | **按 W-05 重测；原门槛作废** | 20–50 held-out；citation precision；签核 | Grid 已移出 | 新源；真实运营商/客户指标 |

**怎么用**：每条期待对应一个 stop line；先量「支持它需要的数据」那一列，量不出来就停在这一步，不要用「平均收益」替代。


### 5.4 读者检查（5 组）

> 逐组勾。**没做就写「未做」，不要写「通过」**。这 5 组不是新结论，是把 §5.1–5.3 变成你能自己核对的动作。

| # | 检查 | 怎么查 | 通过 | 未通过 |
|---|---|---|---|---|
| 1 | R0 四项有结论 | 填 [artifact-pack §1](../05-appendices/04-artifact-pack.md) | 四项都有 pass/flag/unknown；unknown 没被当 pass | 回 R0；不要选 recipe |
| 2 | 只选了一条 recipe | 用 [map §2](02-map.md) 的分诊表 | 一个错误只落一个「先看」；落了两个就写下优先级 | 回 §2；不要并行 |
| 3 | 接口/数据契约填得出 | 目标 recipe 的「最小数据契约」 | 字段齐；填不出的格标 `untested` 并写上游任务 | 不要写「行业通常」 |
| 4 | 停线与出处对得上 | [canonical §2](91-canonical.md) | 主指标/停线/出处/量不出时四列都有值 | 回 canonical；不要自造阈值 |
| 5 | 能说出不能证明什么 | [boundaries](04-boundaries.md) + 目标 recipe §「不能证明」 | 至少 3 条「不能证明」+ 1 条反模式 | 回 boundaries；不要承诺效果 |

**五组全过 = 可以交一份 shadow 方案；不等于可以上线。** 上线还要过 [operations/rollout](../04-operations/04-rollout.md) 与真实数据。

<a id="12-与另外两份交付物的关系"></a>