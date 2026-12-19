---
status: draft
updated: 2026-12-19
---

# 仓库状态戳（唯一计数账本）

> 这是全仓**唯一计数账本**。目标与边界见 [current.md](./current.md)，欠账见 [open-items.md](./open-items.md)，历史见 [state-log](./state-log.md)。README 只保留结构性摘要；数字冲突时以本页为准。
> 每次结构性提交前更新；自检命令见文末。

## 当前状态（2026-12-19）

| 项 | 值 |
|---|---|
| 宪章 | [CHARTER](../../CHARTER.md)：研究档案，不做实施；交付物是文档 |
| 阶段 | 内部研究档案；不做对外客户交付，因此不设客户资产/签核前置 |
| 论文 | 32 个目录（21 `admitted` + 11 `admitted (probation)`）；20 篇已按 [2026-11-11](../records/audits/2026-11-11-source-purge.md) 与 [2026-11-28](../records/audits/2026-11-28-source-quality-audit.md) 审计移出；2026-11-29 增补 `2606.17573`（Cordon，`admitted`）与 `2609.20804`（2026-12-19 补足 25 篇独立引用 I4 转 `admitted`）；**2026-12-19 视野扩展雷达**增补 `2608.15008`（NeurIPS '26 E&D，`admitted`）、`2609.00006`（11 系统源码解剖，`admitted`）、`2612.10226`（OntologyBench，`probation`）、`2610.19342`（A2-Failures，`probation`） |
| 开源 | 17 个项目（16 `admitted` + 1 `admitted (probation)`：`altk-evolve`；前轮清退 `open-ontologies` 并补入 `fluree/db` 闭合读路径双实现；全量已 pin commit、已消化） |
| 材料卡 | 23 张（15 `admitted` + 7 `admitted (probation)`：Snowflake / Sigma / IndusSpec-KG / HRKG-HD / MartinFowler / Anthropic / Stripe + 1 `signal` HN；按 [ADR 0018](../adr/0018-src-epistemic-lanes.md) 拆入 `standards` 12〔11 `normative` + 1 `informative` `apache-ossie`〕+ `production` 6 + `engineering` 3 + `conferences` 2，全仓 72 源统一总账见 [00_src/manifest.md](../../00_src/manifest.md)） |
| 主题 | 6 派 + 23 个子主题 + 00-harness 七部件 + 6 时刻 + 1 条形态轴 |
| 结论 | 46 条 E：30 已核原文 + 2 已核代码 + 4 推测 + **10 已撤回**（2026-11-29 以 `Cordon` 强化 `E-39`、以 `2609.20804` 强化 `E-42`；**2026-12-19 扩展整合轮**新增 `E-44`/`E-45`/`E-46`）；3 条 Q；4 条 C |
| 局部判断 | 127 条 L（01:30 / 02:17 / 03:22 / 04:14 / 05:14 / 06:30）；其中 **37 条 withdrawn**（源移出） |
| 硬对象 | 138 注册（**32 已随源撤回**；现存 106：H3 40 / H2 66；全表 H3 48 / H2 90）；明细见 [objects](../../10_topics/objects.md) 变更记录 |
| 证据配比（32 篇 + 17 开源） | 15 execution-test / 15 mechanism-only / 14 harness-evidence / 5 boundary-ruler |
| 执行形态（49 源：32 论文 + 17 开源） | engine 9 / compiled 16 / context 6 / label 1 / none 17 |
| 交付物 | 4 个子目录 + 共用入口 [START](../../20_deliverables/START.md)：01-capability-status（A=3 / B=8 / C=1 / 非本体=1 / gap=1）/ 02-engineering-playbook（A=3 / B=8 / C=0 / gap=1）/ 03-mechanism-reference（一组：判断/做法/机制，谈你的项目）+ **10-production-landscape**（另一组：实证，谈世界）；02 为 README 门厅 + 13 条 recipe（R0–R12）+ 账本/评测/成本/上线/领域 + 附录；03 为四层结构（入口 + 6 位置卡 + 谱外页 + 3 横切页 + 证据台账/边界/缺口 + 5 份精简参考，原旧版长文 `re-01-constraint-spectrum.md` 已归档至 `meta/archive/2026-11/`）；10 为落地现状·实证（**8 条 A 类 admitted/probation 生产证据**〔覆盖 7 家组织，含 3 条本份口径 `probation`：Snowflake / Sigma / Apple Glyph〕+ 1 张 OKF admitted 格式卡 + 3 家农商行客户自述 signal〔江西 <50 万上限、江南 3 人×12 月〕+ 小红书 DIBP（B）+ NHS FDP（signal）+ A–E 五类价格与投入锚点；五平台外部采用与失败率已判“窗口内不存在”；仍缺同一买方建设+维护配对与项目级 postmortem）。**原 04 合成走查已退役（ADR 0015）**；工作底稿在 [meta/records/workpapers/](../records/workpapers/README.md)（非交付），推进计划已收归 [meta/plans/](../plans/README.md)；原 7 章书稿计划已废弃，没有独立 handbook |
| 模型 | 不本地安装；Yovole 两个：`DeepSeek-V4-Flash` / `qwen3.8-27b`；直连超时；harness override 可调用，但 subagent 会调用工具，**不用于实验**，只做第二意见；见 [models](./models.md) |
| 最后自检 | 2026-12-19，`python3 meta/tools/check_repo.py`（Checks 1–26）：0 errors / 0 warnings（721 个 md；48 张全验 SVG〔分份自包含，0 跨份借图〕；1+3 薄门禁卡 `AGENTS.md` 齐全；E=46，Q=3，C=4，L=127；32 论文 / 17 开源 / 23 材料卡〔6 条认知 lane〕；主章内码全线 `< 2.0/1k`） |

## 当前目标 / 欠账

- 现在做什么与当前边界：[current.md](./current.md)
- 欠账与待办：[open-items.md](./open-items.md)
- 历史流水：[state-log.md](./state-log.md)

## 怎么刷新

```bash
python3 meta/tools/check_repo.py
```

- 通过：更新本页的“最后自检”日期与计数；一次性的改动记录写 [state-log](./state-log.md)，不写回本页。
- 失败：先修，不提交。
- 本文的计数是**手工维护的唯一副本**；`check_repo` 会比对“最后自检”里的文件数，脚本能数的优先信脚本。
