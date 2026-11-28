# 图：交付物全套可视化图件索引（27 张 SVG）

> 这些图不是装饰贴纸，而是「图文并茂、深入浅出」的骨架：每张图都在对应入口、核心章节或机制卡里承担 5 秒看懂结构或数据的任务，均经过 XML 校验与 `rsvg-convert` 实渲目视核对（零孤儿图、Check 11 守门）。

## 1. 共享导航与控制回路总图（`deliverables/_figures/`，5 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [harness-six-seams-loop.svg](./harness-six-seams-loop.svg) | [START.md](../START.md) | 控制回路六道接缝一眼看懂图（供给/记忆 vs 校验 vs 外部硬闸） |
| [three-layers.svg](./three-layers.svg) | [START.md](../START.md) · [deliverables/README](../README.md) | 双视角分架总图（01/02/03 项目三层 + 10 业界实证）与零跳号契约 |
| [01-capability-map.svg](./01-capability-map.svg) | [01 导读](../01-capability-status/01-chapters/02-guide.md) · [01 地图](../01-capability-status/01-chapters/03-map.md) | 十四项能力成熟度 A/B/C/D 总图 |
| [02-recipes-map.svg](./02-recipes-map.svg) | [02 导读](../02-engineering-playbook/01-chapters/02-guide.md) · [02 地图](../02-engineering-playbook/01-chapters/03-map.md) | R0 准入体检 + 12 条工程配方选型总图 |
| [03-six-positions.svg](./03-six-positions.svg) | [03 导读](../03-mechanism-reference/01-chapters/02-guide.md) · [03 地图](../03-mechanism-reference/01-chapters/03-map.md) | 六个位置与谱外五类总图（现役锚点） |

