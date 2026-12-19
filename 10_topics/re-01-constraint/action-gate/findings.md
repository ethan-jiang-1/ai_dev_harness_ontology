---
status: draft
updated: 2026-11-28
---

# 动作前拦截 · 发现（F）

> 只放**已经能站住**的判断。每条带等级、条件、反例/边界、来源。
> `F` 编号是子主题局部编号；跨页引用写 `action-gate/Fx`。

## 索引

> **2026-11-28 对账**：F1/F2/F3 的源 POLAR（原 E-04/E-13，2026-11-11）与 F5/F6 的源 CASEL（原 E-15，2026-11-28，[tombstone](../../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)）均已撤回，降为 `推测`（历史机制参考，不作活证据）。现役实证见 F7 及 `E-34` / `E-35` / `E-40`。

| ID | 判断（一行） | 等级 | 详细 |
|---|---|---|---|
| F1 | 可逆性可以做成类型化判据（T1–T5 + 反向搜索），比 LLM judge 可审计 | 推测（POLAR 已撤回） | [F1](./findings/reversibility.md#f1) |
| F2 | 约束收益随基线能力上升而下降；强模型/retail 常回退 | 推测（POLAR 已撤回） | [F2](./findings/reversibility.md#f2) |
| F3 | T1-only ≈ blanket veto；结构反向组合的贡献未隔离 | 推测（POLAR 已撤回） | [F3](./findings/reversibility.md#f3) |
| F4 | 可逆性 ≠ 安全性 ≠ 授权；合法用户意图可能被误拦（误拦率未测） | 推测 | [F4](./findings/authorization.md) |
| F5 | 多模式分配是 harm–approval 前沿上的取舍（历史模拟设计参考） | 推测（CASEL 已撤回） | [F5](./findings/multi-mode.md#f5) |
| F6 | 评估应报 harm–approval–cost 前沿（历史模拟设计参考） | 推测（CASEL 已撤回） | [F6](./findings/multi-mode.md#f6) |
| F7 | 阶段对齐三态监护 `StepSafe-4B/8B` 在 5 基准取得开源最高均衡分 `J=53.0/54.4` 与 `StepSafe-8B` 的 `h` 点精准拦截（`29.3%`），证明语义动作护栏成败在介入时机；但残余 `21.7%` ASR 表明不可替代 Cedar/MFOTL 硬闸 | 已核（论文+代码，E-40） | [StepSafe digest](../../../00_src/papers/2610.20960-stepsafe/digest.md) |

## 怎么读

- 想看**机制**：去 [mechanism.md](./mechanism.md)。
- 想看**接口/参数/标注协议/成本公式/替代方案/stop 的工程口径**：去 [mechanism 的「工程发现 1–4」](./mechanism.md)。
- 想看**缺什么/下一步**：去 [frontier.md](./frontier.md)。
- 想看**历史撤回源**：CASEL 已于 2026-11-28 移出，见 [tombstone](../../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)；POLAR 已于 2026-11-11 移出，见 [tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082)。
