---
plan_status: completed
updated: 2026-11-28
scope: Wave-2 高影响补强（evidence / checker / commit-gate / policy / determinism + 4 开源代码审计）
---

# Wave-2 推进计划：补齐 Evidence、Commit-Gate、Checker 与 Determinism 真实证据

> **归档注记（2026-11-28）**：本计划 WP1–WP4 已于 `3aad885` 完成入库与上游综合，WP5 账本闭环与归档于本轮 Phase 0 补齐。
> **目标**：延续已归档的[内容补强计划](./2026-11-14-content-gap-closure-plan.md)，集中消灭全仓最尖锐的四个能力/主题缺口——`re-02-judgment/evidence`（R4，原 0 篇）、`re-02-judgment/checker`（R5，缺 KG 幻觉检测与第二 SHACL 引擎对照）、`re-01-constraint/commit-gate` & `policy`（R9 + ReBAC 图策略实现）、`re-04-state/determinism`（薄页 0 篇）——同步补强 `re-01-constraint/action-gate` 的步级干预时机边界，并顺流完成 `00_src/ → 10_topics/ → conclusions/ → 20_deliverables/{01,02,03}` 回写（`10-production-landscape` 保持企业生产实证纯度，不混入学术论文与开发库）。

## 1. 准入门控筛选（CHARTER §4 G1–G5 实查结果）

### 1.1 不入库清单（记入对应 `frontier.md`，遵守 G1 刚性门槛）

| 候选 | 原因 | 记入落点 |
|---|---|---|
| `AgentHallu`（2601.06818 / EMNLP 2026 Main） | arXiv 首公开 `2026-01-11 < 2026-06-01`，触犯 G1 首公开窗口 | `10_topics/re-06-measure/failure-attribution/frontier.md` |
| `LUCID`（2606.19351 / Findings EMNLP 2026） | arXiv 首公开 `2026-04-27 < 2026-06-01`，触犯 G1 首公开窗口 | `10_topics/re-02-judgment/checker/frontier.md` |
| `ResearchQA`（2607.11074） | PDF 首页标注 `May 4, 2026 < 2026-06-01` 且单商业公司 Khoj | `10_topics/re-02-judgment/evidence/frontier.md` |
| `EG-VAR`（2607.12650 / ICML TAIGR Workshop） | 单作者（Junyu Ren）且仅 Workshop，G3 暂单信号且 `I1–I3` 不足，记前沿观察 | `10_topics/re-02-judgment/evidence/frontier.md` |

### 1.2 本批入库目标（7 篇论文 + 4 开源项目，全过 G1–G5）

| # | 类别 | ID / 仓库 | 归位 | 准入级别与信号依据 | 解决的缺口 |
|---|---|---|---|---|---|
| P1 | arXiv 论文 | `2606.16603` **VeriGraph** | `re-02-judgment/evidence` | `admitted`：`I3` 独立第三方引用（*Every Number Has a Receipt*）+ `I5` `RUC-NLPIR/VeriGraph` | 计算与语义证据异构 DAG、R4 证据接地 |
| P2 | arXiv 论文 | `2611.06662` **GraphRail** | `re-02-judgment/evidence`（+`checker`） | `admitted (probation)`：`I2` 首尔大学 + 高丽大学跨机构 + 3 多跳 QA 基准 | 非 LLM 裁判三轴（`Q↔D`/`Q↔T`/`D↔T`）步级图验证 |
| P3 | ACL Findings 论文（`src/web/`） | **HRKG-HD**（`2026.findings-acl.1673`） | `re-02-judgment/checker` | `admitted (probation)`：`I1` ACL 2026 Findings（July 2026，无早于 2026-06 arXiv） | 长文本 LHD 基准 + 超关系 KG 黑盒多跳幻觉检测（R5） |
| P4 | arXiv 论文 | `2610.18457` **Kairos** | `re-01-constraint/commit-gate`（+`action-gate`） | `admitted`：`I2` 吕贝克大学 + UCL（Cavallaro 组）+ `I5` `UzL-ITS/Kairos` 可运行沙箱与策略 | 系统边界**事务性暂缓/回滚与策略决策预言机**（写前阻断） |
| P5 | arXiv 论文 | `2610.00037` **Guarded Commits** | `re-01-constraint/commit-gate` | `admitted (probation)`：`I2` MPI-SWS + MIT CSAIL + Purdue 三机构顶组 `[cs.DB]` | R9 写路径审批账本、凭据隔离适配器与路径覆盖检验 |
| P6 | arXiv 论文 | `2610.06255` **Controlled Variation Space** | `re-04-state/determinism` | `admitted (probation)`：`I2` Findustrial GmbH（工业）+ 慕尼黑应用科学大学 `[cs.SE]` | `Deterministic Envelope` 固定状态投影与出口检查（消除 04/determinism 0 论文空白） |
| P7 | arXiv 论文 | `2610.20960` **StepSafe** | `re-01-constraint/action-gate` | `admitted`：`I2` Yale + NetApp + `I5` `carriegu0818/StepSafe` 与开源权重（5 基准） | 三态步级及时干预（`CONTINUE`/`ASK`/`STOP`），补足 E-34/E-35 时机维度 |
| O1 | 开源项目 | `openfga/openfga` | `re-01-constraint/policy` | `admitted`：CNCF 项目、`6,142★`、Apache-2.0、10+ 活跃贡献者、`2026-11-13` 提交 | 闭合 `policy/frontier` `OpenFGA` 队列；ReBAC 图模型真实求值（Check/Expand/ListObjects） |
| O2 | 开源项目 | `TopQuadrant/shacl` | `re-02-judgment/checker`（+`01/reasoning-gate`） | `admitted`：W3C SHACL 基于 Apache Jena 参考实现、`248★`、Apache-2.0、`2026-06-30` 提交 | 为 `checker`/R5/R10 提供独立于 `pySHACL` 的第二 SHACL/SHACL-AF/元校验引擎审计 |
| O3 | 开源项目 | `oxigraph/oxigraph` | `re-03-knowledge/querying`（+`01/commit-gate`） | `admitted`：Rust SPARQL 1.1/1.2 图存储、`2,043★`、PyPI/crates.io/npm 分发、`2026-11-11` 提交 | 真实 ACID 事务图存储、SPARQL Update 原地修改与快照可读路径 |
| O4 | 开源项目 | `AgentToolkit/altk-evolve` | `re-04-state/determinism`（+`memory`） | `admitted (probation)`：`138★`/19 forks/9 贡献者、Apache-2.0、PyPI `altk-evolve-core` v1.8.0、`2026-11-13` 活跃（配套 `2609.08832` 仅作方法对照引用并在 `frontier` 标明 IBM 单机构待审） | 真实代码中的「轨迹一致性分析器 + 准则提取与对账记忆写入」实现对照 |

