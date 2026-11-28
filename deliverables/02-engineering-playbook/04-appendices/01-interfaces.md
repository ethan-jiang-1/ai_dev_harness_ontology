---
status: draft
updated: 2026-11-28
parent: ../README.md
basis: R0–R12 现役契约；E-20/E-34/E-36/E-37/E-38/E-39
---

# 附录 A · 跨接缝接口总表（2026 现役口径）

> 本页汇总全部核心接缝的最小输入输出字段（均属工程契约示例/未测，完整 JSON/Cedar/SHACL 模板见 [04-artifact-pack](04-artifact-pack.md)），共同遵守三条底线：**三态显式不折叠、决策绑定版本快照、每条结论可溯源**。

## 1. 通用版本与快照信封

```text
artifact: {kind, id, version, sha256, generated_at, supersedes, valid_from}
decision: {decision_id, snapshot_id, ontology_version, policy_version,
           shapes_version, model_id, prompt_version}
```

## 2. 知识供给层（R1 / R2 / R3 / R11）

- **点位注册表（R1）**：`{canonical_id, label, unit, quality_flag, aliases[], authority_source}`
- **知识投影头（R2）**：`{system_id, tower_version, projection_version, target_model_profile, projection_chars, section_order_frozen[]}` + `statement_id → source_node_id` 映射表
- **证据编译抽取器（R3）**：`{claim_id, claim_text, verbatim_span, span_start, span_end, chunk_id, source_version, verification_status: VERIFIED|DROPPED_OFFSET_MISMATCH}`（切片失配直接丢弃，回退原生分片）
- **OBDA 查询重写（R11）**：`ontology.ttl (OWL 2 QL) + mapping.ttl (R2RML) + query.rq + db.properties → bindings[]`

## 3. 输出判定层（R4 / R5 / R10）

- **运行期类型化证据图（R4，取代已撤回自评格式）**：`{node_id, op: bind|compute|infer, inputs[], source_ref, value}` + 旁路六态审计 `{claim_id, state, confidence, action: alert_only}`（禁直连在线重生成）
- **双 SHACL 三态校验报告（R5 / R10）**：`{conforms: true|false|null, targeted_nodes, violations[], failure_results[], checked, passed, undetermined}`（**`targeted_nodes == 0` 或 `failure_results` 非空一律不得判 pass**）
- **离线变更影响（R10）**：`{entailments_lost, monotonicity_violations, skipped[], exit_code}`

## 4. 动作与提交约束层（R6 / R8 / R9）

- **动作前外部硬闸（R6，取代已撤回 POLAR 接口）**：
  - Cedar 静态请求：`{principal, action, resource, context: {env, timestamp_utc, amount}}` → `{decision: Permit|Forbid, policy_ids[]}`
  - MFOTL 因果事件流：`lookup_call(t, tool, args_hash)` + `lookup_result(t, payload_digest)` + `approval_granted(t, approver_hash, expires_at)`
  - 步级预警（仅作人工升级信号）：`{step_idx, risk_score, action: warn_or_escalate}`
- **读路径双机制（R8）**：策略过滤 `{query, user_context, policy_version} → filtered_triples`（须自补宾语侧与 fail-closed）；VoID 词表校验 `{sparql_draft, void_shapes_version} → {valid, unknown_uris[]}`
- **进程外延迟提交与收据和解（R9）**：`{write_id, snapshot_id, prepared_sha256, entity_type, source_id, concurrent_holds, legal_hold, decision: commit|hold|reject}`（**`concurrent_holds ≥ 2` 触发止损降级**）

## 5. 跨轮状态与离线归因（R7 / 运维）

- **实体注册表与双态（R7）**：`registry {canonical_id, entity_type, normalized_name, aliases[], source_version}`、`relational_state {fact_id, validity, scope, supersedes[], conflicts[]}`、`reasoning_state {request_id, used_facts[]}`（按请求生成不回写）+ `compaction_exempt_slot`（锁在摘要区外）
- **长轨迹离线归因（AgentDebugX 旁路）**：`{trajectory_id, events_count, taxonomy_class_19, suspected_step, rerun_requires_approval: true}`

## 6. 最容易写错的四处接口红线

1. **只传 `conforms: true` 漏传 `targeted_nodes` 与 `failure_results`**：直接掉进双 SHACL 引擎空靶与 `DASH.FailureResult` 静默放行陷阱；
2. **用命令行退出码代替 JSON 三态**：未判定态会被外壳吞并；
3. **只记「已审批」不记审批耗时与到期时间**：算不出审批成本，也防不住旧批准跨事务复用；
4. **把授权标志放在同进程内存变量**：易被同进程代码绕过或因单例重置失效。

**出处**：[04-artifact-pack](04-artifact-pack.md) · [execution-forms](../../../topics/execution-forms.md) · [结论总表](../../../topics/conclusions.md)

> 回 [02 目录](../README.md) ｜ 看 [02-traceability](02-traceability.md)
