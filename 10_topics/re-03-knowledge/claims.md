---
status: draft
updated: 2026-12-19
---

# 03 知识派 · 局部结论

> 本页是本派的局部判断账本。跨派/对外引用的结论升到 [conclusions](../conclusions.md) 的 E-xx；`03-Lx` 只在本派内使用。

| ID | 判断 | 等级 | 证据 | 备注 |
|---|---|---|---|---|
| 03-L1 | 投影文本在已测条件里 pooled element score 最高（0.777 > JSON 0.717 > 查询 0.638 > 检索 0.597），但 JSON/工具是事后比较，排序有模型级反转 | 已核（分数）/ 存疑（普适排序） | E-12 | N&D 单 plant、9 任务、4 模型；GLM-5.2 的 JSON 0.900 > 文本 0.891；Qwen 的工具 0.407 < 检索 0.538 |
| 03-L2 | 编译只在 claim–leaf 上解决预算，不解决准确率 | 已核 | E-01 / E-08 | FRAMES 限定；claim-leaf 省 token 条件性（−91%/+1.9%/−38%）；省 token 用轮次/时延换 |
| 03-L3 | E-01 与 E-12 不矛盾；差别不只在答案位置，还在投影什么（证据 vs 领域知识） | 推测 | C-04 | 分析框架；判据仍靠人工预判「答案在不在文本里」 |
| 03-L4 | （缺口登记，非判断）投影粒度未定：整段/记录/主张-证据三种粒度无对照 | — | 无对照 | 这是 gap 不是知识；关闭它需 N&D 式的粒度消融，记入 frontier | 整段/记录/主张-证据；N&D 只测一种文本投影 |
| 03-L5 | 结构不增加证据；测出 token 收益的工件是带逐字 span 的 claim-leaf tree（准确率仍 neutral） | 已核 | E-08 | CAI；RAPTOR/wiki/实体图 acc. neutral；PageIndex 在 FRAMES 规模实测为负，不能写成 neutral |
| 03-L6 | 编译的盈亏平衡是条件性的：`p_h > 2% + c/(0.929Q)`；平均 −38% 不能当上线依据 | 已核 | E-14 / RQ5 | 有限视野公式；需先量 p_h、c、Q、时延；时延 3× 仅 7 题 |
| 03-L7 | 9B 带投影 0.737 > 750B 不带 0.672，但区间约 0.3 宽；H2（增益随容量上升）未支持；不能据此排「供给形态 vs 模型容量」 | 已核（数字）/ 推测（一般化） | E-12 / N&D | 单 plant、9 任务；不能当普遍规律 |
| 03-L8 | 运行教训在抽取时并入塔才常被用；日志里的本事故记录不提升诊断（K4 0.644 vs K4x 0.645；日志检索 4/80） | 已核（现象）/ 推测（因果解释） | E-12 / N&D | 「谁决定检索」：抽取时 vs 查询时；H3 未支持；「把归纳提前做掉」未做因果检验 |
| 03-L9 | 受监管知识供给的三原则（证据引用、solver 算数字、人决策）在 Grid 里有实现与指标；但「工具必须到达研究」只是设计原则——Grid 对最强 agent baseline 仅 +0.5pp，Power-Agent 46/519 调用 PowerMCP 仍到 99.4% | withdrawn | Grid Agents | 2026-11-11 源移出；待重写。519 tasks/8 families；99.9%/13.9 s；Codex/Power-Agent 99.4% |
| 03-L10 | 盈亏平衡的不确定性由 miss 主导：miss ±1.5pp → `p_h*` 0.4–3.6%，hit ±1.5pp → 2.0–2.1%；先量 miss | 已核（解析推导） | E-14 | CAI §6.5；解析值不是实测；企业语料 miss 更高 |
| 03-L11 | 受监管支线的可审计性靠契约：citation + 拒答、strict pass（state_hash/study_type/solver_version）、记忆与决策点签核；客户指标尚无基线 | withdrawn | Grid Agents | 2026-11-11 源移出；待重写。Grid §4.1/§6.5；45/51 是结果不是阈值；optimizer −33–67% 是唯一有数的客户项 |
| 03-L12 | 查询生成有三条独立路线：生成后选择性纠错（GGC）、ontology-in-context（NLKGQ）、ontology-free agentic navigation（KGVoyager）；各自单 benchmark，没有头对头 | withdrawn | querying F1–F3 | 2026-11-11 源移出；待重写。三条路线不能放一张表比较；GGC 单 KG/单骨干；NLKGQ 单 snapshot；KGVoyager 4 小 benchmark |
| 03-L13 | GGC 的 90.23→98.33 是答案集匹配率，不是 execution accuracy；90.23 是 Generator 单跑、92.34 是全量纠错；45% 是相对全量纠错的墙钟 | 已核（数字）/ 推测（跨域） | GGC digest | 单 KG/单 3B 骨干/单 seed；无 2×2 净收益；空结果未测 |
| 03-L14 | NLKGQ 在 DBLP-QuAD 3.1 上 89.9% Match / 81.3% Exact；2.0 确定性协议 57.6/20.1；wrapper +15.0/+25.3；单 snapshot/单系统，Match 允许 superset | withdrawn | NLKGQ digest | 2026-11-11 源移出；待重写。完整 OWL 进上下文；无 entity linking/闭源模型；3.1 是作者修订 |
| 03-L15 | KGVoyager 在 4 个小型 benchmark 上平均 F1 64.6 vs 60.9（+3.7pp，不是 4×）；成本 −38.3%、墙钟 −23.8%；只支持 rdf:type 图，class index ~68% endpoint | withdrawn | KGVoyager digest | 2026-11-11 源移出；待重写。4 benchmark 88–108 题、同源；GRASP best-case；preprint/无独立复现 |
| 03-L16 | 四条查询路线（GGC/NLKGQ/KGVoyager/OBDA）按资产条件选，不按总分排；失败分生成前/后、探索、重写、度量五段 | withdrawn | [querying/compare](./querying/compare.md)；E-21 | 2026-11-11 源移出；待重写。无头对头；OBDA 的问题量/指标/成本未报；P1/P2 空格见订单 |
| 03-L17 | 静态上下文语义层收益强烈依赖模型默认习性：能帮「提前放弃者」减半放弃率（+4.6pp，费用 `1.14×`），却会诱导强「调查者」用读摘要代替工具核验，使停查回合准确率从 `68%` 暴跌至 `31%`、全账单升至 `1.86×`（即使调用数降 22%） | 已核（论文实测） | [Same Context digest](../../00_src/papers/2610.20959-same-context-data-agents/digest.md)；**已升 E-36** | 5 基准 1,514 任务 × 7 模型；`admitted (probation)`，不可作「投影总是省钱/安全」推论 |
| 03-L18 | VoID 编译式读路径门控（`sib-swiss/sparql-llm`：`SparqlVoidShapesLoader` + `validate_sparql_with_void`）可在发向端点前零推理拦截幻觉前缀与非法类/谓词并回传报错修正；但不校验业务滤波逻辑，强依赖端点暴露标准 VoID 分区 | 已核（代码+生产锚点） | [sparql-llm digest](../../00_src/open-source/sib-swiss-sparql-llm/digest.md)；支撑 E-21 | `expasy.org/chat` 生产 + TEXT2SPARQL 2026 #1（admitted，134★，`execution_form: compiled`）；本地未跑测试 |
| 03-L19 | 流行开源仓的编码代理配置文件普遍把确定性规则错写进自然语言上下文：100 个仓库的 `AGENTS.md`/`CLAUDE.md` 中 **`91/100`** 含 ≥1 类配置异味，**`62%` 出现 `Lint Leakage`**（93% 人工核验精确率）、`42%` `Context Bloat`、`35%` `Skill Leakage`、`28%` `Conflicting Instructions`（精确率 57%）；确定性格式/静态检查应下沉给工具而非堆进提示文档 | 已核（同行评审实证） | [AGENTS.md Smells digest](../../00_src/papers/2606.15828-agents-md-smells/digest.md)；**已升 E-42** | IEEE SCAM 2026 Research Track（admitted，UFMG+IFMG + Zenodo 数据）；未测消除异味后的端到端任务分差 |
| 03-L20 | 编码代理的代码仓探索存在严重「文件命中 vs 行级召回」断层：在 848 issues / 203 仓 / 10 语言（`SWE-Explore`）上，GPT-5.4 通用代理 `HitFile` 达 `64.0–68.2%` 但精确行召回 `Rec_l` 仅 `14.0–18.5%`；下游修复率与上下文效率高度相关（`CtxEff r=+0.950`），且**漏掉核心证据（`α<75%`）比混入适量冗余更具破坏性** | 已核（多语言基准实测） | [SWE-Explore digest](../../00_src/papers/2606.07297-swe-explore/digest.md)；**已升 E-42** | `admitted`（SJTU+CUHK+UIUC + 公开评测仓）；协同 06-L26；受限上下文行预算评测 |
| 03-L21 | 在关系数据库 Text-to-SQL 中，不改变底层数据语义而叠加薄逻辑层——**抽象视图（`+A`）、工作负载分区（`+P`）、描述性重命名（`+R`）**——组合 `+A+P+R` 跨 BIRD-Union（75 表/1,534 题）与 Spider-Union（78 表/1,004 题）× 4 管线 × 3 骨干全部正收益（最高 `+4.2pp`，隐晦 `N3` 库提升最大，零历史 `+R` 直接有效），为 `E-12` 提供独立于工业单厂的第二域互证；但单个算子仍偶发轻微回退（`-0.1pp`/`-0.8pp`），需按库/模型消融选型 | 已核（论文实测，probation） | [Text2SQL Logical Design digest](../../00_src/papers/2606.03145-text2sql-friendly-logical-design/digest.md)；**双源化 E-12** | SFU+清华 DB 组 `probation`（`execution_form: compiled`）；打破 E-12 `n=1` 工厂孤证脆弱性 |
| 03-L27 | 11 套生产编码 agent 运行时（约 400 万行 Python/TS/Rust 源码）呈现两个零例外事实：**`0/11` 引入通用智能体框架**（LangChain/LangGraph/AutoGen 等）、**`0/11` 使用向量嵌入检索代码**（清一色手写异步循环 + `ripgrep`/`tree-sitter`/`glob`/自动发现 Markdown）；扩展面上 **`SKILL.md`（`9/11`）反超 `MCP`（`8/11`）**，且 2026-04→07 季度纵向 diff 证实行为策略从 prompt 散文迁入结构化配置与外层退出钩子（如 `verify-on-stop`） | 已核（多系统源码解剖） | [Coding Agent Harness Anatomy digest](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md)；**已升 E-45** | `admitted`（2 机构 + OpenAlex 37 cites，`execution_form: none`）；限定：`Claude Code` 列为 2026-03 流传快照，非统一准确率基准，不外推至非代码知识库 |