## 2. 执行工作包（WP1–WP5）

- **WP1（4 开源 pin commit 只读源码审计）**：从 `/tmp/gap2_oss/` 对 O1–O4 精读核心执行路径至 `文件:符号`，写全 `card.md` / `code-map.md` / `digest.md`（含接线契约与未跑测试声明），登记 [00_src/open-source/README.md](../../../../00_src/open-source/README.md)。
- **WP2（7 篇论文转换与双锚消化）**：将 PDF 转为 `paper.md` / `references.md` / `appendix.md`（非 arXiv `HRKG-HD` 按规则落 `00_src/conferences/acl-2026-hrkg-hd/` 并在材料卡写全 §0–§8 结构），提取表/图精确数字、条件、局限与 `enabler`，更新 [00_src/papers/manifest.md](../../../../00_src/papers/manifest.md) 与 [00_src/README.md](../../../../00_src/README.md)。
- **WP3（派内 `10_topics/` 综合）**：更新 `re-01-constraint`（`commit-gate`/`policy`/`action-gate`）、`re-02-judgment`（`evidence`/`checker`）、`re-03-knowledge`（`querying`）、`re-04-state`（`determinism`/`memory`）与 `re-06-measure` 的 `sources.md` / `claims.md` / `frontier.md` / 子主题 `README.md`、`mechanism.md`、`findings.md`。
- **WP4（跨派 E 升级与 `20_deliverables/{01,02,03}` 回写）**：在 `10_topics/conclusions.md` 按需立新 E（`E-37..E-41`），同步更新 `evidence-anchors.md`、`execution-forms.md`、`seams.md`、`THESIS.md`；对照 `SCOPE.md` 严格评判 `01`/`02` 中的 `R4`/`R5`/`R9`/`#14`。
- **WP5（闭环归档与全仓自检）**：更新 `meta/status/state.md` 与 `state-log.md`，将本计划改 `plan_status: completed` 并移至 `meta/archive/2026-11/plans/`，运行 `python3 meta/tools/check_repo.py` 直至 `0 errors / 0 warnings`。

## 3. 验收判据

1. `00_src/papers/manifest.md` 新增 6 篇过门 arXiv 论文，`src/web/` 新增 1 张 ACL 2026 Findings 论文卡，`00_src/open-source/` 新增 4 个 pin commit 源码审计；每张新卡均满足 `G1–G5` 与黑名单零命中。
2. `re-02-judgment/evidence` 与 `re-04-state/determinism` 脱离「0 论文/空洞薄页」，`re-02-judgment/checker` 与 `re-01-constraint/commit-gate`、`policy` 获跨社区实证与第二独立代码实现。
3. 交付物 `01`/`02`/`03` 与上游 `10_topics/` 计数、证据等级、边界口径严格一致；`10-production-landscape` 未被学术/开发库内容污染。
4. `python3 meta/tools/check_repo.py` 退出码 `0`（`0 errors / 0 warnings`）。
