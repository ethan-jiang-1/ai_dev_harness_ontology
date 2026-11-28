---
status: draft
updated: 2026-11-14
parent: ../README.md
---

# Recipes：索引与写法

> 13 条 recipe 回答「拿本体做某件事，具体怎么做」。它们不是 E，不证明效果；效应量回 E-xx，细节回 `topics/` 的 mechanism。

## 索引

> **2026-11-14 Wave-2 对账**：**A=3（R1/R10/R11）/ B=8（R2/R3/R4/R5/R6/R7/R8/R9）/ C=0 / gap=1（R12，另 R6 POLAR 可逆性分支留 W-03）**。

| Recipe | 一句话 | 接缝/形态 | 成熟度 | 主证据 |
|---|---|---|---|---|
| [R0 可执行性体检](01-readiness-r00.md) | 先证明本体能被执行，再选接缝 | 准入 | 配方 | E-12/E-20/E-38；E-02/E-03 已撤回 |
| [R1 点位语义](02-knowledge-r01-r03.md#r1--点位语义先把-tag-名和单位对齐) | 先对齐 tag 名/单位/质量码（可加别名/槽位） | 供给 / context | A | E-12 |
| [R2 知识投影文本](02-knowledge-r01-r03.md#r2--知识投影文本把领域知识写成文本固定分节是工程建议) | 投影成文本；固定分节是工程建议；先 K1 | 供给 / context | B | E-12 |
| [R3 编译](02-knowledge-r01-r03.md#r3--证据编译只买-claim--逐字-span) | 只买 claim+span，先算 `p_min` | 供给 / compiled | B | E-08/E-14 |
| [R4 证据契约](03-judgment-r04-r05.md#r4--输出证据契约让答案带依据和接地等级) | 运行期 Typed DAG+轨迹 SFT；`GraphRail` 仅旁路告警 | 输出时 / compiled | **B** | E-37 |
| [R5 checker](03-judgment-r04-r05.md#r5--输出后-checker先超过空结果重试) | 双 SHACL 防空靶/`DASH.FailureResult`+旁路长依赖语义审计 | 输出后 / engine | **B** | E-38 |
| [R6 动作闸](04-constraint-r06-r08-r09.md#r6--动作前外部闸门cedar--mfotl与可逆性子支-w-03) | Cedar Default-Deny + MFOTL + `StepSafe` 前缀预警（可逆性支留 W-03） | 动作前 / compiled·engine·none | **B**（可逆性支 gap） | E-34/E-35/E-40（E-04/E-13 withdrawn；E-15 参照） |
| [R7 身份/记忆](05-state-r07.md) | 先 registry，再状态；勿把 `strict` 当公理检查；契约锁压缩窗外 | 跨轮 / compiled·engine | B | E-05/E-17/E-36/E-41 |
| [R8 读路径](04-constraint-r06-r08-r09.md#r8--读路径过滤只做可见性不要当授权) | `trustgraph` 权限过滤 / `sparql-llm` VoID 前置校验；不当写授权 | read-path / engine·compiled | B（条件性） | E-20/E-21/E-22 |
| [R9 落盘授权](04-constraint-r06-r08-r09.md#r9--落盘前授权现在只能设计不要声称已落地) | 进程外 `KAIROS` OS/proxy 边界+`oxigraph`/`altk-evolve` 收据和解 | 落盘前 / compiled·engine | **B** | E-39 |
| [R10 离线/CI SHACL ](06-offline-obda-r10-r11.md#r10--离线ci-shacl把没检查完做成第三态) | 把「没检查完」做成第三态 | 离线/CI / compiled | A | E-20 |
| [R11 OBDA ](06-offline-obda-r10-r11.md#r11--obda-查询重写本体在查询编译时被执行) | 查询时编译，不预存语料 | supply / engine | A | E-20 |
| [R12 受监管供给](07-regulated-r12.md) | 证据 + solver + 人签核 | 供给+输出+人 | **gap** | Grid 已移出 |

## 每条 recipe 的十字段

1. 目标 / 不适用
2. 前提与使能条件
3. 接缝 / 形态
4. 最小数据契约
5. 实施步骤（两周 sprint 或 30–60 分钟准入）
6. 证据 / 数字 / 限定
7. 成本 / 工时 / 维护
8. 验收指标 / stop line
9. 失效模式 / 反例
10. 可抄锚点（论文/代码）

**填不满的字段，就是上游任务。** 不允许用「行业通常」补；要么有 E/digest，要么标 `推测` 或 `未知`。

## 怎么读

- 第一次：先读 [R0](01-readiness-r00.md)，再按「你的问题」选一条；不要一次上三条。
- 做方案：读目标 recipe 的 §1–§5 + [interfaces](../04-appendices/01-interfaces.md) + [ledger](../03-operations/01-ledger.md)。
- 做验收：读 §6–§8 + [evaluation](../03-operations/02-evaluation.md)。
- 做预算：读 §7 + [cost](../03-operations/03-cost.md)。
- 上线：读 [rollout](../03-operations/04-rollout.md)。

## 不做什么

- 不把 recipe 当 E；它们不证明「做了有效」。
- 不把多条 recipe 同时上；先一条 shadow，再扩。
- 不把 `context` 当约束；硬约束另进 R5/R6。
- 不把 R8/R9 当已落地；它们有明确的「不能证明」。
