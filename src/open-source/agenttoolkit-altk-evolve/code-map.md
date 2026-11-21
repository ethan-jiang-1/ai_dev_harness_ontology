---
updated: 2026-11-14
commit: 2c285478aec8941a2d707d60217f47daa6fc53dc
---

# AgentToolkit/altk-evolve · 代码地图

| 模块 | 文件 | 符号 | 职责 |
|---|---|---|---|
| 写前收据锁 | `altk_evolve/backend/writes.py` | `PreparedWrites` / `_digest` / `_authorize` / `_assert_authorized` | 对待写入批次与策略决定做 SHA-256 哈希收据绑定，提交时验一致 |
| 冲突对账与来源 | `altk_evolve/backend/reconciliation.py` | `reconcile_decisions` / `existing_memory_metadata` / `new_memory_metadata` | 校验模型返回 ID 与实体类型不可篡改；缺关联 source 标 `provenance_incomplete=True`；保留 `legal_hold` |
| 后端事务边界 | `altk_evolve/backend/base.py` | `BaseEntityBackend` / `transaction` / `ConcurrentEntityUpdate` / `update_entity_metadata` | 序列化短写事务，将模型/钩子工作严禁放入 `transaction()` 锁内 |
| 策略钩子分派 | `altk_evolve/hooks/manager.py` | `dispatch_memory_pre_write` / `dispatch_memory_pre_metadata_patch` / `MemoryPolicyViolation` | 跨同步 seam 触发 CPEX 插件深拷贝载荷与合规/PII 拦停 |
| 准则与策略模型 | `altk_evolve/schema/` | `guidelines.py` / `policy.py` / `provenance.py` | 定义轨迹演进准则、策略与来源标识字段 |
| 接缝单测 | `tests/unit/test_hooks_seam.py` | `UppercaseWriter` / `NestedWriter` / `CrashingWriter` | 检验插件超时、嵌套调用与合规阻断语义 |
