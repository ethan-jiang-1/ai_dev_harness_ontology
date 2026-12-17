---
updated: 2026-11-29
---

# 20_deliverables/AGENTS.md — 交付层抽取与品控门禁

> **裁决顺序（[ADR 0012](../meta/adr/0012-instruction-layer-single-home.md)）**：[CHARTER](../CHARTER.md) > [meta/schema](../meta/schema.md) / [conventions](../meta/rules/conventions.md) / [quality](../meta/deliverables/quality.md) > 根目录 [AGENTS.md](../AGENTS.md) > 本页 > 各份 `SCOPE.md` > README。本页是改/建交付物时的**薄门禁卡**，不复制各份 `SCOPE.md` 正文与动态计数。

## 1. 四条不可逾越的抽取红线

1. **只抽不增，先读 `SCOPE.md`**：动笔前必读目标交付物的 `SCOPE.md`（初心/定性/边界/红线）。交付物**绝不新增 `10_topics/` 里不存在的判断**；答不了初心问题就诚实标 `gap`，严禁偷换问题。
2. **只引活跃 `E/C/O`，严禁越层**：交付物主路径面向人、自包含（不要求读者打开 `10_topics/` 就能完成任务）；出处仅可引活跃 `E-xx` / `C-xx` / `O-xx` 并附 `mechanism.md` 链接（标「可选」），**严禁直引局部 `0[1-6]-L\d+` 或未经消化的 `00_src/`**，严禁把已撤回源当活证据。发现上游有错先走根 [AGENTS.md](../AGENTS.md) 修复回路。
3. **01–03 与 10 严格分架**：`01`（判断）/ `02`（实施）/ `03`（机制）谈「你的项目」；`10` 谈「业界真实生产现状」，**严禁向 `10` 混入学术基准、编码代理博客或合成示例**，也不把 `10` 排成 `01–03` 的第 4 步（[ADR 0015](../meta/adr/0015-retire-04-and-renumber-05-to-10.md)）。
4. **术语守 N/local 口径**：定义只引 `N:` 规范标准，工作词标 `local` 首现解释，不把论文实验条件（如 `K0–K4`）写成行业成熟度标准。

## 2. 交付物内容品控五条实操核对单（细则见 [conventions](../meta/rules/conventions.md#交付物内容品控五条)）

- **① 零顶层免责墙 + 前浅后深（硬核置尾）**：`# H1` 至首个 `##`/`###` 至多 1 句（`≤ 2` 行）定位导语；前半屏用 15 秒现场微剧场 + 白话类比 + 真图建立直觉，源码行号、消融细节、`probation` 声明与「不能证明什么」统一沉底到章末深潜区。
- **② 禁补丁横幅叠僵尸正文**：上游升档或撤源后，**必须整节换血重写正文**让现役机理做主角；已撤回分支压成文末 `≤ 6` 行历史注并统一收进 W 表，严禁顶栏贴横幅而保留撤回实操步骤。
- **③ 反脱牙 + 主章内码 `< 2.0/1k`**：正面写清源码暗坑与边界，不磨平冲突；主章散文内码（`E-xx`/`O-xx`/`R0–R12`/`W-xx` 等）严格控制在 `< 2.0/1k`，收拢在表末或篇末出处，不当叙事主语；指标首现必配人话场景。
- **④ CHARTER §8 非可执行规格 + 零主观日历**：契约/策略片段（`.cedar`/`.ttl`/`JSON`）必标 **`示例/未测`** 且附缺字段踩坑说明，`02` 内全部 ` ```json ` 块必须能通过真 `json.loads()`（零注释）；禁用 `Week N` / `90 天试点` / `2 周内` 等主观日历盒，改用前置依赖 + 观测信号 + Stop Line。
- **⑤ 真图表 SVG + 分份自包含 + 实渲目视核验**：每份交付物的图件严格放本份 `_figures/`（**0 跨份借图**，顶层 `_figures/` 仅留门户共享总图）；**凡新建或修改任意 SVG，必用 `rsvg-convert` 实渲为 PNG 并逐张目视核验零文字裁切、零重叠**，且图内口径与 canonical 表一致。

## 3. 目录与结构纪律

- **全层级 `01..N` 连续编号（[ADR 0017](../meta/adr/0017-deliverable-structural-slimming.md)）**：子目录、正文文件与 `01-chapters/NN-*.md` 的 `# H1` 章号必须严格连续对齐，禁止跳号或引入旧目录名。
- **索引与底稿分离**：各份 `README.md` 只做摘要/目录/阅读顺序，不复制正文；冷读、评分、审计报告一律放 `meta/records/workpapers/`，不进对外阅读路径、不新增规则。

## 4. 改完 `20_deliverables/` 必做的四步收口

1. **同步本份口径与反向核数**：更新本份 `canonical` / `ledger` / `glossary` 与跨份统一的 `W` 表，确保跨页数字、A/B/C/gap 计数与 [state.md](../meta/status/state.md) 一致；**凡新增或改写承重数字与 `probation` 标注，必回核 [evidence-anchors](../10_topics/evidence-anchors.md)（及对应 `digest.md §4`）防跨层抄错或漏标观察期**。
2. **图件实渲验收**：确认本轮每张新增/改动 SVG 均已实渲目视复核并清除临时 PNG。
3. **重大改版打分**：结构或主力章大改后，按 [质量评分卡](../meta/deliverables/quality.md) 评估并将报告落 `meta/records/workpapers/`。
4. **门禁验证**：运行 `python3 meta/tools/check_repo.py`，达到 **Exit 0（0 errors / 0 warnings）** 方可收口。
