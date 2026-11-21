---
status: draft
source_type: open-source
reading: 已读代码
provenance: 一手代码
updated: 2026-11-14
admission: admitted
gate_checked: 2026-11-14
impact_evidence: "I2/I3: Rust 生态主流 SPARQL 1.1/1.2 图数据库与 pyoxigraph/npm 多语言上游底座（open-ontologies 等直接依赖）; I5: 340+ Rust 源文件、完整 fuzz 与 HTTP/read_only 集成测试"
liveness: "last_push 2026-11-11 (HEAD 78734be853a4)"
provenance_type: community
repo: oxigraph/oxigraph
url: https://github.com/oxigraph/oxigraph
commit: 78734be853a4bec714ba09bbfad790e64f3a1150
release: Workspace Cargo.toml (oxigraph / pyoxigraph / oxigraph npm)
license: Apache-2.0 OR MIT
scan_date: 2026-11-14
stars_at_scan: 2043
last_push: 2026-11-11
ontology_role: adjunct
seam: none
execution_form: engine
evidence_role: boundary-ruler
home: topics/03-knowledge
subtopic: querying
also_supports:
  - topics/01-constraint/commit-gate
updates:
  - topics/03-knowledge/querying/README.md
  - topics/01-constraint/commit-gate/README.md
  - topics/execution-forms.md
---

# oxigraph/oxigraph · 来源卡

> **这是来源卡，不是消化正文。** 只记能定位到文件/链接的事实；与 `Qlever` / `open-ontologies` 的存储与事务界线对照见 [`digest.md`](./digest.md)，文件索引见 [`code-map.md`](./code-map.md)。

## 一句话

Rust 编写的 W3C SPARQL 1.1/1.2 与 RDF 1.1/1.2 图存储引擎（被 `fabio-rovai/open-ontologies` 作为底层存储使用，并发布 Rust/Python/JS/CLI 分发），提供无锁一致性快照与 ACID 写事务及服务级 `read_only` 写隔离，但不内建 OWL 推理或 SHACL 约束校验。

## 本体在哪

| 项 | 内容 |
|---|---|
| 文件 / 目录 | `lib/oxigraph/src/store.rs`、`lib/oxigraph/src/storage/`、`cli/src/main.rs` |
| 格式 | RDF 1.1/1.2 Quads（N-Quads/Turtle/RDF-XML/JSON-LD 等）与 SPARQL 1.1/1.2 Query/Update（无内置 OWL/SHACL 本体执行器） |
| 谁生成、谁加载 | 调用方通过 `Store::load_from_reader` / `Transaction::insert` / SPARQL Update 写入，查询经 `Snapshot` 读取 |
| 是否版本化 / 可回滚 | 单次 `Transaction` 支持未 `commit()` 前丢弃自动回滚；不内建跨提交多版本时间旅行分支 |

## 调用点

- 一致性快照读：`lib/oxigraph/src/store.rs:Store::snapshot`（无锁读取创建时刻的确定性状态，`store.rs:333-365`）
- 事务原子写：`lib/oxigraph/src/store.rs:Store::start_transaction` → `Transaction::insert/remove/clear` → `Transaction::commit`（`store.rs:406-410, 531-560, 1318`）
- 服务端只读隔离：`cli/src/main.rs` 中 `read_only: bool` 开关打开时，经 `Store::open_read_only` 打开并阻断所有 POST Update / Graph Store 写接口（返回 `the_server_is_read_only()`，`cli/src/main.rs:922-1192, 2001`）
- JS / Python 等跨语言绑定：`js/src/store.rs:query` / `update` 等

## 证据入口

- tests：`cli/src/main.rs` 内 `post_update_read_only` / `post_sparql_update_read_only`（`lines 3213-3309`）；`fuzz/fuzz_targets/`（SPARQL 查询/RDF 解析模糊测试，未本地跑 `cargo test`）
