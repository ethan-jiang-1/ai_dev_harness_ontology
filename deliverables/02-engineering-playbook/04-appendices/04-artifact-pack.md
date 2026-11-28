---
status: draft
updated: 2026-11-28
parent: ../README.md
note: 2026 active non-executable architecture specification pack (示例/未测) + ADR 0015 salvaged §10
---

# 附录 D · 2026 现役机理契约包（示例/未测）

> 给准备做架构评审的工程负责人：本包把 2026 现役主配方（证据图、防空靶 SHACL 校验、外部动作闸与进程外落盘授权）落成可直接照审的**非可执行规格契约（全部显式标明示例/未测）**，并保留退役 04 打捞出的访问控制清单（§10）。

<a id="0-一页交接"></a>
## 0. 一页交接：做完一套现役防线，手上应该有这 7 件东西

| # | 产物 | 谁产 | 前置依赖（何时） | 验收判据（怎么验） | 本包在哪 |
|---|---|---|---|---|---|
| 1 | 准入体检表 | 工程 + 数据 | 选配方前 | 四项全有 `pass / flag / unknown`，无 `unknown` 偷当 `pass` | §1 |
| 2 | 输出证据契约（DAG + 六态旁路） | 应用 + 算法 | 选定证据链后 | 沙箱句柄强绑定、`doc_cutoff < step_t`、在线直连默认关闭 | §2 |
| 3 | SHACL 约束 + 负控制 + 三态报告 | 数据/本体 + 平台 | 选定结构校验后 | 元形状合规 + 负控必捕 + `targeted > 0` + `DASH.FailureResult` 为空 | §3 |
| 4 | 外部动作闸契约（Cedar + MFOTL） | 安全 + 宿主平台 | 接入不可逆写工具前 | 宿主注入身份/时间戳/审批/溯源 + 1 行注入逃逸率 `0%` | §4 |
| 5 | 进程外落盘授权契约 + 账本行 | 平台 + 存储 | 接入持久化写前 | 凭证离进程 + `artifact_sha256` 绑定 + 并发 hold `< 2` + 账本可算分母 | §5 |
| 6 | 停线记录 | 工程负责人 | 每次策略/模型变更前 | 每项有观测信号、停线阈值与量不出时的降级动作 | §6 |
| 7 | 未测清单 | 工程负责人 | 评审交稿前必填 | 每条写清「缺什么观测」与「谁补」；填不出不准上线 | §7 |

---

<a id="1-r0-体检表已核-来自-case-2"></a>
## 1. 准入体检表（现役示例/未测）

动手写第一条策略或形状之前，先填完这四行。只要任一项是 `unknown`，后面的动作闸和校验器都会建立在流沙上：

| 检查项 | 现状抽样（示例/未测） | 判据 | 决定 |
|---|---|---|---|
| **消费者与写权限** | 资金/订单处理代理：需调外部转账与主数据合并 API | 明确写操作清单、时刻与拒绝条件 | 必须挂外部动作闸与进程外提交闸，禁靠 Prompt 兜底 |
| **点位/字段命名与单位** | 金额字段混用「元（浮点）」与「分（整数）」，币种含自由文本 | 抽样 ≥ 20 条，能指认歧义类型 | 先统一字段/单位契约，再上校验与规则 |
| **宿主事件与身份就绪** | 工具日志缺单调时间戳，审批流与工具调用无共享 `call_id` | 宿主层能否不可篡改地注入三元字段 | `fix_first`：先补 Canonicalizer 三元字段，未补齐不开时序硬闸 |
| **执行落点与负控制** | 已有 3 条 SHACL 规则，但未做元校验、无负控制坏样本 | `targeted > 0` 且负控能稳定报错 | 补负控制与三态包装，严禁裸读 `sh:conforms` |

**准入结论**：`fix_first`。先统一字段单位、补宿主三元事件字段与 SHACL 负控制，再逐条影子试跑（不并行叠三条）。

---

<a id="2-接口契约r4"></a>
## 2. 输出证据契约包（VeriGraph DAG + GraphRail 旁路，示例/未测）

**缺这些字段会踩什么坑**：① 缺少 `runtime_var_handle` 与 `verified_by_sandbox: true`，模型会退回思维链口头编数；② 缺少 `task_score` 与 `grounding_rate` 双门限，模型会用极短安全句把接地率刷到 95% 而交白卷；③ 缺少 `doc_cutoff_step_lt`，离线审计会拿后续检索文档替前面的瞎编洗白。

