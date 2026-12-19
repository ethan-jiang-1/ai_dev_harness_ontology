---
status: draft
updated: 2026-11-29
---

# 01 约束派 · 局部结论

> 本页是本派的局部判断账本。跨派/对外引用的结论升到 [conclusions](../conclusions.md) 的 E-xx；`01-Lx` 只在本派内使用。

| ID | 判断 | 等级 | 证据 | 备注 |
|---|---|---|---|---|
| 01-L1 | 安全应作为**结构问题**来问：问「是否存在可接受的逆操作序列」，而不是让模型给安全标签 | withdrawn | POLAR 作者立场；实测边界见 01-L6 | 2026-11-11 源移出；待重写。本派的方向性主张，不是实测结论；POLAR 只到「有逆序列」，结构贡献未隔离，不保证逆执行成功，也不判意图/授权 |
| 01-L2 | 约束类机制的增益随模型基线能力升高而缩小 | withdrawn | E-13 / POLAR | 2026-11-11 源移出；待重写。六点描述性拟合，给不出零交叉阈值；证据仅 POLAR 三域六模型，不能当所有约束机制的能力曲线 |
| 01-L3 | 推理期约束的形式决定天花板/护栏：限制知识源（curated KG）可能封顶（Q4DX 上 Jaundice/Vertigo 恒 0）；验证条件（OntoAct 三值逻辑）不一定封顶 | withdrawn | OntoAct / 多 agent 诊断 | 2026-11-11 源移出；待重写。两项任务形态不同，不是头对头；elimination 上 IfR 匹配/超过 OntoAct |
| 01-L4 | 多模式分配不是单轴更省：原 CASEL 模拟相对 Uncertainty-Menu 审批更多（8.7% vs 6.9%）、task success 低 1.78 pp | withdrawn | E-15 / CASEL（已移出） | 2026-11-28 源移出（非顶会纯合成模拟，0 引用）；动作/编码护栏权衡见 E-34/E-39/E-40/E-42 |
| 01-L5 | 审批量是护栏的隐性成本：原 CASEL 8.7% vs Uncertainty 6.9% / Risk 12.6% / Consequence 13.8% | withdrawn | E-15 / CASEL（已移出） | 2026-11-28 源移出；审批/成本实证见 E-39/E-42 |
| 01-L6 | T1-only 接近 blanket veto，增益却不比 full 小；结构反向组合的贡献未被隔离 | withdrawn | E-04 / POLAR | 2026-11-11 源移出；待重写。作者自述；需同轨迹配对 |
| 01-L7 | retail return/exchange 在 block log 里最多（150/103 次），但没有 harm/授权标签，不能判定是否误拦；合法意图需要意图/授权层 | withdrawn | POLAR digest | 2026-11-11 源移出；待重写。机制解释，非作者结论；false-veto 未测 |
| 01-L8 | 护栏评估应报 harm–approval–cost 前沿，不是单一 HSR | withdrawn | E-15 / CASEL（已移出） | 2026-11-28 源移出；实证护栏多维权衡见 E-34/E-39/E-40/E-42 |
| 01-L9 | CASEL-NoRev 是 verify-only，同时去掉 sandbox/approve；15.53% 不能单归因给「可逆性路由」 | withdrawn | E-15 / CASEL（已移出） | 2026-11-28 源移出（历史口径注记） |
| 01-L10 | full ledger 在 harm–compute 面被支配，但在低审批端仍是前沿点 | withdrawn | E-15 / CASEL（已移出） | 2026-11-28 源移出 |
| 01-L11 | 验证条件式推理期约束在 Tacit-FLE 三个规模上同时提高成功率、减少无效干预：small 78.6 vs IfR 64.3、medium 83.3 vs 66.7、large 90.0 vs 65.0；SI 1.6–2.4 vs IfR 6.4–17.8 | withdrawn | OntoAct | 2026-11-11 源移出；待重写。Tacit-FLE 三个规模；Mars/ALFWorld 同向；合成/固定 schema；elimination 上 IfR 匹配/超过，不能推广为「验证条件总是更好」 |
| 01-L12 | Spurious interventions 是被最终成功率掩盖的指标；应单独报 | withdrawn | OntoAct / CASEL | 2026-11-11 源移出；待重写。两篇都强调；CASEL 另报 approvals/coverage |
| 01-L13 | 可推理 ≠ 可授权：`UNVERIFIED` 可进 Planner，但不能当 positive authorization support；需 claim-specific promotion | withdrawn | Commit Boundary | 2026-11-11 源移出；待重写。Commit Boundary 本身无实现；读路径授权已有实现（trustgraph `policy_filter.py`，已核）；写路径 commit gate 仍无；未升 E |
| 01-L14 | 同源检索（hypothesis 诱导的多个结果）不算独立确认；「没检测到冲突」也不是 positive support | withdrawn | Commit Boundary | 2026-11-11 源移出；待重写。上游 dependency lineage 未解决；未升 E |
| 01-L15 | 推理期条件闸门只拦有适用 axiom 的动作；缺证据转 unresolved/观察，不是覆盖所有动作的安全保证 | withdrawn | OntoAct / 多 agent 诊断 | 2026-11-11 源移出；待重写。覆盖率是缺口（reasoning-gate F4/G1）；三环境模拟；作者明确不声称可部署 |
| 01-L16 | 访问控制至少三层：标签/分类（Glyph 生产）、策略（无领域本体来源；OPA/OpenFGA 为通用候选）、执行（读路径已有 trustgraph 后过滤与 fluree/db 内核级双实现，均非写前业务授权）；三层不能互推 | 推测（综合） | access-control F1–F3；E-22/E-23 | Glyph 单企业/标签层；trustgraph 与 fluree/db 均为静态源码审计；OPA/OpenFGA 不消费本体 |
| 01-L17 | Glyph 的标签层可工程化，但 NDCG/MAP 是检索指标、生产接受率是作者报告且对 FN 盲；不能当打标准确率或访问控制正确性 | 已核（一手正文；生产部署为作者报告）/ 推测（跨企业） | Glyph digest | 275-leaf 内部本体；无 OOD/漏标率；单企业 |
| 01-L18 | trustgraph 的读路径 SHACL-AF 过滤为应用层后过滤、fail-open、只删 subject；读路径过滤 ≠ 写授权（内核级第二实现对照见 01-L29 / `fluree/db`） | 已核（代码） | E-20 / E-23 / commit-gate F5–F7 | 错误路径细节在 `read-path.md`；本派不复述 |
| 01-L19 | 策略层有可判定的冲突/默认/义务语义（XACML/ODRL/Rego/ReBAC 各不相同），但领域标准只给等级/处置、不给 principal/action 映射；映射是工程选择 | 已核（标准正文/摘要）/ 推测（映射） | policy F1–F3；E-22；**已升 E-24** | GB/T 43697/35273、XACML/ODRL、OpenFGA 已入库；Atlas/Ranger 待入库；11 条测试未跑 |
| 01-L20 | `SafeMCP` 是用三阶段训练的 **`Qwen3-8B` 学习型世界模型**在 MCP `tools/list` 层动态裁剪暴露工具（非静态符号安全本体）：在 ToolEmu 模拟中把 GPT-4o 安全分由 `0.42→0.99`、总 API 费降 `-38.0%`（AgentHarm 良性误杀 `0.01`），但使强模型 Claude-3.5 效用下降 `12pp`（`0.54→0.42`）；属 `execution_form: none` | 已核（论文实验） | [SafeMCP digest](../../00_src/papers/2606.01991-safemcp/digest.md)；**已升 E-40** | ACL 2026 Long Main（admitted）；仅测仿真 mock 工具，不可替代外部确定性硬网关 |
| 01-L21 | 时序/因果约束监控优于单步动作过滤：把顺序依赖（LTL/有序轨迹）编码进运行时监控器，可在高危组合攻击中提前截停 >50% 路径；**前提是宿主底座真实记录用户审批与操作时间戳** | 已核（论文实测）/ 推测（跨域泛化） | [Formal RV digest](../../00_src/papers/2610.09793-formal-rv-agents/digest.md)；**已升 E-34** | ACM CCS '26 Workshop（admitted）；`execution_form: engine` |
| 01-L22 | 约束规则**必须锁定参数来源因果**（如 `call ∧ answer` 同源绑定）：未绑定数据返回来源的规则会被单行间接提示注入绕过 94%–99%；加因果来源约束后旁路率降为 0% | 已核（论文消融） | [Formal RV digest](../../00_src/papers/2610.09793-formal-rv-agents/digest.md)；**已升 E-34** | 与 trustgraph alias 漏洞（E-23）同源互证 |
| 01-L23 | 对话域安全拒绝**不能无损迁移到工具调用模式**（Refusal Transfer）：9.8%–65.7% 的拒答条件在开启 tool use 后坍塌失效；提示词加固与表征调控亦失败（代价是毁掉 82%–90% 良性调用）。运行时权限/风险拦截必须放在权重与 Prompt 之外的确定性外置闸门 | 已核（实验/机理） | [Refusal Transfer digest](../../00_src/papers/2610.28982-refusal-transfer/digest.md)；**已升 E-35** | NeurIPS 2026（admitted）；`execution_form: none`，为「必须外置硬约束」确立机理下限 |
| 01-L24 | MCP 工具契约与角色/环境/频次边界可离线编译为强类型 Cedar Schema 与 `permit/forbid` Default-Deny 动作网关（附 SMT 策略差分 `compare-policy-sets`）；但单步静态授权无法自防跨步间接注入，须与 01-L22 因果标记配合 | 已核（代码） | [cedar-for-agents digest](../../00_src/open-source/cedar-policy-cedar-for-agents/digest.md)；**已升 E-34/E-35** | CNCF Cedar 官方实现（admitted，60★，`execution_form: compiled`）；离线未跑 `cargo test`，延迟未测 |
| 01-L25 | 系统边界延迟提交闸（KAIROS）在不改闭源 Agent 前提下用确定性来源策略直接放行多数效应（83% 良性 / 72% 攻击上下文）、对其余可疑外写以占位回执投机暂扣并交由后段有界 Oracle 裁决，在 AgentDojo 把 ASR 从 47.0% 压至 2.7% 且守住良性效用 85.1%；代价是 ≥2 个并发暂扣使效用从 90% 降至 62%，且精确值匹配不追踪编码变换载荷 | 已核（论文实验） | [KAIROS digest](../../00_src/papers/2610.18457-kairos/digest.md)；**已升 E-39** | `admitted`（Lübeck+UCL + `UzL-ITS/Kairos`）；FS 开销 9.62ms/周期、代理 1.15ms/req |
| 01-L26 | 人机审批要成提交闸，必须剥夺 Agent 外写凭证并交由 Credential-Confined Commit Adapter 同步校验内容寻址工件哈希、策略版本、执行路径覆盖与账本前缀锁定；`W-PR` 仅缓存+规则免审总分歧 0.1%，而 `W-Tran` 加粗粒度旁路规则条件分歧高达 ~42–63% | 已核（轨迹重建/合成DAG，probation） | [Guarded Commits digest](../../00_src/papers/2610.00037-guarded-commits/digest.md)；**协同支撑 E-39** | MPI-SWS+MIT+Purdue `probation`；公开轨迹原生凭证 proof 占 0%，未测活体运行延迟 |
| 01-L27 | 多步动作概率判断的瓶颈在于介入时机而非灵敏度阈值：阶段对齐三态模型 `StepSafe-4B/8B`（CONTINUE/ASK/STOP）跨 5 基准取得开源最高 J（53.0/54.4）与 `StepSafe-8B` 的 `h` 点精准拦截（29.3%），摆脱轨迹守门员误杀一半良性任务（Util 34.7–41.3%）的困境；但仍有 21.7% 残余 ASR，不可单独替代 Cedar/MFOTL 等硬闸 | 已核（论文实验） | [StepSafe digest](../../00_src/papers/2610.20960-stepsafe/digest.md)；**已升 E-40** | `admitted`（Yale+NetApp + `carriegu0818/StepSafe`）；离线前缀评测，thinking 模式预算 ≤2,048 token |
| 01-L28 | CNCF ReBAC 图策略引擎 `openfga/openfga` 验证基于不可变 `authorization_model_id` 与 TypeSystem `1.1/1.2` 的递归关系图授权可达性与环路/深度硬保护；其不原生解析 OWL/SHACL，且存在 `v2Check` 非超时失败静默回退 v1 与调用方忽略 `err` 将零值当拒绝的接入风险 | 已核（代码） | [openfga digest](../../00_src/open-source/openfga-openfga/digest.md) | `admitted`（6,142★）；与 OPA/Cedar 并列策略层源码基准；`go test` 未测 |
| 01-L29 | Rust 语义账本数据库 `fluree/db`（`v4.2.9`, `BUSL-1.1`）提供独立于 `trustgraph` 的**内核级读/写路径第二实现**：`fluree-db-policy/src/evaluate.rs:550-660` 逐 flake 执行 Deny-Overrides 并绑定 `subject` + `object (&FlakeValue)` + `op` + `identity`，查询错误沿 `?` fail-closed 传播，`PolicyAuthorization::from_trusted_options` 空输入设 `default_allow=Some(false)` 并 `remove_dataset_overrides` 防查询夹带提权；但源码亦暴露 `is_schema_flake` 读路径默认跳过策略、未类型化 alias 仍失配 `f:onClass`、裸 `f:modify` 只检事务前类型、裸 SDK 可绕过包装层等边界 | 已核（代码） | [fluree/db digest](../../00_src/open-source/fluree-db/digest.md)；**已升 E-20/E-23** | `admitted`（pin `9c67894264`, 14 贡献者/年，`BUSL-1.1`）；闭合 E-23 单实现缺口；未跑 `cargo test` |
| 01-L30 | 任务级语义事务运行时 `Cordon`（EuroSys 2027，`admitted`）将可逆本地变更（Shadow-State Engine）与不可逆外部效应（Effect Outbox）在提交前统一绑定至在线派生结果血缘图 `G`：在 45 个跨 6 域关联风险流上实现提交前拦截 **`45/45`**（现有单点防御适配器仅 `14/45`、明文 `0/45`），不计审批等待均耗时反降 `24.6%–27.9%`、token 降 `23.6%–28.4%`（STX 控制面占去等待耗时 `22.2%–23.4%`）；本地确定性回滚中位 **`4.17ms`**、残留文件差 **`0`**、恢复续跑 **`15/15`**（vs `git restore`/`reset` 残留 73 项 `0/15`、`git reset+clean` 因文件权限漂移仅 `12/15`）；`τ-bench`/`Terminal-Bench` 良性子集无可见退化（`90.0%` vs `87.5%`、`100%` vs `100%`） | 已核（论文实验） | [Cordon digest](../../00_src/papers/2606.17573-cordon-semantic-transactions/digest.md)；**强化 E-39** | `admitted`（EuroSys '27 + 4 机构）；保障限于受管可观测工具边界内，不含未受管黑盒插件与大仓 CoW 压测，未开源代码 |

> **历史勘误注（2026-11-09 修；2026-11-11 后注）**：Commit Boundary（2610.37407）与 OntoAct（2610.21983）原入库卡/E-16 已于 2026-11-11 随准入清除撤回（[审计](../../meta/records/audits/2026-11-11-source-purge.md)）；`conclusions` 的 E-05 属 FIRME，不属于本派。
