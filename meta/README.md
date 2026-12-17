---
status: draft
updated: 2026-12-17
---

# meta/：治理层入口与索引

> **这是什么**：`meta/` 放**规则、流程、模板、状态、计划、案卷与自检工具**，不放内容判断（判断去 `10_topics/`，成品去 `20_deliverables/`）。
> **单一权威原则**：本页只做门牌与索引，不复述任何规则条文。最高约束在 [CHARTER](../CHARTER.md)，全局路由在 [AGENTS](../AGENTS.md)，工位门禁在 `00_src/AGENTS.md` / `10_topics/AGENTS.md` / `20_deliverables/AGENTS.md`，字段/枚举在 [schema](./schema.md)。冲突时：**CHARTER > schema / rules > 根 AGENTS > 工位 AGENTS > 各层 README**。
> 现行工作区只读 `schema.md`、`rules/`、`workflow/`、`meta/deliverables/`、`templates/`、`status/`、`plans/`、`tools/`；`records/`、`archive/` 是历史案卷/快照，**不作现行规则**；`adr/` 是结构决策。

## 30 秒：你要干什么，去哪里

| 你要做的事 | 去 | 代表性文件 |
|---|---|---|
| 查机器字段 / 枚举 / 证据阶梯 / 编号 | meta/ | [schema.md](./schema.md) |
| 查规则（写作 / 信息流 / 研究线流程 / 闸门 / 黑名单） | [rules/](./rules/README.md) | [conventions](./rules/conventions.md) · [information-flow](./rules/information-flow.md) · [process](./rules/process.md) · [gates](./rules/gates.md) |
| 按任务加载 / 交稿检查 / 子主题协议 / 扩展与并发 | [workflow/](./workflow/loading.md) · [rules/process](./rules/process.md) · [rules/gates](./rules/gates.md) | [loading](./workflow/loading.md) · [process](./rules/process.md) · [gates](./rules/gates.md) · [extension-points](./workflow/extension-points.md) · [working-agreements](./workflow/working-agreements.md) |
| 改/建交付物的定位与评分 | [meta/deliverables/](./deliverables/scope.md) | [scope](./deliverables/scope.md)（总索引，具体在各份 `SCOPE.md`）· [quality](./deliverables/quality.md)（评分卡） |
| 看现在到哪了（目标 / 唯一计数 / 欠账） | [status/](./status/README.md) | [current](./status/current.md) · [state](./status/state.md) · [registry](./status/registry.md) · [open-items](./status/open-items.md) |
| 看历史流水 / 授权裁决 / 审计 / 工作底稿 | [status/state-log](./status/state-log.md) · [records/](./records/README.md) | [decisions](./records/decisions.md) · [audits](./records/audits/2026-11-11-source-purge.md) · [workpapers](./records/workpapers/README.md) |
| 看现行推进计划（`plan_status: active` ≤ 1） | [plans/](./plans/README.md) | [plans/README](./plans/README.md)（非计划底稿放 [meta/records/workpapers/](./records/workpapers/README.md)） |
| 拿模板开新页（来源卡 / digest / 主题 / 子主题 / 轮次） | [templates/](./templates/src/paper-card.md) | [templates/src/](./templates/src/paper-card.md) · [templates/topics/](./templates/topics/note-template.md) · [round-template](./templates/topics/round-template/README.md) |
| 查结构决策 | [adr/](./adr/README.md) | 0001–0020（编号索引见该页） |
| 跑只读自检 | [tools/](./tools/README.md) | `python3 meta/tools/check_repo.py`（见 [tools/README](./tools/README.md)） |
| 查历史归档 | [archive/](./archive/2026-12/README.md) · [2026-11](./archive/2026-11/README.md) | 已归档计划与历史报告（**不作现行规则**） |

## 完整文件索引

### 根目录
- [schema.md](./schema.md)：全仓 frontmatter 字段、枚举、证据阶梯、阅读深度、编号前缀与校验规则的唯一权威。

