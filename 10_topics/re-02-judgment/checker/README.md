---
status: draft
updated: 2026-11-14
rq: [RQ2, RQ4, RQ5]
evidence: [E-20, E-25, E-27, E-38]
---

# 输出后判定：结构规范双引擎 vs 长依赖超关系语义检验

> **2026-11-14 升级（`E-38`）**：此前因原 E-02（Ontology Catch）撤回，本页实证长期仅余 `pySHACL` / `open-ontologies` 与 `2609.12002`。第二波新增两路现役支撑：**① `TopQuadrant/shacl`（Java/Jena 参考引擎，`admitted`）**——与 `pySHACL` 证实**跨语言 SHACL 引擎的同构空靶与 `DASH.FailureResult` 静默陷阱**；**② `HRKG-HD`（ACL 2026 Findings，`probation`）**——以超关系事实图谱 + 前向 RGAT + 反向验证补足开放长文本跨段限定矛盾检验。原 Ontology Catch 的 F1–F6 仍标 `推测` 仅留历史口径参照。

> 产出已形成、尚未被使用。这里问「用什么校验层、分别抓得住什么错、以及各自不可踩的静默失效陷阱是什么」，不负责动作前拦截（[action-gate](../../re-01-constraint/action-gate/README.md)）或推理期约束（[reasoning-gate](../../re-01-constraint/reasoning-gate/README.md)）。
>
> **2026-11-12 历史说明**：原效应量来源 Ontology Catch（E-02）已撤回（[tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809)）——三源 catch/FA、precision、空结果基线等数字作**历史示例，不作活证据**，等级降 `推测`。

## 状态

| 项 | 值 |
|---|---|
| 已发现 | **11 条**（F1–F6 历史示例 `推测`；F7–F8 `open-ontologies`、F10 `pySHACL + TopQuadrant/shacl` `已核(代码)`；F11 `HRKG-HD` + `2609.12002` 语义判定 `已核(论文)`）（[findings](./findings.md)）+[output-validation](./output-validation.md) |
| 未发现 / 开放 | 6 条（[frontier](./frontier.md)） |
| 下一步 | 3 个候选（[frontier](./frontier.md)） |
| 最后扫描 | **2026-11-14** |
| 覆盖 | 确定性 SHACL 双引擎结构校验 + 开放长文本 HRKG 语义一致性检查 + 结果对象六类校验；不含格式语法与行为测试（见 [00-harness/verification](../../00-harness/verification.md)） |

## 当前判断

