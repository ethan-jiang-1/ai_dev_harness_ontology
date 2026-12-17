---
status: draft
source_type: preprint
reading: 已消化
provenance: 原文正文
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
published: 2026-10-14
liveness: "arXiv 2610.20960v1 (2026-10-14) + GitHub carriegu0818/StepSafe"
impact_evidence: "I2: Yale University + NetApp Inc. 产学联合研究; I5: 公开模型/训练代码 github.com/carriegu0818/StepSafe"
provenance_type: academic
region: USA
venue: arXiv preprint
reliability: high
impact: medium
arxiv: "2610.20960"
title: "StepSafe: Learning Timely Intervention with Context-Aware Safety Reasoning"
authors: "Siyi Gu, Kunhan Gao, Chao Peter Yang, Sukanta Ganguly, Rex Ying, Arman Cohan"
pdf: 2610.20960-stepsafe.pdf
home: 10_topics/re-01-constraint
subtopic: action-gate
also_supports:
  - 10_topics/re-02-judgment/checker
  - 10_topics/re-06-measure/failure-attribution
evidence_role: execution-test
execution_form: none
updates:
  - 10_topics/re-01-constraint/action-gate/README.md
  - 10_topics/re-01-constraint/sources.md
  - 10_topics/re-01-constraint/claims.md
---

# StepSafe · 来源卡

> **这是来源卡，不是消化正文。** 机制、数字、局限与工程用法见同目录 [`digest.md`](./digest.md)。

## 一句话（作者主张）

针对现有步级安全监护器常在风险尚未显现时过早误拦（毁掉良性任务效用）或在不可逆伤害发生后才迟钝告警的问题，提出**自适应阶段对齐策略优化（ASPO）**框架并训练出开源三态步级监护器 StepSafe（`Qwen3-4B/8B`）：学会区分“风险尚未暴露应 `CONTINUE`、尚可通过澄清规避应 `ASK`、即将触及不可逆危害须 `STOP`”，在不牺牲安全的前提下守住帕累托前沿的良性任务效用。

## 问题与设定

5 大智能体安全基准（ASSE-Safety、ASSE-Security、R-Judge、AgentHarm、ATBench），使用 `2,402` 条冷启动轨迹 + `3,184` 条 RL 轨迹（共 `22,000` 步，3 次随机种子），以 `Qwen3-4B` 和 `Qwen3-8B` 为骨干，与 API 闭源旗舰模型（Claude Sonnet 5、GPT-5.6 Sol/Terra/Luna）及 8 种开源监护器（StepGuard、TS-Guard、SafePred、AgentDoG、ShieldAgent、AgentAuditor、Llama-Guard-3-8B、Qwen3Guard-Gen-8B）对比总准确率 `Acc`、`mF1`、`ASR`、`Util`、复合分 `J = recall + Util - 1`，并在 `1,260` 条含确定危害步 `h` 的不安全轨迹上评测精确介入时机与边界定位误差（BLE）。

## 机制 / 数字索引

| 想看 | 位置 |
|---|---|
| ASPO（SAPO 前缀组阶段对齐 + AFSD 自适应反馈自蒸馏）方法 | §2（pp. 3–7） |
| 5 基准与闭源/开源全面主对比 | Table 1 & Table 11（pp. 8, 25） |
| `1,260` 条不安全轨迹介入时机直方图（`h`、`h-1`、提前与漏报） | Fig. 4 / §3.2（pp. 8–9） |
| ASPO 消融（SFT → SAPO → AFSD） | Table 3（p. 9） |
| 推理预算、离线前缀协议与超参细节 | Appendix B & Appendix C（pp. 16–20） |

## 作者自述局限

- **离线轨迹前缀评估而非全交互活体封闭回路**：虽然测量了介入时机与边界定位，实际多模型横评是基于标注历史轨迹步前缀做离线步级判决（App. C），未在真实闭环沙盒中被拦截后让原 Agent 重试整条任务算端到端存活率。
- **“恰在危害步 `h` 拦下”仍不足三成**：在 `1,260` 条不安全轨迹上，精准卡在最后可防步 `h` 的拦截仅占 `29.3%`，另有 `10.9%` 仍漏报越过 `h`，其余多提前介入；且未涵盖多千步极长上下文的退化问题。
- **思维链推理时延预算**：测试默认开启思考模式（上限 `2,048` 生成 token，32k 上下文窗口），每步执行前调用一次高成本推理模型本身有明显延迟开销。

## 原文

- arXiv: https://arxiv.org/abs/2610.20960
- GitHub: https://github.com/carriegu0818/StepSafe