### rules/ — 判据与流程（写之前对齐）
- [rules/README.md](./rules/README.md)：rules 索引与边界。
- [rules/conventions.md](./rules/conventions.md)：写作约定、干货本质与五问、长期质量三测试、引用与台账纪律（字段定义以 `schema.md` 为准）。
- [rules/information-flow.md](./rules/information-flow.md)：`00_src/` / `10_topics/` / `20_deliverables/` 三层读者、文体、层间接口。
- [rules/process.md](./rules/process.md)：RE 研究线、刷新轮（`_rounds/YYYY-MM-DD-<slug>/` 三件套）与子主题生长。
- [rules/gates.md](./rules/gates.md)：提交前机械闸门 + 人工卫生清单。
- [rules/excluded-sources.md](./rules/excluded-sources.md)：来源黑名单（禁读/禁引），采/引前必查。
- [rules/source-types.md](./rules/source-types.md)：素材类型与证据天花板。
- [rules/staleness.md](./rules/staleness.md)：6 个月重审、观察期转正与过期退场规则。

### workflow/ — 加载与协作（按任务做）
- [workflow/loading.md](./workflow/loading.md)：渐进披露、15 分钟/接手路径、按任务加载与反向倒查。
- [workflow/extension-points.md](./workflow/extension-points.md)：往哪里加东西不用改结构 + 同步矩阵。
- [workflow/working-agreements.md](./workflow/working-agreements.md)：多 Agent 并发写、交接与提交门禁。

### status/ — 状态与账本
- [status/current.md](./status/current.md)：**现在做什么**（≤3 目标 + 边界）。
- [status/state.md](./status/state.md)：**唯一计数账本**与最后自检。
- [status/registry.md](./status/registry.md)：六条 RE 线索引（`RE-01..RE-06`）。
- [status/open-items.md](./status/open-items.md)：已知债务与未办事项。
- [status/state-log.md](./status/state-log.md)：历史流水。
- [status/term-baseline.md](./status/term-baseline.md) · [status/models.md](./status/models.md)。

### records/ — 历史案卷（只追加）
- [records/README.md](./records/README.md)：案卷索引。
- [records/decisions.md](./records/decisions.md)：人裁 / owner 授权登记（D-xx）。
- [records/audits/](./records/audits/2026-11-11-source-purge.md)：准入、术语与质量审计。
- [records/workpapers/README.md](./records/workpapers/README.md)：交付物冷读、评分、内容审计工作底稿。

### adr/ — 结构决策
- [adr/README.md](./adr/README.md)：决策索引；一决策一文件，记录“为什么长这样”。

### meta/deliverables/ — 交付物治理
- [meta/deliverables/scope.md](./deliverables/scope.md)：四份交付物定位总索引与共用红线（每份权威在自己的 `SCOPE.md`）。
- [meta/deliverables/quality.md](./deliverables/quality.md)：质量评分卡（12 维 + 5 门槛 + 抽样协议）。

### templates/ — 全仓模板唯一家
- `templates/src/`：[paper-card](./templates/src/paper-card.md) · [paper-digest](./templates/src/paper-digest.md) · [material-card](./templates/src/material-card.md) · [open-source-card](./templates/src/open-source-card.md) · [open-source-digest](./templates/src/open-source-digest.md) · [open-source-code-map](./templates/src/open-source-code-map.md)
- `templates/topics/`：[note-template](./templates/topics/note-template.md) · [subtopic-template](./templates/topics/subtopic-template/README.md) · [round-template](./templates/topics/round-template/README.md)

### plans/ · tools/ · archive/
- [plans/README.md](./plans/README.md)：有 `plan_status` 的推进计划（`active` ≤ 1）。
- [tools/README.md](./tools/README.md) · [tools/check_repo.py](./tools/check_repo.py)：只读自检（[ADR 0005](adr/0005-repo-self-check.md)）。
- [archive/2026-11/](./archive/2026-11/README.md) · [archive/2026-12/](./archive/2026-12/README.md)：已完结的计划（`plans/`）、全审与历史报告；均不作现行规则。

## 维护约束（防止本文件膨胀）

- 本文件**只指路、不复述规则条文**；与 `CHARTER` / `schema.md` / `rules/` 冲突时，改本文件，不改规则。
- 子目录增删时同步更新上表；不要把 `meta/` 变成第二个内容判断层。
