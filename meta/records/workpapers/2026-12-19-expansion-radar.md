---
status: draft
updated: 2026-12-19
type: expansion-radar
---

# 2026-12-19 视野扩展雷达底稿：近期 Survey、开源生态与前沿工程实践扫描

> **性质说明**：本文件是 `meta/records/workpapers/` 下的**无状态调研底稿**（非 `meta/plans/`、不构成 `E`、不新增规则、不进对外交付路径）。目的：按用户指示同时执行「途径 1（近期 survey 与前沿论文）+ 途径 2（开源社区与前沿企业最佳实践）」，严格以 **2026-06-01 至今**为时间窗、核对一手原文/源码/API，识别本仓漏掉的小分支并完成「相关留下 / 无关放弃 / 单信号留线索」三分流。

## 1. 本轮漏斗总览

- **途径 1（arXiv API 直查 + PDF 全文核验）**：拉取并核对 30+ 篇 2026 H2 候选元数据，下载精读核心 **18 篇 PDF**（含 5 篇综述/SoK/源码解剖 + 13 篇实证论文），另用 OpenAlex 核验独立引用数。
- **途径 2（开源规范 / 运行时 / 一线工程博客）**：实核 `apache/ossie`（含 Apache Incubator 状态页 + 四层规范全文）、`dbt-labs/metricflow`（实读 `LICENSE` 纠正二手摘要错报）、`cube-js/cube`、`shopify.engineering`（2026-07-29 全文 HTML）、`openai.com/index/harness-engineering`（核出 2026-02-11 过窗）、`anthropic.com/engineering`、以及 MCP `2026-07-28` 规范更新线索。
- **三分流结果**：
  - **正式入库 `00_src/`（5 份，全部过 G1–G5 与 Q1–Q4）**：`apache-ossie`（`standards/`）、`2608.15008`（`admitted`）、`2609.00006`（`admitted`）、`2612.10226`（`probation`）、`2610.19342`（`probation`）。
  - **高相关但暂留 `frontier.md` 的 `signal` / 待补证队列（15 项）**：见 §3，严守 `CHARTER §4.2` 与 `D-09` 不越权扩例外。
  - **主动放弃 / 过窗 / 黑名单命中**：见 §4。
  - **维护预警（2 项）**：见 §5（`2610.08082` POLAR 获 AACL-IJCNLP 2026 Findings 录用，建议 owner 复审解封；`2611.03743v2` EvoMemState 于 2026-12-02 更新）。

## 2. 本轮识别出的 6 个「仓内漏掉/偏薄」新分支与盲区

对照仓内现有 `00-harness` 七部件、`RE-01..06` 及 23 个子主题，本轮一手文献与生态扫出以下 **6 个值得重点追踪的新子方向**：

