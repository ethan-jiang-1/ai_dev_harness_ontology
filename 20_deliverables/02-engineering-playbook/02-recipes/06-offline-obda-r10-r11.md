---
status: draft
updated: 2026-12-19
parent: ../README.md
basis: E-20/E-38/E-46；execution-forms 代码核对；Apache Ossie informative 草案
---

# R10–R11 · 离线校验与 OBDA：不在实时控制回路里的成熟执行（A 可先落地）

> 这两条配方都运行在实时代理回路之外，是少数可先落地的成熟工程能力：离线校验守住数据与规则入库质检，OBDA 负责关系库查询重写，两者**均不承担在线阻断或写授权**。完整源码对比见文末深入区。

## 0. 先看两个最容易搞混的现场（15 秒分清界限）

<img src="../_figures/offline-ci-and-obda-flow.svg" alt="R10 离线/CI 三态 SHACL 门禁与 R11 OBDA 只读 SQL 重写并行架构及非阻断边界" width="100%">

<sub>图注：上路为 R10 离线/CI 四门校验链与显式三态输出（防 shell 退出码吞没 UNDETERMINED 与 NL2SHACL 非标词表）；下路为 R11 Ontop OWL 2 QL 只读 SQL 查询重写流；底部明确两者均不承担在线动作拦截或持久化写授权。</sub>

```text
[示意 · 为什么离线质检和查询重写都不能当成在线安全闸？]
现场 A（CI 假绿灯）：构建流水线跑完 SHACL 校验返回 exit 0，大家以为数据全合规 →
        翻开报告才发现 targetClass 拼错命中 0 个节点，或者外层脚本把「未检查完」吞成了通过！
现场 B（OBDA 误当写闸）：团队用 ontop 把 SPARQL 重写成 SQL 查出报表，就宣称「本体已上线护航」 →
        它只把本体公理编译进只读 SELECT 查询，既不验 Agent 回答对不对，也管不住任何 UPDATE/DELETE！
```

### 按问题选哪一条

| 你的问题 | 选 | 不要选 |
|---|---|---|
| 数据入库、发布或 CI 合入前要查结构约束，且必须分清「通过 / 违反 / 未判定」 | **离线/CI SHACL（R10）** | 在线输出校验（R5） |
| 已有 OWL 2 QL 本体、稳定关系库与 R2RML 映射，想让 SPARQL 实时重写成 SQL | **OBDA 查询重写（R11）** | R10 只验数据不查库 |
| 需要拦截 Agent 越权写盘或主数据合并 | **两者都不行** | 走 R6 动作闸 + R9 进程外提交闸 |

---

<a id="r10--离线ci-shacl把没检查完做成第三态"></a>
## 一、R10 · 离线/CI SHACL：把「没检查完」做成显式第三态（A 可先落地）

### 1.1 目标、适用边界与接缝形态

在数据发布、ETL 或规则变更合入 CI 前，用 SHACL 形状做确定性结构质检；**核心工程纪律是把「没查到 / 没检查完（`UNDETERMINED`）」显式独立出来，绝不允许空转或折叠成通过**。位于离线/CI `checker` 位置，执行形态为 `compiled` 或 `engine`。

| 适用场景 | 不适用场景 |
|---|---|
| 数据发布、ETL 批处理与本体/规则仓库 CI 门禁 | 代理在线生成后的自动拒收与重试（去 R5） |
| 已有 RDF/OWL 数据及手写或派生 SHACL 形状 | 需要完整 OWL DL 推理或子类自动展开 |
| 可接受批处理时延、需要本体变更影响报告 | 需要单次写授权（去 R9）或宾语侧读权限过滤（去 R8） |

### 1.2 正式非可执行规格契约（示例/未测，字段对齐 [04-artifact-pack](../04-appendices/04-artifact-pack.md)）

与 R5 在线校验共享同一份防空转三态解包契约——**漏掉 `targeted_focus_nodes`、`negative_control_violations` 或 `dash_failure_results` 照样会掉进双引擎空靶静默放行陷阱**：

