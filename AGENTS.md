# AGENTS.md

> **最高裁决链（[ADR 0012](meta/adr/0012-instruction-layer-single-home.md)）**：[CHARTER](./CHARTER.md) > [meta/schema](./meta/schema.md) / [meta/rules](./meta/README.md) > 本页（全局路由） > 工位门禁卡（[00_src/AGENTS](./00_src/AGENTS.md) · [10_topics/AGENTS](./10_topics/AGENTS.md) · [20_deliverables/AGENTS](./20_deliverables/AGENTS.md)） > 各层 README。
> **宪章核心**：本仓库是研究档案——只做消化、组织、研究，不做实施；交付物是文档，不是代码。修改宪章需用户明确同意。
> **改判与规则边界**：改已有 E/L 的方向、证据等级（`已证/已核/推测/存疑`）或撤回，改 CHARTER、准入/黑名单规则、RE 号段或新线/新顶层目录、例外，由用户（owner）裁决并登记 [decisions](meta/records/decisions.md)；agent 在既有规则内按证据新增/修订 L、按路线 B 升 E，并做结构、索引、账本与门禁同步（见 §2）。**不要通读全库**：按 §3 的路由只加载需要的文件，超出先说明为什么。

## 1. 主干与冷启动

```text
00_src/（给 Agent 的干货）──digest──▶ 10_topics/（给 Agent+人的判断）──抽取──▶ 20_deliverables/（给人的成品）
   └─ 00_src/AGENTS.md                  └─ 10_topics/AGENTS.md                   └─ 20_deliverables/AGENTS.md
```

- **判断顺流而下，证据逆流而上**：进入任一工位动笔前，先读该目录的 `AGENTS.md`；每层细则在家门口，本页不重复动态计数。
- **人看** [README](./README.md) → [START](./20_deliverables/START.md)；**Agent 走** 本页 → [CHARTER](./CHARTER.md) → [meta/README](./meta/README.md) → 目标工位 `AGENTS.md`。
- **先看热区与索引**：[current](meta/status/current.md)（现在做什么/边界）、[registry](meta/status/registry.md)（六条 RE 线）、[state](meta/status/state.md)（唯一计数账本）、[open-items](meta/status/open-items.md)（欠账）。
- **规则与流程**：写作口径 [conventions](meta/rules/conventions.md)，轮次流程 [process](meta/rules/process.md)，提交闸门 [gates](meta/rules/gates.md)，词表 [GLOSSARY](./GLOSSARY.md)，假设 [THESIS](./THESIS.md)，加载集 [loading](meta/workflow/loading.md)。

## 2. 写边界

| 动作 | 谁能做 |
|---|---|
| 改 README / 索引 / 链接 / 模板 / 门禁 / `meta/status` 账本的结构与指针 | agent（门禁全绿、不改变判断方向） |
| 按既有流程落源、写卡 / digest、同步 `sources.md` / `claims.md` 与交付物表述（附证据与 changes；含按现有门槛新增 L/E、升 L→E） | agent |
| 改已有 E/L 的方向/证据等级或撤回、**CHARTER**、准入/黑名单规则、RE 号段/新线/新顶层目录、例外 | **user（owner）**；agent 只给提案并记 [decisions](meta/records/decisions.md) / [open-items](meta/status/open-items.md) |
| 写 `meta/records/` 案卷 | 只追加，不改写旧记录（更正另起一行） |

## 3. 任务路由（唯一总表）

