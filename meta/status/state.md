---
status: draft
updated: 2026-11-29
---

# 仓库状态戳

> 这是全仓**权威的当前计数**。README 只保留结构性摘要，checklist 不再抄数；数字冲突时以本页为准。
> 每次结构性提交前更新；自检命令见文末。历史日志见 [state-log](./state-log.md)。

## 当前状态（2026-11-29）

| 项 | 值 |
|---|---|
| 宪章 | [CHARTER](../../CHARTER.md)：研究档案，不做实施；交付物是文档 |
| 阶段 | 内部研究档案；不做对外客户交付，因此不设客户资产/签核前置 |
| 论文 | 28 个目录（18 `admitted` + 10 `admitted (probation)`）；20 篇已按 [2026-11-11](../audits/2026-11-11-source-purge.md) 与 [2026-11-28](../audits/2026-11-28-source-quality-audit.md) 审计移出；2026-11-29 端到端工作流验证增补 `2606.17573`（Cordon，EuroSys '27，`admitted`）与 `2609.20804`（Harness Design，4 机构 176 组受控消融，`probation`） |
| 开源 | 17 个项目（16 `admitted` + 1 `admitted (probation)`：`altk-evolve`；前轮清退 `open-ontologies` 并补入 `fluree/db` 闭合读路径双实现；全量已 pin commit、已消化） |
| 材料卡 | 22 张（17 `admitted` + 4 `admitted (probation)`：Snowflake / Sigma / IndusSpec-KG / HRKG-HD + 1 `signal` HN；按 [ADR 0018](../../adr/0018-src-epistemic-lanes.md) 拆入 `standards` 11 + `production` 6 + `engineering` 3 + `conferences` 2，全仓 67 源统一总账见 [src/manifest.md](../../src/manifest.md)） |
| 主题 | 6 派 + 23 个子主题 + 00-harness 七部件 + 6 时刻 + 1 条形态轴 |
| 结论 | 43 条 E：27 已核原文 + 2 已核代码 + 4 推测 + **10 已撤回**（2026-11-29 以 `Cordon` 强化 `E-39`、以 `2609.20804` 强化 `E-42`）；3 条 Q；4 条 C |
| 局部判断 | 123 条 L（01:30 / 02:17 / 03:21 / 04:13 / 05:13 / 06:29）；其中 **44 条 withdrawn**（源移出） |
| 硬对象 | 133 注册（**32 已随源撤回**；现存 101：H3 40 / H2 61；全表 H3 48 / H2 85）；明细见 [objects](../../topics/objects.md) 变更记录 |
| 证据配比（28 篇 + 17 开源） | 14 execution-test / 15 mechanism-only / 12 harness-evidence / 4 boundary-ruler |
| 执行形态（45 源：28 论文 + 17 开源） | engine 9 / compiled 15 / context 5 / label 1 / none 15 |
| 交付物 | 4 个子目录 + 共用入口 [START](../../deliverables/START.md)：01-capability-status（A=3 / B=8 / C=1 / 非本体=1 / gap=1）/ 02-engineering-playbook（A=3 / B=8 / C=0 / gap=1）/ 03-mechanism-reference（一组：判断/做法/机制，谈你的项目）+ **10-production-landscape**（另一组：实证，谈世界）；02 为 README 门厅 + 13 条 recipe（R0–R12）+ 账本/评测/成本/上线/领域 + 附录；03 为四层结构（入口 + 6 位置卡 + 谱外页 + 3 横切页 + 证据台账/边界/缺口 + 5 份精简参考，原旧版长文 `01-constraint-spectrum.md` 已归档至 `meta/archive/2026-11/`）；10 为落地现状·实证（**8 条 A 类 admitted/probation 生产证据**〔覆盖 7 家组织，含 3 条本份口径 `probation`：Snowflake / Sigma / Apple Glyph〕+ 1 张 OKF admitted 格式卡 + 3 家农商行客户自述 signal〔江西 <50 万上限、江南 3 人×12 月〕+ 小红书 DIBP（B）+ NHS FDP（signal）+ A–E 五类价格与投入锚点；五平台外部采用与失败率已判“窗口内不存在”；仍缺同一买方建设+维护配对与项目级 postmortem）。**原 04 合成走查已退役（ADR 0015）**；另有 `_workpapers/` 工作底稿（非交付），推进计划已收归 [meta/plans/](../plans/README.md)；原 7 章书稿计划已废弃，没有独立 handbook |
| 模型 | 不本地安装；Yovole 两个：`DeepSeek-V4-Flash` / `qwen3.8-27b`；直连超时；harness override 可调用，但 subagent 会调用工具，**不用于实验**，只做第二意见；见 [models](./models.md) |
| 最后自检 | 2026-11-29，`python3 meta/tools/check_repo.py`（Checks 1–18）：0 errors / 0 warnings（658 个 md；47 张全验 SVG〔分份自包含，0 跨份借图〕；1+3 薄门禁卡 `AGENTS.md` 齐全；E=43，Q=3，C=4，L=123；28 论文 / 17 开源 / 22 材料卡〔6 条认知 lane〕；主章内码全线 `< 2.0/1k`） |

