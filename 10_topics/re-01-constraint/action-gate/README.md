---
status: draft
updated: 2026-11-28
rq: [RQ2, RQ5]
evidence: [E-34, E-35, E-40] # 原 E-04/E-13(2026-11-11)、E-15(2026-11-28) 已撤回
---

# 动作前拦截

> 模型决定调用工具、尚未真正调用之前：这里问「这个动作有没有可接受的逆路径/该分配多少审查」，不负责落盘后的提交契约。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | 6 条（[findings](./findings.md)） |
| 未发现 / 开放 | 5 条（[frontier](./frontier.md)） |
| 下一步 | 4 个候选/检索式（[frontier](./frontier.md)） |
| 最后扫描 | 2026-11-08 |
| 覆盖 | 动作前的可逆性判定、多模式分配、审批/成本；不含落盘前（[commit-gate](../commit-gate/README.md)）与推理期（[reasoning-gate](../reasoning-gate/README.md)） |

## 当前判断

> **2026-11-28 对账**：原 POLAR（E-04/E-13，2026-11-11）与纯合成模拟 CASEL（E-15，2026-11-28，[tombstone](../../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)）均已撤回，以下对应条目仅作历史机制设计参考，不作现役实证。本页现役实证由 **`E-34`（Formal RV + Cedar）、`E-35`（Refusal Transfer）、`E-40`（StepSafe + SafeMCP）** 共同支撑。

- **可逆性可以做成结构化判据（POLAR 已撤回，机制参考）。** POLAR 用 T1–T5 类型化关系 + 反向搜索 + 最弱一步分数，比 LLM judge 可审计。`推测`（源撤回）
- **收益与基线能力反向（POLAR 已撤回，历史示例）。** 强模型/retail 经常回退；硬护栏可能只剩代价（编码代理实证分层反转见 `E-42`）。`推测`（源撤回）
- **「结构」还没被证明（POLAR 已撤回，历史示例）。** T1-only ≈ blanket veto，增益却不比 full 小；结构反向组合的贡献未隔离。`推测`（源撤回）
- **多模式分配的 harm–approval–cost 前沿（CASEL / 原 E-15 已于 2026-11-28 随源撤回，历史机制参考）。** 原纯合成模拟仅作多模式分流接口参考，不再作现役数值锚。`推测`（源撤回）
- **外置确定性网关不可被 Prompt/权重拒绝替代（`E-35`）**：对话域拒绝迁移到工具调用失效 9.8%–65.7%，干预会误杀 82%–90% 良性调用（[2610.28982](../../../00_src/papers/2610.28982-refusal-transfer/digest.md)）；工程上应由类似 [cedar-for-agents](../../../00_src/open-source/cedar-policy-cedar-for-agents/digest.md) 把 MCP 契约与权限规则（与 [policy](../policy/README.md) 对接）编译成 Default-Deny 网关，并可结合 [SafeMCP](../../../00_src/papers/2606.01991-safemcp/digest.md)（`Qwen3-8B` 学习型动态工具裁剪，降 -38% 费用但 Claude-3.5 效用 -12pp）作前置降噪对照。
- **时序约束 + 数据来源因果绑定（`E-34`）**：静态单步白名单无法阻断组合攻击或间接注入；在运行时监控器编入跨步顺序约束可截停 >50% 攻击，但必须强绑定操作参数来源因果（不绑定 `call ∧ answer` 旁路率达 94–99%，绑定后 0%；[2610.09793](../../../00_src/papers/2610.09793-formal-rv-agents/digest.md)）。
- **语义步级监护的关键在介入时机而非灵敏度阈值（`E-40`）**：针对需语境意图推理的灰区动作，阶段对齐三态模型 `StepSafe-4B/8B`（`CONTINUE / ASK / STOP`）在 5 基准取得开源最高均衡分 `J = 53.0 / 54.4`（`StepSafe-8B` 精准于最后可防步 `h` 拦截 `29.3%`，远胜过早错杀一半良性任务的轨迹级监护器 `Util 34.7–41.3%` 与盲目内容护栏 `ASR 47–76%`；[2610.20960](../../../00_src/papers/2610.20960-stepsafe/digest.md)）。**但仍有 `21.7%` 残余 ASR，概率型动作监护只能作为静态 Cedar/MFOTL 之后、边界提交闸之前的语义第二道门**，不可独立兜底不可逆外写。`已核`（实验 + `carriegu0818/StepSafe`）

## 文件地图

| 想知道 | 去 |
|---|---|
| POLAR/CASEL 的机制怎么跑 | [mechanism](./mechanism.md) |
| 接口/参数/标注协议/成本公式/替代方案/stop 与客户指标 | [mechanism](./mechanism.md) 的「工程发现 1–4」 |
| 每条判断的证据/数字/条件 | [findings](./findings.md) |
| 还缺什么、下一步看什么 | [frontier](./frontier.md) |
| 新补锚点（2026-11-14） | [SafeMCP](../../../00_src/papers/2606.01991-safemcp/digest.md) · [Formal RV](../../../00_src/papers/2610.09793-formal-rv-agents/digest.md) · [Refusal Transfer](../../../00_src/papers/2610.28982-refusal-transfer/digest.md) · [StepSafe](../../../00_src/papers/2610.20960-stepsafe/digest.md) · [cedar-for-agents](../../../00_src/open-source/cedar-policy-cedar-for-agents/digest.md) |
| CASEL 原卡（2026-11-28 已移出） | [tombstone](../../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)（原 E-15 已撤回） |

## 边界

- **只拦动作，不验产出。** 产出后的语义判定归 [02 判定](../../re-02-judgment/README.md)。
- **只判可逆性，不判意图/授权。** retail 的 return/exchange 出现在 block log，但没有 harm/授权标签，**不能判定是否误拦**；合法意图需要意图/授权层。
- **不保证逆操作能执行。** 「有逆序列」不等于「恢复成功」；本文不模拟完整 s′。

## E-04 能/不能支撑什么（E-04 已撤回，历史参考）

- **能**：护栏收益不普遍（18 格仅 8 格改善）；强模型/retail 回退；T1-only ≈ blanket veto，结构贡献未隔离；reward 不是防伤害度量。
- **不能**：不能支撑「结构已被证明有效」（恰相反）；不能支撑「reward 会低估收益」（方向未测）；不能支撑「合法意图被误拦」（作者未归因，F4 是 `推测`）；不能支撑 P3b「来源偏向」（未测来源）。

## 关联

- 派：[01 约束](../README.md) · 结论：[E-34 / E-35 / E-40](../../conclusions.md)（原 E-15 已撤回）
- 相邻：[commit-gate](../commit-gate/README.md)（落盘前）· [reasoning-gate](../reasoning-gate/README.md)（推理期）· [policy](../policy/README.md)（策略编排与 SMT 对比）
- 成本/可行性：[re-06-measure/feasibility](../../re-06-measure/feasibility/README.md)
