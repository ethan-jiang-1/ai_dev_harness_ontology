---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-28
repo: fluree/db
url: https://github.com/fluree/db
commit: 9c678942646ef8b1bfdd1d884c5d5c7a6a6c2b86
release: v4.2.9
license: BUSL-1.1
scan_date: 2026-11-28
stars_at_scan: 0
last_push: 2026-11-23
ontology_role: core
seam: read-path
execution_form: engine
evidence_role: mechanism-only
home: 10_topics/re-01-constraint
subtopic: commit-gate
also_supports: [re-01-constraint/policy, re-02-judgment/checker]
updates:
  - 10_topics/re-01-constraint/commit-gate/read-path.md
  - 10_topics/re-01-constraint/claims.md
  - 10_topics/execution-forms.md
  - 10_topics/conclusions.md
admission: admitted
gate_checked: 2026-11-28
impact_evidence: "I2/I3: Fluree enterprise RDF/JSON-LD semantic graph ledger with production enterprise adoption, 14 contributors in past 12 months, v4.2.9 active releases (last_push 2026-11-23); I5: 3,291 files including 126 Rust policy/SHACL files, full policy integration test suite (it_policy_sparql/write_path/verbs/allow/class) and W3C data-shapes SHACL Core+SPARQL testsuite"
liveness: last_push 2026-11-23 (v4.2.9)
provenance_type: company
---

# fluree/db · 来源卡

> 来源卡：只记可定位的事实。调用链、fail-closed 边界与 `trustgraph` 对照定级在同目录 [`digest.md`](./digest.md)。
> **许可证注意**：`BUSL-1.1`（Business Source License 1.1，源码可读、非 OSI 开源许可证），选型须核法务条款。

## 一句话

Rust 实现的 ACID 时态 RDF/JSON-LD 图数据库（`v4.2.9`），将**三元组/flake 级策略访问控制（`f:AccessPolicy`，支持读 `view` 与写 `modify`/`assert`/`retract`）**直接嵌入查询与事务执行内核，并内置通过 W3C data-shapes 套件的 SHACL Core + SPARQL 校验引擎。

## 本体与策略在哪

| 项 | 内容 |
|---|---|
| 核心策略求值器 | `fluree-db-policy/src/evaluate.rs`（`PolicyContext`、`allow_view_flake_async`、`allow_modify_flake_async`、`evaluate_flake_async`） |
| 信任边界与选项收紧 | `fluree-db-api/src/authorization.rs`（`PolicyAuthorization::from_trusted_options`、`constrain_options`、`apply_to_jsonld`、`remove_dataset_overrides`） |
| 查询期策略包装与执行 | `fluree-db-api/src/policy_view.rs`（`PolicyWrappedView`）、`fluree-db-query/src/policy/enforcer.rs`（`QueryPolicyEnforcer`） |
| SHACL 引擎与套件 | `fluree-db-api/src/shacl_tests.rs`、`testsuite-shacl/`（W3C `data-shapes` Core + SPARQL 测试子模块） |
| R2RML 行级过滤 | `fluree-db-api/src/graph_source/row_filter.rs`（类型化 SQL 行过滤与拒绝器） |
| 策略数据形态 | RDF/JSON-LD 原生策略节点（`f:AccessPolicy`、`f:onProperty`/`f:onClass`/`f:onSubject`、`f:allow`、`f:query` 支持 JSON-LD ASK 或 `f:sparql` ASK/SELECT） |

## 调用点

- 信任上下文冻结：`PolicyAuthorization::from_trusted_options`（空选项强制置 `default_allow = Some(false)`）；`apply_to_jsonld` 调用 `remove_dataset_overrides` 剥离查询体 `from`/`fromNamed` 内夹带的 `default-allow: true` 覆盖。
- 查询执行期逐 flake 过滤：`PolicyWrappedView` → `PolicyContext::allow_view_flake_async` → `evaluate_flake_async`（按「类过滤 → required 子集 AND 门 → Deny-Overrides → Allow-Overrides + 禁止靶向 `f:query` 失败后透传 Default」求值）。
- 事务写路径授权：`PolicyContext::allow_modify_flake_async` 对每条 `assert`/`retract` flake 绑定 `$this`/`$identity`/`$value`/`$op` 执行策略校验。

## 证据入口

- 策略集成测试：`fluree-db-api/tests/it_policy_sparql.rs`、`it_policy_write_path.rs`、`it_policy_verbs.rs`、`it_policy_allow.rs`、`it_policy_class.rs`、`it_policy_named_graphs.rs`、`it_policy_cross_ledger.rs`、`it_policy_identity_based.rs`（本地只读源码核对，测试 `未测`）。
- 安全规范文档：`docs/concepts/policy-enforcement.md`、`docs/security/policy-model.md`、`docs/security/policy-in-queries.md`、`docs/security/policy-authorization.md`。
- SHACL 套件：`docs/contributing/shacl-compliance.md`（`testsuite-shacl/`）。

## 局限

- 本地完成 pin commit `9c67894264` 只读源码核对，未编译运行 Rust `cargo test`（延迟与吞吐 `未测`）。
- 许可证为 `BUSL-1.1`（source-available，非 Apache/MIT）。
- 源码仍存在三类部署边界（见 `digest.md` §4）：`is_schema_flake` 读路径默认放行、裸 SDK 未配置鉴权时允许无策略直通、`f:onClass` 仍依赖主语 `rdf:type`（需靠 `default_allow=false` 兜底未类型化别名）。
