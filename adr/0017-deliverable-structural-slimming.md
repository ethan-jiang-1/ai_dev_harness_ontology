---
status: draft
updated: 2026-11-28
---

# ADR 0017：交付物轻量化减脂与零跳号连续编号

- 日期：2026-11-28
- 状态：接受

## 背景

在 [ADR 0014](./0014-deliverable-scope-single-home.md) 与 [ADR 0015](./0015-retire-04-and-renumber-05-to-10.md) 确立四份交付物（`01 / 02 / 03 / 10`）与独立 `SCOPE.md` 契约之后，2026-11-28 的深度诊断与读者实测暴露了五处结构与命名摩擦：

1. **空壳微文件冗余**：`01/02/03` 下存在 7 个仅 11–24 行的子目录 `README.md`，纯重复父级 `README.md` 索引。
2. **单文件套娃目录**：`01-capability-status/03-capabilities/` 整层目录只放了 1 个 `README.md`。
3. **顶层编号起点错位与跳号**：原 2026-11-12 IA 方案把隐式 `01` 留给了无编号的 `README.md`，导致四份交付物的**第一个子目录全叫 `02-sections/`**（连只有 1 个目录的 `10-production-landscape/` 也叫 `02-sections/`），`01` 甚至从 `02-sections/` 直接跳到 `09-data/`。
4. **目录内文件名大量跳号与补丁插号**：`01` 内部出现 `00..05 → 09 → 90..93`；`03` 内部缺 `03-`、且把「§6 关系与维护」塞成 `94-relations.md`、顶层还并列 `05-evidence/` 与散落的 `05-appendix-constraint-spectrum.md`（并残留旧名 `09-appendix`）；`10` 内部出现补丁号 `04b-okf-wiki.md` 并跳到 `90-sources.md`；`02` 的配方目录原按跳号 `00/01/04/06/07/10/12` 命名，改 `rXX-` 后又出现 `r06-r08-r09` 排在 `r07` 前的字典序视觉混乱。
5. **正文与查阅页混放**：`90+` 术语表、口径页、模板页与主线章节塞在同一目录，读者打开文件树第一眼分不清哪些是主线、哪些是查阅附录。

## 决策

**严格保留 `01 / 02 / 03 / 10` 四份顶层目录与各自 `SCOPE.md` 不变**（`01–03` 谈你的项目三层，`10` 谈世界实证层，见 ADR 0015），对四份交付物内部实施**轻量化减脂 + 全层级零跳号 `01..N` 连续编号**：

1. **删除 7 个纯重复的 11–24 行子目录空壳 `README.md`**，父级 `README.md` 直接给出子目录具体文件链接；保留索引 8 张数据底稿的 `01/03-data/README.md`，以及总览页 `02/02-recipes/README.md`、`03/02-positions/README.md`。
2. **消解 `01/03-capabilities/` 单文件套娃与 `03` 顶层散落附录**：能力主体并入 `01/01-chapters/04-capabilities.md`；长版约束强度谱归入 `03/05-reference/01-constraint-spectrum.md`；彻底清除 `09-appendix` 残余。
3. **正文与查阅页分目录，全层级严格从 `01-` 起连续递增（零跳号、零 `04b`、零 `90+`）**：
   - **`01-capability-status/`**：
     - `01-chapters/`：`01-overview.md` → `02-guide.md` → `03-map.md` → `04-capabilities.md` → `05-boundaries.md` → `06-acceptance.md` → `07-decision-record.md`
     - `02-reference/`：`01-glossary.md` → `02-canonical.md` → `03-k-ladder.md` → `04-templates.md`
     - `03-data/`：工作底稿（沿用既有 `e3..e8` / `p0..p2` 底稿名）
   - **`02-engineering-playbook/`**：
     - `01-chapters/`：`01-overview.md` → `02-guide.md` → `03-map.md` → `04-approach.md` → `05-boundaries.md` → `06-acceptance.md`
     - `02-recipes/`：`README.md` + `01-readiness-r00.md` → `02-knowledge-r01-r03.md` → `03-judgment-r04-r05.md` → `04-constraint-r06-r08-r09.md` → `05-state-r07.md` → `06-offline-obda-r10-r11.md` → `07-regulated-r12.md`（连续序号 `01..07` 管阅读顺序，后缀 `-rXX` 显式标明所含配方编号，两全其美）
     - `03-operations/`：`01-ledger.md` → `02-evaluation.md` → `03-cost.md` → `04-rollout.md` → `05-domains.md`
     - `04-appendices/`：`01-interfaces.md` → `02-traceability.md` → `03-case.md` → `04-artifact-pack.md` → `05-glossary.md` → `06-canonical.md`
   - **`03-mechanism-reference/`**：
     - `01-chapters/`：`01-overview.md` → `02-guide.md` → `03-map.md` → `04-boundaries.md` → `05-acceptance.md` → `06-relations.md`
     - `02-positions/`：`README.md` + `01-context.md` → `07-outside.md`
     - `03-across-positions/`：`01-coverage.md` → `02-execution-forms.md` → `03-measurement.md`
     - `04-evidence/`：`01-ledger.md` → `02-boundaries.md` → `03-gaps.md`
     - `05-reference/`：`01-glossary.md` → `02-placement.md` → `03-reader-checks.md` → `04-templates.md` → `05-claim-walkthrough.md`（原历史长版 `01-constraint-spectrum.md` 已于同日三轮清查迁入 `meta/archive/2026-11/03-constraint-spectrum-legacy.md`）
   - **`10-production-landscape/`**：
     - `01-chapters/`：`01-overview.md` → `02-guide.md` → `03-map.md` → `04-us.md` → `05-china.md` → `06-okf-wiki.md` → `07-economics.md` → `08-cases.md` → `09-decision.md` → `10-boundaries.md` → `11-sources.md`
4. **机检固化（Check 15）**：`meta/tools/check_repo.py` 新增只读 Check 15，强制校验四份交付物所有子目录与文件前缀从 `01-` 起连续递增，杜绝任何 `02-sections`、`04b`、`09-` 跳号或 `90+` 回流。
5. **历史归档链接处置延续 ADR 0015 原则**：现役文件全量更新为新路径与新标签；`meta/archive/`、`20_deliverables/_workpapers/` 与 `meta/status/state-log.md` 保留历史叙事文字，仅同步相对链接目标以保证零坏链。

## 被否决的替代方案

- **保留 `02-sections/` 与 `90+` 查阅页跳号**：对初次打开文件树的读者持续造成“缺少 01 / 缺少 03..08 / 为什么有 04b 和 94”的认知负担。
- **仅用 `r00 / r01-r03 / r06-r08-r09 / r07` 不加连续序号**：`r06-r08-r09` 在文件树中排在 `r07` 前，且与同仓其余 `01..N` 命名习惯割裂。
- **合并四份交付物或改写 `10` 与 `01–03` 的分架**：违反 ADR 0014 / ADR 0015 的「谈你的项目 vs 谈世界」原则。

## 后果

- 交付物删除 7 个零信息量微壳、消解 1 层单文件套娃与 1 处顶层散落冲突；四份交付物任一目录从上到下均为严格 `01..N` 连续序列。
- 全仓 114 个 Markdown 文件相对链接同步更新，由 `python3 meta/tools/check_repo.py`（Checks 1–15）验证 0 坏链、0 坏锚、0 编号跳号。
