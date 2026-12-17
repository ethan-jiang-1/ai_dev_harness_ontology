# 持久化前 · 未发现与下一步

## 未发现（G）

| ID | 缺什么 | 为什么重要 | 关闭它需要什么 | 去哪找 | 优先级 |
|---|---|---|---|---|---|
| G1 | **写路径端到端活体结合延时与双闸协作**（读路径已有三点；写路径现已有 KAIROS 边界暂扣 + Guarded Commits 账本设计 + Oxigraph 事务底座，**缺实时合并延时与原生凭证实测**） | 仅有离线回放/沙盒模拟不足以定生产 SLA | 实测 `KAIROS + Guarded Commits Adapter` 活体联调开销与误拦率 | 01/04/工程 | 高 |
| G2 | 冲突清 vs 冲突已标注的降级条件 | 医疗/金融语义不同 | 域策略 + 用户研究 | 域案例 | 高 |
| G3 | 被阻塞变更如何重新进入 | 待定队列不可见会被静默丢弃 | 队列/重入协议 | 工程实现 | 中 |
| G4 | false-defer 率 | 正确变更被 UNKNOWN 拦住 | 在 FIRME 写入上标注 | commit-gate + identity | 高 |

## 下一步（N）

| ID | 看什么 | 来源 / 检索式 | 预期改变 | 成本 |
|---|---|---|---|---|
| N1 | 实现/实证 | `commit boundary implementation entity resolution` | F4 / G4 | 高 |
| N2 | 冲突降级语义 | `conflict resolution commit gate annotation` | F2 / G2 | 中 |
| N3 | 重入协议 | `deferred mutation queue re-entry` | F2 / G3 | 中 |

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-08 | Commit Boundary 深读 | F1–F4 成形；G1–G4 明确 | 先做 G4 |
| 2026-11-09 | trustgraph（读路径策略过滤） | G1 读侧有答案；F5 入档；写路径仍空 | 补 fail-open/对象方向 |
| 2026-11-11 | sparql-guard / holosdb（EXP-001） | 第二/第三执行点成形；sparql-guard 76/76 tests 复跑通过；仍无泄漏率 | F8 入档；不建卡，等评测 |
| 2026-11-11 | sparql-guard 10 用例（EXP-002） | 7 pass、1 alias leak、0 false-block；trustgraph/holosdb 未跑同协议 | 协议可执行；下一步补两列 |
| 2026-11-14 | KAIROS + Guarded Commits + Oxigraph + altk-evolve 补强 | 补齐系统边界延迟暂扣（F9）、凭证隔离账本（F10）与事务/收据源码对照（F11）；写路径从空白升级为实证+机制 | F9–F11 入档；转追活体联调与编码混淆污点 |
| 2026-11-29 | Cordon (`2606.17573`, EuroSys '27) + Janus (`2609.38266`) 扫描 | Cordon 过五门（I1+I2）入库并补齐任务级语义事务/影子回滚/派生血缘；Janus 为单作者预印本仅记 `signal` | Cordon 升 `01-L30 / E-39`；继续追 Cordon 开源复现与大仓 CoW 并发压测 |

## 候选队列

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| [Janus: Evidence-Before-Effect Sagas (arXiv:2609.38266)](https://arxiv.org/abs/2609.38266) | 提出签名哈希链「证据先于效应」Saga 与离线可验证来源日志（2026-09-29） | `signal`（单作者 Mustafa Arslan，无 I1–I3，不进 `00_src/`） | 等顶会接收或独立采用后再审准入 |
| 实现版 commit gate | 从概念到 false-defer | 待扫描 | N1 |
| trustgraph 读路径策略引擎 | 授权判据的独立执行者；不是 commit gate | 已核（代码） | 验证 fail-open 与对象方向 |
| 冲突降级语义 | 域差异 | 待扫描 | N2 |
| [Matdata-eu/sparql-guard](https://github.com/Matdata-eu/sparql-guard) | 第二 read-path 执行点（rewrite）：fail-closed、subject+object、**76/76 tests 复跑通过（EXP-001）**；**10 用例实跑 7 pass、1 alias leak、0 false-block（EXP-002）**；仍单作者/1★/3 周/无独立采纳 | 候选（未入库） | 不建卡；等独立评测或采纳 |
| [pwin/triplestore](https://github.com/pwin/triplestore) | 第三 read-path 执行点（scan）：predicate/graph 级、默认 deny、fail-closed；`holos-engine/src/view.rs` 有调用点；**20/20 tests 复跑通过（EXP-006）**；无 Subject/Object scope | 候选（未入库） | 只作执行点对照，不进 01/02 主证据 |
