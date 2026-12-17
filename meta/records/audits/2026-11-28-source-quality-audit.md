---
status: draft
type: source-quality-audit
updated: 2026-11-28
scope: 上游 61 源信噪比审计、3 源清退 tombstone、13 个 probation 复核、7 个高信噪比新源入库与 src 六条认知 lane（ADR 0018）升级留痕
---

# 2026-11-28 · 上游源头信噪比清洗与高信号补源审计（Tombstone）

> **依据**：升级后的 [CHARTER §4 二维防噪门（信源公信力 × 硬证据载体）](../../../CHARTER.md#4-素材准入material-gate) 与已归档的 [上游提质推进计划](../../archive/2026-11/plans/2026-11-28-upstream-quality-and-high-signal-search-plan.md)。本页作为 2026-11-28 清退源的永久 tombstone 与全量审计留痕；现行禁引黑名单以 [excluded-sources.md](../../rules/excluded-sources.md) 为唯一权威。

## 1. 清退 / 移出源（3 个：2 篇论文 + 1 个开源项目）

| 来源 | 原准入 | 裁决 | 移出理由（对照 CHARTER §4） | 受影响判断与处置 |
|---|---|---|---|---|
| <a id="src-2610-06255"></a>`2610.06255` Controlled Variation Space | `admitted (probation)` | **excluded**（降 `signal` 线索） | 正文明确声明 **Conceptual Only / 0 实证基准实验**，直接违背 CHARTER §4.4(3)（probation 须带真实可执行评估，严禁纯概念文） | 从 `E-41` 撤除概念包络活证据锚；`E-41` 由 `oxigraph` + `SLB` + `altk-evolve` 保留活跃；`04/determinism` 同步回写 |
| <a id="src-2610-36570"></a>`2610.36570` CASEL | `admitted (probation)` | **excluded**（降 `signal` 线索） | 区域非顶会（CBASE 2026，非 I1）+ **纯 20-seed 合成模拟** + `2026-11-28` 实查仍 `0` 独立引用/无外部采用 + 单腿撑 `E-15`，违背 §4.4(3) 严禁非顶会纯模拟单腿锚定跨组织 E | **`E-15` 正式撤回（`withdrawn`）**；对应 `re-01-constraint` / `re-06-measure` 局部 L 标 `withdrawn`；护栏开销–可靠性实证改由 `E-34`/`E-39`/`E-40` 与新入 `E-42`（MartinFowler 实测）独立承接 |
| <a id="src-oss-open-ontologies"></a>`fabio-rovai/open-ontologies` | `admitted` | **excluded** | 单人主导（配套论文 `2605.09184` 早于 2026-06-01），`680/1,080` 提交来自 `claude` AI 账号，截至 `2026-11-28` 无独立外部企业/项目生产采用证据（消除与 `deeplethe/utopia` 双标） | 从 `E-20`、[`execution-forms`](../../../10_topics/execution-forms.md) 与 `02` R10 移除；离线 SHACL CI 由 `pySHACL` + `TopQuadrant/shacl` + `oxigraph` 独立承接 |

## 2. 留存 13 个 `probation` 源复核结果（`gate_checked: 2026-11-28`）

| 源 | 机构 / Venue | 2026-11-28 独立信号复核 | 裁决与窗口 |
|---|---|---|---|
| `2610.01618` Agents Are Systems | TUM + Helmholtz + Inria + CNRS（Cordelia Schmid / Zeynep Akata） | Semantic Scholar 核得 **`cited_by=1 (inf=1)`** + 官方仓；尚未满 10 引或顶会录用 | 保留 `admitted (probation)`（至 2027-05-11）；与新源 `E-42` 形成 coding-agent eval 交叉支撑 |
| `2610.11768` Narrow and Deep | KIER + UST（真实工厂 9 任务试验台） | 实查仍缺独立第二信号；**风险已缓解**：本轮引入 `2606.03145`（SFU + 清华）为 `E-12` 补齐独立数据库域第二实证锚 | 保留 `admitted (probation)`（至 2027-05-11） |
| `2607.28082` GGC | NTU + A*STAR | S2 核得 `cited_by=0`；无公开代码 | 保留 `admitted (probation)`（至 2027-05-11，到期无二信号即退场） |
| `2608.07530` NL2SHACL-Bench | **ISWC 2026 Resources Track (I1)**，TUM | 已有公开框架与数据集；待独立外部引用/采用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `2609.12002` Trust LLM Judges | Microsoft + MIT（4 基准 × 36 组互评） | 强机构实证；待顶会录用/独立引用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `2610.00037` Guarded Commits | MPI-SWS + MIT CSAIL + Purdue | 顶级数据库/系统三机构；待顶会/开源/引用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `2610.20959` Same Context | USC + Oracle AI + UPenn（Dan Roth） | 7 模型 × 5 基准 1,514 题；待顶会/引用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `2611.06662` GraphRail | SNU + Korea Univ | 多框架三基准；待顶会/代码/引用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `acl-2026-hrkg-hd` | **ACL 2026 Findings (I1)** | S2 核得 `cited_by=0`，待代码/外部引用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `emnlp-2026-indusspec-kg` | **EMNLP 2026 Main (I1)** | S2 核得 `cited_by=0`，已核 GitHub 公开仓 | 保留 `admitted (probation)`（至 2027-05-14） |
| `agenttoolkit-altk-evolve` | IBM Research ALTK（PyPI v1.8.0，9 贡献者） | 已有 Claude Code / Codex 集成；待独立外部组织生产采用 | 保留 `admitted (probation)`（至 2027-05-14） |
| `snowflake-context-layer-2026` | Snowflake 内部（5,600 人 / 320k 查询） | 待第三方独立工程复核 | 保留 `admitted (probation)`（至 2027-02-17） |
| `sigma-semantic-layer-2026` | Sigma + dbt Labs（2,883 模型 / 6 region） | 待 dbt/Sigma 生态外第三方独立印证 | 保留 `admitted (probation)`（至 2027-04-27） |

## 3. 本轮新入库高信噪比源（7 个：3 论文 + 3 一线工程/KOL 卡 + 1 开源实现）

| # | Lane | 源 | 信源层背书 | 硬证据载体 | 准入 | 改变的仓内判断 |
|---|---|---|---|---|---|---|
| 1 | `00_src/engineering/` | `martinfowler-are-harnesses-worth-the-cost-2026` | MartinFowler.com / Naresh Jain（2026-10-13）+ HN/Reddit 讨论 | 10 次 × 2 模型 × 178 项独立验收测试量化对照（token/耗时/费用） | `admitted`（§4.4.4） | 补齐 AI coding agent 行为 harness 成本–可靠性翻转实证，入 **`E-42`** |
| 2 | `00_src/engineering/` | `anthropic-components-of-agent-memory-2026` | Anthropic Engineering / Lance Martin（2026-11-06）+ HN/Reddit 讨论 | CL-Bench 1.0 + Pokémon Red 10k 步 + Stainless ~350k 文件真实库 + Harvey LAB + Claude Code 200 行/25KB 生产架构 | `admitted`（§4.4.4） | 确立常驻索引上限、Dreaming 轨迹真值纠错、Wiki+检索协同条件与单写者逐字归档，入 **`E-43`** |
| 3 | `00_src/engineering/` | `stripe-integration-evals-2026` | Stripe Engineering（2026-11-19）+ 开源评测框架 `github.com/stripe/forge` | 69 公开真实集成场景 × 14 模型×harness × 3,864 次受控运行；揭露均分 `78.1%` vs 严苛通过 `29.4%` 悬崖与跨模型插件调用量分歧（`+53%/+80%` vs `-26%`） | `admitted`（§4.4.4） | 补齐真实工程 API 集成严苛通过率悬崖与跨模型分化实证，入 **`E-42`** |
| 4 | `00_src/papers/` | `2606.15828-agents-md-smells` | **IEEE SCAM 2026 Research Track (I1)** + UFMG/IFMG（Marco Tulio Valente，I2） | 100 个流行开源仓 `AGENTS.md`/`CLAUDE.md` 实证挖掘 + 人工误报核验 + Zenodo 数据包（I5） | `admitted` | 证实 91/100 配置文件含异味、62% 存在 `Lint Leakage`，入 **`E-42`** |
| 5 | `00_src/papers/` | `2606.07297-swe-explore` | SJTU + CUHK + UIUC + Xinjiang Univ（I2） | 848 题 / 203 仓 / 10 语言公开基准 `SWE-Explore-Bench`（I5）+ 缺证据 vs 噪声降解曲线 | `admitted` | 揭示 coding agent 文件命中 64–68% 但行召回仅 14–19%，`CtxEff` 相关 `r=+0.950`，入 **`E-42`** |
| 6 | `00_src/papers/` | `2606.03145-text2sql-friendly-logical-design` | Simon Fraser Univ + 清华大学（Jiannan Wang DB 组，I2） | BIRD-Union（1,534 题）+ Spider-Union（1,004 题）× 4 管线 × 3 骨干 × 7 算子组合消融 | `admitted (probation)` | 为 **`E-12`**（薄语义层/重命名+逻辑视图先起量）提供独立数据库域第二实证锚 |
| 7 | `00_src/open-source/` | `fluree-db` | Fluree 企业级 RDF/JSON-LD 图库（14 贡献者/年、`v4.2.9`、`2026-11-23`） | pin `9c67894264` 126 个 Rust 策略/SHACL 文件源码核对 + W3C SHACL 套件 | `admitted` | **闭合 `E-23` 单实现空白**，确立内核级 Deny-Overrides + `$value` 宾语过滤对照 `trustgraph`（注 `BUSL-1.1` 与 `is_schema_flake` 边界） |

## 3.1 上游结构升级：`00_src/` 六条认知 Lane 与 `00_src/AGENTS.md` 质量门禁

参照姊妹仓（`ai_dev_harness_security/src`）的认知分流实践，本轮同步落地 **[ADR 0018](../../adr/0018-src-epistemic-lanes.md)**：

1. **拆解原 `src/web/` 杂物桶为四条独立认知 lane**：`standards/`（11 份 N 层标准）、`production/`（6 份企业生产案例）、`engineering/`（3 份一线编码代理/harness 实证博客，设独立红牌表）与 `conferences/`（2 份非 arXiv 顶会论文），与 `papers/`（26 篇）和 `open-source/`（17 项目）共同组成 **6 条 lane / 65 份在库材料**，统一登记在 [`00_src/manifest.md`](../../../00_src/manifest.md)。
2. **增设 [`00_src/AGENTS.md`](../../../00_src/AGENTS.md) 局部操作门禁**：明确裁决顺序、Q1–Q4 高质量源定义、四张即刻拒入反噪声红牌、6 条 lane 路由表与改后四步收口，并保持 `meta/tools/check_repo.py` 全量扫描全部 6 条 lane。

## 4. 本轮被防噪门拦下的典型候选（未入 `00_src/`）

| 候选 | 拦截原因 | 处置 |
|---|---|---|
| `2602.11988` Evaluating AGENTS.md（ETH Zurich） | G1 过期（2026-02 < 2026-06-01） | 不入 `00_src/` |
| `2603.00822` ContextCov（UW 单作者） | G1 过期（2026-02-28）+ 单作者 | 不入 `00_src/` |
| `2607.16200` agrepl（Deterministic Replay） | G1 过期（arXiv 首交 2026-04-30）+ 单作者 | 不入 `00_src/` |
| `2602.07150` On Randomness / `2603.01896` Agentic Code Reasoning | G1 过期（2026-02 / 2026-03） | 不入 `00_src/` |
| Anthropic 5 篇早期工程文（`claude-code-auto-mode` 03-25 / `harness-design-long-running-apps` 03-24 / `managed-agents` 04-08 / `demystifying-evals` 01-09 / `sandboxing` 2025-10） | G1 过期（全部早于 2026-06-01） | 不入 `00_src/` |
| `Cursor Agent SDK`（2026-10-20）/ `LangSmith Coding Agents ROI`（2026-11-18）/ `LangChain Agent Governance`（2026-11-19） | 命中工程博客红牌 #1（产品发布/无受控对照实验） | 拒入 `00_src/engineering/` |
| `mu-semtech/sparql-parser` & `mu-authorization` | G1 过期（`last_push` 2026-05-29 / 2024-05-06 < 2026-06-01） | 不入 `00_src/` |
| `2609.00006` Harness Engineering（Wavestone AI Lab） | 咨询公司背景、缺顶会背书与独立引用验证 | 仅记 `re-03-knowledge/frontier.md` `signal` |
| `2606.05634` GATE（SNU）/ `2609.15779` EvoOntology（RUC）/ `2611.29916`（UVic） | 单机构预印本，尚无 I1 顶会录用或外部独立采用 | 记对应派 `frontier.md` `signal` |
| `2606.22737` GroundEval / `Silent Regressions`（NeurIPS Workshop） | 单作者预印本或单作者 Workshop | 记 `re-02-judgment/frontier.md` `signal` |
