---
status: draft
source_type: engineering
standing: informative
reading: 精读
provenance: 原文正文
updated: 2026-11-28
source: https://stripe.dev/blog/stripe-integration-evals-methodology
author: Kiran Prasad, Yiing Chau Mak, Manish Kurse (Stripe Engineering)
published: 2026-11-19
admission: admitted
gate_checked: 2026-11-28
impact_evidence: "I2/I3/I5 (CHARTER §4.4.4 practitioner-evidence): Stripe 支付工程团队公开实测（69 真实集成场景 × 14 模型×harness 组合 × 2 runs × 2 臂 = 3,864 次运行），配套开源评测框架 github.com/stripe/forge（2026-11-19），披露均值与严格全过率断层（78.1%→29.4%）、过时参数下降（7%→1.3%）与跨模型工具调用分化（+53% vs -26%）"
liveness: "published 2026-11-19 + public GitHub stripe/forge"
provenance_type: practitioner-team
updates:
  - 10_topics/re-06-measure/claims.md
  - 10_topics/conclusions.md
  - 10_topics/evidence-anchors.md
  - 10_topics/objects.md
---

# Stripe Engineering：Stripe Evals（69 个真实支付集成场景 × 14 组模型/Harness 实测）

> **原文完整快照**：同目录 [`stripe-integration-evals-2026.md`](./stripe-integration-evals-2026.md)（直接下载自 Stripe 官方 `stripe-integration-evals-methodology.md`）。本卡依据 CHARTER §4.4(4)（`practitioner-evidence`）入档，全部数字逐行核自原文 Table 1–3 与 §Methodology。

## 1. 它测了什么（实验设计）

- **任务规模**：**69 个公开真实集成场景**（24 个一次性支付 Payments + 26 个订阅 Subscriptions + 19 个多边市场 Connect），覆盖托管结账、按量计费、按席位订阅、市场分账、Webhook 异步事件与退款/争议边界。
- **矩阵与运行量**：**14 组模型 × 编码 Harness 组合**（Claude Code 5 款 + Codex 3 款 + OpenCode 6 款），每组跑 **2 轮 × 2 臂（无插件 vs 挂 Stripe MCP Agent Plugin + Skills）= 276 次/代理、总计 3,864 次隔离工作区运行**。
- **多轮隐含需求交互**：使用独立的 roleplaying 代理模拟人类开发者（持有 2–4 个、最多 6 个冻结私有需求，每轮只抛一个未满足需求），不向编码代理或裁判暴露私有清单。
- **分条裁判与口径**：用 RFC 2119 将验收标准分为 `MUST`（必选）与 `SHOULD`（建议），逐条独立裁判（基于可见轨迹 + 最终工作区快照，不含私有 thinking），使用 `GPT-6.1 Sol` 担任 roleplayer 与裁判（并用 `Opus` 抽样探针核验偏置：两者排序联动，Opus 整体更宽容）。

## 2. 核心实测数字（Table 1–3，一手核对）

### 2.1 均值分与严格全过率断层（“差最后一公里”现象）

| 指标 | 全 14 代理均值 | 典型模型×Harness 表现（无插件 → 挂 Stripe 插件） |
|---|---|---|
| **平均标准满足率**（MUST+SHOULD） | **`78.1%`** | `GPT-6.1 Sol (Codex)` `85.6%→89.6%`（`+4.0%`）；`GPT-6 Astra (Codex)` `85.5%→90.0%`（`+4.5%`）；`GPT-6 Luna (Codex)` `72.0%→79.1%`（`+7.1%`）；`Fable 5.2 (Claude Code)` `81.1%→85.2%`（`+4.1%`）；`Opus 5.5 (Claude Code)` `83.5%→86.2%`（`+2.7%`）；`Gemini 3.8 Flash (OpenCode)` `64.8%→72.7%`（`+7.9%`） |
| **严格全过率**（全部 `MUST` 均通过） | **`29.4%`**（暴跌 **-48.7pp**） | `GPT-6.1 Sol` `39.0%→50.7%`；`GPT-6 Astra` `41.9%→52.9%`；`Fable 5.2` `28.4%→43.2%`；`Opus 5.5` `35.3%→36.0%`；`GPT-6 Luna` `17.3%→29.1%`；`Gemini 3.8 Flash` `11.2%→21.6%` |
| **典型“差一点对”故障** | — | 在 `payments-radar-review-fulfillment` 中，`Opus 5.5` 仅校验 `PaymentIntent.status === 'succeeded'` 而未校验订单履约资格，导致退款或争议后仍会发货 |

