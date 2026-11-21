---
status: draft
updated: 2026-11-14
parent: ../README.md
---

# 4. 边界与反例

> 本章回答：哪些能当工作前提、哪些不能。 ｜ 读完你应该能：说出反例、反向清单和证据边界。

### 4.1 在已测条件下，可以当工作前提（只列源仍 admitted 的）

1. **薄语义层先起量。** 命名+单位 +54.6pp > 深度结构 +19.8pp（E-12；单工厂；N&D `admitted (probation)`）。
2. **强检索 harness 会吃掉结构化上下文的准确率增益。** 被测量的摘要树/大纲/wiki/实体图在 FRAMES 上无可检出增益；PageIndex 大纲退化（E-01；ontology not measured）。
3. **执行 ≠ 健全 ≠ 授权 ≠ 公理合规。** 开源代码核对揭示不同执行语义：`trustgraph` fail-open 且只删 subject；`open-ontologies` 只做 CI/报告；`pySHACL` 与 `TopQuadrant/shacl` 同现空靶（`focusNodes` 为空）跳过约束，且后者 `DASH.FailureResult` 不进 `updateConforms()` 致有失败仍返 `sh:conforms=true`（E-20/E-38）；`topoteretes/cognee` 的 `ONTOLOGY_MODE=strict` 只过滤「类 OR 实例」实体词表，不验边谓词与 domain/range 且不拦文本 chunks 进向量库（E-36）；`altk-evolve` 的 `_authorize` 依赖 Python 私有约定、同进程可绕过（E-39）。
4. **对话拒答与神经预警均不可单独托底工具与写边界。** 纯聊拒绝的请求在工具模式下仍以 `9.8–65.7%` 发出高危工具调用，硬按权重微调会毁掉 `82–90%` 良性调用（E-35）；`StepSafe-8B` 精准在危害步介入仅 `29.3%` 且仍漏检 `10.9%` 危害轨迹（E-40）；MFOTL 规则不写 `lookup_call(t) ∧ lookup_result(t, p)` 会被单行注入击穿 `94–99%`（E-34）；`KAIROS` OS/proxy 边界写闸压低 ASR 至 `2.7%` 但不覆编码混淆外传且 `>=2` 并发 hold 让实用率跌至 `62%`（E-39）。

### 4.2 还不能当工作前提

1. **「上本体能稳定提准确率」。** E-01 的 ontology 是 `not measured`；E-12 是单工厂、答案写在文本里；没有跨域复现。
2. **「通用可逆性打分有效」。** POLAR 原锚撤回（W-03/W-04）；`T1-only ≈ full` 旧观察不可用，外部确定性网关现由 E-34/E-35/E-40 接替。
3. **「SHACL 通过 = 全域校验通过」与「神经步级/Judge 单一托底」。** `pySHACL` 与 `TopQuadrant/shacl` 存在空靶跳过与 `DASH.FailureResult` 漏进 `conforms` 陷阱（E-38）；单一 LLM Judge 在扰动下非线性失稳（`2609.12002`），`HRKG-HD` 需 `1+5` 深模型采样不适用在线同步低延（E-38）。
4. **「护栏的收益大于误拦成本」。** 审批量有模拟数，false-veto 没有标注；`γ_m` 是假设（E-15；非本体、模拟）。
5. **「写路径在多并发与混淆外传下零损耗」。** E-39 已证 `KAIROS` 在进程外 OS/proxy 边界有效，但 `>=2` 并发 hold 致实用率 `90%→62%`，且精确值追踪不覆盖编码/混淆载荷；`Guarded Commits` 原生凭证明细率仍为 `0%`。
6. **「本体越完备越好」与「运行期证据图跨域零掉点」。** [Q-01](../../../topics/conclusions.md) 与 E-01 冲突；`VeriGraph` 仅测 4 表格基准、`GraphRail` 在线直连重生成让准确率掉 `3.0pp`（E-37）。

<a id="43-反向在已测条件下不要做"></a>
### 4.3 反向：在已测且源仍 admitted 的条件下不要做

1. **在强检索 harness 下为「提准确率」买结构化工件。** 被测量的摘要树/大纲/wiki/实体图没有可检出增益；PageIndex 大纲退化（E-01）。要买的是治理/预算/审计，不是准确率。
2. **仅用同进程 Python 约定（`_authorize`）或应用内 Prompt 充当写路径授权。** 必须将写闸放进进程外 OS/proxy/事务边界并设并发 hold 告警（E-39）；`open-ontologies` 仅是 CI 门，不能当写授权（E-20）。
3. **只写系统提示/靠对话对齐兜底 MCP 工具，或拿小校验器直接阻塞在线问答重生成。** E-35/E-40 证对话微调与神经步级守卫均不可单独托底，必须外接 Cedar/MFOTL；E-36/E-37 证强模型勿塞汇总语义层（`68%→31%`），`GraphRail` 勿直连在线 ReAct 阻断（`-3.0pp`），`VeriGraph` 须防 `w/o Traj SFT` 伪高 GR 假象。

**原锚撤回、保留为条件/历史边界的两条**：
- 「把 T1-only 可逆性分数当通用判据」——原锚 POLAR 撤回（W-03），现由 E-34/E-35/E-40 接替。
- 「用单一 accuracy 或 `conforms=true` 代表语义正确」——需同时查过程轨迹忠实度（E-37）与 `targeted > 0` + `DASH.FailureResult`（E-38）。


<a id="7-证据边界"></a>
### 4.4 证据边界

这份交付物的判断都来自 [conclusions](../../../topics/conclusions.md) 的 E-01…E-27 与 E-33…E-41、C-01…C-04。引用时注意：

- E-01/E-08/E-14/E-15/E-18 是 harness/度量证据，不是本体专属；不要把「结构化上下文」读成「本体」。
- **换词检查（历史，`推测`）**：早期统计过「把本体换成任意结构化上下文后仍成立」的比例（W-08）；参与源已按 §4 重置，计数停用；要重算等新源。见 [execution-forms](../../../topics/execution-forms.md)。
- **E-02/E-03/E-04/E-13/E-16 已 `withdrawn`**（原结论仅留历史）；Wave-2 新增 **`E-37..E-41`** 与 **`E-21/E-33..E-36`** 为现役 admitted/probation 一手锚。E-15 仍 `contested`（模拟、非本体）。
- E-20/E-38/E-39/E-41 中的开源项目（共 17 个在库、含 `pySHACL`/`TopQuadrant/shacl`/`oxigraph`/`openfga`/`altk-evolve`）均为 pin commit 静态读码（`未测`），不是在线生产压测。
- 本仓库没有独立复现；「已核」只表示原文/代码读对了，不表示命题被 `已证`。

更细的边界见 [03 机制参考](../../03-mechanism-reference/README.md) 与 [附录 §3.7](../../03-mechanism-reference/05-appendix-constraint-spectrum.md#37-本章不能证明什么)。
