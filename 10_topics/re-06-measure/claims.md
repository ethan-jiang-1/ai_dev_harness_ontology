---
status: draft
updated: 2026-12-19
---

# 06 测量派 · 局部结论

> 本页是本派的局部判断账本。跨派/对外引用的结论升到 [conclusions](../conclusions.md) 的 E-xx；`06-Lx` 只在本派内使用。

| ID | 判断 | 等级 | 证据 | 备注 |
|---|---|---|---|---|
| 06-L1 | 答对≠内部有本体；本体预测机制上可干预，但无法与类别辅助信息干净分离 | withdrawn | E-10 / MIOE | 2026-11-11 源移出；待重写。两模型/两任务；MDAS 0.59 |
| 06-L2 | 失败多归工作流 | withdrawn | E-06 / Diagnose | 2026-11-12 源移出（E-06 撤回）；待重写。角色级归因 |
| 06-L3 | 只看输出的尺子会漏掉冗余/错误继承 | 已核 | E-07 / E-09 | 需看轨迹；SLB 85%/24% |
| 06-L4 | （待检验假说，非结论）度量错配**可能**是文献冲突的重要来源；未经同数据集两把尺子的对照 | 推测 | C-03 | 「主因」无分母、不可证伪；判定实验见 C-03 |
| 06-L5 | agent 评测应把配置当变量；54% score variance 来自重复同一配置的 run-to-run 噪声 | 已核 | E-18 / Agents Are Systems | 8,640 runs；4 tasks；5 axes |
| 06-L6 | 本体接地失败可拆成 Input/Generator/Output/Validator/Repairer 五角色 + 七个诊断变量；语法通过不等于语义充分 | withdrawn | E-06 / Diagnose | 2026-11-11 源移出；待重写。框架，非量化；无分布比例 |
| 06-L7 | 七变量可做实验诊断表，但未验证能预测重设计效果 | withdrawn | Diagnose | 2026-11-11 源移出；待重写。需要前后对照 |
| 06-L8 | SLB 普遍且冗余：85% traces、24% token、77–89% 程序仍独立重算；placeholders 可减 97% 而不损准确率 | 已核 | E-09 | 2,000 generations；闭源未测 |
| 06-L9 | 形式语言是 SLB 最强解释变量：Python > Z3/PDDL（0.03–0.20 ratio） | 已核 | E-09 | FL 解释 0.123 方差 vs 数据集 0.057 |
| 06-L10 | MIOE：MDAS 最好 0.592/0.587（instance）、0.513/0.542（subclass）；多任务 Iso +0.081 / Cause −0.052；多层窗口 0.667 | withdrawn | E-10 | 2026-11-11 源移出；待重写。只 Qwen3；「部分分离」原因未定 |
| 06-L11 | 验证行为靠系统提供，不靠 prompt：prompt none→binding 只 19%→22%；oracle 翻三倍 | 已核 | E-18 | 只 verification 一个维度 |
| 06-L12 | Agent 很少拒绝弱 specialist：mmlu-astronomy 上 99.8% 仍用 AstroSage；给 oracle 也不显著改善 | 已核 | E-18 | authority bias/探索不足 |
| 06-L13 | （与 E-19 同句，重复计数）值不值得不是本体质量，是「位置 × 成本 × 使能条件」 | 推测 | 见 E-19 | 已拆成 E-19 的三条分位置判断；本行不再单独计 | 见 [feasibility](./feasibility/README.md) |
| 06-L14 | 没有一条适用于所有机制的能力曲线：约束类随能力下降（原 E-13 已撤回，作历史假说），知识投影不随容量上升 | 推测 | E-12（原 E-13 已撤回） | Wave 1 综合；约束曲线缺新源 |
| 06-L15 | 覆盖率可按「七类失效 × 八位置」分类；位置是专门化的，不能排成一条强度线，也不能合成百分比 | 推测 | [coverage](./metrics/coverage.md) / C-03 | 设计分类，非测量；矩阵逐格可反驳 |
| 06-L16 | 同一机制换尺子可翻转结论方向：知识供给在准确率 neutral、在 token 上条件正收益（已核）；约束/护栏类在风险账上不可或缺（E-34/E-35/E-39），但在成本/效用账上随模型层级与误报翻转（E-42 前沿模型零增益涨 6.6× 费 vs 低价模型 3/10→10/10） | 推测（跨来源综合；原 E-04/E-15 均已撤回） | E-01/E-08/E-12/E-14/E-34/E-39/E-42；C-03 | 2×2 见 03 measurement；无同数据集两把尺子对照 |
| 06-L17 | 跨段传播会换形态：同一 0 行可能来自缺 tag/错 join/超时/真答案为空；同一 allow 可能来自错 level/skip/版本；单段指标看不见 | 推测（综合） | metrics/propagation（原 E-06 已撤回） | 无跨段注入实验；只有 query 段成本有数 |
| 06-L18 | 公开可核的 2026 生产/试点案例里，本体/语义层都长在已有底座上；未发现从零自建本体塔的公开成功案例。其中严格意义的 OWL/对象本体只有 Netflix，中泰业务本体仍在试点，Snowflake/Sigma 是 BI 语义层，Apple Glyph 是「数据目录 + 275 叶标签本体」的变体（3.4M 列/98K 表） | 已核（公开案例选择） | E-28 | 不是行业普查；底座含自研平台；阿里 Context0 只有产品文档，不计入 |
| 06-L19 | 生产失败集中在语义定义、权限与维护（影子实体、口径漂移、权限旁路/聚合泄露、语义视图延迟/维护）；**权限还会前置地限制语义生产**（Glyph：最敏感的表不许先读值再分类，只能元数据+代码推断）；公开复盘里没有把图查询性能列为主诉 | 已核（多案例工程报告） | E-29 | 单公司自述为主；不是失败率；没有专门测图引擎性能；Glyph 接受率是 association、对 FN 盲 |
| 06-L20 | 2026-06 后公开证据美国偏语义层/上下文层，中国偏大厂平台/内部图谱；但五家大厂平台 0 条具名客户，客户侧材料落在其他厂商与三家农商行（signal）；大厂内部另出现生产报告（百度 CoeusBI，VLDB 2026；联通 UniDataAgent，2026-09）；两边都缺成本+失败+独立印证齐全的案例 | 已核（证据基座）/推测（成熟度） | E-30 | 公开证据描述，不是能力排序；0 客户是「公开证据里 0」，不等于没客户 |
| 06-L21 | 成本拐点降的是启动/抽取成本，不是定义治理/维护成本；公开材料有价目/合同/运行费锚点，**另有两项客户自述投入**（江西农商 <50 万；江南农商 3 人×12 月），无全生命周期账本 | 推测 | E-31 | 工作量代理 + 价格锚点；仍无「同一买方建设+维护配对、人月单价、回收期」 |
| 06-L22 | OKF/Wiki 是低成本、LLM 友好的知识组织层；升级信号是执行/约束/权限/多 agent 共用，不是文档数量；公开证据里没有完成 OKF→本体迁移的案例 | 已核（定义）/推测（判据） | E-32 | Google OKF 卡（admitted，定义）；中泰 OKF 案例（采用）；升级判据是设计判据 |
| 06-L23 | OKF 与本体之间是**非对称投影**：本体→OKF 可机械投影但丢关系类型/公理/约束（Atlas：导出丢的是 semantics, not data）；OKF→本体是有损草稿 + 关系定型人审（Atlas 称 lossy draft generator；Linked.Archi 称 relationship-typing gap）。三份独立工程文档互证；**不证生产采用**，也不证“会自动长成” | 已核（工程文档互证） | E-32 / [frontier](./feasibility/frontier.md) | Linked.Archi / Atlas / GMEOW 三份 C；SCIMIN（本体先行）仅 `signal`，不作反向证据；不外推 |
| 06-L24 | 2026-11-12 补搜后，10 的七条缺口仍是 gap，但三条从「没查」变成「查过且阴性/只有 signal」：①成本从「无人月无金额」变成**两条客户自述**（江西农商投入 <50 万；江南农商 3 人×12 个月），仍无同一买方建设+维护配对与回收期；②中国侧多一个 B 级采用（小红书 DIBP，覆盖 80%+ 员工/周活 8,800+，摘要级、无失败），但五家大厂平台 0 条具名客户不变；③失败侧多一条「宣称 vs 使用」落差（NHS FDP 137 家「realising benefits」中 29 家 FOI 否认使用），仍无项目级 postmortem | 已核（检索与来源）/推测（量级） | E-30 / E-31；[frontier](./feasibility/frontier.md) | 三条都不过门（客户自述/议题摘要/调查报道）；只作 signal，不进 E 的承重句 |
| 06-L25 | 结构化轨迹 Schema（`AgentTrajectory`/`AgentEvent` + 19 类失效分类法）加多轮局部诊断重跑在 Who&When（184 题 `qwen3.5-9b`）把严格「代理+精确步骤」归因从 `21.7%→28.8%`、在 GAIA 73 条失败轨迹定向修回 `13/73`（vs CRITIC `4/73` / Reflexion `6/73`）；但主要增益只在 `>40` 事件长轨迹（花费 `1.6×` tokens），顶级托管长上下文模型（`gemini-3.5-flash`）单遍已最强 | 已核（双锚：EMNLP Demos + MIT 代码；本地未跑 pytest） | [2607.18754 digest](../../00_src/papers/2607.18754-agentdebugx/digest.md)；[AgentDebugX digest](../../00_src/open-source/agentdebugx-agentdebugx/digest.md) | 填补原 E-06 撤回后的 `failure-attribution` 实证空白；归因恢复必须走人工/策略门控审批，Error Hub 跨项目复用待证 |
| 06-L26 | 将代码仓探索从端到端补丁修复拆开度量（`SWE-Explore`，848 issues / 203 仓 / 10 语言）证实上游上下文效率 `CtxEff` 与下游修复率高度相关（`r=+0.950`，`HitFile +0.925`，`NoiseReg -0.812`），但主流 coding agent 文件命中 `64.0–68.2%` 与行级召回 `14.0–18.5%` 存在巨大落差，且漏掉核心证据（`α<75%`）比混入适量冗余伤更大 | 已核（公开多语言基准） | [SWE-Explore digest](../../00_src/papers/2606.07297-swe-explore/digest.md)；**已升 E-42** | `admitted`（SJTU+CUHK+UIUC + 公开评测仓）；协同 03-L20 |
| 06-L27 | 编码代理的行为护栏 ROI 随模型层级翻转：在 10 独立 Docker runs/arm × 178 验收项受控实验中，对前沿模型 `GPT-6 Sol` 叠契约护栏令 token 涨 **`10.5×`**、耗时 `2.9×`、成本 `6.6×`（`\$0.406→\$2.679`）而通过率不变（`10/10`）；对低价模型 `GPT-6 Luna` 则将通过率由 **`3/10` 拉至 `10/10`** 且总费 `\$0.273` 反比无护栏前沿模型省 **`33%`**（不含先期契约编写工时） | 已核（一线工程受控实测） | [MartinFowler 卡](../../00_src/engineering/martinfowler-are-harnesses-worth-the-cost-2026/martinfowler-are-harnesses-worth-the-cost-2026.card.md)；**已升 E-42** | `admitted (probation)`（CHARTER §4.4.4，2026-10-13；G3 重裁 2026-12-17，2027-05-28 到期）；填补原 E-15 撤回后护栏经济学实证，限绿地 Java BFF 试点 |
| 06-L28 | 编码代理在真实 API 集成评测中均值满足率严重掩盖严格全过率断层，且权威 MCP+Skills 供给在跨模型上呈剧烈成本/调用分化：Stripe Evals（69 场景 × 14 模型×Harness × 2 runs = 3,864 次运行，`stripe/forge`）实测全代理平均标准分 **`78.1%`** 而严格全过率仅 **`29.4%`**；挂 Stripe MCP 插件使 14/14 全部提分（`+2.7%`–`+7.9%`）、过时 API 参数引用由 `7%→1.3%`、Web 搜索 `-96%`，但工具调用变化跨模型反向（`Fable 5.1` `+53%`、`Gemini 4 Argon` `+80%` 且费用翻倍，而 `Gemini 3.8 Flash` `-26%`、`Fable 5.2` 费用反降） | 已核（一线工程基准 + 开源框架） | [Stripe Evals 卡](../../00_src/engineering/stripe-integration-evals-2026/stripe-integration-evals-2026.card.md)；**强化 E-42** | `admitted (probation)`（CHARTER §4.4.4，2026-11-19；G3 重裁 2026-12-17，2027-05-28 到期）；未做运行时沙盒执行验证，45 分钟超时作错误剔除分母 |
| 06-L29 | 编码代理外围 harness 的三大部件均无普适最优，且随预算、模型档位与任务形态系统性翻转：`2609.20804`（admitted，4 机构，SWE-Bench 500 题 + Terminal-Bench 89 题 × 4 模型 × 176 组受控消融）证实：① 上下文管理增益主要源于窄窗防爆窗（SWE 相对 T0 增益随 32k→128k 由 **`+35.7pp` 缩至 `+2.7pp`**），先规则省略再摘要的 `T4` 在 7/8 面板成本最低，而无损外部召回 `recall_event` 在 **`56.3%`（36/64）设置零调用**（T2 vs T1 均值 **`-0.36pp`**）；② 规划脚手架在弱模型（30B）是高费提分器（SWE **`+11.6pp`**、未编辑中止 `68.6%→27.8%`），在强模型（550B/Mistral）翻转为省钱止停器（SWE 成本降 **`30%`/`32%`**、砍冗余 Verify）；③ 动作空间呈能力×任务交叉（30B 预定义工具胜 `+15.0pp`，550B `bash-only` 反胜 SWE `+3.6pp`/省费 **`53%`**、TB `+5.6pp`/省费 **`30%`**，Mistral SWE 需工具 `+23.2pp` 而 TB 偏 `bash-only` `+6.7pp`） | 已核（论文受控消融） | [Harness Design digest](../../00_src/papers/2609.20804-harness-design-coding-agents/digest.md)；**强化 E-42** | `admitted`（2026-12-19 以 25 篇独立引用 I4 转正；2026-09-17，无本体变量，单 run 无多轮方差，未开源代码） |
| 06-L30 | 跨委托人、私有状态隔离的 A2A 系统暴露单编排器视角（`MAST`）不可见的原生边界失败（20 类 `A2-Failures`，2,500+ 轨迹 / 488 场景）：① 发现与协同由**任务措辞**驱动而非对端可达（Codex 46 次零消息运行未提及可达专家）；② **无任何智能体主动核验对端事实陈述**（`V1`），系统可靠性退化为最弱环节；③ 聚合总分掩盖协作/保密/核验违规，且 2→4 代理扩展与强弱不对等时协商一致性下滑（`Sol/Terra` `0.87→0.72`） | 已核（跨边界观测分类，probation） | [A2A Boundary Failures digest](../../00_src/papers/2610.19342-a2a-boundary-failures/digest.md)；补强 `Q-02` 与 `00-harness/orchestration` | 5 机构 + HF 数据集 `probation`（2027-06-19 到期）；模型与 harness 未分离，暂不单立新 `E` |
