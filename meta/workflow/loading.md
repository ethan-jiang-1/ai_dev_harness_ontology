# 按需加载：渐进披露

本页是**加载集与阅读路径的参考**；任务落点在 [AGENTS](../../AGENTS.md)（唯一任务表）。这个仓库不要求一次读完：**先读路由，再按任务加载。**

> **第 0 步：读宪章。** [CHARTER](../../CHARTER.md) 决定你该不该动手建东西；本仓库只做消化、组织、研究，不做实施。
> **读 / 写分档**：只读查询按下表停止点；**改动任何文件前**另过 [CHARTER](../../CHARTER.md)、[schema](../schema.md)、[gates](../rules/gates.md) 与目标工位 `AGENTS.md`（见 [AGENTS §3](../../AGENTS.md#3-任务路由唯一总表)）。

## 0. 先定停止点

> 先问「我只需要回答什么」，再决定读到哪。多读不是勤奋，是噪声。

| 你只需要 | 读到哪就停 | 通常不用打开 |
|---|---|---|
| 结论编号是否存在、状态是什么 | [conclusions](../../10_topics/conclusions.md) 的对应 `E-xx` 行 | digest、原文、其他 E |
| 一个数/条件是否站得住 | 该 E 行 → [evidence-anchors](../../10_topics/evidence-anchors.md) → 该链 `digest.md` §4/§5（材料卡 lane 读卡正文） | 整表、其他派、原文 |
| 机制/做法怎么落地 | 该 E 链的 `mechanism.md` / `read-path` / `execution-forms` | 摘要类页面、原文 |
| 原文/代码怎么写的 | 该 digest 的 `paper.md` 指定表/节（或 pin commit 的 `file:symbol`） | 其余论文、同篇附录 |
| 这个交付物怎么读 / 怎么改 | 该份 README 的「阅读顺序」+ `01-chapters/02-guide.md` 的「不要先读」；改前读 `SCOPE.md` | 其他份、`00_src/` 原文 |
| 现在该做什么 / 欠什么 | [current](../status/current.md) · [open-items](../status/open-items.md) | 历史流水、全部 frontier |
| 要动文件 | 本页 §30–45 分钟接手路径 + [AGENTS §3/§4](../../AGENTS.md) + [schema](../schema.md) + [gates](../rules/gates.md) | 未触发的派/子主题 |

**读完就停。** 需要更深一层时再按下一格加载：`mechanism.md` 是做法层，`digest` 是证据层，`paper.md`/代码是核对层。四条材料卡 lane 没有 `digest.md`，`<stem>.card.md` 就是消化正文（见 [00_src/README §0.1](../../00_src/README.md#01-两个角色--一份原文一句话)）。

## 15 分钟路径（只够「读懂」，不够「改仓」）

0. [CHARTER](../../CHARTER.md)：我们做什么/不做什么；交付物是文档。
1. [README](../../README.md) §1–3：问题、三个工位、六派。
2. [THESIS](../../THESIS.md) 的「研究问题」与 P1a/P1b/P1c、P2、P3a/P3b。
3. [AGENTS §3](../../AGENTS.md#3-任务路由唯一总表) 的任务表与本页 §0「停止点」。
4. [10_topics/README](../../10_topics/README.md)：四轴 + 4+1+1；[execution-forms](../../10_topics/execution-forms.md)：第四根形态轴。
5. [current](../status/current.md)（现在做什么/边界）与 [state](../status/state.md)（计数与最后自检）；状态只信这两页。
6. [conclusions](../../10_topics/conclusions.md)：扫描「已撤回」边界与现行 `E` 编号/状态；本页不另列有效清单，具体判断回 E 行查。
7. 任选一派 README，读它的「本目录怎么长」。

到这里你能复述“它在研究什么”。**要安全地改仓库，还不够**——走下面的接手路径。

## 30–45 分钟接手路径（要改仓库时）

0. [CHARTER](../../CHARTER.md)：先确认这次是读/消化/写判断，不是建/跑/部署。
1. [current](../status/current.md) 与 [state](../status/state.md)：当前目标/边界、计数与最后自检；目标看 current，数字看 state。
2. 目标工位 `AGENTS.md` + [schema](../schema.md) + [gates](../rules/gates.md)；写作口径见 [conventions](../rules/conventions.md)。
3. 目标对象：按 §0 的停止点加载（派 / 子主题 / 来源 / 交付物），不要先读全库。
4. 至少一份完整 `digest.md`（要改哪条判断就读哪篇）；材料卡 lane 读对应的 `<stem>.card.md`。
5. 改完：更新 [state](../status/state.md) 计数（结构性变更记 [state-log](../status/state-log.md)），commit 前再跑 checker。

实际加载随“读到哪一条判断、哪一篇 digest、哪一个子主题”变化；上表是起手集，不是固定行数预算。需要做预算时按所选派与 digest 现场量，不沿用旧冷启动快照。

## 按任务加载（加载集参考）

> 任务落点在 [AGENTS §3](../../AGENTS.md#3-任务路由唯一总表)；下表只回答“打开哪些、先不打开哪些”。

| 你要做什么 | 只加载 | 先不要加载 |
|---|---|---|
| 了解仓库 | README §1–3、THESIS 的 RQ | 全部 10_topics |
| 看当前目标/阻塞 | [current](../status/current.md) · [open-items](../status/open-items.md) | 全部 archive |
| 找一条结论 | [conclusions](../../10_topics/conclusions.md) 的 `E-xx` | 全部卡片 |
| 找本派判断 | `10_topics/re-NN-<派>/claims.md` 的 `L-xx` | 其他派 |
| 在一个派内干活 | 该派 README + `claims.md` + `sources.md` + `frontier.md` | 其他派 |
| 写一个子主题 | 子主题 README + `sources.md` 里对应的卡 | 其他子主题 |
| 跑一次研究 | 子主题 `prompt.md` + 相关卡 | 全仓 |
| 加原文/卡 | [00_src/README](../../00_src/README.md) + [meta/templates/src/](../templates/src/paper-card.md)（论文 / 材料 / 开源三套） | 10_topics |
| 读一个开源项目 | [open-source/README](../../00_src/open-source/README.md) + 该项目 `digest.md` | 其他项目、全部论文 |
| 做 01 现状 | [01 SCOPE](../../20_deliverables/01-capability-status/SCOPE.md) + [01 GUIDE](../../20_deliverables/01-capability-status/01-chapters/02-guide.md) + [01 §6.2 X1–X9](../../20_deliverables/01-capability-status/01-chapters/06-acceptance.md#62-验收规格写-gono-go-前必须量出的九条数据x1x9) + [conclusions](../../10_topics/conclusions.md) E 表 + 对应派 `sources.md`/子主题 + 指定 digest §4/§5 | 其他派、`card.md`/`references.md`/`appendix.md` |
| 做 02 工程 | [02 GUIDE](../../20_deliverables/02-engineering-playbook/01-chapters/02-guide.md) + [02 地图](../../20_deliverables/02-engineering-playbook/01-chapters/03-map.md) + [02 方法](../../20_deliverables/02-engineering-playbook/01-chapters/04-approach.md) + 对应 recipe + 子主题 `mechanism.md` + [execution-forms](../../10_topics/execution-forms.md) + 开源 digest | 在库论文 `paper.md`、`card.md`、其他派 |
| 做 03 机制 | [03 GUIDE](../../20_deliverables/03-mechanism-reference/01-chapters/02-guide.md) + [03 地图](../../20_deliverables/03-mechanism-reference/01-chapters/03-map.md) + [positions](../../20_deliverables/03-mechanism-reference/02-positions/README.md) + `positions/<位置>.md` + [boundaries](../../20_deliverables/03-mechanism-reference/04-evidence/02-boundaries.md) + [conclusions](../../10_topics/conclusions.md) | `00_src/` 原文、其他派 `mechanism.md`、全部 `paper.md`、旧归档长文 |
| 做 10 现状 | [10 SCOPE](../../20_deliverables/10-production-landscape/SCOPE.md) + [10 README](../../20_deliverables/10-production-landscape/README.md) + [CHARTER §4](../../CHARTER.md#4-素材准入material-gate) + 真实生产/业界候选源 | 01/02/03 全篇、外部原文 |
| 用模型做第二意见（不用于实验） | [meta/models](../status/models.md) | 本地模型/实验被试 |
| 查结构决策 | [meta/adr/](../adr/README.md)（编号索引见该页） | 全部 meta |
| 查 meta 有什么 | [meta/README](../README.md)：现行 / 模板 / 历史 | `archive/` |

## 从交付物倒查（反向加载）

> 每份交付物是一种「下游规格」。不要从 `00_src/papers/manifest.md` 开始扫；从交付物的期待出发，沿链走到「够回答」就停。

```
D1 期待（01 §6.2 X1–X9）→ conclusions E 表 → evidence-anchors → 对应子主题/digest §4/§5 → paper.md 指定节
D2 recipe（02）→ E 行 / evidence-anchors → 派 mechanism → digest §6.5 → 开源 digest/代码
D3 边界（03）→ conclusions E 表 → evidence-anchors → digest §5/§9 → 原文指定节
D4 落地现状（10）→ E-28–E-32 → evidence-anchors → 对应 digest/材料卡 → 00_src/{papers,production,standards}
```

| 交付物 | 起点 | 走到哪停 | 默认不读 |
|---|---|---|---|
| 01 现状 | `01/01-chapters/06-acceptance.md` §6.2（X1–X9） | 能填出 X1–X9 的 verdict + boundary | 全部 `paper.md`（只读指定节）、`card.md`（只作 provenance）、`references.md`/`appendix.md`、其他派 |
| 02 工程 | `02/README + 01-chapters/{03-map,04-approach} + 02-recipes/` | 能写出接口/字段/验收/停线 | 在库论文正文、其他派 mechanism、`conclusions` 全表 |
| 03 机制 | `03/01-chapters/{03-map,04-boundaries} + 02-positions/` | 能指到 E-xx 与「不能证明什么」 | `00_src/` 原文、其他派 mechanism、全部 `paper.md` |
| 10 落地现状 | `10/README + SCOPE.md + 01-chapters/` | 能指到业界采用/失败与 E-28–E-32 / admitted 实证边界 | 01/02/03 全篇、未过门材料原文 |

**三条反向规则**：

1. **从 E 倒查，不从 manifest 顺读。** E 行已经链到 digest / 材料卡；digest 不够再回 `paper.md` 的指定表/节。停在哪一层由 §0 决定：查状态看 E 行，查证据看 evidence-anchors，核条件看 digest §4/§5。
2. **`digest.md` 是论文/开源的默认入口，`card.md` 只补 provenance。** 不要先读 card 再读 digest；没有 digest 的论文/开源不算入库。**四条材料卡 lane（standards / production / engineering / conferences）没有 digest，`<stem>.card.md` 就是消化正文。**
3. **每份交付物只带自己的「不读」清单。** 01 不读其他派，02 不读论文正文，03 不读 `00_src/` 原文，10 不读 01/02/03 全篇；跨交付物需要时，回到 [20_deliverables/README](../../20_deliverables/README.md) 的导读与该份 `01-chapters/02-guide.md` 的「不要先读」。

**支持层契约（`10_topics/` / `00_src/` 必须先满足）**：

| 层 | 要提供 | 现在怎么落地 | 不满足时 |
|---|---|---|---|
| 10_topics | 每个 E 行链到 digest 或材料卡；每个未关缺口在派/子主题 `frontier.md` 有 G/N，写「关闭它需要什么」 | `conclusions` E 表 + 派 `frontier`；E 行反向读 digest §4/§5 / 卡正文 | 不升 E；留在 `frontier` |
| 10_topics | E 只在 `conclusions`；`sources.md` 只做 L/digest 索引，不复制 E 表 | `conclusions` 是唯一 E 表；`sources.md` 保持 L | 出现两份 E 就回退 |
| 00_src | 论文/开源 digest 的 §4/§5/§6/§8 编号稳定；四条材料卡 lane 的 `<stem>.card.md` 即消化 | [00_src/README](../../00_src/README.md) 的 digest 契约（§3）；模板固定骨架 | 反向读不到就回 `paper.md` 指定节 / 卡正文 |
| 00_src | `card.md` 不承载判断；`references.md`/`appendix.md` 默认不读 | [00_src/README](../../00_src/README.md) §0/§3 | 不要把 card 当 digest |
| 20_deliverables | 每份有 `SCOPE.md` + README「阅读顺序」+ `01-chapters/02-guide.md` 的「不要先读」；新增交付物先写 SCOPE、期待与导读 | 各份 SCOPE.md + [定位总索引](../deliverables/scope.md) + 各 README 的阅读顺序与 guide 的「不要先读」 | 没有 SCOPE/导读不算交付物 |

> **落地顺序**：先保证 `10_topics` / `00_src` 的契约（E→digest/卡、frontier G/N、digest 四节、card 边界），再开始 D1 的 X1–X9 倒逼。契约不满足时，倒逼会退化成「从 manifest 顺读」，又变成乱忙。

## 三条规则

证据等级与字段见 [schema](../schema.md)；E/L 晋升与交稿检查见 [gates](../rules/gates.md)；任务路由见 [AGENTS](../../AGENTS.md)。本页只管加载。

## 渐进披露解决不了什么

它解决“先读什么”，不解决“两个账本打架”。如果 `L-xx` 和 `E-xx` 对同一件事给出不同判断，少加载只会把冲突藏起来。所以仍要保留：

- 卡片 → `sources.md` → `claims.md` → `conclusions` 的 promote 路径；
- 交付物只引 `E-xx`；
- 发现冲突时，回 `claims.md` 与 `conclusions.md` 各改一处，别在交付物里调和。

它也不解决“历史快照冒充现行规则”：那由 [meta/README](../README.md) 的分栏与 `archive/` 解决。
