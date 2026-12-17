---
status: draft
source_type: paper
reading: 精读
provenance: 原文正文
updated: 2026-11-29
admission: admitted
gate_checked: 2026-11-29
published: 2026-06-16
liveness: EuroSys 2027 accepted (arXiv:2606.17573v1, 2026-06-16)
impact_evidence: "I1: EuroSys 2027 (The 22nd European Conference on Computer Systems, peer-reviewed top systems conference); I2: 4 independent institutions (Tsinghua University, Shanghai Jiao Tong University, Renmin University of China, AetherHeart Tech)"
provenance_type: academic
region: China (Tsinghua / SJTU / RUC / AetherHeart)
venue: EuroSys 2027
reliability: high
impact: high
arxiv: "2606.17573"
title: "Cordon: Semantic Transactions for Tool-Using LLM Agents"
authors: "Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, Jidong Zhai"
pdf: 2606.17573-cordon-semantic-transactions.pdf
home: 10_topics/re-01-constraint
subtopic: commit-gate
also_supports: [action-gate]
evidence_role: execution-test
execution_form: compiled
updates:
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-01-constraint/claims.md
  - 10_topics/re-01-constraint/commit-gate/mechanism.md
  - 10_topics/conclusions.md
  - 10_topics/evidence-anchors.md
  - 10_topics/objects.md
  - 10_topics/execution-forms.md
---

# Cordon: Semantic Transactions for Tool-Using LLM Agents · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程配方全部在同目录 [`digest.md`](./digest.md)；下游默认只读 digest。

## 一句话（作者主张）

工具调用型 LLM 智能体的根问题在于运行时把工具当成孤立 RPC 执行、缺少任务级提交与恢复边界；作者提出 **Cordon 语义事务运行时**，通过工具分发拦截、在线结果血缘图、影子状态引擎（可逆本地变更）与效应发件箱（暂存不可逆外写），在提交前对完整组合流统一校验并按事务原子晋升或毫秒级回滚。

## 问题与设定

- **系统原型**：约 14.4 KLOC 手写运行时代码（Python + gRPC/protobuf + ZODB FileStorage + Rust `nono` 沙盒绑定）+ 3.9 KLOC 评测驱动，接入商业工具智能体 `Agent-H`（骨干模型 `DeepSeek-V4-Pro`）。
- **评测套件**：① 45 个跨 6 域风险工作流（9 类防御边界 × 5 类事务风险）；② 5 条确定性失败恢复轨迹（15 次试验，对比 Git `restore`/`reset`/`reset+clean`）；③ `τ-bench` 与 `Terminal-Bench` 良性子集回归检查。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 现有 5 阶段防御投影分类与盲区 | §2.2–§2.3 & Fig. 2（pp. 3–4） |
| 语义事务十元组 `T` 与 9 条包含不变量（I1–I9） | §3.1–§3.5 & Tables 1–2（pp. 4–6） |
| 运行时架构（Shadow-State / Effect Outbox / Recovery） | §4.1–§4.6 & Fig. 4 & Table 3（pp. 6–8） |
| 45 风险流拦截矩阵、性能账本、回滚延迟与良性基准 | §6.2–§6.4 & Fig. 5 & Tables 4–6（pp. 10–11） |
| 作者自述局限 | §6.5（pp. 11–12） |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
| Fig. 2 | p. 3 | 提交边界位置 × 可观测执行投影二维图 | 否 |
| Table 2 | p. 6 | I1–I9 九条事务包含不变量 | 否 |
| Fig. 5 | p. 10 | 45 个关联风险流上的策略适配器 vs Cordon 拦截矩阵 | 否 |
| Tables 4–6 | p. 11 | 端到端性能、确定性回滚（4.17ms）与良性基准结果 | 否 |

## 作者自述局限

- 保障仅覆盖位于受管事务运行时内、且变更与效应可观测的操作；不支持的插件、动态变更的外部服务或带不可观测副作用的工具落在包含范围之外（此时仅记血缘、权限上下文与恢复元数据供审计/补偿，不假装可物理撤销）。
- 原型为单机 userspace 拷贝式影子文件系统（启动开销与工作区大小成正比，排除 `.git`/`node_modules`）与 ZODB 本地存储；高吞吐分布式部署需替换为远程协调存储。
- 不提供完整信息流非干涉（noninterference）形式证明或通用语义正确性。

## 原文

- PDF：[2606.17573-cordon-semantic-transactions.pdf](./2606.17573-cordon-semantic-transactions.pdf)
- arXiv：https://arxiv.org/abs/2606.17573
- 公开代码：论文正文未给公开仓库 URL（依赖 `github.com/always-further/nono` 沙盒后端）。
