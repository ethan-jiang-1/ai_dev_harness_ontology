---
status: draft
updated: 2026-12-19
---

# 04 状态派 · 局部结论

> 本页是本派的局部判断账本。跨派/对外引用的结论升到 [conclusions](../conclusions.md) 的 E-xx；`04-Lx` 只在本派内使用。

| ID | 判断 | 等级 | 证据 | 备注 |
|---|---|---|---|---|
| 04-L1 | 记忆是状态，不是事实集合；两层状态（Relational + Reasoning）在消融中各有贡献（MemSyco/MemTrap），完整系统在 4 个记忆基准上评测；Acc@complete 70.8（LoCoMo-Refined，+11.5）/ 68.5（MemSyco，+31.2），Complete Retrieval 85.6% 与 MemoryBank 86.4% 相当 | 已核 | E-17 / EvoMemState | 文本 only；需训练信号；Reasoning State 不可形式验证 |
| 04-L2 | 本体在两篇里都不承担自由推理；FIRME 的固定本体只承担对齐/印证条件，「改动只影响槽位」无对照、为推断；EvoMem 的本体则增量构建并修订层级 | 已核（用法）/ 推测（改动范围） | E-05 / FIRME / EvoMemState | FIRME §3.2/6.5；EvoMem §3.1/5.6 |
| 04-L3 | 身份是状态的前置：registry 锚定把跨期观察挂到同一段历史；Full vs LLM-Norm 的 final-period CMR 高 2.3–3.7×，alias 复用再 +7.8–12.1 pp（4 settings） | 已核（对照/增量）/ 推测（无身份对照） | FIRME §5、Table 3/4、Table A2 | 无「完全不做身份对齐」对照组；registry/alias/semantic fallback 分别贡献未拆分；human-audit CMR +9.0–16.5 pp；semantic matching token −40.3%（仅 investor×Opus×final period） |
| 04-L4 | 跨运行一致性可由结构投影度量（**设计提案，不是判断**；未验证） | 推测 | determinism（设计提案） | RQ3；投影覆盖率/归因规则待实测 |
| 04-L5 | 错误合并的「长期污染」是机制推断：false merge 会把后续同名观察路由到错误 anchor；传播幅度论文未测，也无自动回滚。已测的只是 merge precision 85.6–97.5%（4 settings，200 units/setting 抽样） | 推测（污染）/ 已核（precision 口径） | FIRME §5/§9、Table A2 | precision 是「被接受匹配的正确率」，不是污染幅度；与 CMR 同看 |
| 04-L6 | 未匹配 ≠ 关系结束：衰减不删除、Fading 可 Reactivated；但 miss 也可能是输入缺失 | 已核 | FIRME | 作者自述 |
| 04-L7 | 记忆评估分三层：CMR、human audit、抽取保真/round-trip；三层不可互替 | 已核（分层/数字）/ 推测（不可互替） | FIRME | round-trip F1 0.786–0.931（依语料/backend）；幻觉 3.3–7.4%、归一化误差 3.2–22.16%（无 backend 全面占优） |
| 04-L8 | 开长视野工作记忆压缩（Compaction）且混开语义层时，须把静态本体/连接键锚定在压缩重写区之外；否则压缩几乎不省钱（重摘要耗 2.3–3.5× 输出 token、总账 1.22–1.77×）且诱导重复重查 | 已核（单基准，probation） | [Same Context digest](../../00_src/papers/2610.20959-same-context-data-agents/digest.md) | 5 基准 1,514 题 S+C 把压缩诱导 `>100` 步死循环由 9pp 降至 6pp、调用膨胀由 4.1× 降至 3.0×、掉接地分从 -6pp 降至 <1pp（待满 6 月转正） |
| 04-L9 | 主流开源记忆引擎 `topoteretes/cognee` 的 `ONTOLOGY_MODE=strict` 实为「实体词表锚定 + 图节点过滤」，只核对 `class OR individual`，不校边谓词、`rdfs:domain`/`range`、基数与 `disjointWith`，也不阻断原生 chunk 进向量检索 | 已核（源码） | [cognee digest](../../00_src/open-source/topoteretes-cognee/digest.md) | 代码审计 `RDFLibOntologyResolver.py` / `construct_data_points_and_edges_with_ontology.py`；验证生产记忆引擎本体落地靠 ID 锚定而非逻辑推理，同时警示 `strict` 命名假象（运行时延/大图吞吐未测） |
| 04-L10 | 原 Deterministic Envelope（`s_i^- → B_i → G_i → s_i^+`）概念框架 | withdrawn | [2610.06255 tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-06255) | 2026-11-28 审计移出（0 实验纯概念文，违 CHARTER §4.4.3）；跨运行确定性现仅锚定 `oxigraph` + `SLB` + `altk-evolve`（E-41） |
| 04-L11 | 开源记忆演进框架 `AgentToolkit/altk-evolve` 的写前治理链（`reconcile_decisions` 禁改 `entity_type`/伪造来源 ID、继承 `legal_hold`、`PreparedWrites` SHA-256 收据与锁内禁调 LLM）可保障合法路径状态写入一致性，但同进程私有 `_authorize` 可被绕过且进程全局 `PluginManager.reset()` 会清掉之前客户端的 PII 钩子 | 已核（代码，probation） | [altk-evolve digest](../../00_src/open-source/agenttoolkit-altk-evolve/digest.md)；协同支撑 E-39/E-41 | PyPI `altk-evolve-core` v1.8.0；`pytest` 未跑；关联单司论文 `2609.08832` 不当跨机构独立实证 |
| 04-L12 | 图引擎无锁快照隔离（`oxigraph::Store::snapshot()`）可把同一轨迹多步 SPARQL 查询绑定在同一存储版本号上，从底层消除了「并发写穿插导致跨跳查询结果非确定漂移」，而其代价为零语境或语义校检 | 已核（代码） | [oxigraph digest](../../00_src/open-source/oxigraph-oxigraph/digest.md)；**已升 E-41** | `admitted`（2,043★）；证明确定性应由底层存储隔离+外置闸门分层承担 |
| 04-L13 | 长视野智能体记忆必须控体积上限、异步对照原始轨迹验毒，且 Wiki 须与检索协同、多写者须分片：Pokémon Red 中 Sonnet 3.7 建 413 文件/225 目录（连续 17 步纯整理零推进）仅获 1 徽章 vs Fable 5 仅 9 文件获 4 徽章；Claude Code 生产硬限 `MEMORY.md` 为前 200 行/25KB；Mt. Moon 毒笔记致死循环须离线 **Dreaming** 核对 session transcript 修复；Stainless 350k 文件大仓纯 Wiki 48% < Search 53% < **Wiki+Search 61%**（省 ~20k tok/Q）；多代理共写共享表仅存 41/57 事实（72%），改一代理一独立页+逐字引文达 57/57（100%） | 已核（一线工程实证） | [Anthropic Agent Memory 卡](../../00_src/engineering/anthropic-components-of-agent-memory-2026/anthropic-components-of-agent-memory-2026.card.md)；**已升 E-43** | `admitted (probation)`（CHARTER §4.4.4，2026-11-06；G3 重裁 2026-12-17，2027-05-28 到期）；多组评测题量偏小（Stainless 25 题 / Harvey 24 题） |
| 04-L14 | **不存在跨任务体制通吃的记忆底座**：固定其余 harness 组件、仅换 11 类底座（`SubMem`，NeurIPS '26 E&D）时，双层图 `M5` 领跑长对话事实 QA（`Qwen3-32B-AWQ` LoCoMo `0.683`）与代码复用（`BigCodeBench-Hard` `15.5%/20.9%`），但查询时延暴涨至 `28s–334s`（比 BM25 `M2` 慢 `11–26×`）；顺序规划（`ALFWorld-unseen`）上蒸馏策略 `M7` 达 `32.1%`（显著胜 `M2` `21.6%`, `p=0.016`，`M5` 仅 `23.1%`）；全上下文 `M10` 在长窗 `LME-S` 崩至 `0.110–0.190`；调研 52 个既有记忆系统仅 **21%** 报效率、`0/52` 达 `≥3B×≥3E` | 已核（同行评审受控横评） | [Harness the Memory digest](../../00_src/papers/2608.15008-harness-the-memory/digest.md)；**已升 E-44** | `admitted`（NeurIPS '26 E&D + 5 校 + `Jasonya/SubMem` + 9 cites）；代理向单次贪心（134/148 题），`P4` 裁判与辅模型同源，`M5` 非形式本体 |
