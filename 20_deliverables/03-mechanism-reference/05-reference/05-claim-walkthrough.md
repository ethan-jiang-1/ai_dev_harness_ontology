---
status: draft
updated: 2026-11-28
parent: ../README.md
---

# Claim 走查：读路径过滤能防止敏感数据泄漏吗？

> 本页示范如何把一条常见主张拆成「位置 → 源码证据 → 成立到哪 → 哪些条件下失效」四步；本文工作定义中「泄漏」指不该被当前主体看到的主语或宾语侧三元组出现在检索结果中（依据见 [07-outside §2.2](../02-positions/07-outside.md#22-读路径拦截read-path) 与 [02-boundaries](../04-evidence/02-boundaries.md)）。

## 0. 一页结论

**位置**：`read-path`（轴外，不在六位置强度谱）。

**成立到**：在**正常路径**、**有 policy**、**只读检索**、**只删 subject 侧**的条件下，它能把被 `tg-pol:blocks` 命中的 subject 侧三元组从结果里删掉。`已核（代码）`（E-20）

**不成立到**：不能据此说「防止敏感数据泄漏」，更不能说「访问控制/授权」。四条硬边界：**异常 fail-open、源码已核不删 object 方向（E-23）、post-filter 只有 1 个入库实现、不拦写/落盘**。`已核（代码）`（E-20 / E-23）/ `已核`（E-22）

> 一句话：**它是 best-effort 可见性过滤，不是闸，不是授权。**

## 1. 把 claim 拆成三句

<img src="../_figures/claim-provenance-walkthrough.svg" alt="Claim 四步解剖示范：读路径过滤能防止敏感数据泄漏吗？" width="100%">

<sub>图注：四步示范如何用 03 坐标系拆解一条常见主张——先拆三句可判句，再定坐标为轴外 read-path，逐项核实源码四条硬边界，最终收口为「best-effort 可见性过滤，非闸非授权」并区分未修清单与未测空白。</sub>

| # | 可判句 | 判定 | 依据 |
|---|---|---|---|
| 1 | 机器在检索返回前，按 policy 删除了被 block 的 subject 侧三元组 | **成立** | E-20：trustgraph 加载 SHACL-AF NodeShape，跑 `sh:SPARQLTarget` + `sh:SPARQLRule`，命中 `tg-pol:blocks` 的 subject 侧三元组从结果删除 |
| 2 | 删除后，敏感数据不会出现在结果里 | **只在窄条件成立**：正常路径 + 有 policy + subject 侧；object 方向/Fail-open 不成立 | E-20 的边界；本文 §3 |
| 3 | 因此它能当访问控制（授权） | **不成立** | E-22/N07：读路径 ≠ 写授权；有标签 ≠ 有策略 ≠ 执行正确 |

> **「防止」是第 2 句的强读法。** 第 1 句成立不代表第 2 句成立；第 2 句成立也不代表第 3 句成立。

## 2. 为什么是 read-path

| 候选位置 | 为什么不是 |
|---|---|
| **context** | context 是「给什么」；read-path 是「检索返回前删什么」。它改变的是结果集，不是上下文组织 |
| **action** | action 在副作用发生前拦动作；read-path 只影响读，不拦写/落盘 |
| **commit** | commit 管授权与落盘；read-path 不是授权 |
| **checker** | checker 验输出；read-path 在输出前改输入 |

> 它不在六位置，是因为只有 1 个实现、fail-open、单侧过滤，不满足「≥2 个独立实现」的扩轴规则（[outside §3.2](../02-positions/07-outside.md#32-read-path检索返回前)）。

> **read-path 不是一种机制。** 已入库代码覆盖三条子路径：post-filter（`trustgraph`，node/subject，fail-open）、图内策略账本（`fluree/db` `v4.2.9`，缺策略默认拒绝 fail-closed，但强绑专用不可变账本且缺代理端到端压测，**2026-11-28 已作为权限过滤第二独立代码实现入库**，见 [E-23](../../../10_topics/conclusions.md)）、VoID schema 路由（`sparql-llm`，按 VoID 元数据选路，见 [E-21](../../../10_topics/conclusions.md)）；另有 rewrite（sparql-guard）与 scan（holosdb）处于候选队列。**本文走查对象聚焦通用外挂式 post-filter（`trustgraph`）**：就通用图库外挂后置过滤而言，当前仍受单实现、fail-open 与主语单侧三限制约束。见 [read-path §3/§7](../../../10_topics/re-01-constraint/commit-gate/read-path.md)。

## 3. 成立到什么程度

| 条件 | 成立吗 | 说明 |
|---|---|---|
| 只读检索、结果集返回前 | 是 | 机制的触发点 |
| 有 `urn:graph:policy` 且 shape 命中 | 是 | 没 policy 就无从删 |
| 只删 subject 侧 | 是 | 这是它的设计，不是缺陷；但意味着 object 方向不管 |
| object 方向也不泄漏 | **否（代码已核）** | E-23 源码核实 `_triple_blocked` 只查 `triple.s`，敏感节点落在 object 位置时不删；生产泄漏率未测 |
| 异常时 fail-closed | **否** | 异常 fail-open（E-20）；出错时可能放行 |
| 有第二个独立实现 | **已有跨形态双实现** | `fluree/db`（E-23）已补齐图内策略默认拒绝第二实现，但强绑专用账本；通用外挂 post-filter 仍只有 `trustgraph`，另有 `sparql-llm`（E-21）VoID 词表路由 |
| 能当写授权/落盘授权 | **否** | 读路径 ≠ 写授权（E-22） |
| 覆盖向量/文档检索 | **未测（推断）** | E-20 的 trustgraph 是图查询结果过滤；03 没有说它覆盖向量/文档检索 |

**结论**：它成立的范围是「正常路径的 subject 侧可见性过滤」；超出这个范围，每一格都要单独证。

## 4. 四条不成立条件（缺一条就不能当闸）

1. **异常 fail-open**：解析或规则执行出错时放行，而不是拒绝。W3C SHACL-AF 对不支持的 custom target 仅记「behavior undefined」并建议告警，不要求强制拒绝——因此 fail-open 是实现选择而非标准必然（[SHACL-AF 卡](../../../00_src/standards/w3c-shacl-af/w3c-shacl-af.card.md)），且结果集事后删行与「查询时对象不可见」在否定/聚合语义上不等价。
2. **只删 subject 侧**：源码已核 `_triple_blocked` 仅检查 `triple.s`（E-23），敏感节点出现在 object 方向时原样返回。
3. **不拦写/落盘**：它不改变写路径；不能替代 commit gate。
4. **通用外挂 post-filter 仍单实现且均缺代理压测**：尽管 `fluree/db` 已补齐图内策略第二实现，但其强绑自有不可变账本（`BUSL-1.1`），而外挂后置过滤仅 `trustgraph` 且两路线均缺代理回路端到端泄漏实测。

> 这四条不是「永远不行」，是「在这四条修好之前，不能把 B 读成 A」。**§4 是「未修」；§5 是「未定义/未测」，两类要分开写。**

## 5. 缺什么（回 frontier，不在本文补）

| 缺口 | 补它需要什么 | 在哪 |
|---|---|---|
| 第二实现 | 另一个 pin commit 的 read-path 实现 + 调用点 | [gaps §2](../04-evidence/03-gaps.md) |
| object 方向 | object 用例 + 期望（敏感 object 不出现） | [gaps §2](../04-evidence/03-gaps.md) |
| fail-closed | 异常路径的阻断测试 | [gaps §2](../04-evidence/03-gaps.md) |
| 泄漏率/误拦率 | 实测（当前 0 个） | [measurement §2](../03-across-positions/03-measurement.md) |
| 「敏感数据」分类 | 领域标签/策略来源（E-22：策略层无领域本体来源） | [E-22](../../../10_topics/conclusions.md) |
| 共同 10 用例协议 | sparql-guard 已跑 10 用例（7 pass、1 alias leak、0 false-block）；trustgraph/holosdb 是复刻；还没有率 | [read-path §8](../../../10_topics/re-01-constraint/commit-gate/read-path.md) |
| alias/实体解析 | 未类型化 alias 会漏（EXP-002）；前置能修 node-level、不修 predicate-level（EXP-003）；规范只强制「已断言 sameAs 则展开」，不强制「先于过滤」（read-path §9–§10） | [read-path §8–§10](../../../10_topics/re-01-constraint/commit-gate/read-path.md) |
| coverage 的失效类 | 七类（A–G）里没有「泄漏」类；不要用覆盖率矩阵替这条 claim 的证据 | [coverage §2](../03-across-positions/01-coverage.md) |

## 6. 怎么用（读者动作）

- **当可见性过滤用**：可以；但要标清路线边界——外挂 post-filter（`trustgraph`）为 best-effort/fail-open/仅主语侧，图内策略（`fluree/db`）绑专用账本且缺代理端到端泄漏实测（另有 `sparql-llm` VoID 路由）。
- **当授权用**：不行；要么补 commit gate，要么用真正的策略执行点。
- **量什么**：泄漏率（subject/object 分开）+ 误拦率 + 异常路径行为；三个都量不出，就写 `unknown`，不要写「已防止」。
- **写进方案时**：把 §4 四条写成「未修清单」，不要写成「已知风险，可接受」。

## 7. 与 01 及上游的分工

- 值不值得做 → [01](../../01-capability-status/README.md)：读路径在 01 是 B（可试点），不是 A。
- 判定单位 / `skip` / 冲突次序 → [policy F4](../../../10_topics/re-01-constraint/policy/findings.md)：有 LEAK-T1 的构造例，明确「skip ≠ allow」；审计字段见 [output-validation §2.5](../../../10_topics/re-02-judgment/checker/output-validation.md)。
- 本文只回答：**这条 claim 成立到哪、什么条件下不成立。**
