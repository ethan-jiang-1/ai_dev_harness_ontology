# 持久化前 · 发现（F）

> `F` 编号是子主题局部编号；跨页引用写 `commit-gate/Fx`。

## 索引
> **2026-11-13 对账**：F1–F4 的来源 Commit Boundary（2610.37407）已移出（[tombstone](../../../meta/records/audits/2026-11-11-source-purge.md#src-2610-37407)），本索引与 README 已同步降为 `推测`（概念参考，不作活证据）。F5–F7 为 trustgraph 开源代码证据（E-20 admitted），保持 `已核（代码）`。

| ID | 判断（一行） | 等级 |
|---|---|---|
| F1 | 推理证据 ≠ 授权证据；`UNVERIFIED` 不能当 positive support | 推测（源已移出；概念参考） |
| F2 | 提交条件应显式化：证据齐/冲突清/版本有效；批准不跨 mutation 继承 | 推测（源已移出；设计参考） |
| F3 | 同源检索不是独立确认；「没冲突」不是 positive support | 推测（源已移出；概念参考） |
| F4 | 只有设计，没有实现；保证是条件性的 | 推测（源已移出；概念参考） |
| F5 | 授权有读路径实现（策略过滤），写路径 commit gate 仍无 | 已核（代码） |
| F6 | 读路径策略执行是 fail-open：SPARQL 异常/缺字段即放行 | 已核（代码） |
| F7 | 读路径过滤只删 subject 侧三元组，object 方向可能泄漏 | 已核（代码） |
| F8 | 读路径有三个执行点（post-filter/rewrite/scan），粒度与默认失败方向不同 | 已核（代码+EXP） |
| F9 | 系统边界确定性分流（83%/72%）+ 投机暂扣可把 AgentDojo ASR 从 47.0% 压到 2.7% 且保持 85.1% 良性效用（≥2 并发暂扣效用从 90%→62%） | 已核（论文+代码，E-39） |
| F10 | 凭证隔离适配器+只追加账本可 100% 校验工件哈希重放与合成 DAG，但公开系统原生凭证证明为 0%，且粗粒度免审旁路规则会使 `W-Tran` 条件分歧达 ~42%–63% | 已核（轨迹重建，probation，E-39） |
| F11 | 存储原子事务（`Oxigraph`）与同进程写收据（`altk-evolve` `PreparedWrites`）不替代外部凭证隔离，仅当边界外置闸前置时才构成完整写防护 | 已核（代码） |

> `F` 只放判断；接口/字段/成本/stop/替代方案的工程口径放在 [mechanism](./mechanism.md) 的「工程发现 1–4」，不新增 `F` 编号。

## 怎么读

- 想看机制：去 [mechanism.md](./mechanism.md)。
- 想看接口/字段/成本/stop/替代方案的工程口径：去 [mechanism](./mechanism.md) 的「工程发现 1–4」。
- 想看缺什么/下一步：去 [frontier.md](./frontier.md)。

## F1 · 推理 ≠ 授权

- **判断**：能支持假设，不等于有权推动持久化变更；`UNVERIFIED` 可进 Planner，但不能当授权证据。
- **条件**：Commit Boundary 概念架构；无实现。
- **边界**：不是实证效果；只是状态语义。
- **来源**：Commit Boundary §3–5；digest §3。

## F2 · 三条件

- **判断**：证据齐、冲突清、版本有效，三条全过才 commit（实现上前两条聚合成 `PASS`，再验 scope/version）；不满足时 defer，不丢弃证据。
- **含义**：把「冲突已解决」「版本仍有效」写进提交条件，不留给模型自觉；`P_auth` 只对声明的命题/角色/观察域/policy version 有效，不跨 mutation 继承。
- **边界**：冲突清 vs 冲突已标注的降级条件未定。
- **来源**：§4–5；digest §3.1/§3.3/§6.5。

## F3 · 同源不确认

- **判断**：hypothesis 诱导的多个结果不能互相印证；同源 query/hypothesis/source 不算 corroboration；「没检测到冲突」也不是 positive support。
- **含义**：这是 agentic ER 的一类失败模式；dependency-aware lineage 仍是上游漏洞。
- **来源**：§5.3；digest §5。

## F4 · 只有设计

- **判断**：Commit Boundary 自述无实现、无实证；保证是条件性的——依赖域策略充分、promotion 可靠、强制执行等 7 条假设。
- **含义**：只能作设计提案引用，不能作效果证据；false-defer 率未知。
- **来源**：摘要/§8；digest §5。

## F5 · 读路径有实现，写路径没有

- **判断**：开源系统里已有「用户上下文 + SHACL-AF 策略」的**读路径**授权过滤（trustgraph `policy/policy_filter.py`）；但它拦的是检索结果，不是落盘变更。Commit Boundary 的**写路径** commit gate 仍无实现。
- **等级**：已核（代码；31 条单测已跑）。
- **条件**：策略存在才强制（无策略 → open mode）；错误路径 fail-open，未测；只删 subject 侧三元组。
- **含义**：F4 的「只有设计」对 commit gate 仍成立，但不能外推成「授权不可执行」——授权执行在开源里先落在读侧。引用时写清「读路径 vs 写路径」。
- **来源**：trustgraph digest §3–§4；`policy/triples/service.py`、`policy/policy_filter.py`。

## F6 · 读路径策略执行是 fail-open

- **判断**：trustgraph 的策略求值器在错误路径上放行：`sh:SPARQLTarget` 抛异常 → 当作不命中；`sh:SPARQLRule` 抛异常 → 无判定；策略缺 `sh:select`/`sh:construct` → 跳过该策略；没有任何策略 → 原样返回。只有「有策略 + 请求未带 user_context」是 fail-closed。
- **等级**：已核（代码；`policy_filter.py: _run_sparql_target/_run_sparql_rule`、`PolicyFilter.apply`）。
- **含义**：授权执行器的错误路径决定它是「安全默认」还是「可用性优先」。读路径实现选了可用性；引用它做安全论证时必须写清，且需要异常注入测试（当前没有）。
- **来源**：[trustgraph digest](../../../00_src/open-source/trustgraph-ai-trustgraph/digest.md) §3/§6；2026-11-09 在 pin `184f622` 上核对 `policy_filter.py`。

## F7 · 读路径过滤只删 subject 侧

- **判断**：命中 `tg-pol:blocks=true` 的节点，只会删掉它作为 **subject** 的三元组；以它为 **object** 的三元组不删（`_triple_blocked` 只检查 `triple.s`）。
- **等级**：已核（代码）。
- **含义**：敏感信息可能以「别人 → 指向 → 敏感节点」的方向返回。授权过滤的方向性与主体/客体语义绑定，不能假设「节点被 block = 完全不可见」。
- **来源**：[trustgraph digest](../../../00_src/open-source/trustgraph-ai-trustgraph/digest.md) §3/§6。


## F8 · 读路径有三个执行点，不是一个机制

- **判断**：read-path 至少有三种执行点：post-filter（trustgraph，node/subject，fail-open）、rewrite（sparql-guard，node+graph，fail-closed）、scan（holosdb，predicate+graph，默认 deny）。三者的粒度、方向和错误路径不同，不能互替。
- **等级**：已核（代码）；sparql-guard **76/76 tests 复跑通过**（EXP-001，2026-11-11）；holosdb **20/20 tests 复跑通过**（EXP-006，2026-11-11；用 aarch64 toolchain + arm64 clang wrapper）。
- **条件**：sparql-guard 1★/3 周/单组织；holosdb 1★/单作者；两者都无 harness 调用点、无泄漏率。
- **含义**：E-23 的「单实现」限定只指 SHACL-AF post-filter；不要把它读成「read-path 只有一个实现」。共同缺口是评测协议，不是再找引擎。
- **来源**：[read-path §3/§7](./read-path.md)；EXP-001。
- **EXP-002（2026-11-11）**：sparql-guard 10 用例实跑 **7 pass + 1 fail-closed + 1 defined anonymous + 1 alias leak + 1 partial，0 false-block**；trustgraph / holosdb 未跑产品，用代码忠实复刻（`exp002-replicas.mjs`）：trustgraph 5 leak + 1 conditional + 1 partial；holosdb 1 alias leak + 4 undecidable。alias leak 是策略建模边界，不是 rewrite bug。

## F9 · 系统边界确定性分流 + 投机暂扣（KAIROS）

- **判断**：把监护器放到闭源 Agent 的系统边界（FS 挂载 + HTTP 代理），先以不调模型的精确来源策略直接放行多数正常请求，只把无法溯源/不可逆效应投入带回执的投机 `Hold`，能在保住良性效用的同时拦截间接注入。
- **数字与条件**：AgentDojo（GPT-4.1）ASR `47.0%→2.7%`（Banking/Workspace `0%`）、`Ub 85.1%`、`U 69.5%`、`NRP 82.8`；禁用暂扣直上严苛即时拦截使 `Ub` 跌至 `42.7%`；AgentDyn 上 ASR `37.8%→1.7%`，跨 `1` 个暂扣效应保 `90%` 效用，跨 `≥2` 个降至 `62%`；AutoDojo 自适应攻击 ASR `52.4%→8.8%`；边界自身延迟 `9.62ms/周期` FS、`1.15ms` 代理。
- **边界**：精确值来源匹配不跟踪经编码/压缩刻意混淆的载荷（威胁模型排除）；外部任务授权文档受注入仍可骗过语言模型 Oracle（AutoDojo `8.8%` 残余）；具体适配器规则按底层 syscall 粒度手写。
- **来源**：[KAIROS digest](../../../00_src/papers/2610.18457-kairos/digest.md) §4–§5（`admitted`，`UzL-ITS/Kairos`）。

## F10 · 凭证隔离账本与免审规则的分歧陷阱（Guarded Commits）

- **判断**：把人类审批升级为工作流内只追加决议记录、回收 Agent 环境变量外写凭证、由独立适配器检验四重绑定（DAG 路径覆盖 + 账本前缀 + 策略版本 + 内容寻址 `artifact_hash`），才构成不欺骗的提交谓词。
- **数字与条件**：`999/999` 合成 DAG 计划校验准确率 `1.000`；`271,035` 条公开轨迹中凡有工件者哈希重放匹配 `1.000`（`252,386/252,386`），但**原生加密凭证 proof 占比 `0%`**；仅缓存+规则免审在 `W-PR` 仅 `0.1%` 总分歧，在公开翻译发布 `W-Tran` 却达 **`10.6%`**（条件分歧 **`~42%–63%`**）。
- **边界**：纯历史轨迹重建 + 合成验证器（`probation`），未测活体工作流真实延迟与人类审核疲劳；适配器验的是「批准路径与工件一致」，不保证审阅人或治理政策自身无错。
- **来源**：[Guarded Commits digest](../../../00_src/papers/2610.00037-guarded-commits/digest.md) §4–§5。

## F11 · 存储事务与同进程写收据不足以单独成闸

- **判断**：`Oxigraph` `Store::start_transaction()/commit()` 保证存储三元组原子落盘，`read_only` 开关物理拒写 HTTP Update；`altk-evolve` `PreparedWrites` 凭 SHA-256 收据加锁内禁调 LLM 防常规误绕过——但源码实核前者无策略/语义裁决、后者防不住同进程恶意越权调用私有 `_authorize`。
- **等级**：已核（代码；测试/延迟未测）。
- **来源**：[oxigraph digest](../../../00_src/open-source/oxigraph-oxigraph/digest.md) §3–§6 · [altk-evolve digest](../../../00_src/open-source/agenttoolkit-altk-evolve/digest.md) §3–§6。