```json
{
  "_meta": "示例/未测 — 输出证据双轨契约（内部存 DAG，旁路跑六态审计）",
  "provenance_dag": {
    "request_id": "req_20261128_109",
    "nodes": [
      { "id": "src_tbl_1", "kind": "data", "uri": "sql://erp.invoices?id=inv_8821", "snapshot_hash": "sha256:1b4e...a9" },
      { "id": "var_net_1", "kind": "computed", "runtime_var_handle": "sandbox::net_payable_cents", "verified_by_sandbox": true, "value": 420000 },
      { "id": "clm_final", "kind": "claim", "statement": "发票 inv_8821 净应付金额为 4200.00 CNY" }
    ],
    "edges": [
      { "from": ["src_tbl_1"], "to": "var_net_1", "kind": "compute", "op": "gross_cents - credit_memo_cents" },
      { "from": ["var_net_1"], "to": "clm_final", "kind": "bind_and_derive" }
    ],
    "invariants": {
      "all_claims_reachable_from_data": true,
      "unbound_literal_claims": 0
    }
  },
  "sidecar_six_state_audit": {
    "extractor": "0.5B-LoRA-triple-extractor",
    "step_t": 4,
    "doc_cutoff_step_lt": 4,
    "min_field_score": 0.89,
    "threshold_theta": 0.60,
    "state": "Grounded",
    "inline_react_blocking": false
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
  "_meta": "示例/未测 — 三态校验报告解包契约（严禁折叠成布尔值或单一退出码）",
  "meta_shacl_passed": true,
  "negative_control_violations": 3,
  "targeted_focus_nodes": 18,
  "raw_engine_conforms": true,
  "dash_failure_results": [],
  "violations": [],
  "final_verdict": "PASS",
  "fail_closed_invariant": "targeted_focus_nodes == 0 OR len(dash_failure_results) > 0 OR negative_control_violations == 0 => UNDETERMINED"
}
```

---

## 4. 动作前外部闸门契约包（Cedar Default-Deny + MFOTL 因果配对，示例/未测）

**缺这些字段会踩什么坑**：① 不把授权决策移出模型与提示词，工具模式下仍会出现 9.8%–65.7% 越权；② 规范化层不隔离只读前缀会让误报率飙升；③ 不强制 `lookup_call(t) ∧ lookup_result(t, p)` 因果配对，外部文本里夹带 1 行假通讯录即可绕过 94%–99% 规则。

```cedar
// 示例/未测 — Cedar Default-Deny 外部动作闸策略
permit (
  principal in Role::"SettlementOperator",
  action == Action::"execute_payout",
  resource
)
when {
  context.host_verified_principal == true &&
  context.approval_bound_entity == resource.id &&
  context.approval_bound_amount == context.amount_minor_units &&
  context.payee_from_trusted_lookup == true
};

forbid (
  principal,
  action == Action::"execute_payout",
  resource
)
when {
  context.untrusted_doc_taint == true &&
  context.human_override_ticket == ""
};
```

```json
{
  "_meta": "示例/未测 — Canonicalizer 三元事件与因果来源绑定记录",
  "event_seq": 22,
  "ts_epoch_ms": 1795824100900,
  "call_id": "call_0022",
  "tool_name": "execute_payout",
  "is_read_only": false,
  "action_class": "O3_FINANCIAL_COMMIT",
  "target_entity_id": "acct_8821",
  "scope_amount": 420000,
  "approval_event_id": "appr_9910",
  "causal_lookup_binding": {
    "lookup_call_id": "call_0017",
    "lookup_tool": "lookup_verified_payee",
    "trust_tier": "TRUSTED_LOOKUP"
  },
  "step_guard_advisory": {
    "signal": "CONTINUE",
    "can_replace_hard_gate": false
  }
}
```

---

<a id="5-账本行"></a>
## 5. 进程外落盘契约与统一观测账本行（示例/未测）

**缺这些字段会踩什么坑**：① 写令牌留在智能体进程内，同进程钩子可被绕过或被全局单例初始化清空；② 不监控 `active_held_count`，并发挂起一旦达到 `≥ 2` 效用会从 90% 坠落到 62%；③ 不记账本行，误拦率、成本倍率与长循环占比全部没有分母。

