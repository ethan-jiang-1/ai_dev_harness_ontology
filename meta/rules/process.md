# 过程（process）：研究线、刷新轮与主题生长

> 本页是本仓**研究线如何生长、何时开刷新轮、一轮怎么收口**的流程唯一出处；语义/结构契约见 [conventions.md](./conventions.md)，闸门见 [gates.md](./gates.md)，研究线索引见 [meta/status/registry.md](../status/registry.md)。
> 六派的结构主键是 `RE-01..RE-06`，目录为 `10_topics/re-NN-<派>/`；`00-harness/` 是横切底座，不占 RE 号。**改目录名不重排 RE 号。**

## 0. 研究线与刷新轮（默认不开新线）

**线** = 一个读者反复问的一组问题 + 一个 `10_topics/re-NN-*` 判断包 + 从 `00_src/` 取证的共享入口。**一个议题默认进既有线的子主题或 frontier；开新线要走 ADR + registry。**

**刷新轮**是一批能改变判断的新证据的收口单位，不是日历事件：

- **触发**：≥3 份能改变判断的新源，或一条平台/规范变更使现有判断失效，或一条承重源只到摘要级需要补正文。不到触发量，候选只记对应派 `frontier.md`，不硬开轮。
- **轮目录**：线内 `10_topics/re-NN-<派>/_rounds/<YYYY-MM-DD>-<slug>/`；跨 ≥2 条线用 `10_topics/_rounds/<YYYY-MM-DD>-<slug>/`。一轮一个日期目录，跨线轮必须在 README 写清服务哪几条线。
- **轮三件**（模板：[round-template](../templates/topics/round-template/README.md)）：
  1. `question-list.md`：本轮只问 3–7 个问题，每题写清「什么结果会让我改判断」。
  2. `evidence-summary.md`：读到了什么；逐条写清它支撑/推翻了哪条 `L/E`，证据等级与「不能说明什么」。
  3. `changes.md`：改了哪几处（`sources.md` / `claims.md` / 子主题 / `conclusions` / 交付物）、为什么；没收口的写「还缺什么 + 关闭条件」。
- **收口**：三件齐 + 对应 `claims.md`/子主题/必要时的 `conclusions` 更新 + [state.md](../status/state.md) / [current.md](../status/current.md) / [state-log.md](../status/state-log.md) 同步 + `python3 meta/tools/check_repo.py` 0 errors / 0 warnings；之后轮目录只读（除非更正说明）。
- **并列写**：同一轮内每条线各自独占自己的目录；`registry.md`、`state.md`、`current.md`、`README.md` 等共享账本由合并阶写一次（[working-agreements](../workflow/working-agreements.md)）。跨线源不复制，统一回指 `00_src/` 卡片。
- **新线骨架**：新开 `RE-NN` 先按 [registry](../status/registry.md) 走 ADR + 登记，再从现有 `re-NN-*` 线复制 `README.md` / `claims.md` / `sources.md` / `frontier.md`；README frontmatter 写 `line: RE-NN`。`subtopic-template` 只用于子主题，不用于开线；至少两条线稳定运行后再抽专门 line 模板。

以下保留本仓既有的主题生长与入档细节。

每个派不是一篇静态综述，而是一个持续生长的研究面。每个派根目录有四个文件，外加可增长的子主题：

- `README.md`：稳定综合。核心主张、边界、硬证据、开放问题。只在判断被改变时改写。
- `frontier.md`：活页。前沿问题、信号源、检索式、候选队列、入档判据、最近扫描。可以频繁更新。
- `claims.md`：本派局部结论（`L-xx`），跨派/交付物才升 `E-xx`。
- `sources.md`：本派卡片索引。

`README` 回答「我们现在信什么」；`frontier` 回答「下一步查什么、为什么」。

派内可以再有子主题：`10_topics/re-NN-<派>/<子主题>/README.md`。子主题可以有自己的 `frontier.md`；派 `frontier.md` 只汇总，不重复子主题正文。

## 1. 前沿问题从哪来

