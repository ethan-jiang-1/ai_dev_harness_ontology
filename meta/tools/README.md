---
status: draft
updated: 2026-12-17
---

# 自检工具（Tools）

> **边界声明（[ADR 0005](../adr/0005-repo-self-check.md)、[CHARTER §5](../../CHARTER.md#5-唯一例外)）**：`meta/tools/` 是全仓唯一允许存在代码的目录，只放**只读一致性检查工具**，不承载研究逻辑、不联网、不引入运行时依赖、不生成研究结论。

## 怎么跑

在仓库根目录执行：

```bash
python3 meta/tools/check_repo.py
```

退出码 `0` = 通过（**0 errors / 0 warnings**）；非零即存在硬错误或告警，修复前禁止提交。

改 checker 后跑 seeded-fault 回归：`python3 meta/tools/test_check_repo.py`（11 项：RE 薄页、内码阈值、撤回 ID 分段 caveat、state 计数、`first_admitted`、质量表 v1.3/复算、子主题 README 行数预算、交付物阅读顺序、loading 不引归档）。退出码 0 才表示检查本身没被静默改坏。

## [`check_repo.py`](./check_repo.py) 查什么

| 检查项 | 查什么 | 失败怎么修 |
|---|---|---|
| 1. 相对链接与锚点 | 所有 `.md` 内部相对链接存在，且 `#fragment` 命中目标标题 slug 或 `<a id>`；禁止 `]( [` 嵌套坏链 | 修复路径或目标锚点 |
| 2. frontmatter 枚举 | `status`、`source_type`、`reading`、`provenance`、`quality`、`experiment_status`、`deliverable_status`、`seam`、`execution_form`、`evidence_role`、`admission`、`standing`、`plan_status` 是否合法 | 按 [schema](../schema.md) 修正值 |
| 3. 编号定义 | `E-xx` / `Q-xx` / `C-xx` / `0x-L<n>` 在 `conclusions.md` 或对应派 `claims.md` 有定义 | 补定义或改引用 |
| 4. 论文与开源清单 | 目录结构、PDF/`paper.md`/`card.md`/`digest.md`、`manifest` 行数、commit pin、`last_push` / `published` ≥ `2026-06-01`、`evidence_role`/`execution_form` | 补齐缺失文件或字段 |
| 5. 路线 B 与交付契约 | 现役 `E-xx` 含 `**做法` 与程序页链接；每份 `20_deliverables/NN-*/` 含 `SCOPE.md` + `README.md` | 补做法链接或 `SCOPE.md` |
| 6. 准入与防复入卫生 | `00_src/{standards,production,engineering,conferences}`、`papers`、`open-source` 准入五字段齐全（`probation` 另含 `first_admitted`）；[黑名单](../rules/excluded-sources.md) ID 未重新入库；无死 `00_src/` 反引号路径；无未加 caveat 的撤回 E/L/O | 清理撤回引用、补 caveat 或移出违禁源 |
| 7. 计数与计划卫生 | [state.md](../status/state.md) 的 md/论文/开源/材料卡/`execution_form`/结论/硬对象计数与文件树一致；`meta/plans/` 中 `plan_status: active` ≤ 1 | 先修源头或刷新 `state.md` |
| 11. SVG 合法性、覆面与时效门 | `20_deliverables/**/*.svg` XML 合法、无坏图链（ERROR）、无孤儿图、关键总览图不落后于当前计数，且 `START.md` 与四份 `01-overview.md` 均嵌入至少 1 张合法 SVG（WARNING） | 修 XML/链接、补图或刷新 SVG |
| 12. `state.md` 全字段校核 | 动态校核 `L` 总数、withdrawn-L 数、论文/开源/材料卡 `probation` 细分、`01`/`02` A/B/C/gap（解析不到亦告警防空转）、`10` A 类条数，以及 `objects.md` 头部注册/现存/撤回/类型/硬度计数；对 2026-12 起的质量复评报告调用 `quality_score.py`，总分表不可复算即 ERROR | 刷新 `state.md`、`objects.md`、源头计数或评分表 |
| 13. 补丁腐化与跨份同步门 | 拦截退役交付物残余号（`09-appendix`/`支撑 04`/`支撑 05`/`R9（设计）` 等，ERROR）；告警已升档主体章残留撤回实操词与 `START`/`03` 跨份 Wave-2 断流 | 换血重写主体章或同步下游 |
| 14. 内容卫生仪表盘（只告警） | 统计 `01/02/03/10` 正文散文内码密度（主章超 `2.0/1k` 自动告警），并汇总顶层免责墙与主观日历排期页数 | 按 [conventions 交付物内容品控五条](../rules/conventions.md#交付物内容品控五条) 逐章清理 |
| 15. 交付物编号、章号与旧名防回流（ADR 0017） | 校验 `01/02/03/10` 所有子目录、正文文件与 `01-chapters/NN-*.md` 的 `# H1` 章号严格 `01..N` 连续对齐，并拦截 `AGENTS`/`README`/`20_deliverables/`/`meta/{rules,workflow,deliverables}/` 中的 ADR 0017 前旧目录名残留（ERROR） | 按 [ADR 0017](../adr/0017-deliverable-structural-slimming.md) 规范命名 |
| 16. `02` JSON 语法与跨份 W 表一致 | 真 `json.loads()` 解析 `02-engineering-playbook` 全部 ` ```json ` 代码块（零注释）；校验 `01`/`02`/`03` W 表核心行（`W-01..W-06`）一致 | 修合法 JSON 或同步 W 表 |
| 17. 上游防噪与摘要契约（只告警） | 拦截 `probation` 论文自述 0 实验/纯概念；检查论文 `digest.md` 必含 `enabler` 与 `## 8.` 锚点 | 清退噪源或补全 digest 节 |
| 18. 1+3 指令层门禁卫生（ADR 0012） | 校验根 `AGENTS.md` 及 `00_src/`、`10_topics/`、`20_deliverables/` 三份工位 `AGENTS.md` 齐全、未超行数防膨胀上限（根 ≤ 90 行、工位 ≤ 80 行），并拦截四份 `AGENTS.md` 内硬编码动态计数（ERROR） | 补齐/精简 `AGENTS.md` 并移除动态计数 |
| 19. 流水线目录命名（ADR 0019） | 校验 `00_src/`、`10_topics/`、`20_deliverables/` 三个顶层工位目录存在且旧顶层目录未复活；拦截根与三工位入口 `README.md` / `AGENTS.md` 回写旧 `src/`、`topics/`、`deliverables/` 路径 | 按 [ADR 0019](../adr/0019-numbered-pipeline-directories.md) 使用带编号的顶层路径 |
| 20. 治理结构与 RE 线（ADR 0020） | 检查 `meta/adr/`、`meta/records/`、`meta/status/{current,registry,open-items}.md` 等治理入口存在；旧 `adr/`、`meta/audits/`、`20_deliverables/_workpapers/` 不复现；`10_topics/re-01..06-*` 与 `line: RE-NN` / registry 对齐；`current.md` 目标 ≤3 | 按 [ADR 0020](../adr/0020-governance-framework-adoption.md) 修入口、补 registry 或归并 hot zone |
| 21. 渐进披露入口契约 | 子主题 README ≤ 80 行（一屏 dashboard）；四份交付物 README 有 `## 阅读顺序`，且 `01-chapters/02-guide.md` 有「不要先读」/「不读」清单；`loading.md` 不把归档当默认加载路径 | 按 [process §10](../rules/process.md#10-readme-是-index不是正文) 把细节下沉到 `mechanism.md`/`findings.md`，或补阅读顺序/不读清单/改用当前路径 |

## 它不查什么

- **不判证据质量与文体**：干货五问、证据等级是否过度外推、交付物是否符合 `SCOPE.md` 初心，靠 [gates](../rules/gates.md) 与 [quality](../deliverables/quality.md) 人工审查。
- **不验外部 URL**：只读、不联网。
- **不替人改文件**：发现错误只报错退出。

## [`quality_score.py`](./quality_score.py)：质量复评分复算

质量复评报告的“总分”必须由 12 维单元格按权重算出，不能手抄。写完报告后跑：

```bash
python3 meta/tools/quality_score.py meta/records/workpapers/<quality-review>.md
```

它会识别 `维 | 权重 | 01/02/03/10` 的表格、重算 /100 总分与 A–D 簇分；报告中的总分行若不一致，返回非零并打印 `MISMATCH`。只读，不写文件；修改 rubric 维度/权重时须同步本工具并重跑四份。


## [`test_check_repo.py`](./test_check_repo.py)：seeded-fault 回归

用一份临时 hardlink 副本注入单一缺陷后跑 checker，覆盖：RE 重命名后薄页扫描、主章内码阈值、逐句撤回 ID caveat、state md 计数、probation 卡 `first_admitted`。不会修改当前 worktree。
