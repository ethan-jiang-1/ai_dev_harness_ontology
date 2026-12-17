---
updated: 2026-12-17
---

# 00_src/AGENTS.md — 来源层质量定义与入库操作门禁

> **裁决顺序（[ADR 0012](../meta/adr/0012-instruction-layer-single-home.md)）**：[CHARTER](../CHARTER.md) > [meta/schema](../meta/schema.md) / [meta/rules](../meta/README.md) > 根目录 [AGENTS.md](../AGENTS.md) > 本页 > 各 lane README。本页是进入 `00_src/` 写入、核验或清退时的**薄门禁卡**，不复制上游规则表与计数，冲突一律以高位为准。

## 1. 什么叫「高质量源」（Q1–Q4 定义 + 四张即刻拒入红牌）

本仓只为「能改变或锚定工程判断的高信噪比一手证据」建目录。一条源材料达到 **`admitted` 高质量**，必须同时满足四维质量定义（对应 [CHARTER §4](../CHARTER.md#4-素材准入material-gate) 五门；**判据以 CHARTER 为准**，本节只列操作质量线）：

- **Q1 一手可核（Primary & Grounded）**：直读原始 PDF、完整网页快照或 pinned commit 源码；每个数字必带样本量、模型/基线与原文表/节锚点，代码判断必落到精确 `file:symbol`（严禁摘要当精读、二手综述转述、或凭 README 宣称定级执行引擎）。
- **Q2 信源公信与真执行面（Authoritative & Non-Toy）**：只认顶级会议/研究机构、标准基金会、对 AI coding agent / harness 有深度实战的一线工程团体与高信誉技术 KOL；**必须触及真实代码、控制面、生产规模或可复现受控实验**。
- **Q3 时效活性与独立影响（Liveness & Independent Impact）**：满足 G1/G2，且满足 G3（`≥ 2` 条独立信号，至少 1 条 I1–I3）；只有单条信号的按 CHARTER §4.2 归 `signal`（不建目录）。新发 `< 6` 个月的源仅在同时满足 CHARTER §4.4.3（高公信力 I1/I2/I3 之一 + 真实可执行评估）时才可标 **`admitted (probation)`**，自卡片 `first_admitted` 起 6 个月内补第二独立信号；例外只按 [decisions](../meta/records/decisions.md) 登记，不由本卡外推。
- **Q4 诚实边界与反例同权（Honest Ceiling & Failure Disclosure）**：必须显式写清「这些数字/代码**不能说明什么**」、已知失败模式/绕过与证据天花板（规范标准只定词不证效、单厂生产报告不跨厂外推、工程博客不因作者名气升档）。

**四张反噪声红牌（命中任一即刻拒入，严禁建 `00_src/` 目录）**：
1. **纸面玩具与纯合成模拟**：脱离真实代理回路、真实工具面或真实代码库的合成模拟/概念空谈（先例：`CASEL`、`Controlled Variation Space`）。
2. **卖货软文与无复现公关**：厂商产品发布公告、无对照实验/无源码的 ROI 自证文、Gartner/咨询公司白皮书与 SEO 盘点。
3. **无锚观点帖与二手综述**：没有可核代码、基准数字、生产规模或失败披露的个人随笔、社媒热帖、转述合集。
4. **改不动判断的无关噪声**：过不了 [黑名单](../meta/rules/excluded-sources.md)（命中即禁读禁引），或说不清「将改变/补强/反驳 `10_topics/` 哪条 `L/E` 或关闭哪个 gap」的素材（未过门线索只记对应派 `frontier.md`，不建 `00_src/` 目录）。

## 2. 按认知分工落唯一 Lane（[ADR 0018](../meta/adr/0018-src-epistemic-lanes.md)，严禁再建 `00_src/web/`）

| 材料性质 | 唯一落点 | 证据天花板 | 必备产物 |
|---|---|---|---|
| arXiv 论文 | `00_src/papers/{arxiv_id}-{slug}/` | `已核（论文）` | 原文 PDF + `paper.md` + `card.md` + `digest.md`（含 `enabler` 与固定 `§4/§5/§6/§8`） |
| 开源代码仓 | `00_src/open-source/{org}-{repo}/` | `已核（代码）` | `card.md`（pin full/short SHA，不 vendor）+ `code-map.md` + `digest.md`（含执行 vs 装饰定级） |
| 规范标准（N 层） | `00_src/standards/{std}/` | **只定词与合格性，绝不证效果** | 原文/条款摘录 + `<stem>.card.md`（必含 `liveness` 现行维护证据） |
| 企业生产案例 | `00_src/production/{org}-{slug}/` | 单厂存在性与条件，不跨厂外推 | 原文快照 + `<stem>.card.md`（必含规模量化 + 失败/局限披露） |
| 一线工程实证博客 | `00_src/engineering/{org}-{slug}/` | 工程实测/失败复盘，不因名气升档 | **原文完整快照** + `<stem>.card.md`（必过 §4.4.4 二维防噪门与 [engineering/README](./engineering/README.md) 红牌） |
| 非 arXiv 顶会论文 | `00_src/conferences/{conf}-{slug}/` | `已核（论文）` | 原文 PDF + 正文 MD + `<stem>.card.md`（卡即完整消化） |

模板按材料类型取自 [meta/templates/src/](../meta/templates/src/)（论文 `paper-card`/`paper-digest`；材料卡 `material-card`；开源 `open-source-card`/`digest`/`code-map`）；详细书写骨架见 [00_src/README.md](./README.md)。

## 3. 写卡与消化硬底线

> 准入五门与 `signal` 规则见 [CHARTER §4](../CHARTER.md#4-素材准入material-gate)；唯一 signal 留痕例外见 [CHARTER §5 EX-02](../CHARTER.md#5-唯一例外)。

- **原文只读、文体纯干货**：严禁改写已落盘的 `*.pdf`、`paper.md` 或网页原文快照；本层服务 Agent 检索与事实取用，不写面向终端读者的导读、故事或建议。
- **准入五字段齐备**：每张入库卡必须写满 `admission` / `gate_checked` / `impact_evidence` / `liveness` / `provenance_type`；`admitted (probation)` 另必填不可变 `first_admitted`（首次准入日，不因复核重置）。`status` 等字段枚举严守 [meta/schema](../meta/schema.md)（禁用自造枚举值）。
- **严分三层陈述**：严格区分「作者宣称 / 实测事实 / 读者推断」；所有核心数字须回 PDF/原文表逐字复核（防转码表格错位），不得把 `signal` 线索静默升格为目录。

## 4. 改完 `00_src/` 必做的四步收口

1. **双账同步**：登记全仓总目录 [00_src/manifest.md](./manifest.md) 与对应 lane 索引（`papers/manifest.md`、`open-source/README.md` 或 `00_src/README.md`）。
2. **单向顺流**：更新对应派 `10_topics/re-NN-<派>/sources.md`（论文/开源链 `digest.md`，材料卡 lane 链 `.card.md`）；仅当改变判断时再顺流推进 `claims.md (L)` → `conclusions.md (E)` → `evidence-anchors` / `objects` / `execution-forms`，**不在 `00_src/` 里越层改交付物**。
3. **清退留墓碑**：淘汰不合规或未转正源时严禁静默删除，须在 `meta/records/audits/` 建 tombstone、写入 [excluded-sources.md](../meta/rules/excluded-sources.md) 并清零全仓无 caveat 旧引用。
4. **门禁验证**：运行 `python3 meta/tools/check_repo.py`，达到 **Exit 0（0 errors / 0 warnings）** 方可收口。
