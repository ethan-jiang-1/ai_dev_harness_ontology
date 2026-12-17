---
status: draft
updated: 2026-11-28
quality: A
enabler: "将策略节点原生存储为账本 RDF 数据并在 Rust 查询执行内核按单条 flake 绑定 ($this, $value, $op, $identity) 求值，使读写权限与图数据共享同一时态事务与 Deny-Overrides 状态机"
based_on: card.md
claims: [01-L29]
---

# fluree/db：第二条读路径授权真实实现——内核级逐 Flake 默认拒绝与 `trustgraph` 的本质分野

> **自包含**：基于 pin commit `9c678942646ef8b1bfdd1d884c5d5c7a6a6c2b86`（`v4.2.9`，`2026-11-23`）只读源码核对，不假设读者读过 `card.md` 或原仓库。所有代码位置均已核对至 `文件:行号`（`已核（代码）`），但未在本地编译运行 `cargo test`（延迟/吞吐 `未测`）。

## 0. 三句话

1. **它解决什么问题**：把 RDF/SPARQL 知识图的访问控制从应用层事后裁剪（易漏宾语、易异常放行、易被请求体覆写）下沉到数据库内核，对每一条候选三元组（flake）在查询与事务写入期同步执行策略判定。
2. **它怎么做**：通过 `PolicyAuthorization` 冻结宿主策略并剥离请求体夹带的 `default-allow: true` 覆盖，再由 `PolicyWrappedView` + `PolicyContext::evaluate_flake_async` 在查询计划产出候选 flake 时，按「类适用性过滤 → `required` AND 门 → **Deny-Overrides** → 绑定 `$this/$identity/$value/$op` 的 `f:query` 求值 → 无匹配走 `default_allow`」逐条过滤。
3. **代码核对发现了什么**：它是全仓首个补齐 `E-23` 空白的**合格第二独立读路径权限实现**，系统性修掉了 `trustgraph` 的四类结构漏洞（支持宾语 `$value`、异常用 `?` 向上传播而非吞错放行、可信边界默认拒绝、策略随账本版本化），但也暴露出三类必须显式防控的自身边界（`is_schema_flake` 读路径默认放行、未类型化别名不命中 `f:onClass` 须靠 `default_allow=false` 兜底、裸 SDK 未配鉴权直通及 `BUSL-1.1` 许可证限制）。

## 1. 执行 vs 装饰定级

- **定级：`engine`（真内核级策略求值 + W3C SHACL 执行，非 Prompt 装饰）**，`已核（代码）`。
- 与 `trustgraph`（`E-23`）逐项对照：

| 维度 | `trustgraph`（`policy_filter.py`，`184f622`） | `fluree/db`（`evaluate.rs` + `authorization.rs`，`9c67894`） |
|---|---|---|
| **执行层位** | 应用层结果集 post-filter | 数据库内核级逐 flake 过滤（先于 join/aggregate） |
| **过滤粒度与宾语侧** | 仅检查 `triple.s`（**宾语侧不删**） | 传完整 `FlakeEvalParams{subject, property, object, op}`，`$value` 可约束宾语值（`evaluate.rs:26-35, 629-635`） |
| **策略错误/解析异常** | `except → pass`（**fail-open 静默放行**） | `executor.evaluate_policy_query(...).await?` 向上传播错误；非法/歧义 `f:query`（同时含 `ask`+`where` 或 CONSTRUCT/DESCRIBE）构建期拒绝回落 deny（**fail-closed**） |
| **默认与空策略行为** | 无策略默认 open mode | `PolicyAuthorization::from_trusted_options` 对空输入强制 `default_allow = Some(false)`（`authorization.rs:48-65`）；但裸 SDK 关闭鉴权时仍可无限制访问 |
| **组合语义与防覆写** | 单条命中即删，无合并算法；60s 缓存不含版本 | 显式 **Deny-Overrides** + `required` AND 门 + 靶向 `f:query` 失败阻断透传 Default（`evaluate.rs:586-660`）；`remove_dataset_overrides` 剥离查询内 `from`/`fromNamed` 夹带的 `default-allow: true`（`authorization.rs:137-155`） |
| **写路径授权** | 无（只读 post-filter） | 同内核 `allow_modify_flake_async` 支持 `modify`/`assert`/`retract`（`evaluate.rs:337-348`） |
| **许可证** | Apache-2.0 | **`BUSL-1.1`**（源码可读、商业源许可，非 OSI 开源） |

