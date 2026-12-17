---
plan_status: completed
updated: 2026-12-17
scope: fresh-agent 审计问题修复 + 借鉴 ai_dev_sdlc_eval 的治理框架/流程/编码（内容仍为本仓内容）
---

# 框架迁移与审计修复推进计划（2026-12-17）

> **授权**：用户 2026-12-17 指示：先修 fresh-agent 评估发现的问题；再尽量迁移 `/Users/bowhead/ai_dev_sdlc_eval/` 的纪律（`AGENTS.md`）、文件/目录编码（时间、`re-xx` 等）与流程，让 harness 更易增长；内容必须仍是本仓自己的研究内容。授权登记见 [D-01](../../../records/decisions.md)。
> **非目标**：不改研究结论方向、证据等级、E/L/O 内容判断；不引入参考仓的评估/审查结论；不执行仓内实验或业务代码。参考仓只借治理与增长方式。
> **验收**：`python3 meta/tools/check_repo.py` 达 0 errors / 0 warnings；所有现行入口、链接、路径与账本一致；提交时在 commit message 末尾记实跑 gate 结果。

## 0. 先修 fresh-agent 审计发现（P0）

- [x] **撤回源残留**：清理 `E-15` / CASEL 的现行页引用（loading、feasibility、metrics）；仅保留带撤回日期的历史注。
- [x] **账实不符**：state 的 withdrawn-L（44→37）、`objects.md` 头部（130/98→133/101、类型/硬度全表计数）、`README.md` 移出源与撤回 E 计数；补 state/objects 机检。
- [x] **HN signal 卡身份**：卡片 `admission: signal` 与 manifest/state/正文一致；[CHARTER §5 EX-02](../../../../CHARTER.md#5-唯一例外) 登记唯一边界；新增 manifest ↔ 卡片 admission 机检。
- [x] **错误/过期指针**：`20_deliverables/README` 两轮审计、`00_src/README` 去掉 `web/` 旧 lane、`loading` 去掉固定 ADR 编号上界、`meta/README` schema 位置、`README` 材料卡形态、`meta/records/README` 搬入说明。
- [x] **权威链一致**：CHARTER §9 与 ADR 0012 / 根 AGENTS 统一为 `CHARTER > meta/schema & meta/rules > AGENTS > 工位 AGENTS > 各层 README`；D-01 登记授权。
- [x] **闸门语义**：check warnings 也失败；补 withdrawn-L、objects 头部、manifest/卡 admission、loading“有效主力”短语保护；通用逐 ID caveat 守卫留作 [D8](../../../status/open-items.md)（不造数据）。

## 1. 治理骨架（吸纳参考仓的“一个家”与案卷/状态分家）

- [x] `adr/` → `meta/adr/`；`meta/audits/`、`20_deliverables/_workpapers/` → `meta/records/audits/`、`meta/records/workpapers/`；全仓链接与 check 常量同步。
- [x] 新增 `meta/records/decisions.md`（D-xx 授权/裁决；D-01/D-02）与 `meta/records/README.md`。
- [x] 拆分状态页：`current.md`（热区 ≤3 目标+边界）、`open-items.md`（欠账）、`state.md`（唯一计数）、`registry.md`（RE 线）、`state-log.md`（历史；**未改名**为 changelog，保留既有名称）。
- [x] 重写 `meta/README.md`、根 `README.md`、三份工位 AGENTS 与 `meta/workflow/loading` 的入口指针。

## 2. 纪律与流程（把参考仓的写法落到本仓内容）

- [x] 重写根 `AGENTS.md`（68 行）：写边界、结论人所有、只读上限、修复回路、提交前闸门、`Gate:` 行约定。
- [x] `meta/rules/process.md`：研究线生命周期、刷新轮（触发 ≥3 份可改判断新源/平台变更）、`_rounds/<YYYY-MM-DD>-<slug>/` 三件套（question-list / evidence-summary / changes）、单写者与跨线轮；保留原 topic protocol 全部内容。
- [x] `meta/workflow/checklist.md` → `meta/rules/gates.md`（机械闸门 + 人工卫生清单 + 提交收口单一出处）。
- [x] 新模板：`meta/templates/topics/round-template/` 三件套 + 跨线 [`10_topics/_rounds/`](../../../../10_topics/_rounds/README.md)；新线/子主题入口指向 registry 与 process。
- [x] 记录本次 fresh-agent 评估（两份独立 subagent 结果）到 [`meta/records/2026-12-17-fresh-agent-clarity-review.md`](../../../records/2026-12-17-fresh-agent-clarity-review.md)，复评结果待追加。

## 3. 文件/目录编码：RE 线、时间与稳定主键

- [x] 六个派目录加 `re-` 号段：`10_topics/re-01-constraint` … `re-06-measure`（`00-harness` 保留为横切底座）；claim 号段 `01-Lxx` 等不改。
- [x] `meta/status/registry.md`：`RE-01..RE-06` ↔ 目录、问题、主文件；号段不重排；新线经 ADR + registry + process。
- [x] 每线 README 加 `line: RE-xx`；全仓路径、`home:` 字段、check 常量与模板同步；Check 20 守门。
- [x] 新增治理案卷/记录用日期前缀；轮次用日期目录；历史文件迁移保留原日期名。

## 4. 收口

- [x] `python3 meta/tools/check_repo.py` 0 errors / 0 warnings（当前 675 md；Checks 1–20）。
- [x] 更新 state / current / registry / open-items / state-log 与受影响的 README/AGENTS 指针。
- [x] 用两个 fresh-context subagent 复评（与 2026-12-17 基线同维度打分）：overall 7.6 / ~7.8（基线 7.45 / 7.0）；结论、已处理项与剩余欠账见 [评审记录](../../../records/2026-12-17-fresh-agent-clarity-review.md)。
- [x] 归档本计划（`plan_status: completed`，移入 `meta/archive/2026-12/plans/`），提交 commit，末尾附实跑 `Gate:` 行。

## 不做 / 明确的边界

- 不把研究判断改写成参考仓的判断；不引入 `10-evidence` / `re-NN` 之外的参考仓内容域、A–F 断言分级、`live-with-pending`、`00-intake` 与 `L1–L3` 验证制度。
- 不改 E/L/O 的含义与等级；本次只处理已发现的不一致、结构、账本、门禁与流程。
- 不开启新的研究线；不迁移历史内容到参考仓的目录树。
