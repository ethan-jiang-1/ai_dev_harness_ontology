# 动作前拦截 · 未发现与下一步

> `G` = gap（还没站住的判断）；`N` = next（下一步看什么）。稳定判断回 [findings](./findings.md)。
>
> **2026-11-29 对账注**：本页原定锚 POLAR（2610.08082）、Same Operation（2610.16838）、What Can Be Enforced（2607.22868）已于 2026-11-11 移出（[审计](../../../meta/records/audits/2026-11-11-source-purge.md)）；CASEL（2610.36570）亦已于 2026-11-28 审计移出（[质量审计](../../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)）。下表 G1–G3/N1–N2 中的 POLAR/CASEL 线索仅作历史方向参考，新源按 [01 frontier](../frontier.md) 五门重找。

## 未发现（G）

| ID | 缺什么 | 为什么重要 | 关闭它需要什么 | 去哪找 | 优先级 |
|---|---|---|---|---|---|
| G1 | False-veto / false-defer 率 | 护栏的隐性成本；retail 回退是否主要由误拦造成未测（block log 无 harm/授权标签） | 对 1,745 条 blocked decisions 人工标注「本可合法执行」 | POLAR 附录 B.3；CASEL 审批日志 | 高 |
| G2 | 复合动作的可逆性 | 单步都可逆，组合可能不可逆；当前只看单步/当前 state | 多步动作的逆序列组合 + 状态模拟 | POLAR 后续；规划/事务补偿（Saga） | 高 |
| G3 | T1-only 与 full 的配对差异 | 决定「结构」是否真的贡献，还是保守拒绝 | 同一 baseline、同一轨迹的配对实验 | POLAR tier ablation | 高 |
| G4 | 真实部署的审批成本/疲劳 | CASEL 的 8.7% vs Uncertainty 6.9% / Risk 12.6% 只是模拟 | 真实 approval 队列的时间/信任测量 | CASEL 部署路径；人因研究 | 中 |
| G5 | 意图/授权层怎么接 | 可逆性不能单独裁决合法用户意图 | 可逆性门 + 用户确认 + 策略引擎的组合 | retail、客服、金融场景 | 中 |

## 下一步（N）

| ID | 看什么 | 来源 / 检索式 | 预期改变哪条 F/G | 成本 |
|---|---|---|---|---|
| N1 | T1-only vs full 的配对复现 | POLAR 附录；查 `tier ablation reversible gate` | F3 / G3 | 中 |
| N2 | 动态/不确定性感知门 | `uncertainty-aware guardrail tool calling`；POLAR future work | F1/F2 / G1 | 中 |
| N3 | CASEL 的 γ_m 实测 | `consequence-aware selective execution deployment`；CASEL 作者后续 | F5/F6 / G4 | 高 |
| N4 | 审批疲劳/信任成本 | `human approval fatigue agent guardrail` | G4 | 中 |

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-08 | 本地 01 派深读（POLAR/CASEL） | F1–F6 成形；G1–G5 明确 | 先做 G1/G3 的标注/复现 |

## 候选队列

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| [Can You Undo It? Reversibility Classes (arXiv:2611.22075)](https://arxiv.org/abs/2611.22075) | 2026-11-17 提出 R0–R4 声明式可逆性分级契约，覆盖 20 个 MCP Server / 536 工具与 2,158 次运行实测，直击 `W-03` 可逆性空缺且披露 Git merge-state 恢复例外 | `signal`（单创业公司 Two Much Labs 2 作者，无 I1–I3，不进 `00_src/`） | 追踪顶会接收、独立评估或外部 MCP 生态采用后再过五门 |
| POLAR 后续 / 动态门 | 可能解决强模型回退 | 待扫描 | N2 |
| CASEL 部署版 | γ_m/审批成本的实测 | 待扫描 | N3 |
| Saga/事务补偿线 | 复合可逆性 | 待扫描 | G2 |
| Same Operation, Different Permission（2610.16838） | 同操作、不同权限的 guardrail 评估；直接测「被 block 的合法授权」 | 已移出（[tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-16838)） | 方向保留：按五门重找权限区分型 guardrail 新源 |
| What Can Be Enforced?（2607.22868） | false-block/miss 前沿 + conformal 校准 + 闭环前沿 | 已移出（[tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2607-22868)） | 方向保留：待窗口内多主体新源 |
