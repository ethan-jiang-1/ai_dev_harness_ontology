---
status: draft
updated: 2026-12-19
rq: [RQ3]
---

# 04 状态派 · 前沿与挖掘

> 活页。稳定判断见 [README](./README.md)；证据见 [00_src](../../00_src/)；时刻位置见 [seams](../seams.md#六个时刻)。

## 这一派现在的前沿问题

1. **状态结构能否由本体自动生成**？若可以，本体必须先于任务存在——这是冷启动的硬约束。
2. **冲突该阻塞推进，还是带冲突推进并标注**？两种产品语义，缺对照。
3. **记忆压缩与上下文压缩是同一问题吗**？若是，可共用“判据保护”机制。
4. **FIRME 的“对齐与印证条件”怎么实现**？确定性状态机的原文细节还没核。
5. **跨运行一致性**（RQ3）如何度量：把产物投影到本体结构后，漂移怎么算、阈值怎么定？

## 信号源

- **Benchmark**：长期对话/记忆使用基准、个人 agent 记忆评测、跨期实体对齐数据。
- **会议/期刊**：ACL、EMNLP、NeurIPS、CIKM、ISWC。
- **实验室/团队**：FIRME（Vanguard）、EvoMemState（厦门大学等）、entity resolution / registry 线。
- **工程侧**：memory layer、CRM/投研知识库、entity resolution 的产品复盘。
- **arXiv**：cs.CL / cs.AI / cs.IR / cs.DB。

## 检索式

- `ontology memory state agent`
- `registry anchored memory graph`
- `temporal entity alignment agent memory`
- `memory conflict resolution LLM`
- `agent determinism repeated runs`

## 候选队列（2026-11-12 按 [清除审计](../../meta/records/audits/2026-11-11-source-purge.md) 对账）

> 「G1 不过」= 首公开早于 2026-06-01，除非有窗口内新版本，不建卡；方向仍开放。

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| FIRME（2610.40482） | 跨期身份 + 来源/时间；克制用法 | 已入档 | 回正文核状态机与“印证条件” |
| EvoMemState（2611.03743） | 关系状态 + 推理状态两层 | 已入档；**2026-12-19 预警：arXiv 已于 `2026-12-02` 更新 `v2`** | 补“检索完整性/grounded 准确率”数字并核 v1→v2 delta |
| Selective Forgetting（2608.28978） | 图式长期 agent 记忆；**阴性结果**：LongMemEval 上 KG 记忆不如扁平向量（F1 0.417 vs 0.468，CI 不跨零）；forgetting 剪枝有效 | signal（G3 无独立采用、G5 代码无 license） | 与 E-01 怀疑立场一致；不建卡，作「KG 记忆未必更优」边界线索 |
| 记忆一致性基准 | RQ3 的度量载体 | 待扫描 | 用检索式 5 |
| 冲突处理线 | 阻塞 vs 标注 | 待扫描 | 用检索式 4 |
| entity resolution + registry 线 | FIRME 的近邻 | 待扫描 | 雪球一层 |
| APEX-MEM（2604.14362，ACL 2026） | 本体属性图 + append-only + 检索时冲突消解 | G1 不过（2026-04 首公开） | 除非窗口内新版本；方向（本体属性图记忆）待过门新源 |
| TRiM-KG（NaNA 2026） | 时序记忆 KG | 待核 G1 | 读摘要，核发表日期 |
| Time is Not a Label（2604.11544） | 连续相位旋转的时序 KG/agent memory | G1 不过（2026-04 首公开） | 不建卡 |
| AriadneMem（2603.03290） | 终身记忆 | G1 不过（2026-03 首公开） | 不建卡 |
| Same Context, Different Agents（2610.20959） | 静态语义层与记忆压缩 `S+C` 正交消融 | **已入库（admitted probation）** | 归档为 `04-L8`；满 6 月后核顶会接收再转正 |
| topoteretes/cognee（4053f6c） | 33k+ stars 开源记忆引擎本体严格模式源码审计 | **已入库（admitted）** | 归档为 `04-L9`；补上生产记忆引擎实证，余大图时延实测为 gap |
| Controlled Variation Space（2610.06255） | 原受控非确定性概念框架 | **已移出（[tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-06255)：0 实验纯概念文）** | 缺实跑多运行基准实验，待后续实证论文补全 |
| **AgentToolkit/altk-evolve（2c28547）** | 演进记忆状态防篡改对账、`PreparedWrites` SHA-256 收据与全局钩子风险 | **已入库（probation，已读代码，E-41）** | 补第二独立采用；关联 IBM 单企论文 `2609.08832`（G2 单企业信号，不单建论文目录） |
| **oxigraph/oxigraph（78734be）** | 无锁 `Store::snapshot()` 读隔离与 ACID 图更新事务 | **已入库（admitted，已读代码，E-41）** | 与上游包络/账本适配器测端到端组合开销 |
| **Anthropic Engineering: Components of Agent Memory（2026-11-06）** | 长视野记忆硬上限（200 行/25KB）、Dreaming 核对原始轨迹验毒、Wiki+Search 协同与多写者分片 | **已入档（admitted (probation)，04-L13 / E-43）** | 追踪更大题量独立复现与跨组织多写者冲突基准 |
| **Harness the Memory / SubMem（2608.15008，NeurIPS '26 E&D）** | 11 记忆底座 × 26 指标统一 harness 横评（图记忆慢 `11–26×`；策略蒸馏 `M7` 在 ALFWorld 翻转领先） | **已入档（admitted，见 [digest](../../00_src/papers/2608.15008-harness-the-memory/digest.md)）** | 后续补 `04-Lxx` 并追踪带 ACL/SHACL 图库扩评 |
| `2610.35089` Learning to Remember（2026-10-26） | 记忆机制三轴综述（非参数 / 参数 / 演化） | T3 雷达（纯综述，不作 E 证据） | 对照核查记忆子分支覆盖度 |
| `2609.23315` Graph Memory: At What Cost?（2026-09-20） | 1.02M 节点图引擎查询/写入/更新代价横评 | 待核摘要后决定（cs.DB 工程成本对照） | 若含真实图库 ACL/更新实证再入队 |

## 入档判据

- 报告 **冲突处理、身份漂移、重复运行收敛** 中的至少一个。
- 有可复现的记忆结构，而不只是“用了知识图谱”。
- 会改变 E-05 的限定，或给 RQ3 一个可操作的度量。

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-07 | 本地 20 篇复筛 | FIRME 的“不做推理”已修正；“状态机”仍缺出处 | 回正文 + 候选队列 |
| 2026-11-07 | 首轮外部扫描（web） | 4 个候选；APEX-MEM 摘要已读 | 入队；top 1 待落盘/建卡 |
| 2026-12-19 | 视野扩展雷达（2026 H2 arXiv） | 入库 `2608.15008`（NeurIPS '26 E&D）；预警 `2611.03743v2` 更新 | 见 [扩展雷达底稿](../../meta/records/workpapers/2026-12-19-expansion-radar.md) |

## 本轮计划

> 2026-11-07 首轮外部扫描已完成；下一步从候选队列里选 top 1-2 落盘 + 建卡。

1. 读 FIRME 正文，补状态机/确定性更新规则与“双模态互证”的原文。
2. 用检索式 5 找重复运行/漂移度量。
3. 设计一个最小实验：同一输入跑 N 次，投影到本体结构比差异。
