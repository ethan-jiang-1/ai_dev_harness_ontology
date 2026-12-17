# 按需加载：渐进披露

本页是**加载集与阅读路径的参考**；任务路由在 [AGENTS](../../AGENTS.md)（唯一表）。这个仓库不要求一次读完：**先读路由，再按任务加载。**

> **第 0 步：读宪章。** [CHARTER](../../CHARTER.md) 决定你该不该动手建东西；本仓库只做消化、组织、研究，不做实施。

## 15 分钟路径（只够“读懂”，不够“改仓”）

0. [CHARTER](../../CHARTER.md)：我们做什么/不做什么；交付物是文档。
1. [README](../../README.md) §1-3：问题、三个工位、六派。
2. [THESIS](../../THESIS.md) 的「研究问题」与 P1a/P1b/P1c、P2、P3a/P3b。
3. [AGENTS](../../AGENTS.md) 的「任务路由」表。
4. [10_topics/README](../../10_topics/README.md)：四轴 + 4+1+1；[execution-forms](../../10_topics/execution-forms.md)：第四根形态轴。
5. [current](../status/current.md)（现在做什么/边界）与 [state](../status/state.md)（计数与最后自检）；先看这两页，避免把旧数字当真。
6. [conclusions](../../10_topics/conclusions.md)：现役与撤回的 E 全表；先看有效主力 E-01、E-05、E-12、E-14、E-17、E-18、E-20、E-22、E-28–E-32（注意 E-02/03/04/06/10/11/13/15/16/26 已撤回）。
7. 任选一派 README，读它的「本目录怎么长」。

到这里你能复述“它在研究什么”。**要安全地改仓库，还不够**——走下面的接手路径。

## 30–45 分钟接手路径（要改仓库时）

0. [CHARTER](../../CHARTER.md)：先确认这次是读/消化/写判断，不是建/跑/部署。
1. [current](../status/current.md) 与 [state](../status/state.md)：当前目标/边界、计数与最后自检；先看这两页。
2. [00_src/README](../../00_src/README.md) §5：论文/开源入库的完整流程与模板。
3. [schema](../schema.md) 与 [conventions](../rules/conventions.md)：字段、枚举、证据等级、命名、台账纪律。
4. [meta/gates](../rules/gates.md)：提交前闸门与人工清单；再跑 `python3 meta/tools/check_repo.py`。
5. 目标派的 `README.md` + `sources.md` + `claims.md` + `frontier.md`。
6. 至少一份完整 `digest.md`（要改哪条判断就读哪篇）。
7. 改完：更新 `meta/status/state.md` 计数，commit 前再跑 checker。

实际加载约 2,000–3,000 行（2026-11-09 冷启动复测约 2,100 行 / 27 个文件），是 15 分钟路径全文（约 720 行）的 3–4 倍；按指定章节读则约 4–5 倍——这是“接手”的真实成本，不是 15 分钟。

## 按任务加载

> 三层读者不同：`00_src/` 给 Agent 干货，`10_topics/` 给 Agent+人判断，`20_deliverables/` 给人成品。读交付物不需要先读 `00_src/`/`10_topics/`；要改交付物才回上游。细则见 [ADR 0010](../adr/0010-three-layer-information-flow.md)。**改/建任何交付物，先读它的 `SCOPE.md`（初心/定性/边界/红线/发挥空间）；共用规矩见 [交付物定位](../deliverables/scope.md)。**