1. **自演化 / 递归 Harness（Self-Evolving / Recursive Harnessing）**：`RE-05` 原本只管「本体/规则精化」，整块漏掉了「智能体反过来改写自己的 prompt/memory/workflow/harness 代码并跨任务持久化」。代表：`2610.14224 Harness^2`（40 cites）、`2610.18813 Self-Evolving Agent Harness`（10 cites）、`2611.37168 RSI Roadmap`（综述）、`2607.14159 MemoHarness`、`2611.15754 MULTILOOP`（NeurIPS '26 Workshop）。**关键研究问题**：无 ground-truth 时靠什么防止递归改写漂移与权限逃逸？
2. **外层循环工程（Loop Engineering）与确定性退出门**：`2609.00006` 明确区分内层 harness（动作-观测循环）与外层 loop（触发/验证/重跑/`verify-on-stop` 否决退出）；与本仓 `E-42` 的「旗舰内循环轻、终局独立验收硬」直接接轨，但 `00-harness/` 尚未显式拆出这一层。
3. **MCP 工具定义漂移与多协议委托链（Stale Authority & Protocol Chains）**：`2612.25397`（Meta）指出「按工具名缓存授权 → 服务器改 schema 越权」（`>25%` 变更出现越权 witness）；`2609.23498`（RAC）提出跨步授权漂移；`2612.28569`（CapProof）提出权威洗钱与可消耗能力凭证；`2612.06948`（SoK §11.1）指出 `Poppy → A2A → MCP` 多协议链打破端到端权限与语义血缘。
4. **跨边界多代理协作（`orchestration` 空白填充）**：`00-harness/README.md` 此前明确记录「分工是唯一没有对应流派的部件」。`2610.19342`（已入 `probation`）给出 20 类跨委托人私有状态原生失败模式，说明多代理不仅缺编排，更缺**逐方评分、在途回执与证据血缘协议**。
5. **表示漂移下的「校验器自满」与上下文管线机械损耗**：
   - `2612.23811`（*Certified Wrong*）揭示两种新行为失效：**verifier complacency**（形式校验器对旧规则返 `PASS` 后代理停止核查上游通知）与 **alarm rubber-stamping**（被动过期告警被代理直接重签而未修复）；
   - `2610.36114`（*Context Is a Pipeline*）实测在窗口仅用 `5.75%` 时，字符串硬截断毁掉 `34.2%` 工具返回；
   - `2612.29384`（*Self-Induced Livelock*）实测摘要压缩诱发确定性读文件活锁（Hermes 单次烧 `132M` input tokens）。
6. **企业语义层互操作规范 × 物理接地验证（Apache Ossie & MetricFlow/Cube MCP）**：`apache/ossie`（已入 `standards/`，`informative`）填补 `trunk.md` 「语义层无规范锚」空白；`OntologyBench`（已入 `probation`）与它直接咬合，证实 **LLM 自动建出的 Ossie 在物理 `S/M` 层出错会引发负迁移**；开源侧 `dbt MetricFlow`（Apache 2.0）与 `Cube Core` 通过 MCP 暴露确定性指标，是比裸 Text-to-SQL 更稳的对照面。

## 3. 已核实的高相关队列（分两档：已入库 5 份 vs 待补证/雷达 15 项）

### 3.1 本轮正式入库 `00_src/`（5 份）

| 来源 | Lane / 准入 | 关键依据（G3 / I1–I5） | 落点 |
|---|---|---|---|
| [apache-ossie](../../../00_src/standards/apache-ossie/apache-ossie.card.md) | `standards/` · `admitted`（`informative`） | `I1` ASF Incubator 2026-06-22 + `I2` Snowflake/dbt/Salesforce 等 + `I5` Apache-2.0 仓（HEAD `b9777239`） | `trunk.md`、`05`、`03` |
| [2608.15008](../../../00_src/papers/2608.15008-harness-the-memory/digest.md) | `papers/` · `admitted` | `I1` NeurIPS 2026 E&D + `I2` 5 校 + `I5` `Jasonya/SubMem` + 9 cites | `04/memory`、`06/metrics` |
| [2609.00006](../../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md) | `papers/` · `admitted` | `I2` 2 机构 + `I4` OpenAlex 37 cites（注：Claude Code 为 2026-03 流传快照） | `03/querying`、`01`、`04`、`06` |
| [2612.10226](../../../00_src/papers/2612.10226-ontologybench/digest.md) | `papers/` · `admitted (probation)` | `I2` HKUST+HKBU + `I5` GitHub+HF + 2 cites（到期 2027-06-19） | `05/generation`、`05/refinement`、`03` |
| [2610.19342](../../../00_src/papers/2610.19342-a2a-boundary-failures/digest.md) | `papers/` · `admitted (probation)` | `I2` 5 机构 + `I5` HF `a2a-salesforce/a2-failures` + 3 cites（到期 2027-06-19） | `06/failure-attribution`、`00-harness/orchestration` |

### 3.2 高相关但暂留 `frontier.md` 的候选与雷达（不混入 `00_src/`）

