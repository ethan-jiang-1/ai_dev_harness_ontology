---
status: draft
updated: 2026-11-28
---

# fluree/db · 代码索引（pin `9c67894264`）

> 只做文件/符号/调用链定位，不贴大段源码；定级与判断见同目录 [`digest.md`](./digest.md)。

## 关键文件与符号

| 文件 | 符号 | 作用 |
|---|---|---|
| `fluree-db-api/src/authorization.rs` | `PolicyAuthorization::from_trusted_options` (L48–65) | 将空策略输入强制设为 `default_allow = Some(false)`（默认拒绝），区别于裸 SDK 无策略直通 |
| `fluree-db-api/src/authorization.rs` | `PolicyAuthorization::constrain_options` (L74–80) | 锁死宿主策略选择，仅允许请求侧进一步收窄 `default_allow: false` |
| `fluree-db-api/src/authorization.rs` | `PolicyAuthorization::apply_to_jsonld` / `remove_dataset_overrides` (L88–155) | 剥离请求体 `from`/`fromNamed`/`ledger`/`to` 中私带的子图 `policy`/`default-allow: true` 覆盖，防止提权 |
| `fluree-db-api/src/policy_view.rs` | `PolicyWrappedView` (L54–120) | 零拷贝包装 `LedgerState` / `HistoricalLedgerView`，为所有查询强制挂载 `PolicyContext` 与 `QueryPolicyEnforcer` |
| `fluree-db-policy/src/evaluate.rs` | `FlakeEvalParams` (L26–36) | 封装单条 flake 的 `subject`、`property`、`object: &FlakeValue`、`op: bool`（assert/retract）与 `subject_classes` |
| `fluree-db-policy/src/evaluate.rs` | `PolicyContext::allow_view_flake_async` (L319–333) | 读路径异步判定入口；**L328 `if is_schema_flake(property, object) { return Ok(true); }` 绕过读策略** |
| `fluree-db-policy/src/evaluate.rs` | `PolicyContext::allow_modify_flake_async` (L337–348) | 写路径异步判定入口；**无 schema flake 绕过**，所有写入均过策略 |
| `fluree-db-policy/src/evaluate.rs` | `PolicyContext::evaluate_flake_async` (L550–665) | 核心求值状态机：root 跳过(L558) → `for_classes` 过滤(L576) → `required` AND 门(L586/618) → 空规则返回 `default_allow()`(L599) → Deny-Overrides(L608) → 绑定 `$this/$value/$op/$identity` 执行 `f:query`(L629–636，`?` 传播错误) → 靶向查询失败阻断透传 Default(L652) |

## 调用链（读路径授权）

```
HTTP/App Request
  → PolicyAuthorization::from_trusted_options / apply_to_jsonld (strip dataset overrides, enforce default_allow=false)
  → PolicyWrappedView::from_ledger_state (bind PolicyContext + QueryPolicyEnforcer)
  → SPARQL / JSON-LD / Cypher Query Plan emits candidate flake (s, p, o)
  → PolicyContext::allow_view_flake_async (schema flake read bypass check)
  → PolicyContext::evaluate_flake_async (Class filter → Required AND → Deny-Overrides → f:query with $this/$value/$op/$identity → Allow-Overrides / default_allow)
  → Only approved flakes enter joins / filters / aggregates
```
