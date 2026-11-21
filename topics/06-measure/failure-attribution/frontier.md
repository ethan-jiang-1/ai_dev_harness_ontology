# 失败归因 · 未发现与下一步

## 未发现（G）

| ID | 缺什么 | 为什么重要 | 关闭它需要什么 | 去哪找 | 优先级 |
|---|---|---|---|---|---|
| G1 | 七变量的分布比例 | 决定先修哪一环 | 多案例标注 | 工程 trace | 高 |
| G2 | profile 一致性 | 不同实践者是否同判 | inter-rater 研究 | 用户研究 | 中 |
| G3 | 能否预测重设计效果 | 诊断要能指导行动 | 前后对照 | 实验 | 高 |
| G4 | 可打分 rubric | 定性判断不可规模化 | 评分规则 + 校验 | 工程 | 中 |

## 下一步（N）

| ID | 看什么 | 来源 / 检索式 | 预期改变 | 成本 |
|---|---|---|---|---|
| N1 | 多案例 profile | `NL ontology grounding failure taxonomy` | F1/F2 / G1 | 中 |
| N2 | 重设计对照 | `ontology grounding redesign ablation` | F3 / G3 | 高 |
| N3 | rubric | `failure attribution rubric LLM workflow` | F2 / G4 | 中 |
| N4 | 分桶消融：映射失败 / 候选截断 / 排序错 | `failure attribution bucket mapping truncation ranking` | F5–F7 / G1 | 中 |

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-08 | Diagnose 深读 | F1–F4 成形；G1–G4 明确 | 先做 G1/G3 |

## 候选队列

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| 多案例标注 | 分布 | 待扫描 | N1 |
| 重设计对照 | 可操作性 | 待扫描 | N2 |
| 分桶归因消融 | 区分「没进池」与「排错」 | 待扫描 | N4 |
| AgentHallu（2601.06818） | 幻觉轨迹归因对照信号 | **G1 过期（2026-01 < 2026-06-01）** | 仅留检索边界对照，不建目录 |
