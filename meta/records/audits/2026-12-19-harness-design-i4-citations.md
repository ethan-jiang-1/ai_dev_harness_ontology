---
status: draft
updated: 2026-12-19
---

# 2026-12-19 · Harness Design 第二独立信号审计（I4 引用）

> 范围：只审 `2609.20804` 的 G3 第二独立信号；不改 E-42 的方向或证据等级，不推翻此前 2026-11-29 的 `admitted (probation)` 准入事实。原始卡见 [card](../../../00_src/papers/2609.20804-harness-design-coding-agents/card.md)。
> 这是 agent 的只读元数据核查，不是独立人类复现；引用计数会随时间变化，快照日 2026-12-19。

## 查询与结果

- OpenAlex work：`W7213605503`，DOI `10.48550/arXiv.2609.20804`；`cited_by_count = 25`，`filter=cites:W7213605503` 返回 `25` 条；查询日 2026-12-19。
- 引用独立性：25 篇的 25 位第一作者全不同；合并机构 40 个；与原 9 位作者/机构作者集合重叠 0 篇。无作者重叠。
- 对 CHARTER §4.1 I4 的阈值「≥10 个独立引用」已满足；与已有 I2（4 个独立机构参与）合并后过 G3。
- 边界：引用是 OpenAlex 书目证据，不等于每篇都赞成其结论，也不等于同行评审（I1）；仍无公开复现代码仓（I5），单 run / 开源权重 / 未公开代码等限制不变。

## 引用快照（25 篇）

| # | 日期 | 标题 | 第一作者 | 主要机构 |
|---:|---|---|---|---|
| 1 | 2026-10-06 | HarnessSecurity-Bench: Do Security Mechanisms Really Protect Coding Agent Harnesses? | Zhengyang Zhu | East China Normal University; Hong Kong Baptist University |
| 2 | 2026-10-06 | ServeLearnBench: How Well Can Agents Self-Improve from Serving Experience? | Haizhong Zheng | Amazon (United States); Carnegie Mellon University |
| 3 | 2026-10-03 | What Does a Harness Buy? Tokens, Mostly | Yangze Liu | Shandong University |
| 4 | 2026-09-27 | Identical Runs, Different Results: Benchmarking AI Coding Agents on Open-Weight Models | Eduardo Ariño de la Rubia | Central European University |
| 5 | 2026-10-15 | SCARCE: Emergent Institutions in Long-Horizon Multi-Agent Coding Systems | Abhinav Kumar | ELLIS Institute Tübingen; Max Planck Institute for Intelligent Systems |
| 6 | 2026-10-12 | Scaling Inference-Time Compute with Teams of Coding Agents | Keenan Samway | Cohere (Canada) |
| 7 | 2026-12-03 | Waiting for Gödel: Do Self-Improving Agents Improve at Improving? | Anja Surina | École Polytechnique Fédérale de Lausanne |
| 8 | 2026-10-05 | MedicalHarness: A Controlled Evaluation of LLMs and Agent Harnesses on Medical Tasks | Ziqing Wang | Northwestern University |
| 9 | 2026-10-09 | Cortex: Measurement-Gated Evolution and Pruning of Coding-Agent Skills and Rules | Samuele Giampieri | — |
| 10 | 2026-10-27 | Hidden in Plain Sight: an Empirical Study about The Instruction Stacks of Coding Agents | Felipe P. Paixão | Universidade Federal da Bahia; University of California, Irvine |
| 11 | 2026-12-03 | HarnessTax: How Much Does the Harness Matter for Coding Agents? | Melissa Pan | University of California, Berkeley |
| 12 | 2026-10-19 | When the harness decides success: state that cannot be re-observed | Raimondas Lencevicius | Microsoft (United States) |
| 13 | 2026-10-21 | Agent Behavior Maps: Locating Agents by What They Would Do, Without Running Them | Shota Fujikawa | NEC (Japan); The University of Tokyo |
| 14 | 2026-10-25 | Beyond Benchmarks: Can Small Open-Weight Models Get Real Coding Work Done? | Vaibhav Jain | — |
| 15 | 2026-10-23 | FlexA-Mem: Budget-Adaptive Agentic Memory for LLM Agents | Wujiang Xu | Northwestern University; Princeton University |
| 16 | 2026-10-25 | Honesty Testing of LLMs and AI Agents: A Vision for Software Engineering | Ying Xiao | King's College London; Nanyang Technological University |
| 17 | 2026-10-26 | Before the First Edit? Measuring When Coding-Agent Guidance Actually Arrives | Thupakula Sai Varun | — |
| 18 | 2026-10-26 | Context Is a Pipeline, Not a Window: Information Attrition in LLM Agent Harnesses | Yuvraj Sehgal | Brock University; University of Ottawa |
| 19 | 2026-11-15 | Anatomy of an Agent Harness: Decisions, Invariants and Corner Cases | Resham Joshi | — |
| 20 | 2026-11-28 | What Compact MoE Models Reveal About Coding Harnesses | Paweł Zarzycki | — |
| 21 | 2026-12-02 | Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode | Max Reischl | — |
| 22 | 2026-12-01 | Harness or Fine-Tuning? Execution-Verified Agents for Qiskit-to-CUDA-Q Porting | Ana Paula Appel | — |
| 23 | 2026-12-06 | Coding2Anything: Code as an Interface for Generation | Ke Wang | Chinese Academy of Sciences; Fudan University |
| 24 | 2026-12-11 | CHARMED: Coordinating Harnesses and Agentic Retrieval for Medication Recommendation | Kyungkeon Chung | — |
| 25 | 2026-12-14 | From Tasks to Projects: Long-Horizon Software Engineering Agents | Yanlin Li | Australian National University; Chinese University of Hong Kong |

## 处置

- `2609.20804`：`admission` 从 `admitted (probation)` 改为 `admitted`；`gate_checked` 记 2026-12-19；保留 `first_admitted: 2026-11-29` 作为准入历史。
- 同步更新卡与 digest、`papers/manifest.md`、`00_src/manifest.md`、`10_topics` 的 E-42/anchors/claims/sources/objects/execution-forms、四份交付物中的 `probation` 限定、`state` / `current` / `open-items`、`state-log`。
- 结论不变：E-42 仍是 `已核`，其非本体、单 run、无沙箱、45 分钟剔除等限制仍须保留；唯一变化是这一来源不再因缺第二信号而处于 probation。
