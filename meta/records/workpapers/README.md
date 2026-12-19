---
status: draft
updated: 2026-12-19
---

# 工作底稿（workpapers）：非交付记录

> **边界判据（[ADR 0016](../../adr/0016-unify-meta-structure.md)）**：这里放**没有 `plan_status` 的交付物评估底稿**（冷读记录、质量评分、内容审计、精读报告、缺口盘点、接线报告）。它们可以引用 `00_src/` 与 `10_topics/`，但不构成 `E`、不新增规则、不进对外阅读路径。
>
> 有 `plan_status`、需要推进的计划放 [meta/plans/](../../plans/README.md)；已执行完毕的历史计划已归档至 [meta/archive/2026-11/plans/](../../archive/2026-11/README.md#2026-11-已归档计划)。常设规则在 [AGENTS](../../../AGENTS.md) / [CHARTER](../../../CHARTER.md)。

| 文件 | 对应交付物 | 说明 | 性质 |
|---|---|---|---|
| [2026-12-19-expansion-radar.md](2026-12-19-expansion-radar.md) | 全仓 · 视野扩展 | **2026-12-19 扩展雷达底稿**：途径 1（18 篇 2026 H2 arXiv PDF 全文核验）+ 途径 2（Apache Ossie / MetricFlow / Cube / Shopify Dispatch 等）；识别 6 个新子分支，记录 5 份入库 + 15 项 `frontier` 线索 + 无关/过窗放弃清单 + 2 条存量预警 | 参考（扩展雷达） |
| [2026-12-19-fresh-agent-harness-recheck.md](2026-12-19-fresh-agent-harness-recheck.md) | 全仓 · harness | **独立 Fresh-Agent 五题回归与九维复评**：修前实测均值 `6.7/10`（agent proxy），揪出 `audit_sources.py` 双重计数/日期正则与跨文档漂移并记录修复 | 参考（独立复评） |
| [2026-12-19-harness-quality-assessment.md](2026-12-19-harness-quality-assessment.md) | 全仓 · harness | **六维成品粗评 + 入口十维 harness 评估**：交付物官方分仍为 2026-12-17 v1.3；入口/信息流/可追溯强，独立证据与外部验证为瓶颈；不替代正式评分 | 参考（harness 评估） |
| [2026-12-17-harness-quality-review.md](2026-12-17-harness-quality-review.md) | 全仓 · harness | **五视角评估基线**：交付物 v1.3 独立复评（01=86.4 / 02=82.0 / 03=84.6 / 10=88.6）、证据/流程/买方结论、评分不可复算与 QA 盲区 | 参考（评分基线） |
| [2026-12-17-quality-review-final.md](2026-12-17-quality-review-final.md) | 01–03 / 10 | **最终独立代理复评（v1.3 十二维）**：01=86.4 / 02=85.6 / 03=87.0 / 10=88.6，G1–G5 全过；外部验证仍未做 | 参考（评分收口） |
| [2026-12-17-cold-read-answer-key.md](2026-12-17-cold-read-answer-key.md) | owner 冷读 | 10 题答案键（facilitator only）；不随外部冷读包发 | 参考（冷读工具） |
| [2026-11-28-audience-cold-read.md](2026-11-28-audience-cold-read.md) | 全仓（START / 01–03 / 10） | **三角色受众对抗性冷读与三轮闭环记录**：CTO/首席架构师/技术审稿人全量挑刺、上游修复回路、13 旧图修复 + 4 新图实渲目视核验、Check 16 机检防假绿加固（0 errors / 0 warnings） | 参考（冷读与闭环） |
| [2026-11-28-quality-review.md](2026-11-28-quality-review.md) | 01–03 / 10 / START | **Phase 0–3 提质后全仓质量复评（rubric v1.3）**：G1–G5 全过；旧自评总分不能按维分复算，见文末 2026-12-17 更正（重算 01=86.6 / 02=85.6 / 03=83.4 / 10=90.2） | 参考（评分） |
| [2026-11-12-content-gap-survey.md](2026-11-12-content-gap-survey.md) | 全仓 | **内容缺口盘点**：purge 后证据基座、按派缺口、横切缺口、优先级行动清单 | 参考（缺口盘点） |
| [2026-11-12-05-quality-review.md](2026-11-12-05-quality-review.md) | 10（原 05） | **10 落地现状质量评估（rubric v1.2）** | 参考（评分） |
| [2026-11-11-adr-0011-handoff-to-01.md](2026-11-11-adr-0011-handoff-to-01.md) | 01 | **跨会话交接**：ADR 0011 生效；K0–K4 按论文实验条件标注 | 日志（已回执） |
| [2026-11-11-cold-read.md](2026-11-11-cold-read.md) | 01 / START | **代理冷读（第 9 步）**：第一轮 68 → 第二轮 86；真人冷读未做 | 参考（冷读） |
| [2026-11-11-command-board.md](2026-11-11-command-board.md) | 全仓 | 逐批进度日志：P0–P4 每批改了什么、`check_repo` 结果 | 日志 |
| [2026-11-11-content-audit.md](2026-11-11-content-audit.md) | 01/02/03 | **内容审计**：硬句/锐句/水句密度；三个税与门口悖论 | 参考（审计） |
| [2026-11-11-content-read.md](2026-11-11-content-read.md) | 01–04 | **精读报告**：逐页读 41 万字符，判词与证据行号 | 参考（精读） |
| [2026-11-11-content-repair.md](2026-11-11-content-repair.md) | 01–04 | **内容修复（P0–P2）**：四张 W 表、gap 处补自测协议、03 换叙事 | 参考（修复） |
| [2026-11-11-exp-004-citation-audit.md](2026-11-11-exp-004-citation-audit.md) | 02 R4 | **EXP-004**：20 条 claim+E 行引文正确性审计 | 历史（审计） |
| [2026-11-11-k-ladder-provenance.md](2026-11-11-k-ladder-provenance.md) | 01 | **K0–K4 来源核查**：论文条件 vs 行业标准与修正 | 参考（术语核查） |
| [2026-11-11-quality-review.md](2026-11-11-quality-review.md) | 01–04 | **质量评估（rubric v1.1）**：基线/整改/复评/§12.4 独立评分（01=77 / 02=77 / 03=73） | 参考（评分） |
| [2026-11-11-scan-report.md](2026-11-11-scan-report.md) | 01–04 | **旧噪声扫描**：撤回 E/旧效应量/借权威/旧计数扫描与干净门 | 参考（扫描） |
| [2026-11-11-score-after-repair.md](2026-11-11-score-after-repair.md) | 01–04 | **评分（补偿后）**：门槛全过；desk 87/86/83/88 与 §11–§12.3 对比 | 参考（评分） |
| [2026-11-11-status.md](2026-11-11-status.md) | 01–04 + 术语 | 一页状态快照（2026-11-11）；**现行计数以 [state](../../status/state.md) 为准** | 参考（快照） |
| [2026-11-11-trunk-wiring.md](2026-11-11-trunk-wiring.md) | 01–04 | **接线报告（第 7 步）**：定义句 `（N: 标准名）`/`（local）` 逐页记录 | 参考（接线） |
| [2026-11-10-gap-assessment-report.md](2026-11-10-gap-assessment-report.md) | 01/02/03 | **差距评估结果**：27 格评估与三种缺口 | 历史（评估） |
| [2026-11-10-stage-review.md](2026-11-10-stage-review.md) | 全仓 | **阶段盘点（2026-11-10）**：四层水位与阶段复盘 | 历史（盘点） |

**维护**：新产生的质量评估/冷读/内容审计报告继续落本目录（`YYYY-MM-DD-<slug>.md`），不加 `plan_status`；只读参考，不在本目录另立规则或待办。
