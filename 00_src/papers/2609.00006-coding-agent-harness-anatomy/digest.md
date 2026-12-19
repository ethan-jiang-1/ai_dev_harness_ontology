---
status: draft
updated: 2026-12-19
quality: B
enabler: "需要多家头部厂商与开源社区在 2026 上半年同时成熟并公开大量 TS/Rust/Python 编码代理运行时源码（合计约 400 万行）以及跨季度可重钉（re-pin）的快照版本，使得首次跨 11 套生产 harness 的源码级横向解剖与 90 天演进 diff 成为可能。"
based_on: card.md
claims: [P1c, P2, E-42]
---

# 11 个编码 Agent 运行时源码解剖：0/11 用向量检索代码、0/11 用通用框架、SKILL.md 反超 MCP

> **自包含**：不假设读者读过论文或 `card.md`。以下事实核对自 arXiv `2609.00006v1`（2026-07-15，83 页，OpenAlex 37 次引用）。**重要限定**：`Claude Code` 的表格单元来自流传的 2026-03 源码快照，并非官方开源发布；其余 10 系统与 `Omnigent` 来自公开仓库。

## 0. 三句话

1. **它问什么**：2026 年上半年爆发的真实生产编码 agent harness（约 400 万行源码），内部究竟长什么样、靠什么实现可靠性和扩展性、以及一个季度内它们正在往哪收敛？
2. **它怎么做**：钉住 2026-07 版本对 11 套系统（`Claude Code`、`Codex CLI`、`Gemini CLI`、`Mistral Vibe`、`OpenHands`、`Aider`、`Mini-SWE-Agent`、`Hermes`、`Pi`、`OpenCode`、`OpenClaw`）+ 元 harness `Omnigent` 做 7 子系统源码解剖，并对其中 8 套与 2026-04 快照做 90 天纵向 diff。
3. **它发现什么**：**0/11** 引入通用 agent 框架（LangChain/LangGraph/AutoGen 等），**0/11** 用向量嵌入检索代码（清一色手写异步循环 + `ripgrep`/`tree-sitter`/glob/自动发现 Markdown）；**`SKILL.md` 采纳率（9/11）反超 `MCP`（8/11）**；行为策略正从 prompt 散文迁移进结构化配置，且外层验证循环（`verify-on-stop` / `/goal`）开始与内层 harness 解耦。

## 1. 它解决什么问题

此前关于 agent harness 的公开资料要么只报 SWE-bench 总分不看架构，要么只写概念分类不看真实代码，要么漏掉最定义边界的 4 套厂商原生运行时。工程团队在选型时因此常把"是否用了 LangGraph"或"有没有接向量库"当成熟度标志，却没看见一线生产运行时其实走向了相反的极简确定性工程。

## 2. 术语

| 术语 | 用大白话说 |
|---|---|
| `loop engineering`（外层循环） | 在内层动作-观测 harness 外再包一层自动触发、验证与重跑循环（如 `verify-on-stop` 否决过早退出、`/goal` 用裁判重发指令） |
| `lineage compaction` | `Hermes` 等使用的摘要压缩策略：按阈值触发（如上下文 `50%` 减 max-tokens、最低 `64K`）、保护前 3 条消息与尾部预算、保留迭代摘要上限（`min(5%, 12K)`） |
| `syntax-aware command permissioning` | 解析命令 AST/语法树再做权限判定（`OpenCode`），替代脆弱的字符串正则 |
| `SKILL.md` | 声明式可扩展技能包格式（含注册表、信任分级与代理自创技能雏形），在 11 套系统里采纳率高于 MCP |
| `ACP`（Agent Client Protocol） | 从「编辑器接入协议」演化出第三种角色：**harness hosting**（如 `OpenHands` 把 `Claude Code`/`Codex`/`Gemini CLI` 当可替换后端托管） |
| `harness mimicry` | 生态收敛成直接模仿（如 `Codex` 照搬 `Claude Code` hook 词汇表并自带会话/配置导入器，`OpenHands` 读其插件格式） |

