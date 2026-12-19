---
status: draft
updated: 2026-12-19
---

# 证据摘要（evidence-summary）

> 对应 [question-list.md](./question-list.md) Q1–Q6；数字与条件均逐项核自 `00_src/` digest/卡正文，未改已有 `E/L` 方向与证据等级。

| 问题 | 结论摘要 | 关键锚点与证据等级 |
|---|---|---|
| **Q1（记忆底座体制翻转）** | 不存在跨任务体制通吃的记忆底座。`Qwen3-32B-AWQ` 上 `M5` 双层图领跑长对话 QA（LoCoMo `0.683` / `LME-S` `0.627`）但比 `M2` BM25 慢 `11–26×`；`ALFWorld-unseen`（134 题）上蒸馏策略 `M7` `32.1%` 显著胜 `M2` `21.6%`（`p=0.016`），`M5` `23.1%` 仅持平 `NoMem` `22.4%`；`BigCodeBench-Hard`（148 题）`M5` 回顶（`15.5%/20.9%`，`28.3s/45.6s`）；`M10` 长窗 `LME-S` 崩至 `0.110–0.190`；52 个既有系统仅 `21%` 报效率、`0/52` 达 `≥3B×≥3E`。 | `E-44`（`已核`），`04-L14`，[SubMem digest](../../../00_src/papers/2608.15008-harness-the-memory/digest.md) |
| **Q2（生产编码运行时解剖）** | 11 套一线生产编码运行时（~400 万行 Python/TS/Rust）中 **`0/11`** 用通用 agentic 框架、**`0/11`** 用向量嵌入检索代码（清一色 `ripgrep`/`tree-sitter`/glob/约定路径 Markdown），`SKILL.md` `9/11` > `MCP` `8/11`，`ACP` `6/11`；90 天 diff 显示策略迁入结构化配置与 `verify-on-stop`。限定：`Claude Code` 为 2026-03 流传快照，非准确率对照。 | `E-45`（`已核`），`03-L27`，[11-System digest](../../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md) |
| **Q3（物理接地与修复泛化）** | 109 个 Apache Ossie 三层企业单元中，经 22,368 项可执行校验的 gold 本体在 5 组求解器稳提 `+8.2..+13.2pp`（`CC+DS` 省时 `-17.1%`、输出 token `-21.1%`）；未经校验的自动 `self` 本体 `0/5` 显著并在 `Codex+GPT-6.1-sol` 跌 `-2.4pp`（`gold−self` `+8.1..+10.9pp`）；通用编码代理（`0.588/0.571`）胜专用工具（`0.258/0.303`）；`T1<0.50` 伤强模型、`Join<0.80` 全域退化；`T3` 修复 held-out `0/9` 显著（噪声带 `±4.4pp`）。 | `E-46`（`已核`，三锚 `probation` + `CASTON` `admitted`），`05-L14`，强化 `C-04`，[OntologyBench digest](../../../00_src/papers/2612.10226-ontologybench/digest.md) |
| **Q4（跨委托人多代理边界）** | `A2-Failures`（2,500+ 轨迹、488 场景、20 类边界故障）补齐 `00-harness/orchestration` 空白观测标尺：发现受任务措辞驱动（Codex 46 次零消息运行未提可达专家）、无人主动核验对端陈述（`V1`）、2→4 代理且强弱不对等时 `Sol/Terra` 从 `0.87→0.72`、聚合总分掩盖保密与协同故障。因模型与 harness 未分离且非本体实验，暂留 `06-L30` + `Q-02`，不单立新 `E`。 | `06-L30`（`probation`），`Q-02`，[A2-Failures digest](../../../00_src/papers/2610.19342-a2a-boundary-failures/digest.md) |
| **Q5（Apache Ossie 规范定位）** | 2026-06-22 进入 Apache Incubator，四层规范（Model + §11 `ai_context` / Relational / Wide Table / Ontology）补齐 `trunk.md`「语义层」孵化期规范锚，但仍为 `0.3.0.dev0 DRAFT`（明确警告勿在生产依赖），故仅标 `standing: informative`，不立 `E`、不撑采用或 ROI。 | [apache-ossie.card.md](../../../00_src/standards/apache-ossie/apache-ossie.card.md)，[trunk.md](../../trunk.md) |
| **Q6（交付物拓扑裁决）** | **不开立第 5 份交付物**，**`02` 保持 `R0–R12`（不加 `R13`）**。`01/02/03` 分别吸纳对应能力边界、配方门禁、机制卡与 SVG；`10` 严守 `SCOPE.md` 实证纯度，仅以 `Apache Ossie` 对照 `Google OKF` 并在 `11-sources` 加生态侧注（保持 A 类生产 8 条不变）。 | [D-10](../../../meta/records/decisions.md) |
