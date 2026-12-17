---
status: draft
updated: 2026-11-14
---

# 02 判定派 · 局部结论

> 本页是本派的局部判断账本。跨派/对外引用的结论升到 [conclusions](../conclusions.md) 的 E-xx；`02-Lx` 只在本派内使用。

| ID | 判断 | 等级 | 证据 | 备注 |
|---|---|---|---|---|
| 02-L1 | curated 不等于可靠；标记精确度仅略优于随机 | withdrawn | E-02（已撤回） | 2026-11-12 源撤回，等级随证据降；待新 checker 源重写 |
| 02-L2 | 接地等级显式化在医学 QA 上整体最优 | withdrawn | E-03（已撤回）；2026-11-12 等级随证据降 | 等级是**模型在 answering 阶段自评**、未校准；不能当形式保证（见 02-L8） |
| 02-L3 | 误报与漏检谁更贵由代价比 r 决定；**没有 r 就不能下结论**（安全关键域 r 常让漏检更贵，与本句旧写法相反） | 推测 | 仓库推断 | 旧写法「误报比漏检更贵」无条件、可反转，已作废；给出 r 才成判断 | 待仓库外验证 |
| 02-L4 | （口径提醒，非判断）选阈值至少需要 catch/FA 与代价比，单报准确率不够 | 推测 | 分析 | 原句「判定器需要校准」是无人反对的套话；保留仅作口径提醒，不作结论引用 | 曲线 + 代价 |
| 02-L5 | ontology check 必须先超过「空结果重试」基线：后者在人工 fault 上 catch 79.2%、FA 0% | withdrawn | E-02 / Ontology Catch | 2026-11-11 源移出；待重写。否则只是多一次重试 |
| 02-L6 | 没有单一向优的本体来源：data-derived precision 72.3% / catch 8.2%；curated 57.1% / 18.9%；LLM 不稳定 | withdrawn | E-02（已撤回）；2026-11-12 等级随证据降 | catch/FA 必须分开报 |
| 02-L7 | 同一个本体既做 context 又做 checker 会降低 catch（同源确认偏差） | withdrawn | Ontology Catch（探索性） | 2026-11-11 源移出；待重写。需要独立 checker |
| 02-L8 | grounding level 是模型自评的弱信号，不是形式保证；entailed 94.9%/supported 82.1% 是切片，未校准 | withdrawn | E-03 / OA-RAG | 2026-11-11 源移出；待重写。作者自述无形式保证 |
| 02-L9 | 检索是主瓶颈：gold evidence 完全检索率 MCQ 61.7% vs OQ 23.6% | withdrawn | E-03 / OA-RAG | 2026-11-11 源移出；待重写。先修检索，再修推理 |
| 02-L10 | 输出校验要六类（schema/基数/来源/新鲜度/跨字段/合理性）+ 三态；把 undetermined 当 pass 会污染分母；只有前两类成本低 | 推测（综合） | checker F7/F8；[output-validation](./checker/output-validation.md) | cross-field/合理性误报未测；Great Expectations 映射待核 |
| 02-L11 | 绝对打分下，LLM 裁判存在广泛「能力依赖性宽松」（对更强/相近弱答案的假阳性放水随能力上升显著增加，$r \ge 0.83$）；即使 5 模型无权投票仍残留 20.7–44.9% 假阳性放水。可结构化验证的边界不可被 LLM 裁判替代 | 已核（论文实测） | [Can We Trust LLM Judges digest](../../00_src/papers/2609.12002-trust-llm-judges/digest.md) | Microsoft+MIT 2026-09 `admitted (probation)`；`execution_form: none` |
| 02-L12 | 残余开放语义必须使用 LLM 裁判时，应分拆报告 `FPR / FNR` 并采用异构面板 + 基于分歧度实时校准的加权投票（追平先知 0.5pp 内）；前提是面板多数成员具备该任务判断力 | 已核（论文实验） | [Can We Trust LLM Judges digest](../../00_src/papers/2609.12002-trust-llm-judges/digest.md) | 补 calibration 线新实证，不覆盖高风险绝对判据 |
| 02-L13 | W3C SHACL 参考引擎（`RDFLib/pySHACL`）可确定性接种外部 `ont_graph` 并逐 Shape 执行校验（`Validator.run` / `gather_rules` / `apply_rules`），但原生两态返回会把「`targeted=0`/自造非法 `sh:` 谓词」折叠进 `conforms=True`，生产必须外包元形状校验 + 三态门控 | 已核（代码） | [pySHACL digest](../../00_src/open-source/rdflib-pyshacl/digest.md)；互证 E-25 / E-27 / **已升 E-38** | `admitted`（foundation，374★，`execution_form: engine`）；本地未跑测试套件，性能未测 |
| 02-L14 | 证据接地从“模型自评文本标签”升级为“运行期环境变量强锚定 DAG（`compute/bind/infer`）”：VeriGraph-8B 在 4 基准达到 Overall 73.68 / GR 87.61%；但 `w/o Traj SFT` 证明可刷出 95.01% GR 而任务崩至 37.78（TableBench 6.22），因此接地率必须与任务正确率双门限合评 | 已核（论文实验） | [VeriGraph digest](../../00_src/papers/2606.16603-verigraph/digest.md)；**已升 E-37** | `admitted`（RUC + `RUC-NLPIR/VeriGraph` + 独立引证）；需训练开源骨干，直接零样本 Prompt 退回 Prompt-Veri |
| 02-L15 | 终局答案对不等于推理过程有据（Search-R1 正解子集仍含 19.6–55.1% 过程错误）；把小模型（0.5B–4B）降格为纯三元组提取器并配确定性字段最小门限对齐与六态判定表，离线 `F_6` 超越 GPT-4.1-mini 15–35pp、5-seed 方差 ≤±0.6，但在刚性 ReAct 槽接口直接文本介入会降低准确率（42.0→39.0） | 已核（论文实验，probation） | [GraphRail digest](../../00_src/papers/2611.06662-graphrail/digest.md)；**协同支撑 E-37** | SNU+Korea Univ. `probation`；解码约 1,500 tokens / 1.18–1.28s (0.5B)；纯 QA 多跳场景 |
| 02-L16 | Java/Jena 官方 SHACL 参考引擎 `TopQuadrant/shacl` 与 `pySHACL` 存在**跨引擎同构盲区**：空靶（`focusNodes.isEmpty()`）跳过约束并写入 `sh:conforms=true`；且 `produceFailuresMode` 下执行异常生成 `DASH.FailureResult`，而 `updateConforms()` 仅检 `SH.ValidationResult`，调用方不额外扫 `FailureResult` 会把引擎崩溃误作 `conforms=true` 放行 | 已核（代码） | [TopQuadrant/shacl digest](../../00_src/open-source/topquadrant-shacl/digest.md)；互证 E-20 / **已升 E-38** | `admitted`（248★，Apache-2.0，`execution_form: engine`）；Java/Maven `mvn test` 未运行 |
| 02-L17 | 开放长文本幻觉往往跨句丢失背景修饰限定（LHD 644 tokens，LDS 29.39，低频实体 98% 幻觉）；把限定符编码进以事实为锚点的超关系图（HRKG）配未训练前向 RGAT + 反向验证，篇级/句级 F1 达 66.1/72.4（高长依赖桶 77.5 vs GCA 67.2），但 `1+5` 采样与反向验证时延限制其仅作离线高价值质检 | 已核（ACL  Findings 正文，probation） | [HRKG-HD card](../../00_src/conferences/acl-2026-hrkg-hd/acl-2026-hrkg-hd.card.md)；**协同支撑 E-38** | ACL 2026 Findings（NUDT 单机构、`probation`）；代码待核上线 |
