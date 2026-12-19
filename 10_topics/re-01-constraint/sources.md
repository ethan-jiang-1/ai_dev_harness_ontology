---
status: draft
updated: 2026-12-19
---

# 01 约束派 · 证据源

> **三层读法**：N（规范性）见 [规范主干](../trunk.md)；本表是 I（资料性）/ S（线索）。定义性表述只引 N；效应只引 I；S 只进 `frontier.md`。


| 来源（digest） | 类型 | 阅读 | 支撑 | 备注 |
|---|---|---|---|---|
| [POLAR digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082) | preprint | 精读 | 01-L1, 01-L2, 01-L6, 01-L7 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082)（provenance）；T1-only ≈ blanket veto；false-veto 未测；retail 回退不能归因误拦（已撤回） |
| [Commit Boundary digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407) | preprint | 精读 | 01-L13 / 01-L14 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407)（provenance）；概念架构，无实现；未升 E；**不要挂 E-05**（E-05 = FIRME）（已撤回） |
| [OntoAct digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-21983) | preprint | 精读 | 01-L3 / 01-L11 / 01-L12 / 01-L15 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-21983)（provenance）；三值条件 + 假设 revision；Tacit-FLE 三个规模；elimination 上 IfR 匹配/超过（已撤回） |
| [多 agent 差分诊断 digest](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36325) | preprint | 精读 | 01-L3 / 01-L15 | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-36325)（provenance）；Q4DX 单基准；curated KG 未覆盖诊断恒 0（已撤回） |
| [CASEL digest（已移出）](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570) | paper（已移出） | 精读 | 原 01-L4/L5/L8/L9/L10（已撤回） | [tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)；2026-11-28 审计因非顶会纯合成模拟且 0 引用移出 `00_src/` |
| [Same Operation, Different Permission digest（已移出）](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-16838) | preprint | 精读 | —（原 E-04 边界，已移出） | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-16838)（tombstone）；同操作/不同权限 guardrail 评测；无本体、非 commit gate；不升 E |
| [What Can Be Enforced? digest（已移出）](../../meta/records/audits/2026-11-11-source-purge.md#src-2607-22868) | preprint | 精读 | —（原 E-04 边界，已移出） | [card](../../meta/records/audits/2026-11-11-source-purge.md#src-2607-22868)（tombstone）；false-block/miss 前沿 + conformal 校准；无本体；不升 E |
| [trustgraph digest](../../00_src/open-source/trustgraph-ai-trustgraph/digest.md) | open-source | 已读代码 | 01-L13 / 01-L18 / commit-gate F5 | [card](../../00_src/open-source/trustgraph-ai-trustgraph/card.md)（provenance）；读路径 SHACL-AF 策略过滤，31 条单测已跑；写路径 commit gate 未定位（已撤回） |
| [Glyph digest](../../00_src/papers/2609.10430-glyph/digest.md) | preprint | 精读 | 01-L16 / 01-L17 | [card](../../00_src/papers/2609.10430-glyph/card.md)（provenance）；Apple 单企业；标签层，不产策略/不执行；NDCG/MAP 是检索指标、生产接受率对 FN 盲 |
| [OPA digest](../../00_src/open-source/open-policy-agent-opa/digest.md) | open-source | 已读代码 | 01-L16（策略层候选） | [card](../../00_src/open-source/open-policy-agent-opa/card.md)（provenance）；Rego/decision API/bundle/logs；不解析 OWL/SHACL；不消费 Glyph 标签；未与 trustgraph 集成 |
| [SafeMCP digest](../../00_src/papers/2606.01991-safemcp/digest.md) | paper | 精读 | 01-L20, E-40 | [card](../../00_src/papers/2606.01991-safemcp/card.md)（provenance）；ACL 2026 Long Main（admitted）；`Qwen3-8B` 学习型世界模型动态 MCP `tools/list` 裁剪；-38.0% 总开销但 Claude-3.5 效用 -12pp（`execution_form: none`） |
| [Formal RV Agents digest](../../00_src/papers/2610.09793-formal-rv-agents/digest.md) | paper | 精读 | 01-L21, 01-L22, E-34 | [card](../../00_src/papers/2610.09793-formal-rv-agents/card.md)（provenance）；ACM CCS '26 Workshop（admitted）；时序 RV 引擎（>50% 拦截）+ 因果绑定消除 94–99% 间接注入绕过 |
| [Refusal Transfer digest](../../00_src/papers/2610.28982-refusal-transfer/digest.md) | paper | 精读 | 01-L23, E-35 | [card](../../00_src/papers/2610.28982-refusal-transfer/card.md)（provenance）；NeurIPS 2026（admitted）；工具模式下拒答失效 9.8–65.7%，提示/表征调控毁掉 82–90% 良性调用 |
| [cedar-for-agents digest](../../00_src/open-source/cedar-policy-cedar-for-agents/digest.md) | open-source | 已读代码 | 01-L24, E-34, E-35 | [card](../../00_src/open-source/cedar-policy-cedar-for-agents/card.md)（provenance）；CNCF Cedar MCP Schema 编译 + Default-Deny + SMT 策略对比；离线未跑 `cargo test` |
| [KAIROS digest](../../00_src/papers/2610.18457-kairos/digest.md) | preprint | 精读 | 01-L25, E-39 | [card](../../00_src/papers/2610.18457-kairos/card.md)（provenance）；`admitted`（Lübeck+UCL+MBZUAI + `UzL-ITS/Kairos`）；隔离边界确定性分流（83%/72%）+ 投机暂扣（AgentDojo ASR 47.0%→2.7%，多暂扣 ≥2 效用跌 90%→62%） |
| [Guarded Commits digest](../../00_src/papers/2610.00037-guarded-commits/digest.md) | preprint (probation) | 精读 | 01-L26, E-39 | [card](../../00_src/papers/2610.00037-guarded-commits/card.md)（provenance）；MPI-SWS+MIT+Purdue；只追加决议账本 + 凭证隔离适配器；271k 轨迹重放一致、原生凭证 proof 0%、W-Tran 旁路分歧 10.6% |
| [StepSafe digest](../../00_src/papers/2610.20960-stepsafe/digest.md) | preprint | 精读 | 01-L27, E-40 | [card](../../00_src/papers/2610.20960-stepsafe/card.md)（provenance）；`admitted`（Yale+NetApp + `carriegu0818/StepSafe`）；ASPO 三态（CONTINUE/ASK/STOP）4B/8B J=53.0/54.4、精准卡 `h` 29.3%、仍留 21.7% ASR |
| [openfga digest](../../00_src/open-source/openfga-openfga/digest.md) | open-source | 已读代码 | 01-L28, policy F2 | [card](../../00_src/open-source/openfga-openfga/card.md)（provenance）；`admitted` CNCF ReBAC（6,142★）；TypeSystem 1.1/1.2 + `ResolveCheck` + `v2Check` 静默回退；不消费 OWL/SHACL；未跑 `go test` |
| [oxigraph digest](../../00_src/open-source/oxigraph-oxigraph/digest.md) | open-source | 已读代码 | 03/01/04 参照 | [card](../../00_src/open-source/oxigraph-oxigraph/card.md)（provenance）；`admitted`（2,043★）；`Store::snapshot()` + ACID `start_transaction()/commit()` + HTTP `read_only`；无细粒度写前语义授权 |
| [fluree/db digest](../../00_src/open-source/fluree-db/digest.md) | open-source (`BUSL-1.1`) | 已读代码 | 01-L29, E-20, E-23 | [card](../../00_src/open-source/fluree-db/card.md)（provenance）；`admitted`（v4.2.9, pin `9c67894264`）；Rust 内核级 per-flake Deny-Overrides（绑 subject/object/op/identity，fail-closed）+ W3C SHACL；`is_schema_flake` 读路径默认放行，未跑 `cargo test` |
| [Cordon digest](../../00_src/papers/2606.17573-cordon-semantic-transactions/digest.md) | paper (EuroSys 2027) | 精读 | 01-L30, E-39 | [card](../../00_src/papers/2606.17573-cordon-semantic-transactions/card.md)（provenance）；`admitted`（EuroSys '27 + 清华/上交/人大/AetherHeart 4 机构）；任务级语义事务（派生血缘 + Shadow-State 4.17ms 零残留回滚 + Effect Outbox）；45/45 提交前拦截 vs 14/45 适配器；未开源代码 |
| [Coding Agent Harness Anatomy digest](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/digest.md) | preprint (`admitted`) | 精读 | 01 生态参照（`syntax-aware` 授权 / OS 沙盒） | [card](../../00_src/papers/2609.00006-coding-agent-harness-anatomy/card.md)（provenance）；2026-04→07 季度 diff 证实行为策略从 prompt 散文迁入结构化配置；`Claude Code` 项为 2026-03 流传快照 |
| [A2A Boundary Failures digest](../../00_src/papers/2610.19342-a2a-boundary-failures/digest.md) | preprint (`probation`) | 精读 | 01/access-control 边界尺子 | [card](../../00_src/papers/2610.19342-a2a-boundary-failures/card.md)（provenance）；跨委托人私有状态隔离下的 `C2/C4/C6` 边界故障（主归 06） |

> **本派没有 Commit Boundary 的 E-xx**：`01-L13（已撤回）/01-L14（已撤回）` 只在派内使用。`conclusions` 的 E-05 是 FIRME；Commit Boundary digest 的 `claims: [E-05]` 与 §8 的 E-05 回链都是错挂，**2026-11-09 已回改**（`claims: []`，§8 改为“不挂 E-xx”）。
>
> **数字口径**：01-L11（已撤回） 用 OntoAct digest 的 78.6/83.3/90.0%（IfR 64.3/66.7/65.0%）、SI `1.6–2.4`；`conclusions` 的 E-16 与 01-L11（已撤回）/L15 均已随 2026-11-11 撤源撤回，此处仅作历史校准注记。CASEL 主表是 `τ̂=∞`，不要把 7.02% 当阈值开启后的结果。

## 策略层来源（2026-11-10）

> 标准已入材料卡（`00_src/standards/`），其中 W3C SHACL/SHACL-AF/OWL 2/ODRL/XACML/ODCS 已升 `精读`，GB/T 仍为摘要级（条款未逐字核标 `待核`）。**没有 digest 不算论文入库**，标准按材料卡算。

| 来源 | 类型 | 支撑 | 状态 | 待核 |
|---|---|---|---|---|
| [GB/T 43697-2024 数据分类分级规则](../../00_src/standards/gbt-43697/gbt-43697.card.md) | 标准（CN） | policy F3；04 C.2 level | 已入库（材料卡） | 条款号；一般数据是否再分级；级别→处置接口 |
| [GB/T 35273-2020 个人信息安全规范](../../00_src/standards/gbt-35273/gbt-35273.card.md) | 标准（CN） | policy F3；PII 类别 | 已入库（材料卡） | 条款；个人敏感信息清单；是否给授权判定 |
| [W3C ODRL 2.2](../../00_src/standards/w3c-odrl-2.2/w3c-odrl-2.2.card.md) | 标准（W3C） | policy F2；冲突/义务 | 已入库（材料卡） | §2.10 默认冲突策略；审计/decision log |
| [OASIS XACML 3.0](../../00_src/standards/oasis-xacml-3.0/oasis-xacml-3.0.card.md) | 标准（OASIS） | policy F2；合并算法/obligation | 已入库（材料卡） | obligation 能否挂 Deny；版本匹配 |
| Apache Atlas | OSS（US） | policy F1；标签传播 | 待入库 | 分类版本；是否含 enforcement |
| Apache Ranger | OSS（US） | policy F1/F2；tag policy/audit | 待入库 | deny/priority 默认；审计字段 |
| [OpenFGA](../../00_src/open-source/openfga-openfga/digest.md) | OSS（CNCF） | policy F2 / 01-L28；ReBAC/version | 已入库（已读代码） | 延迟/QPS 与自定义映射工具（`go test` 未测） |

> 链接与摘要见 [policy/frontier](./policy/frontier.md)；入库后补 `card.md` / `digest.md`，再回写本表。
