---
status: draft
updated: 2026-11-28
---

# 2026-11-28 · 三角色受众对抗性冷读评审与三轮全面闭环记录

> **底稿性质（[ADR 0016](../../adr/0016-unify-meta-structure.md)）**：本页为三角色独立只读受众冷读与全仓 P0/P1/P2 整改闭环工作底稿（无 `plan_status`，不构成新 `E`，不进对外阅读路径）。所有判断修正均先按 [修复回路](../../../AGENTS.md#4-修复回路交付物被指错时的常设路径) 回写上游 `10_topics/conclusions.md` / `execution-forms.md` / `evidence-anchors.md` / `coverage.md`，再顺流刷新交付物与图件。

## 1. 冷读方式与三位独立受众角色

在二轮提交（`9e5072c`）后，派发 3 位完全隔离的只读 `research` subagent 扮演真实目标受众，不看历史计划、直接逐页深读并对照上游 `00_src/` digest 挑刺：

| 受众角色 | 阅读范围 | 暴露的核心结构性问题 |
|---|---|---|
| **CTO / 决策者** | `START.md` + `01` + `10` | `10` 存在算术与自相矛盾（`0+1+1+5=7≠8`、中泰被写成「唯一」中国 A 类却同章列出百度 CoeusBI/联通 UniDataAgent、`07-economics` 四类/三表与图 A–E 错位、`11-sources` 断表与 `web_fetch`/`curl` 调试痕迹、全 11 章 H2 子号仍停留在旧 `0.x..90.x`）；`01` 缺「01 × 10 首期试点立项核对单」与 `K0` 术语微偏 |
| **首席架构师 / 工程负责人** | `START.md` + `02` 全卷 | `02` 字段/枚举跨页漂移（`04-artifact-pack` 与 `01-interfaces`/`03-operations` 混写单表账本、缺 `approval_id` 防重放与 R9 TTL/补偿、`02-knowledge` R3 偏移 `span_end` 错位、R6 用浮点元替代整数分、`06-offline-obda-r10-r11` 停留在旧模板、`04-appendices` 残留已撤回 POLAR/L1-L2/EXP-004b 与 10 处非法 `//` JSON 注释、`05-L13` 局部 ID 泄露）；`01-readiness-r00` 与 `04-artifact-pack` 缺直观配图 |
| **挑剔技术审稿人（含上游 D2 溯源）** | `03` 全卷 + 跨份上游 `digest.md` 核验 | 揭露「门面精装、腹地失守 + `check_repo.py` 假绿幻觉」：① 上游 `E-38` 误把 `2609.12002`（裁判能力相关宽容偏置 `r=0.83–0.98`）写成「表面扰动非线性失稳」；② `SafeMCP` 在上游及 `01/02/03` 被误写成「静态前置裁剪」，实为 `Qwen3-8B` 学习型世界模型动态工具过滤（仿真且 Claude-3.5 `-12pp`）；③ `E-21` GGC 45% 是相对全量纠错（`~60h→~33h`）省 45%，非降 45% 相对单跑；④ `03` 五张滞留位置卡、`04-evidence`（黑名单 `2607.22868`、`Yovole`、`Timebox`、`N02/N10` 错位）与 `05-reference`（黑名单 `Kirrane 2020`、POLAR 残余）仍留旧文本；⑤ `commit-hold-cliff.svg` 把两个不同基准（AgentDojo GPT-4.1 与 AgentDyn GPT-4o）拼进同轴并给效用柱涂了 ASR 红；`execution-chain-gaps.svg` 杜撰了合并行；⑥ `check_repo.py` 因豁免清单误跳过黑名单与 JSON 语法扫描 |

## 2. 两项 Owner 拍板决策

1. **历史长文归档**：将 `03/05-reference/re-01-constraint-spectrum.md`（1 万字旧版长文，含大量 pre-Wave-2 过期描述）迁入 `meta/archive/2026-11/03-constraint-spectrum-legacy.md`，将其两条不过时方法论（中间产物空档、单次位置与跨运行分离）并入 `03/01-chapters/03-map.md` 与 `03/04-evidence/03-gaps.md`，并将 `03/05-reference/` 顺次重排为 `01..05`（严格符合 [ADR 0017](../../adr/0017-deliverable-structural-slimming.md)）。
2. **三篇越级引用源正式上游归档**：`SafeMCP`（ACL 2026，`admitted`）入 `E-40`；`IndusSpec-KG`（EMNLP 2026，`probation`）入 `E-36`；`NL2SHACL-Bench`（ISWC 2026，`probation`）入 `E-38`，彻底消除交付物越级引用 `00_src/` 绕过 `conclusions.md` 的问题。

## 3. 闭环整改清单（全部完成并实测验证）

| 阶段 | 闭环范围 | 关键修复与验证结果 |
|---|---|---|
| **1. 上游修复回路** | `10_topics/conclusions.md` · `execution-forms.md` · `evidence-anchors.md` · `re-06-measure/metrics/coverage.md` | 清除 `E-38` (`2609.12002`) 幻觉并还原真实发现；修正 `E-21` (GGC)、`E-05`、`E-12`、`E-15`、`E-18`、`E-36`、`E-39`、`E-40` (`SafeMCP`)、`Q-03` (拆清 5 规则总 BFR `79.2%` 与单条支付规则 `44.0%→24.0%`)；清除 `coverage.md:124` 残留 `?D` |
| **2. `03` 机制参考全卷翻新** | `03` 全 22 页 + 归档 1 页 | 全部 6 张位置卡统一为「前浅后深/硬核置尾」；`03/04-evidence` 补齐 `E-23/25/27`、统一 `W-01..W-06`、全量补齐 `probation` 标注、修复 `N02/N10/B8–B15` 与覆盖向量、彻底清零 `Yovole` / `Timebox` / `2607.22868`；`03/05-reference` 清零 `Kirrane 2020` 与 POLAR 残余并顺次编号 `01..05` |
| **3. `02` 工程契约统一与刷新** | `02` 全 19 页 | 以 `04-artifact-pack.md` 为唯一字段/枚举权威：物理分拆 `Query Ledger` 与 `Decision Ledger`、补齐 `approval_id`/`TTL`/防重放/参数污点序与 R9 `hold_ttl_ms`/补偿策略；清除全部 10 处非法 `//` JSON 注释（Python `json.loads` 100% 通过）；R3 精确偏移实测 `len(raw_text)=39` 逐字匹配；R6 金额改整数分；清零 `05-L13` 局部 ID 泄露；重写 `06-offline-obda-r10-r11.md`；统一 `W-01..W-08` 与 R6 `≤15%` / R7 `≥+5pp` 门槛 |
| **4. `START` / `01` / `10` 口径与连续编号** | `START.md` · `01` 全卷 · `10` 全 12 页 | `01` 修复 K0、全量补 `probation`、去重配图、新增 `§6.3 01×10 首期试点立项核对单`、统一 `W-01..W-08`；`10` 全 11 章 H2/H3 改为连续 `1.x..11.x`（保留全部历史锚点）、修复 8 条/7 家组织配比算术与 3 条 `probation` 口径、消除 `05-china` 自相矛盾、统一 `07-economics` A–E 五表与图 1:1 映射、补齐 `08-cases` 全部 8 条案例与 `10-boundaries` 缺口 9、修复 `11-sources` 断表与 `DBAIOps` 缺列并清除 `web_fetch`/`curl` 调试泄露 |
| **5. 图件返工与新增（共 17 张实渲目视核验）** | 13 张既有 SVG 修复 + 4 张新 SVG（全仓共 **27 张 SVG**） | 修复 `commit-hold-cliff.svg`（分拆 A1 AgentDojo 与 A2 AgentDyn 并发效用双子图且停用 ASR 红）、`execution-chain-gaps.svg`（撤除合成行、单列论文参照并校准审计列）、`constraint-spectrum-matrix.svg`（真正半圆 `◐` 与「对齐改状态」）、`measurement-two-ledgers.svg`（恢复 `oracle` 与写回示意）、`refusal-collapse-vs-hard-gate.svg`（标注跨步总漏放 ~28%–30%）、`thin-vs-heavy-and-backfire.svg`、`reference-architecture.svg`（接齐回连箭头）、`three-layers.svg`、`01-capability-map.svg`、`silent-fail-open-traps.svg`、`10-map.svg`、`cost-anchors.svg`、`landscape-stack.svg`；新增 `readiness-triage-r00.svg`、`artifact-pack-flow.svg`、`okf-wiki-vs-ontology.svg`、`decision-routing-tree.svg`；17 张全部经 `rsvg-convert` 实渲目视复核零裁切、零重叠 |
| **6. 机检防假绿加固** | `meta/tools/check_repo.py`（Checks 1–16，只读 stdlib） | 解耦 `20_deliverables/` 黑名单 ID/名称（含 `Kirrane 2020` / `老刘说NLP` / `ALCE`）扫描；新增交付物内 `0[1-6]-L\d+` 局部 ID 泄露硬拦截、`Yovole`/`Timebox` 硬拦截、**Check 16**（`02` 全部 ` ```json ` 块真 `json.loads()` 校验 + `01/02/03` `W-01..W-06` 跨份一致性校验） |

## 4. 终检指标快照（2026-11-28）

- **全仓机检**：`python3 meta/tools/check_repo.py`（Checks 1–16）→ **Exit 0 · 0 errors / 0 warnings**。
- **文件与资产规模**：`629` 个 Markdown 文件；`25` 论文 / `17` 开源 / `19` 材料卡；`E=41 / Q=3 / C=4 / L=113 / O=121`；**27 张全验 SVG**（零孤儿、零断链）。
- **主章内码密度**（门槛 `< 2.0/1k`）：`01 = 0.42/1k` · `02 = 1.68/1k` · `03 = 1.89/1k` · `10 = 0.51/1k`（四份全线达标）。
- **剩余已知外部依赖**：外部独立真人冷读（`START → 01 → 02`）与 `probation` 来源满 6 月补齐第二独立信号仍属外部守门项，维持 `deliverable_status: draft`，详见 [meta/status/state.md](../../status/current.md#当前目标下一步做什么)。
