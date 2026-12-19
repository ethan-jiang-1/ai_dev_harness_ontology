---
status: draft
updated: 2026-12-19
parent: ../README.md
---

# 附录 B · 追溯表：R → E → mechanism → 边界

> 每个 R 至少有一条 E、一个 mechanism 页、一个明确的「不能证明」。没有孤儿 recipe；没有只靠交付物新增的判断，也没有越过 `conclusions.md` 直引局部编号的条目。标 `probation` 的源需补第二独立信号转正。

## 1. 主表

| R | 主 E | mechanism / 主题页 | 关键限定（含 probation 标注） | 01 评级 | 不能证明 |
|---|---|---|---|---|---|
| R0 准入 | E-12/E-20/E-34/E-38/E-39/E-45/E-46 | [querying#coding-runtime-anatomy](../../../10_topics/re-03-knowledge/querying/mechanism.md#coding-runtime-anatomy)、[generation#physical-grounding-gate](../../../10_topics/re-05-produce/generation/mechanism.md#physical-grounding-gate) | 检查项是工程配方（`推测`）；E-45 非准确率基准（Claude Code 为 2026-03 快照），E-46 含 `probation` 锚 | 前置 | 通过 R0 ≠ 有效 |
| R1 K1 | E-12（工业 `probation` + 数据库重构 `probation`） | [projection](../../../10_topics/re-03-knowledge/projection/mechanism.md) | 双域同向（工业单工厂 +54.6pp / 数据库逻辑重构全组合最高 +4.2pp、单算子偶发 -0.1/-0.8pp） | A | 无条件跨域增益 |
| R2 投影 | E-12 / E-36 / E-42 | 同上 | 强模型停查反噬（停查回合 68%→31%）；91% 指令文档异味需规则下沉工具；作用域规则图（IndusSpec-KG） | B | 开放域/多设备；对强模型无差别塞满有效 |
| R3 编译 | E-08/E-14 | [compilation](../../../10_topics/re-03-knowledge/compilation/mechanism.md) | FRAMES；单 compiler；时延 3× 仅 7 题 | B | 准确率提升；企业语料 |
| R4 证据 | E-37（`VeriGraph` + `GraphRail` `probation`） | [evidence](../../../10_topics/re-02-judgment/evidence/mechanism.md) | 仅表格/多跳 QA 旁路；禁直连 ReAct 重生成（`-3.0pp`） | **B** | 开放域零退化；形式保证 |
| R5 checker | E-20/E-25/E-27/E-38（`NL2SHACL`/`HRKG-HD`/`2609.12002` `probation`） | [checker](../../../10_topics/re-02-judgment/checker/mechanism.md) | 双 SHACL 防空靶/`DASH.FailureResult`；LLM 裁判系统放水（`r=0.83–0.98`）；语义仅旁路 | **B** | 低延在线语义；单/多 Judge 零放水 |
| R6 动作闸 | E-34/E-35/E-40（原 E-04/E-13/E-15 withdrawn） | [action-gate](../../../10_topics/re-01-constraint/action-gate/mechanism.md) | 须 `timestamp/approval/call↔return`；`StepSafe` 漏 `10.9%`；`SafeMCP` 为仿真学习世界模型 | B（可逆支 **W-03 gap**） | 结构覆语义欺诈（R-Judge 23.6%）；神经守卫替硬闸 |
| R7 记忆 | E-05/E-17/E-36/E-41/E-43/E-44 | [identity](../../../10_topics/re-04-state/identity/mechanism.md)、[memory#substrate-selection](../../../10_topics/re-04-state/memory/mechanism.md#substrate-selection) | 专有数据；S+C 摘要外（`probation`）；索引预算 ~200 行/25KB + 回溯整合 + 单写者；SubMem 跨体制翻转（`M5` 慢 11–26×，`M7` 胜 `ALFWorld`）且须报辅模型成本；`cognee strict` 只核实体词表；`oxigraph` 读快照 | B | 跨模态；false merge 传播；无通吃记忆底座 |
| R8 读路径 | E-20/E-21（`GGC` `probation`）/E-22/E-23/E-24 | [read-path](../../../10_topics/re-01-constraint/commit-gate/read-path.md) | 权限侧已有 `trustgraph`（fail-open/subject-only）与 `fluree/db`（图内 fail-closed/绑账本）双实现 + VoID 静态校验；`GGC` 省 45% | B（条件性） | 写授权；通用代理回路端到端 0 泄漏 |
| R9 落盘 | E-39（`Cordon` + `KAIROS` `admitted`；`Guarded Commits`/`altk-evolve` `probation`） | [commit-gate](../../../10_topics/re-01-constraint/commit-gate/mechanism.md) | 进程外边界（任务级影子态+发件箱 / 延迟暂扣）；AgentDyn 并发 hold `≥2` 实用率 `90%→62%`；限受管可观测工具、不覆混淆载荷 | **B** | 全并发无损；未受管插件防逃逸；同进程 `_authorize` 安全 |
| R10 离线 SHACL | E-20/E-38/E-46 | [execution-forms](../../../10_topics/execution-forms.md)、[generation#physical-grounding-gate](../../../10_topics/re-05-produce/generation/mechanism.md#physical-grounding-gate) | 离线/CI 三态；本地未联网跑全套单测；派生与生成 shapes 须过元校验与负控；S/M 物理门槛参考 E-46（`probation`） | A | in-loop 自动拒收；语义正确；T3 修复未见库泛化 |
| R11 OBDA | E-20/E-46 | [execution-forms](../../../10_topics/execution-forms.md)、[refinement#t3-generalization-boundary](../../../10_topics/re-05-produce/refinement/mechanism.md#t3-generalization-boundary) | OWL 2 QL 只读重写；无 agent 并发实测；缺去公理消融；三层映射/修复边界对齐 Apache Ossie（`informative` 草案）与 E-46（`probation`） | A | 本体独立贡献；DL 推理；Ossie 生产定稿 |
| R12 受监管 | Grid 已移出（W-05） | [compilation 机制三](../../../10_topics/re-03-knowledge/compilation/mechanism.md) | benchmark 已移出 | **gap** | 客户指标；形式安全 |

> R12 唯一实证锚已移出；R0 是综合工程准入配方（`推测`），非单一 E。

## 2. 与 01 的 crosswalk

| 01 能力 | 02 recipe | 一致性 |
|---|---|---|
| K1 | R1 | A ↔ A |
| 投影 | R2 | B ↔ B |
| 编译 | R3 | B ↔ B |
| evidence | R4 | **B ↔ B**（E-37） |
| checker | R5 | **B ↔ B**（E-38） |
| 动作闸 | R6 | **B ↔ B**（E-34/E-35/E-40；可逆性子支留 W-03 gap） |
| 记忆 | R7 | B ↔ B |
| 读路径 | R8 | B ↔ B（条件性） |
| 落盘授权 | R9 | **B ↔ B**（E-39 进程外边界） |
| OBDA | R11 | A ↔ A |
| 离线 SHACL | R10 | A ↔ A |
| 推理期 | 不写成 R；见 §4 | **gap ↔ gap**（W-04，E-16 撤回） |
| 护栏成本–严苛通过率参照 | 03-cost §2 | **非本体 ↔ 非本体**（E-42；原 E-15 已撤回见 W-09） |
| 确定/多智能体 | 不写成 R；见 §4 | C/空白 |

## 3. 与 03 的 crosswalk

- 六位置：R1–R5 对应 context/evidence/checker；R6/R8/R9 对应 action/read-path/commit；R7 对应 memory；R10/R11 对应 checker/supply。
- 三轴：R 的「接缝/形态」必须与 [seams](../../../10_topics/seams.md)、[execution-forms](../../../10_topics/execution-forms.md) 一致；不一致时以 10_topics 为准，回改 02。
- 强度–覆盖率反向是组织假设（非 E）；02 不把它写成证明。

## 4. 不写成 recipe 的三件事

| 事项 | 为什么 | 去哪 |
|---|---|---|
| 推理期条件闸（E-16） | 模拟、固定 schema、无真实工厂；与 action-gate 边界未稳；**已撤回（W-04）** | [reasoning-gate](../../../10_topics/re-01-constraint/reasoning-gate/mechanism.md)；01 gap |
| 跨运行确定性 | **E-41** 已补 `oxigraph` 快照/`altk-evolve` 和解/`SLB` 基线，缺多轮重放对比实测曲线 | [determinism](../../../10_topics/re-04-state/determinism/mechanism.md)；01 C |
| 多智能体共享本体 | 缺跨方语义契约介入实证（`Q-02` 已补 `A2-Failures` `probation` 边界尺，模型与 harness 未分离）；00-harness 唯一空白 | [orchestration](../../../10_topics/00-harness/orchestration.md)；01 C/空白 |

## 5. 孤儿检查

- 每个 R 都有 E + mechanism + 限定 + 不能证明（R12 明确标 gap）。
- 02 严禁引局部 `L-xx`；需要局部判断时先回 `10_topics/` 升 E 后才进交付物。
- 新增/修改 R 时，先改本表，再改正文。

**出处**：[conclusions](../../../10_topics/conclusions.md) · [01](../../01-capability-status/README.md) · [03](../../03-mechanism-reference/README.md)
