---
status: draft
updated: 2026-12-17
---

# 研究线登记表（RE-xx）

> 本仓的六条研究线就是六派；结构主键是 `RE-01..RE-06`，目录为 `10_topics/re-NN-<派>/`。`10_topics/00-harness/` 是横切底座（部件轴），不占 RE 号。
> 本仓不设逐线 `live/frozen`；六条线均持续生长。计数与状态只以 [state.md](./state.md) 和 [current.md](./current.md) 为准。**改线名/目录不重排 RE 号。**

## 登记表

| ID | 线（派） | 目录 | 回答什么 | 主入口 |
|---|---|---|---|---|
| **RE-01** | 约束派 | [`re-01-constraint/`](../../10_topics/re-01-constraint/README.md) | 怎么不让它做错事 | [claims](../../10_topics/re-01-constraint/claims.md) · [sources](../../10_topics/re-01-constraint/sources.md) · [frontier](../../10_topics/re-01-constraint/frontier.md) |
| **RE-02** | 判定派 | [`re-02-judgment/`](../../10_topics/re-02-judgment/README.md) | 怎么知道它做错了 | [claims](../../10_topics/re-02-judgment/claims.md) · [sources](../../10_topics/re-02-judgment/sources.md) · [frontier](../../10_topics/re-02-judgment/frontier.md) |
| **RE-03** | 知识派 | [`re-03-knowledge/`](../../10_topics/re-03-knowledge/README.md) | 怎么让它知道得对 | [claims](../../10_topics/re-03-knowledge/claims.md) · [sources](../../10_topics/re-03-knowledge/sources.md) · [frontier](../../10_topics/re-03-knowledge/frontier.md) |
| **RE-04** | 状态派 | [`re-04-state/`](../../10_topics/re-04-state/README.md) | 怎么让它记得对 | [claims](../../10_topics/re-04-state/claims.md) · [sources](../../10_topics/re-04-state/sources.md) · [frontier](../../10_topics/re-04-state/frontier.md) |
| **RE-05** | 生产派 | [`re-05-produce/`](../../10_topics/re-05-produce/README.md) | 本体从哪来、怎么修 | [claims](../../10_topics/re-05-produce/claims.md) · [sources](../../10_topics/re-05-produce/sources.md) · [frontier](../../10_topics/re-05-produce/frontier.md) |
| **RE-06** | 测量派 | [`re-06-measure/`](../../10_topics/re-06-measure/README.md) | 它到底有没有用 | [claims](../../10_topics/re-06-measure/claims.md) · [sources](../../10_topics/re-06-measure/sources.md) · [frontier](../../10_topics/re-06-measure/frontier.md) |

底座：[`10_topics/00-harness/`](../../10_topics/00-harness/README.md)（控制回路七部件，横切全部 RE 线）；共享索引：[`10_topics/README.md`](../../10_topics/README.md)、[`conclusions.md`](../../10_topics/conclusions.md)、[`objects.md`](../../10_topics/objects.md)、[`evidence-anchors.md`](../../10_topics/evidence-anchors.md)。

## 使用与增长规则

1. **号随线走**：目录名带 `re-NN-`；README frontmatter 用 `line: RE-NN`。改目录名或标题可以，但 `RE-NN` 不重排。
2. **先登记再开店**：新开研究线要走 ADR，新增本表一行 + 建 `10_topics/re-NN-<slug>/`；没有独立 line 模板时，先从现有 `re-NN-*` 线复制 `README.md` / `claims.md` / `sources.md` / `frontier.md` 骨架，README frontmatter 写 `line: RE-NN`，步骤见 [process](../rules/process.md)，并同步 `10_topics/README.md`、根 README 与 AGENTS 路由。
3. **新议题默认不开新线**：先落到既有 RE 线的子主题，或跨线 `10_topics/_rounds/`（见 [process.md](../rules/process.md)）。一处议题先问清「它改变哪条 L/E」。
4. **证据账本不在本表**：源与卡片在 `00_src/`，全局计数在 [state.md](./state.md)；本表不承载结论或计数。
5. **交付物映射不在表内**：四份交付物各自 SCOPE 与 [20_deliverables/README.md](../../20_deliverables/README.md) 标注所抽取的议题；本表只负责线索引与稳定主键。

## 维护

- 线 README / 本表 / `line:` 字段不一致时，先以本表为准并修 README；改完跑 `python3 meta/tools/check_repo.py`。
- 线名变更、编号退役、跨线合并都写进 [decisions.md](../records/decisions.md) 或 ADR，不只改标题。
