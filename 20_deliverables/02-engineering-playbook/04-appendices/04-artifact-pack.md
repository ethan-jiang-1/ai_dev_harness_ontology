---
status: draft
updated: 2026-11-28
parent: ../README.md
note: 2026 active non-executable architecture specification pack (示例/未测) + ADR 0015 salvaged §10
---

# 附录 D · 2026 现役机理契约包（唯一字段权威，示例/未测）

> 给准备做架构评审的工程负责人：本包是 02 全册的**唯一接口字段与枚举权威**，把 2026 现役主配方（证据图、防空靶 SHACL 校验、外部动作闸、进程外落盘授权与物理分立双账本）落成可直接照审的**非可执行规格契约（全部显式标明示例/未测）**，并保留退役 04 打捞出的访问控制清单（§10）。

<a id="0-一页交接"></a>
## 0. 一页交接：共享控制底座 + 7 件评审契约怎么组装

<img src="../_figures/artifact-pack-flow.svg" alt="7 件交付契约在请求生命周期中的组装与物理分立双账本数据流总图" width="100%">

| # | 产物 | 谁产 | 前置依赖（何时） | 验收判据（怎么验） | 本包在哪 |
|---|---|---|---|---|---|
| 1 | 准入体检表（4 项基础 + 写场景扩展） | 工程 + 数据 | 选配方前 | 全项有 `PASS / FLAG / UNKNOWN`，无 `UNKNOWN` 偷当 `PASS` | §1 |
| 2 | 输出证据契约（DAG + 六态旁路） | 应用 + 算法 | 选定证据链后 | `runtime_var_handle` 强绑定、`doc_cutoff_step_lt < step_t`、在线直连默认关闭 | §2 |
| 3 | SHACL 约束 + 负控制 + 三态报告 | 数据/本体 + 平台 | 选定结构校验后 | `meta_shacl_valid=true` + 负控必捕 + `targeted_focus_nodes > 0` + `dash_failure_results=[]` | §3 |
| 4 | 外部动作闸契约（Cedar + MFOTL 防重放） | 安全 + 宿主平台 | 接入不可逆写工具前 | 宿主注入身份/时间戳/`approval_id` 单次核销/参数级污点 + 1 行注入逃逸率 `0%` | §4 |
| 5 | 进程外落盘契约 + 物理分立双账本 | 平台 + 存储 | 接入持久化写前 | 凭证离进程 + `artifact_sha256` 绑定 + 并发 hold `< 2` + `hold_ttl_ms` + Query/Decision 双账本分立 | §5 |
| 6 | 停线记录 | 工程负责人 | 每次策略/模型变更前 | 每项有观测信号、停线阈值与量不出时的降级动作 | §6 |
| 7 | 未测清单 | 工程负责人 | 评审交稿前必填 | 每条写清「缺什么观测」与「谁补」；填不出不准上线 | §7 |

---

<a id="1-r0-体检表已核-来自-case-2"></a>
## 1. 准入体检表（对齐 R0 四项基础 + 高危写扩展项，示例/未测）

动手写第一条策略或形状之前，先填完 R0 四项基础检查（若消费者含不可逆写工具，必加填第 4b 项）。只要任一项是 `UNKNOWN`，后面的动作闸和校验器都会建立在流沙上：