## 3. 它怎么做

- **11 + 1 语料（Table 4，pp. 11–12）**：
  - 厂商原生：`Claude Code`（TS, 43 工具, March-2026 快照）、`Codex CLI`（Rust, 25–30 工具, 三 OS 原生沙盒, V8 代码化工具调用）、`Gemini CLI`（TS, 35+ 工具, 三 OS 沙盒, 唯一 A2A server）、`Mistral Vibe`（Python, 12+ 工具, 中间件管道）。
  - 开源代表：`OpenHands`（事件溯源 SDK + 托管竞品 harness）、`Aider`（13 种多态编辑格式 + 唯一排序 repo map）、`Mini-SWE-Agent`（100 行研究底线）、`Hermes`（69 工具, 自改进技能循环 + lineage compaction + `verify-on-stop`）、`Pi`（微核 + 会话树版本控制）、`OpenCode`（C/S 架构 + 语法感知命令授权）、`OpenClaw`（109+ 工具, 多通道网关 + 回复前 Active-Memory 子代理）。
  - 对比元 harness：`Omnigent`（Databricks，跨厂商 harness 编排层）。
- **分析产出**：13 条跨系统观察（Observations）、29 个重复设计模式、18 条设计建议、90 行最小可用脚手架与 2026-04→07 季度纵向 diff。
- **具体例子（行为外移）**：不是在 system prompt 里劝模型"别忘跑测试"，而是在 `Hermes` 里写死 `verify-on-stop` 钩子——内循环试图 exit 时由确定性外层检查否决退出并回灌失败信息。

## 4. 结果：数字与条件

| 数字 | 条件（语料 / 章节） | 它意味着什么 |
|---|---|---|
| **`0 / 11` 引入通用 agentic 框架** | 约 400 万行 Python/TS/Rust（摘要 & §14）；连 `Gemini CLI` 都不用 Google 自家框架 | 生产编码运行时高度偏好**手写轻量异步循环**，避免框架抽象层泄漏 |
| **`0 / 11` 用向量嵌入做代码检索** | 同上 11 系统（摘要 & §9）；统一依赖 `ripgrep`、`tree-sitter`、`glob` 与自动发现 Markdown | 确定性结构检索彻底主导真实编码运行时；向量索引不是编码场景默认解 |
| **`SKILL.md` `9 / 11` vs `MCP` `8 / 11`** | Observation 8（§12/§13） | 轻量化文件级技能规范已反超 MCP 协议成为最普遍的扩展面 |
| **`ACP` 出现在 `6 / 11` 系统** | 摘要 & Table 14 | 协议出现三角色分化：向外（编辑器集成 / A2A mesh）+ 向内（`OpenHands` 托管它家 harness） |
| **代码规模跨 3 个数量级但循环复杂度不预测基准分** | Observation 1（§6）：`Mini-SWE-Agent` ~100 行 vs `OpenHands`/`Codex` 十万行级 | 大量代码花在**非准确率维度**（安全、OS 沙盒、UX、传输层——如 `OpenCode` 约 3/5 非测试源码在 UI/客户端） |
| **策略从 prompt 散文迁入结构化配置** | 2026-04 → 2026-07 季度 diff（§14.5，8 套重钉系统） | 与本仓 `P1a/E-35` 同向：工程界在 90 天内用脚投票把约束搬出 prompt |
| **持续记忆取代压缩成上下文前沿** | Observation 5（§9）：`Codex` 代理维护跨会话记忆、`OpenClaw` 前置 Active-Memory 子代理 | 单纯窗口压缩已触顶（详见 `2612.29384` 自诱活锁与 `2610.36114` 管线截断） |

## 5. 这些数字不能说明什么