> **纯综述（T3 雷达，不作 E 证据）**：
> - `2606.20683` *From QA to Task Completion: A Survey on Agent System and Harness Design*（2026-06-14，17 作者，29pp，OpenAlex **43 cites**）— 全景坐标系，核实 `Meng et al. 2026.04` / `Li et al. ETCLOVG 2026.04` / `Ning et al. 2026.05` 均为过窗旧综述。
> - `2612.06948` *SoK: Security Benchmarking for Autonomous AI Agents*（2026-12-04，2 校 19pp）— §8.3 确定性预言机 vs LLM-judge、§11.1 `Poppy → A2A → MCP` 协议链盲区。
> - `2611.37168` *What Improves, Who Drives It: A Roadmap Towards Reliable RSI*（2026-11-27，4 校 64pp）— 区分「更强代理」与「更强改进器」。
> - `2610.35089` *Learning to Remember: Advances in Memory Mechanisms for LLMs*（2026-10-26，SJTU/TeleAI/XSci 46pp）— 记忆三轴分类（非参数/参数/演化）。

> **高质量实证候选（待下一波深入消化或补齐第二信号后升入 `00_src/`）**：
> - `2610.14224` *Harness^2: Recursive Agent Harnessing for an Open World*（2026-10-09，Northwestern + Google Cloud，OpenAlex **40 cites**）→ 建议下波优先精读（`05` / 自演化新支）。
> - `2608.06984` *HarnessSafe: Evaluating Safety Across Persistent Carriers*（2026-08-07，BUPT+中国电信+BAAI，OpenAlex **15 cites**，328 可执行用例×7 harness）→ 建议下波优先精读（`01`/`04` 持久载体安全）。
> - `2610.18813` *Self-Evolving Agent Harness*（2026-10-13，中关村研究院+USTC，OpenAlex **10 cites**，PAC 准入边界 + `zgcagi/Harness-RSI`）→ 下波精读。
> - `2610.36114` *Context Is a Pipeline, Not a Window*（2026-10-26，Brock + Ottawa + Zenodo，2 cites，720 runs / 34.2% 截断破损 JSON）→ 随时可入 `probation`（`03`/`06`）。
> - `2612.29384` *Self-Induced Livelock in LLM Agent Harnesses*（2026-12-17，CMU + SFSU，0 cites，60/62 预注册 + 6 harness 复现，Hermes 烧 `132M` token）→ 待开源复现包或第二信号（`03`/`04`/`06`）。
> - `2609.23498` *RAC: Runtime Authorization Consistency Checking for MCP*（2026-09-20，ICT/UCAS/Fuxi/Tsinghua，3 cites）→ 补 `01/action-gate` 多步授权漂移。
> - `2611.06682` *SecureGARD*（2026-11-04，NUAA+清华+北航+同济，0 cites，无公开仓）→ 补 `01` 动态本体治理，待代码或评审。
> - `2612.28569` *CapProof*（2026-12-17，西电单校，0 cites）→ `signal`（权威洗钱 / 可消耗能力凭证），待 `I1–I3` 第二信号。
> - `2612.25397` *The Name Is Not the Tool*（2026-12-15，Meta 单司 18 作者，0 cites）→ `signal`（MCP 工具名授权过期），待外部独立信号。
> - `2612.23811` *Certified Wrong*（2026-12-15，Dassault + UMass Amherst，workshop WIP，合成单供应商）→ `signal`（`verifier complacency` & `alarm rubber-stamping`），待非合成扩域或顶会录用。
> - **途径 2 一线工程 `signal`**：**Shopify Engineering** *Building an agentic harness that outlasts the model*（2026-07-29，Zack Deveau，`shopify.engineering`，80+ 应用含 Shopify Core Rails 单体、6 周数千次扫描、300+ 确认漏洞、等价赏金 >\$400k、全扫 \$50–\$300 / 增量 \$5–\$50、20–30% 窗口分片、跨模型集成测试预言机，披露单次审计 30+ 候选全被降级/证伪）。**按 D-09 纪律不扩单信号例外**，暂记 `06/frontier.md` 与 `02/frontier.md` 为 `signal`；一旦补到独立 `I1–I3` 或线程级社区证伪/采用复盘，立即转入 `00_src/engineering/`！
> - **途径 2 开源语义层**：`dbt-labs/metricflow`（已核实根目录 `LICENSE` 为 **Apache 2.0**——注：README 徽章显示 `AGPL-3.0` 与真 LICENSE 冲突，需核版本）、`cube-js/cube`（Cube Core API/MCP 语义层）。作为 `03/supply` 对照，待 pin commit 读源码。

