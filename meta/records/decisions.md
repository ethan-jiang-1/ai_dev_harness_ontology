# 裁决与授权登记（D-xx）

> **改判与规则归 owner**：对已有结论的改判、证据等级、例外与规则的实质变更由人（owner）裁决或明确授权；agent 按既有证据门槛新增/修订 L/E，并执行已授权范围内的结构、账本、门禁与表述同步。新裁决只追加、不覆盖；推翻旧裁决时新增一行并注明取代对象。
> 本页登记**授权与裁决**，不代替各文件的待办；未决事项在 [meta/status/open-items.md](../status/open-items.md)。

| ID | 主题 | 裁决者 | 日期 | 摘要与范围 | 依据 / 详录 | 可覆写 |
|---|---|---|---|---|---|---|
| **D-01** | fresh-agent 审计修复 + 借鉴 `ai_dev_sdlc_eval` 治理框架 | 用户（owner） | 2026-12-17 | 授权：(a) 修复 2026-12-17 fresh-agent 评估发现的不一致（撤回源残留、state/objects/README 计数、HN signal 卡身份、过期指针、权威链冲突等）；(b) 借鉴 `/Users/bowhead/ai_dev_sdlc_eval/` 的治理结构/纪律/流程/编码，迁移结构但不改本仓研究结论与证据等级（红线见计划）。据此 agent 完成 E-15 活引用清理、计数校正、HN signal 留痕规则 [CHARTER §5 EX-02](../../CHARTER.md#5-唯一例外)、权威链统一与 Check 19 以来的门禁加固 | [2026-12-17 框架迁移与审计修复推进计划](../archive/2026-12/plans/2026-12-17-absorb-sdlc-eval-governance.md)；修复提交 `16b5f4b` | owner 可覆写；搬移/新例外可按后续复核关闭 |
| **D-02** | `EX-02`（HN signal 留痕卡）按现有内容保留 | 用户（owner）（D-01 授权） | 2026-12-17 | `00_src/production/hn-netflix-ontology-observability/` 保留 1 张 `admission: signal` 的社区讨论留痕卡；只作外部线索/provenance，不计 admitted/probation，不撑 E/L/交付物；与 `00_src/manifest.md`、`meta/status/state.md` 的 signal 口径一致 | [CHARTER §5 EX-02](../../CHARTER.md#5-唯一例外)；[HN 卡](../../00_src/production/hn-netflix-ontology-observability/hn-netflix-ontology-observability.card.md) | 2027-06-30 前复核，可关闭或删除 |
| **D-03** | Harness 质量整改与评分提升 | 用户（owner） | 2026-12-17 | 授权按 2026-12-17 五视角评估，修复**所有本仓可自主处理的差距**：质量测量复算、条件传播、D8/D9、03 定位、来源独立性重裁、check/流程缺陷、产品化与复评；外部真人冷读、真实 pilot、许可/署名由 owner/外部完成，不代签 | [2026-12-17 质量评估基线](../records/workpapers/2026-12-17-harness-quality-review.md)；[整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md) | owner 可覆写 |
| **D-04** | probation 观察期统一起算时钟 | 用户（owner）（D-03 授权） | 2026-12-17 | 统一为**首次准入（gate_checked）起 6 个月**，不按首次发表、不因后续复核重置；同步 CHARTER §4.4.3、staleness、10交付物的 Snowflake/Sigma/Apple Glyph 到期日（统一 2027-05-11） | [整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md)；[open-items](../status/open-items.md) 关闭 D9 | owner 可覆写 |
| **D-05** | 03 的效应量边界 | 用户（owner）（D-03 授权） | 2026-12-17 | 03 是机制参考：可引用上游效应量作为带条件的机制证据/反例，**不做跨位置效应量综合/效果承诺**；撤回源只留机制与历史注，W 表可留数追溯但不得当现役证据 | [03 SCOPE](../../20_deliverables/03-mechanism-reference/SCOPE.md)；[整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md) | owner 可覆写 |
| **D-06** | 质量修复中的分类与价目纠偏 | 用户（owner）（D-03 授权） | 2026-12-17 | 按评估纠正内部不一致：03 覆盖矩阵 memory 由 `●` 降为 `◐`（仅改状态/对齐，非硬阻断）；10 统一 A 类定义与五平台集合；BCH 合同改为三警队合计、SEC `$1.14M` 改为当前 obligation 并补官方链接；这些是分类/归属纠偏，不改研究问题与主体结论 | [整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md)；[质量评估基线](../records/workpapers/2026-12-17-harness-quality-review.md) | owner 可覆写 |
| **D-07** | 工程类来源 G3 独立信号重裁 + probation 首次准入可审计 | 用户（owner）（D-03 授权） | 2026-12-17 | 3 张 engineering 卡（MartinFowler / Anthropic / Stripe）G3 只到单信号或同源信号，按 Q3 从 `admitted` 降为 `admitted (probation)`（2027-05-28 到期）；所有 18 个 probation 卡补不可变 `first_admitted` 字段，按首准入日保持 2026-11-11/14/28/29 的到期时钟；不改变 E-42/E-43 方向，只保留并加窄限定 | [跨线轮](../../10_topics/_rounds/2026-12-17-quality-review/README.md)；[整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md) | owner 可覆写；到期前须补第二独立信号 |
| **D-08** | D9 观察期时钟字段澄清 | 用户（owner）（D-03 授权） | 2026-12-17 | D-04 的“首次准入”在卡片上以不可变 `first_admitted` 落地；`gate_checked` 仅表示最后一次过门日，不重置 6 个月。同步 CHARTER §4.4.3、staleness 与卡片；到期日不变（2027-05-11/14/28/29） | [跨线轮](../../10_topics/_rounds/2026-12-17-quality-review/README.md)；[整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md) | owner 可覆写 |
| **D-09** | G3 例外：三张工程卡保留 probation | 用户（owner）（D-03 授权） | 2026-12-17 | MartinFowler / Anthropic / Stripe 三卡在 CHARTER §4.4.3 下缺少 I1–I3 信号；依 Q3 的单信号窗口，owner 记录一次性例外，允许它们在 2027-05-28 前保持 `admitted (probation)`，不得计作跨组织独立证据；到期补不到第二信号即降 `signal`。不改 CHARTER 正文，也不扩大到其他公司例外卡 | [跨线轮](../../10_topics/_rounds/2026-12-17-quality-review/README.md)；[整改计划](../archive/2026-12/plans/2026-12-17-harness-quality-uplift.md) | owner 可覆写；2027-05-28 复核 |

## 仍在排队等裁决的事项

所有未决项详见 [meta/status/open-items.md](../status/open-items.md)。本页不重复列待办。
