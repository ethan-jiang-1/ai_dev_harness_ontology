---
status: draft
updated: 2026-11-28
parent: ../README.md
---

# Recipes：索引与写作契约

> 13 条 recipe（R0 准入体检 + R1–R12 工程配方）回答「拿本体做某件事，具体怎么做」。它们是施工与评审规格，不是上游证据；效应量回查 [02-traceability](../04-appendices/02-traceability.md)，完整正式契约统一以 [04-artifact-pack](../04-appendices/04-artifact-pack.md) 为字段权威。

## 现役配方总索引

当前盘点：**可先落地（A）=3（R1/R10/R11）/ 可试点（B）=8（R2/R3/R4/R5/R6/R7/R8/R9）/ 只能设计（C）=0 / 缺实证（gap）=1（R12，另 R6 可逆性子支留 W-03）**（不含 R0）。

| Recipe | 一句话定位 | 接缝 / 形态 | 成熟度 | 入口 |
|---|---|---|---|---|
| **R0 可执行性体检** | 先证本体与数据可被具体消费者执行，再选接缝 | 准入前置 | 必做前置 | [01-readiness-r00.md](01-readiness-r00.md) |
| **R1 点位语义** | 先对齐字段名、单位与质量码；薄层够用即停 | 供给 / context | **A** | [02-knowledge-r01-r03.md](02-knowledge-r01-r03.md#r1--点位语义先把-tag-名和单位对齐) |
| **R2 知识投影文本** | 固定分节文本投影；弱模型补知识，强模型防停查 | 供给 / context | **B** | [02-knowledge-r01-r03.md](02-knowledge-r01-r03.md#r2--知识投影文本把领域知识写成文本固定分节是工程建议) |
| **R3 证据编译** | 只买声明与逐字偏移，先算盈亏命中线 | 供给 / compiled | **B** | [02-knowledge-r01-r03.md](02-knowledge-r01-r03.md#r3--证据编译只买-claim--逐字-span) |
| **R4 证据契约** | 运行期类型化证据图 + 0.5B 旁路六态核查（禁直连重生成） | 输出时 / compiled | **B** | [03-judgment-r04-r05.md](03-judgment-r04-r05.md#r4--输出证据契约让答案带依据和接地等级) |
| **R5 输出校验器** | 双 SHACL 防空靶/故障漏算 + 离线长依赖语义抽检 | 输出后 / engine | **B** | [03-judgment-r04-r05.md](03-judgment-r04-r05.md#r5--输出后-checker先超过空结果重试) |
| **R6 动作前硬闸** | 外部 Cedar 默认拒绝 + 因果绑定 MFOTL + 步级预警（可逆支留 W-03） | 动作前 / compiled·engine | **B**（可逆支 gap） | [04-constraint-r06-r08-r09.md](04-constraint-r06-r08-r09.md#r6--动作前外部闸门cedar--mfotl与可逆性子支-w-03) |
| **R7 跨轮记忆** | 先注册表，再双层状态与压缩外锁契约；不信引擎 strict | 跨轮 / compiled·engine | **B** | [05-state-r07.md](05-state-r07.md) |
| **R8 读路径过滤** | 权限可见性过滤或 VoID 词表校验；绝不当写授权 | read-path / engine·compiled | **B**（条件性） | [04-constraint-r06-r08-r09.md](04-constraint-r06-r08-r09.md#r8--读路径过滤只做可见性不要当授权) |
| **R9 落盘前授权** | 进程外 OS/代理延迟提交 + SHA-256 收据与单写者 ACID 事务 | 落盘前 / compiled·engine | **B**（受控边界） | [04-constraint-r06-r08-r09.md](04-constraint-r06-r08-r09.md#r9--落盘前授权b-可试点进程外-osproxy-边界延迟提交--收据和解e-39) |
| **R10 离线/CI SHACL** | 把「没检查完」做成第三态并配空靶/负控制硬锁 | 离线/CI / compiled·engine | **A** | [06-offline-obda-r10-r11.md](06-offline-obda-r10-r11.md#r10--离线ci-shacl把没检查完做成第三态) |
| **R11 OBDA 重写** | OWL 2 QL 查询编译重写为原生 SQL，只读供给 | supply / engine | **A** | [06-offline-obda-r10-r11.md](06-offline-obda-r10-r11.md#r11--obda-查询重写本体在查询编译时被执行) |
| **R12 受监管供给** | 法规引用 + 外部求解器 + 具名人工签核 | 供给+输出+人 | **gap** | [07-regulated-r12.md](07-regulated-r12.md) |

## 每条 recipe 的十项必备内容

1. 目标与不适用红线
2. 前提与使能条件
3. 接缝位置与执行形态
4. 最小非可执行数据契约（与 [04-artifact-pack](../04-appendices/04-artifact-pack.md) 字段对齐）
5. 按物理依赖与样本门禁推进的实施步骤（零主观日历排期）
6. 核心证据、数字与限定边界
7. 成本量级、工时与持续维护项
8. 验收指标与硬停线（唯一阈值见 [06-canonical](../04-appendices/06-canonical.md)）
9. 常见失效模式与反例
10. 可借鉴设计与源码避坑锚点

## 使用纪律

- **共享底座一次定型、业务接缝逐条开闸**：先过 [R0](01-readiness-r00.md) 并统一快照/事件流/双账本底座，每次只切一条主配方进旁路试跑，过停线再叠下一条。
- **不把上下文当约束**：写进提示词的规则无法阻断工具越权，不可逆动作与写盘必须外接 R6/R9 硬闸。
- **守清 R8/R9 受控边界**：R8 仅作可见性或词表兜底，绝不充当写授权；R9 仅在进程外凭证隔离、并发挂起 `< 2` 且防混淆外传边界内试点。
