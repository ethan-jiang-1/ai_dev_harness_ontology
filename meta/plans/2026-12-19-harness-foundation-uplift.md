---
plan_status: active
updated: 2026-12-19
scope: 基于 2026-12-19 Fresh-Agent 九维 Harness 评估（6.6/10），完成 P0 止血、P1 门禁模块化与硬检补齐、P2 索引减熵与只读审计工具，为 owner 裁决项与外部闭环清障
---

# Harness 基础加固与减熵计划（2026-12-19）

> **定位与目的（先内化）**：本仓的终局不是维护一份漂亮的治理档案，而是驱动一条**持续滚动的研究探索与信息加工流水线**（`00_src/` → `10_topics/` → `20_deliverables/`）。其中 **`20_deliverables/` 是整个仓库最出彩、也是唯一真正产生外部回报的成品层**；`meta/`、`check_repo.py` 与 `10_topics/` 索引全部只为两件事服务：**① 加快滚动探索的吞吐（加/审/转正新源不牵一发动全身）；② 守住并持续抬升 `20_deliverables/` 的新鲜度、可信度与直达体验。**
> **目标（Goal）**：在不改变研究结论方向、证据等级与 `CHARTER.md` 边界的前提下，把 Fresh-Agent 九维审计暴露的**仓内可自主修复短板**一次落到真绿状态：活树恢复 `0 errors / 0 warnings`、消除影子枚举与静默降级、完成 `check_repo.py` 模块化与规则硬检补齐、收敛 `conclusions.md` 头部膨胀、补齐面向 `20_deliverables/` 回报半径的只读源健康与 Fresh-Agent 回归工具，并为 owner 待裁项（`D11`、`qcon` `talk` 天花板、17 个 `probation` 到期排期、真人冷读/试点）提供可直接决策的盘点输出。
> **基线**：2026-12-19 Fresh-Agent 九维实测 **6.6/10**（目的对齐 8.5 / 指令路由 8.0 / 上下文经济 6.5 / SSOT 6.0 / 机械门禁 6.8 / 证据链 7.0 / 并发卫生 5.5 / 评估闭环 5.5 / 维护吞吐 5.5）；实跑 `python3 meta/tools/check_repo.py` 退出码 `1`（2 个 ERROR：`PILOT-CHARTER.md` 断链 + `.reader-proxy-pack/` 污染 md 计数 `785 != 688`）。
> **非目标 / 红线**：
> - 不修改已有 `E/L` 方向、证据等级或擅自撤回/降级 `D11`、`qcon`（归 owner 裁决）。
> - 不在仓内建 CI/CD、业务代码或实验目录（严格遵守 `CHARTER §3` 与 `ADR 0005` EX-01，工具仅放 `meta/tools/` 一层、只读、不联网、标准库）。
> - 不删除用户/外部会话留下的 `.reader-proxy-pack/` 原件（仅隔离忽略并记录风险）。
> - 不代签真人冷读、真实 costed pilot 或 `owner`/许可；不打包提交他人未确认的 WIP。

## 阶段与验收标准

### P0 · 活树止血与 WIP 对账
- [x] 修复 [PILOT-CHARTER.md](../../20_deliverables/PILOT-CHARTER.md) 断链（第 37 行 `../02-engineering-playbook/...` → `./02-engineering-playbook/...`）。
- [x] 将 `.reader-proxy-pack/` 加入 `.gitignore` 与 `check_repo.py` 扫描排除集（保留磁盘原件不误删），并在 [working-agreements.md](../workflow/working-agreements.md) 写明临时评估副本须放仓外或已忽略目录。
- [x] 补齐 [state-log.md](../status/state-log.md) 中 `2026-12-19` 的 `2609.20804` 转正条目，核对当前 WIP 中实质更新页的 `updated:`。
- **验收**：`check_repo.py` 消除上述 2 个 ERROR（已通过）。

