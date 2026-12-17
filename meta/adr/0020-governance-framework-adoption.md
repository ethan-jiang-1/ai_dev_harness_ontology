---
status: draft
updated: 2026-12-17
---

# ADR 0020：借鉴 `ai_dev_sdlc_eval` 的治理框架，重整本仓纪律、编码、流程与案卷

## 背景

用户 2026-12-17 要求：在完成 fresh-agent 审计修复后，尽量吸收 `/Users/bowhead/ai_dev_sdlc_eval/` 的治理经验（其 `AGENTS.md`、时间/`RE-xx` 编码、轮次流程与闸门），但**只借框架与流程，不搬其内容或研究结论**。

本仓已有三层信息流、证据等级、检查工具与状态页，但相较该仓库有四个结构性弱点：

1. **纪律散**：AGENTS 有路由与护栏，但没有写边界、结论所有权、提交前闸门与 commit 追踪行；gates 仍是 `meta/workflow/checklist.md` 的旧名。
2. **状态一锅**：目标、债务、计数、边界、最近改动都挤在 `state.md`，热区与账本互相污染。
3. **结构与案卷混放**：`adr/` 在根，`meta/audits/` 与 `20_deliverables/_workpapers/` 分居两处；没有 decisions 登记，授权只能靠聊天记录。
4. **线没有稳定主键**：六个派只有 `01-constraint` 这类语义名，没有可引用的 `RE-xx`；也没有“何时开新线 / 一轮刷新怎么收口”的流程条目。

## 决策

1. **纪律（AGENTS.md）**：根 AGENTS 增加「写边界」表、只读加载上限、提交前闸门与 `Gate:` 行约定；规则仍在各自一个家，AGENTS 只指路。**适应本仓研究流程的边界**：改已有 E/L 的方向/证据等级或撤回、改宪章/准入/黑名单规则、RE 号段或新顶层目录/例外归 owner；agent 在既有证据门槛内新增/修订 L/E（含 L→E）、做结构/索引/账本同步。
2. **一个家（records / adr）**：`adr/` → [`meta/adr/`](../adr/README.md)；`meta/audits/` → `meta/records/audits/`；`20_deliverables/_workpapers/` → `meta/records/workpapers/`。新增 [`meta/records/decisions.md`](../records/decisions.md)（D-xx 授权/裁决登记，只追加）与 records 索引。原 `_workpapers` 移出交付物层，交付物只留交付。
3. **状态分家**：`meta/status/current.md` 只放目标（≤3）与边界；`state.md` 只放唯一计数；`open-items.md` 只放欠账；新增 `registry.md` 只放六条 RE 线；`state-log.md` 只做历史流水。`state.md` 仍是机器校验的计数权威，不变成第二张任务表。
4. **RE 主线**：六派加稳定主键，目录 `10_topics/re-01-constraint` … `re-06-measure`，`line: RE-xx` 写入各线 README；号段与目录见 registry。`00-harness/` 是横切底座，不占 RE 号。`01-Lxx` 等 claim 编号不变。
5. **流程（process / gates）**：`topic-research-protocol.md` → [`meta/rules/process.md`](../rules/process.md)，补研究线生命周期与刷新轮：证据触发、`_rounds/<YYYY-MM-DD>-<slug>/`、三件套（question-list / evidence-summary / changes）、收口与只读轮；`checklist.md` → [`meta/rules/gates.md`](../rules/gates.md)，统一“机械闸门 + 人工清单 + 提交收口”。新增 round 模板与跨线 `_rounds` 索引。
6. **不搬的东西**：不引入参考仓的内容层（`10-evidence/re-*`、AI Review/Eval 等域）、其 A–F 断言分级、`live-with-pending`、`00-intake` 与 `30/40` 下游域、`L1–L3` 验证制度，也不在本次强制推广其七键 frontmatter 元数据体系（本仓保留自己的 `status`/`updated` 与 schema 字段）。它们的字段含义与本仓研究模型不同；本仓保留自己的证据等级 `已证/已核/推测/存疑`、六条认知 lane 与四份交付物。`EX-02` 仅用于 HN signal 留痕卡，不是参考仓的 EX 体系。
7. **可检性**：`check_repo.py` 新增 Check 20：治理目录存在、旧结构不复现、RE 目录与 `line:`/registry 对齐、hot zone 目标 ≤3；先前的 Check 19 继续守编号顶层路径。评审可比性保留在 `meta/records/2026-12-17-fresh-agent-clarity-review.md`。

## 后果

- 新 Agent 冷启动只走 `README → AGENTS → current/registry/state → 目标层 AGENTS`，不再需要翻 `state.md` 的全文；授权与历史可以沿 `decisions → state-log → records` 追溯。
- 研究线增加/改名的入口集中在 registry + ADR + process；删除/迁移路径由 Check 19/20 与链接检查兜底。
- 迁移不改变任何研究结论、证据等级、E/L/O 数量、来源准入与交付物正文；只移动结构、补登记与修审计发现。
- 代价是路径迁移会触及大量历史文本链接；统一按目标真实路径重算，历史叙事中的旧称保留。

## 被否决的替代方案

- **全盘照搬参考仓目录树（10-evidence / 20-deliverables / 30-decks …）**：会重写本仓内容结构与既有编号（文档里大量 E/L/O 锚点），且违背“内容保持本仓”；故只吸收治理机制。
- **保留 state.md 一锅端，只加几个链接**：fresh-agent 审计已经显示热区、债务、计数混在一起导致锚点与计数漂移；拆开成本小、收益高。
- **把工作底稿留在交付物层**：与“交付物是给读者的成品”冲突；移入 records 后交付物目录只含交付内容。
