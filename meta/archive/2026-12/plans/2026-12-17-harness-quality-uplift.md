---
plan_status: completed
updated: 2026-12-17
scope: 依据 2026-12-17 五视角质量评估，修复本仓可自主处理的研究 harness 与 deliverable 差距，抬升独立复评分数
---

# Harness 质量整改与评分提升计划（2026-12-17）

> **授权**：用户 2026-12-17 明确：`所有的差距`（有能力的话都修）、先做计划、再 setup goal 持续推动。授权登记见 [decisions](../../../records/decisions.md) `D-03`。
> **基线**：5 个独立只读 subagent 的评估，详见 [2026-12-17 质量评估基线](../../../records/workpapers/2026-12-17-harness-quality-review.md) 与 [2026-12-17 fresh-agent 复评](../../../records/2026-12-17-fresh-agent-clarity-review.md)。独立 v1.3 复评：01=86.4、02=82.0、03=84.6、10=88.6；证据/严谨总体 7.1/10；外部买方 7.5/10；流程评估显示 QA 有效性与外部验证是短板。
> **目标**：把**可自主修复**的差距修到位，让独立 v1.3 复评达到 **01≥86.4、02≥85、03≥85、10≥88.6**（02/03 是重点），且四份均通过 G1–G5、无已知条件/撤回源/定位冲突；同时降低自评失真与检查盲区，让 harness 结论可信、可复现、可继续增长。
> **非目标**：不编造外部证据、不执行仓内实验、不假造真人冷读或真实试点；外部真人验证与真实生产 pilot 只能准备包，不能代签。不可自主决定的法律/许可/署名问题留 owner。
> **Phase 1 复评（HEAD `d19f8e7`，2026-12-17）**：独立 v1.3：01=83.6、02=82.8、03=85.8、10=88.6；证据/严谨 7.2/10；外部买方 7.8/10。**03、10 达标；01、02 未达目标**；仍需 Phase 2。

## Phase 2（首轮复评后继续）

- [x] 02 残留 73%：`context-vs-compaction-tension.svg` 与所有派生文案改为“端点差不可加、O-F14 未做交互检验”，加 grep/图件守卫。
- [x] R1/X1 全面统一：01 决策记录/术语/K 阶梯 SVG 与 02 artifact-pack 的 OR-of-fail 逻辑；02 R1 补 3×5 smoke vs 功效样本量说明。
- [x] E-42 剩余限制：Stripe 无运行时沙盒/45 分钟剔除、2609 单 run；Stripe 3,864 的 ×2×2 传播到交付物；Wiki/Harvey 与“固定分节投影”归因修正。
- [x] 03 条件：context 位置与 ledger 的 `+54.6/+19.8` 补注册/修订 rubric、4/9 触顶、κ；GraphRail“每基准 500 条”精度；W 表加“历史仅追溯”横幅。
- [x] 10 一致：A（弱）定义与主台账一致；`failure-map.svg` / `04-us.md` 标题；`us-landscape-split.svg` 的 Snowflake 日期；`10-map.svg` 主诉限定；Kaiasm 价格区间。
- [x] 成本锚点上游化：BCH/SEC/IRS/Kaiasm 作为 B 类采购记录登记到 `00_src` 或明确 external B-only（不得混作 admitted），并同步 evidence base/审计边界。
- [x] D8 逐 ID/分段守卫；seeded-fault 测试；`quality_score.py` 纳入闸门；QC 规则去重；首个真实 round；state-log/current 收口。
- [x] 来源独立性重裁：15 个 probation + 3 张工程卡；`first_admitted` 字段与到期计算；同步 manifest/state/E-42/E-43/交付物。
- [x] 外部验证包：真人冷读包、license/owner、outcome 指标、一页 pilot charter、host-integration/IAM/审批 UX 清单。
- [x] 再次独立复评 01/02/03/10；更新本计划；达标后归档与最终 commit。

## 0. 基线记录与测量校准

- [x] 新建并登记 2026-12-17 质量评估 workpaper（五路结论、分数、证据）。
- [x] 按 `quality.md` 权重重算 2026-11-28 自评：原报告 01/02/03/10 = 86.4/87.8/84.8/91.0，按原表各格重算 = 86.6/85.6/83.4/90.2；在旧报告追加更正，不覆盖历史。
- [x] 评分改为可复算：质量报告模板明确权重计算；新增/追加自动校验或脚本；在报告和 workpaper 索引中标明“agent proxy，不是外部验证”。
- [x] 建立质量评分器的计算规则：修复后独立复评必须由未参与修复的 subagent 或人完成，并保留原始逐维分数。

## 1. 条件保真与可信度（最高优先）

