---
status: draft
updated: 2026-11-28
line: RE-02
---

# 02 判定派：怎么知道它做错了

> **2026-11-28 源头质量对账**：原 Ontology Catch（E-02）与 OA-RAG（E-03）仍留作历史撤回记录，原 `open-ontologies` 已于 2026-11-28 移出；**本派现由两条完整现役跨派结论支撑**：**`E-37`**（运行期证据图 `VeriGraph` `admitted` + 旁路三元组核查 `GraphRail` `probation`）与 **`E-38`**（双工业 SHACL 参考引擎 `RDFLib/pySHACL` + `TopQuadrant/shacl` + `NL2SHACL-Bench` + `HRKG-HD` + `Trust LLM Judges` 裁判放水实证）。

## 核心主张

**判据必须外部、且必须可度量。**

「挂个本体就变准」是本派最想否掉的直觉。判定器本身也是一个会犯错的法官：它会漏掉错误，也会把正确答案标错，并把 agent 推去「修复」本来没错的东西。本派的工程问题不是「用不用本体」，而是**这条漏检/误报曲线在哪、代价是什么**。

## 子主题地图

> **计数只写在子主题 dashboard**（`<子主题>/README.md`）与 `findings.md`；本表不抄数字，避免派级与叶级漂移。

| 子主题 | 回答什么 | 状态 | 计数 | 先读 |
|---|---|---|---|---|
| [checker](./checker/README.md) | 输出后：本体当语义判据，漏检/误报怎么换 | `draft`，已拆 F/G | **不在此抄数** → dashboard | dashboard |
| [evidence](./evidence/README.md) | 输出时：答案带什么证据、接地等级怎么报 | `draft`，已拆 F/G | **不在此抄数** → dashboard | dashboard |
| [calibration](./calibration/README.md) | 判定器的曲线与代价 | `seed`，已拆 F/G | **不在此抄数** → dashboard | dashboard |

**薄页（<2 篇独立来源）**：calibration（1 篇 `2609.12002` `probation`，原 E-02 作历史）。`checker`（`pySHACL` + TopQuadrant/shacl 双引擎源码 + HRKG-HD `probation`）与 `evidence`（VeriGraph `admitted` + GraphRail `probation`）已于 2026-11-14 退出薄页。薄页只作候选/边界，不承担稳定判断；退薄页页仍受各源 `probation` 限定。

## 本派当前判断

- **运行期证据图 + 轨迹监督已达可控试点，但须防「伪高接地」与直连掉分（`E-37`）**：`VeriGraph-8B` 在 4 表格基准以 Typed Provenance DAG + 轨迹 SFT 达 Overall `73.68` / GR `87.61%`（去掉轨迹 SFT 暴跌至 `37.78` 却刷出 `95.01%` 伪高 GR）；`GraphRail`（`probation`）揭露 EM 答对轨迹仍有 `19.6%–55.1%` 过程无据错，0.5B 抽词 + 六态表离线召回 `85.4%–97.2%`，但在线直连刚性 ReAct 反降 `3.0pp`。详见 [evidence](./evidence/README.md)。
- **双开源 SHACL 参考引擎均带空靶/错码假通过陷阱，LLM 绝对裁判呈系统性能力依赖放水（`E-38`）**：`pySHACL` 与 `TopQuadrant/shacl` 在 `focusNodes.isEmpty()` 时均默认返回 `conforms=true`，且 Jena `DASH.FailureResult` 不反转 `sh:conforms`；LLM 绝对打分裁判对强模型错案放水率随能力升高（`r=0.83–0.98`，5 异构投票仍留 `20.7%–44.9%` FPR），长文语义核查（`HRKG-HD`）算力开销大只宜离线旁路。详见 [checker](./checker/README.md) 与 [calibration](./calibration/README.md)。
- **输出校验必须六类 + 三态 + 负控制（`E-27` / `02-L10`）**：`pass` 只在 `targeted > 0 && skipped == 0` 且无 `FailureResult` 时成立，避免空转污染分母。详见 [output-validation](./checker/output-validation.md)。
- **误报与漏检谁更贵取决于代价比 `r`（`02-L3`，`推测`）**：漏检放过错误，误报触发错误修复；安全关键域与普通问答的 `r` 不同，没有代价比与标注集就无法选操作点（原 E-02/E-03 已撤回，仅作历史设计对照）。

## 何时用 · 何时别用

**用**：产出可被结构性检查（有 schema、有约束、有可查的关系）；需要在不看全量人工复核的前提下筛出可疑项。

**别用**：判定器与生成器同源（自我审核几乎总失效）；没有标注集就无法知道曲线，此时判定器只是给人一种安全感。

## 本目录怎么长

| 文件/目录 | 作用 |
|---|---|
| `README.md` | 本页：派地图 + top claims；不展开机制 |
| [claims.md](./claims.md) | 本派局部结论账本（`02-Lx`） |
| [sources.md](./sources.md) | 本派 digest/card 索引 |
| [frontier.md](./frontier.md) | 本派候选队列 |
| `<子主题>/README.md` | dashboard：覆盖/计数/当前判断/文件地图 |
| `<子主题>/findings.md` | 该子主题的发现与证据 |
| `<子主题>/frontier.md` | 该子主题的 gap/next |
| `<子主题>/mechanism.md` | 机制怎么跑（按需） |

## 持续挖掘

派级前沿、检索式与候选见 [frontier.md](./frontier.md)；子主题的 gap/next 在各自 `frontier.md`。
