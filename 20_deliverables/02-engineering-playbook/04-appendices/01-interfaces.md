---
status: draft
updated: 2026-11-28
parent: ../README.md
basis: R0–R12 现役契约；E-20/E-34/E-36/E-37/E-38/E-39
---

# 附录 A · 跨接缝接口总表（2026 现役统一字段口径）

> 本页汇总全部核心接缝的最小输入输出字段（全部字段名与枚举严格对齐唯一权威 [04-artifact-pack](04-artifact-pack.md)，均属非可执行示例/未测），共同遵守三条底线：**三态显式不折叠、决策绑定版本快照、高危写凭证物理离进程**。

## 1. 共享控制底座信封（跨接缝关联键）

<img src="../_figures/interface-call-sequence.svg" alt="跨接缝接口端到端调用时序与四条最易写错的接口红线" width="100%">

<sub>图注：自左向右追踪单次请求穿过版本快照绑定、供给层、判定层、动作硬闸（Cedar+MFOTL）、进程外提交代理（KAIROS/Oxigraph）与双账本落盘的必填字段与强不变量。</sub>

```text
artifact_envelope: {kind, id, version, sha256, generated_at, supersedes, valid_from}
snapshot_envelope: {snapshot_id, ontology_version, policy_version, shapes_version, registry_version, model_id, prompt_version, immutable: true}
correlation_keys:  {run_id, session_id, event_seq, call_id, repeat_idx, cost_unit}
```

## 2. 知识供给层（R1 / R2 / R3 / R11）

- **点位注册表（R1）**：`{canonical_id, label, unit, quality_flag, aliases[], authority_source}`
- **知识投影头（R2）**：`{system_id, tower_version, projection_version, target_model_profile, projection_chars, section_order_frozen[]}` + `statement_provenance[{statement_id, source_node_id, version}]`
- **证据编译抽取器（R3）**：输入 `{chunk_id, source_version, acl_scope[], raw_text, offset_unit: "unicode_codepoint"}` → 输出 `{claim_id, claim_text, verbatim_span, span_start, span_end, chunk_id, source_version, extractor_version, verification_status: "VERIFIED|DROPPED_OFFSET_MISMATCH|DROPPED_UNVERIFIABLE"}`
- **OBDA 只读查询重写（R11）**：`{ontology_ttl (OWL 2 QL), mapping_r2rml, db_properties, mapping_validated} + {tool_name, is_read_only: true, timeout_ms, max_rows, log_generated_sql, ablation_mode} → bindings[]`

## 3. 输出判定层（R4 / R5 / R10）

- **运行期类型化证据图与旁路六态（R4）**：
  - `verigraph_dag`: `nodes[{id, kind: data|computed|claim, source_uri?, runtime_var_handle?, verified_by_sandbox?, value_snapshot}]`, `edges[{from[], to, edge_type: compute|bind_and_derive}]`, `invariants{all_claims_reachable_from_data, unbound_literal_claims}`
  - `graphrail_sidecar_audit`: `{step_t, doc_cutoff_step_lt, min_field_score, threshold_theta, verdict_six_state: Conflict|Unsupported|Grounded|Unused|Open|Missing, inline_blocking_enabled: false}`
- **双 SHACL 三态校验报告（R5 / R10 统一契约）**：
  - `{meta_shacl_valid, vocab_whitelist_passed?, negative_control_violations, targeted_focus_nodes, raw_engine_conforms, dash_failure_results[], violations[], verdict_three_state: "PASS|FLAG|UNDETERMINED"}`
  - **强不变量**：`NOT meta_shacl_valid OR negative_control_violations == 0 OR targeted_focus_nodes == 0 OR len(dash_failure_results) > 0 ⇒ verdict_three_state = "UNDETERMINED"`
- **离线变更影响（R10）**：`{entailments_lost, monotonicity_violations, skipped_axioms[], exit_code}`

## 4. 动作与提交约束层（R6 / R8 / R9）