| 你要做什么 | 只加载 | 先不要加载 |
|---|---|---|
| 了解仓库 | README §1-3、THESIS 的 RQ | 全部 10_topics |
| 看当前目标/阻塞 | [current](../status/current.md) · [open-items](../status/open-items.md) | 全部 archive |
| 找一条结论 | [conclusions](../../10_topics/conclusions.md) 的 `E-xx` | 全部卡片 |
| 找本派判断 | `10_topics/re-NN-<派>/claims.md` 的 `L-xx` | 其他派 |
| 在一个派内干活 | 该派 README + `claims.md` + `sources.md` + `frontier.md` | 其他派 |
| 写一个子主题 | 子主题 README + `sources.md` 里对应的卡 | 其他子主题 |
| 跑一次研究 | 子主题 `prompt.md` + 相关卡 | 全仓 |
| 加原文/卡 | [00_src/README](../../00_src/README.md) + [meta/templates/src/](../templates/src/paper-card.md)（论文 / 材料 / 开源三套） | 10_topics |
| 读一个开源项目 | [open-source/README](../../00_src/open-source/README.md) + 该项目 `digest.md` | 其他项目、全部论文 |
| 做 01 现状 | [01 GUIDE](../../20_deliverables/01-capability-status/01-chapters/02-guide.md) + [01 §5.2](../../20_deliverables/01-capability-status/01-chapters/06-acceptance.md#52-期待与数据需求验收规格) + [plan](../archive/2026-11/plans/01-capability-status.md) + [conclusions](../../10_topics/conclusions.md) E 表 + 对应派 `sources.md`/子主题 + 指定 digest §4/§5 | 其他派、`card.md`/`references.md`/`appendix.md` |
| 做 02 工程 | [02 GUIDE](../../20_deliverables/02-engineering-playbook/01-chapters/02-guide.md) + [02 §0–§3](../../20_deliverables/02-engineering-playbook/README.md) + [sections/map](../../20_deliverables/02-engineering-playbook/01-chapters/03-map.md) + [sections/approach](../../20_deliverables/02-engineering-playbook/01-chapters/04-approach.md) + 对应 recipe + 子主题 `mechanism.md` + [execution-forms](../../10_topics/execution-forms.md) + 开源 digest | 在库论文 `paper.md`、`card.md`、其他派 |
| 做 03 机制 | [03 GUIDE](../../20_deliverables/03-mechanism-reference/01-chapters/02-guide.md) + [03 §2–§4](../../20_deliverables/03-mechanism-reference/README.md) + [sections/map](../../20_deliverables/03-mechanism-reference/01-chapters/03-map.md) + [positions](../../20_deliverables/03-mechanism-reference/02-positions/README.md) + `positions/<位置>.md` + [boundaries](../../20_deliverables/03-mechanism-reference/04-evidence/02-boundaries.md) + [conclusions](../../10_topics/conclusions.md) | `00_src/` 原文、其他派 `mechanism.md`、全部 `paper.md`、旧归档长文 |
| 做 10 现状 | [10 SCOPE](../../20_deliverables/10-production-landscape/SCOPE.md) + [10 README](../../20_deliverables/10-production-landscape/README.md) + [CHARTER §4](../../CHARTER.md#4-素材准入material-gate) + 真实生产/业界候选源 | 01/02/03 全篇、外部原文 |
| 用模型做第二意见（不用于实验） | [meta/models](../status/models.md) | 本地模型/实验被试 |
| 查结构决策 | [meta/adr/](../adr/README.md)（编号索引见该页） | 全部 meta |
| 查 meta 有什么 | [meta/README](../README.md)：现行 / 模板 / 历史 | `archive/` |

## 从交付物倒查（反向加载）

> 每份交付物是一种「下游规格」。不要从 `00_src/papers/manifest.md` 开始扫；从交付物的期待出发，沿链走到「够回答」就停。

```
D1 期待 → meta/archive/2026-11/plans/01-capability-status.md H1–H6 → 10_topics 子主题 → digest §4/§5 → paper.md 指定节
D2 recipe → 10_topics/<子主题>/mechanism.md → digest §6.5 → open-source digest/代码
D3 边界 → conclusions E 表 → digest §5/§9 → 附录 §3.7/§3.8
D4 落地现状 → 20_deliverables/10-production-landscape/01-chapters/ → E-28–E-32 / admitted digest → 00_src/production / 00_src/standards
```

| 交付物 | 起点 | 走到哪停 | 默认不读 |
|---|---|---|---|
| 01 现状 | `01/01-chapters/06-acceptance.md` + `meta/archive/2026-11/plans/01-capability-status.md` | 能填出 E1–E9 的 verdict + boundary | 全部 `paper.md`（只读指定节）、`card.md`（只作 provenance）、`references.md`/`appendix.md`、其他派 |
| 02 工程 | `02/README + 01-chapters/{03-map,04-approach} + 02-recipes/` | 能写出接口/字段/验收/停线 | 在库论文正文、其他派 mechanism、`conclusions` 全表 |
| 03 机制 | `03/01-chapters/{03-map,04-boundaries} + 02-positions/` | 能指到 E-xx 与「不能证明什么」 | `00_src/` 原文、其他派 mechanism、全部 `paper.md` |
| 10 落地现状 | `10/README + SCOPE.md + 01-chapters/` | 能指到业界采用/失败与 E-28–E-32 / admitted 实证边界 | 01/02/03 全篇、未过门材料原文 |

**三条反向规则**：

1. **从 E 倒查，不从 manifest 顺读。** E 行已经链到 digest；digest 不够再回 `paper.md` 的指定表/节。
2. **`digest.md` 是默认入口，`card.md` 只补 provenance。** 不要先读 card 再读 digest；没有 digest 的来源不算入库。
3. **每份交付物只带自己的「不读」清单。** 01 不读其他派，02 不读论文正文，03 不读 `00_src/` 原文，10 不读 01/02/03 全篇；跨交付物需要时，回到 `20_deliverables/README` 的「怎么读」。

**支持层契约（`10_topics/` / `00_src/` 必须先满足）**：

| 层 | 要提供 | 现在怎么落地 | 不满足时 |
|---|---|---|---|
| 10_topics | 每个 E 行链 digest；每个未关缺口在派/子主题 `frontier.md` 有 G/N，写「关闭它需要什么」 | `conclusions` E 表 + 派 `frontier`；E 行反向读 digest §4/§5 | 不升 E；留在 `frontier` |
| 10_topics | E 只在 `conclusions`；`sources.md` 只做 L/digest 索引，不复制 E 表 | `conclusions` 是唯一 E 表；`sources.md` 保持 L | 出现两份 E 就回退 |
| 00_src | digest §4/§5/§6/§8 编号稳定；§4 数字、§5 边界、§6 工程、§8 回链 | [00_src/README](../../00_src/README.md) 的 digest 契约；模板固定骨架 | 反向读不到就回 `paper.md` 指定节 |
| 00_src | `card.md` 不承载判断；`references.md`/`appendix.md` 默认不读 | [00_src/README](../../00_src/README.md) §0/§3 | 不要把 card 当 digest |
| 20_deliverables | 每份有 `SCOPE.md` + README「加载集」；新增交付物先写 SCOPE、期待与加载集 | 各份 SCOPE.md + [定位总索引](../deliverables/scope.md) + 各 README「加载集」表 | 没有 SCOPE/加载集不算交付物 |

> **落地顺序**：先保证 `10_topics` / `00_src` 的契约（E→digest、frontier G/N、digest 四节、card 边界），再开始 D1 的 E1–E9 倒逼。契约不满足时，倒逼会退化成「从 manifest 顺读」，又变成乱忙。

## 三条规则

证据等级与字段见 [schema](../schema.md)；E/L 晋升与交稿检查见 [gates](../rules/gates.md)；任务路由见 [AGENTS](../../AGENTS.md)。本页只管加载。

## 渐进披露解决不了什么

它解决“先读什么”，不解决“两个账本打架”。如果 `L-xx` 和 `E-xx` 对同一件事给出不同判断，少加载只会把冲突藏起来。所以仍要保留：

- 卡片 → `sources.md` → `claims.md` → `conclusions` 的 promote 路径；
- 交付物只引 `E-xx`；
- 发现冲突时，回 `claims.md` 与 `conclusions.md` 各改一处，别在交付物里调和。

它也不解决“历史快照冒充现行规则”：那由 [meta/README](../README.md) 的分栏与 `archive/` 解决。
