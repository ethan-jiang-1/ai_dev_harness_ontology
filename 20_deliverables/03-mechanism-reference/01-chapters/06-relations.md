---
status: draft
updated: 2026-11-28
parent: ../README.md
---

# 6. 关系与维护

> 本章明确 03 机制参考与 01/02/10 三份交付物的职责边界、权威层落点以及全份目录地图。

## 6.1 与另外三份交付物的分工

- **[01 能力现状](../../01-capability-status/README.md)**：给决策者看「今天能做成什么、边界在哪、哪些仍是空白」；
- **[02 工程实施手册](../../02-engineering-playbook/README.md)**：给一线团队看「选哪条接缝、按什么契约、门禁与停线落地」；
- **[03 机制参考](../README.md)**（本份）：给架构师与研究者看「为什么是这六个位置与五种执行形态、源码暗坑与证据边界在哪」；
- **[10 落地现状](../../10-production-landscape/README.md)**：独立的业界实证档案，只看外部可核的生产部署、失败与成本锚点。

共享的跨交付物维护协议见 [20_deliverables/README §关系与维护](../../README.md#关系与维护)。

## 6.2 维护规则

- **权威落点在 `02-positions/` 与 `03-across-positions/`**；旧长版《约束强度谱》已迁至 `meta/archive/2026-11/03-constraint-spectrum-legacy.md` 归档，不再作为对外现役正文。
- **只抽不增**：本份只从上游 [结论总表](../../../10_topics/conclusions.md) 与 [10_topics/README](../../../10_topics/README.md) 抽取，不在交付物里新增判断或跳过结论总表直引单派局部编号。
- **判断顺流而下、证据逆流而上**：结论边界变化时，先改 `10_topics/`，再回写位置卡、台账与边界表；冲突（C）保留张力，不做虚假平均。
- **标记纪律**：组织假设（H）、设计定义（D）、缺口（G）与试用期来源（probation）必须始终明示，不因引用频繁就升格为无条件已核结论。

## 6.3 结构总表

| 文件 | 回答什么 | 什么时候读 |
|---|---|---|
| [01-overview](01-overview.md) | 源码拆解、五层执行链断裂图与核心判断 | 第一次进 03 |
| [03-map](03-map.md) | 五类主张、三根分类轴、六位置总表与覆盖矩阵 | 查坐标与矩阵 |
| [01-context](../02-positions/01-context.md) | 薄语义层收益、强模型停查反噬与作用域规则图 | 查知识供给 |
| [02-memory](../02-positions/02-memory.md) | 实体注册表、两层状态、压缩外保契约与严格模式祛魅 | 查跨轮状态 |
| [03-evidence](../02-positions/03-evidence.md) | 运行期类型化证据图与旁路三元组核查边界 | 查输出依据 |
| [04-checker](../02-positions/04-checker.md) | 双 SHACL 空靶陷阱、生成验收与裁判放水边界 | 查输出后判定 |
| [05-action](../02-positions/05-action.md) | 工具拒答坍塌、强类型默认拒绝、因果绑定与学习型预警 | 查动作前阻断 |
| [06-commit](../02-positions/06-commit.md) | 进程外延迟提交、并发挂起悬崖与摘要收据和解 | 查落盘前授权 |
| [07-outside](../02-positions/07-outside.md) | 跨运行确定性、读路径、查询编译、推理期与训练侧 | 查谱外五类 |
| [01-coverage](../03-across-positions/01-coverage.md) | 七类失效 × 八位置操作覆盖矩阵 | 查覆盖争论 |
| [02-execution-forms](../03-across-positions/02-execution-forms.md) | 五种执行形态与十七项开源源码核对（核心表列十四项） | 查「装了引擎」真相 |
| [03-measurement](../03-across-positions/03-measurement.md) | 两本账、54% 噪声地板与八行度量分派 | 设计验收标尺 |
| [01-ledger](../04-evidence/01-ledger.md) | 每条结论支撑位置、probation 状态与撤回 W 表 | 核对出处边界 |
| [02-boundaries](../04-evidence/02-boundaries.md) | 十五条证据边界与十二条已测反例 | 审稿与自查 |
| [03-gaps](../04-evidence/03-gaps.md) | M1–M5 测量缺口、负结果与最小对照协议 | 规划下一步研究 |
| [01-glossary](../05-reference/01-glossary.md) · [02-placement](../05-reference/02-placement.md) · [05-claim-walkthrough](../05-reference/05-claim-walkthrough.md) | 术语速查、五步定位法、自检题、模板与完整走查示例 | 日常审稿实战 |
