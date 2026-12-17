---
status: draft
source_type: engineering
reading: 精读
provenance: 原文正文
updated: 2026-11-28
admission: admitted
gate: practitioner-evidence
gate_checked: 2026-11-28
published: 2026-11-06
liveness: Anthropic Engineering (2026-11-06) + active Hacker News & Reddit discussions (2026-11)
impact_evidence: "I2: Anthropic Engineering (Claude Code / Managed Agents team) + Lance Martin (KOL); I3: production Claude Code auto-memory architecture (200-line/25KB hard cap) + Stainless ~350k-file internal corpus; I4: widespread independent HN & Reddit technical discussions; CHARTER §4.4(4) practitioner-evidence"
provenance_type: company
source: https://www.anthropic.com/research/components-of-agent-memory
author: Lance Martin (Anthropic Engineering)
home: 10_topics/re-04-state
subtopic: memory
also_supports: [re-03-knowledge/compilation, re-03-knowledge/projection]
updates:
  - 10_topics/re-04-state/claims.md
  - 10_topics/re-04-state/memory/mechanism.md
  - 10_topics/conclusions.md
---

# The Components of Agent Memory（Anthropic Engineering / Lance Martin）· 材料卡

> **一线 AI Coding Agent 工程团体 + 高信誉 KOL 一手实证卡（[CHARTER §4.4(4)](../../../CHARTER.md#44-四个窄例外)）**。原文完整快照见同目录 [anthropic-components-of-agent-memory-2026.md](./anthropic-components-of-agent-memory-2026.md)。按 `source-types.md` 守住工程报告天花板：`已核` 仅限「Anthropic 团队在文中实验与 Claude Code 生产架构中报告了下列数字与机制」，跨模型家族一般化外推标 `推测`。

## 0. 三句话

1. **它问什么**：面向跨会话、长周期运行的 coding / 通用 Agent，外置文本记忆系统（区别于权重微调、单会话上下文学习与会话压缩）究竟该由哪些组件构成，为什么原始笔记常常越写越脏、反而把任务带崩？
2. **它怎么做**：Anthropic 工程团队在 **CL-Bench 1.0 数据库任务**、**Pokémon Red 10,000 步长程运行**、**Stainless 真实内部代码与文档库（~350,000 文件 / ~420M tokens）** 及 **Harvey LAB 法律与并购文档基准**上，系统对照了「无记忆 / 原始笔记 / 固定写规则 / 离线整合（Dreaming）/ Wiki vs 检索」与 Claude Code 生产级 `MEMORY.md` 分层架构。
3. **它发现什么**：① **无约束写入会引发囤积崩塌**（`Sonnet 3.7` 写 413 文件/225 目录仅得 1 徽章 vs `Fable 5` 9 文件/2 目录得 4 徽章），但对强模型硬编码窄规则（「只记失败」）反损收益；② **单条错误笔记会永久毒害后续会话**，需要以原始轨迹为真值的离线整合（Dreaming）纠错，且每轮预加载的顶层索引必须设硬上限（Claude Code 为 **前 200 行或 25 KB**）；③ **Wiki 只有叠加检索、且用于跨文档综合时才稳定正收益**（Stainless 上纯 Wiki 48% < 纯检索 53% < Wiki+检索 61% 且每问省 ~20k tokens；并购多文档综合 87% vs 73%，单文档检索无增益，甚至出现“Wiki 比原文件更大”的反模式）；④ **多 Agent 共写同一共享页会相互覆写丢事实**（`41/57=72%` → 改为单 Agent 独页 + 逐字引用后达 `57/57=100%`）。

## 1. 一手核心数据与反例（已核原文 2026-11-06）

| 实验 / 场景 | 关键对比数字与现象 | 工程含义 |
|---|---|---|
| **Pokémon Red ~10,000 步写记忆对照** | `Sonnet 3.7` 写出 **413 个文件 / 225 个目录**（把屏幕实时可见的金钱/坐标全存档，第 10,000 步连续 **17 步只建 6 删 9 文件、0 游戏动作**）仅得 **1 徽章**；`Fable 5` 仅写 **9 个文件 / 2 个目录 + `global.md`**（只记策略、计划与试错验证过的规则）得 **4 徽章** | 记忆必须存「环境不直接暴露的策略与已验规则」，绝不能当流水账仓库；囤积噪声会吞掉行动预算 |
| **CL-Bench 1.0 数据库任务 · 模型与引导消融** | `Sonnet 4.6` 仅散落未验证猜想、主动读记忆 `<50%`（显式提示先读记忆+验猜想使分数**近乎翻倍**）；`Sonnet 5` 不加提示即 `9/10` 主动读记忆；`Opus 5 / 5.5 / Sonnet 5.5` 闭合「规则 + 验证依据 + 避坑警告」闭环；但加固定硬规则 **「只记失败」令 `Opus 4.7 / Opus 5` 丢掉大部分记忆增益** | 引导策略须按模型能力分层：弱模型需显式读写流程引导；强模型只需告之「记忆的目标」，过度微观限制写入规则反而掉点 |
| **Pokémon Red Mt. Moon 记忆污染与 Dreaming 纠错** | 一条写错位置的笔记（误记 PokéCenter 在东侧并标 `Mt Moon DONE`）导致模型连续 **3 次掉下单向悬崖**、放弃折返，**全程失败**；离线 Dreaming 对照原始 session transcript 核查并改写该笔记后，一次穿过洞穴抵达终点 | **原始会话轨迹是记忆纠错的唯一客观真值**；没有离线对照核验，单条错误记忆会在跨会话间无限放大 |
| **Stainless 内部真实语料（~350,000 文件 / ~420M tokens，25 问）** | `Opus 5` 经 2→128 轮 Dreaming 增量构建 Wiki：纯 Wiki 从 **`13% → 48%`**（仍低于纯检索 `53%`）；**Wiki + 检索从 `54% → 61%`**（vs 纯检索 `53%`），且**每问省约 `20,000` tokens** | 结构化 Wiki/知识地图**不是检索的替代品，而是检索的导航倍增器**（与本仓 `E-01`/`E-08` 强互证） |
| **Harvey LAB / 并购文档基准（任务形态边界）** | **24 问跨文档并购综合**（半数以上跨多文件+判断/计算）：Wiki **`87%`** vs 纯检索 **`73%`**（`+14pp`）；**单文档可检 LAB 任务**：**无明显增益**；另一 LAB 任务出现**博尔赫斯地图反模式**——Wiki 体积**膨胀到大于原始文档本身** | Wiki 的回报严格依赖「跨文档综合密度」；单文档检索任务建 Wiki 无收益且可能出现“摘要比原文还长”的负抽象 |
| **LAB 收购合同 · 多 Agent 并发写冲突** | 多 Agent 并发写入同一张共享合同条款表：仅保留 **`41/57` 条事实（`72%`）**（彼此覆写 + 粗劣摘要丢条款）；改为**每个合同独占一页、单 Agent 负责并逐字引用（word for word）**：跃升至 **`57/57`（`100%`）** | 直接呼应 `E-08`（逐字 span 禁改写）与 `re-04-state` 并发写隔离：**禁止多 Agent 无锁共享写同一汇总页** |
| **Claude Code 生产级 `MEMORY.md` 架构** | 每轮会话预加载的顶层 `MEMORY.md` 强制硬上限为 **前 200 行或 `25 KB`**，仅作指针索引，细节全部下沉至按需检索的子文件 | 生产铁律：常驻注入层必须极小，因为长指令降低遵循度，且错笔记会注入每一次会话 |

## 2. 边界与局限

- **全为 Anthropic 自家 Claude 系列评测**：虽然披露了大量负面反例（`Sonnet 3.7` 囤积崩塌、`Opus` 遇「只记失败」掉点、纯 Wiki 输给纯检索、Wiki 膨胀超原文、多 Agent 覆写丢 28% 事实），但属于单一模型厂商的工程实证，跨家族定量外推须标 `推测`。
- **Dreaming 算力账本未报美元明细**：文中明确承认离线整合（Dreaming）需要额外算力，连续全量扫描不现实，需按访问频率/变化率调频，但未披露 128 轮 Stainless Dreaming 的具体美元成本与回本查询数。
- **不涉及形式本体/策略授权**：文中 Wiki 与 `MEMORY.md` 属于 Markdown + 链接的轻量知识表示（近似 `E-32` OKF 形态），不承担 OWL/SHACL 确定性约束或访问控制。

## 3. 与仓库判断的关系

- 写入 `10_topics/re-04-state/claims.md` 与 `10_topics/re-03-knowledge/claims.md`，升入 **`E-43`** 并与 `E-01`/`E-08`/`E-17`/`E-32`/`E-36` 交叉互证：
  - 为 `re-04-state/memory` 补齐了一线生产级「常驻索引硬上限（200 行/25KB）+ 轨迹真值离线整合 + 单写者逐字归档」三条实证支柱；
  - 从正面工程案例补强了 `C-04` 与 `E-32`（OKF/Wiki）：Wiki 必须配检索、按跨文档综合需求启用、严防体积超过原文。

## 4. 原文与社区讨论

- 原文：https://www.anthropic.com/research/components-of-agent-memory（2026-11-06，本地完整快照见同目录 `.md`）
- 独立社区讨论：Hacker News、Reddit (`r/agi`, `r/AI_Agents`) 围绕「文件化记忆 vs 权重更新」「错笔记毒化与 200 行上限」展开高热度技术辩论（检索核验 2026-11-28）。
