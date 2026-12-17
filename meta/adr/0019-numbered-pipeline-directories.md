---
status: draft
updated: 2026-12-17
---

# ADR 0019：三层流水线目录加编号前缀（`00_src` / `10_topics` / `20_deliverables`）

## 背景

三层信息流（[ADR 0010](0010-three-layer-information-flow.md)）已经是全仓唯一主干，但顶层目录只有语义、没有顺序：在文件树里 `meta/adr/`、`meta/`、`src/`、`topics/`、`deliverables/` 按字母混排，新人或新 Agent 必须先读文档才能知道谁是上游；口头沟通「材料在 src、判断在 topics、成品在 deliverables」也要先解释先后。交付物目录早已用两位数字前缀表达分组与阅读顺序（[ADR 0015](0015-retire-04-and-renumber-05-to-10.md)、[ADR 0017](0017-deliverable-structural-slimming.md)），流水线顶层反而没有沿用。

用户于 2026-12-17 明确要求目录名改为带编号的版本，理由是「这样信息流会清楚很多，和人沟通也容易很多」。

## 决策

1. **顶层三个工位目录改名**：`src/` → `00_src/`，`topics/` → `10_topics/`，`deliverables/` → `20_deliverables/`。两位数字表示流水线顺序与默认阅读顺序（`00` 原料 → `10` 判断 → `20` 成品），不表示等级；其余目录（`meta/adr/`、`meta/`）不编号。
2. **只改名，不改契约**：目录内部结构、frontmatter 字段、`E/L/O` 编号、证据等级与内容判断一律不变。
3. **全仓路径同步**：markdown 链接、`AGENTS.md` / `README.md`、SVG 文本、`home:` / `updates:` / `claims:` 路径字段与 [check_repo.py](../tools/check_repo.py) 中的路径常量同步更新；源卡 `home:` 改为 `10_topics/re-NN-<派>`。
4. **Meta 内部目录不改名**：`meta/deliverables/` 与 `meta/templates/{src,topics}/` 是治理/模板子目录，不是流水线工位，保留原名，避免与新顶层目录混淆。外部来源（论文/开源项目）自带的 `src/` 源码路径同样不改。
5. **历史记录保留历史称法**：[`meta/adr/`](README.md) 及 `meta/archive/`、`meta/records/audits/`、`meta/status/state-log.md`、`meta/records/workpapers/` 等历史快照保留当时的目录/份号称法（如已退役的 `04`/`05`、旧 `src/web/`、`_plans/`）；指向现行文件的链接与路径随本次改名同步到新路径。阅读历史记录时，旧 `src` / `topics` / `deliverables` 与新目录一一对应。
6. **自检加固**：`check_repo.py` 新增 Check 19，要求三个新顶层目录存在、旧顶层目录不再出现，并拦截根/三工位入口 `README.md`、`AGENTS.md` 回写旧顶层路径。

## 后果

- 顶层目录排序从 `adr → meta → src → topics → deliverables` 变为 `00_src → 10_topics → 20_deliverables → adr → meta`，文件树第一眼就是流水线顺序。
- 口头与文档中的称谓统一为 `00_src` / `10_topics` / `20_deliverables`；日常可简称「上游 / 判断层 / 交付层」，但路径引用必须带前缀。
- 本次是纯结构改名：研究判断、证据链、计数、状态与交付物正文不变；全仓链接、`check_repo` 与状态台账只做路径同步。
- 新增一个 ADR 条目与一条状态日志；后续新增顶层工位若仍属流水线，应延续编号约定，或另立 ADR。

## 被否决的替代方案

- **用符号链接/别名保留双路径**：两套入口会制造第二份可以漂移的事实；文档维护者每次都要判断写哪一套，违背本仓「一个家」原则。
- **连 `meta/adr/`、`meta/` 一起编号**：超出用户要求，且会把治理层混入流水线排序；读者需要区分的正是「工位」与「治理」。
- **只改目录不改引用/检查**：会立刻产生断链与双标准；没有 Check 19 时旧名还会回流。