- **判定器本身是研究对象（机制参考）。** 不是「有没有本体」，而是「哪种来源、什么代价、漏检/误报怎么换」。`推测`（源撤回）
- **三种来源无单一向优（历史示例）。** 真实答案上 curated catch 18.9%、FA 16.8%；data-derived 8.2%/3.5%；LLM 生成不稳定（同 recipe 不同 draw 差异大；masked 三个 draw 均值 5.0%/1.8%）。precision（人工故障 + 25% 错答案假设）curated 57.1、data-derived 72.3、LLM masked 93.7，不能与真实答案口径混用。`推测`（源撤回）
- **curated 的 FA 主源是 declaration/domain-range，不是「与数据矛盾」（历史示例）。** 盲审 32 个 FA 的双标注一致项中 undeclared term 17、closed-world 11，data clash 0；Table 5 的矛盾是另一类观察，不能拿来解释 FA。`推测`（源撤回）
- **先超过空结果重试基线（历史示例）。** 空结果重试在人工 fault 上 catch 79.2%、FA 0%；真实答案上 catch 2.5%、FA 0.1%。`推测`（源撤回）
- **LLM judge 检错更多，但修坏多于修好（历史示例）。** 真实答案 catch 40.3%、FA 16.2%；40 修好 / 83 修坏；curated/data-derived 的结构检查对 changes of meaning 是 0%，judge 能抓这类错；但每条答案一次模型调用，成本/稳定性未测，不能默认更好。`推测`（源撤回；部署判断亦 `推测`）
- **同源检查的 catch 下降是探索性观察。** 同一 artifact 既做 context 又做 checker 时 catch 下降；机制（确认偏差 vs 信息冗余）未定，不能写成「必须不同源」的部署规则。`推测`
- **checker 要报三态。** 通过 / 违反 / 未检查完；把「没检查完」合并进 pass 会污染 catch/FA 的分母。代码审计表明参考引擎 [pySHACL](../../../00_src/open-source/rdflib-pyshacl/digest.md) 原生仅返回两态 `conforms`（会把 `targeted=0`/自造非法 `sh:` 谓词折叠成 `True`），工程上必须外包 `shacl-shacl` 元检验 + 三态门控（如 `open-ontologies` 把 undetermined 做成独立 exit code）。`已核`（代码；未跑）
- **结构边界先用确定性 checker，不以 LLM 裁判代偿（`02-L11`）。** LLM 裁判在绝对打分上存在能力依赖性宽松（$r \ge 0.83$，5 模型无权投票仍留 20.7–44.9% 假阳性放水，[2609.12002](../../../00_src/papers/2609.12002-trust-llm-judges/digest.md)）；能落进 `pySHACL`/结构校验的问题不应让 LLM 裁判承担。`已核`（论文实验，probation）
- **覆盖与保证不可兼得。** 同一 SHACL 引擎的两条路径：默认支持 `sh:sparql` 但会 skip；verified 覆盖 Core 但拒绝 `sh:sparql`（22/120）。选型时要说明用哪条、拒了什么。`已核`（代码；未跑）
- **双引擎验证的 SHACL 静默假 pass 陷阱（`E-38` · `pySHACL` + `TopQuadrant/shacl` 源码核实）。** Python (`pySHACL`) 与 Java/Jena (`TopQuadrant/shacl`) 均把空靶命中（`targeted=0` / `focusNodes.isEmpty()`）放进 `sh:conforms = true`；更危险的是 Jena 引擎在开启 `produceFailuresMode` 后，约束运行崩溃写入 **`DASH.FailureResult`**，而 `updateConforms()` 只扫描 **`SH.ValidationResult`**，若调用方未显式排查 `FailureResult` 会把「引擎报错崩掉」当 `conforms=true` 静默放行！`已核`（双引擎源码）
- **长文跨段限定幻觉需要超关系图 + 反向验证，且仅宜离线高价值检查（`E-38` · `HRKG-HD` ACL 2026 Findings `probation`）。** 长文档幻觉常在长距离修饰限定语之间相互拆台（LHD 平均 `644 tokens`、`LDS 29.39` 达 PHD 的 `30×`）；把 qualifier 挂上事实节点建超关系图配未训练前向 RGAT 与反向验证，在 LHD 篇级 F1 从普通三元组图 `GCA 60.8` 提至 **`66.1`**（句级 `72.4`，高长依赖桶 `77.5` vs `67.2`），但因须 `1+5` 采样与反向问询高时延，不适合线上低延迟阻断。[card](../../../00_src/conferences/acl-2026-hrkg-hd/acl-2026-hrkg-hd.card.md)

## 文件地图

| 想知道 | 去 |
|---|---|
| 三种来源/curated FA 归因/空结果/同源（探索性）/失效 | [mechanism](./mechanism.md) |
| 接口/成本口径/公式、建库参数、curated 审计、LLM judge 分支、部署抽样/客户指标、catch ≥30% 门 | [mechanism](./mechanism.md) |
| 每条判断的证据/数字/条件 | [findings](./findings.md) |
| 结果对象校验（六类 + 三态 + fixture 检查） | [output-validation](./output-validation.md) |
| 还缺什么、下一步看什么 | [frontier](./frontier.md) |
| 原始论文（已移出） | [tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37809) |

## 边界

- **只查语义/结构，不查格式/行为。** 格式检查管不到语义；测试管不到语义。
- **不保证发现语义错。** 类型都对、关系方向反了/边界划错，curated/data-derived 的结构检查抓不到（changes of meaning catch 0%）；需要 LLM judge/人工。judge 能抓这类错，但修坏多于修好（F6），不能默认更好。
- **不解决「该不该阻断」。** 判定只是信号；阻断/退回/仅标注是策略层。

## 关联

- 派：[02 判定](../README.md) · 结论：[原 E-02（已撤回）](../../conclusions.md) / [E-20](../../conclusions.md)
- 相邻：[evidence](../evidence/README.md)（证据接地）· [00-harness/verification](../../00-harness/verification.md)
- 成本：[re-06-measure/feasibility](../../re-06-measure/feasibility/README.md)