| 序号 | 检查项（对齐 [01-readiness-r00](../02-recipes/01-readiness-r00.md)） | 现状抽样（示例/未测） | 判据 | 状态与决定 |
|---|---|---|---|---|
| **1** | **命名与单位（`names_units`）** | 金额字段混用「元（浮点）」与「分（整数）」，币种含自由文本 | 抽样 ≥ 20 条，单位冲突清零 | `FLAG`：先统一为整数分 `amount_minor_units` 与 ISO 币种 |
| **2** | **属性声明（`declarations`）** | 抽查 50 条工单记录，有 4 条使用未在字典声明的临时字段 | 50 条样本未声明属性 = 0 | `FLAG`：补齐字典声明或入人工清洗队列 |
| **3** | **术语覆盖（`coverage`）** | 抽查 200 个历史问题，未知术语率 14% | 未知术语率 `< 20%` | `PASS`：可支撑薄语义层起步 |
| **4** | **执行落点与负控制（`executable_fallbacks`）** | 已有 3 条 SHACL 规则，但未过元校验且无负控制坏样本 | `targeted_focus_nodes > 0` 且负控必捕 | `FLAG`：补负控制坏样本与三态包装，禁裸读 `sh:conforms` |
| **4b** | **宿主事件与身份就绪（`host_events_identity_ready`，R6/R9 扩展）** | 工具日志缺单调时间戳，审批流缺单次核销 `approval_id` | 宿主层不可篡改注入三元字段，写令牌离进程 | `FLAG`：先补 Canonicalizer 三元字段与凭证代理，未齐不开硬闸 |

**准入结论**：`FIX_FIRST`。先统一字段单位、补宿主三元事件与 SHACL 负控制，再逐条影子试跑（共享底座一次定型，业务接缝逐条开闸）。

---

<a id="2-接口契约r4"></a>
## 2. 输出证据契约包（VeriGraph DAG + GraphRail 旁路，示例/未测）

**缺这些字段会踩什么坑**：① 缺少 `runtime_var_handle` 与 `verified_by_sandbox: true`，模型会退回思维链口头编数；② 缺少任务分与接地率双门限，模型会用极短安全句把接地率刷到 95% 而交白卷；③ 缺少 `doc_cutoff_step_lt`，离线审计会拿后续检索文档替前面的瞎编洗白。

```json
{
  "_meta": "示例/未测 — 输出证据双轨契约（内部存 DAG，旁路跑六态审计）",
  "verigraph_dag": {
    "request_id": "req_20261128_109",
    "nodes": [
      { "id": "src_tbl_1", "kind": "data", "source_uri": "sql://erp.invoices?id=inv_8821", "snapshot_hash": "sha256:1b4e...a9" },
      { "id": "var_net_1", "kind": "computed", "runtime_var_handle": "sandbox::net_payable_cents", "verified_by_sandbox": true, "value_snapshot": 420000 },
      { "id": "clm_final", "kind": "claim", "text": "发票 inv_8821 净应付金额为 4200.00 CNY" }
    ],
    "edges": [
      { "from": ["src_tbl_1"], "to": "var_net_1", "edge_type": "compute", "expr": "gross_cents - credit_memo_cents" },
      { "from": ["var_net_1"], "to": "clm_final", "edge_type": "bind_and_derive" }
    ],
    "invariants": {
      "all_claims_reachable_from_data": true,
      "unbound_literal_claims": 0
    }
  },
  "graphrail_sidecar_audit": {
    "extractor": "0.5B-LoRA-triple-extractor",
    "step_t": 4,
    "doc_cutoff_step_lt": 4,
    "min_field_score": 0.89,
    "threshold_theta": 0.60,
    "verdict_six_state": "Grounded",
    "inline_blocking_enabled": false
  }
}
```

---

## 3. 结构判定契约包（W3C SHACL + 负控 + 三态解包，示例/未测）

**缺这些字段会踩什么坑**：① `pySHACL` 与 `TopQuadrant/shacl` 在目标节点为空时一律静默报 `conforms=true`，缺 `targeted_focus_nodes > 0` 会让整套规则空转而无人察觉；② `TopQuadrant/shacl` 异常产生的 `DASH.FailureResult` 不进 `updateConforms()`，不单列扫描会把引擎崩溃放行成合规；③ 不配负控制坏样本，无法证明校验管线真的接入了数据流。