### 2.2 权威 MCP + Skills 插件的供给效应与跨模型分化（Table 1 & Table 2）

| 观测维度 | 实测结果 | 工程含义 |
|---|---|---|
| **全线提分与压低过时 API 幻觉** | **14/14 全部提分（`+2.7%` 到 `+7.9%`）**；过时 API 参数引用率从 **`7%` 降至 `1.3%`**（如 `GPT-6.1 Sol` 不再误用 2026-09-30 已移除的 `payment_method_types: ['card']`，改写 `automatic_payment_methods: { enabled: true }`） | 编码代理强烈偏向预训练语料中的旧 API；把最新权威领域规范经 MCP 工具与 Skill 供给，显著压低版本漂移与幻觉 |
| **网络搜索与抓取骤降** | 全代理汇总：Web 搜索 **`1.26 → 0.05`（`-96%`）**；页面抓取 **`4.84 → 1.78`（`-63%`）**；编写测试行数减少约 **`40%`**（运行测试比例 `53% → 42%`） | 权威结构化工具供给直接取代低效盲搜，减少试错验证循环 |
| **同一插件下的剧烈模型行为分化** | 工具总调用次数：`Fable 5.1` **`+53%`**（`35.8→54.8`）、`Gemini 4 Argon` **`+80%`**（`18.7→33.7`，且费用 `\$1.64→\$3.86`、页面抓取 `12×`）；而 `Gemini 3.8 Flash` **`-26%`**（`47.1→34.6`），`Fable 5.2` 费用反降（`\$5.76→\$5.35`） | 与 `E-12`（N&D/2606.03145）和 `E-36`（Same Context）高度互证：**不存在跨模型普适的供给开销曲线**，同一插件在不同模型上既可能省钱也可能翻倍涨价 |
| **任务域分化（Table 3）** | 多边市场 **Connect** 场景获益普遍最大（如 `Fable 5.1` `85%→97%`、`GLM 5.3` `77%→89%`、`Kimi K3` `80%→91%`），远超标准一次性支付 | 领域决策越复杂、非标约束越多，权威领域工具/技能的边际回报越高 |

## 3. 这些数字不能说明什么（原文明确自限 + 审计补注）

1. **未做运行时端到端执行验证（原文明确自限）**：评测基于轨迹与静态工作区代码由 LLM 按标准逐条裁判，**「形态规范但实际跑不通」的集成仍可能拿满分**；只验证规格合规，不等同真实沙盒运行通过。
2. **45 分钟超时作错误剔除分母**：超时样本未计入平均分，可能略微高估慢速模型得分。
3. **单一 API 生态与厂商利益相关**：Stripe 评测自家 MCP 插件在自家 API 集成上的表现（虽公开开源 `stripe/forge` 与 69 个公开场景且对 14 组模型均披露了低严格通过率与费用上涨，但不可无条件外推至非 API 集成的通用本体/知识图谱任务）。
4. **单主裁判**：主表采用 `GPT-6.1 Sol` 兼任 roleplayer 与 judge，虽以 `Opus` 探针验证排序一致（且暴露 Opus 更宽容），但非全量人工审计。

## 4. 与仓库判断的关系

- **强化 `E-42`（`06-L28`）**：与 MartinFowler（模型分层 ROI 翻转）、`2606.15828`（`AGENTS.md` 配置异味）、`2606.07297`（`SWE-Explore` 行级召回断层）共同构成编码智能体 harness 与权威供给的四元一手实证底座：
  - 证实「单看平均标准分（`78.1%`）严重掩盖生产级严格全过率（`29.4%`）」，与 `E-37`（`GraphRail` EM 正确集藏 19.6–55.1% 过程错）跨领域同构互证；
  - 证实权威版本化工具供给（MCP + Skills）能把过时 API 引用从 `7%` 压至 `1.3%`、网搜降 `-96%`，同时再度证明**同一外部供给在不同模型上的费用/调用方向完全相反**（`Gemini 4 Argon` 费用 `\$1.64→\$3.86`，`Fable 5.2` 反降 `\$5.76→\$5.35`）。
- **呼应 `E-38`**：Stripe 的交叉裁判探针独立复现了不同前沿模型裁判在宽严度上的系统差异（`Opus` 一致性更宽容）。

## 5. 原文与开源框架

- 原文：https://stripe.dev/blog/stripe-integration-evals-methodology （`2026-11-19`）
- 开源评测框架与公开用例：https://github.com/stripe/forge
