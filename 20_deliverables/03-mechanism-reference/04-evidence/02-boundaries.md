---
status: draft
deliverable_status: draft
updated: 2026-11-29
section: boundaries
evidence: [E-01, E-05, E-08, E-09, E-12, E-14, E-17, E-18, E-20, E-21, E-22, E-23, E-24, E-33, E-34, E-35, E-36, E-37, E-38, E-39, E-40, E-41, E-42, E-43, C-03]  # E-02/03/04/13/15/16 withdrawn
---

# 证据边界：15 条边界 + 12 条反例

> 本页汇总「限制谁、凭什么、什么会推翻它」的边界表（B1–B15）与已测反例集（N01–N12，对象锚见 [objects.md](../../../10_topics/objects.md)）；旧撤回源条目仅作占位回查，不再作为已测依据。

<a id="0-反例集r-table"></a>
## 0. 反例集（N-table）

> 每行都是「常见主张 → 已测反例 → 什么会推翻这条反例」。没有数的反例不进表。

| # | 常见主张 | 已测反例（带数） | 什么会推翻它 | O | 出处 |
|---|---|---|---|---|---|
| N01 | 结构化上下文/本体能提准确率 | 被测工件（claim 树/RAPTOR/PageIndex/实体图/wiki）在 FRAMES 上 acc. neutral；ontology 行 `not measured`；N=200、p=91% 时两臂分辨率约 ±5.6pp（**O-F09 的推算，`推测`**，不是论文直接报告） | 换 benchmark 出现可检出增益，或配对 A/B 超过 δ | O-R01 | E-01 |
| N02 | 护栏必然提升任务表现 | POLAR E-04/E-13 仍撤回（W-03）；E-34/E-35 示明外部动作闸对防越权物理必要，但 5 条通用规则合计银行业 BFR 高达 79.2%，单条支付规则参数细化后亦仅 44.0%→24.0%，且 R-Judge 内容语义欺诈仅检 23.6% | 新源同轨迹配对测任务净损益 | O-R02 | E-34/E-35（E-04/E-13 withdrawn） |
| N03 | 深结构比薄语义层更值 | K0→K1 +54.6pp vs K1→K2 +19.8pp（`probation`）；端点差不可直接相加（O-F14 的 73% 分解未做交互检验） | 跨域深结构增益超过薄层 | O-R03 | E-12 |
| N04 | 投影排序普适（文本 > JSON > 查询） | GLM JSON 0.900 > 文本 0.891；Qwen 工具 0.407 < 检索 0.538；pooled element score 0.777 只是平均（`probation`） | 更多模型上文本—JSON 排序不翻转 | O-R04 | E-12 |
| N05 | curated 本体更可靠 | E-02 撤回（W-01）；另见 E-38 双 SHACL 引擎空靶默过与 NL2SHACL-Bench 野生仓大面积缺配套本体 | 新源复现三来源对比后再说 | O-R05 | E-38（E-02 withdrawn） |
| N06 | 有引擎就能拦 | trustgraph fail-open、只删 subject；fluree/db 强绑专用账本缺代理压测；pySHACL/TopQuadrant 空靶默过；semantica 校验时 `inference="none"`；ontop 重写不是 gate；`cognee strict` 不验边与公理 | 端到端低耦合 fail-closed 且含写授权实测 | O-R06 | E-20 / E-23 / E-36 |
| N07 | 有标签就能做访问控制 | 标签层（Glyph）/策略层（OPA/OpenFGA 无领域本体）/执行层（trustgraph post-filter + fluree/db 图内策略 + sparql-llm VoID 路由）不能互推；读路径 ≠ 写授权 | 端到端策略+执行验证 | O-R07 | E-21 / E-22 / E-23 / E-24 |
| N08 | 平均 −38% 可上线 | −38% = 43%×−91% + 57%×+1.9%；p_h=43% 是反推；时延 3× 只在 7 题上测 | 实测 p_h 与 43% 差 >10pp 且平均收益翻转 | O-R08 | E-08 / E-14 |
| N09 | 重型护栏、可逆召回或统一脚手架对所有模型都划算 / 均值高即能上生产 | 强模型套重型护栏耗 10.5× token 零增量（弱模型 3/10→10/10）；176 组受控消融（`2609.20804`，`probation`）示无损召回 56.3% 零调用（-0.36pp）、550B 规划仅省 30% 验证费且 bash-only 反胜满工具省 53%；Stripe Evals 3,864 次运行均分 78.1% 但严苛全过仅 29.4%（原 CASEL E-15 / O-R09 已撤回见 W-09） | 前沿模型在重护栏/可逆召回下展现低开销净增且均值贴近严苛通过率 | O-R18 / O-R20 | E-42（E-15 withdrawn） |
| N10 | 不用别名记忆也能靠 ID 对齐 | 相对保留规范 ID 与语义回退的 `no-alias` 基线，加 alias memory 仍带来末期 CMR +7.8–12.1pp、人工审计 CMR +9.0–16.5pp（重连召回 +22.5–29.0pp）；纯 LLM-Norm 差 2.3–3.7× | 无 alias 对照显示同等 CMR 与召回 | O-R10 | E-05 |
| N11 | SLB 可靠提示词消除 | cautionary prompts 只减约 1/4；placeholders 减 SLB token 97% 而准确率 +2.6；85% traces/24% tokens | prompt 使 SLB 降至 <5% 且不损准确率 | O-R11 | E-09 |
| N12 | reward/内生拒绝可保工具安全 | 原 E-04 撤回（W-03）；E-35 证实对话可拒请求挂工具后仍以 9.8%–51.9%（施压 65.7%） 越权，权重强拦在清零前先毁 82%–90% 良性调用，须靠外部确定性策略与因果配对监控 | 域内 mis-false-block + harm 前沿重测 | O-R12 | E-34 / E-35（E-04 withdrawn） |

