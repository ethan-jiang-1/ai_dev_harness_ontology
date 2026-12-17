# 图：交付物全套可视化图件索引（47 张 SVG · 分份完全自包含）

> 这些图不是装饰贴纸，而是「图文并茂、深入浅出」的骨架：每张图都在对应入口、核心章节、工程配方或机制卡里承担 5 秒看懂结构或数据的任务，均经过 XML 校验与 `rsvg-convert` 实渲目视核对。
>
> **分份自包含铁律（Check 11 硬门禁）**：顶层 `20_deliverables/_figures/` **仅保留 2 张共享门户总图**（供 `START.md` 与 `20_deliverables/README.md` 使用）；四份交付物（`01`/`02`/`03`/`10`）的全部图件严格收归各自 `_figures/` 子目录，**零跨份借图、零重复拷贝**——任何一份交付物目录均可独立拆分带走且图片 100% 完整。

## 1. 顶层共享门户总图（`20_deliverables/_figures/`，2 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [harness-six-seams-loop.svg](./harness-six-seams-loop.svg) | [START.md](../START.md) | 控制回路六道接缝一眼看懂图（供给/记忆 vs 校验 vs 外部硬闸） |
| [three-layers.svg](./three-layers.svg) | [START.md](../START.md) · [20_deliverables/README](../README.md) | 双视角分架总图（01/02/03 项目三层 + 10 业界实证）与零跳号契约 |

