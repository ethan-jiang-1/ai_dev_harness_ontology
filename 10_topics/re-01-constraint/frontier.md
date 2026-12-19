---
status: draft
updated: 2026-12-19
rq: [RQ2, RQ4]
---

# 01 约束派 · 前沿与挖掘

> 活页。稳定判断见 [README](./README.md)；证据见 [00_src](../../00_src/)；时刻位置见 [seams](../seams.md#六个时刻)。

## 这一派现在的前沿问题

> 2026-11-12 注：下文引用的 E-04/E-13 已随源撤回（[审计](../../meta/records/audits/2026-11-11-source-purge.md)）；问题仍开放，证据待过门新源。

1. **护栏收益与模型能力反向**（原 E-04/E-13，已撤回）能否写成可预测的曲线，给出零交叉的部署阈值？
2. **误剪率 / 剪枝率**：原 POLAR（已移出）没有报告；不补这两个数，就算不出护栏的真实代价。
3. **复合动作的可逆性**：单步都可逆，组合可能不可逆；有没有可计算的判定？
4. **提交边界**（原 `01-L13/L14` 已 `withdrawn` 之外的授权判据）：原 Commit Boundary（已移出）自述是概念架构，缺实现与实证；**写路径**是否真的落地？**读路径**已有开源实现（trustgraph），已在 [seams](../seams.md#轴外位置可记录但不是六时刻) 登记为轴外位置 `read-path`；等第二个独立实现再决定是否升第七时刻。
5. **推理期约束**（原 OntoAct、多 agent 诊断，均已移出）与动作期约束是否应合为一派？判据来源相同，但介入位置不同。
6. **访问控制策略层**：标签层有 Glyph，执行层有 trustgraph；但策略语言/冲突消解/默认策略/审计没有来源（[access-control G1/G2](./access-control/frontier.md)）。

## 信号源

- **Benchmark**：τ²-bench（POLAR 的主战场）、AgentBench、工具安全/权限类评测。
- **会议/期刊**：NeurIPS、ICML、ICLR、ACL、EMNLP；安全与形式化方法侧（CAV、FAccT）也值得扫。
- **实验室/团队**：POLAR 作者（韩国）、OntoAct（首尔大学）、Commit Boundary（DIO/ODI 线）（注：2026-11-11 前三篇原文均已移出，仅作方向线索追踪后续新版本或独立跟进）。
- **工程侧**：agent 授权、tool permission、human-in-the-loop 审批的产品复盘。
- **arXiv**：cs.AI / cs.SE / cs.LG / cs.CR。

## 检索式

- `ontology guardrail tool calling agent`
- `reversible action authorization LLM agent`
- `commit boundary agent entity resolution`
- `risk-aware tool pruning ontology`
- `agent permission model least privilege`

## 候选队列（2026-11-12 按 [清除审计](../../meta/records/audits/2026-11-11-source-purge.md) 对账）

> 「已移出」= 原源未过准入，不再撑任何判断；方向仍开放，按五门找新源。「G1 不过」= 首公开早于 2026-06-01，除非有窗口内新版本，不建卡。

| 候选 | 为什么重要 | 状态 | 下一步 |
|---|---|---|---|
| POLAR（2610.08082） | 曾是本派最强证据；未报 false-veto/剪枝率 | 已移出（[tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-08082)：单机构）；**2026-12-19 预警：arXiv 现标 `Accepted Findings of AACL-IJCNLP 2026`（新 `I1` 信号）** | 待 **owner 裁决**是否移出黑名单并重审准入；未裁决前禁读禁引 |
| Commit Boundary（2610.37407） | 最值得研究的治理命题；仅设计提案 | 已移出（[tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407)：单作者/质量 C） | 找窗口内实现与独立采用 |
| OntoAct（2610.21983） | 推理期条件验证；动作空间压到概念层 | 已移出（[tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2610-21983)：单机构/模拟） | 推理期约束方向待新源 |
| Agentic Power System（2611.03534） | 真实工业流程的“证据→授权→人决策”链 | 已移出（[tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2611-03534)：公司自证） | 找有独立采用的版本 |
| POLAR 引用链 | 看有没有 follow-up 报告误剪率 | 待扫描 | 雪球一层；只收过门者 |
| CASEL（2610.36570，CBASE 2026） | 原纯合成模拟多模式分配 | 已移出（[tombstone](../../meta/records/audits/2026-11-28-source-quality-audit.md#src-2610-36570)：非顶会纯合成模拟、0 引用，原 E-15 撤回） | 动作护栏实证看 E-34/E-39/E-40，编码护栏 ROI 看 E-42 |
| **fluree/db（v4.2.9, `BUSL-1.1`）** | Rust 内核级 per-flake Deny-Overrides 读/写路径策略第二独立实现 | **已入库（admitted，已读代码，01-L29 / E-23）** | 与 trustgraph 在同一 10 用例协议下测泄漏/误拦，并留意 `is_schema_flake` 与 alias 边界 |
| What Can Be Enforced?（2607.22868） | 可执行安全策略的理论边界；false-block/miss 前沿 | 已移出（[tombstone](../../meta/records/audits/2026-11-11-source-purge.md#src-2607-22868)：单作者无采用） | 理论边界方向待合格新源 |
| Safety monitors for agentic systems（2610.20960, StepSafe） | 阶段对齐三态安全监护器（CONTINUE/ASK/STOP）+ 开源 4B/8B | **已入档（admitted，E-40）** | 与 Cedar/MFOTL 组「静态在前 + 时机语义在后」 |
| KAIROS（2610.18457） | 系统边界延迟提交闸：确定性快速直放 + 投机暂扣 + Oracle | **已入档（admitted，E-39）** | 与 `Guarded Commits` 组完整写前边界 |
| Guarded Commits（2610.00037） | 内容寻址审批账本 + 凭证隔离提交适配器（271k 轨迹重放） | **已入档（probation，协同 E-39）** | 补活体运行时测试或公开参考实现以转正 |
| openfga/openfga（开源） | CNCF ReBAC 图策略引擎源码审计 | **已入库（admitted，已读代码）** | 补测大规模图 QPS 与领域映射 |
| OpenPort Protocol（2602.20196） | 工具访问的安全治理规范 | G1 不过（2026-02 首公开） | 除非窗口内新版本，不建卡 |
| trustgraph（开源） | 读路径 SHACL-AF 策略过滤；写路径 commit gate 仍无 | 已入档 | 验证 fail-open 与对象方向；判断读/写是否两个时刻 |
| ontology-rag-firewall（cloudbadal007） | OWL/SHACL 防火墙验合同条款、拦 agent 动作；read-path/checker 候选 | signal（G2 单作者、G3 无独立采用；11 star/2 fork） | 不建卡；read-path 第二实现候选，待独立采用再过门 |
| OPA（开源） | 通用策略引擎；补访问控制策略层；不解析本体/不消费 Glyph 标签 | 已入档（adjunct） | 接 label→policy、冲突/审计测试 |
| SafeMCP（2606.01991，ACL '26） | MCP 工具暴露面裁剪与安全本体前置引导 | 已入档（admitted） | 与 cedar-for-agents/Formal RV 做硬/软护栏对照 |
| Formal RV Agents（2610.09793，CCS '26 WS） | 时序 RV 引擎 + `call ∧ answer` 因果绑定（94–99%→0%） | 已入档（admitted） | 回写动作闸门时间戳与污点前提 |
| Refusal Transfer（2610.28982，NeurIPS '26） | 证明模型权重拒绝在 tool 模式下坍塌；强调用外部机制 | 已入档（admitted） | 作“禁用提示/表征充当护栏”机理下限 |
| cedar-for-agents（CNCF 开源） | MCP Schema 编译为 Default-Deny Cedar 策略 + SMT 对比 | 已入档（admitted，已读代码） | 联网环境补跑 `cargo test` 与扩展性基准 |
| PolicyKG（2611.x） | 动态策略知识图谱约束安全边界 | signal（仅单预印本，缺独立采用与可复现评测） | 不建卡；待顶会或独立代码采纳 |
| Not Self-Decidable（理论边界） | 单靠自然语言/自检不可判定的运行时策略范围 | signal（概念/边界线索，缺开源或实证对照） | 不建卡；可与 Refusal Transfer 互作边界注 |
| permitio/cedar-agent | HTTP 封装的 Cedar 代理网关 | G1/G2 不过（近 180 天无窗口内活跃维护） | 不建卡（已由官方 `cedar-for-agents` 覆盖） |
| 历史边界预印本（2605.15184 / 2512.05594） | 早期工具安全策略工作 | G1 不过（首公开早于 2026-06-01） | 不建卡 |
| `2608.06984` HarnessSafe（2026-08-07） | 328 可执行用例×7 持久载体家族×7 harness（跨会话延迟安全风险） | **待精读入库候选（BUPT+中国电信+BAAI；OpenAlex 15 cites）** | 下一波优先建卡消化，填补持久载体安全分支 |
| `2609.23498` RAC（2026-09-20） | MCP 多步工作流「授权漂移」运行时一致性检查 | **待精读候选（ICT/UCAS/Fuxi/清华；3 cites）** | 补 `action-gate` 多步授权漂移 |
| `2611.06682` SecureGARD（2026-11-04） | 动态本体引导工具安全治理（冻结 TBox + 运行态三态裁决） | signal（NUAA+清华+北航+同济；0 cites、无公开仓） | 跟踪顶会录用或开源代码 |
| `2612.25397` The Name Is Not the Tool（2026-12-15） | MCP 工具名授权过期（`>25%` 变更出现越权 witness；17 防御实测） | signal（Meta 单司 18 作者、0 cites） | 待外部独立信号（`I1–I3`）再考虑入库 |
| `2612.28569` CapProof（2026-12-17） | 权威洗钱与可消耗能力凭证（proof-carrying auth + ExecutionLease） | signal（西电单校、0 cites） | 待 `I1–I3` 第二信号 |
| `2612.23811` Certified Wrong（2026-12-15） | 规则漂移下 `verifier complacency` 与 `alarm rubber-stamping`（ASP/SHACL vs Python） | signal（Dassault+UMass，workshop WIP，单合成供应商） | 待非合成扩域或顶会录用；与 `02`/`05` 联动 |
| `2612.06948` SoK: Security Benchmarking（2026-12-04） | §11.1 `Poppy→A2A→MCP` 多协议链授权/血缘断裂 | T3 雷达（纯综述，不作 E 证据） | 顺藤摸瓜找多协议链实证论文 |
| `2605.18414v3` Prompts Don't Protect（EMNLP '26 Ind.） | MCP Proxy 双点拦截（`tools/list` + `tools/call`） | G1 边缘（首发 2026-05-18 早于窗，2026-08-27 录用） | 如需破例须 owner 裁决 |

## 入档判据

- 报告 **误剪/漏检** 或 **剪枝率/代价**，而不只是任务奖励。
- 有真实部署的失败复盘，或可复现的授权链。
- 能重新定锚或证伪「护栏收益随模型能力/任务结构权衡」（原 E-04/E-13 已于 2026-11-11 撤回，现缺合格实证源）。

## 最近扫描

| 日期 | 范围 | 结果 | 决定 |
|---|---|---|---|
| 2026-11-07 | 本地 20 篇复筛 | POLAR 缺误剪率；Commit Boundary 缺实现 | 两篇进候选队列头 |
| 2026-11-07 | 首轮外部扫描（web） | 4 个候选；CASEL、Enforced 摘要已读 | CASEL 已落盘/建卡；Enforced 待落盘 |
| 2026-11-08 | 01 派子主题回写 | 修正 L4/L7/L9/L10/L11 与计数；解除 Commit Boundary 的 E-05 错挂 | 回写 `claims.md`/README；遗留见下 |
| 2026-11-09 | 开源侧（trustgraph） | 读路径授权有实现、写路径仍无；F5 入档 | 补 fail-open/对象方向验证 |
| 2026-12-19 | 视野扩展雷达（2026 H2 arXiv） | 识别持久载体安全、MCP 过期授权与多协议链 3 个新分支；预警 `2610.08082`（已移出黑名单，待 owner 重审）录用 AACL Findings | 见 [扩展雷达底稿](../../meta/records/workpapers/2026-12-19-expansion-radar.md) |

## 本轮计划

> 2026-11-12 对账后：POLAR/Commit Boundary/OntoAct/Enforced 均已移出，原「补数」计划作废；方向保留，证据按五门重找。

1. **false-veto/剪枝率**：找窗口内报告这两个数的过门新源（研究 + 工程复盘并重）；没有就不升 E。
2. **读路径第二实现**：trustgraph 之外找独立实现 + harness 调用点，再决定是否升第七时刻。
3. **策略层**：OPA 接 label→policy 的冲突/审计测试；领域策略来源仍缺（access-control G1/G2）。
4. 引用雪球只收过门者；候选先入本表，不预建卡。