- `README.md` 的「开放问题」。
- `conclusions.md` 的「冲突 / 存疑」。
- 相邻派的边界问题（例：02 的误报 vs 01 的过剪枝）。
- 工程侧的真实失败（如果有）。
- 新论文与旧结论的张力（例：E-01 vs E-12 的 C-04）。

每条前沿问题要写成**可判定**的句子：能说清「什么结果会让它前进/后退」。写不成，就还是口号。

## 2. 信号源分三级

| 级别 | 例子 | 用法 |
|---|---|---|
| T1 一手 | 顶会/顶刊论文、官方 benchmark、可复现代码 | 可入卡、可升「已核」 |
| T2 近端 | arXiv 近 6 个月、实验室 blog、工程复盘 | 先入候选；读摘要后可入卡 |
| T3 二手 | 综述、公众号、推文 | 只作索引；引用标「转述 / 待核」 |

**综述摘要不等于论文结论。** T3 只用来找线索，不用来下判断。

## 3. 检索式

每派在 `frontier.md` 写 4-6 条固定查询：核心词 + 机制词 + 评测词。每季度改一次。检索时同时做：

- **关键词**：arXiv / Google Scholar / 会议 proceedings。
- **雪球**：从现存过门论文的参考文献与引用，往回/往前各一层。
- **Benchmark 反查**：谁在 SOTA，用了什么 harness，失败案例是什么。
- **作者/实验室跟踪**：本派核心作者的新工作。

## 4. 入档判据

**前置：先查 [来源黑名单](excluded-sources.md)，命中的源不读、不引、不建卡。** 一条候选只有满足以下之一才建卡：

1. 会改变某条 `E-xx / Q-xx / C-xx` 或派内 `L-xx` 的可信度。
2. 会填一个 `README.md` 的开放问题。
3. 会推翻一个派的边界判据。

否则只留在 `frontier.md` 的候选队列，不建卡。**不要为「看起来覆盖了」建卡。**

**配比纪律（2026-11-09）**：

- 建卡前先填 `evidence_role`：`execution-test` 优先；`mechanism-only` / `harness-evidence` / `boundary-ruler` 只有在填具名 G 或改变某条判断时才建卡。
- 每新增 3 个来源，至少 2 个能把本体当被测变量（`execution-test`），或明确填掉一个具名 G；否则留在 frontier。
- `harness-evidence` / `boundary-ruler` 不新开子主题；只进现有子主题或 frontier。
- 这条是注意力配额，不是质量评级：C 类证据可以很有价值，但不能让它们占满结构。

## 5. 入档流程

```
候选 → 卡片（00_src/）→ 派 sources.md → 派 claims.md → 子主题 README 的 delta
     →（只有跨派/交付物）conclusions 更新 → 交付物重抽
```

- **本地优先**：派内新判断先写 `<派>/claims.md`；不要直接改 `conclusions.md`。
- 卡片的 `provenance` 必须写清：原文正文 / 原文摘要 / 综述转述。
- 卡片修正了旧判断 → 在 `updates:` 列出所有要回改的主题页，并逐页改。
- 派 README 只在判断被改变时改写；否则只更新 `frontier.md` 与 `sources.md`。
- 新派不轻易开：先在 `conclusions.md` 记「悬空结论」，累积三条以上再立派。

## 6. 节奏（扫描习惯，不是开轮触发器）

- **每周**：每派 30 分钟扫描，更新 `frontier.md` 的「最近扫描」。
- **每月**：把候选队列里 ≥3 条同向的证据合成一次，决定是否改 `claims` / 子主题 README；只有跨派才改 `conclusions`。
- **每季度**：重排优先级，检查是否有派需要拆分/合并；更新检索式。

以上只是扫描与复盘的节奏。**是否写新判断、是否改 E、是否开刷新轮，只看 §0 的证据触发和 [gates.md](./gates.md)**；不到触发量就只更新 `frontier.md`，不要为日历制造新结论。

## 7. 反模式

- 用综述摘要当论文结论。
- 追热点但说不出改变哪条判断。
- 只加卡，不改 `README` / `conclusions`。
- 把 `frontier.md` 写成第二篇综述——它只放「下一步做什么」。
- 为「看起来完整」创建空文件或占位小节。

## 8. 子主题与素材类型