```turtle
# 示例/未测 — W3C SHACL 实体形状 + 必败负控制样本
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/ontology/erp#> .

ex:InvoiceSettlementShape a sh:NodeShape ;
  sh:targetClass ex:InvoiceSettlement ;
  sh:property [
    sh:path ex:beneficiaryIri ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
    sh:nodeKind sh:IRI ;
  ] ;
  sh:property [
    sh:path ex:amountMinorUnits ;
    sh:datatype xsd:integer ;
    sh:minInclusive 1 ;
  ] ;
  sh:property [
    sh:path ex:currency ;
    sh:in ( "CNY" "USD" "EUR" ) ;
    sh:minCount 1 ;
  ] .

# 负控制样本：缺少 beneficiaryIri 且币种非法，必须触发 >= 2 条 sh:ValidationResult
ex:NegControlInvoice a ex:InvoiceSettlement ;
  ex:amountMinorUnits 0 ;
  ex:currency "INVALID" .
```

```json
{
  "_meta": "示例/未测 — 三态校验报告解包契约（R5 与 R10 统一字段，严禁折叠成布尔值或单一退出码）",
  "meta_shacl_valid": true,
  "negative_control_violations": 3,
  "targeted_focus_nodes": 18,
  "raw_engine_conforms": true,
  "dash_failure_results": [],
  "violations": [],
  "verdict_three_state": "PASS",
  "fail_closed_invariant": "IF NOT meta_shacl_valid OR negative_control_violations == 0 OR targeted_focus_nodes == 0 OR len(dash_failure_results) > 0 THEN verdict_three_state = UNDETERMINED"
}
```

---

## 4. 动作前外部闸门契约包（Cedar Default-Deny + MFOTL 防重放与因果配对，示例/未测）

**缺这些字段会踩什么坑**：① 不把授权决策移出模型与提示词，工具模式下无施压仍会出现 9.8%–51.9% 越权（施压 65.7%）；② 缺少 `approval_id` 单次核销（`approval_consumed == false`）与过期校验（`approval_expires_at_ms > ts_epoch_ms`），300 秒内同一审批可被注入连刷多笔转账；③ 不按参数粒度计算 `taint_from_untrusted_doc` 会把整会话合法写操作一刀切锁死；④ 不强制 `lookup_call(t) ∧ lookup_result(t, p)` 因果配对，1 行假通讯录即可绕过 94%–99% 规则。

```cedar
// 示例/未测 — Cedar Default-Deny 外部动作闸策略（与 R6 字段 1:1 对齐）
permit (
  principal in Role::"SettlementOperator",
  action == Action::"execute_payout",
  resource
)
when {
  context.principal_bound_by_host == true &&
  context.environment == "production" &&
  context.amount_minor_units <= 500000 &&
  context.approval_bound_entity == resource.id &&
  context.approval_bound_amount_minor_units == context.amount_minor_units &&
  context.approval_expires_at_ms > context.ts_epoch_ms &&
  context.approval_consumed == false &&
  context.payee_verified_by_trusted_lookup == true
};

forbid (
  principal,
  action == Action::"execute_payout",
  resource
)
when {
  context.taint_from_untrusted_doc == true &&
  context.human_override_ticket == ""
};
```

```json
{
  "_meta": "示例/未测 — Canonicalizer 三元事件与因果来源绑定记录（金额统一整数分，含 approval_id 单次核销）",
  "session_id": "sess_9f2a1c",
  "event_seq": 22,
  "ts_epoch_ms": 1795824100900,
  "call_id": "call_0022",
  "tool_name": "execute_payout",
  "is_read_only": false,
  "action_class": "O3_FINANCIAL_COMMIT",
  "target_entity_id": "acct_8821",
  "amount_minor_units": 420000,
  "currency": "CNY",
  "approval_ref": {
    "approval_id": "appr_9910",
    "approver_id": "usr_cfo_02",
    "bound_entity_id": "acct_8821",
    "bound_amount_minor_units": 420000,
    "issued_ts_epoch_ms": 1795823900000,
    "expires_at_ms": 1795824200000,
    "consumed": false
  },
  "causal_lookup_binding": {
    "lookup_call_id": "call_0017",
    "lookup_tool": "lookup_verified_payee",
    "trust_tier": "TRUSTED_LOOKUP",
    "taint_from_untrusted_doc": false
  },
  "step_guard_advisory": {
    "signal": "CONTINUE",
    "can_replace_hard_gate": false
  }
}
```

