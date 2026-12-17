---
status: draft
updated: 2026-12-17
---

# meta/status/ — 状态账本

> 每个文件只干一件事：**现在做什么**、**唯一计数**、**线索引**、**欠账**、**历史流水**。这里不放研究结论，也不放规则。

| 文件 | 是什么 | 规则 |
|---|---|---|
| [current.md](./current.md) | 热区：当前目标（≤3）与边界 | 只在目标/边界变化时改；不放计数与欠账 |
| [state.md](./state.md) | 全仓**唯一计数账本** | 机器可校验；过期数字以本页为准 |
| [registry.md](./registry.md) | 六条 RE 研究线的索引（`RE-01..RE-06`） | 线号不重排；与 `10_topics/re-NN-*` 同名 |
| [open-items.md](./open-items.md) | 未办事项：已知债务与待办 | 每项写“缺什么 / 谁能关 / 关闭判据” |
| [state-log.md](./state-log.md) | 历史流水：一次性的结构与证据变更 | 只追加；不作现行状态 |
| [term-baseline.md](./term-baseline.md) | 术语基线 v0 | 词义口径见 [GLOSSARY](../../GLOSSARY.md) |
| [models.md](./models.md) | 可用模型与第二意见规则 | 不用于实验 |

**规则**：先看 [current.md](./current.md) 找现在做什么；数值只看 [state.md](./state.md)；本目录不复制研究判断。
