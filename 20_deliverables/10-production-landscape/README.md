---
status: draft
deliverable_status: draft
updated: 2026-12-17
target: 想知道「本体落地到底靠不靠谱」的决策者 / 架构师 / 研究者
basis: E-28/E-29/E-30/E-31/E-32；8 条 admitted/probation 生产证据（含 Apple Glyph、百度 CoeusBI、联通 UniDataAgent）+ C/signal 类线索
---

# 10 · 落地现状：业界真实做得怎么样，有没有证据说它靠谱

> **读者**：要判断「现在要不要上本体、怎么选底座、怎么不被厂商案例忽悠」的决策者、架构师与研究者 ｜ **回答**：谁在生产里跑、什么形态、到什么规模、成本收益与证据边界 ｜ **不回答**：怎么建（去 [02](../02-engineering-playbook/README.md)）、凭什么（去 [03](../03-mechanism-reference/README.md)）、值不值得投（去 [01](../01-capability-status/README.md)）。
>
> **定性：现状（描述·实证）**，完整红线见 [SCOPE](./SCOPE.md)。8 条生产证据（覆盖 7 家组织）中，严格对象本体只有 **1 条**（Netflix），业务本体试点叠加治理语义层 **1 条**（中泰 CCSA），其余 **6 条**为语义层/标签层（中泰 QCon、Snowflake、Sigma、Apple Glyph、百度 CoeusBI、中国联通 UniDataAgent），企业级通用本体在生产且有 A 类证据的是 **0 条**——本份回答的是「本体在生产里以什么薄形态存在」，不是「本体塔普及了吗」。

## 先看一个真实问题

券商要按“2026 年某月末的客户资产层级”回看各月“融资利率”——“客户”按哪个时点分层、“资产”含不含未成交委托、“利率”是合同利率还是实际计息、历史月要不要沿用同一分组，四个词各有两种以上口径。查询能跑，业务问题却答不了。这不是假设，是中泰证券在 CCSA TC601 案例里描述的现场。**本份回答的就是：这类东西业界谁在跑、跑到什么规模、有没有证据说它靠谱。**

> **主线问题链**：① 谁在生产里跑（[04 美国](./01-chapters/04-us.md) / [05 中国](./01-chapters/05-china.md)）→ ② 坑在哪（[08 案例](./01-chapters/08-cases.md)）→ ③ 为什么两国证据长得不一样、Wiki/OKF 站哪一格（[03 地图](./01-chapters/03-map.md) / [06 OKF/Wiki](./01-chapters/06-okf-wiki.md)）→ ④ 钱花在哪（[07 经济](./01-chapters/07-economics.md)）→ ⑤ 今天先做什么与什么时候停（[09 决策](./01-chapters/09-decision.md) / [10 边界](./01-chapters/10-boundaries.md)）。

## 30 秒结论

1. **生产里跑的是「底座 + 薄本体/语义层」，不是自建本体塔。** 8 条过门生产证据中，严格对象本体只有 Netflix（领域专用）；中泰证券是治理语义层已生产、业务本体在试点；Snowflake（5,600 员工 / 32 万查询每月，截至 2025-07 数据口径）与 Sigma（2,883 模型 / 63 job / 6 region）是 BI 与数仓语义层；中泰治理知识库涵盖 9,137 知识目录、6,503 指标文档与 12 万+ 血缘。数据库内嵌薄本体（阿里 Context0）目前只有产品文档无生产案例；没有找到从零自建通用本体平台的公开成功案例。
2. **公开复盘的主诉是语义定义与权限，不是图引擎性能（图引擎性能未被直接测量）。** 影子实体、口径漂移、权限按人特批、聚合泄露、朴素语义视图延迟与预聚合维护爆炸，才是生产复盘里反复出现的根因；没有案例把“图查询性能”列为主诉，不等于已证明图引擎无性能问题。
3. **中美公开证据结构不对称，不是能力排序。** 美国公开证据领先在语义层与上下文层，中国领先在大厂平台与单点行业实践；中国五家大厂平台在 2026-06 后尚未找到一条具名外部客户（已判 0），客户自述集中在三家农商行与若干垂直厂商，另有小红书 DIBP（覆盖 80%+ 员工、周活 8,800+）。成本拐点降的是启动与抽取成本，不是定义治理成本；现已掌握五类价目锚点与两条客户自述投入（江西农商行 50 万上限、江南农商行 3 人×12 月），全生命周期 TCO/ROI 配对仍缺。