<a id="当前目标下一步做什么"></a>
## 当前目标（下一步做什么）

> **「现在最该做什么」只看这一节**；README / plans / 各派 frontier 都不另立优先级。拆成**外部守门（A 轨）**与**仓内立即可推（B 轨）**，避免 fresh agent 在等待外部论文期间空转。做完一项就改这一节，并记 [state-log](./state-log.md)。

| 轨道 | # | 目标 | 为什么是它 | 关闭条件 |
|---|---|---|---|---|
| **A 轨（外部守门）** | 1 | **追踪留存 15 个 `probation` 源（10 篇 arXiv + 4 张材料卡 + 1 开源）补第二独立信号与到期复核** | 2026-11-28 已清退 3 个违规噪源并复核全部留存 `probation`，2026-11-29 端到端验证再按 §4.4.3 诚实标入 `2609.20804`（`probation`）；仍须在 6 月到期窗前跟踪转正或退场 | 到期前补齐第二独立信号（≥1 个 I1–I3）转正，未达标即清退留墓碑 |
| **A 轨（空洞方向）** | 2 | **补 `#11/R12` 推理期条件验证、跨运行多轮 `determinism` 实证曲线、通用低耦合 `read-path` 代理回路端到端泄漏压测与 `W-03` 可逆性子支** | 2026-11-28 已借 `fluree/db` 闭合读路径权限过滤双实现，但通用图库外挂 fail-closed 与代理回路双向压测仍空；另三项仍为实质实证缺口 | 入库过 [src/AGENTS.md](../../src/AGENTS.md) Q1–Q4 与四红牌的一手论文/工程/源码后顺流更新 `topics` 与 `01/02/03` |
| **B 轨（外部验质）** | 3 | **安排外部独立真人冷读（`START → 01 → 02`）并评估是否将四份交付物升为 `deliverable_status: stable`** | 2026-11-28 已完成上游去噪提纯、六条认知 lane 重构、`E-42/E-43` 与 `01/02/03` 全链同步（Checks 1–17 零错零告警） | 独立真人冷读记录落 `deliverables/_workpapers/` 且核心卡点清零 |