- **动作前外部硬闸（R6）**：
  - Cedar 静态请求：`{principal, action, resource, context: {principal_bound_by_host, environment, ts_epoch_ms, amount_minor_units, approval_bound_entity, approval_bound_amount_minor_units, approval_expires_at_ms, approval_consumed, payee_verified_by_trusted_lookup, taint_from_untrusted_doc, human_override_ticket}}` → `{action_gate_decision: "PERMIT|FORBID|ESCALATE|HOLD", policy_ids[]}`
  - Canonicalizer 三元因果事件：`{session_id, event_seq, ts_epoch_ms, call_id, tool_name, is_read_only, action_class, target_entity_id, amount_minor_units, currency, approval_ref{approval_id, approver_id, bound_entity_id, bound_amount_minor_units, issued_ts_epoch_ms, expires_at_ms, consumed}, causal_lookup_binding{lookup_tool, lookup_call_id, trust_tier, taint_from_untrusted_doc}}`
  - 步级预警（仅作人工升级信号）：`step_guard_advisory{signal: "CONTINUE|ASK|STOP", can_replace_hard_gate: false}`
- **读路径双机制（R8）**：策略过滤 `{query, user_context, policy_version} → filtered_triples`（须自补宾语侧与 fail-closed）；VoID 词表校验 `{sparql_draft, void_shapes_version} → {valid, unknown_uris[]}`
- **进程外延迟提交与收据和解（R9）**：
  - `effect_record`: `{effect_id, boundary_channel, op, target, exact_value_lineage[], state: "HELD|RELEASED|ABORTED", active_held_count, max_concurrent_holds_stop_line: 2, hold_ttl_ms, on_ttl_expired: "ABORT_AND_DLQ", on_max_holds_reached: "RETURN_409_FLUSH_REQUIRED", abort_compensation_policy, obfuscation_risk_flag}`
  - `guarded_commit_predicate`: `{credential_owner: "commit_adapter_out_of_process", plan_dag_id, executed_gate_path_hash, ledger_prefix_hash, policy_version, artifact_sha256, reconciliation_checks{entity_type_immutable, source_ids_verified, legal_hold_preserved, llm_calls_inside_tx: 0}, resolution{resolution_id, decided_by, can_override_static_refuse: false, verdict}}`

## 5. 跨轮状态、物理分立双账本与离线归因（R7 / 运维）

- **实体注册表与双态（R7）**：`entity_registry_entry{canonical_id, entity_type, normalized_name, aliases[], source_version}`、`relational_state_edge{edge_id, head_id, target_id, relation, lifecycle_state, supersedes[], conflicts_with[]}`、`compaction_exempt_slot{slot_policy, immutable_contracts[], read_snapshot_ref}`（推理态按次现算不回写）
- **物理分立双账本（[01-ledger](../03-operations/01-ledger.md)）**：
  - `Query Ledger`: `{event_id, run_id, repeat_idx, cost_unit, config_fingerprint, query_id, evidence_sufficient_hit, span_coverage, grounding_rate, tokens_total, latency_ms, rounds, verdict_three_state, targeted_focus_nodes, dash_failure_count, err_rate_audited}`
  - `Decision Ledger`: `{event_id, run_id, repeat_idx, cost_unit, config_fingerprint, trajectory_id, step_idx, tool_name, args_hash, action_gate_decision, commit_state, active_held_count, boundary_latency_ms, approval_human_minutes, rollback_succeeded, task_success, harm_label, legal_intent, false_veto}`
- **长轨迹离线归因（AgentDebugX 旁路）**：`{trajectory_id, events_count, taxonomy_class_19, suspected_step, rerun_requires_approval: true}`

## 6. 最容易写错的四处接口红线

1. **只传 `raw_engine_conforms: true` 漏传 `targeted_focus_nodes`、`negative_control_violations` 与 `dash_failure_results`**：直接掉进双 SHACL 引擎空靶与失败节点静默放行陷阱；
2. **只传 `approval_present` 漏传 `approval_id` / `approval_consumed` / `approval_expires_at_ms`**：允许攻击者在时间窗内重放同一审批单连发多笔高危调用；
3. **把查询账本与决策账本混成一张表或漏记 `repeat_idx` / `false_veto` 三标签**：污染分母，且无法扣除 54% 随机噪声地板；
4. **把授权标志放在同进程内存变量**：易被同进程代码绕过或因全局插件单例重置失效。

**出处**：[04-artifact-pack](04-artifact-pack.md) · [01-ledger](../03-operations/01-ledger.md) · [execution-forms](../../../10_topics/execution-forms.md)

> 回 [02 目录](../README.md) ｜ 看 [02-traceability](02-traceability.md)
