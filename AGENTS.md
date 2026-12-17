# AGENTS.md

> **最高裁决链（[ADR 0012](./adr/0012-instruction-layer-single-home.md)）**：[CHARTER](./CHARTER.md) > [meta/schema](./meta/schema.md) / [meta/rules](./meta/README.md) > 本页（全局路由） > 工位门禁卡（[00_src/AGENTS](./00_src/AGENTS.md) · [10_topics/AGENTS](./10_topics/AGENTS.md) · [20_deliverables/AGENTS](./20_deliverables/AGENTS.md)） > 各层 README。
> **宪章核心**：本仓库是研究档案——只做消化、组织、研究，不做实施；交付物是文档，不是代码。修改宪章需用户明确同意。

## 主干信息流（1 + 3 工位门禁体系，[ADR 0010](./adr/0010-three-layer-information-flow.md)）

```text
00_src/（给 Agent 的干货）──digest──▶ 10_topics/（给 Agent+人的判断）──抽取──▶ 20_deliverables/（给人的成品）
   └─ 00_src/AGENTS.md                  └─ 10_topics/AGENTS.md                   └─ 20_deliverables/AGENTS.md
```

- **判断顺流而下，证据逆流而上**：进入任一工位动笔前，**先读该目录的 `AGENTS.md`**；各层细则、质量定义与品控核对单下沉在对应工位 `AGENTS.md`，本页不重复复述，也不硬编码任何动态计数（唯一计数与下一步目标见 [meta/state](./meta/status/state.md#当前目标下一步做什么)）。
- 任何改动都该让某条判断更清楚、更有证据，或更可证伪。

## Fresh agent 冷启动（3 步）

> 人看 [README](./README.md) → [START](./20_deliverables/START.md)；Agent 走本页 → [CHARTER](./CHARTER.md) → [meta/README](./meta/README.md) → 目标工位 `AGENTS.md`。

1. **找准目标与边界**：先查 [state.md](./meta/status/state.md#当前目标下一步做什么) 与目标 `SCOPE.md` / 派 README；答不了标 `gap`，不偷换问题。
2. **先过质量与黑名单门**：采/引前必查 [excluded-sources.md](./meta/rules/excluded-sources.md)；准入五门与二维防噪以 [CHARTER §4](./CHARTER.md#4-素材准入material-gate) 为唯一权威。
3. **对齐术语与字段**：研究假设见 [THESIS](./THESIS.md)，术语见 [GLOSSARY](./GLOSSARY.md)，字段枚举见 [schema](./meta/schema.md)，加载集见 [loading](./meta/workflow/loading.md)；搜索/统计排除 `.tmp-venv/` 与 `.pi/`。

## 任务路由（唯一总表）

| 你在做什么 | 落点 | 必先加载 |
|---|---|---|
| **交付物被指错 / 有缺口** | **常设修复回路（下节）** | 被指页 + 对应 E 行 + digest |
| **源材料入库 / 读码 / 消化 / 清退** | `00_src/{papers,open-source,standards,production,engineering,conferences}/`；总账 [00_src/manifest](./00_src/manifest.md) | **[00_src/AGENTS](./00_src/AGENTS.md)** + [00_src/README](./00_src/README.md) + [ADR 0018](./adr/0018-src-epistemic-lanes.md) |
| **综合判断 / 写子机制 / 升 L→E / 管前沿** | `10_topics/<派>/` 与 [conclusions](./10_topics/conclusions.md) / [seams](./10_topics/seams.md) / [execution-forms](./10_topics/execution-forms.md) / [objects](./10_topics/objects.md) / [evidence-anchors](./10_topics/evidence-anchors.md) | **[10_topics/AGENTS](./10_topics/AGENTS.md)** + 该派 README/claims + [topic 协议](./meta/workflow/topic-research-protocol.md) |
| **制作 / 改写对外交付物与 SVG** | `20_deliverables/{01,02,03,10}-*/`（[START §4](./20_deliverables/START.md) 映射） | **[20_deliverables/AGENTS](./20_deliverables/AGENTS.md)** + 该份 `SCOPE.md` + [品控五条](./meta/rules/conventions.md#交付物内容品控五条) |
| **写推进计划 / 查扩展与并发** | `meta/plans/YYYY-MM-DD-<slug>.md`（`plan_status: active` ≤ 1） | [plans](./meta/plans/README.md) + [扩展点](./meta/workflow/extension-points.md) + [协作约定](./meta/workflow/working-agreements.md) |

## 修复回路（交付物被指错时的常设路径）

**修复先走上游，严禁在交付物里直接补判断：**

1. **定位**：找到被指页的承重句与背后 `E-xx`（无 E 则是新判断，跳第 3 步）。
2. **核证**：读该 E 链的 `digest.md` §4/§5（或材料卡正文）。上游足够 → 错在抽取/表述，跳第 5 步。
3. **补证**：按 [00_src/AGENTS](./00_src/AGENTS.md) 查黑名单并过 `CHARTER §4`；过门建卡/digest，不过记对应派 `frontier.md`。
4. **升判断**：按 [10_topics/AGENTS](./10_topics/AGENTS.md) 先写本派 `claims.md (L)`，跨派或供交付再升 `conclusions.md (E)` 并同步五件套与卡片 `updates:`。
5. **回写**：按 [20_deliverables/AGENTS](./20_deliverables/AGENTS.md) **整节换血重写**受影响段落与 SVG（改图必实渲目视复核），维持自包含与品控五条。
6. **收口**：跑 `python3 meta/tools/check_repo.py` 达 **Exit 0（0 errors / 0 warnings）**，过 [checklist](./meta/workflow/checklist.md)，同步 [state](./meta/status/state.md)。

**完成判据**：被指句可逐字追到 `admitted` 源的 digest/卡且条件一致；追不到则明标 `推测` 或 `gap` 并在 `frontier.md` 写明关闭条件。

## 三条全局硬规矩

1. **主张必带证据等级**：`已证 / 已核 / 推测 / 存疑`，未写一律按 `推测`（[schema §3.1](./meta/schema.md#31-证据等级四档)）。
2. **严分一手与转述**：引 `00_src/` 原文或 arXiv 编号；转述标「转述自 X」+ `待核` 且不扩散；综述摘要不等于论文结论。
3. **反例与正例同权重**：冲突证据照样入库，在 `conclusions.md` 保留 `C-xx` 张力条目。

## 全局护栏（看到就停）

- 写业务代码 / 引擎 / demo / CI → **停**。唯一例外是 `meta/tools/` 只读自检（[ADR 0005](./adr/0005-repo-self-check.md)）；外部实验放仓外以 `EXP-xxx` 回链，需用户明确同意。
- 为「看起来完整」建空文件或占位小节 → **停**。
- 要求用户提供客户资产 / 人 / 价 / 签核的 gate → **停**，除非用户明确同意（[ADR 0007](./adr/0007-no-external-asset-gate.md)）。
- 任一自检门禁报红（`check_repo.py` 非 0）→ **停**，修绿前不提交、不宣称完成。
