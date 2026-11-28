---
status: draft
updated: 2026-11-28
parent: ../README.md
---

# 2. 导读：先定错，再挑唯一一条配方

> 本页给工程负责人与架构师规划最短落地阅读路径；读完即可选定单一接缝配方，写出接口契约、停线与回滚预案。

<img src="../../_figures/02-recipes-map.svg" alt="十三条工程配方选型地图" width="100%">

## 最短路径（10 分钟）

1. 先读 [01-overview](01-overview.md#0-一页结论)：明确本手册只讲「怎么做与何时停」。
2. 再看 [03-map](03-map.md)：走完五步排除法与故障分诊表，锁定唯一接缝与执行形态。
3. 记住铁律：**先过四项准入体检，再按主错误只挑一条配方开旁路；严禁三条并行。**

## 30 分钟：先看一份填实的 2026 契约包

直接打开 [04-artifact-pack](../04-appendices/04-artifact-pack.md)，从交接总表一路看到 Cedar 策略、SHACL 形状、证据图、进程外提交收据与 §10 访问控制核对单——先看清楚「做完交出去长什么样」，再决定要不要开工。

## 连续读法（五页，约 40 分钟）

1. [01-overview](01-overview.md#0-一页结论)：案例、主线与三条判断。
2. [03-map](03-map.md#21-五步法与决策树)：定错 → 准入 → 选位置 → 选形态 → 定尺子。
3. [01-readiness-r00](../02-recipes/01-readiness-r00.md)：四项准入体检，任一项不过先修数据底座。
4. 在 [02-recipes/](../02-recipes/README.md) 中按错误类型挑**唯一一条**配方精读。
5. 对照 [04-artifact-pack](../04-appendices/04-artifact-pack.md) 与 [01-ledger](../03-operations/01-ledger.md) 写出最小旁路方案。

## 按任务速查

| 你手头的工程任务 | 先读 | 配套查阅 |
|---|---|---|
| 判断该切入哪个接缝 | [03-map](03-map.md) | [04-approach](04-approach.md) |
| 开工前验明数据能不能用 | [01-readiness-r00](../02-recipes/01-readiness-r00.md) | [04-artifact-pack](../04-appendices/04-artifact-pack.md) |
| 设计验收与噪声基线 | [06-acceptance](06-acceptance.md) | [01-ledger](../03-operations/01-ledger.md) · [02-evaluation](../03-operations/02-evaluation.md) |
| 做预算、灰度与回滚预案 | [03-cost](../03-operations/03-cost.md) · [04-rollout](../03-operations/04-rollout.md) | [05-domains](../03-operations/05-domains.md) |
| 核对评审反模式与撤回清单 | [05-boundaries](05-boundaries.md) | [06-canonical](../04-appendices/06-canonical.md) · [05-glossary](../04-appendices/05-glossary.md) |

## 不要先读

- 不要从第一条配方一路通读到第十二条：先跑体检，再挑最痛的那一条。
- 没定接口与基线前不要先算预算表：缺少分母的成本估算只会误导立项。