## 2. 源码核验到的 4 个工程暗坑（必须写进选型边界）

1. **Schema 元数据读绕过（`evaluate.rs:6, 270, 328, 382`）**：`allow_view_flake*` 开头硬编码 `if is_schema_flake(property, object) { return Ok(true); }`，意味着本体/模式本身三元组在读路径默认对所有身份可见（写路径 `allow_modify_flake_async` 无此绕过）。若企业将敏感字段名/业务类定义本身视作机密，该设计构成元数据暴露面。
2. **未类型化别名（Alias Leak）仍是跨引擎共性前提（`evaluate.rs:576-582`）**：`for_classes` 检查依赖 `subject_class_set.contains(c)`（即主语的 `rdf:type`）。如果实体别名未补全 `rdf:type`，`f:onClass` 策略同样无法匹配该别名——区别在于 `fluree/db` 若正确锁死 `default_allow = false` 会将未匹配三元组**默认拒绝**（防泄漏、但可能误拒），而若被配置为 `default_allow = true` 则会复现与 `trustgraph` 相同的别名泄漏。
3. **裸 `f:modify` 对新建主语的类目标盲区（`docs/security/policy-model.md:61-64`）**：文档明示传统 `f:modify` 仅按事务前（pre-transaction）已有类匹配 `f:onClass`，导致新建主语绕过类目标 `f:modify`；新建控制必须使用细粒度动词或默认拒绝配置。
4. **信任入口误用风险（`authorization.rs:45-47`）**：注释明确警示 `PolicyAuthorization::from_trusted_options` 才是空输入默认拒绝的信任封装，绕开它直调裸 SDK 且未启鉴权会落入无限制直通模式；且 `is_root()`（`evaluate.rs:558`）会直接短路全部策略校验。

## 3. 工程上怎么用

- **何时用**：需要把多租户或敏感属性级访问控制下沉到 RDF/SPARQL 数据层、避免应用层 post-filter 漏宾语/异常放行，并希望读写共享一套 Deny-Overrides 策略模型（同时能接受 `BUSL-1.1` 许可与独立图库运维成本）。
- **何时别用**：无法接受 `BUSL-1.1` 商业源许可、只需在现有关系库上做只读虚拟视图（走 `ontop` OBDA）、或把 Schema 元数据本身也列为严格访问控制对象时。
- **最小安全接线清单**：① 服务端强制经过 `PolicyAuthorization::from_trusted_options` 入口并禁用未鉴权裸直通；② 严禁将 `default_allow` 设为 `true` 来“省事”，用默认拒绝兜住未类型化别名；③ 对高危写入启用细粒度动词而非裸 `f:modify`；④ 独立测试 `from`/`fromNamed` 夹带提权与异常 `f:query` 拒绝行为。

## 4. 与仓库判断的关系

- 记入 `10_topics/re-01-constraint/claims.md`（`01-L29`）并**实质升级 `E-20` 与 `E-23`**：
  - 闭合了 [03-gaps.md](../../../20_deliverables/03-mechanism-reference/04-evidence/03-gaps.md) 长期悬置的「读路径权限过滤仅有 `trustgraph` 单实现」缺口；
  - 同时证实在 `E-23` 中发现的「未类型化别名漏配 `f:onClass`」是语义图访问控制的跨引擎结构性问题，内核级 fail-closed（`default_allow=false`）可将“静默泄漏”转化为“安全拒绝”，但前置身份/类型对齐（`E-05`）仍不可省。

## 5. 原文与代码锚点

- 仓库：https://github.com/fluree/db（pin commit `9c678942646ef8b1bfdd1d884c5d5c7a6a6c2b86`，`v4.2.9`，`2026-11-23`）
- 关键路径：`fluree-db-api/src/authorization.rs`、`fluree-db-api/src/policy_view.rs`、`fluree-db-policy/src/evaluate.rs`、`docs/security/policy-model.md`、`docs/security/policy-in-queries.md`、`docs/security/policy-authorization.md`。
