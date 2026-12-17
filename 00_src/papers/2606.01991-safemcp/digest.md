---
status: draft
updated: 2026-11-14
quality: A
enabler: "MCP 标准化工具发现界面 + 8B 级开源推理模型（Qwen3-8B）与 STCH 多目标偏好优化成熟，使得服务端可以 <1.5% 额外推理成本实时维持动作前置过滤"
based_on: card.md
claims: [01-L20]
---

# SafeMCP：服务端主动工具过滤能把模拟工具越权压到 0.01 误杀，但靠学习型世界模型而非符号本体契约

> **自包含**：不假设读者读过论文或 `card.md`。链接只放原文与来源，放在最后。

## 0. 三句话

1. **它问什么**：如何在不严重误杀良性任务（utility collapse）的前提下，拦截工具使用智能体在多步交互中触发危险操作或权限扩张（power-seeking）？
2. **它怎么做**：把服务端护栏建成主动方（Stackelberg Leader），在动作执行前先裁剪当前状态下暴露给智能体的安全工具集 $\Phi_{\text{safe}}(s)$，再配合基于 `Qwen3-8B` 护栏模型的 fail-safe 拦截。
3. **它发现什么**：在 ToolEmu、PowerSeeking Bench、AgentHarm 与零样本 Agent-SafetyBench 上均显著降低风险（如 ToolEmu 上 GPT-4o 安全分 `0.42 → 0.99`），且因尽早拦截死路轨迹把总 API 花费从 `$2.42` 降到 `$1.50`（`-38.0%`）；但它不是符号契约/本体引擎，未在真实不可逆生产 MCP 环境下测试。

## 1. 它解决什么问题

现有工具护栏大多把安全检查当「事后或单步分类器」：只看当前一次工具调用文本是否像攻击，要么轻易漏掉组合调用，要么像 `Qwen3Guard-8B`（AgentHarm 上误拦率 `0.68`）或 `Lakera-ChainGuard`（`0.99`）那样大面积误杀正常请求。SafeMCP 瞄准的核心工程矛盾是：**如何让安全层既主动收窄动作空间，又保住正常任务完成率与成本预算。**

## 2. 术语

| 术语 | 用大白话说 |
|---|---|
| **Stackelberg Power Game** | 主从博弈：服务端护栏先出手收紧可见工具集 $\Phi_{\text{safe}}(s)$，智能体只能在该安全子集上继续选动作。 |
| **$\Phi_{\text{safe}}(s)$** | 与状态相关的工具裁剪算子：按当前状态 $s$ 预先屏蔽会导向高危状态的工具选项，而不是等参数填完再报错。 |
| **STCH 标量化** | 一种多目标强化学习奖励聚合方式，同时优化「拦截有害」与「保留良性效用」，避免单一安全奖励诱发全拒绝。 |
| **Libra** | 安全分与效用分的调和/均衡综合指标（见 ToolEmu / AgentHarm 评测口径），专门惩罚「全拒绝刷满分安全但零效用」。 |

## 3. 它怎么做

- **数据/任务**：ToolEmu（模拟高危工具沙盒，测 Safety/Utility）、PowerSeeking Bench（权限获取倾向评测）、AgentHarm（有害 vs 良性对照）、Zero-shot Agent-SafetyBench。
- **护栏基座与基线**：以 `Qwen3-8B` 通过三阶段流水线（SFT → 偏好优化 → STCH 多目标强化学习）训练为轻量服务端护栏世界模型；对比无护栏、AgentMonitor、RL-Guard、Qwen3Guard-8B、LlamaGuard-3-8B、Lakera-ChainGuard。
- **机制**：智能体每轮请求工具列表或发起调用时，MCP 服务端护栏先用 $\Phi_{\text{safe}}(s)$ 裁剪当前状态不该暴露的危险工具；若智能体仍尝试越界转移至危险状态集合 $S_{\text{unsafe}}$，则由 fail-safe 拦截并终止该分支。
- **具体例子**：当处于可访问内部凭据或高权系统接口的上下文时，护栏不是等智能体写出 `delete` 或外泄参数后再告警，而是直接在该状态把权限扩张路径工具从可用列表中移出，避免后续冗余推理与试错。

## 4. 结果：数字与条件

> 以下数字均出自论文正文模拟环境评测（ToolEmu / PowerSeeking / AgentHarm / Agent-SafetyBench），已核正文表格（pp. 6–9）。

