---
status: draft
updated: 2026-12-19
---

# 当前状态（热区）

> 本页只放**现在该做什么**与**当前边界**；计数账本在 [state.md](./state.md)，欠账在 [open-items.md](./open-items.md)，历史流水在 [state-log.md](./state-log.md)。本页不写历史和计数；没有目标变化就不改。

<a id="当前目标下一步做什么"></a>
## 当前目标（下一步做什么）

> **「现在最该做什么」只看这一节**；README / plans / 各派 frontier 都不另立优先级。拆成**外部守门（A 轨）**与**仓内立即可推（B 轨）**，避免 fresh agent 在等待外部论文期间空转。做完一项就改这一节，并记 [state-log](./state-log.md)。

| 轨道 | # | 目标 | 为什么是它 | 关闭条件 |
|---|---|---|---|---|
| **A 轨（外部守门）** | 1 | **追踪留存 19 个 `probation` 源（11 篇 arXiv + 7 张材料卡 + 1 开源）补第二独立信号与到期复核** | 2026-11-28 已清退 3 个违规噪源并复核全部留存 `probation`；2026-12-17 三张 engineering 卡按 G3 重裁降至 `admitted (probation)`；2026-12-19 `2609.20804` 转正（I4 25 篇引用），同日视野扩展新入 `2612.10226` 与 `2610.19342`（2027-06-19 到期） | 到期前补齐第二独立信号（I1–I5；G3 仍须至少 1 条 I1–I3）转正，未达标即清退留墓碑 |
| **A 轨（空洞方向）** | 2 | **补 `#11/R12` 推理期条件验证、跨运行多轮 `determinism` 实证曲线、通用低耦合 `read-path` 代理回路端到端泄漏压测与 `W-03` 可逆性子支** | 2026-11-28 已借 `fluree/db` 闭合读路径权限过滤双实现，但通用图库外挂 fail-closed 与代理回路双向压测仍空；另三项仍为实质实证缺口 | 入库过 [00_src/AGENTS.md](../../00_src/AGENTS.md) Q1–Q4 与四红牌的一手论文/工程/源码后顺流更新 `10_topics` 与 `01/02/03` |
| **B 轨（外部验质）** | 3 | **安排外部独立真人冷读（`START → 01 → 02`）并评估是否将四份交付物升为 `deliverable_status: stable`** | 2026-12-17 最终独立代理复评已达标：01=86.4 / 02=85.6 / 03=87.0 / 10=88.6，G1–G5 全过；owner 冷读包、10 题、pilot charter 与成本/样本量工具已备；**无人为验证或真实 pilot，仍保持 draft** | 独立真人冷读记录落 `meta/records/workpapers/` 且核心卡点清零；owner 指定 owner/许可 |

> **当前 active 计划数：1** — [2026-12-19 Harness 基础加固与减熵计划](../plans/2026-12-19-harness-foundation-uplift.md)。2026-12-17 Harness 质量整改计划已收口并归档至 [2026-12 归档](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md)；本页表仍是常设目标位，不新增第二个 active plan。
>
> **方法论开放墙（M1/M2）**：同本体跨位置对照、覆盖率实测是全仓最大的方法论缺口（决定 `03` 能否从分类走向效应量）。若外部有 admitted 新源立即收入；若要通过仓外实验验证升「已证」，须经用户明确同意并在仓库外运行、以 `EXP-xxx` 回链（[CHARTER](../../CHARTER.md) 禁止在仓内写代码/建实验）。
>
> **10 四期已收口到 [D1](./open-items.md#已知债务别当成已完成)**：二轮补搜后公开证据能拿的都拿了（五类价 + 江西 <50 万/江南 36 人月两条客户自述、3 家农商行 signal、小红书 B、NHS「宣称 vs 使用」、7 例采购流标、五平台 0 客户、无项目级 postmortem），剩下是"等外部材料"，不再占目标位；出现材料即回填。
>
> **收东西的口径**：只收「能长期保障质量」的做法（可重复 / 自带检测 / 抗腐化），见 [conventions 三条测试](../rules/conventions.md#只收能长期保障质量的做法不是一次性技巧)。一次性技巧记候选，不升 E。

## 当前边界（不是阻塞）

1. **无外部资产请求**：D0/试点线已于 2026-11-09 删除；不再需要具名域、日志、题库、人或单价。
2. **独立复现仍是空缺**：不影响 desk research；若要升「已证」，需要独立复现，但不在本仓库做；不设实验目录，也不再用模型做实验被试。
3. **独立人类抽检**：只在对外交付时需要；内部研究不阻塞。
4. **素材准入重置与叙述页对账**：两轮清退与对账进度见 [state-log](./state-log.md) 与 [records](../records/audits/2026-11-11-source-purge.md)；移出源/撤回 E 的计数以 [state](./state.md) 为准。判断层与证据层对账已完成；个别历史 `runs/` 为 pre-purge 快照，不作现役判断。
5. **开源执行线**：开源项目均完成 pin commit 只读源码核对，矩阵进 [execution-forms](../../10_topics/execution-forms.md)；`read-path` 已有 `trustgraph`（post-filter）、`sparql-llm`（VoID 路由）与 `fluree/db`（Rust 内核级权限过滤，2026-11-28 补齐双实现，但通用图库外挂 fail-closed 与端到端泄漏压测仍空，`read-path` 暂不升第七时刻）；`checker` 已有 `pySHACL` 与 `TopQuadrant/shacl` 双 SHACL 引擎互证。
6. **2026-11-14 Wave-1 & Wave-2 补强收口**：计划归档见 [Wave-1](../archive/2026-11/plans/2026-11-14-content-gap-closure-plan.md) / [Wave-2](../archive/2026-11/plans/2026-11-14-wave2-evidence-commit-determinism-plan.md)；`01`/`02` 中的 R4/R5/R6/R9 已推入受控 **B 可试点**（POLAR 可逆性支留 `W-03`）。


> 目标变更时只改上面目标表并记 [state-log](./state-log.md)。债务见 [open-items.md](./open-items.md)，计数见 [state.md](./state.md)。