### P1 · 契约纠偏、门禁模块化与硬检补齐（EX-01）
- [x] 修正 [00_src/manifest.md](../../00_src/manifest.md) 两处影子枚举（HN `discussion` → `engineering`、Google OKF `spec` → `blog`，与卡片 frontmatter 对齐）。
- [x] 清除 3 篇 `digest.md`（`2610.00037` / `2610.18457` / `2610.20960`）重复写入的 `admission` / `gate_checked` frontmatter（卡片为唯一权威）。
- [x] 移除 [check_repo.py](../tools/check_repo.py) 中 `quality_score` 导入异常的静默跳过（改为显式失败/ERROR）。
- [x] 重构 `check_repo.py`：保留 `meta/tools/` 平铺结构（遵循 `ADR 0005`），将 1,441 行巨石 `main()` 拆为按领域命名的高内聚检查函数，**保持全部既有报错文案与退出契约不变**。
- [x] 新增 4 项机械硬检（Checks 22–24 + `conclusions.md` 引用注记守卫）并补 seeded-fault 测试：
  - `manifest.md` 材料卡行 `source_type`/`admission` 枚举合法且与 `.card.md` 一致；
  - `00_src/**/digest.md` 禁止重复 `admission`/`gate_checked`/`first_admitted`；
  - `probation` 到期检查（支持 `--today YYYY-MM-DD`，默认当天；`first_admitted + 6 个月` ≤30 天告警、超期报错）；
  - `conclusions.md` 仅豁免定义表行，引用注记（如第 83 行 `E-06`）不再绕过撤回 ID caveat 守卫，并修复第 83 行旧注。
- [x] 修正 [meta/tools/README.md](../tools/README.md)（补齐 Check 8–10 与新增 Checks 22–24、新增 `audit_sources.py` 说明）。
- **验收**：`check_repo.py` 0 errors / 0 warnings；`test_check_repo.py` 16/16 全部通过。

### P2 · 只读源健康审计、索引减熵与 Fresh-Agent 回归基线
- [x] 新增只读、零依赖工具 `meta/tools/audit_sources.py`：以**`20_deliverables/` 回报影响面**为中心，输出 `probation` 到期倒计时 + **波及的 `E-xx` 与交付物页**、缺第二独立信号/缺 `I1–I3` 的 `admitted` 卡（含 `Glyph`/`FIRME`/`qlever`/`great-expectations`）、缺 `gate: standard-in-force` 的标准卡、`talk`/`survey` 准入提示、各 lane 距 `extension-points.md` 拆分阈值 `30` 的滚动容量、`conclusions.md` 超长行统计，以及 **四份交付物 vs 上游活跃 E 依赖覆盖**。
- [x] **零信息损失瘦身 `conclusions.md`**：先确认 `E-36`、`E-38`、`E-39`、`E-42`、`E-43` 的多源细节均已完整落在 `evidence-anchors.md` 或对应 `mechanism.md`（缺的先补进 `evidence-anchors.md`），再把这 5 条最胖索引行压回路线 B 索引级，保留核心判断、关键锚点、限定、`probation`、`做法` 与链接（总字节 `67.6 KB → 61.4 KB`，最长行 `4,175B → 2,177B`）。
- [x] 在 [meta/records/audits/](../records/README.md) 新增 [规则-机检覆盖盘点与 5 题 Fresh-Agent 回归包](../records/audits/2026-12-19-rules-to-checks-and-eval-pack.md)（闭环 2026-12-17 fresh-agent 评审遗留）。
- **验收**：`conclusions.md` 体积与最长行大幅下降且零条件丢失；`audit_sources.py` 输出全量健康与交付物影响面表；`check_repo.py` 全绿。

### P3 · 移交 Owner 裁决 / 外部闭环（本轮只盘点不代签）
- [ ] 基于 `audit_sources.py` 输出，列出需 owner 裁决的项：`D11`（`Glyph`/`FIRME`/`Netflix`）+ 新增发现（`qlever`/`great-expectations` 单信号 `I3`、8 张标准卡缺 `gate: standard-in-force`、`qcon` `talk` 摘要级天花板）、17 个 `probation` 2027-05 复核排期、`papers/` 28/30 拆分预案、真人冷读与 `owner`/许可。

## 预期收口动作

- 完成后复跑 `python3 meta/tools/check_repo.py`、`python3 meta/tools/test_check_repo.py` 与 `python3 meta/tools/audit_sources.py`。
- 同步 [state.md](../status/state.md)（最新 md 数与最后自检）、[state-log.md](../status/state-log.md)、[current.md](../status/current.md) 与 [open-items.md](../status/open-items.md)（仅更新事实，不改判断）。
- 本计划全部完成后标记 `plan_status: completed` 并移入 `meta/archive/2026-12/plans/`（如若保留 P3 为 owner 待办，则本计划只收口仓内工程目标并说明移交 `open-items.md`）。