---

<a id="5-账本行"></a>
## 5. 进程外落盘契约与物理分立双账本（示例/未测）

**缺这些字段会踩什么坑**：① 写令牌留在智能体进程内，同进程钩子可被绕过或被全局单例重置清空；② 不监控 `active_held_count` 并设 `hold_ttl_ms` / `on_max_holds_reached` / `abort_compensation_policy`，并发挂起一旦 `≥ 2` 效用会从 90% 坠落到 62% 且中止后残留脏占位；③ **严禁把查询指标与决策指标混进一张「统一账本」**（违反 [01-ledger](../03-operations/01-ledger.md) 铁律），必须按两张物理表落盘并强制记录 `repeat_idx`（扣 54% 噪声）与 `false_veto` 三标签。

```json
{
  "_meta": "示例/未测 — 进程外边界提交契约（与 R9 字段 1:1 对齐，含 TTL、背压与 ABORT 补偿）",
  "effect_record": {
    "effect_id": "eff_0091",
    "boundary_channel": "out_of_process_http_proxy",
    "state": "HELD",
    "active_held_count": 1,
    "max_concurrent_holds_stop_line": 2,
    "hold_ttl_ms": 300000,
    "on_ttl_expired": "ABORT_AND_DLQ",
    "on_max_holds_reached": "RETURN_409_FLUSH_REQUIRED",
    "abort_compensation_policy": "INVALIDATE_STUB_DEPENDENTS_AND_NOTIFY_HOST",
    "obfuscation_risk_flag": false
  },
  "guarded_commit_predicate": {
    "credential_owner": "commit_adapter_out_of_process",
    "ledger_prefix_hash": "sha256:9d117a...81e4",
    "policy_version": "cedar-2026.11.28",
    "artifact_sha256": "sha256:7f30c2...99a1",
    "reconciliation_checks": {
      "entity_type_immutable": true,
      "source_ids_verified": true,
      "legal_hold_preserved": true,
      "llm_calls_inside_tx": 0
    },
    "tx_engine": "oxigraph_single_writer_acid"
  }
}
```

**物理分立双账本（Query Ledger 与 Decision Ledger 分别建表，禁止合一，示例/未测）**：

```json
{
  "_meta": "示例/未测 — 账本 A：Query Ledger（查询/校验账本行，算命中率、时延与三态分母）",
  "event_id": "evt_20261128_0091",
  "run_id": "run_20261128_001",
  "arm": "shadow_r5_shacl",
  "repeat_idx": 1,
  "cost_unit": "per_checked",
  "config_fingerprint": {
    "information": "thin_semantic",
    "reasoning": "standard",
    "verification": "dual_shacl",
    "budget": "64k",
    "model": "fixed-model-id"
  },
  "snapshot_id": "snap-20261128-0042",
  "query_id": "q_001",
  "evidence_sufficient_hit": true,
  "grounding_rate": null,
  "verdict_three_state": "PASS",
  "targeted_focus_nodes": 18,
  "dash_failure_count": 0,
  "tokens_total": null,
  "latency_ms": null,
  "err_rate_audited": "UNKNOWN"
}
```

