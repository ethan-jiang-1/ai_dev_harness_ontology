---
status: draft
updated: 2026-12-19
rq: [RQ1, RQ5]
---

# 03 知识派 · 前沿与挖掘

> 活页。稳定判断见 [README](./README.md)；证据见 [00_src](../../00_src/)；时刻位置见 [seams](../seams.md#六个时刻)。

## 这一派现在的前沿问题

1. **投影的最优粒度**：整段规则、结构化记录、还是「主张 + 证据」对？
2. **「答案是否写在知识里」能否自动化判定**？这是 C-04 的关键判据，目前靠人工预判。
3. **投影与 RAG 混用**：收益叠加还是互相干扰？
4. **编译的部署层回报**如何量化：上手时间、跨源引用率、审计通过率？
5. **为什么「主张-证据叶子」是唯一测出正收益的形态**？它是不是检索时真正需要的最小单位？
6. **查询生成三条路线**（选择性纠错 / ontology-in-context / ontology-free）没有头对头；见 [querying/frontier](./querying/frontier.md) 的 G1/G4。

## 信号源

- **Benchmark**：BrowseComp-Plus、FRAMES、多跳 QA；工业设备手册/工单。
- **会议/期刊**：ACL、EMNLP、NeurIPS、ISWC、SIGIR。
- **实验室/团队**：Narrow & Deep（韩国能源研究院）、CAI（infiniflow / RAGFlow）、Grid Agents。
- **工程侧**：context engineering、knowledge compilation、企业 RAG 的复盘。
- **arXiv**：cs.CL / cs.IR / cs.AI。

## 检索式

- `ontology projection LLM context`
- `knowledge compilation agent harness`
- `structured artifacts retrieval accuracy`
- `claim evidence tree retrieval`
- `context budget ontology agent`

## 候选队列（2026-11-12 按 [清除审计](../../meta/records/audits/2026-11-11-source-purge.md) 对账）

> 「已移出」= 原源未过准入，不再撑任何判断；方向仍开放，按五门找新源。

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| Narrow & Deep（2610.11768） | 投影 > 查询 > 检索；n=1 工厂、9 任务 | 已入档（probation） | 抽任务设计，做投影粒度对照 |
| CAI（2610.41172） | 强 harness 下工件无增益；唯一正收益是导航树 | 已入档 | 补 FRAMES 效应量/置信区间 |
| Grid Agents（2611.03534） | 法规/标准作为硬约束的知识供给 | 已移出（[tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-03534)：公司自证） | 法规硬约束方向待有独立采用的新源 |
| 投影粒度线 | 整段 vs 记录 vs 主张-证据 | 待扫描 | 用检索式 1/4 |
| 投影+RAG 混用线 | 叠加/干扰 | 待扫描 | 用检索式 3/5 |
| Grep is All You Need（Zenodo 2026） | grep + LLM 编译概念/FAQ 两层；76 agents、500 文本 | 待核 G1/G3 | 先核发表日期与独立信号，再决定建卡 |
| Knowledge-compile（Zenodo） | 知识编译 | 待扫描 | 读摘要 |
| Ontop（开源 OBDA） | 本体 + R2RML 在查询时编译成 SQL；供给型执行器，不是接缝 | 已核（代码+最小运行） | 包成 LLM 工具；做「有/无本体公理」消融 |
| Structured Contextual Distillation（SCD v3.1） | 确定性、可验证的持久 agent 状态 | 待扫描 | 与 04 共享 |
| Context Engineering（T3 blog） | 工程侧信号 | 只作 T3 | 不建卡 |
| Same Context, Different Agents（2610.20959） | 静态语义层在 5 基准 1,514 题对调查者产生停查降准（68%→31%，费 1.86×） | 已入档（probation） | 等 6 个月后复核顶会接收/引用，对比查询型工具投影 |
| sparql-llm（SIB 开源） | `expasy.org/chat` 生产；VoID 编译词表与错误回传校验 | 已入档（admitted，已读代码） | 独立环境补跑 `test_components.py` 测大型 VoID 开销 |
| Ontology-guided KGQA（2026） | 本体指导的多跳 KGQA 探索工作 | signal（缺跨模型/独立采用信号） | 不建卡；列作查询引导线索 |
| **AGENTS.md Smells（2606.15828，IEEE SCAM 2026）** | 100 OSS 仓 `AGENTS.md` 六类配置异味实证（91% 含异味、62% `Lint Leakage`） | **已入档（admitted，03-L19 / E-42）** | 追踪后续消除异味对端到端任务分差的受控实验 |
| **SWE-Explore（2606.07297）** | 848 issues / 203 仓 / 10 语言代码仓探索基准（文件命中 vs 行召回） | **已入档（admitted，03-L20 / 06-L26 / E-42）** | 对比静态索引/知识图谱与动态定位器（CoSIL）的组合增益 |
| **Text2SQL Logical Design（2606.03145）** | BIRD/Spider-Union 语义等价逻辑层 `+A/+P/+R` 最高 +4.2pp，双源化 E-12 | **已入档（probation，03-L21 / E-12）** | 等满 6 个月追踪顶会录用/代码公开以转正 |
| Wavestone / Enterprise Context（2609.00006） / GATE（2606.05634） / EvoOntology（2609.15779） / Schema-Aware RAG（2611.29916） | 企业上下文供给、门控路由与演化本体线索 | **`2609.00006` 已入库（admitted，OpenAlex 37 cites）**；其余仍为 signal | `2609.00006` 见 [digest](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md)；其余继续观察 |
| **Apache Ossie (incubating)** | ASF 孵化四层语义交换规范（含 `ai_context` 与 Layer 4 Ontology） | **已入库（`standards/`，`admitted` / `informative`）** | 跟踪 `0.3.0` 定稿与双引擎导出一致性 |
| `dbt-labs/metricflow` / `cube-js/cube` | 开源语义层经 MCP 暴露确定性指标（注：MetricFlow 根目录 LICENSE 实为 Apache-2.0，README 徽章误标 AGPL-3.0） | 待 pin commit 读源码（`03/supply` 对照） | 核 MCP 工具实现与 compile-time ACL |
| `2610.36114` Context Is a Pipeline（2026-10-26） | 窗口仅用 5.75% 时字符串硬截断毁掉 34.2% 工具返回 JSON | **待入库候选（Brock+Ottawa+Zenodo，2 cites）** | 下波入 `probation` 补 `03`/`06` 管线损耗 |
| `2612.29384` Self-Induced Livelock（2026-12-17） | 压缩丢文件诱发确定性活锁（60/62 预注册，Hermes 单次 `132M` token） | signal（CMU+SFSU、0 cites，复现包待公开） | 跟踪复现包与引用后升入库 |
| `2606.20683` From QA to Task Completion（2026-06-14） | 全景 harness 综述（OpenAlex 43 cites），定位 `00-harness` 对照 | T3 雷达（纯综述，不作 E 证据） | 仅作分支查漏，核实早期 `2605.29682` 等均过窗 |
| 历史上下文预印本（2603.25764） | 早期图上知识供给试验 | G1 不过（2026-03 首公开） | 不建卡 |

## 入档判据

- 同时报告 **准确率 + token/轮次**，能区分“省预算”与“提准确率”。
- 明确任务形态：答案是否写在知识里；否则无法与 C-04 对齐。
- 给出投影粒度/长度的对照，而不只是“用了本体”。

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-07 | 本地 20 篇复筛 | C-04 是最大张力；投影粒度无对照 | 两条进候选队列 |
| 2026-11-07 | 首轮外部扫描（web） | 4 个候选；Grep 摘要已读 | 入队；top 1 待落盘/建卡 |
| 2026-12-19 | 视野扩展雷达（途径 1+2） | 入库 `2609.00006` + `apache-ossie`；新增 `2610.36114`、`2612.29384`、MetricFlow/Cube MCP 线索 | 见 [扩展雷达底稿](../../meta/records/workpapers/2026-12-19-expansion-radar.md) |

## 本轮计划

> 2026-11-07 首轮外部扫描已完成；下一步从候选队列里选 top 1-2 落盘 + 建卡。

1. 从 Narrow & Deep 抽出 9 个任务的设计，判断哪些是“答案在文本里”。
2. 用检索式 1/4 找投影粒度的对照实验。
3. 若要验证，写一个仓库外最小对照：同一知识，投影 vs 查询 vs 检索。

## 候选（signal，未准入）

- **共享本体语义层（Emil Eifrem, Neo4j, AI Engineer 2026-07-22）**：业务本体 + 技术本体 + 映射 + 执行轨迹，把发现/可信/接线/学习从各 agent 收进一个有治理的层。按 material gate 判 `signal`（会议主 track 不算信号、公司自述、无独立采用），**不撑 L/交付物**；只作线索。URL: https://ai.engineer/talks/VGN22pPpb-8-thinner-agents-on-smarter-substrate-ontology-based