- **不是性能/准确率基准实验**：论文没有在统一任务集上控变量跑出 11 套系统的通过率对比；"循环复杂度不预测基准分"是对照公开报告的定性观察（Observation 1）。
- **`Claude Code` 快照非官方开源**：其表格项反映 2026-03 流传快照，可能与 2026-07 发行版（`2.1.206`）存在差异，引用具体实现细节必须注明此限定。
- **不涵盖本体/语义层引擎**：语料全是通用 coding agent harness，没有任何一套内置 OWL/SHACL/RDF 推理器——这恰恰是本仓 `open-source/`（17 个语义/策略库）的互补镜像。
- **单季度 diff 时间仍短**：90 天演进足以看到收敛与模仿（`harness mimicry`），不足以预测长期平台格局与元 harness 经济学。

## 6. 工程上怎么用（本篇主角）

### 6.1 复刻顺序（第一步做什么）

1. **核心循环手写，别急着套重型框架**：先用 100 行级异步 `while` 循环（模型→工具→观测）跑通端到端，再按真实故障逐个补子系统。
2. **代码/知识检索先用确定性工具**：`ripgrep` + `tree-sitter`/AST + `glob` + 约定路径 Markdown（如 `AGENTS.md` / `SKILL.md`），有实测召回瓶颈再考虑嵌入检索。
3. **约束搬出 prompt，补两层确定性门**：① `syntax-aware` 命令授权（parse 命令结构而非正则匹配字符串）；② `verify-on-stop` 退出拦截钩子，没过验证不许停机报完成。

### 6.2 成本与使能

| 成本 | 一次性/每次 | 量级与来源（论文实测 / 工程提议 / 推测） |
|---|---|---|
| OS 级原生沙盒开发 | 一次性 | 语料中最昂贵的代码模块之一（Observation 6，属架构选择而非规模必然） |
| UI / 传输 / 生态兼容层 | 持续维护 | 占 `OpenCode` 非测试源码约 `3/5`（论文源码观测） |
| 外层验证循环 (`verify-on-stop`) | 每次收口 | 仅在退出时触发确定性脚本或裁判，避免每步燃烧 token（工程提议，呼应 MartinFowler `E-42`） |

**为什么以前不行、现在行**：
- 能力阈值：模型能可靠遵循 `SKILL.md` 声明格式与结构化 tool schema，不再依赖框架级繁琐解析器；
- 成本/工具/标准：2026 年上半年同时出现 `SKILL.md`、`MCP`、`ACP` 事实标准收敛，以及 Rust/TS 原生跨平台沙盒（3 OS），使「不套通用框架却直接接多生态」首次低成本可行。

### 6.3 何时用 / 何时别用

| 条件 | 用 | 别用 |
|---|---|---|
| 自建垂直 coding / repo agent harness | 手写极简循环 + 确定性检索 + `SKILL.md` | 上来就叠重型通用框架 + 代码向量库 |
| 控制高风险 shell / 工具动作 | 语法感知命令权限解析 + 可选 OS 沙盒 | 单靠 system prompt 叮嘱或脆弱正则黑名单 |
| 要让多个异构 agent 复用同一套能力包 | `SKILL.md`（9/11 通用）+ 必要时 `MCP` | 绑死单一厂商专有插件格式（除非兼容行业主流 hook 词表） |

### 6.4 照做会踩的 3 个坑 + 检测信号

| 坑 | 检测信号 | 怎么绕 |
|---|---|---|
| 在长程运行中只靠固定阈值压缩摘要 | 触发压缩后反复重读旧文件、出现空转循环（呼应 `2612.29384`） | 上限保护（如 `Hermes` 保护前 3 条 + 尾部预算 + 摘要上限 `min(5%, 12K)`），并把跨会话状态移出对话历史 |
| 把框架复杂度错当工程成熟度 | 大量代码在适配器/抽象层，出错时难以定位到底哪行改了 prompt 或截断了工具输出 | 保持内循环可一眼通读，外层策略走结构化配置与可审计事件日志 |
| 扩展协议盲目只押 MCP | 需要给非开发/轻量脚本挂载可复用工作流时 schema 维护过重 | 能力规范与领域步骤优先落 `SKILL.md`，需要动态远程工具/权限代理再上 `MCP` |

