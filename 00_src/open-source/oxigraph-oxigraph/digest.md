---
status: draft
updated: 2026-11-14
quality: B
based_on: card.md
commit: 78734be853a4bec714ba09bbfad790e64f3a1150
claims:
  - re-03-knowledge/claims
  - re-01-constraint/claims
  - 10_topics/execution-forms#代码级核对2026-11-14
---

# oxigraph/oxigraph：提供了无锁快照读、ACID 图事务与服务级 `read_only` 写封禁，但本身不做 OWL/SHACL 语义裁决

> **自包含**：只读静态源码审计于 pin `78734be853a4`（未跑 `cargo test`）。证据等级为 `已核（代码）`。

## 0. 三句话

1. **它是什么**：开源 Rust RDF 1.1/1.2 + SPARQL 1.1/1.2 图存储引擎（2,043★，Apache-2.0/MIT，自带 Rust/Python/JS/CLI 绑定）。
2. **本体怎么被用**：本身**仅执行 RDF quad 存储与 SPARQL 1.1/1.2 代数求值（adjunct）**；提供确定性快照 `Store::snapshot()`、写事务 `Store::start_transaction()`→`commit()` 和 CLI `read_only` 写端口封锁，但不执行 OWL 公理推理或 SHACL 校验（归位 `re-03-knowledge/querying` 执行底座参照，`seam: none`）。
3. **证据到哪**：已核实 `Store` 事务生命周期、无锁快照隔离和 CLI `read_only` HTTP 拦截实现（`已核`）；大规模图写并发吞吐 `未测`。

## 1. 项目与维护状态

- `oxigraph/oxigraph` 截至 `2026-11-14` 为 `2,043` stars、`192` forks，活跃至 `2026-11-11`，同时在 `crates.io`、`PyPI (pyoxigraph)`、`npm` 发布。
- 在本仓库中作为比 `ad-freiburg/qlever` 更轻量、具备原生 ACID 事务写入（`rocksdb` / `memory`）的 RDF 底座对照组件。

## 2. 本体/数据在哪

- Oxigraph 消费与持久化标准 RDF 四元组（Quads：Subject, Predicate, Object, GraphName）。如果团队同时存入 OWL 本体与业务三元组，Oxigraph **仅把它们按普通 RDF 三元组存储**，不会在读取或写入时自动做 `owl:subClassOf` / `owl:disjointWith` 闭包检查或 SHACL 触发（必须由上层另接 `pySHACL` / `TopQuadrant/shacl` 或使用内建策略引擎的 `fluree/db`）。

## 3. 调用链

1. **无锁一致性快照（消除多步查询期间的脏读漂移）**：调用 `Store::snapshot()` 锁定当前存储版本指针；同一轮 agent 多跳 SPARQL 检索在同一 `Snapshot` 上运行，后发生的 `store.insert` 对该快照不可见（`store.rs:349-361`）。
2. **原子事务边界**：写侧调 `Store::start_transaction()` 获取可写 `Transaction`，循环 `insert`/`remove`/`clear`，只有显式调用 `Transaction::commit()` 才提交到底层 `Storage`（`store.rs:406-410, 1318`）；中途抛错 `drop(tx)` 自动丢弃，不产生半吊子三元组状态。
3. **HTTP 服务层读路径物理隔离**：当 `cli/src/main.rs` 以 `read_only=true` 启动时，不仅底层打开 `Store::open_read_only(path)`（`lines 84, 95, 260, 312`），所有 Update/Post/Delete 路由入口均检查 `if read_only { return Err(the_server_is_read_only()); }`（`lines 922-1192, 2001`）。

## 4. 接缝判定