## 2. 01 现状决策图件（`01-capability-status/_figures/`，7 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [01-capability-map.svg](../01-capability-status/_figures/01-capability-map.svg) | [01 导读](../01-capability-status/01-chapters/02-guide.md) · [01 地图](../01-capability-status/01-chapters/03-map.md) | 十四项能力成熟度 A/B/C/D 总图 |
| [thin-vs-heavy-and-backfire.svg](../01-capability-status/_figures/thin-vs-heavy-and-backfire.svg) | [01 摘要](../01-capability-status/01-chapters/01-overview.md) | 薄点位语义 +54.6pp 阶梯 vs 强模型停查反噬（68%→31% / 1.86×）柱图 |
| [refusal-collapse-vs-hard-gate.svg](../01-capability-status/_figures/refusal-collapse-vs-hard-gate.svg) | [04 能力条目 §4.6](../01-capability-status/01-chapters/04-capabilities.md#constraint) | 六种动作防线实测对照条形图（各基准独立口径，标注单行投毒 0.0% 与跨步残余） |
| [compilation-breakeven-and-commit.svg](../01-capability-status/_figures/compilation-breakeven-and-commit.svg) | [04 能力条目 §4.3/§4.9](../01-capability-status/01-chapters/04-capabilities.md) | 证据编译盈亏命中公式 `p_min` 与进程外落盘闸延迟暂扣 / 并发 `<2` 拍板对照 |
| [pilot-acceptance-matrix.svg](../01-capability-status/_figures/pilot-acceptance-matrix.svg) | [06 验收与试跑](../01-capability-status/01-chapters/06-acceptance.md) | `01 × 10` 首期试点立项核对单（四类痛点 × 载体 × 人力封顶 × 硬止损线） |
| [seven-step-rating-flow.svg](../01-capability-status/_figures/seven-step-rating-flow.svg) | [07 决策记录](../01-capability-status/01-chapters/07-decision-record.md) | 七步定档判定流水线（A/B/C/D 与经典边界对照） |
| [k-ladder-marginal-curve.svg](../01-capability-status/_figures/k-ladder-marginal-curve.svg) | [03 K 阶梯参考](../01-capability-status/02-reference/03-k-ladder.md) | `K0–K4` 单论文实验条件边际衰减与三条防误读红线 |

## 3. 02 工程实施图件（`02-engineering-playbook/_figures/`，15 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [02-recipes-map.svg](../02-engineering-playbook/_figures/02-recipes-map.svg) | [02 地图](../02-engineering-playbook/01-chapters/03-map.md) | R0 准入体检 + 12 条工程配方选型总图 |
| [reference-architecture.svg](../02-engineering-playbook/_figures/reference-architecture.svg) | [02 摘要](../02-engineering-playbook/01-chapters/01-overview.md) | 端到端参考架构泳道图（R0/账本 + 实时回路 + 离线 CI/OBDA/归因旁路） |
| [control-plane-combos.svg](../02-engineering-playbook/_figures/control-plane-combos.svg) | [04 方法总览](../02-engineering-playbook/01-chapters/04-approach.md) | 共享治理底座一次定型、逐条灰度开闸与三条业务起步路线 |
| [readiness-triage-r00.svg](../02-engineering-playbook/_figures/readiness-triage-r00.svg) | [R0 准入体检](../02-engineering-playbook/02-recipes/01-readiness-r00.md) | 开工前 4+1 准入体检门禁与绿/黄/红三道分诊路由图 |
| [context-vs-compaction-tension.svg](../02-engineering-playbook/_figures/context-vs-compaction-tension.svg) | [R1–R3 知识](../02-engineering-playbook/02-recipes/02-knowledge-r01-r03.md) | 静态语义分化效应与历史压缩豁免槽（+S+C）稳态实测 |
| [evidence-dag-vs-self-report.svg](../02-engineering-playbook/_figures/evidence-dag-vs-self-report.svg) | [R4 证据契约](../02-engineering-playbook/02-recipes/03-judgment-r04-r05.md) | 运行期沙箱强绑定 DAG、伪高 GR 95% 陷阱与 0.5B 旁路六态核对 |
| [shacl-antivacuity-pipeline.svg](../02-engineering-playbook/_figures/shacl-antivacuity-pipeline.svg) | [R5 结构校验](../02-engineering-playbook/02-recipes/03-judgment-r04-r05.md) | 双 SHACL 防空靶四关包装器（显式三态）与长依赖语义异步旁路 |
| [constraint-defense-in-depth.svg](../02-engineering-playbook/_figures/constraint-defense-in-depth.svg) | [R6 动作闸](../02-engineering-playbook/02-recipes/04-constraint-r06-r08-r09.md) | 内生两死路 vs 外置四段防线纵深链路与精确盲区 |
| [r9-hold-state-machine.svg](../02-engineering-playbook/_figures/r9-hold-state-machine.svg) | [R9 落盘闸](../02-engineering-playbook/02-recipes/04-constraint-r06-r08-r09.md) | 进程外延迟暂扣状态机、并发硬限 `<2`（409 冲刷）与 0-LLM 事务窗 |
| [r7-dual-state-memory.svg](../02-engineering-playbook/_figures/r7-dual-state-memory.svg) | [R7 身份记忆](../02-engineering-playbook/02-recipes/05-state-r07.md) | 主实体注册表、关系态/推理态物理隔离、压缩豁免槽与开源 strict 避坑 |
| [offline-ci-and-obda-flow.svg](../02-engineering-playbook/_figures/offline-ci-and-obda-flow.svg) | [R10–R11 离线与 OBDA](../02-engineering-playbook/02-recipes/06-offline-obda-r10-r11.md) | R10 离线/CI 三态 SHACL 门禁与 R11 OBDA 只读 SQL 重写并行链路 |
| [dual-ledger-and-eval-protocol.svg](../02-engineering-playbook/_figures/dual-ledger-and-eval-protocol.svg) | [01 账本运维](../02-engineering-playbook/03-operations/01-ledger.md) | 物理分立双账本、54% 噪声地板五轮去噪闭环与五维 TCO 铁三角 |
| [rollout-and-debug-loop.svg](../02-engineering-playbook/_figures/rollout-and-debug-loop.svg) | [04 灰度运维](../02-engineering-playbook/03-operations/04-rollout.md) | Shadow → Advisory → Enforce 三阶段门禁灰度与 AgentDebugX 离线归因闭环 |
| [interface-call-sequence.svg](../02-engineering-playbook/_figures/interface-call-sequence.svg) | [附录 A 接口总表](../02-engineering-playbook/04-appendices/01-interfaces.md) | 跨接缝运行期调用时序（快照锁定 → 因果硬闸 → 进程外落盘 → 双账本） |
| [artifact-pack-flow.svg](../02-engineering-playbook/_figures/artifact-pack-flow.svg) | [附录 D 最小交付物包](../02-engineering-playbook/04-appendices/04-artifact-pack.md) | 6 份核心正式规格 JSON 数据流与物理分离双账本关系图 |

## 4. 03 机制参考图件（`03-mechanism-reference/_figures/`，12 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [03-six-positions.svg](../03-mechanism-reference/_figures/03-six-positions.svg) | [03 导读](../03-mechanism-reference/01-chapters/02-guide.md) · [03 地图](../03-mechanism-reference/01-chapters/03-map.md) | 六个位置与谱外五类总图（现役锚点） |
| [constraint-spectrum-matrix.svg](../03-mechanism-reference/_figures/constraint-spectrum-matrix.svg) | [03 地图](../03-mechanism-reference/01-chapters/03-map.md) · [01 覆盖矩阵](../03-mechanism-reference/03-across-positions/01-coverage.md) | 七类失效 × 八位置覆盖操作矩阵（实心/半圆/空心区分，仅 3 格受限阻断） |
| [execution-chain-gaps.svg](../03-mechanism-reference/_figures/execution-chain-gaps.svg) | [03 摘要](../03-mechanism-reference/01-chapters/01-overview.md) · [02 执行形态](../03-mechanism-reference/03-across-positions/02-execution-forms.md) | 五层执行链（求值→决策→执行→授权→审计）开源代码审计矩阵 |
| [context-supply-mechanisms.svg](../03-mechanism-reference/_figures/context-supply-mechanisms.svg) | [01 context 卡](../03-mechanism-reference/02-positions/01-context.md) | 上下文供给三种无拦截形态（E-12/E-08/E-36）与强弱模型分化反噬边界 |
| [memory-dual-state-mechanisms.svg](../03-mechanism-reference/_figures/memory-dual-state-mechanisms.svg) | [02 memory 卡](../03-mechanism-reference/02-positions/02-memory.md) | 跨轮记忆三类状态机制、cognee 严格模式源码暗坑与跨运行硬分界 |
| [evidence-grounding-mechanisms.svg](../03-mechanism-reference/_figures/evidence-grounding-mechanisms.svg) | [03 evidence 卡](../03-mechanism-reference/02-positions/03-evidence.md) | 过程失真解剖、VeriGraph 四基准消融对照与 GraphRail 旁路六态/ReAct 降准红线 |
| [silent-fail-open-traps.svg](../03-mechanism-reference/_figures/silent-fail-open-traps.svg) | [04 checker 卡](../03-mechanism-reference/02-positions/04-checker.md) | 五大开源引擎源码级静默放行暗坑与外层防线并排示众 |
| [action-gate-mechanisms.svg](../03-mechanism-reference/_figures/action-gate-mechanisms.svg) | [05 action 卡](../03-mechanism-reference/02-positions/05-action.md) | 内生拒答坍塌机理（E-35）与四层外置动作防线精确盲区图谱 |
| [commit-hold-cliff.svg](../03-mechanism-reference/_figures/commit-hold-cliff.svg) | [06 commit 卡](../03-mechanism-reference/02-positions/06-commit.md) | KAIROS 分基准双子图（AgentDojo 即时硬拒 42.7% vs AgentDyn 并发 hold≥2 90%→62%） |
| [measurement-two-ledgers.svg](../03-mechanism-reference/_figures/measurement-two-ledgers.svg) | [03 度量分派](../03-mechanism-reference/03-across-positions/03-measurement.md) | 任务账 vs 风险账对照、54% 随机噪声地板与外部验证预言机 3× 实测图 |
| [evidence-boundaries-and-gaps.svg](../03-mechanism-reference/_figures/evidence-boundaries-and-gaps.svg) | [02 证据边界](../03-mechanism-reference/04-evidence/02-boundaries.md) | 15 条证据硬边界（B1–B15）风险分组与 5 条开放研究缺口（M1–M5）全景 |
| [claim-provenance-walkthrough.svg](../03-mechanism-reference/_figures/claim-provenance-walkthrough.svg) | [05 Claim 走查](../03-mechanism-reference/05-reference/05-claim-walkthrough.md) | 四步主张解剖示范（拆三句 → 定轴外 → 源码四边界 → 区分未修与未测） |

## 5. 10 业界实证图件（`10-production-landscape/_figures/`，11 张）

由 [10 导读 §2.5](../10-production-landscape/01-chapters/02-guide.md#25-本份的图快速解读用) 统一索引：`10-map.svg`、`landscape-stack.svg`、`heavy-to-light.svg`、`us-landscape-split.svg`、`china-three-column-funnel.svg`、`okf-wiki-vs-ontology.svg`、`cost-anchors.svg`、`evidence-ledger.svg`、`failure-map.svg`、`landscape-gaps-falsification.svg`、`decision-routing-tree.svg`。

**维护**：改图须遵守分份自包含（本份只引本份 `_figures/`）、完成 `rsvg-convert` 实渲目视核验并通过 `python3 meta/tools/check_repo.py`（Check 11 含跨份借图硬报错）；图负责 5 秒建立直觉与结构，所有数字与结论仍以上游 `10_topics/conclusions.md` 与 `E-xx` 为准。