```json
{
  "_meta": "示例/未测 — R10 离线/CI 三态 SHACL 校验与变更影响报告契约",
  "shacl_ci_report": {
    "shapes_source": "derived_or_handwritten_v2",
    "meta_shacl_valid": true,
    "vocab_whitelist_passed": true,
    "negative_control_violations": 3,
    "targeted_focus_nodes": 1240,
    "raw_engine_conforms": true,
    "dash_failure_results": [],
    "violations": [],
    "checked_constraints": 42,
    "passed_constraints": 42,
    "undetermined_constraints": 0,
    "verdict_three_state": "PASS",
    "fail_closed_invariant": "IF NOT meta_shacl_valid OR NOT vocab_whitelist_passed OR negative_control_violations == 0 OR targeted_focus_nodes == 0 OR len(dash_failure_results) > 0 OR undetermined_constraints > 0 THEN verdict_three_state = UNDETERMINED"
  },
  "closure_diff_report": {
    "entailments_lost": 0,
    "monotonicity_violations": 0,
    "skipped_axioms": [],
    "exit_code": 0
  }
}
```

### 1.3 按依赖推进的做法与验收停线

1. **先建正反双例盘**：每条 SHACL 规则配已知违规坏样本（负控制）、干净样本与不支持约束样本；无负控制的规则不得进入 CI。
2. **严审派生与大模型草拟的 shapes**：可借 `semantica` 从本体派生初稿，或用大模型草拟规则，但据 `NL2SHACL-Bench`（probation，6 域 234 条）实证，前沿模型虽语法合格率达 86.8%–100%，仍普遍自造 `sh:condition/sh:if/sh:then` 非标词表、吞掉逆路径并写偏 `sh:targetClass`——所有形状入库前必须连过 **RDF 解析 → `SHACL-SHACL` 元校验 → `sh:` 词表白名单 → 负控必捕**四道门。
3. **保留原始结构化三态报告，绝不裸读 `sh:conforms` 布尔值或 shell 退出码**：`rdflib/pySHACL` 与 `TopQuadrant/shacl` 在目标集为空时均默认返回通过，且后者生成的异常失败节点（`DASH.FailureResult`）不参与总布尔值计算；CI 封装脚本必须直接解析结构化校验报告、验证 `targeted_focus_nodes > 0` 与 `dash_failure_results == []`，且 `UNDETERMINED` 与 `FLAG` 同等阻断发布。
4. **变更前跑双引擎交叉与影响比对**：本体或形状更新时用双独立 SHACL 引擎交叉校验并核对受影响实体范围，把跳过的约束与变更影响面一并写入 PR 评审单。

| 验收维度 | 通过线 | 硬停线 |
|---|---|---|
| **防空转与负例** | 已知坏样本 100% 触发违规、`targeted_focus_nodes > 0`、`dash_failure_results = []`；干净样本误报 ≤ 5%（工程建议） | 负例未捕或空靶仍判 `PASS` → **阻断发布** |
| **三态与覆盖透明** | 明确上报 `PASS / FLAG / UNDETERMINED` 与被跳过约束（如严格分支拒绝 `sh:sparql`） | 折叠成二元布尔或隐瞒跳过项 → **停** |
| **职责边界** | 仅作离线/CI 质检门禁 | 拿 CI 报告充当在线自动拒收或单次写授权 → **停** |

---

<a id="r11--obda-查询重写本体在查询编译时被执行"></a>
## 二、R11 · OBDA 查询重写：本体在查询编译时被执行（A 可先落地）

### 2.1 目标、适用边界与接缝形态

把 OWL 2 QL 本体、R2RML 映射与既有关系数据库绑定，在查询编译期将 SPARQL 自动展开重写为原生 SQL 执行。位于轴外 `supply`（数据访问层），执行形态为 `engine`——**它只改变「怎么查出数据」，不校验输出，也不承担写授权**。

| 适用场景 | 不适用场景 |
|---|---|
| OWL 2 QL 表达力内的概念查询 + 稳定关系库 Schema | 需要完整 OWL DL 推理或复杂一致性证明 |
| 能持续维护 R2RML 映射并复用既有关系库 | 关系表结构频繁变动、映射无人维护 |
| 需对只读分析查询提供统一语义视图 | 需要事务写入、主数据合并或安全写闸 |

### 2.2 最小契约与封装边界（示例/未测）

```json
{
  "_meta": "示例/未测 — R11 OBDA 只读查询编译与工具封装契约",
  "obda_bundle": {
    "ontology_ttl": "ontology-owl2ql-v3.ttl",
    "mapping_r2rml": "mapping-erp-v3.ttl",
    "db_properties": "jdbc-readonly.properties",
    "mapping_validated": true
  },
  "agent_readonly_tool_contract": {
    "tool_name": "obda_sparql_readonly_query",
    "is_read_only": true,
    "timeout_ms": 5000,
    "max_rows": 500,
    "log_generated_sql": true,
    "ablation_mode": "with_tbox_axioms"
  }
}
```

