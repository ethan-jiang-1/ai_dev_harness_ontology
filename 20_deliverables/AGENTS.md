---
updated: 2026-12-17
---

# 20_deliverables/AGENTS.md — 交付层抽取与品控门禁

> **裁决顺序（[ADR 0012](../meta/adr/0012-instruction-layer-single-home.md)）**：[CHARTER](../CHARTER.md) > [meta/schema](../meta/schema.md) / [meta/rules](../meta/README.md) > 根目录 [AGENTS.md](../AGENTS.md) > 本页 > [meta/deliverables/scope.md](../meta/deliverables/scope.md) > 各份 `SCOPE.md` > README；[quality](../meta/deliverables/quality.md) 是评分口径，不参与规则裁决。本页是改/建交付物时的**薄门禁卡**，不复制各份 `SCOPE.md` 正文与动态计数。

## 1. 四条不可逾越的抽取红线

1. **只抽不增，先读 `SCOPE.md`**：动笔前必读目标交付物的 `SCOPE.md`（初心/定性/边界/红线）。交付物**绝不新增 `10_topics/` 里不存在的判断**；答不了初心问题就诚实标 `gap`，严禁偷换问题。
2. **只引活跃 `E/C/O`，严禁越层**：交付物主路径面向人、自包含（不要求读者打开 `10_topics/` 就能完成任务）；出处仅可引活跃 `E-xx` / `C-xx` / `O-xx` 并附 `mechanism.md` 链接（标「可选」），**严禁直引局部 `0[1-6]-L\d+` 或未经消化的 `00_src/`**，严禁把已撤回源当活证据。发现上游有错先走根 [AGENTS.md](../AGENTS.md) 修复回路。
3. **01–03 与 10 严格分架**：`01`（判断）/ `02`（实施）/ `03`（机制）谈「你的项目」；`10` 谈「业界真实生产现状」，**严禁向 `10` 混入学术基准、编码代理博客或合成示例**，也不把 `10` 排成 `01–03` 的第 4 步（[ADR 0015](../meta/adr/0015-retire-04-and-renumber-05-to-10.md)）。
4. **术语守 N/local 口径**：定义只引 `N:` 规范标准，工作词标 `local` 首现解释，不把论文实验条件（如 `K0–K4`）写成行业成熟度标准。

## 2. 交付物内容品控（单一规则出处）

> 五条规则正文、版本与判据只以 [conventions §交付物内容品控五条](../meta/rules/conventions.md#交付物内容品控五条) 为准；本层不复制。操作时按该节逐条核对，再跑 `check_repo.py` 的机检项（Check 11/14/15）与人工项（自查图件、引用、边界）。改完必须同步 `SCOPE.md` 与 `state.md`。

## 3. 目录与结构纪律

- **全层级 `01..N` 连续编号（[ADR 0017](../meta/adr/0017-deliverable-structural-slimming.md)）**：子目录、正文文件与 `01-chapters/NN-*.md` 的 `# H1` 章号必须严格连续对齐，禁止跳号或引入旧目录名。
- **索引与底稿分离**：各份 `README.md` 只做摘要/目录/阅读顺序，不复制正文；冷读、评分、审计报告一律放 `meta/records/workpapers/`，不进对外阅读路径、不新增规则。

## 4. 改完 `20_deliverables/` 必做的四步收口

1. **同步本份口径与反向核数**：更新本份 `canonical` / `ledger` / `glossary` 与跨份统一的 `W` 表，确保跨页数字、A/B/C/gap 计数与 [state.md](../meta/status/state.md) 一致；**凡新增或改写承重数字与 `probation` 标注，必回核 [evidence-anchors](../10_topics/evidence-anchors.md)（及对应 `digest.md §4` 或材料卡正文）防跨层抄错或漏标观察期**。
2. **图件实渲验收**：确认本轮每张新增/改动 SVG 均已实渲目视复核并清除临时 PNG。
3. **重大改版打分**：结构或主力章大改后，按 [质量评分卡](../meta/deliverables/quality.md) 评估并将报告落 `meta/records/workpapers/`。
4. **门禁验证**：运行 `python3 meta/tools/check_repo.py`，达到 **Exit 0（0 errors / 0 warnings）** 方可收口。
