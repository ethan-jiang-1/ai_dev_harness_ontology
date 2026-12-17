---
updated: 2026-11-14
commit: 78734be853a4bec714ba09bbfad790e64f3a1150
---

# oxigraph/oxigraph · 代码地图

| 模块 | 文件 | 符号 | 职责 |
|---|---|---|---|
| 核心图库接口 | `lib/oxigraph/src/store.rs` | `Store` / `Store::snapshot` / `Store::start_transaction` / `Transaction::commit` / `Store::open_read_only` | 无锁快照读与原子 ACID 事务写接口，供上层 SPARQL/SHACL 工具调用 |
| 存储事务后端 | `lib/oxigraph/src/storage/mod.rs` · `rocksdb.rs` · `memory.rs` | `StorageTransaction::commit` | RocksDB 持久化或内存双后端的原子提交实现 |
| HTTP 服务器控制 | `cli/src/main.rs` | `read_only` 检查与 `the_server_is_read_only` | 在 HTTP 协议层截断所有 Graph Store/SPARQL Update 写请求 |
| JS/WASM 绑定 | `js/src/store.rs` | `query` / `update` | 向外暴露 SPARQL 查询与更新入口 |
| 模糊与回归测试 | `cli/src/main.rs`（tests 模块） · `fuzz/fuzz_targets/` | `post_update_read_only` / `post_sparql_update_read_only` | 验证 HTTP `read_only` 对更新端点的阻断 |
