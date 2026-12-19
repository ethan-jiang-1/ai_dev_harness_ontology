---
status: draft
updated: 2026-12-19
---

# 未办事项（open items）

> 本页只记**欠着的事**：已知债务、待裁或待复核项。现在做什么见 [current.md](./current.md)；计数见 [state.md](./state.md)；历史见 [state-log.md](./state-log.md)。本页不重复当前目标。

## 已知债务（别当成已完成）

> 这些是**已识别但未做完**的事。每条写清"缺什么、谁能关、判据"，避免下一轮误以为已完成。

| # | 债务 | 现状 | 关闭判据 |
|---|---|---|---|
| D1 | **10 仍无“四项齐全”A 类** | 8 条 A 类 admitted/probation（5 web + 3 论文）+ 3 家农商行 signal + 小红书 B + NHS signal；成本有五类价，**2026-11-12 补到两条客户自述投入**（江西 <50 万上限、江南 3 人×12 月），仍无同一买方建设+维护配对、无人月单价、无回收期；失败只有运行中的坑 + NHS「宣称 vs 使用」，无项目级 postmortem；五平台客户侧 0（已判定“窗口内不存在”，见 [frontier](../../10_topics/re-06-measure/feasibility/frontier.md) 与 10 的 90.3） | 出现任一条：带人月的审计复盘、项目级失败 postmortem、五平台任一客户署名复盘；写进 10 且可追到卡 |
| D2 | **坏样本清单无实测入口** | 原 04 fixture 的 8 条未跑坏样本 + clean FP 随 fixture 退役（ADR 0015）；清单留在 [consumability §4](../../10_topics/re-05-produce/representation/consumability.md)，是设计检查表、不是实测 | 不关：需要新的可跑样例（新份立项或仓库外 EXP），不在退役文档里补跑 |
| D4 | **02 R3 缺 extractor 规格** | **已关闭（2026-11-28）**：已在 [02-knowledge-r01-r03.md](../../20_deliverables/02-engineering-playbook/02-recipes/02-knowledge-r01-r03.md#r3--证据编译只买-claim--逐字-span) 落齐抽取器输入/输出契约、零宽容逐字偏移校验、覆盖 <50% 止损与原生分片回退规则（标 `示例/未测`） | 已关闭 |
| D5 | **03 施工细节未补（有意为之）** | T1–T5、Layer B、τ 无定义 | **不关**：需先有新的 admitted 源；现在补=把 withdrawn 装成手册 |
| D6 | **10 条 E 无做法（全是 withdrawn）** | 已撤回行不需要做法（2026-11-28 增撤回 E-15） | 不关；重新 admitted 时一并补 |
| D7 | **11 篇 `probation` 论文 + 7 张材料卡 + 1 个开源缺第二独立信号** | 2026-11-28 清退 `2610.06255`/`2610.36570` 并入 `2606.03145`；2026-11-29 新入 `2609.20804`；2026-12-17 G3 重裁三张 engineering 卡为 `probation`；2026-12-19 `2609.20804` 转 `admitted`，同日视野扩展新入 `2612.10226`/`2610.19342`（到期 2027-06-19）；其余到期 2027-05-11/14/28/29 | 到期前每张卡上出现第二个独立信号（I1–I5）；补不到退 `signal` |
| D10 | **外部验证与产品化仍是 owner 待办** | 外部冷读包、10 题/反馈表、outcome 指标、pilot charter/成本化估算/宿主 checklist 均已备好但未执行；本仓不代签真人验证、真实生产试点、许可/署名 | owner 安排至少 1 次外部冷读与 1 个真实 costed pilot；许可/署名由 owner 决定 |
| D11 | **更广 G3 来源独立性审计未完成** | 2026-12-17 本轮重裁了 3 张 engineering 卡（D-07/D-09 例外）；2026-12-19 `audit_sources.py` 盘点出：公司生产类 Glyph / FIRME 仅标 `I3`、开源 `qlever` / `great-expectations` 仅标 `I3`、`qcon-2026-zhongtai-ontology` 为 `source_type: talk`（摘要级却 `admitted`，波及 `10:6f`）；8 张标准卡已补 `gate: standard-in-force`（过 Check 26），但 `liveness` 仍无 `2026-06+` 带日期维护证据；以上 `admission` 均未改，等 owner 裁决 | owner 决定是否逐张降级/补独立信号/记例外/补带日期维护证据；下游不能把单信号源当跨组织独立验证 |

## 维护

- 新欠账写明「缺什么 / 谁能关 / 关闭判据」；关闭后标记或删除，并在 [state-log](./state-log.md) 留一行。
