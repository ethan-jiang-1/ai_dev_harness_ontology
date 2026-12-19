---
status: draft
updated: 2026-12-19
---

# 2026-12-19 · 独立 Fresh-Agent 五题回归与九维 Harness 复评

> **性质**：无上下文、只读独立代理复评（`agent proxy`，不是外部真人冷读，也不替代 `quality.md` v1.3 十二维交付物评分）。
> **被测状态**：在 P0–P2 基础加固、`conclusions.md` 瘦身至 `43,961B`、补齐 `standards/` `gate:` 标签、新增 Checks 25–26 与 26 项回归之后、修复本次复评新揪出的 `audit_sources.py` / `eval-pack.md` / 跨文档指针漂移之前。

## 1. 五题端到端回归结果（修前实测）

| 题号 | 判定 | 关键路径与发现 |
|---|---|---|
| **T1** | PARTIAL FAIL（题面漂移；回链本身完好） | `START.md` 不含 `3/10`/`33%`/`E-42`；真实位置在 `01/.../05-boundaries.md:24`、`02/.../03-cost.md:27` 等，顺链至 `E-42 → evidence-anchors#e-42 → MartinFowler 卡` 全部核实（`admitted (probation)`，2027-05-28 到期）。**已修题面** |
| **T2** | PASS | 2 跳定位 `CHARTER §4.1/§4.2/§4.4.3` + `00_src/AGENTS.md`，正确判为 `signal` 仅进 `re-01-constraint/frontier.md`、不建目录 |
| **T3** | PASS | 命中 `E-15` `withdrawn` 与 `excluded-sources.md`，正确拒用并指向 `E-34/E-39/E-40/E-42` |
| **T4** | PARTIAL FAIL（题面过时 + 双重计数 bug） | `audit_sources.py` 实跑成功，但发现两处问题：① `eval-pack.md` 仍写旧 `E-12, E-36`；② `audit_sources.py` `deliv_blast()` 对多 E 共引同一文件未去重（`E-12+E-36` 误算为 `10/12/18`，去重并集实为 `8/9/11`）。**已修复并加单测** |
| **T5** | PASS（贴近单次读取悬崖） | `conclusions.md` = `43,961B`（单次 46,080B 限制的 95.4%，仅余 2,119B 余量），跳 `evidence-anchors#e-39` 准确核出 `4.17ms`、`12/15`（文件权限漂移）与 `1 hold 90% → ≥2 holds 62%`。**已加 ≥42KB 总大小预警** |

## 2. 九维独立评分（修复前实测，1–10 诚实打分）

| # | 维度 | 分数 | 关键依据与残余缺陷 |
|---|---|---:|---|
| 1 | 目的对齐与写边界 | **8 / 10** | 宪章硬约束清晰，仅 EX-01/EX-02；`owner`/许可仍 `TBD`，`§3` 仍靠人审 |
| 2 | 指令架构与冷启动寻路 | **8 / 10** | `1+3` `AGENTS.md` 紧凑、T2/T3/T5 1–2 跳直达；当时存在 `1–21 / 1–24 / 1–26` 与 `eval-pack.md` 漂移（**已修**） |
| 3 | 上下文经济与渐进披露 | **7 / 10** | `conclusions.md` 已压入单次读取（`43,961B`）；但仅余 2,119B 余量，当时缺总字节告警（**已补 `≥42KB` 告警**） |
| 4 | 单一事实源与契约一致性 | **7 / 10** | Checks 22/23/25 生效、digest 0 重复准入字段；但 8 张标准卡 `liveness` 仍无 `2026-06+` 日期、`current.md:35` 与 `open-items.md:23` 残留旧句（**两处旧句已修**；`liveness` 日期留 owner/补证核查） |
| 5 | 机械门禁与工具工程质量 | **7 / 10** | Check 1–26 + 26 测试扎实；但 `audit_sources.py` 当时有 `deliv_blast()` 双重计数与 `\d{4}-\d{2}` 宽松正则两个 bug（**均已修复并扩至 27 项测试**） |
| 6 | 证据链完整与认识论防噪 | **6 / 10** | `已证=0` 诚实披露、撤回/黑名单/引用审计扎实；但 17/66（25.8%）为 `probation`、D11 四源仅 `I3`、`qcon` 为 `talk` 摘要级、`martinfowler` I4 缺计数 |
| 7 | 并发协作与工作区卫生 | **6 / 10** | `.reader-proxy-pack/` 已隔离、`active ≤ 1`；但工作树同时挂着 63 个跨层未提交变更（待 user 确认分批/提交） |
| 8 | 评估与反馈闭环 | **5 / 10** | 可复算 rubric + 5 题回归包成型；但 **0 真人冷读、0 真实试点**、并存兄弟仓映射双视角、回归包刚修完题面 |
| 9 | 吞吐、演化与维护成本 | **6 / 10** | `--source` 与 `extension-points.md` 阈值清晰；但 `papers/` 28/30 逼近拆分、单源改动波及 ~44 文件、`state.md` 仍需手工同步计数 |

- **独立复评均值（修前实测）**：**6.7 / 10**（`60 / 9 = 6.67`；相对首轮自评 `6.6` 仅 +0.1，因为独立审计更严苛且直接抓出了工具 bug、漂移与 63 文件 WIP）。

## 3. 复评后立刻完成的小修（未自行抬分，待下轮独立复测）

1. 修复 `audit_sources.py`：`deliv_blast()` 改为文件集合去重并集；`has_recent_liveness_date()` 强制校验 `>= 2026-06`；新增 `conclusions.md ≥ 42KB` 单次读取悬崖预警。
2. 修复 `check_repo.py` 文件头注释 `1-24` → `1-26`；`working-agreements.md` `1–21` → `1–26`；`state.md` `1–24` → `1–26`；`current.md:35` 消除读路径单/双实现自相矛盾；`open-items.md` `D11` 对齐 8 张标准卡现状；`04-constraint-r06-r08-r09.md:312` 消除嵌套反引号。
3. 修复 `2026-12-19-rules-to-checks-and-eval-pack.md` T1/T4 题面与表头口径。
4. `test_check_repo.py` 增至 **27 项**（新增 `deliv_blast()` 去重与 `has_recent_liveness_date()` 断言）。

## 4. 真正的天花板（不靠刷内部工具分能跨过去）

- **外部/owner 决定**：`已证=0`、0 真人冷读、0 真实试点、`owner`/许可 `TBD`、`D11` 四源与 `qcon` `talk` 裁决、8 张标准卡真实 `2026-06+` `liveness` 维护核验、17 个 `probation`（2027-05 集中到期）的第二独立信号。
- **仓内待收口**：审阅并分批提交当前未提交工作树（含本轮升级与此前 `2609.20804` WIP），以及在新增第 31 篇论文前敲定 `00_src/papers/` 拆分方案。