> **全局前置（写仓库时）**：改动任何文件前，先过 [CHARTER](./CHARTER.md)、[schema](./meta/schema.md)、[gates](meta/rules/gates.md) 与目标工位 `AGENTS.md`；只读查询（找结论、核数字、读状态）按 [loading 的停止点](meta/workflow/loading.md#0-先定停止点) 加载，不先加载整套写入闸门。本表只列**任务特有加载**，不是全部必读清单。

| 你在做什么 | 只读这些 | 落点 / 完成判据 |
|---|---|---|
| **只读查询：找判断 / 核一个数 / 读一份源或交付物** | 找判断：[conclusions](10_topics/conclusions.md) 的 E 行；核数：[evidence-anchors](10_topics/evidence-anchors.md) → 该 E 的 `digest.md` §4/§5 或材料卡正文；读源：默认 `digest.md`（材料卡 lane 读卡）；读交付：[20 README](20_deliverables/README.md) 的阅读顺序 + 该份 `01-chapters/02-guide.md` 的「不要先读」 | 停在哪即止；不读全库、未触发的派/原文；需要改动再升级到下表写任务 |
| **交付物被指错 / 有缺口** | 被指页 + 对应 `E` 行 + 该 E 的 `digest.md`；再读 §4 | 走修复回路，回写交付物与账本 |
| **源材料入库 / 读码 / 消化 / 清退** | [00_src/AGENTS](./00_src/AGENTS.md) + [00_src/README](./00_src/README.md) + [ADR 0018](meta/adr/0018-src-epistemic-lanes.md) | `00_src/{papers,open-source,standards,production,engineering,conferences}/`；总账 [manifest](./00_src/manifest.md)；清退留 tombstone |
| **综合判断 / 写子机制 / 升 L→E / 管前沿** | [10_topics/AGENTS](./10_topics/AGENTS.md) + 该派 README/claims + [process](meta/rules/process.md) + [registry](meta/status/registry.md) | `10_topics/re-NN-<派>/` 与 [conclusions](./10_topics/conclusions.md) / [objects](./10_topics/objects.md) 等五件套；改档先看决策权边界 |
| **制作 / 改写对外交付物与 SVG** | [20_deliverables/AGENTS](./20_deliverables/AGENTS.md) + 该份 `SCOPE.md` + [品控五条](meta/rules/conventions.md#交付物内容品控五条) | `20_deliverables/{01,02,03,10}-*/`；改 SVG 必实渲目视复核 |
| **写推进计划 / 查增长与并发** | [plans](meta/plans/README.md) + [扩展点](meta/workflow/extension-points.md) + [协作约定](meta/workflow/working-agreements.md) | `meta/plans/YYYY-MM-DD-<slug>.md`（`plan_status: active` ≤ 1） |
| **评估新 Agent 是否看得懂 / 验证入口改动** | [fresh-agent 审计记录](meta/records/2026-12-17-fresh-agent-clarity-review.md) + [gates](meta/rules/gates.md) | 逐题留证，分清机械检查、独立冷读与真人结果 |

## 4. 修复回路（交付物被指错时的常设路径）

**修复先走上游，严禁在交付物里直接补判断：**

1. **定位**：被指页 + 承重句 + 背后 `E-xx`（无 E 则是新判断，跳第 3 步）。
2. **核证**：读该 E 链的 `digest.md` §4/§5（或材料卡正文），数字与条件逐字比对。上游足够 → 错在抽取/表述，跳第 5 步。
3. **补证**：按 [00_src/AGENTS](./00_src/AGENTS.md) 查黑名单并过 `CHARTER §4`；过门建卡/digest，不过记对应派 `frontier.md`。
4. **升判断**：按 [10_topics/AGENTS](./10_topics/AGENTS.md) 先写本派 `claims.md (L)`，跨派或供交付再升 `conclusions.md (E)` 并同步五件套与卡片 `updates:`。
5. **回写**：按 [20_deliverables/AGENTS](./20_deliverables/AGENTS.md) **整节换血重写**受影响段落与 SVG；维持自包含与品控五条。
6. **收口**：过 §5 全部门禁，同步 state/current/open-items/state-log 与需回改的 README/AGENTS。

**完成判据**：被指句可逐字追到 `admitted` 源的 digest/卡且条件一致；追不到则明标 `推测` 或 `gap` 并在 `frontier.md` 写明关闭条件。

## 5. 提交前闸门

1. 跑 `python3 meta/tools/check_repo.py`，达到 **Exit 0（0 errors / 0 warnings）**；非 0 不提交。
2. 走 [gates](meta/rules/gates.md) 的完整清单；涉及搬移/改名时 `grep` 反查旧路径。
3. 账本一致：`state.md` 是唯一计数；`current.md` 只放目标与边界；`open-items.md` 只放欠账；`registry.md` 只放 RE 线；历史只写 `state-log.md` 与 `meta/records/`。
4. 提交信息末尾空行后写实跑结果：`Gate: python3 meta/tools/check_repo.py 0 errors / 0 warnings`。触发人裁的提交先登记 [decisions](meta/records/decisions.md) 并写 `Approved-by:`，不代签。

## 6. 三条全局硬规矩与护栏

1. **主张必带证据等级**：`已证 / 已核 / 推测 / 存疑`，未写按 `推测`（[schema §3.1](./meta/schema.md#31-证据等级四档)）。
2. **严分一手与转述**：引 `00_src/` 原文或 arXiv 编号；转述标「转述自 X」+ `待核` 且不扩散；综述摘要不等于论文结论。
3. **反例与正例同权重**：冲突证据照样入库，在 `conclusions.md` 保留 `C-xx` 张力条目。

- 写业务代码 / 引擎 / demo / CI → **停**。唯一例外是 `meta/tools/` 只读自检（[ADR 0005](meta/adr/0005-repo-self-check.md)）；外部实验放仓外以 `EXP-xxx` 回链，需用户明确同意。
- 为「看起来完整」建空文件或占位小节 → **停**。
- 要求用户提供客户资产 / 人 / 价 / 签核的 gate → **停**，除非用户明确同意（[ADR 0007](meta/adr/0007-no-external-asset-gate.md)）。
- 任一自检门禁报红（`check_repo.py` 非 0）→ **停**，修绿前不提交、不宣称完成。
