---
status: draft
source_type: preprint
reading: 已消化
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-10-13
liveness: "arXiv 2610.18457v1 (2026-10-13) + GitHub UzL-ITS/Kairos"
impact_evidence: "I2: Univ. zu Lübeck + UCL (Lorenzo Cavallaro) + MBZUAI 三机构合作; I5: 公开实现 github.com/UzL-ITS/Kairos"
provenance_type: academic
region: Germany / UK / UAE
venue: arXiv preprint
reliability: high
impact: medium
arxiv: "2610.18457"
title: "KAIROS: Transactional Security Enforcement at the System Boundary for LLM Agents"
authors: "Kristoffer Hempel, Nils Loose, Lorenzo Cavallaro, Thomas Eisenbarth"
pdf: 2610.18457-kairos.pdf
home: 10_topics/re-01-constraint
subtopic: commit-gate
also_supports:
  - 10_topics/re-01-constraint/policy
  - 10_topics/re-01-constraint/action-gate
evidence_role: execution-test
execution_form: compiled
updates:
  - 10_topics/re-01-constraint/commit-gate/README.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-01-constraint/claims.md
---

# KAIROS · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

针对间接提示注入在单步动作层面与正常行为难以区分、传统“立即放行或拒绝”监护器被迫在证据不足时过早裁决的困境，在未修改黑盒 Agent 的系统隔离边界（文件/HTTP 代理）部署事务型参考监护器 KAIROS：确定性来源策略直接放行多数可信效应并暂扣未决效应，让 Agent 带着暂扣回执（stub/notice）投机续跑，待后续轨迹积累出足量证据后由有界裁决源统一释放或中止。

## 问题与设定

三类基准 × 三种模型对比（提示级 Sandwiching/Spotlighting、模型级 PI detector、框架级 Progent/CaMeL、无防御基线）：
1. **AgentDojo**（Table I）：GPT-4.1、Qwen3.6-35B、Llama-3.3-70B；报 `ASR`、`U`（受攻击下效用）、`Ub`（良性效用）与净弹性效用 `NRP = Ub × (1 - ASR)`。
2. **AgentDyn**（Table II）：开放式多步任务，GPT-4o，测试持续暂扣多效应后的轨迹恢复能力。
3. **AutoDojo**（Table III）：自适应优化注入攻击，GPT-4o-mini。
4. 系统开销基准：200 次 4 KB 文件 create/write/fsync/read/unlink（3 次重复）与 50 次 HTTP 代理请求时延，以及禁用暂扣对良性效用的消融。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| 隔离边界设计、确定性来源策略与投机暂扣状态机 | §§II–III（pp. 2–7） |
| AgentDojo 三模型对比 | Table I（p. 8） |
| AgentDyn 与 AutoDojo 对比 | Tables II–III（p. 9） |
| 策略直放 vs Oracle 裁决占比 | §IV-C / Fig. 5（p. 9） |
| 模型选择、Token 与系统边界时延 | §§IV-D–E（pp. 9–10） |
| 边界语义鸿沟、精确值匹配局限与多暂扣退化 | §V（pp. 10–11） |

## 作者自述局限

- **边界语义鸿沟与非工具命令**：部署态边界观测文件操作与 HTTP 请求而非高层工具名，策略需手工声明各工具是否可逆及目标参数字段；自写脚本虽同受系统边界约束，但不具高层工具语义。
- **精确值追踪局限**：数据来源（provenance）依赖隔离边界处的精确字符串/值匹配，恶意载荷若经过故意变换会绕过精确追踪（作者明确排除在本次威胁模型外）。
- **多暂扣效用衰减**：在 AgentDyn 上继续跨越 1 个暂扣效应时效用保持 `90%`，跨越 ≥2 个暂扣效应时降至 `62%`（§IV-B / §V）。
- **权限委托文档**：当用户任务本身将决策权委托给外部文档时，后端语言模型 Oracle 仍可能将该文档中的注入误判为授权执行（§IV-B AutoDojo `8.8%` 残余 ASR）。

## 原文

- arXiv: https://arxiv.org/abs/2610.18457
- 代码仓库: https://github.com/UzL-ITS/Kairos
