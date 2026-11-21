---
status: draft
updated: 2026-11-14
---

# 01 约束派：怎么不让它做错事

> **2026-11-14 补缺对账**：原 POLAR/OntoAct/Commit Boundary 已移出（[审计](../../meta/audits/2026-11-11-source-purge.md)）；**现已由四批过门新锚重新立实**：`2610.28982`（NeurIPS '26，`E-35` 机理下限）、`2610.09793`（ACM CCS '26 Workshop，`E-34` 时序监控与因果源绑定）、`2606.01991`（ACL '26，SafeMCP 前置裁剪）、`cedar-policy/cedar-for-agents`（CNCF 官方编译型动作闸门），与已有 CASEL（E-15）、trustgraph（E-20/E-23）、Glyph（E-22）共同支撑本派。

## 核心主张

**安全应作为结构问题来问，不是让模型给判断。**（`推测`，组织假设）

原 POLAR（已移出，作方向示例）把问题从「LLM 能否判断这个动作是否安全」换成「**是否存在一个可接受的逆操作序列**」——后者的答案是结构性的、可审计的；前者只是一个标签，而标签无法被验证。但 POLAR 的原实测只到「有逆序列」：T1-only 接近 blanket veto，结构贡献未被隔离（原 `01-L6` 已 `withdrawn`）。**这是本派的方向性主张，不是已被证明的结论。**

这一派的判据尽量不依赖模型**自评**，而依赖可检查的世界状态/本体事实。但各子机制做到的程度不同：action-gate 查运行时状态，reasoning-gate 的候选仍由 LLM 提出、只验证条件，commit-gate 的**写路径**仍是概念设计、无实现（读路径已有开源实现，见 [commit-gate F5](./commit-gate/findings.md)）。这不是说它是唯一不依赖模型输出的一派。

## 子主题地图

> **计数只写在子主题 dashboard**（`<子主题>/README.md`）与 `findings.md`；本表不抄数字，避免派级与叶级漂移。

| 子主题 | 回答什么 | 状态 | 计数 | 先读 |
|---|---|---|---|---|
| [action-gate](./action-gate/README.md) | 动作前：可逆性够不够、该分配多少审查 | `draft`，已拆 F/G | **不在此抄数** → dashboard | dashboard → findings |
| [commit-gate](./commit-gate/README.md) | 落盘前：证据够不够授权持久化 | `seed`，已拆 F/G | **不在此抄数** → dashboard | dashboard |
| [access-control](./access-control/README.md) | 标签/策略/执行三层；读路径过滤 | `draft`，已拆 F/G | **不在此抄数** → dashboard | dashboard |
| [policy](./policy/README.md) | 策略层：标签/等级 → allow/deny；冲突/默认/审计 | `seed`，已拆 F/G；来源待入库 | **不在此抄数** → dashboard | dashboard |
| [reasoning-gate](./reasoning-gate/README.md) | 推理期：条件成不成立、知识源怎么取 | `draft`，已拆 F/G | **不在此抄数** → dashboard | dashboard |

**薄页（<2 篇独立来源）**：policy（标准/实现待入库，3 条判断里 2 条待核）。`commit-gate` 已于 2026-11-14 退出薄页（KAIROS `admitted` + Guarded Commits `probation` + altk-evolve/oxigraph 源码三路）。薄页只作候选/边界，不承担稳定判断。

## 本派当前判断

- **为什么必须靠外部结构，不能靠 Prompt 或模型自抑（`E-35`）**：对话域安全拒绝在 tool 模式下出现 9.8%–65.7% 系统性坍塌；强硬提示词与内部表征干预以毁掉 82%–90% 良性调用为代价失败（`2610.28982`，`已核`）。安全边界必须移出模型，由确定性外部闸门（如 `cedar-for-agents` Default-Deny 编译网关）与结构前置裁剪（SafeMCP 降 -38% 总开销）承担。
- **动作前（`E-15` / `E-34`）**：单一静态白名单不够，需把时序/因果依赖编进形式运行时监控（>50% 组合攻击截停，前提是宿主记录审批与时间戳），且**必须锁定参数数据来源因果**（无来源绑定会被单行间接注入绕过 94–99%，绑定 `call ∧ answer` 降到 0%；`2610.09793`）。CASEL 的多模式分配应放在 harm–approval–cost–task success 前沿上看（`已核`模拟）。详见 [action-gate](./action-gate/README.md)。
- **落盘前**：可推理 ≠ 可授权；`UNVERIFIED` 不能当 positive authorization support；需 claim-specific promotion、冲突解决、scope/version 检查，批准不跨 mutation 继承。**写路径**只有概念架构、无实现；**读路径**已有开源实现（trustgraph，见 commit-gate F5）。详见 [commit-gate](./commit-gate/README.md)。
- **访问控制分三层**：标签/分类有生产级来源（Glyph），策略层无领域来源，执行层只有 trustgraph 单实现；有标签 ≠ 有策略 ≠ 执行正确。详见 [access-control](./access-control/README.md) F1–F3。
- **策略层有语义、缺领域映射**：XACML/ODRL/Rego/ReBAC 能表达冲突/默认/义务，但「level 4 → 谁能读」不是标准给的，是工程选择；7 条测试可跑，但来源待入库。详见 [policy](./policy/README.md)。
- **推理期**：它只拦有适用条件公理的动作，缺证据转观察；约束形式决定护栏还是天花板（验证条件不一定封顶，限制知识源可能封顶），但两项任务不是头对头，也不是安全保证。详见 [reasoning-gate](./reasoning-gate/README.md)。

## 何时用 · 何时别用

**用**：动作不可逆且代价高（对外发送、资金、删除唯一数据）；模型能力弱于域要求；域规则可被查询成事实。

**别用**：强模型 + 高基线（原 POLAR 已移出，其回退观察仅作历史警示）；动作的复合可逆性无法计算；判定所需事实依赖运行时状态而系统拿不到；合法意图主导（retail 退货/换货）且没有意图/授权层。

## 双重身份

多 agent 诊断（已移出，仅作双重身份历史定位示例）同时属于 [06 测量/failure-attribution](../06-measure/failure-attribution/README.md)：它是「聚合指标掩盖 case-level」的案例，也是「curated KG 覆盖换可审计性」的案例（原数值停用）。digest 未见「性能换安全」的表述。

## 本目录怎么长

| 文件/目录 | 作用 |
|---|---|
| `README.md` | 本页：派地图 + top claims；不展开机制 |
| [claims.md](./claims.md) | 本派局部结论账本（`01-Lx`） |
| [sources.md](./sources.md) | 本派卡片索引 |
| [frontier.md](./frontier.md) | 本派候选队列 |
| `<子主题>/README.md` | dashboard：覆盖/计数/当前判断/文件地图 |
| `<子主题>/findings.md` + `findings/` | 该子主题的发现与证据 |
| `<子主题>/mechanism.md` | 机制怎么跑 + 「工程发现 1–4」（接口/参数/成本/stop/客户指标） |
| `<子主题>/frontier.md` | 该子主题的 gap / next |
| `<子主题>/prompt.md` + `runs/` | 可选：常驻 prompt 与按日期输出 |

模板见 [meta/templates/subtopic-template](../../meta/templates/topics/subtopic-template/README.md)。新增内容只改本目录；跨派才升 [conclusions](../conclusions.md)。

## 持续挖掘

派级前沿、检索式与候选见 [frontier.md](./frontier.md)；子主题的 gap/next 在各自 `frontier.md`。
