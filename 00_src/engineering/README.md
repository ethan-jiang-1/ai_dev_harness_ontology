---
updated: 2026-12-17
---

# 00_src/engineering：一线 AI Coding Agent / Harness 工程实证与高信誉 KOL

> **定位（CHARTER §4.4(4) `practitioner-evidence`）**：在 AI coding agent 与 harness 工程领域，最高信噪比的受控实验、架构反例与失败披露，大量首发于一线工程团队博客与实战技术 KOL，而非学术预印本。本 lane 专收**带可核量化实证或源码/复现框架的一线工程实证**，严拒营销软文、无锚观点帖与二手盘点。

## 只盯三类高信噪比实战信源

1. **深度实战 AI Coding Agent / Harness 工程团队**：亲自搭建并大规模运行 coding agent、记忆引擎、上下文/评测基础设施的一线团队（如 Anthropic Engineering、Stripe Engineering、OpenAI Engineering、Cursor、Sourcegraph 等）发布的**受控实测、评测方法论或真实失败复盘**（大厂只收可核实证与失败披露线，**一律拒收产品发布公告/功能宣发线**）。
2. **高信誉软件与架构实战 KOL**：持续输出带可复现实验仓、完整运行指标与反例对照的资深架构师/研究者（如 MartinFowler.com 团队及其受控实验作者、Simon Willison、Hamel Husain 等——判据是**实验可核验与反例披露深度**，不是粉丝量）。
3. **开源基准/工程复现体**：附带公开可运行评测仓或数据集的工程实验报告（如 `github.com/stripe/forge`）。

## 四条「即刻拒入」反噪声红牌（命中直接拦在门外）

1. **产品发布/卖货软文不进**：无对照实验或无失败披露的新品公告、SEO 盘点、咨询机构趋势报告，一律不入库（例如纯功能介绍页 `Cursor Agent SDK`、`LangSmith ROI` 产品公告均已拒入）。
2. **无数据观点帖不进**：只有定性感想、缺样本量/成本/通过率/运行条件或完整快照的社媒热帖、播客摘要、二手转述，只作线索追原文，追不到一手实测直接丢弃。
3. **过窗旧文不进**：严格守 CHARTER §4.1 **G1 ≥ 2026-06-01**，不因作者名气破例（例如 Anthropic 2025-10 至 2026-04 的多篇早期工程文均按 G1 拒入）。
4. **撼动不了判断不进**：不能改变或精确化 `THESIS.md` / `10_topics/conclusions.md` 任何一条判断的泛泛讨论，再热门也不入。

## 证据天花板

- **可以**：在同时满足「完整原文快照 + 量化对照/失败披露 + 一线实战身份」时入 `admitted`（`provenance_type: practitioner-team`），支撑 `L-xx` / `E-xx`（须完整保留原文限定条件，如单绿地试点、未测运行时执行、小样本题量等）。
- **不可以**：把工程博客里的单任务实验外推成跨行业普适常数；把厂商自测自家插件当成无偏第三方审计。

## 已入档（3 篇 · 2026-12-17 G3 重裁为 `admitted (probation)`）

> **重裁说明（2026-12-17）**：三张卡均未达到 G3「≥2 个独立信号且至少 1 个 I1–I3」——原 I2 属同一机构/发布平台，不能重复计；有一张 I4 但未附线程/计数。按 Q3 诚实降为 `admitted (probation)`，到期 2027-05-28；补到第二独立信号后转正，否则退为 `signal`。

| 来源 | 日期 | 作者 / 团队 | 核心实证与落点 | 卡 |
|---|---|---|---|---|
| Are Harnesses Worth the Cost? | 2026-10-13 | MartinFowler.com / Naresh Jain | 10 Docker runs/arm × 178 验收项：前沿 `GPT-6 Sol` 叠护栏涨 `10.5×` token / `6.6×` 费零增益 vs 低价 `GPT-6 Luna` `3/10→10/10` 反省 `33%`；支撑 `E-42` | [card](./martinfowler-are-harnesses-worth-the-cost-2026/martinfowler-are-harnesses-worth-the-cost-2026.card.md) |
| Components of Agent Memory | 2026-11-06 | Anthropic Engineering / Lance Martin | Pokémon Red 413 vs 9 文件、Claude Code `MEMORY.md` 200 行/25KB 硬限、Dreaming 核对原始 transcript 验毒、Stainless Wiki+Search `61%`、多写者分片 `57/57`；支撑 `E-43` | [card](./anthropic-components-of-agent-memory-2026/anthropic-components-of-agent-memory-2026.card.md) |
| Stripe Evals: Measuring real-world coding agent performance | 2026-11-19 | Stripe Engineering (`stripe/forge`) | 69 真实支付场景 × 14 模型×Harness × 2 runs（3,864 次运行）：均值 `78.1%` vs 严格全过率 **`29.4%`**；MCP 插件全线 `+2.7–7.9%`、过时参数 `7%→1.3%`、网搜 `-96%`，但跨模型调用量剧烈分化（`+53%/+80%` vs `-26%`）；强化 `E-42` | [card](./stripe-integration-evals-2026/stripe-integration-evals-2026.card.md) |
