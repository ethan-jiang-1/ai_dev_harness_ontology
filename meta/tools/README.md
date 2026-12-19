---
status: draft
updated: 2026-12-19
---

# 自检与审计工具（Tools）

> **边界声明（[ADR 0005](../adr/0005-repo-self-check.md)、[CHARTER §5](../../CHARTER.md#5-唯一例外)）**：`meta/tools/` 是全仓唯一允许存在代码的目录，只放**只读一致性检查与健康盘点工具**，保持平铺一层、不承载研究逻辑、不联网、不引入运行时依赖、不生成研究结论。

## 怎么跑

在仓库根目录执行：

```bash
python3 meta/tools/check_repo.py                      # 全量门禁（默认以今日计算 probation 到期）
python3 meta/tools/check_repo.py --today 2027-05-12   # 指定基准日演练到期门禁
python3 meta/tools/audit_sources.py                   # 只读源健康、容量预警与 20_deliverables 影响面盘点
python3 meta/tools/audit_sources.py --source 2610.11768  # 单源变更精确影响面（10_topics + 20_deliverables 文件/行号）
python3 meta/tools/test_check_repo.py                 # seeded-fault 回归（27 项）
```

`check_repo.py` 退出码 `0` = 通过（**0 errors / 0 warnings**）；非零即存在硬错误或告警，修复前禁止提交。

`test_check_repo.py` 使用临时 hardlink 副本注入单一缺陷后跑 checker，覆盖：RE 薄页、内码阈值、撤回 ID 分段 caveat、state 计数、`first_admitted`、质量表 v1.3/复算、子主题 README 行数预算、交付物阅读顺序、`loading.md` 不引归档、`manifest.md` `source_type` 枚举/卡片一致、`digest.md` 禁止重复准入字段、`probation` 到期告警与报错、`conclusions.md` 引用注记守卫、`quality_score` 导入异常显式报错。退出码 `0` 才表示检查本身没被静默改坏。

## [`check_repo.py`](./check_repo.py) 查什么（Checks 1–26）

> 已重构为按领域命名的模块化函数（单文件平铺，遵循 ADR 0005）；`quality_score` 导入异常不再静默跳过，改为显式 ERROR；扫描默认排除 `{".git", ".tmp-venv", ".pi", ".reader-proxy-pack"}`。

| 检查项 | 查什么 | 失败怎么修 |
|---|---|---|
| 1–1b. 相对链接、锚点与坏链 | 所有 `.md` 内部相对链接与 `#fragment` 命中；禁止嵌套坏链 | 修复路径或目标锚点 |
| 2–2b. frontmatter 枚举与计划卫生 | 合法枚举（按 [schema](../schema.md)）、`plan_status` / workpaper 分家、`meta/plans/` `active` ≤ 1 | 修正枚举或收口旧计划 |
| 3. 编号定义 | `E-xx` / `Q-xx` / `C-xx` / `0x-L<n>` 在 `conclusions.md` 或对应派 `claims.md` 有定义 | 补定义或改引用 |
| 4–4d. 论文、路线 B、交付契约与薄页 | 论文必备文件/PDF、home/subtopic、`evidence_role`/`execution_form`、现役 E 含 `**做法` + 程序页链接、`SCOPE.md`+`README.md`、薄页自标 | 补齐缺失文件、字段或链接 |
| 5. 论文清单覆盖 | `papers/manifest.md` 行数与 `00_src/papers/` 目录一致且含「准入」列 | 同步 manifest |
| 6–6d. 开源与材料卡台账 | 开源 `commit` pin/`last_push`/seam 一致；四条材料卡 lane 准入字段齐全；`00_src/manifest.md` 计数与卡片 `admission` 一致 | 补字段或同步双账 |
| 7–7b. 结论等级与 `state.md` 计数 | 结论表统计与无 caveat 的撤回引用告警（7a）；`state.md` md/论文/开源/材料卡/形态/结论计数对账（7b） | 修正源头或刷新 `state.md` |
| 8. 汇总输出与零告警判据 | 打印文件/源/ID/密度汇总；存在任一 error 或 warning 均退出码 `1` | 清零 errors 与 warnings |
| 9. 硬对象注册表（告警） | `10_topics/objects.md` 列数、唯一 ID、空字段、硬度枚举、地址与锚点、跨页未定义 `O-xx` 与 `state.md` 对象总数 | 补注册或修地址锚点 |
| 10. 防复入、死路径与撤回 caveat | 黑名单 ID 不得重新入库；无死 `00_src/` 反引号路径；活跃页及 `conclusions.md` 引用注记中撤回 E/L/O 必逐句带 caveat；准入五字段与 `probation` `first_admitted` 齐备 | 清引用、补 caveat 或补 `first_admitted` |
| 11. SVG 合法性、自包含与时效门 | XML 合法、无坏/跨份图链（ERROR）、无孤儿图、关键总览图不陈旧、`START` 与四份 `01-overview.md` 有图 | 修 XML/链接、补图或刷新 SVG |
| 12–12b. `state.md` 全字段与评分复算 | 动态校核 `L`/withdrawn-L、`probation` 细分、`01/02` A/B/C/gap、`10` A 类、`objects.md` 头部计数；2026-12 起质量复评表调用 `quality_score.py` 必可复算（导入失败亦 ERROR）；拦截 O-F14 可加性旧措辞 | 刷新账本或修正评分表 |
| 13. 补丁腐化与跨份同步门 | 拦截退役交付物残余号与内部实验/时间盒泄露（ERROR）；告警升级章残留旧契约词与跨份 Wave-2 断流 | 换血重写主体章或同步下游 |
| 14. 内容卫生仪表盘（告警） | 主章散文内码密度（`> 2.0/1k` 告警）、顶层免责墙与主观日历排期页数 | 按[品控五条](../rules/conventions.md#交付物内容品控五条)清理 |
| 15. 编号连续与旧路径防回流（ADR 0017） | `01/02/03/10` 子目录/文件/`# H1` 严格 `01..N`；拦截 ADR 0017 前旧目录名 | 按 ADR 0017 规范命名 |
| 16. JSON 语法与 W 表一致 | 真 `json.loads()` 解析 `02` 全部 ` ```json ` 块；校验 `01`/`02`/`03` W 表 `W-01..W-06` | 修 JSON 或同步 W 表 |
| 17. 上游防噪与摘要契约（告警） | 拦截 `probation` 论文自述 0 实验/纯概念；论文 `digest.md` 含 `enabler` 与 `## 8.` | 清退噪源或补全 digest |
| 18. 1+3 指令层门禁卫生（ADR 0012） | 根与三工位 `AGENTS.md` 齐全、行数上限（90/80/80/80）且禁硬编码动态计数 | 精简并改为指针 |
| 19. 流水线目录命名（ADR 0019） | `00_src/`、`10_topics/`、`20_deliverables/` 存在且旧顶层目录/路径未回流 | 使用编号顶层路径 |
| 20. 治理结构与 RE 线（ADR 0020） | 治理入口齐全、旧结构未复活、`re-01..06-*` 与 `line:`/registry 对齐、`current.md` 目标 ≤ 3 | 修入口或归并热区 |
| 21. 渐进披露入口契约 | 子主题 README ≤ 80 行；四份交付物 README 有 `## 阅读顺序`、guide 有「不要先读/不读」；`loading.md` 不引归档 | 细节下沉或补入口 |
| 22. `00_src/manifest.md` `source_type`  parity | §2 材料卡行 `source_type` 须在 [schema.md](../schema.md) 枚举内且与对应 `.card.md` 一致 | 修 manifest 影子枚举或核对卡字段 |
| 23. `digest.md` 禁重复准入字段 | `00_src/**/digest.md` 不得重复写 `admission` / `gate_checked` / `first_admitted`（卡片为唯一权威） | 从 digest 删除重复字段，只留卡片 |
| 24. `probation` 6 个月到期门 | 基于 `first_admitted + 6 个月` 对比 `--today`（默认当天）：剩余 ≤ 30 天 WARNING，超期 ERROR | 补第二独立信号转正，或按期退回 `signal` 留墓碑 |
| 25. `papers/manifest.md` `admission` parity | `papers/manifest.md` 行准入状态须与对应论文 `card.md` 一致 | 同步 manifest 或卡片 |
| 26. 标准卡 `gate: standard-in-force` | `00_src/standards/` 下 `admitted` 卡须显式标注 `gate: standard-in-force`（CHARTER §4.4.1） | 补齐 `gate:` 并核对 `liveness` 维护日期 |

## [`audit_sources.py`](./audit_sources.py)：滚动研究健康与交付物影响面盘点

面向滚动研究探索与 `20_deliverables/` 最终回报点，输出五张只读报表：

1. `probation` 6 个月到期倒计时（仅解析正向结构化 `I1:..I5:` 信号键，不被否定免责声明误导）+ **波及的活跃 `E-xx` 与 `20_deliverables/` 文件数**；
2. Owner 待裁队列：非标准类 `admitted` 中不足 2 信号或缺 `I1–I3` 的卡（如 `Glyph`/`FIRME`/`qlever`/`great-expectations`）、`talk`/`survey` 准入项（如 `qcon`）、缺 `gate: standard-in-force` 的标准卡；
3. 各 lane / 各 RE 线距 [extension-points.md](../workflow/extension-points.md) 拆分阈值（`30` / `12`）的容量预警；
4. `10_topics/conclusions.md` 总字节（`≥42KB` 单次读取悬崖预警）与超 `1,400B` 肥胖行监控；
5. `01/02/03/10` 对活跃 `E-xx` 的覆盖与 `probation` 暴露面；同时支持 `--source <slug>` 打印单源变更对 `10_topics/` 与 `20_deliverables/` 的精确波及行号。

## [`quality_score.py`](./quality_score.py)：质量复评分复算

质量复评报告的“总分”必须由 12 维单元格按权重算出，不能手抄。写完报告后跑：

```bash
python3 meta/tools/quality_score.py meta/records/workpapers/<quality-review>.md
```

只读，不写文件；总分行不一致返回非零并打印 `MISMATCH`。修改 rubric 维度/权重时须同步本工具并重跑四份。

## 它不查什么

- **不判证据质量与文体**：干货五问、证据等级是否过度外推、交付物是否符合 `SCOPE.md` 初心，靠 [gates](../rules/gates.md) 与 [quality](../deliverables/quality.md) 人工审查。
- **不验外部 URL**：只读、不联网。
- **不替人改文件**：发现错误只报错退出。
