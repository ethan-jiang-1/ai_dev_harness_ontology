---
plan_status: completed
type: content-gap-plan
updated: 2026-11-14
scope: 00_src/ + 10_topics/ + 20_deliverables/（外部高影响补强、probation 守门、开源真执行与跨社区顶会抓取）
---

# 内容补强与高价值素材获取计划（2026-11-14）

> **一句话**：不降 [CHARTER §4](../../../../CHARTER.md#4-素材准入material-gate) 五门准入门槛，切换抓取通道（顶会录用目录 + 跨社区去 `ontology` 检索 + 开源去星数门槛 + 解除非宪章地区限制），系统性补强 `re-01-constraint` / `re-02-judgment` / `re-05-produce` 空心派、守住 4 篇 `probation` 锚点，并补齐 `re-04-state` / `re-06-measure` 与 `read-path` 开源代码样本。

## 1. 为什么立这个计划

2026-11-11 清除审计与 2026-11-12～13 治理校准后，仓库防线与信息架构已对齐，但内容底座呈现四处结构性失衡：

1. **三派空心**：`re-02-judgment` 三个子主题的主锚全退回历史；`re-01-constraint` 失 `E-04`/`E-13`/`E-16`，写路径 `commit-gate` 与 `policy` 领域源仍空；`re-05-produce` 生成四路线与 `SFE-O` 全撤，只剩 `CASTON` 与 `FIRME`。
2. **证据配比失衡**：现役 12 篇论文 + 8 个开源中，`mechanism-only` 占 13/20、`execution-test` 仅 3/20、`boundary-ruler` 为 0。
3. **4 篇 `probation` 悬空**：`GGC` / `Agents Are Systems` / `Narrow and Deep` / `CASEL` 仍只靠单一 I2 信号，2027-05-11 前未补到第二独立信号将面临退场。
4. **抓料方法错位**：早期集中扫刚挂 arXiv 预印本并死盯 `ontology` 关键词，加上 `00_src/README.md` 地区限制与 `00_src/open-source/README.md` 的 `1,000★` 临时门槛，漏掉了顶会已录用文章、相邻社区（PL/SE/Security/DB）成果以及 `sparql-llm`、`pySHACL` 等低星真执行工具。

## 2. 口径前置（已按长期正确原则校准）

- **宪章不变**：[CHARTER §4](../../../../CHARTER.md#4-素材准入material-gate) G1–G5 五门（`≥ 2026-06-01`、活跃、≥2 独立信号含 ≥1 I1–I3、来源、可核验）一毫不动；先查 [来源黑名单](../../../rules/excluded-sources.md)。
- **撤销两项非宪章范围瓶颈**：
  1. 撤销 [00_src/open-source/README.md](../../../../00_src/open-source/README.md) 的 `stars ≥ 1,000` 临时门槛，改以代码真执行 + 独立采用/生产使用/标准地位判门。
  2. 解除 [00_src/README.md](../../../../00_src/README.md) 的 `US / China / Germany / Singapore` 地区限制，面向全球顶会与高影响开源项目开放，仍受五门与时间窗硬约束。
- **不跑仓外模型实验**：因 [CHARTER §3](../../../../CHARTER.md#3-我们不做硬约束) 与 [models.md](../../../status/models.md) 限制，M1/M4 仓外 `EXP-xxx` 不在本计划范围；本计划专注把外部最高价值文献与开源代码抓到极限。

## 3. 工作包与验收标准（DoD）

### WP1 · A 轨保底：4 篇 `probation` 论文补第二独立信号

- **对象**：`GGC (2607.28082)`、`Agents Are Systems (2610.01618)`、`Narrow & Deep (2610.11768)`、`CASEL (2610.36570)`。
- **动作**：逐篇检索前向引用（citing papers）、顶会正式录用（I1）、独立代码实现/外部使用（I3/I5）、HN/社区实质讨论（I4）。
- **DoD**：每篇产出明确核查结果；补齐第二信号（含 ≥1 I1–I3）的在 `card.md`、`manifest.md`、`state.md` 转正为 `admitted`；未补齐的更新追踪节点与剩余窗口记录。

### WP2 · 清空各派 `frontier.md` 积压强线索

- **对象**：
  - `re-02-judgment`：`ToolRosetta (2610.24055)`、`Can We Trust LLM Judges (2609.12002)`、`CORE-LLM-Bench (Zenodo 2026)`
  - `re-06-measure`：`AgentDebugX (EMNLP 2026 demo)`
  - `re-03-knowledge`：`Grep is All You Need (Zenodo 2026)`、`Same Context, Different Agents (2610.20959)`
  - `re-04-state` / `re-05-produce` / `10`：`TRiM-KG`、`LightOL`、`Systematic Assessment of LLM-Based Ontology Learning`、`Auditable by Construction (2608.20661)`、`AstraZeneca (2608.12395)`
- **动作**：先查黑名单，再逐条核验 G1–G5（包括窄例外 §4.4）；**只凭一手页面/PDF/仓库核验，不用二手综述转述**。
- **DoD**：上述候选 100% 定级；过门者完整走完 `原文 → card.md → 自包含 digest.md → 10_topics/ → 20_deliverables/`；不过门者在对应 `frontier.md` 写清卡在哪一门与阴性结论。

### WP3 · 空心派跨社区顶会定向深扫（01 / 02 / 05 / 04）

- **通道 A（自带 I1 顶会目录反查）**：扫 2026-06 后公开/录用的 NeurIPS 2026 / EMNLP 2026 / ACL 2026 / VLDB 2026 / SIGMOD 2026 / ISWC 2026 / ICSE 2026 / CCS 2026 / OOPSLA 2026 论文。
- **通道 B（跨社区去 `ontology` 检索式）**：
  - **01 约束**（动作闸、写路径 `commit-gate`、领域策略）：`agent tool authorization policy Cedar OPA`、`reversible action execution LLM agent`、`runtime verification LLM agent`、`write validation knowledge graph agent`
  - **02 判定**（重立 E-02/E-03 与 P3b）：`guardrail false positive over-refusal benchmark`、`LLM-as-a-judge calibration false positive cost`、`SHACL semantic validation LLM`、`curated vs LLM schema precision`
  - **05 生产**（生成可消费性、精化、表示）：`ontology learning evaluation benchmark SHACL`、`automated ontology testing refinement`、`data contract validation LLM`
  - **04 状态**（跨运行一致性）：`agent run-to-run consistency determinism`、`temporal knowledge graph agent memory conflict`
- **DoD**：为 `01 / 02 / 05`（及 `04`）新引入 **4–6 篇过五门（`admitted` 或合宪 `probation`）的高质量一手论文**，优先补 `execution-test` 与 `boundary-ruler`；未能找到实证的方向必须在对应派 `frontier.md` 记录“已扫会场与检索式清单”的阴性结果。

### WP4 · 开源线真执行补齐（B 轨 #2）

- **对象**：
  - 优先评估与深读：`sib-swiss/sparql-llm`、`RDFLib/pySHACL`、`coasys/ad4m`、`dice-group/owlapy`、`zazuko/rdf-validate-shacl`；
  - 重点补齐 `read-path` 第二独立实现（评估 `sparql-guard` 或寻找合规替代，如 OPA/Cedar 接 RDF/KG 过滤）与 `re-04-state` / `re-06-measure` 本体真执行代码样本。
- **DoD**：新增 **3–5 个 pin commit 的开源项目**完成 `card.md` + `code-map.md` + `digest.md`（若 `04`/`06` 或 `read-path` 第二实现经深扫确无合格实现，写出完整扫描与排除记录），同步更新 [execution-forms](../../../../10_topics/execution-forms.md) 与各派判断。

### WP5 · 全链路回写与零报错收口

- **动作**：严格按 `00_src/ → topics/sources.md → 10_topics/re-NN-<派>/claims.md & 子主题 → 10_topics/conclusions.md（跨派/重立 E 时） → deliverables/01/02/03/10 → state.md & state-log.md` 顺流回写。
- **DoD**：
  - 所有新写 `digest.md` 自包含（含 §4/§5/§6.1–6.5 与 `enabler`）；
  - 新立/更新的 `L-xx`/`E-xx` 过 [干货五问](../../../rules/conventions.md#干货一条知识成不成入仓闸)；
  - `python3 meta/tools/check_repo.py` 输出 **0 errors / 0 warnings**；
  - 收口时将本计划 `plan_status` 改为 `completed` 并归档至 `meta/archive/2026-11/plans/`。

## 4. 不做什么

- 不放宽 CHARTER §4 的任何一条门禁，不把 `signal` 或厂商自述塞进 `00_src/` 或 E 锚。
- 不在仓库内写业务代码或跑模型对照实验（M1/M4 `EXP-xxx`）。
- 不为“凑数”把纯图检索（GraphRAG/LightRAG/cognee 类）或无测试的 AI 刷提交新仓充当约束执行样本。