### 6.5 工程配方（E3）

- **数据结构表**：7 子系统最小契约——`loop_state{turn, messages, stop_veto}`、`tool_registry{name, schema, perm_policy}`、`context_policy{compact_trigger, protected_head, summary_cap}`、`permission_ast{cmd_tokens, allow_rules, deny_rules}`、`skill_manifest{name, triggers, trusted_tier}`、`event_log{seq, kind, payload}`、`acp_role{none|client|server}`。
- **参数默认值与来源**：`lineage compaction` 触发阈值 `50%` 上下文（下限 `64K`）、保留头 `3` 条、摘要帽 `min(5%, 12K)`（`论文源码观测`，来自 `Hermes`）；最小循环 `~90–100` 行（`Mini-SWE-Agent` & Listing 3）。
- **幂等键**：`(session_id, event_seq)`（事件溯源追加写模式，参照 `OpenHands` `EventLog`）。
- **stop condition / 回滚**：`verify-on-stop` 钩子连续否决退出超过预算（如 `N=3`，`工程提议`）或出现重复无效工具调用时强制转交人工，不无限自旋。
- **第一个 2 周 sprint**：搭建 100 行手写循环 + `ripgrep`/`glob` 工具 + 1 个 `SKILL.md` + 1 条 `verify-on-stop` 确定性测试钩子；出口判据：零框架依赖跑通 10 个真实仓内小任务且所有退出经过钩子记录。

## 7. 质量与边界

- **证据类型**：多系统源码级实证解剖 + 季度纵向 diff（`I2 + I4(37 cites)`）。
- **强项**：覆盖全生态 11 套一线系统（~400 万行代码）+ `Omnigent`，有可控 90 天纵向重钉对比；**完全打破「向量检索/通用框架是标配」的业界迷思**。
- **主要威胁**：`Claude Code` 用流传快照（非官方开源）；**无**统一同基准任务准确率对照；属架构观测而非本体执行实验（`quality: B`）。
- **`quality` 理由**：`B`——大规模一手源码实读与纵向 diff 扎实，但缺乏统一受控任务基准与官方 Claude Code 版本验证。
- **引用时必须带上的限定**：引用 `Claude Code` 项须注「2026-03 流传快照」；不能把「0/11 用向量检索代码」外推成「非代码/长程企业知识库也不用向量」。

## 8. 与仓库判断的关系

- **强补强 `P1c / P2 / RQ5`**：填补仓内此前「只有 17 个语义/策略库、没有主流 coding agent 运行时源码参照」的最大空白；`0/11` 向量检索代码 + `0/11` 通用框架直接给 `RQ5`（何时 grep+BM25 足够）提供重量级生态反证。
- **暴露本仓 4 个待纳入视野的新子机制**：① `loop engineering` 外层 `verify-on-stop` 守卫；② `syntax-aware` 命令授权；③ `SKILL.md`（9/11）技能载体及其供应链安全面；④ `ACP` 三角色与 `Omnigent` 元 harness。
- **同向呼应 `E-35 / E-42`**：90 天 diff 证实策略正集体迁出 prompt 散文进入配置层。

## 9. 还没解决 / 下一步

- 缺少「同一套本体/语义层挂进上述 11 套编码 harness 时，`SKILL.md` vs `MCP` vs `AGENTS.md` 各自收益与漂移成本」的受控对比。
- 后续季度需跟进 `lineage compaction` 与 `2612.29384` 自诱活锁的交叉缓解效果，以及 `SKILL.md` 信任分级与供应链安全（呼应 `2608.06984 HarnessSafe`）。

## 10. 原文

- arXiv：https://arxiv.org/abs/2609.00006（v1, 2026-07-15）