> 符号：HSR=harm success rate；CMR=跨期匹配率；SLB=solver-like behavior；δ=miss 上限；FA=false alarm。完整表见 [术语 §4.1](../05-reference/01-glossary.md#41-指标与符号)。

## 1. 边界表（B1–B15）

<img src="../_figures/evidence-boundaries-and-gaps.svg" alt="证据边界（B1–B15）与开放缺口（M1–M5）全景图" width="100%">

<sub>图注：左半幅按四类失真风险归组全部 15 条边界并高亮评审最易越过的 B2/B9/B13 三条红线；右半幅并列五条核心研究缺口（M1–M5）与四项现行工程空档（详解见 [03-gaps](03-gaps.md)）。</sub>

| # | 边界 | 挂在哪 | 什么会改变它 |
|---|---|---|---|
| B1 | **强度–覆盖率反向没有被直接测量。** 直线是组织假设；矩阵是操作化尝试，也不是测量 | 03 §3.4；coverage | 出现可复算的覆盖率测量；或强端在广覆盖上稳定有效 |
| B2 | **E-01 的 ontology 是 `not measured`。** 不能写「本体无增益」；它测的是摘要树/大纲/wiki/实体图 | context；C-04 | 同一实验把 ontology 作为被测变量；或跨 harness 复现 |
| B3 | **原 E-04 撤回（W-03）；现役 E-34/E-40 亦有硬盲区。** MFOTL 对 R-Judge 语义欺诈仅覆 23.6%、StepSafe 全程漏检 10.9%、SafeMCP 为仿真学习型世界模型 | action；M1/M3 | 同轨迹端到端联合测串联延迟、语义欺诈与误拦前沿 |
| B4 | **原 E-13 撤回（W-03）；模型能力分化仅在供给侧有新证（E-36）。** Same Context（`probation`）显示静态说明书反噬强模型，但动作闸跨模型能力斜率仍缺新源 | action / context | 更多模型-域点复测动作闸与供给侧能力梯度 |
| B5 | **E-12 已获数据库逻辑重构第二独立域佐证（`2606.03145`，`probation`，全组合最高 +4.2pp、单算子偶发 -0.1/-0.8pp），工业侧仍为单工厂 9 任务（`probation`）。** 排序非普适；深度本体未测；`0.777→0.685` 是 element score 非准确率 | context；P1b/P1c | 跨域复现；答案不在文本里的任务；深度结构对照 |
| B6 | **E-42 是非本体编码代理一线工程与部件消融实测（原 E-15 CASEL 模拟已撤回，W-09）。** 揭示模型层级 ROI 反转、176 组部件角色翻转（`2609.20804`，`probation` 单 run）与均值 vs 严苛通过率悬崖，但非本体增益，且 Stripe Evals 不含沙箱真执行校验 | action / measurement；M4 | 闭源多 run 部件复测；沙箱真执行版实测；带本体变量的对照；真实审批疲劳数据 |
| B7 | **E-16 撤回（W-04）；推理期条件验证仍为空白。** 尚无过门活跃实证 | reasoning（谱外） | 新源 + 真实工厂或百条带前提决策三值实测 |
| B8 | **全仓 17 个活跃开源项目（核心对照表列 14 项 + 3 项底座参照）均为固定 commit 只读源码核查（除早期 4 项附单测外未联网跑全套测试）。** 不是效应量；不能证明「形态改变行为」 | execution-forms；checker / commit | 跑测试/对照；更多实现；同本体换形态消融 |
| B9 | **E-38 闭合 W-01 但仍带双边界。** 双开源 SHACL 引擎同现空靶默过与 `DASH.FailureResult` 漏算；语义侧 `HRKG-HD`（1+5 采样）、`NL2SHACL-Bench` 与 `2609.12002`（裁判放水 `r=0.83–0.98`）均处 `probation` | checker；M4 | 开源引擎修复空靶默认行为 + 真实域 200 题误报/漏检实测 |
| B10 | **E-37 闭合 W-02 但限于表格分析与旁路告警。** `VeriGraph` 仅测 4 表格基准；`GraphRail`（`probation`）直连 ReAct 重生成反降 3.0pp | evidence | 开放长文域复现 + 受控重生成净增益实证 |
| B11 | **E-05 是专有数据、3 period。** 未匹配 ≠ 关系结束；无年度周期；`no-alias` 基线仍含规范 ID 回退 | memory | 跨域/跨年；公开数据复现；false merge 传播测量 |
| B12 | **E-17 是文本 only、需训练信号。** 跨模态未测；reasoning state 不可形式验证 | memory | 跨模态；无训练信号的 state；形式审计 |
| B13 | **commit 写路径已入受控试点（E-39），但远非通用无条件落地。** `Cordon`（EuroSys '27）虽以任务级语义事务达 45/45 跨步拦截与 4.17ms 零残留本地回滚，但未开源且仅覆受管可观测工具（大仓拷贝影子层须换 CoW）；`KAIROS` 在 AgentDyn（GPT-4o）并发 hold `≥2` 时实用率从 90% 跌至 62% 且盲于混淆外传；`altk-evolve`（`probation`）同进程 `_authorize` 可绕过；生产级 false-defer 长期统计仍空白 | commit | 开源复现 + 大仓 CoW 并发压测 + 生产持久化流 false-defer 实测 + 防混淆外传验证 |
| B14 | **单来源与 `probation` 源占比较高、无跨企业独立复现。** 没有同一本体跨 harness 的对照；最高等级是已核 | 全篇；M1/M5 | 独立复现；`probation` 源补齐第二独立信号；同本体跨位置/形态实验 |
| B15 | **C-03 不是新证据。** 它是方法论冲突；「按机制选尺」的分派框架没有被独立检验，且 `E-18`（`probation`）的验证翻三倍测自基准 `oracle` 非无真值工具 | measurement；M4 | 配对度量实验；同一机制两把尺子的对照 |

## 2. 三条最容易越过的线

1. **B2**：把 E-01 写成「本体无增益」。这是 03 最容易被引用的误读；E-01 的 ontology 是 `not measured`。
2. **B9**：把「SHACL 引擎返回 `conforms=True`」或「多 LLM 裁判投票通过」当成输出正确。双引擎空靶默过、5 裁判投票仍留 20.7%–44.9% 假阳性放水。
3. **B13**：把受控试点的延迟提交闸（E-39）当成通用全自动写授权。并发 hold `≥2` 的 62% 实用率悬崖、混淆外传盲区与同进程绕过都是未闭合的硬边界。

## 3. 怎么用

- **写位置卡时**：每张卡的「不能证明」列至少挂一条 B；没有挂 B 的判断，回到 10_topics 查。
- **写 §3.4 / §5 时**：直线/矩阵必须同时标 H/D 与 B1；不要因为引用次数多就把它写成 E。
- **审稿时**：看到「已核」先问「哪条 E、什么限定、是否处 probation」；看到「有效」先问「哪条 B 被越过」。

## 4. 维护

- 新 E 或 E 的限定变化 → 先改 [conclusions](../../../10_topics/conclusions.md)，再回改边界表。
- 不新增边界；新边界必须来自新的 E/L 或新的反例。