> **其余仅过摘要、待有空再核的相关线索**：`2611.27734 AutoOntologyBench`、`2610.23317 AgentOnto`、`2609.23315 Graph Memory: At What Cost?`、`2611.41327 What Does Tool Ablation Measure?`、`2611.37761 Semantic Network Management`、`2611.23629 Value Semantics Layer`、`2612.18321 TAME`（70pp + `YannisTzitzikas/tame-agents`）、`2612.18004`、`2612.18401`、`2612.16868`（CODASPY'27 投稿）、`2611.26525`、`2611.15754 MULTILOOP`（NeurIPS '26 Workshop）、MCP `2026-07-28` 无状态发现规范更新。

## 4. 明确放弃 / 过窗 / 命中黑名单（不留噪声）

- **命中仓内黑名单（禁读禁引）**：`2610.37809 Ontology Catch`（已在 `excluded-sources.md`）。
- **过 G1 时间窗（首次公开 `< 2026-06-01`，放弃不入库）**：
  - OpenAI *Harness engineering: leveraging Codex in an agent-first world*（实核发布日期 **2026-02-11**）；
  - `2605.29682`（实核原标题为 *Scaling Laws for Agent Harnesses via Effective Feedback Compute*，首发 **2026-05-28**；注：早先检索摘要曾错报其标题为综述）；
  - `2605.18747` *Code as Agent Harness*（**2026-05-18**）；
  - `2605.18414v3` *Prompts Don't Protect*（虽于 2026-08-27 录用 EMNLP 2026 Industry Track，但首发 **2026-05-18**，先按严格 G1 排除，如需破例须 owner 裁决）；
  - `2510.20345`（2025-10）、`2602.01276`（2026-02）。
- **与主题无关（直接放弃）**：`2612.04932` PIAD（冠脉造影视频）、`2611.40692` SceneWright（3D 建模）、`2611.06856` LongBanana（图像合成）、`2612.11870` UAV 飞行控制、`2612.27944` ATHENA 具身导航、`2612.27098` Skydive Duo 语音多模态、`2612.27210` 图像转代码、`2612.26742` RoboMME 机器人、`2612.19299` PaperPush、`2612.05992` RECOON 攻防靶场、`2610.11123` GenUI。
- **已在仓内待观察候选**：`HelixDB/helix-foundry`（已在 `open-source/README.md` 候选待核，不重复）。

## 5. 扫描顺带发现的 2 条存量维护预警（须人核 / 后续跟进）

1. **`2610.08082` POLAR（目前在 `excluded-sources.md` 黑名单）**：arXiv 元数据现已标注 **`Accepted Findings of AACL-IJCNLP 2026`**（同行评审 `I1` 新信号！）。按 [excluded-sources.md](../../rules/excluded-sources.md)「不是永久封杀」，建议 **owner 裁决是否重审准入**；本轮未擅自移出黑名单。
2. **`2611.03743v2` EvoMemState（已在 `00_src/papers/`）**：arXiv 显示已于 **`2026-12-02` 更新 v2**，建议后续抽空做 v1→v2 delta 核验。
