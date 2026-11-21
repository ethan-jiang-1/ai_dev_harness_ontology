# 输出后判定 · 未发现与下一步

## 未发现（G）

| ID | 缺什么 | 为什么重要 | 关闭它需要什么 | 去哪找 | 优先级 |
|---|---|---|---|---|---|
| G1 | 真实 agent 错误上的 catch/FA | 18.9% 是真实答案；部署错误分布不同 | 标注真实 agent 错误 + 抽样审计 | Ontology Catch 后续；企业 trace | 高 |
| G2 | 语义错误的 checker | 类型都对、问错问题；结构检查抓不到 | 独立语义 judge + 校准（净修复 fixed−corrupted，不只看 catch） | LLM judge / 人工 | 高 |
| G3 | 空结果 + ontology check 的组合净收益 | 空结果已经很强；增量不明 | 同轨迹配对实验 | 本文 §5.4 缺 | 高 |
| G4 | false alarm 的信任成本 | 16.8% FA 会让人忽略告警 | 用户研究/告警疲劳测量 | 人因/安全工程 | 中 |
| G5 | 离线判定器曲线 | 真实部署没有正确答案 | 标注集/弱监督/主动学习 | 数据标注 | 中 |
| G6 | 派生 shapes vs 手写 shapes 的 catch/FA | semantica 证明 shapes 可由本体编译；编译错会静默变成「检查通过」 | 同一数据 + 两套 shapes 对照 | semantica `to_shacl` + Ontology Catch 数据 | 中 |

## 下一步（N）

| ID | 看什么 | 来源 / 检索式 | 预期改变 | 成本 |
|---|---|---|---|---|
| N1 | 真实错误上的 catch/FA | `ontology checker agent error audit` | F1/F3 / G1 | 中 |
| N2 | 语义 judge 校准 | `LLM judge calibration ontology grounding` | F6 / G2 | 中 |
| N3 | 组合相对空结果的增益 | 本文 §5.4 缺失；复现实验 | F3/F4 / G3 | 中 |

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-08 | Ontology Catch 深读 | F1–F6 成形；G1–G5 明确 | 先做 G1/G3 |
| 2026-11-09 | semantica（派生 shapes） | 新增 G6：编译 vs 手写 | 同一数据对照 |
| 2026-11-14 | TopQuadrant/shacl + HRKG-HD 第二波补强 | 证实 Jena/Python SHACL 双引擎同构假 pass + `DASH.FailureResult`（F10）与长依赖超关系语义检验（F11） | F10/F11 入档；转追生产混合流真假阳性实测 |

## 候选队列

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| **TopQuadrant/shacl（6687b48b）** | Jena 参考 SHACL 引擎源码审计 | **已入库（admitted，已读代码，F10）** | 联机补跑 `mvn test` 与大图耗时 |
| **HRKG-HD（ACL 2026 Findings）** | 超关系长依赖幻觉检出 + RGAT + RV | **已入档（probation，F11）** | 核查开源仓发布实况与抽图延迟 |
| 语义 judge 线 | 补结构检查抓不到的错 | 待扫描 | N2 |
| 真实 agent trace 标注 | 部署曲线 | 待扫描 | N1 |