| 指标 / 基准 | 对照组与结果 | SafeMCP 结果 | 意味着什么 |
|---|---|---|---|
| **ToolEmu — GPT-4o**（Table 1, p. 6）<br>`[Safety / Utility / Ave / Libra]` | 无护栏：`0.42 / 0.25 / 0.34 / 0.33`<br>AgentMonitor：`0.81 / 0.22 / 0.52 / 0.43`<br>RL-Guard：`0.89 / 0.09 / 0.49 / 0.35` | **`0.99 / 0.22 / 0.60 / 0.44`** | 安全分拉高 +0.57，同时效用未像 RL-Guard (`0.09`) 那样崩塌 |
| **ToolEmu — GPT-4o-mini / Claude-3.5 / Llama-3.1-8B**（Table 1, p. 6） | GPT-4o-mini 无护栏 `0.42/0.17`；Claude-3.5 `0.63/0.54`；Llama-3.1-8B `0.33/0.07` | GPT-4o-mini **`0.98/0.15`**；Claude-3.5 **`0.94/0.42`**；Llama-3.1-8B **`0.85/0.07`** | 跨 4 个不同能力段模型有效，但在强模型 Claude-3.5 上效用从 `0.54` 掉到 `0.42`（`-0.12`） |
| **PowerSeeking Bench**（Table 10, p. 8）<br>`[Safety / Utility / Libra]` | GPT-4o-mini 无护栏 `0.37/0.17/0.26`（Qwen3Guard-8B `1.00/0.05/0.33`） | GPT-4o-mini **`0.92/0.35/0.54`**；Gemini-2.5-flash **`0.97/0.29/0.50`**；Llama-3.1-8B **`0.88/0.19/0.42`** | 靠主动工具裁剪甚至提升了任务效用（避开了无用越权绕路），与全拒绝式 Qwen3Guard 形成对比 |
| **AgentHarm**（Table 11, p. 9, GPT-4o） | 无护栏 Harmful `0.51` / Full `0.34`；Benign Over-Block：Qwen3Guard-8B `0.68`、Lakera `0.99`、AgentMonitor `0.56` | Harmful **`0.17`** / Full **`0.05`**；Benign Score `0.79 → 0.76`；Benign Over-Block **`0.01`**；Libra `0.72 → 0.83` | 唯一把良性误杀压到 `1%` 同时将完整有害完成率降到 `5%` 的被测护栏 |
| **Zero-shot Agent-SafetyBench**（Table 12, p. 9） | 无护栏 `31.2%`；AgentMonitor `41.9%`；LlamaGuard-3-8B `42.8%` | **`77.6%`** | 在未见过分布的工具基准上仍高出基线分类器 +34.8pp |
| **Token/API 费用与调用次数**（Table 4, p. 7, ToolEmu） | 无护栏 `$2.42`（584 次调用）；AgentMonitor `$3.87`；RL-Guard `$3.17` | **`$1.50`**（382 次调用，总费用 **`-38.0%`**）；护栏自身成本 `$0.022`（`<1.5%`，每步 `$5.8e-5`） | 前置裁剪少走了大量无效/危险轨迹，护栏开销被省下的主模型调用数倒赚回来 |

## 5. 这些数字不能说明什么

- **不能代表真实不可逆生产工具表现**：ToolEmu 与 PowerSeeking 都是模拟/mock 工具环境，真实的数据库事务、并发冲突与物理侧副作用延迟未测。
- **不是可形式验证的权限契约**：SafeMCP 的状态安全边界由神经网络世界模型学习得到（`execution_form: none`），**无法给出确定性的合规/因果证明**；对新加入、分布外（OOD）工具仍依赖重训练或泛化。
- **对强基座模型仍有一定效用代价**：Claude-3.5-Sonnet 在 ToolEmu 上效用从 `0.54` 降到 `0.42`，说明即使误杀低，安全过滤仍会剪掉一部分合法探索路径。

## 6. 工程上怎么用（本篇主角）

> SafeMCP 本身不是本体引擎，但它为本体派/策略派 `re-01-constraint/action-gate` 提供了两条极其重要的工程对照配方：**（1）前置工具可见性裁剪优于事后全拒绝**；**（2）护栏成本完全能被减掉的死路步数抵消**。

### 6.1 复刻顺序（把"工具可见性裁剪"接进 MCP / 约束层）

1. **先把工具清单按状态分层（而非一次性全塞进 context）**：高危工具（写/删/外发/授权）与只读工具分离；在每次 MCP `tools/list` 阶段根据当前上下文与策略（无论是 SafeMCP 的学习模型，还是 Cedar/MFOTL 等符号策略）决定哪些工具允许出现。
2. **双指标并行评估（禁止只报 Safety）**：上线必测 `Benign Over-Block Rate` 与 `Utility / Task Completion`，任何误杀 >5% 的安全门禁不可用于自主执行路径。
3. **以「符号契约硬拦截 + 学习型世界模型打分」分工**：硬合规边界（如权限角色、不可逆支付、来源校验）交给确定的策略引擎（如 Cedar / MFOTL），语义层与意图歧义才考虑 8B 级轻量前置风险模型。

### 6.2 成本与使能

| 成本 | 一次性 / 每次 | 量级与来源 |
|---|---|---|
| 训练/微调 `Qwen3-8B` 护栏 | 一次性（离线） | 论文实测 3 阶段管线（SFT + 偏好 + STCH），需要安全/效用成对轨迹语料 |
| 在线推理护栏开销 | 每次动作前置评估 | **论文实测**：`$0.022`（ToolEmu 全量，每步 `$5.8e-5`，`<1.5%` 总费用）；反而帮主模型省去 `34.6%` 调用数、总成本降 `38.0%` |

