---
plan_status: completed
updated: 2026-11-28
scope: 上游源头去噪提纯、准入门升级（纳入高信誉 KOL 与 AI Coding Agent 实战团体）、中游 topics/THESIS 同步及极高门槛定向补搜
---

# 上游源头提质与高信噪比定向补搜推进计划（Phase 0–5）

> **立项依据**：2026-11-28 已将下游交付物（`START / 01 / 02 / 03 / 10`）拉升至 v1.3 门槛全过、47 张分份自包含实渲 SVG、Checks 1–16 零错零告警。交付物提质反照出上游四大结构性短板：① **信噪比错配**（现有 61 源中 15 个处 `probation`〔论文占 40%〕，个别 0 实验概念文/纯模拟非顶会/AI 密集提交仓库混入，而对 **AI coding agent / agent harness 有深度实战的顶级工程团体与高信誉 KOL** 覆盖几乎为 0）；② **承重墙单腿脆弱**（32 条活跃 E 中，`E-12` / `E-15` / `E-18` 全靠单个 `probation` 源单腿撑起，尤其是 `E-12` 独自扛着全仓 A 级能力 #1 与 `THESIS` 核心命题 P1b）；③ **消化质量两极分化**（Wave-1/2 新批 15 篇论文消化偏薄且曾在冷读中暴露 3 起失真，7/10 在役标准卡停在摘要级）；④ **中游断层与旧错回灌风险**（`THESIS.md`、`re-01-constraint/claims.md`、`10_topics/README.md` 及 33 份子主题页落后于 `20_deliverables/`）。
>
> **Owner 授权与绝对红线**：本项目负责人已明确授权由本计划 owner 全权统筹推进并把控防噪标准。全过程严守 [CHARTER.md](../../../../CHARTER.md)（研究档案，不写可执行软件/脚本/仓内实验）、[ADR 0010](../../../adr/0010-three-layer-information-flow.md)（判断顺流而下、证据逆流而上）、[ADR 0015](../../../adr/0015-retire-04-and-renumber-05-to-10.md)（不污染 `10-production-landscape` 实证纯度）与 [品控五条](../../../rules/conventions.md#交付物内容品控五条)。

---

## 核心防噪铁律（全阶段准入标尺）

**本仓稀缺的不是文献数量，是信噪比与判断密度。** 任何新入库或保留在 `00_src/` 的材料必须同时过**「谁说的（信源层）× 拿什么证（证据层）」二维闸门**，缺一栏即停在 `frontier.md` 作 `signal` 或直接丢弃：

| 维度 | 放行（高信号） | 零容忍拦截（噪声） |
|---|---|---|
| **信源层（谁说的）** | ① **顶级研究机构 / 顶会 / 核心标准与基金会**（NeurIPS/ICML/ICLR/ACL/EMNLP/VLDB/SIGMOD/SOSP/OSDI/CCS/ISWC；MIT/CMU/Stanford/Berkeley/MPI/AI2/ETH；W3C/CNCF/Apache/RDFLib/SIB 等）；<br>② **对 AI Coding Agent / Harness 有深度实战产出的一线工程团体**（如 Anthropic Engineering、OpenAI Engineering、Cursor、Cognition、Sourcegraph、Factory、Stripe、Vercel、SWE-agent、OpenHands、LangChain/LangGraph 等）；<br>③ **高信誉一线技术 KOL**（有公开可核的真实系统/开源工具/深度基准实测产出的工程领军者） | 仅靠普通机构凑数（弱 I2）且无引用/无采用的预印本；厂商市场部软文/公关案例/产品宣传页；自媒体二手综述与公众号转述；纯情绪或观点布道帖；AI 批量刷提交且无真实外部用户的“高星壳项目” |
| **证据层（拿什么证）** | 原论文带对照与消融的实证数据；可定位 `file:symbol` 的真执行开源源码；带真实规模 + 失败模式 + 约束边界的一手生产工程复盘或可复现公开基准 | 0 实验纯概念架构文；脱离现实锚点的纯玩具模拟；只报成功不报失败/代价的宣传文；无数据、无代码、无实验的纯观点长文 |

---

## 执行阶段（Phase 0–5）

### Phase 0｜准入门升级与防噪制度化
- [ ] **微调 [CHARTER.md §4](../../../../CHARTER.md#4-素材准入material-gate) 与 [meta/rules/source-types.md](../../../rules/source-types.md)**（复用现有 `schema.md` 枚举，不引入破坏性字段变更）：
  1. **封堵弱 `probation` 漏洞（§4.4 第 3 项）**：明确「纯概念/0 实证基准」「非顶会纯模拟且无外部采用」不得进 `probation`；单凭弱 I2 跨机构署名、缺乏机构/社区公信力与硬实证的预印本一律降为 `signal`；重申 `probation` 源不得作为跨组织 E 或 A 级能力的长期唯一承重墙（存量单腿源必须标注高脆弱风险并限期双源化）。
  2. **增设 §4.4 第 4 项「一线实战团体与硬核 KOL 工程窄例外」**：对 AI coding agent / agent harness 深度工程团队与高信誉技术 KOL 的一手深度技术报告/实测解剖开放规范准入通道，**硬前提四条全满**：① 首次公开 ≥ `2026-06-01`；② 携带可核对的代码/基准/架构源码，或量化生产规模 + 失败模式 + 局限边界；③ 存在独立社区/同业实质验证或讨论（I3 或高信噪比 I4，单条社媒转发不算）；④ 遵循 `engineering`/`blog` 证据天花板（`已核` 仅限「作者报告/代码核实 X」，外推为一般规律标 `推测`，不能单源撑跨组织 E）。
- [ ] **可选加固只读自检**（[meta/tools/check_repo.py](../../../tools/check_repo.py)，严守 ADR 0005 只读约束）：对 `00_src/papers/` 缺失 `enabler:` 或 `## 8.` 的 digest 与 `00_src/` 内被标明“无实证/纯概念”的 `probation` 卡输出只读提示，避免后续新批消化滑坡。

### Phase 1｜现役 61 源“去伪存真”审计与 `probation` 清洗
- [ ] **重点问题源合规裁决**（逐条核验外部引用/采用现状，决不护短）：
  1. `00_src/papers/2610.06255-controlled-variation-space`（纯概念 0 实验，违背 §4.4(3)）：移出 `00_src/papers/`，记入 `meta/records/audits/2026-11-28-source-quality-audit.md` 与 `re-04-state/determinism/frontier.md`（`signal`），同步收缩 `E-41` 锚点并移除概念包络的活证据权重。
  2. `00_src/papers/2610.36570-casel`（纯模拟 + 非顶会 CBASE 2026 + `cited_by=0` + `E-15` 唯一锚）：上网核查截至 2026-11-28 是否出现独立顶会引用或外部采用；若仍为 0 独立信号，按 §4.3/§4.4 果断移出 `00_src/papers/` 降回 `signal`，并将 `E-15` 撤回或改写为由现有实证（如 `E-34`/`E-39` 误拦-效用权衡）重锚，同步更新受影响交付物。
  3. `00_src/open-source/fabio-rovai-open-ontologies`（`680/1,080` 提交来自 `claude`、真实用户未核）：核查 GitHub dependents / 外部真实项目生产采用；若无独立外部采用证据，移出 `00_src/open-source/` 消除与 `deeplethe/utopia` 的双重标准，并同步更新 `E-20` 与 `re-05-produce/lifecycle`。
- [ ] **其余 12 个 `probation` 源转正复核**（截至 2026-11-28 实查 OpenAlex / Semantic Scholar / 会议录用 / GitHub 独立依赖 / HN 等独立信号）：
  - 重点追踪：`2607.28082-ggc`、`2608.07530-nl2shacl-bench`、`2609.12002-trust-llm-judges`、`2610.00037-guarded-commits`、`2610.01618-agents-are-systems`、`2610.11768-narrow-and-deep`、`2610.20959-same-context-data-agents`、`2611.06662-graphrail`、`acl-2026-hrkg-hd`、`emnlp-2026-indusspec-kg`、`agenttoolkit-altk-evolve`、`snowflake-context-layer-2026`、`sigma-semantic-layer-2026`。
  - 凡核实到真实第二独立信号（且 ≥1 个来自 I1–I3）→ 正式转正 `admitted` 并写入 `impact_evidence` 与 `gate_checked: 2026-11-28`；仍不足者如实记明复核日期与缺失项。

### Phase 2｜上游 `00_src/` 消化深度补齐 + 中游 `10_topics/` & `THESIS.md` 彻底对齐
- [ ] **2A. 立即清除中游旧错与过时脚手架（阻断旧错回灌下游）**：
  - 修正 [THESIS.md](../../../../THESIS.md#当前立场)（第 107 行）残留错述（清除「LLM Judge 非线性崩溃」，对齐 `E-38` 能力依赖宽容偏置 `r=0.83–0.98` 并同步最新 E 编号）；
  - 修正 [10_topics/re-01-constraint/claims.md](../../../../10_topics/re-01-constraint/claims.md) 的 `01-L20`（清除 SafeMCP「静态前置裁剪/安全本体」错述，对齐 `E-40` 学习型世界模型动态过滤）；
  - 刷新 [10_topics/README.md](../../../../10_topics/README.md)、`10_topics/re-02-judgment/README.md`、`10_topics/re-05-produce/README.md` 与 [00_src/README.md](../../../../00_src/README.md)（撤除已过时的 11-11 撤源重写横幅与 `现行 19 篇` 旧计数，反映 Wave-1/2 现役格局）；
  - 按需刷新核心子主题 `README.md` / `mechanism.md`（优先 `00-harness/README.md`、`01/{action-gate,commit-gate}`、`02/{checker,evidence}`、`03/{projection,querying}`、`04/{determinism,memory}`、`05/generation`、`06/failure-attribution`），清理过时 pre-purge 残留表述；
  - 补全 [10_topics/evidence-anchors.md](../../../../10_topics/evidence-anchors.md)，确保全部现役承重 `E-xx` 均有「承重数/条件 + digest 节 + 不能证明」条目。
- [ ] **2B. 拉齐 `00_src/` 消化保真度与标准卡原文锚点**：
  - 对高频承重的 Wave-1/2 论文 digest（`2606.16603-verigraph`、`2610.18457-kairos`、`2610.20960-stepsafe`、`2610.09793-formal-rv-agents`、`2610.28982-refusal-transfer`、`2610.20959-same-context-data-agents`、`2611.06662-graphrail`、`2608.07530-nl2shacl-bench`）逐一抽核 `paper.md` 关键表数字与限定条件，补全 `verigraph/digest.md` 缺失的 `## 8. 与仓库判断的关系`；
  - 为老批 10 篇保留论文补齐 frontmatter `enabler:`，并补全 `2609.10430-glyph`、`2606.15384-coeusbi`、`2609.27257-unidataagent` 缺失的 `§6` 工程落地小节；
  - 将 4 张核心规范主干标准卡（`w3c-shacl`、`w3c-shacl-af`、`w3c-owl2-profiles`、`gbt-43697`）从 `摘要级` 升级为含关键规范条款原文摘录与精确定位锚的 `精读` 卡（仅引用现行标准权威源）。

### Phase 3｜极高门槛定向搜索（只瞄准 3 个高 ROI 靶心，硬上限 4–8 个顶级新源）
> **检索纪律**：动搜前必查 [黑名单](../../../rules/excluded-sources.md)；严守 `≥ 2026-06-01` 时间窗（在役标准除外）；**宁缺毋滥，不达二维防噪闸的候选一律止步于对应派 `frontier.md` 的 `signal` 队列，绝不硬凑入库**。

- [ ] **靶心 1｜补上「AI Coding Agent / Agent Harness 顶级实战体系」视野盲区（目标 2–4 个顶级源）**：
  - **定向搜源对象**：Anthropic Engineering、OpenAI Engineering、Cursor、Cognition、Sourcegraph、Factory、Stripe、Vercel、Princeton SWE-agent、OpenHands (All-Hands AI)、LangChain/LangGraph、顶会 SE/AI 论文（ICSE/FSE/ASE/NeurIPS/ACL/EMNLP 2026 下半年）及高信誉一线工程 KOL（如 Simon Willison、Martin Fowler / Thoughtworks、Hamel Husain、Eugene Yan、Chip Huyen 等）在 **2026-06-01 之后**发布的一手带数据/带代码分析。
  - **必须回答的仓内核心问题（非泛泛编程技巧）**：
    1. **Context vs. Constraint 实战验证**：repo 级上下文/规范文件（`AGENTS.md` / `CLAUDE.md` / 结构化 repo map / 领域规则包）在 coding agent 中何时有效、何时反噬（token 膨胀、忽略规则、压缩失真、强模型停查工具），与 `E-01` / `E-12` / `E-36` 形成真实工程互证或反例；
    2. **确定性 Harness 闸门实战**：coding agent 的外部确定性检验（类型检查/AST 规则/沙盒权限/pre-commit 闸门/hooks）与 LLM 自检/裁判的真实对比数据或生产架构解剖，与 `E-34` / `E-35` / `E-38` / `E-39` 互证；
    3. **Agent Eval 噪声与 Harness 归因**：SWE-bench / Terminal-Bench / 真实代码库基准中，模型方差 vs harness 设计的量化拆解，为 `E-18`（run-to-run 噪声地板）与 `E-41`（跨运行确定性）提供第二独立锚。
- [ ] **靶心 2｜拯救全仓最脆承重墙 `E-12`（薄语义层先起量 / 投影形态，目标 1–2 个顶级源）**：
  - 定向检索 2026-06 后来自顶会/顶级实验室或一线工程团队的实证研究，对比「薄语义层（命名/单位/glossary/schema 约束）」与「重本体/图结构/JSON/工具投影」在 LLM/Agent 任务上的边际增益与形态效应，解除全仓 A 级能力 #1 仅靠单篇 `probation` 论文支撑的风险。
- [ ] **靶心 3｜3 处高价值工程真空白巡检（目标 0–2 个顶级源，找不到即保留 gap）**：
  1. 读路径权限过滤的合格第二独立开源实现（对照 `trustgraph` 的 4 类漏洞，`E-23`）；
  2. 推理期/中间产物验证的顶会实证（对照 `W-04` / `#11` / 覆盖矩阵 G 类空白）；
  3. 端到端跨运行多轮重放确定性实证曲线（对照 `#14` / `E-41`）。
- [ ] **明确不做（防边际递减与噪声污染）**：
  - 不对 `10-production-landscape` 做地毯式商业账本/中国五平台客户重搜（已两次阴性确认，保留触发式监测）；
  - 不收二三流无背书 arXiv 预印本、厂商宣传页、纯观点帖、二手汇总文章。

### Phase 4｜顺流消化与交付物精准同步
- [ ] **新源按统一高标入库**：
  - 论文：落 PDF + `pymupdf4llm` 转 `paper.md`/`references.md`/`appendix.md` + `card.md` + 完整 `digest.md`（§0–§10 全齐 + `enabler` + 精确表/节锚）+ 登记 `manifest.md`；
  - 工程/KOL 实证文：落原文快照 MD + `.card.md`（写清 scope、量化数据、失败与局限、独立讨论/代码链接、证据天花板）；
  - 开源项目：pin commit 只读读码 + `card.md` + `code-map.md` + `digest.md` + 登记 `00_src/open-source/README.md`。
- [ ] **顺流更新 `10_topics/` → `conclusions.md` → `THESIS.md`**：
  - 先写对应派 `sources.md` / `claims.md` / 子主题 `mechanism.md`，跨派或改变交付物判断时更新 `conclusions.md`（升级已有脆弱 E 或慎立新 E）与 `evidence-anchors.md` / `execution-forms.md` / `objects.md`。
- [ ] **精准回刷受影响交付物（严守品控五条）**：
  - 仅更新判断、定档、边界、probation 状态或证据数量发生实质变化的 `20_deliverables/{01,02,03,10}` 章节与对应 SVG；
  - 严禁贴补丁横幅叠僵尸正文；任何修改过的 SVG 必须经 `rsvg-convert` 实渲目视核验零裁切、零重叠，且维持各份主章内码 `< 2.0/1k` 与分份 SVG 100% 自包含；
  - 严守 `10-production-landscape` 实证纯度（仅纯企业生产实证可进 `10`，学术基准与开发工具只进 `01/02/03`）。

### Phase 5｜全仓收口验收与归档
- [ ] 输出完整审计留痕 `meta/records/audits/2026-11-28-source-quality-audit.md`（逐条记录：清退/降级源与受影响 E/L、转正 `probation` 源、新入库顶级源及其信源/证据双过门依据、被拒候选及拒因）。
- [ ] 同步更新 [meta/status/state.md](../../../status/state.md)（全部计数、probation 清单、目标表）与 [meta/status/state-log.md](../../../status/state-log.md)。
- [ ] 运行 `python3 meta/tools/check_repo.py` 直至 **Exit 0（0 errors / 0 warnings）**，核对 `git status` 与 `git diff --stat` 无临时垃圾或越界修改。
- [ ] 将本计划改为 `plan_status: completed` 并归档至 `meta/archive/2026-11/plans/`，同步更新 [meta/plans/README.md](../../../plans/README.md)。

---

## 完成验收判据（全部满足才算收口）

1. **零违规噪声源**：`00_src/` 中不再存在“0 实验纯概念”或“无外部采用的 AI 刷提交壳项目”或“非顶会 0 信号纯模拟单腿源”；全部剩余 `probation` 源均完成截至 2026-11-28 的独立信号复核并留痕。
2. **中游零旧错、零过时横幅**：`THESIS.md`、`10_topics/re-01-constraint/claims.md`、`10_topics/README.md`、`00_src/README.md` 及核心子主题页与 `conclusions.md` 100% 同频；`evidence-anchors.md` 覆盖全部现役承重 E。
3. **高信噪比补源落地**：成功入库一批（目标 4–8 个，宁缺毋滥）来自顶级研究机构 / 一线 AI coding agent 实战团体 / 高信誉技术 KOL 的一手硬证据源，显著降低 `E-12` / `E-18` 等承重墙的单腿脆弱性或补齐 coding agent harness 视角；且每一张新卡都带清晰的双维度防噪证据与限定边界。
4. **交付物同步且品控不回退**：受上游变动影响的 `20_deliverables/` 章节与 SVG 全量同步，`rsvg-convert` 实渲目视零瑕疵，主章内码全线 `< 2.0/1k`，`10` 实证纯度未受污染。
5. **机检全绿**：`python3 meta/tools/check_repo.py` 退出码 `0`（**0 errors / 0 warnings**），审计报告与 `state.md` 完整收口。