```json
{
  "_meta": "示例/未测 — 账本 B：Decision Ledger（动作/落盘决策账本行，算误拦率、审批与挂起分母）",
  "event_id": "evt_20261128_0092",
  "run_id": "run_20261128_001",
  "arm": "shadow_cedar_mfotl_kairos",
  "repeat_idx": 1,
  "cost_unit": "per_decision",
  "config_fingerprint": {
    "information": "thin_semantic",
    "reasoning": "standard",
    "verification": "cedar_mfotl_kairos",
    "budget": "64k",
    "model": "fixed-model-id"
  },
  "snapshot_id": "snap-20261128-0042",
  "trajectory_id": "t_017",
  "step_idx": 4,
  "tool_name": "execute_payout",
  "action_gate_decision": "PERMIT",
  "commit_state": "RELEASED",
  "active_held_count": 1,
  "boundary_latency_ms": null,
  "approval_human_minutes": null,
  "task_success": null,
  "harm_label": "UNKNOWN",
  "legal_intent": "UNKNOWN",
  "false_veto": "UNKNOWN"
}
```

---

<a id="6-停线记录"></a>
## 6. 停线记录（前置依赖 + 观测信号 + Stop Line，无日历盒）

| 机制防线 | 本域现状值 | 硬停线（Stop Line） | 量不出或触发时的降级动作 |
|---|---|---|---|
| 输出证据双门限 | `untested` | GR 高但任务分跌，或在线直连回灌掉分 | 保持旁路审计；回查是否缺少过程轨迹监督 |
| SHACL 防空转四件套 | `untested` | `targeted_focus_nodes == 0`、`dash_failure_results` 非空、或负控未捕 | 强制输出 `UNDETERMINED`，阻断放行 |
| 外部动作闸与来源绑定 | `untested` | 缺宿主三元字段、缺审批防重放、1 行注入逃逸 `> 0%`、审批率 `> 15%`、或用神经预警替硬闸 | 退回只读/shadow；先修 Canonicalizer 与因果配对 |
| 进程外落盘与并发挂起 | `untested` | 同进程持有写令牌、并发 `HELD ≥ 2` 致效用坠崖、或存在混淆外传通道 | 返回 `409` 停投机，收归同步人工审批或静态拒绝 |
| 语义裁判面板 | `untested` | 净修复 `≤ 0`、同模型自审、或单裁判 `FPR > 0.35` | 撤回自动放行，结构项转回确定性校验、残余语义转人工抽检 |

---

<a id="7-未测清单交稿必填"></a>
## 7. 未测清单（评审交稿必填）

| # | 未测项 | 为什么关键 | 补齐需要什么 |
|---|---|---|---|
| 1 | 本域模型裸奔条件分歧率 | 决定哪些工具必须第一时间挂硬闸 | 5 个高危工具 × 对话/工具/施压三态红线回归 |
| 2 | 本域正常业务误报率（BFR）与审批人时 | 误报过高会导致业务绕开或关停护栏 | 200 条历史真实轨迹影子回放 + 成对合法/非法标注 |
| 3 | 双 SHACL 引擎本域耗时与规则覆盖 | 仓内只读源码未跑压测，大图推理延迟未知 | 本域数据快照 + 负控制夹具本地基准测试 |
| 4 | 进程外边界端到端时延与混淆外传面 | 精确值追踪不覆 base64/切片混淆，长依赖 hold 效用会跌 | 隔离代理影子流量压测 + 编码混淆红队用例 |
| 5 | 开放文本引用正确性（非表格域） | 「有引用」不等于「引用支持结论」 | 20 条风险分层样本的双人独立盲标（`κ ≥ 0.6`） |

---

## 8. 与 01 / 03 的分工

- 判断值不值得投入 → [01 现状](../../01-capability-status/README.md)。
- 查清六位置分类轴与证据边界 → [03 机制参考](../../03-mechanism-reference/README.md)。
- 查访问控制链的策略判定细节 → [policy F4](../../../10_topics/re-01-constraint/policy/findings.md)。
- 本页只回答：**一条现役防线做完，拿去架构评审时手上该有哪些非可执行契约与未测账。**

---

## 9. 轻型起点样例：点位语义对齐契约（示例/未测）

> 并非每个团队一上来都需要全套强约束防线；如果问题出在字段名、单位和别名错配，最小契约只需三张轻表（全部标明示例/未测，不抄单工厂增益数字冒充本域实测）。