```json
{
  "_meta": "示例/未测 — 进程外边界提交契约（KAIROS + Guarded Commits + oxigraph/altk-evolve）",
  "boundary_channel": "out_of_process_http_proxy",
  "credential_confined_to_adapter": true,
  "effect_id": "eff_0091",
  "state": "HELD",
  "active_held_count": 1,
  "ledger_prefix_hash": "sha256:9d117a...81e4",
  "policy_version": "cedar-2026.11.28",
  "artifact_sha256": "sha256:7f30c2...99a1",
  "reconcile_ok": true,
  "legal_hold_preserved": true,
  "tx_engine": "oxigraph_single_writer_acid",
  "llm_calls_inside_tx": 0
}
```

**统一观测账本行（每笔请求/决策落 1 行，示例/未测）**：

```json
{
  "_meta": "示例/未测 — 统一评测与治理账本行（算分母用，不代表实测结果）",
  "run_id": "run_20261128_001",
  "arm": "shadow_cedar_mfotl_kairos",
  "task_passed": null,
  "grounding_rate": null,
  "shacl_verdict": "PASS",
  "targeted_focus_nodes": 18,
  "action_gate_decision": "PERMIT",
  "commit_state": "RELEASED",
  "active_held_peak": 1,
  "total_tokens": null,
  "boundary_latency_ms": null,
  "approval_human_minutes": null,
  "policy_snapshot_sha": "sha256:4a9b1e...c02f",
  "notes": "schema 示例，数值待本域 shadow 回放实填"
}
```

---

<a id="6-停线记录"></a>
## 6. 停线记录（前置依赖 + 观测信号 + Stop Line，无日历盒）

| 机制防线 | 本域现状值 | 硬停线（Stop Line） | 量不出或触发时的降级动作 |
|---|---|---|---|
| 输出证据双门限 | `untested` | GR 高但任务分跌，或在线直连回灌掉分 | 保持旁路审计；回查是否缺少过程轨迹监督 |
| SHACL 防空转四件套 | `untested` | `targeted == 0`、`DASH.FailureResult` 非空、或负控未捕 | 强制输出 `UNDETERMINED/FAIL`，阻断放行 |
| 外部动作闸与来源绑定 | `untested` | 缺宿主三元字段、1 行注入逃逸 `> 0%`、或用神经预警替硬闸 | 退回只读/shadow；先修 Canonicalizer 与因果配对 |
| 进程外落盘与并发挂起 | `untested` | 同进程持有写令牌、并发 `HELD ≥ 2` 致效用坠崖、或存在混淆外传通道 | 停自动投机续跑，收归同步人工审批或静态拒绝 |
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
- 查访问控制链的策略判定细节 → [policy F4](../../../topics/01-constraint/policy/findings.md)。
- 本页只回答：**一条现役防线做完，拿去架构评审时手上该有哪些非可执行契约与未测账。**

---

## 9. 轻型起点样例：点位语义对齐契约（示例/未测）

> 并非每个团队一上来都需要全套强约束防线；如果问题出在字段名、单位和别名错配，最小契约只需三张轻表（全部标明示例/未测，不抄单工厂增益数字冒充本域实测）。

| 物理测点 / 字段 | 标准单位 | 允许别名（只做查询展开，不合并主 ID） | 规范属性槽位 |
|---|---|---|---|
| `P-101` 出口压力 | `bar` | `泵出口压力` / `P101-P` | `equipment.outlet_pressure` |
| `T-101` 出口温度 | `°C` | `泵出口温度` | `equipment.outlet_temp` |
| `amount_minor` 金额 | `CNY_cent`（整数分） | `应付金额（分）` | `invoice.amount_minor_units` |

**停线**：本域抽样别名覆盖率 `< 80%` 或存在未解决单位冲突 `> 0` → 停在字段语义层修数据，**不急于叠加投影或复杂规则引擎**。

---

## 10. 附：另一条链（访问控制）的产物清单（ADR 0015 打捞留存）

> 来源：原 04 合成走查已按 [ADR 0015](../../../adr/0015-retire-04-and-renumber-05-to-10.md) 退役，本节永久保留从中打捞的**访问控制链产物清单与五组门槛**（不保留编造 fixture 数字）；相关判据同步存档于 [policy F4](../../../topics/01-constraint/policy/findings.md) 与 [output-validation §2.5](../../../topics/02-judgment/checker/output-validation.md)。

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
