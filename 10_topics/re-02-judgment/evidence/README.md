---
status: draft
updated: 2026-11-14
rq: [RQ2, RQ4]
evidence: [E-37]
---

# 输出时证据契约：从模型自评标签升级为运行期结构证据

> **2026-11-14 升级**：此前唯一来源 OA-RAG（E-03）撤回导致本页成为空白缺口（原 W-02）。第二波现已补入两路互证一手新源：**① [`VeriGraph`](../../../00_src/papers/2606.16603-verigraph/digest.md)**（`admitted`，`2606.16603`，运行期变量强制绑定 `compute/bind/infer` 异构 DAG）；**② [`GraphRail`](../../../00_src/papers/2611.06662-graphrail/digest.md)**（`probation`，`2611.06662`，小模型抽三元组 + 确定性六态裁决表）。原 OA-RAG 的 F1–F8 已留在下方与 `findings.md` 标 `推测（历史示例）`。

> 输出或推理步正在形成时：这里问「如何保证结论里的断言真正来自已存在观察/执行状态，而不是由模型在回答里顺嘴自评一个 `grounded` 标签」。输出后的语义与模式校验归 [checker](../checker/README.md)。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | **2 项现役实证判断（F9 `VeriGraph` / F10 `GraphRail`）** + F1–F8 原 OA-RAG 机制参考（`推测`）（[findings](./findings.md)） |
| 未发现 / 开放 | 5 条（[frontier](./frontier.md)） |
| 下一步 | 2 个候选（[frontier](./frontier.md)） |
| 最后扫描 | **2026-11-14** |
| 覆盖 | 运行期变量绑定 DAG、外置三图确定性六态比对与接地双门限评测；不含输出后全局规范校验（[checker](../checker/README.md)） |

## 当前判断

- **运行期证据必须是强校验结构 DAG，而不是模型自打分的接地标签（`E-37` · VeriGraph `admitted`）。** 运行时通过 `compute`（执行计算）、`bind`（环境检查所引变量/快照真实存在，无则结构拒收）与 `infer`（前置前提→派生节点）构建异构 DAG：4 项数据基准上 `VeriGraph-8B` 取得 Overall **`73.68`**、证据可恢复率 GR **`87.61%`**（超越 GPT-5.4 `72.01 / 78.52` 与 Claude-4.5-Opus `73.22 / 73.57`）。**关键反直观**：消融 `w/o Traj SFT` 会刷出 **`95.01% GR`** 却把总分砸到 **`37.78`（TableBench `6.22`）**——绝不可单用 GR 作验收，必须 `Task Score ∧ GR` 双门限合评；而仅加 `outcome-only RL` 会诱导模型绕过证据图猜答案（GR 跌回 `76.46%`）。[F9](./findings.md)
- **「终局答对」常掩盖过半的过程无据错误；应把小模型当「抽词器」而非「裁判」（`E-37` · GraphRail `probation`）。** 在最终 EM 已经答对的 Search-R1 轨迹里，仍藏着 **`19.6%`（Hotpot）/ `55.1%`（2Wiki）/ `43.7%`（MuSiQue）** 未接地幻觉或实体冲突。GraphRail 用 `0.5B` 小模型分别抽取问题 `G_Q`、时序证据 `G_{D<t}` 与推理步 `G_{T_t}` 三元组，再过最小字段阈值 `min s_f ≥ 0.60` 与六态真值表，离线 `F_6` 胜过 `GPT-4.1-mini` **15–35pp**、5-seed 方差仅 **`±0.4`–`±0.6`**。但直接将修正模板硬塞进约束刚性的 ReAct 槽反导致 Hotpot `42.0→39.0` 退步，审计信号与规划接口仍须解耦。[F10](./findings.md)
- **`[历史示例，原源 OA-RAG 已移出]`**：Concept card 三原语接口与“检索率是前提瓶颈”作机制参考保留 `推测`，不再引用原精确数值。[F1–F8](./findings.md)

## 文件地图

| 想知道 | 去 |
|---|---|
| 四个等级/为什么有用/失效 | [mechanism](./mechanism.md) |
| 接口字段、调用预算、name linking 参数 | [mechanism · 接口与预算](./mechanism.md) · [findings F4/F5/F8](./findings.md) |
| 成本、stop condition、客户价值（V1–V3） | [mechanism · 实施与客户价值](./mechanism.md) · [findings F6/F7](./findings.md) |
| 何时别用（无 reasoner/SPARQL、超出覆盖、文本阅读/计算为主） | [mechanism · 何时别用](./mechanism.md) |
| 八条判断的证据/数字 | [findings](./findings.md) |
| 还缺什么、下一步 | [frontier](./frontier.md) |
| 原始论文（已移出） | [tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36335) |

## 边界

- **不是形式保证。** 等级是模型自评；不能当自动放行依据。
- **不是输出后判定。** 它约束输出的格式与证据声明；是否放行仍由 checker/人决定。
- **不解决检索覆盖。** 过滤后 E=∅ 时走 `P_own`、不报 grounding，也不能补内容；`unrelated` 只表示「有观察但与问题/答案无关」，不是「没检索到」。
- **没有文本 span。** 观察是整卡/ASK 结论/查询绑定级别的引用；句级定位是缺口（[frontier G3](./frontier.md)）。
- **不同 context 预算不可直接比。** 8,192 是论文全方法统一口径；96.7k tokens/22 calls 是 i-MedRAGdoc 在 262k 下的加报，不是 8k 同预算对照；32k 论文未测（digest 的外推，`推测`）。见 [findings F8](./findings.md)。
- **前提不满足就别上。** 没有 OWL reasoner/SPARQL endpoint、问题超出本体覆盖、答案主要靠文本阅读/计算、需要形式正确性保证时，机制不成立（方法依赖 `已核`；选型判断 `推测`）。详见 [mechanism · 何时别用](./mechanism.md)。

## 关联

- 派：[02 判定](../README.md) · 结论：[原 E-03（已撤回）](../../conclusions.md)
- 相邻：[checker](../checker/README.md) · [03 知识 projection](../../re-03-knowledge/projection/README.md)
- 成本：[re-06-measure/feasibility](../../re-06-measure/feasibility/README.md)