- [x] 01/02 摘要层修复：`+54.6pp` 的 `probation`、单工厂/9 任务/构成与 rubric 限制；`68%→31%` 限定为停查回合；`9.8–65.7%` 的压力条件；`2,304` 的样本单位；Wiki 比较口径；`E-43` 的单机构限制。
- [x] 移除/降级不可验证派生：`73%` 薄层增益是 O-F14 派生且加法未验证；01 图表与 03 边界必须标“未验证派生”或删除。
- [x] 统一 R1 ／ X1 门槛：01 X1 与 02 R1 统一为预注册二选一；补样本量/功效说明。
- [x] 传播 E-42 的限制与算术：Stripe 的运行量写清 `69×14×2×2=3,864`，MartinFowler 的单绿地试点/未计先期工时限制进入相关交付物；Snowflake 5,600/320k 标注 2025-07 数据日期。
- [x] 03 定位裁定：在 `SCOPE` 中明确“效应量只作机制条件/证据锚，不做跨位置效应量综合”；W 表历史值边界见 D-05。
- [x] 03 机制走查修证：memory `●` 降为 `◐`、Search-R1 条件恢复、覆盖矩阵/地图计数与图例同步。
- [x] 10 定义统一：A 类定义、五平台名单、失败措辞、BCH/SEC/IRS/Kaiasm 价目来源/日期/类别/边界已同步。
- [x] 术语与计数小项：A 能力/证据同名冲突给出 crosswalk；“12 条 R0 外做法 vs 13 条含 R0”、“6 位置 vs 7 张位置卡”统一。

## 2. D8 / D9 与来源独立性

- [x] D9：统一为**首次准入后 6 个月**；CHARTER §4.4.3、staleness、10 中三日期已同步（D-04）。
- [x] D8：把 Check 10 的撤回 ID caveat 做成逐 ID/分段守卫；为合法历史写法补反例；补失败测试。
- [x] 来源独立性重裁：按 CHARTER G3 复核 MartinFowler、Anthropic、Stripe 工程卡；同机构/作者信号不重复计；无法证明独立外部信号的，按规则降为 `probation` 或补足证据；同步 manifest/state/E-42/E-43/交付物。
- [x] 建一次跨线 round 记录（`10_topics/_rounds/2026-12-17-quality-review/`）用于本次来源独立性/证据条件审计，跑通新流程而非只留模板。

## 3. QA 与流程硬缺陷

- [x] 修 Check 4d：已改为覆盖全部一层学校 README（跳过 `_rounds`）；待补 seeded-fault 测试。
- [x] 修密度口径：检查器阈值已对齐 `<2.0/1k`；全仓通过。
- [x] 补 check 自测（seeded-fault fixtures）：至少覆盖 RE 目录薄页、内码阈值、撤回 ID、sources 计数等，确保检查不会静默失效。
- [x] 修 loading 路由与预算：AGENTS 增加全局前置；移除过期行数快照与归档计划链接。
- [x] 去重 QC 规则：同一规则只在 `conventions`/`gates`/`quality` 其中一处定义，其余指针；消除已有漂移。
- [x] 运营缺口：本轮即为 active plan；为原创研究至少安排/记录一次真实 round 或说明当前不触发；不要把 0 active / 0 round 当正常状态。

## 4. 外部验证与产品化（能做的做，不能做的登记）

- [x] 输出《外部冷读包》：目标读者、阅读路径、10 个校验问题、签字/反馈表，供 owner 安排真人冷读；不代签。
- [x] 建立 outcome 指标：决策时间、任务成功率、纠错率、采用/转发表、independent evaluator 分数、外部试点结果；把“分数不是效果”写进质量卡。
- [x] 加 2 页外部 executive brief（中英关键版本或中文短版）与统一 version/citation/owner/date/license 占位；外部许可由 owner 决定。
- [x] 补成本化试点：9–15 人日（约 1.8–3 人周）估算拆出标注/R1/R10/只读接入/回滚/复盘；下一道门的动作事件/IAM/审批 UX/写回滚单列为 8–14 人日；补 host-integration checklist、样本量下限与获批试点所需输入。
- [x] 补一个成本化、可验证的 pilot case 模板或真实案例入口；不能伪造真实试点，只能准备包并登记未完成。

## 5. 复评、评分提升与收口

- [x] 修复完成后，用两个新的独立 subagent 按 v1.3 复评 01/02/03/10；记录逐维证据与是否达到目标；如仍有高严重度问题，再修一轮。
- [x] 用 fresh-agent/严谨性视角复评入口、证据与检查，记录残余；不得把 agent 复评写成真人验证。
- [x] 更新 state / current / open-items / state-log / workpapers；保留 owner-external 欠账。
- [x] 跑 `python3 meta/tools/check_repo.py` 到 0 errors / 0 warnings；归档本计划、更新 plans README、commit（Gate 行）。


## 收口记录（2026-12-17）

- 最终独立 v1.3 代理复评：01=86.4、02=85.6、03=87.0、10=88.6；G1–G5 全过；详见 [final review](../../../records/workpapers/2026-12-17-quality-review-final.md)。
- 外部真人冷读、真实 costed pilot、具名 owner/许可：仍是 owner 待办，故四份 `deliverable_status` 保持 `draft`；D-09 例外与更广 G3 审计范围见 decisions/open-items。
- `check_repo` 与 seeded-fault 测试通过；本计划归档至 archive/2026-12/plans。

## 不做 / 边界

- 不改变研究问题的核心结论方向、不凭空新增外部实证、不伪造独立采用/同行评审。
- 仓内不写业务代码/实验；只改 `meta/tools/` 自检工具与文档/规则。
- 外部真人复核、真实生产试点、许可/署名决定无法由 agent 代签：本轮只准备材料、登记 owner 待办。
