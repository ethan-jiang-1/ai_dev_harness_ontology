---
plan_status: active
updated: 2026-12-17
scope: fresh-agent 审计问题修复 + 借鉴 ai_dev_sdlc_eval 的治理框架/流程/编码（内容仍为本仓内容）
---

# 框架迁移与审计修复推进计划（2026-12-17）

> **授权**：用户 2026-12-17 指示：先修 fresh-agent 评估发现的问题；再尽量迁移 `/Users/bowhead/ai_dev_sdlc_eval/` 的纪律（`AGENTS.md`）、文件/目录编码（时间、`re-xx` 等）与流程，让 harness 更易增长；内容必须仍是本仓自己的研究内容。
> **非目标**：不改研究结论方向、证据等级、E/L/O 内容判断；不引入参考仓的评估/审查结论；不执行仓内实验或业务代码。参考仓只借治理与增长方式。
> **验收**：`python3 meta/tools/check_repo.py` 达 0 errors / 0 warnings；所有现行入口、链接、路径与账本一致；提交时在 commit message 末尾记实跑 gate 结果。

## 0. 先修 fresh-agent 审计发现（P0）

- [ ] **撤回源残留**：`E-15` / CASEL 仍被列作现役或当前已核——修正 `meta/workflow/loading`、`10_topics/06-measure/feasibility/README.md`、`10_topics/06-measure/metrics/mechanism.md` 等现行页；仅保留带撤回日期的历史注。
- [ ] **账实不符**：state 的 withdrawn-L（44→按 claims 实算 37）、`objects.md` 头部 130/98→133/101（全表 H2 计数）、`README.md` 移出论文与撤回 E 计数；补相应机检。
- [ ] **HN signal 卡身份**：卡片 `admission` 与 manifest/state/正文统一；以宪章级别的明确例外/规则处理 community signal 留痕，计入总账但不能撑 E/L/交付物。
- [ ] **错误/过期指针**：`20_deliverables/README` 的单审计权威、`00_src/README` 的 `web/` 旧 lane 引用、`loading` 的 ADR 编号范围、`meta/README` 的 schema 位置、`README` 的材料卡形态描述。
- [ ] **权威链一致**：CHARTER §9 与 ADR 0012 / 根 AGENTS 的裁决链统一；宪章修改按用户本次授权记录到 decisions 案卷。
- [ ] **闸门语义**：让 check 的 0 warnings 要求与 AGENTS 声明一致；补 Check 10 的逐 ID caveat、withdrawn-L/对象口径等盲区（先按现有资料验证，不造数据）。

## 1. 治理骨架（吸纳参考仓的“一个家”与案卷/状态分家）

- [ ] `adr/` → `meta/adr/`；`meta/audits/`、`20_deliverables/_workpapers/` → `meta/records/`（audits/workpapers 子目录），全仓链接与 check 常量同步。
- [ ] 新增 `meta/records/decisions.md`（D-xx 人裁/授权登记）与 `meta/records/README.md`；把本次用户授权登记为 `D-01`。
- [ ] 拆分状态页：
  - `meta/status/current.md`：热区，现在做什么（≤3 目标 + 关闭条件 + 边界），不放计数；
  - `meta/status/open-items.md`：所有欠账与待裁项；
  - `meta/status/state.md`：保留为唯一计数账本；
  - `meta/status/state-log.md` → `meta/status/changelog.md`（历史流水）；
  - `meta/status/registry.md`：研究线索引（RE 号段、目录、状态、交付物映射）。
- [ ] 更新 `meta/README.md`、根 `AGENTS.md`、根 `README.md` 与各层入口到新结构。

## 2. 纪律与流程（把参考仓的写法落到本仓内容）

- [ ] 重写根 `AGENTS.md`（保持薄）：硬约束、**写边界（agent vs 人）**、**结论人所有**、任务路由（只读上限）、修复回路、提交前检查（失败即停）、承诺/授权记录入口；引入 commit `Gate:` 约定。
- [ ] 新增 `meta/rules/process.md`：研究线生命周期与刷新轮（触发条件 ≥3 份能改判断的新源或平台变更）；带日期轮次目录 `_rounds/<YYYY-MM-DD>-<slug>/` 与 `question-list.md` / `evidence-summary.md` / `changes.md`；把本仓现有 topic research protocol 内容迁入、不丢。
- [ ] `meta/workflow/checklist.md` → `meta/rules/gates.md`（提交前闸门与人工卫生清单的单一出处）；规则要么有能失败的检查、要么明确标“人”。
- [ ] 新模板：轮次三件套模板；新线/新子主题入口指向 RE registry 与 rounds 流程。
- [ ] 记录本次 fresh-agent 评估（两份独立 subagent 结果）到 `meta/records/2026-12-17-fresh-agent-clarity-review.md`，并在修复后写“已处理/仍欠”对照。

## 3. 文件/目录编码：RE 线、时间与稳定主键

- [ ] 六个派目录加 `re-` 号段：`10_topics/re-01-constraint` … `re-06-measure`（`00-harness` 保留为横切底座，不占 RE 线）；claim 号段 `01-Lxx` 等不改。
- [ ] 新增 `meta/status/registry.md`：`RE-01..RE-06` ↔ 目录、读者、claims/sources/frontier、相关交付物、基线/状态；`RE` 号不重排，新线取舍有规则。
- [ ] 每线 README/入口加 `line: RE-xx` 字段；全仓路径、`home:` 字段、check 常量与模板同步。
- [ ] 所有新增治理案卷/记录用日期前缀 `YYYY-MM-DD-<slug>.md`；一轮一个日期目录；历史文件迁移保留原日期名。

## 4. 收口

- [ ] 跑 `python3 meta/tools/check_repo.py` 到 0 errors / 0 warnings；新增路径的 links/anchors、ids、counts 全过。
- [ ] 更新 state/changelog/current/registry/open-items 与所有受影响的 README/AGENTS 指针。
- [ ] 用两个 fresh-context subagent 复评（与 2026-12-17 基线同维度打分），写结论与剩余欠账。
- [ ] 归档本计划（`plan_status: completed`，移入 `meta/archive/2026-12/plans/`），提交 commit，末尾附实跑 `Gate:` 行。

## 不做 / 明确的边界

- 不把研究判断改写成参考仓的判断；不引入 `10-evidence` / `M1` / `RE-05` 等参考仓内容。
- 不改 E/L/O 的含义与等级；本次只处理已发现的不一致、结构、账本、门禁与流程。
- 不开启新的研究线；不迁移历史内容到参考仓的目录树。