> **方法论开放墙（M1/M2）**：同本体跨位置对照、覆盖率实测是全仓最大的方法论缺口（决定 `03` 能否从分类走向效应量）。若外部有 admitted 新源立即收入；若要通过仓外实验验证升「已证」，须经用户明确同意并在仓库外运行、以 `EXP-xxx` 回链（[CHARTER](../../CHARTER.md) 禁止在仓内写代码/建实验）。
>
> **10 四期已收口到 [D1](#已知债务别当成已完成)**：二轮补搜后公开证据能拿的都拿了（五类价 + 江西 <50 万/江南 36 人月两条客户自述、3 家农商行 signal、小红书 B、NHS「宣称 vs 使用」、7 例采购流标、五平台 0 客户、无项目级 postmortem），剩下是"等外部材料"，不再占目标位；出现材料即回填。
>
> **收东西的口径**：只收「能长期保障质量」的做法（可重复 / 自带检测 / 抗腐化），见 [conventions 三条测试](../rules/conventions.md#只收能长期保障质量的做法不是一次性技巧)。一次性技巧记候选，不升 E。

## 已知债务（别当成已完成）

> 这些是**已识别但未做完**的事。每条写清"缺什么、谁能关、判据"，避免下一轮误以为已完成。

| # | 债务 | 现状 | 关闭判据 |
|---|---|---|---|
| D1 | **10 仍无“四项齐全”A 类** | 8 条 A 类 admitted/probation（5 web + 3 论文）+ 3 家农商行 signal + 小红书 B + NHS signal；成本有五类价，**2026-11-12 补到两条客户自述投入**（江西 <50 万上限、江南 3 人×12 月），仍无同一买方建设+维护配对、无人月单价、无回收期；失败只有运行中的坑 + NHS「宣称 vs 使用」，无项目级 postmortem；五平台客户侧 0（已判定“窗口内不存在”，见 [frontier](../../topics/06-measure/feasibility/frontier.md) 与 10 的 90.3） | 出现任一条：带人月的审计复盘、项目级失败 postmortem、五平台任一客户署名复盘；写进 10 且可追到卡 |
| D2 | **坏样本清单无实测入口** | 原 04 fixture 的 8 条未跑坏样本 + clean FP 随 fixture 退役（ADR 0015）；清单留在 [consumability §4](../../topics/05-produce/representation/consumability.md)，是设计检查表、不是实测 | 不关：需要新的可跑样例（新份立项或仓库外 EXP），不在退役文档里补跑 |
| D4 | **02 R3 缺 extractor 规格** | **已关闭（2026-11-28）**：已在 [02-knowledge-r01-r03.md](../../deliverables/02-engineering-playbook/02-recipes/02-knowledge-r01-r03.md#r3--证据编译只买-claim--逐字-span) 落齐抽取器输入/输出契约、零宽容逐字偏移校验、覆盖 <50% 止损与原生分片回退规则（标 `示例/未测`） | 已关闭 |
| D5 | **03 施工细节未补（有意为之）** | T1–T5、Layer B、τ 无定义 | **不关**：需先有新的 admitted 源；现在补=把 withdrawn 装成手册 |
| D6 | **10 条 E 无做法（全是 withdrawn）** | 已撤回行不需要做法（2026-11-28 增撤回 E-15） | 不关；重新 admitted 时一并补 |
| D7 | **10 篇 `probation` 论文 + 4 张材料卡 + 1 个开源缺第二信号** | 2026-11-28 清退 `2610.06255`/`2610.36570` 并入 `2606.03145`；2026-11-29 新入 `2609.20804`（4 机构 176 组受控消融，缺 I1/I5 诚实标 `probation`） | 到期前每张卡上出现第二个 I1–I3 独立信号 |

## 当前边界（不是阻塞）

1. **无外部资产请求**：D0/试点线已于 2026-11-09 删除；不再需要具名域、日志、题库、人或单价。
2. **独立复现仍是空缺**：不影响 desk research；若要升「已证」，需要独立复现，但不在本仓库做；不设实验目录，也不再用模型做实验被试。
3. **独立人类抽检**：只在对外交付时需要；内部研究不阻塞。
4. **素材准入重置（2026-11-11）+ 叙述页对账（2026-11-12）**：18 篇论文 + 3 个旧网页材料已移出；9 条 E 撤回、E-21 改写、E-19 降为推测。**topics 对账：判断层（README/claims/mechanism）已完成；证据层（findings 索引）2026-11-12 补对账，8 处旧「已核」已声明作废，派 README 补撤源横幅**；admitted 源（CASTON/FIRME/CAI/CASEL/N&D/SLB/Agents/E-20 等）内容保留。交付物正文经扫描**无撤回源当活证据**。剩余长尾：个别历史 run 日志（`runs/`）为 pre-purge 快照，不作现役判断。
5. **开源执行线**：共 **17 个开源项目**（含 13 个直接审计样本 + OPA/Qlever/GX/OpenLineage 4 个 adjunct）完成 pin commit 只读源码核对，矩阵进 [execution-forms](../../topics/execution-forms.md)；`read-path` 已有 `trustgraph`（post-filter）与 `sparql-llm`（VoID 路由）双实现（权限过滤仍单实现，`read-path` 暂不升第七时刻）；`checker` 已有 `pySHACL` 与 `TopQuadrant/shacl` 双 SHACL 引擎互证。
6. **2026-11-14 Wave-1 & Wave-2 补强收口**：Wave-1（[归档](../archive/2026-11/plans/2026-11-14-content-gap-closure-plan.md)）与 Wave-2（[归档](../archive/2026-11/plans/2026-11-14-wave2-evidence-commit-determinism-plan.md)）累计新增 13 篇论文 + 2 张顶会网页卡（`IndusSpec-KG`/`HRKG-HD`）+ 9 个开源代码审计，复起 `E-21` 并立 `E-33..E-41`；将 `01`/`02` 中的 R4/R5/R6/R9 全部推入受控 **B 可试点**（POLAR 可逆性支留 `W-03`）。

## 最近改动

> 仅保留最新 3 条里程碑摘要；全量历史快照见 [state-log](./state-log.md)（其中 `04` 已退役、`05` 已按 [ADR 0015](../../adr/0015-retire-04-and-renumber-05-to-10.md) 改名为 `10-production-landscape`）。

- **2026-11-29 「1 + 3」`AGENTS.md` 端到端工作流实战验证、跨层同步与门禁边界加固**：以新探索外部 2026-06–11 真实文献全流程走通 `src/ → topics/ → deliverables/` 与反向核证修复回路：① **上游准入防噪实测**：自然撞见并借黑名单拦截 `2610.06255`、借 G1 过滤 6+ 篇 `< 2026-06-01` 旧文、借红牌过滤厂商软文，将 4 篇缺 I1–I3 新源（`2611.22075` Reversibility Classes、`2609.38266` Janus、`2608.22974` OaK、`2606.26924` Control Plane）精准锁进各派 `frontier.md` 候选队列（另独立复现对 `2609.08832` IBM 单公司的 `signal` 判定）；② **双高信噪比新源入库与顺流**：入库 `2606.17573`（**Cordon**，EuroSys '27 + 4 机构，`admitted`，任务级语义事务 45/45 跨步拦截 + 4.17ms 零残留本地影子回滚）与 `2609.20804`（**Harness Design for Coding Agents**，4 机构 176 组受控消融，`admitted (probation)`），立 `01-L30`/`06-L29`、强化 `E-39`/`E-42`/`Q-03`、新增硬对象 `O-N45`/`O-N46`/`O-R20` 并同步 `01/02/03` 正文与台账（严守 `10` 分架不混入学术源）；③ **反向核证修漂与门禁加固**：沿交付物→E→digest 核查修回 `01/02/03` 中 10 处 `E-12`（`2606.03145`）数字与 `probation` 标注漂移（`+11.6–28.6pp` 纠回 `+4.2pp`、`probation`）及 `action-gate`/`feasibility`/`execution-forms` 残留滞后口径；加固 [deliverables/AGENTS.md](../../deliverables/AGENTS.md) §4 反向核数规则，并在 [check_repo.py](../tools/check_repo.py) 新增 Check 6d（`src/manifest.md` 六 lane 与 `src/README.md` 计数硬一致）及 Check 10 动态黑名单短名/OSS slug 扫描与“黑名单被误标为现役/吸收”硬拦截，实跑 **0 errors / 0 warnings**。
- **2026-11-28 上游源头去噪、六条认知 Lane 升级与「1 + 3」工位 `AGENTS.md` 防漂移体系收口（[质量审计](../audits/2026-11-28-source-quality-audit.md) · [ADR 0018](../../adr/0018-src-epistemic-lanes.md) · [ADR 0012](../../adr/0012-instruction-layer-single-home.md) · [归档计划](../archive/2026-11/plans/2026-11-28-upstream-quality-and-high-signal-search-plan.md)）**：① **二维防噪门与清退**：升级 `CHARTER §4.4` 为四个窄例外（新增 `§4.4(4)` 一线工程团体与高信誉 KOL 实证门禁）并加 Check 17；清退 3 个违规噪源（`2610.06255` 0 实验概念文、`2610.36570` 纯模拟非顶会 CASEL 并撤回 `E-15`、`open-ontologies` 单人无外部采用仓）留墓碑并入黑名单；全量复核留存 `probation` 源；② **六条认知 Lane 与「1 + 3」薄门禁卡**：拆解原 `src/web/` 为 `standards / production / engineering / conferences` 四条独立 lane（与 `papers / open-source` 共 6 条 lane / 65 源统一登记 [`src/manifest.md`](../../src/manifest.md)）；瘦身根 `AGENTS.md` 并配齐 `src/AGENTS.md`、`topics/AGENTS.md`、`deliverables/AGENTS.md` 三份工位薄门禁卡，清理 `topics/README.md` 与 `deliverables/README.md` 滞后计数，新增 **Check 18** 强制校验四份 `AGENTS.md` 存在、防膨胀行数上限与零动态计数硬编码；③ **7 个高信噪比新源与全链回写**：入库 3 张一线工程实证（`MartinFowler`、`Anthropic` Agent Memory、`Stripe Evals` + `stripe/forge`）、3 篇顶会/高影响论文（`2606.15828`、`2606.07297`、`2606.03145` 双源化 `E-12`）与 `fluree/db`（闭合 `E-23` 双实现）；立 `E-42`/`E-43` 并全链重写 `01/02/03` 正文及 8 张 SVG（全量 `rsvg-convert` 实渲目视复核），`check_repo.py` Checks 1–18 **0 errors / 0 warnings**。
- **2026-11-28 交付物 SVG 分份完全自包含与视觉扩容（27 → 47 张全验 SVG）**：① **分份自包含重构**：顶层 `deliverables/_figures/` 收口为仅留 2 张共享门户总图（`harness-six-seams-loop.svg`、`three-layers.svg`），将 `01-capability-map.svg`、`02-recipes-map.svg`、`03-six-positions.svg` 迁回各自 `_figures/`，全仓彻底清零跨份 SVG 引用与链接（0 重复拷贝，任意一份交付物目录均可独立拆走且图件 100% 完整）；② **+20 张按受众定制的新图**：`01` 扩至 7 张（+4：K 阶梯衰减、编译盈亏与落盘拍板、01×10 试点核对单、七步定档流水线）、`02` 扩至 15 张（+7：多防线底座与组合路线、R5 双 SHACL 防空靶包装器、R9 暂扣状态机、R7 双态与豁免槽、R10/R11 离线与 OBDA、运维双账本去噪铁三角、跨接缝调用时序）、`03` 扩至 12 张（+6：context/memory/evidence/action 四张机制边界图、B1–B15×M1–M5 边界缺口全景、Claim 四步走查图）、`10` 扩至 11 张（+3：美国双轨分水岭、中国三栏证据漏斗、九缺口×七翻盘触发图），全部经 `rsvg-convert` 实渲逐张目视核验；③ **永久制度化与硬门禁**：写入 [conventions.md](../rules/conventions.md#交付物内容品控五条) 品控第 5 条、刷新 [deliverables/_figures/README.md](../../deliverables/_figures/README.md)，在 `check_repo.py`（Check 11）加入交付物跨份借图/借链硬报错，实跑 **0 errors / 0 warnings**。

## 怎么刷新

```bash
python3 meta/tools/check_repo.py
```

- 通过：更新本页的“最后自检”日期与计数；一次性的改动记录写 [state-log](./state-log.md)，不写回本页。
- 失败：先修，不提交。
- 本文的计数是**手工维护的唯一副本**；`check_repo` 会比对“最后自检”里的文件数，脚本能数的优先信脚本。