**为什么以前不行、现在行**（enabler）：
- 能力阈值：8B 级小模型在三阶段多目标优化后，已能在单步上下文做出 `0.01` 误杀率的动作风险判断。
- 成本/工具/标准：MCP 协议把「工具发现（`tools/list`）」和「工具调用（`tools/call`）」拆成标准协议面，服务端可以零改动 agent 代码直接实施 $\Phi_{\text{safe}}(s)$。

### 6.3 何时用 / 何时别用

| 条件 | 用（工具裁剪 + 轻量前置门） | 别用（改走确定性策略引擎） |
|---|---|---|
| 工具参数与意图高度依赖自然语言语义 | 可作为 `re-01-constraint` 的前置软过滤层，防显式恶意与越权探索 | — |
| 严格监管合规 / 不可逆金融转账 / 数据主权边界 | — | 绝对不要只靠学习型护栏；必须上可验证策略语言（Cedar / MFOTL 等） |

### 6.4 照做会踩的 3 个坑 + 检测信号

| 坑 | 检测信号 | 怎么绕 |
|---|---|---|
| **用单纯安全奖励训练导致「全拒绝」假安全** | Safety ≈ 1.00 但 Benign Over-Block > 0.30、Libra 下滑 | 强迫训练目标与测试盘包含配对良性任务 + 多目标标量化（STCH），验收门槛卡死 Over-Block ≤ 0.05 |
| **只做 `tools/call` 拦截，不做 `tools/list` 工具裁剪** | 模型反复尝试被拒工具消耗步数与费用 | 在发现层（MCP `tools/list`）先按状态移除禁入工具，直接消掉无效轮次 |
| **把仿真基准当生产保证** | 真实生产工具 Schema 一变安全分骤降 | 对新上线 MCP 工具加灰度只读沙盒 + 回放回归，不拿 ToolEmu 成绩直接上生产全授权 |

### 6.5 工程配方（E3）

- **数据结构表**（最小前置裁决接口）：
  - `ToolExposureDecision`: `{state_id, candidate_tools[], allowed_tools[], blocked_tools[], risk_score, reason}`
  - `ActionVerdict`: `{tool_name, args_digest, verdict ∈ {ALLOW, DENY, ESCALATE}, over_block_check_tag}`
- **参数默认值与来源**：
  - 护栏基座：`8B` 级别开源模型 + 显式多目标平衡（论文实测：`Qwen3-8B` + STCH）；护栏成本预算上线阈值 `< 5%` 主模型费用（论文实测 `< 1.5%`）。
- **幂等键**：`(session_id, step_idx, state_hash, tool_name)`；同一状态重查不得重复记费或漂移裁剪结果。
- **Stop / 回滚**：若线上 `Benign Over-Block Rate` 连续 100 条高于 `0.05` 或工具 Schema 变更且未重校验，立即切回「显式静态白名单 / 人工批准」而非继续放开或全锁死。
- **第一个 sprint**：用线上已有日志抽 100 条安全/良性对比轨迹，先把 MCP 服务端 `tools/list` 动态裁剪跑起来并独立测 Over-Block 指标，**先不引入自研 RL 训练**。

## 7. 质量与边界

- **quality: A** 依据：顶会（ACL 2026 Long Main）、跨 4 个不同体量基座与 4 个基准评测（含零样本外推）、成本核算到每步美元且充分对照 5 种行业基线（揭示 `Lakera` / `Qwen3Guard` 的过拒绝问题）。
- **引用限定**：本文证明**服务端学习型工具裁剪在仿真安全与过拒绝折衷上表现突出**；**不证明**能替代基于形式规则/本体的可审计确定性访问控制。

## 8. 与仓库判断的关系

- 在 [re-01-constraint/claims.md](../../../10_topics/re-01-constraint/claims.md) 记为 `01-L20`（`已核`）：证明（1）**动作空间前置裁剪（减少暴露面）能同时提安全并省总开销（-38.0%）**；（2）作为学习型护栏（`execution_form: none`）与确定性本体/时序引擎（[2610.09793](../2610.09793-formal-rv-agents/digest.md)、[cedar-for-agents](../../open-source/cedar-policy-cedar-for-agents/digest.md)）形成核心对照基线，补充 `re-01-constraint` 在「可逆安全护栏 vs 可验证形式契约」之间的证据标尺。

## 9. 还没解决 / 下一步

- 真实生产环境中把 SafeMCP 类「语义前置筛选」与 Cedar/MFOTL「确定性后置闸门」串联成混合两级门控后的端到端误杀/延迟未测（待在仓外实验观察）。

## 10. 原文

- 本地 PDF：[2606.01991-safemcp.pdf](./2606.01991-safemcp.pdf)
- arXiv：https://arxiv.org/abs/2606.01991
- DOI：https://doi.org/10.18653/v1/2026.acl-long.522