- **子主题**：派 README 只做地图；子主题 README 只做 index/dashboard；详细机制、发现、路线分别放 `mechanism.md` / `findings.md` / `frontier.md`。成立条件（满足其一）：有自己的判断与边界；≥2 张卡片共享同一子机制；需要自己的 frontier。不预建空子目录。见 [ADR 0003](../adr/0003-subtopics-and-source-types.md) 与 [§10](#10-readme-是-index不是正文)。
- **素材类型**：论文在 `00_src/papers/{arxiv_id}-{slug}/`（`<stem>.pdf` / `card.md` / `digest.md` / `figures/`）；开源在 `00_src/open-source/{org}-{repo}/`；规范标准/生产案例/一线工程实证/非 arXiv 顶会分列 `00_src/{standards,production,engineering,conferences}/`（卡与原文同名 `.card.md`，总账见 `00_src/manifest.md`）。都用 `source_type` 区分。
- **证据天花板**：博客/工程的 `已核` 只指「作者报告了 X」；一般规律默认 `推测`。见 [source-types](source-types.md)。

## 9. 子主题的 prompt / run

- 子主题可以有一个 `prompt.md`：问题、输入、输出格式、证据规则。
- 每次运行把输出写到 `runs/YYYY-MM-DD-<slug>.md`，不要直接改 README。
- run 必须带 `prompt` / `model` / `sources` / `claims_changed`。
- 审 run 后，结论才进 `claims.md` / README；run 保留作审计轨迹。
- 模板见 [subtopic-template](../templates/topics/subtopic-template/README.md)。

## 10. README 是 index，不是正文

内容一多，README 会同时变成索引、正文、证据表和路线图，结果是：**看不见「发现了多少」「还缺什么」「下一步看什么」**。所以三类 README 各司其职：

| README | 角色 | 只放 |
|---|---|---|
| 根 `README.md` | 门厅 / router | 这是什么、从哪开始、当前状态；细节全链走 |
| `10_topics/re-NN-<派>/README.md` | 派地图 | 子主题表 + 每页状态 + 本派 top claims；不展开机制 |
| `10_topics/re-NN-<派>/<子主题>/README.md` | dashboard | 覆盖范围、已发现/未发现/下一步计数、当前判断、文件地图 |

### 子主题四件套

```
10_topics/re-NN-<派>/<子主题>/
├── README.md       # index：dashboard + 当前判断 + 文件地图（一屏以内）
├── findings.md     # 发现索引：F1… 一行一条，带等级与链接
├── findings/       # 可选：每条/每组发现的详细证据（超过 ~5 行就拆）
├── frontier.md     # 未发现（G）+ 下一步（N）+ 候选/检索式
├── mechanism.md    # 可选：机制怎么跑（稳定综合）
├── prompt.md       # 可选：常驻研究 prompt
└── runs/           # 可选：按日期输出
```

**判断放哪**：

- `findings.md`：已经能站住的判断。每条带 `F` 编号、等级、条件、反例/边界、来源。
- `frontier.md`：还没站住的判断 + 下一步。`G` 是 gap（缺什么、为什么重要、关闭它需要什么、去哪找、优先级）；`N` 是 next（候选论文/检索式/来源、预期改变哪条 F/G、成本）。
- `mechanism.md`：机制的结构化描述；不写“我们信什么”，只写“它怎么跑”。

**编号是局部的**：`F1` / `G1` / `N1` 只在当前子主题内唯一；跨页引用带路径，例如 `action-gate/F3`。

**长度纪律**：README 一屏以内（约 60–80 行）。超过就说明内容该下沉到 `findings/` 或 `mechanism.md`，不要靠加长 README 解决。

**迁移规则**：

1. 先迁“重”页（有 ≥3 条判断或 ≥2 个未解决 gap 的页）；薄页只加 dashboard，不硬拆。
2. `findings.md` 先做索引；某条发现超过 ~5 行或需要独立证据表，再拆到 `findings/<slug>.md`。
3. 不预建空 `findings/`、`mechanism.md`、`runs/`。
4. 迁完一页，回改派 README 的子主题表与 `sources.md`，并在卡片 `updates:` 登记（如果判断变了）。