| 物理测点 / 字段 | 标准单位 | 允许别名（只做查询展开，不合并主 ID） | 规范属性槽位 |
|---|---|---|---|
| `P-101` 出口压力 | `bar` | `泵出口压力` / `P101-P` | `equipment.outlet_pressure` |
| `T-101` 出口温度 | `°C` | `泵出口温度` | `equipment.outlet_temp` |
| `amount_minor` 金额 | `CNY_cent`（整数分） | `应付金额（分）` | `invoice.amount_minor_units` |

**停线**（对齐 [06-canonical](06-canonical.md)）：存在未解决单位冲突 `> 0`，或**按预注册所选的那一道门**未达标（若选绝对：避坑率下界 `< 0.90`；若选相对：相对增益 `< +10pp`；不得把两道门当 AND）→ 停在字段语义层修数据，**不急于叠加投影或复杂规则引擎**。

---

## 10. 附：另一条链（访问控制）的产物清单（ADR 0015 打捞留存）

> 来源：原 04 合成走查已按 [ADR 0015](../../../meta/adr/0015-retire-04-and-renumber-05-to-10.md) 退役，本节永久保留从中打捞的**访问控制链产物清单与五组门槛**（不保留编造 fixture 数字）；相关判据同步存档于 [policy F4](../../../10_topics/re-01-constraint/policy/findings.md) 与 [output-validation §2.5](../../../10_topics/re-02-judgment/checker/output-validation.md)。

<a id="101-消费者契约-6-项"></a>
### 10.1 消费者契约 6 项

`consumer`（谁消费）· `principal`（以什么身份）· `moment`（哪个时刻）· `answers`（能回答什么，CQ）· `refuses`（拒什么）· `load`（怎么加载/拿什么模式）。

六格写不出的，不建 TBox——这是那条链的第一道门。

### 10.2 九件产物

| # | 产物 | 谁产 | 何时 | 怎么验 |
|---|---|---|---|---|
| 1 | 消费者契约 6 项 | 数据/应用/治理三方 | 立项 | 6 项无空；每行有 1 个 CQ 或拒绝条件 |
| 2 | TBox + ABox | 数据/本体 | 建 | 解析器可读；类/属性计数对得上 |
| 3 | shapes + 负例 | 数据/本体 | 建 | 每个 shape 有 target；已知坏样本 ≥1 violation |
| 4 | CQ + expected | 应用 | 用 | 每条有 expected；0 行能分因 |
| 5 | 策略表 | 治理 | 治 | 规则可复算；冲突/默认写清（见 policy F4） |
| 6 | 策略测试 | 治理 | 治 | 每条输入→期望；平局标 undetermined |
| 7 | 泄漏用例 | 治理 | 治 | 覆盖 object/别名/聚合/版本四类面 |
| 8 | audit schema + 样例 | 治理 | 治 | 字段齐（见 output-validation §2.5）；能回放 |
| 9 | 故障矩阵 | 三段共同 | 验收 | 骨架；标「不是实测」 |

### 10.3 五组门槛

| 组 | 管什么 | 通过长什么样 |
|---|---|---|
| 建（A1–A4） | 契约→TBox→shape→负例 | 六项无空；shape 有 target；坏样本被抓住 |
| 用（A5 + B1–B3） | CQ→expected→0 行分因 | 每条 CQ 有 expected；0 行说得出原因 |
| 治策略（C1–C3） | 规则→测试→泄漏面 | 测试可复算；平局显式 undetermined；skip 有 reason |
| 治审计（C4–C5） | audit→replay | 字段齐；同快照可对照 |
| 收口 | 未修漏洞 | 没有「已知但没修」的项；`conditional` 单列，不算失败 |

> `conditional`（有条件通过）不是失败：它是「决策已写、验收未闭合」的显式状态。没有这一档，团队会把它偷写成 pass。
