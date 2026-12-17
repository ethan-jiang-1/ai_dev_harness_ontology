---
status: draft
updated: 2026-11-28
supersedes: meta/adr/0003-subtopics-and-source-types.md (src/web bucket only)
---

# ADR 0018：将 `00_src/` 从格式三桶升级为六条认知分工 Lane（拆解 `src/web/`）

## 背景

原仓库 `00_src/` 按下载形态分 `papers/`、`open-source/`、`web/` 三桶（[ADR 0003](0003-subtopics-and-source-types.md)）。随着研究推进，原 `src/web/` 逐渐混入了四类证据角色、准入门槛与证据天花板完全不同的材料：

1. **规范性标准（N 层）**：W3C SHACL/OWL2/ODRL、OASIS XACML、ISO/IEC 21838、OMG Commons、ODCS、GB/T 43697/35273、Google OKF——只定词与合格性，绝不证明效果；
2. **企业生产案例（`10-production-landscape` 主池）**：中泰证券、Snowflake、Sigma、Netflix——单公司生产规模与失败披露；
3. **一线工程团队与实战 KOL 实证博客（CHARTER §4.4(4) 增量主池）**：MartinFowler、Anthropic Engineering、Stripe Evals——在 AI coding agent / harness 领域大量一线实测首发于工程博客而非论文，且需严格用反噪声红牌与营销软文切割；
4. **非 arXiv 同行评审顶会论文**：ACL 2026 Findings（`HRKG-HD`）、EMNLP 2026 Main（`IndusSpec-KG`）。

同仓群安全研究仓的按 lane 组织实践进一步证明：按**认知分工与证据天花板**分 lane（并配统一 `00_src/manifest.md`），比按下载格式把标准、企业复盘和工程博客混塞在 `src/web/` 更利于 Agent 与人按需加载和防噪声审计。

## 决策

保留 `00_src/papers/`（arXiv 论文，PDF + `paper.md` + `card.md` + `digest.md`）与 `00_src/open-source/`（pin commit 开源代码审计）路径不变，**废除大杂烩 `src/web/`，拆分为四条语义清晰的 lane**，全仓形成六条 lane：

| Lane | 收什么 | 证据天花板与门禁 | 入口 |
|---|---|---|---|
| `00_src/papers/` | arXiv 学术论文（完整 5 件套） | CHARTER §4 五门（含 probation） | [papers/manifest.md](../../00_src/papers/manifest.md) |
| `00_src/open-source/` | 开源代码仓库（pin commit 静态/单测审计） | 代码级 `已核`（未跑全测不升 `已证`） | [open-source/README.md](../../00_src/open-source/README.md) |
| `00_src/standards/` | 国际/国家规范与开放格式（N 层） | 只定词/边界，不证效果（§4.4.1） | [standards/README.md](../../00_src/standards/README.md) |
| `00_src/production/` | 企业生产落地案例与工程复盘 | 生产形态与失败披露（§4.4.2） | [production/README.md](../../00_src/production/README.md) |
| `00_src/engineering/` | 一线 AI coding agent / harness 工程实证与高信誉 KOL | 实证与反例披露，四条红牌拒软文（§4.4.4） | [engineering/README.md](../../00_src/engineering/README.md) |
| `00_src/conferences/` | 非 arXiv 同行评审顶会论文材料卡 | 同论文五门，自包含 `.card.md` | [conferences/README.md](../../00_src/conferences/README.md) |

同步建立全局统一登记表 [`00_src/manifest.md`](../../00_src/manifest.md)，并更新 `meta/tools/check_repo.py` 扫描四条材料卡 lane。

## 后果

- **正面**：每一条 `00_src/` 路径在目录名上就暴露证据天花板（`standards` vs `production` vs `engineering` vs `conferences`），彻底杜绝把标准或厂商公告和受控工程实测混读；为持续扩充一线工程博客建立清晰的防噪入口（`00_src/engineering/README.md`）。
- **代价**：一次性迁移原 `src/web/` 下 21 个目录并同步改写 36 份 markdown 的相对链接；已由 `check_repo.py` 断链检查自动护航。