> **术语 crosswalk**：本份的 A/B/C/signal 是“生产证据等级”（A = 一手生产复盘/公司生产报告；`A（弱）` / `A（probation）` 是档内限定），不是 01 的能力落地档位 A/B/C/D。两套标签不互相换算。
>
> **Wiki/OKF 底座定位**：知识散在文档时可选 Google OKF（Markdown + YAML frontmatter）统一概念与 owner，成本低且可长期独立使用；但它与本体之间是两个不同方向（本体→OKF 投影丢语义；OKF→本体需人工定型），公开证据尚未出现走完「OKF → 本体」迁移的案例（详见 [06-okf-wiki](./01-chapters/06-okf-wiki.md)）。

## 目录（`01..11` 连续编号）

| 章节 | 回答什么 | 路径 |
|---|---|---|
| [01-overview](./01-chapters/01-overview.md) | 4 条判断、证据天花板与一页地图 | `20_deliverables/10-production-landscape/01-chapters/01-overview.md` |
| [02-guide](./01-chapters/02-guide.md) | 10 分钟 / 1 小时 / 深读路径与 11 张图总目 | `20_deliverables/10-production-landscape/01-chapters/02-guide.md` |
| [03-map](./01-chapters/03-map.md) | 底座→本体→应用分层、重→轻谱系与中美对照 | `20_deliverables/10-production-landscape/01-chapters/03-map.md` |
| [04-us](./01-chapters/04-us.md) | 美国现状：Palantir / Snowflake / Sigma / Netflix / Apple Glyph 等 | `20_deliverables/10-production-landscape/01-chapters/04-us.md` |
| [05-china](./01-chapters/05-china.md) | 中国现状：五家大厂平台、中泰证券、农商行与垂直系统 | `20_deliverables/10-production-landscape/01-chapters/05-china.md` |
| [06-okf-wiki](./01-chapters/06-okf-wiki.md) | Wiki/OKF 底座选项、SPEC v0.2 格式示范与双向迁移边界 | `20_deliverables/10-production-landscape/01-chapters/06-okf-wiki.md` |
| [07-economics](./01-chapters/07-economics.md) | 五类价目锚点、两条客户投入、收益点与 TCO 缺口 | `20_deliverables/10-production-landscape/01-chapters/07-economics.md` |
| [08-cases](./01-chapters/08-cases.md) | 8 条 A 类 + B/C/signal 案例分级台账 | `20_deliverables/10-production-landscape/01-chapters/08-cases.md` |
| [09-decision](./01-chapters/09-decision.md) | 5 个选型问题、shadow 试点四数与停线条件 | `20_deliverables/10-production-landscape/01-chapters/09-decision.md` |
| [10-boundaries](./01-chapters/10-boundaries.md) | 不能回答的问题、反例与什么会推翻当前判断 | `20_deliverables/10-production-landscape/01-chapters/10-boundaries.md` |
| [11-sources](./01-chapters/11-sources.md) | 来源台账、C 类线索与阴性检索日志 | `20_deliverables/10-production-landscape/01-chapters/11-sources.md` |

## 阅读顺序

按读者/时间的三条路见 [02-guide §2.1](./01-chapters/02-guide.md#21-三类读者三条路)；最短路径是 [01-overview](./01-chapters/01-overview.md) → [09-decision](./01-chapters/09-decision.md)，要评审证据边界时再加 [10-boundaries](./01-chapters/10-boundaries.md) 与 [11-sources](./01-chapters/11-sources.md)。

## 证据基座（2026-11-28）

| 类 | 数量 | 说明 |
|---|---|---|
| **admitted / probation 生产证据** | 8 | 中泰 QCon、中泰 CCSA、Snowflake、Sigma、Netflix、Apple Glyph、百度 CoeusBI、联通 UniDataAgent |
| **admitted 格式证据** | 1 | Google OKF（仅证格式定义，不证采用与效果） |
| **C / signal 线索** | 15+ | 仅证「有方案/有披露」，不撑采用与效果，详见 [11-sources](./01-chapters/11-sources.md) |
| **明确 gap** | 9 | 缺四项齐 A 类、缺全周期 TCO/ROI 配对、五平台外部客户已判 0、缺失败率、缺生产对照、缺项目级 postmortem、三家第二信号阴性、无 OKF→本体完成案例、非中美缺生产案例 |

## 维护

- 正文只从 admitted/probation 证据抽取；C/signal 线索不撑结论。
- 11 张图在 [`_figures/`](./_figures/)，索引在 [02-guide §2.5](./01-chapters/02-guide.md#25-本份的图快速解读用)；改正文数字时必须同步改图。
- 新证据先回 `10_topics/re-06-measure/feasibility/mechanism.md` 与 `00_src/production/` / `00_src/standards/` 卡，再改本份；上游结论编号详见 [conclusions](../../10_topics/conclusions.md)（可选）。
