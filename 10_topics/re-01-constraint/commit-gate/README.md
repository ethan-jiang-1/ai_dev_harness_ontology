---
status: draft
updated: 2026-11-14
rq: [RQ2, RQ4]
evidence: [E-20, E-23, E-39]
---

# 持久化前：没有系统边界暂扣或凭证隔离账本，不许改变世界

> **2026-11-14 升级**：此前因概念提案 Commit Boundary（2610.37407）清源移出，本页一度仅存开源读路径过滤实证。第二波补强现已入库三路现役一手证据与源码：**① 系统边界投机暂扣 `KAIROS`**（`admitted`，`2610.18457`，`UzL-ITS/Kairos`）；**② 凭证隔离账本适配器 `Guarded Commits`**（`probation`，`2610.00037`）；**③ 两阶段 SHA-256 写收据 `altk-evolve` `PreparedWrites` + `oxigraph` ACID 存储事务对照**。原 Commit Boundary 仍标 `推测` 仅作历史术语参照。

> 变更即将落盘或写入外部系统的那一刻。前面都是「工作态推理」，这里是唯一「改变权威世界」的时刻；这里问「哪些边界与提交谓词能真实挡住未授权或受污染的外部效应」。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | **11 条判断**（F1–F4 历史概念 reference `推测`；F5–F8 读路径代码；**F9–F11 写前暂扣/凭证账本/收据源码 `已核`**；[findings](./findings.md)）+ [read-path](./read-path.md) |
| 工程口径 | 机制一（KAIROS + Guarded Commits + PreparedWrites/Oxigraph）+ 原 Commit Boundary 概念字段参照（[mechanism](./mechanism.md)） |
| 未发现 / 开放 | 4 条（[frontier](./frontier.md)） |
| 下一步 | 3 个探索（[frontier](./frontier.md)） |
| 最后扫描 | **2026-11-14** |
| 覆盖 | 写路径系统边界暂扣、凭证隔离账本与两阶段提交收据（`E-39`）+ 读路径过滤（[read-path](./read-path.md)）；不含动作前拦截（[action-gate](../action-gate/README.md)）与推理期条件 |

## 当前判断

- **系统边界「确定性直放 + 投机暂扣」可免去单步二元拦截的效用悬崖（`E-39` · KAIROS `admitted`）。** 在闭源 Agent 外围 FS/HTTP 隔离边界上，免模型来源策略直接放行 `83%` 良性/`72%` 攻击常规效应，其余受疑外写以占位回执投入 **Hold** 暂扣、交后段有界 Oracle 统一释放或中止：AgentDojo（GPT-4.1）把 ASR 从 `47.0%` 降至 **`2.7%`** 并守住 `85.1%` 良性效用（停用暂扣则腰斩到 `42.7%`）；边界自身仅增 `9.62ms` 文件/`1.15ms` 代理延迟。代价是并发暂扣 `≥2` 步效用从 `90%→62%`，且精确值追踪不防编码变形载荷。[F9](./findings.md)
- **日志不等于提交谓词，真提交闸须「凭证隔离 + 内容寻址账本」（`E-39` · Guarded Commits `probation`）。** 收回 Agent 进程的外部写凭证交由 `Credential-Confined Commit Adapter`，在提交刹那同步核验执行 DAG 路径覆盖（合成 `999/999`）、只追加账本前缀锁定、策略版本与内容寻址 `artifact_hash`（271k 公开轨迹有工件者 `100%` 哈希可重放，但原生系统凭证证明为 `0%`）；且高外溢域（`W-Tran`）随意加粗粒度旁路免审规则会把条件分歧推至 **`~42%–63%`**。[F10](./findings.md)
- **两阶段写收据与存储事务的各自边界（源码核实）。** `altk-evolve` `PreparedWrites`（`probation`）以 SHA-256 收据与锁内禁调 LLM 防常规绕过，但源码自承防不住同进程越权调 `_authorize`；`oxigraph`（`admitted`）提供 ACID `Transaction::commit()` 与 CLI `read_only` 硬封禁，但不验语义或审批——**仅与外置凭据适配器/边界代理结合时才成完整写提交闸**。[F11](./findings.md)
- **推理证据 ≠ 授权证据 / 三条件（`推测`，原 Commit Boundary `2610.37407` 概念设计参照）。** `UNVERIFIED` 可推理不可直接推动变更；同源检索不算独立确认；无实现原源已移出，不作活证据。[F1–F4](./findings.md)
- **读路径已核开源实现仍属可见性控制，不是 commit gate（`已核` 代码，E-20/E-23）。** `trustgraph` `policy_filter.py` fail-open 且只删 subject 侧；三实现（post-filter / rewrite / scan）见 [read-path](./read-path.md)。[F5–F8](./findings.md)

## 文件地图

| 想知道 | 去 |
|---|---|
| 三条件/状态机/promotion/失效 | [mechanism](./mechanism.md) |
| 接口/字段/成本/stop/客户指标/替代方案 | [mechanism](./mechanism.md) 的「工程发现 1–4」 |
| 七条判断的证据/边界 | [findings](./findings.md) |
| 10 条读路径用例、第二实现评估 | [read-path](./read-path.md) |
| 还缺什么、下一步 | [frontier](./frontier.md) |
| 原始论文 | [Commit Boundary digest](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407) |

## 边界

- **不是动作前拦截。** 它管落盘/持久化，不管工具调用是否执行。
- **不是会话级审批。** 批准只覆盖当次 mutation 的 `q_m`/scope/version；下一个 mutation 要重新派生、重新 promotion。
- **不是已验证效果。** 无实现、无 false-defer 率；引用时必须标「概念架构」。
- **不控制上游检索。** hypothesis-conditioned retrieval 不在架构内；dependency-aware lineage 是 future work。

## 关联

- 派：[01 约束](../README.md) · 本派 claims：[01-L13 / 01-L14](../claims.md)（已随 Commit Boundary 撤回，未升 E；trustgraph 见 `01-L18`）
- 相邻：[action-gate](../action-gate/README.md) · [reasoning-gate](../reasoning-gate/README.md)
- 执行链分层（求值 / 决策 / 执行 / 授权 / 审计）：[execution-forms](../../execution-forms.md#执行链求值决策执行授权审计)
- 记忆写入：[04 memory](../../re-04-state/memory/README.md) · [identity](../../re-04-state/identity/README.md)
