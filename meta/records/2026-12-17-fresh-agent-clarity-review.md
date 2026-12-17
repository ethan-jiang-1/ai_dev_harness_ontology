# 2026-12-17 Fresh-agent 评审（基线）

> 目的：用两个**独立、只读、无本会话上下文**的 subagent 从冷启动视角评估本仓是否能在不读全库的情况下被新 Agent 驾驭，并给出结构/账本修复的优先顺序。本记录是评审案卷，不是当前计数；当前状态见 [current.md](../status/current.md) 与 [state.md](../status/state.md)。

## 方法

两个 subagent 均以仓库根 `README.md` / `AGENTS.md` 为入口，独立走三层任务路由并运行只读 `python3 meta/tools/check_repo.py`。评审发生在编号目录迁移（`1b6b9e8`）之后、fresh-agent 修复（`16b5f4b`）之前。评分 1–10，越高越好；二者权重不同，故同时列维度分与各自 overall。

| 维度 | 独立 A | 独立 B | 均值 |
|---|---:|---:|---:|
| A 入口与冷启动 | 8 | 7 | 7.5 |
| B 信息流与目录语义 | 9 | 8 | 8.5 |
| C 指令层单一权威 | 6 | 6 | 6.0 |
| D 任务路由与加载集 | 7 | 8 | 7.5 |
| E 证据可追溯 | 8 | 6 | 7.0 |
| F 自检与防漂移 | 6.5 | 6 | 6.3 |
| G 文档一致性与链接健康 | 6.5 | 6 | 6.3 |
| H 上下文成本 | 8 | 8 | 8.0 |
| I 边界与护栏清晰度 | 9 | 7 | 8.0 |

**Overall**：独立 A 加权 **7.45**；独立 B **7.0**（约 7.2）。两位评审都建议：先修内容/账本不一致，再谈结构与增长。

## 评审发现（修复前）

1. **撤回源残留**：[loading.md](../../meta/workflow/loading.md) 仍把 `E-15` 列为有效主力；`10_topics/06-measure/feasibility/README.md`、`10_topics/06-measure/metrics/mechanism.md` 仍把 `CASEL / E-15` 当现役证据。
2. **账本不一致**：[state.md](../status/state.md) 的 withdrawn-L 写 44（claims 实算 37）；`10_topics/objects.md` 头部 130/98（实为 133/101）；根 README 的移出源/撤回 E 计数陈旧。
3. **HN signal 卡**：[HN 卡](../../00_src/production/hn-netflix-ontology-observability/hn-netflix-ontology-observability.card.md) 曾写 `admission: admitted`，与 manifest、state、正文的 `signal` 矛盾。
4. **权威链冲突**：[CHARTER.md](../../CHARTER.md) §9 曾写 `宪章 > AGENTS > meta`，与 [ADR 0012](../adr/0012-instruction-layer-single-home.md) / 根 AGENTS 相反。
5. **指针老化**：`20_deliverables/README.md` 撤回审查只指 2026-11-11；`00_src/README.md` 仍指已拆掉的 `web/` lane；`loading.md` 的 ADR 范围停在 0017；`meta/README.md` 把 schema 位置写成“根目录”。
6. **闸门盲区**：`check_repo.py` 的 warnings 不导致失败，但 AGENTS 要求 0 warnings；retracted-ID 的 caveat 是整行正则；state 的 withdrawn-L、objects 头部、HN 卡准入没有机检。

## 修复与后续

- 2026-12-17 `16b5f4b` 修：E-15/CASEL 现行页、三处计数、HN signal 卡身份与 `CHARTER §5 EX-02`、陈旧指针、CHARTER §9 权威链、check_repo warnings=失败、withdrawn-L 与 objects 头部机检。
- 后续结构迁移见 [2026-12-17 框架迁移计划](../archive/2026-12/plans/2026-12-17-absorb-sdlc-eval-governance.md) 与 [decisions](decisions.md) `D-01`。

## 迁移后复评（2026-12-17）

两个**新的独立只读 subagent** 在迁移完成、check 绿灯的当前树上复评；评分表见各自原报告。复评期间工作树仍在继续修（例如 state-log 迁移条目与文档修订），最终树以本页和 [state](../status/state.md) 为准。

| 维度 | 基线均值 | 复评 3 | 复评 4 | 复评均值 |
|---|---:|---:|---:|---:|
| A 入口/冷启动 | 7.5 | 8 | 8 | 8.0 |
| B 信息流/目录语义 | 8.5 | 8 | 8 | 8.0 |
| C 指令层单一权威 | 6.0 | 7 | 6.5 | 6.75 |
| D 任务路由/加载集 | 7.5 | 7.5 | 8 | 7.75 |
| E 证据可追溯 | 7.0 | 8 | 7.5 | 7.75 |
| F 自检/防漂移 | 6.3 | 7.5 | 7.5 | 7.5 |
| G 文档一致/链接健康 | 6.3 | 6.5 | 7.5 | 7.0 |
| H 上下文经济 | 8.0 | 7.5 | 8 | 7.75 |
| I 边界/护栏 | 8.0 | 8 | 8.5 | 8.25 |
| **Overall（报告值）** | **7.2** | **7.6** | **~7.8** | — |

结论：两个 fresh 视角都认为新结构可读、可路由、检查严格，主线目标未构成阻塞；剩余问题集中在**规则所有权措辞、少数现行页码与历史例子的边界、计数放错层**。

复评指出且本轮已处理的项：

- **owner 边界歧义**：根 AGENTS 与 `10_topics/AGENTS` 改为同一句：agent 在既有证据门槛内新增/修订 L/E（含 L→E）；改已有 E/L 的方向/证据等级或撤回、CHARTER/准入/黑名单规则、RE 号段/新线/顶层目录、例外归 owner。
- **现行规则 CASEL/E-15 残留**：`meta/rules/staleness.md` 的 probation 例子与复核重点改为指向 current/源卡；`feasibility/mechanism.md` 将 CASEL 的已撤回数值明确为历史参考、移除活证据 `已核` 标签。
- **schema 权威措辞**：CHARTER §9 补 schema 为字段/枚举/证据等级唯一权威，conventions 只管写作口径；ADR 0012 加后注；相关活页 link label 改回 schema。
- **状态分家/指针**：current 不再堆历史计数；README 不再抄移出/撤回数字；修正 open-source README 的旧 web lane、README 的论文登记路径、`00_src/README` 的三条交付物/材料卡模板指针，并新增材料卡入库流程。
- **流程/登记**：round 模板补齐 state-log 与“轮目录只读”；registry 的新线步骤改为复制既有 RE 线骨架（不再误指 subtopic 模板）；records 索引补本评审；CHARTER §4.3 迁移窗已到期说明与 §5 例外标题修正。

复评后仍欠（已写入 [open-items](../status/open-items.md)）：`D8` Check 10 的撤回 ID 逐行 caveat 通用守卫；`D9` probation 观察期起算时钟冲突（需 owner 决定）。`meta/rules` 逐条“有检查或标人”的全面审计留作后续计划，不在本轮宣称完成。

> **后补（2026-12-17）**：`D8` 已随 Check 10 的逐句/分段 caveat 守卫补齐（seeded-fault 测试覆盖）；`D9` 已由 [D-04/D-08](../records/decisions.md) 统一为 `first_admitted` 起算，[open-items](../status/open-items.md) 不再列 D8/D9。本段保留评审当时的快照。