| 问题 | 回答 | 证据 |
|---|---|---|
| 有外部判据 | 无内建语义/本体判据（不理解 `owl:` / `sh:`） | `store.rs` 仅含四元组读写与 SPARQL 代数 |
| 有阻断能力 | 有存储级原子提交/回滚与 HTTP `read_only` 硬拒写；无细粒度策略或语义违例拒写 | `cli/src/main.rs:922-1192`、`store.rs:1318` |
| 位置明确 | 是，属于执行底座原语（为 `querying` 提供快照一致性、为 `commit-gate` 提供只读端口隔离与 ACID 落盘边界） | — |
| 对应接缝 | `none`（图执行底座 adjunct；必须在其上游叠 `sparql-llm` VoID + `TopQuadrant/pySHACL` 或 `Guarded Commits` 适配器） | — |
| 执行形态 | `engine`（RDF/SPARQL 存储与代数执行器） | — |

## 5. 证据与最小复现

- `cli/src/main.rs:3213-3309` 内置 `post_update_read_only` 与 `post_sparql_update_read_only` 集成测试，验证 `read_only` 模式下 SPARQL Update 与 Graph Store 写均被拒绝；另附 `fuzz/fuzz_targets/` 解析/查询 Fuzz 用例。本次只读源码核验未跑 `cargo test`。

## 6. 不能证明什么

- **有 ACID 事务 ≠ 有写前授权或语义一致**：Oxigraph 的 `Transaction::commit()` 保证存储级「全写入或全回滚」，但只要事务内塞入的是语义矛盾或未获人类审批的 RDF 三元组，它依然会忠诚提交。
- **不替 `sparql-llm` 做前缀/类可达检查**：发给 Oxigraph 的合法 SPARQL 若引用不存在的命名空间或写反方向谓词，只返回空集（与 `02/E-27` 强调的「空集≠过检」一致）。

## 7. 与仓库已有结论对照

| 对照对象 | 差异与补充 |
|---|---|
| `ad-freiburg/qlever` | Qlever 侧重超大规模只读/批加载查询性能；Oxigraph 强调嵌入式单进程多语言绑定、原生 ACID 更新事务与低门槛无锁 `Snapshot`（刚好匹配 `Guarded Commits` 所要求的写路径可原子提交存储后端）。 |
| `fluree/db`（`BUSL-1.1`） | `fluree/db` 将 W3C SHACL 校验与内核级 per-flake Deny-Overrides 策略评估内建于图存储层；Oxigraph 只提供存储事务与整体 `read_only` 物理开关（历史参照 `open-ontologies` 已于 2026-11-28 审计移出 `00_src/`）。 |
| `re-04-state/determinism` / 读稳定性 | Agent 多跳推理时共用一个 `Store::snapshot()`，可把「并发写干扰导致的查询非确定性」降为零。 |

## 8. 接线契约

| 字段 | 契约细节 |
|---|---|
| **输入契约** | 标准 RDF 语法流/Quad 或 SPARQL 1.1/1.2 查询与 Update；给 Agent 只读探索的端点应独立绑定 `read_only` 模式或只持有 `Snapshot`。 |
| **输出契约** | SPARQL ResultSet / Quads / `StorageError`。注意：查询返回 0 行仅代表「当前快照无匹配」，不区分空数据与拼写错谓词（参见 `03/sparql-llm` 与 `E-27`）。 |
| **幂等与版本** | 三元组集合天然对重复插入同一 Quad 幂等；无内置分支版本号，若需回溯历史状态须配合外部审计账本或只追加命名图（Named Graph）版本号。 |
| **失败语义归谁** | 存储锁/IO 错误上抛 `StorageError`，未调 `commit()` 丢弃即回滚；注意 `Store::open_read_only` 文档明确警告：当别处仍有写进程同时打开同一 RocksDB 目录时属未定义行为（`store.rs:204`）。 |
| **无法测的量级** | 本地 `未测` 千万级/亿级三元组更新延迟与 RocksDB 压缩抖动。 |

## 9. 代码地图

见同目录 [`code-map.md`](./code-map.md)。

## 10. 下一步

- 作为 `re-03-knowledge/querying` 的快照一致性对照底座，及 `re-01-constraint/commit-gate` 中「物理只读隔离 vs 事务提交边界」的真实存储参考实现写入对应派别文档。