## 2. 01 现状数据对照图（`01-capability-status/_figures/`，2 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [thin-vs-heavy-and-backfire.svg](../01-capability-status/_figures/thin-vs-heavy-and-backfire.svg) | [01 摘要](../01-capability-status/01-chapters/01-overview.md) | 薄点位语义 +54.6pp 阶梯 vs 强模型停查反噬（68%→31% / 1.86×）柱图 |
| [refusal-collapse-vs-hard-gate.svg](../01-capability-status/_figures/refusal-collapse-vs-hard-gate.svg) | [04 能力条目 §4.6](../01-capability-status/01-chapters/04-capabilities.md#constraint) · [03 action 卡](../03-mechanism-reference/02-positions/05-action.md) | 六种动作防线实测对照条形图（各基准独立口径，标注单行投毒 0.0% 与跨步残余 ~28%–30%） |

## 3. 02 工程架构与运维图（`02-engineering-playbook/_figures/`，7 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [reference-architecture.svg](../02-engineering-playbook/_figures/reference-architecture.svg) | [02 摘要](../02-engineering-playbook/01-chapters/01-overview.md) | 端到端参考架构泳道图（R0/账本 + 实时回路 + 离线 CI/OBDA/归因旁路） |
| [readiness-triage-r00.svg](../02-engineering-playbook/_figures/readiness-triage-r00.svg) | [R0 准入体检](../02-engineering-playbook/02-recipes/01-readiness-r00.md) | 开工前 4+1 准入体检门禁与绿/黄/红三道分诊路由图 |
| [context-vs-compaction-tension.svg](../02-engineering-playbook/_figures/context-vs-compaction-tension.svg) | [R1–R3 知识](../02-engineering-playbook/02-recipes/02-knowledge-r01-r03.md) · [03 memory 卡](../03-mechanism-reference/02-positions/02-memory.md) | 静态语义分化效应与历史压缩豁免槽（+S+C）稳态实测 |
| [evidence-dag-vs-self-report.svg](../02-engineering-playbook/_figures/evidence-dag-vs-self-report.svg) | [R4–R5 判定](../02-engineering-playbook/02-recipes/03-judgment-r04-r05.md) · [03 evidence 卡](../03-mechanism-reference/02-positions/03-evidence.md) | 运行期沙箱强绑定 DAG、伪高 GR 95% 陷阱与 0.5B 旁路六态核对 |
| [constraint-defense-in-depth.svg](../02-engineering-playbook/_figures/constraint-defense-in-depth.svg) | [R6/R8/R9 约束](../02-engineering-playbook/02-recipes/04-constraint-r06-r08-r09.md) · [03 action 卡](../03-mechanism-reference/02-positions/05-action.md) | 内生两死路 vs 外置四段防线纵深链路与精确盲区 |
| [rollout-and-debug-loop.svg](../02-engineering-playbook/_figures/rollout-and-debug-loop.svg) | [04 灰度运维](../02-engineering-playbook/03-operations/04-rollout.md) | Shadow → Advisory → Enforce 三阶段门禁灰度与 AgentDebugX 离线归因闭环 |
| [artifact-pack-flow.svg](../02-engineering-playbook/_figures/artifact-pack-flow.svg) | [附录 D 最小交付物包](../02-engineering-playbook/04-appendices/04-artifact-pack.md) | 6 份核心正式规格 JSON 数据流与物理分离双账本关系图 |

## 4. 03 机制矩阵与悬崖图（`03-mechanism-reference/_figures/`，5 张）

| 文件 | 嵌入位置 | 一句话说明 |
|---|---|---|
| [constraint-spectrum-matrix.svg](../03-mechanism-reference/_figures/constraint-spectrum-matrix.svg) | [03 地图](../03-mechanism-reference/01-chapters/03-map.md) · [01 覆盖矩阵](../03-mechanism-reference/03-across-positions/01-coverage.md) | 七类失效 × 八位置覆盖操作矩阵（实心/半圆/空心区分，仅 3 格受限阻断） |
| [silent-fail-open-traps.svg](../03-mechanism-reference/_figures/silent-fail-open-traps.svg) | [R4–R5 判定](../02-engineering-playbook/02-recipes/03-judgment-r04-r05.md) · [03 checker 卡](../03-mechanism-reference/02-positions/04-checker.md) | 五大开源引擎源码级静默放行暗坑与外层防线并排示众 |
| [commit-hold-cliff.svg](../03-mechanism-reference/_figures/commit-hold-cliff.svg) | [01 能力条目 §4.9](../01-capability-status/01-chapters/04-capabilities.md) · [03 commit 卡](../03-mechanism-reference/02-positions/06-commit.md) · [R9 提交闸](../02-engineering-playbook/02-recipes/04-constraint-r06-r08-r09.md) | KAIROS 分基准双子图（AgentDojo 即时硬拒 42.7% vs AgentDyn 并发 hold≥2 效用 90%→62%）与同进程隔离 |
| [execution-chain-gaps.svg](../03-mechanism-reference/_figures/execution-chain-gaps.svg) | [03 摘要](../03-mechanism-reference/01-chapters/01-overview.md) · [02 执行形态](../03-mechanism-reference/03-across-positions/02-execution-forms.md) | 五层执行链（求值→决策→执行→授权→审计）十二项开源审计 + 一项论文参照矩阵 |
| [measurement-two-ledgers.svg](../03-mechanism-reference/_figures/measurement-two-ledgers.svg) | [02 账本协议](../02-engineering-playbook/03-operations/01-ledger.md) · [03 度量分派](../03-mechanism-reference/03-across-positions/03-measurement.md) | 任务账 vs 风险账对照、54% 随机噪声地板（过 hurdle 子集）与外部验证预言机 3× 实测图 |

## 5. 10 业界实证图（`10-production-landscape/_figures/`，8 张）

由 [10 导读 §2.5](../10-production-landscape/01-chapters/02-guide.md#25-本份的图快速解读用) 统一索引：`10-map.svg`、`landscape-stack.svg`、`heavy-to-light.svg`、`okf-wiki-vs-ontology.svg`（新增）、`cost-anchors.svg`、`evidence-ledger.svg`、`failure-map.svg`、`decision-routing-tree.svg`（新增）。

**维护**：改图须同步核对嵌入页、`rsvg-convert` 实渲目视核验与 `python3 meta/tools/check_repo.py`（Check 11）；图负责 5 秒建立直觉与结构，所有数字与结论仍以上游 `topics/conclusions.md` 与 `E-xx` 为准。