### 2.3 做法、消融对照与停线

1. **先做映射一致性预检**：每次本体、映射或库表变更先跑 `validate`，把结构与映射漂移拦在查询之前。
2. **保留生成的原生 SQL 与查询计划**：上线前打开 SQL 调试日志，核对重写后的 SQL 与手写基线结果一致、无笛卡尔积爆炸。
3. **强制做「去本体公理」消融对照**：同一批查询分别跑「映射 + 本体公理」与「仅映射无公理」——如果仅靠映射就能查出完全相同的结果，**严禁宣称本体产生了独立贡献**。
4. **停线**：映射校验失败、与手写 SQL 结果不一致、查询重写超时、或业务提出 DL 推理 / 事务写入需求 → 立刻停用 OBDA 路线，改走原生存储与独立写闸。
5. **三层语义模型与物理接地发布门（OntologyBench 实证，probation；Apache Ossie informative 草案对齐）**：若采用物理层 S（解析/粒度/Join/指标）、概念层 O（实体/值类型/关系）、映射层 M 三层格式（参考孵化期草案 Apache Ossie 0.3.0.dev0，注意其明确警告请勿在生产依赖该版本 schema），初稿优先交给能写脚本跑自检的通用编码代理而非纯提示词专用构建器（109 单元实测得分 0.588/0.571 vs 0.258/0.303）。挂载给下游求解器前必卡物理门槛：解析列值恢复 ≥ 90%、最小唯一粒度核验通过、Join 精度 ≥ 0.80 且综合客观分 ≥ 0.50（未达标者须标待核假设或回退裸数据，防止强模型在 Codex 配 GPT-6.1-sol 上出现 -2.4 个百分点负迁移）；若开展失败反馈修复，必须严格隔离未见库回归集（Cross-Unit held-out）并扣除 ±4.4 个百分点单次重跑噪声带，不可拿训练集涨分当泛化证据。

---

## 三、深入：开源源码边界与不能证明什么（架构评审区）

| 开源实现 | 源码核实行为（固定 commit 静态审计） | 硬边界与不能证明什么 |
|---|---|---|
| **`semantica`** | `OntologyEngine.to_shacl` 可从本体派生形状（小本体 1,729 字符 / 54ms），`validate_graph` 调 `pySHACL` 返回违规列表 | 默认 `inference="none"` 不展开子类；依赖较重（numpy/scipy/pydantic）；纯离线 CLI 非在线回路；派生形状质量与漏检/误报未测 |
| **`rdflib/pySHACL` + `TopQuadrant/shacl`** | 两套独立开源 W3C SHACL 核心/SPARQL 校验引擎，分别支持 `SHACL-SHACL` 元校验与完整 DASH 报告（原单人项目 `open-ontologies` 已于 2026-11-28 清退） | 仅作离线/CI 或旁路结构规则门，**非单次写授权**；双引擎均存在 `focusNodes` 为空时跳过约束直接返回 `conforms=true` 的陷阱，且 `TopQuadrant` 异常生成的 `DASH.FailureResult` 不翻转总布尔值；必须解析完整结构化报告并强制校验命中数 > 0 |
| **`ontop`** | `QuestQueryProcessor` 构造期做 `saturatedTBox` 饱和，`reformulateIntoNativeQuery` 执行 `rewrite → unfold → SQL` 并由 `QuestStatement` 只读执行（最小 H2 示例已通） | 仅限 OWL 2 QL 只读查询；无法证明本体独立于映射的贡献（缺消融）；大规模生产并发延迟与代理集成吞吐未测 |

**出处（可选上游）**：[execution-forms 代码核对](../../../10_topics/execution-forms.md#代码级核对2026-11-09) · [物理接地门](../../../10_topics/re-05-produce/generation/mechanism.md#physical-grounding-gate) · [T3 泛化边界](../../../10_topics/re-05-produce/refinement/mechanism.md#t3-generalization-boundary) · [结论总表](../../../10_topics/conclusions.md)（E-20 / E-38 / E-46） · [04-artifact-pack](../04-appendices/04-artifact-pack.md)

> 回 [recipes 索引](README.md) ｜ 回 [02 目录](../README.md)
