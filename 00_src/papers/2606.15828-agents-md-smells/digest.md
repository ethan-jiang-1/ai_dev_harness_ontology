---
status: draft
updated: 2026-11-28
quality: A
enabler: "AI coding agent（Claude Code / Codex / Cursor）在数万个开源仓库普及 AGENTS.md / CLAUDE.md 配置标准，使实证软件工程团队得以大规模挖掘真实仓库指令文件的反模式与腐化分布"
based_on: card.md
claims: [03-L19]
---

# Configuration Smells in AGENTS.md Files：91% 的真实 Coding Agent 配置文件存在异味，62% 把确定性 Lint 规则塞进了被动散文

> **自包含**：原文正文（IEEE SCAM 2026 Research Track，11 页，arXiv `2606.15828v5`）已核，不假设读者读过 `card.md` 或原 PDF。

## 0. 三句话

1. **它问什么**：开源工程团队在为 Claude Code / Codex 等 coding agent 编写 `AGENTS.md` / `CLAUDE.md` 仓库级上下文文件时，真实世界里最常犯哪些结构性错误？
2. **它怎么做**：先综述 14 篇一线工程文档与真实重构 PR 提炼出 6 类配置异味，再构造启发式 + LLM 检测器扫描 **100 个流行开源仓库**，并由作者逐条人工复核四类语义异味的误报与精确率，同时跑 Apriori 共现关联分析。
3. **它发现什么**：**91/100** 个开源仓的配置文件至少存在 1 种异味（仅 9 个完全干净）；最常见的是 **`Lint Leakage`（62 例，人工核验 58/62=93% 精确）**——团队把缩进、行宽、命名等本该交给确定性 Linter/Formatter 执行的约束写进被动 Markdown——其次是 **`Context Bloat`（42 例）**、**`Skill Leakage`（35 例，82% 精确）**、**`Conflicting Instructions`（28 例，57% 精确）**、**`Init Fossilization`（24 例）** 与 **`Blind Reference`（16 例，87% 精确）**。

## 1. 它解决什么问题

在 AI coding agent 工程落地中，行业普遍把 `AGENTS.md` / `CLAUDE.md` 当作「给 Agent 看的仓库宪法」。但本仓核心论断（`P1a` / `E-35` / `E-36`）指出：**被动上下文文档（`execution_form: context`）是弱约束——它既会随篇幅膨胀降低遵循度，也无法替代确定性外部闸门。** 本文提供了来自真实软件工程社区（100 个高星开源项目，如 `google/adk-python`、`quickemu`、`inkline`）的直接实证，证明团队在现实中正大规模把「确定性校验器」和「按需技能」错误地倾倒进常驻上下文文件里。

## 2. 术语

| 术语 | 用大白话说 |
|---|---|
| **Lint Leakage** | 把 Linter/Formatter/类型检查器能 100% 确定执行的风格规则（如 2 空格缩进、80 字符行宽）写进 `AGENTS.md`，浪费上下文窗口又不可靠。 |
| **Context Bloat** | 配置文件严重超长（常驻加载超过 Anthropic 推荐的 ~200 行基线），淹没关键指令并推高每轮 token 成本。 |
| **Skill Leakage** | 把只在特定子任务（如发版、新增驱动、特定脚手架）才用得上的长流程硬塞进全局常驻文件，而非下沉为按需加载的 skill。 |
| **Blind Reference** | 只甩一个外部文档路径/链接却不写“里面有什么、何时去读”，导致 Agent 要么无视、要么盲目全读。 |
| **Init Fossilization** | 用工具自动生成一版初稿后，代码库演进了几十上百个 commit 却再也没更新过 `AGENTS.md`，指令与代码现实彻底脱节。 |
| **Conflicting Instructions** | 同一配置文件内前后规则自相矛盾（常与超长和技能泄露共现）。 |

## 3. 它怎么做

- **阶段 1（异味归纳，§III–IV）**：系统检索并人工编码 14 篇一线实践文章与重构 PR（例如 PR1 将某项目 `AGENTS.md` 从 598 行压减重构），归纳出 6 类配置异味（Table I）。
- **阶段 2（检出与人工核验，§V–VI）**：在 100 个含 `AGENTS.md` 或 `CLAUDE.md` 的流行开源项目上运行检测——`Context Bloat` 与 `Init Fossilization` 用确定性规则（行数/提交历史），其余 4 类用 LLM 启发式初筛并由作者人工复查每条命中计算精确率。
- **阶段 3（共现挖掘，§VII）**：用 Apriori 算法分析哪些异味最常绑在一起出现（Table IV & Fig. 13）。

## 4. 结果：数字与条件

> 以下全部数字核对自原文 Tables I–IV & §VI–VII（pp. 4–9）。

| 异味类型 | 100 个开源仓检出数 | 人工复核误报（FP） | 人工核验精确率 | 典型实例 / 细分分布 |
|---|---:|---:|---:|---|
| **总计（≥1 种异味）** | **91 / 100** | — | — | 仅 9/100 仓库无任何异味 |
| **Lint Leakage** | **62** | 4 | **93%**（58 确认） | 如 `google/adk-python` 把 2 空格缩进、80 字符行宽写进 `AGENTS.md` |
| **Context Bloat** | **42** | —（确定性规则） | — | 14 篇灰文献中 10 篇列为头号反模式（参照 Anthropic 200 行基线） |
| **Skill Leakage** | **35** | 6 | **82%**（29 确认） | Table III 最常泄露技能：Testing(10)、Workflow(8)、Scaffolding(4)、Infrastructure(4)、Architecture(3) |
| **Conflicting Instructions** | **28** | 12 | **57%**（16 确认） | 如 `inkline/inkline` 同文件内前后规则冲突；与 `Skill Leakage` 共现指向 `Context Bloat`（Table IV：`Support=0.06, Conf=0.83`） |
| **Init Fossilization** | **24** | —（Git 历史规则） | — | 初始生成后代码持续演进但配置文件零维护 |
| **Blind Reference** | **16** | 2 | **87%**（14 确认） | 只写路径不写「何时读、读什么」 |

## 5. 这些数字不能说明什么

- **未直接测量“清掉异味后 Agent 任务通过率涨多少”**：本文是实证仓库挖掘与分类研究，证明「真实工程团队普遍在把确定性规则错放进被动上下文文档并任其腐化」，**不直接给出**单条异味的准确率惩罚系数。
- **语义检测器本身有误报 ceiling**：`Conflicting Instructions` 的 LLM 初筛精确率仅 `57%`（12/28 误报），证明即便做配置审计本身也不能无人工复核地盲信单 LLM 裁判（与本仓 `E-38` 同向）。
- **样本为 100 个流行开源仓快照**：不能直接等同于私有企业内部 monorepo 的比例分布。

## 6. 工程上怎么用（本篇主角）

### 6.1 复刻顺序
1. **先把 `Lint Leakage` 全部迁出上下文文件**：凡是 Linter / Formatter / Type-checker / SHACL / Pre-commit Hook 能 100% 确定拦住的规则，一律从 `AGENTS.md` / 系统提示删掉，转入 CI 或确定性动作/输出闸门。
2. **把常驻上下文压在硬上限内（≤200 行）并拆出按需 Skill**：把 Testing / Release / Scaffolding 等场景专属流程下沉为渐进披露的子文档，并在入口处用「什么时候读 + 读什么」替代 `Blind Reference`。
3. **把配置文档纳入变更联动**：代码结构、测试命令或接口变动时在 PR 清单中强制同步检查配置文件，防止 `Init Fossilization`。

### 6.2 成本与使能
| 成本 | 一次性 / 每次 | 量级与来源 |
|---|---|---|
| 清理现有 `AGENTS.md` / `CLAUDE.md`（删 Lint、拆 Skill） | 一次性 | 约 0.5–1 人日（工程估算，原文 PR1 展示从 598 行精简重构） |
| 持续防化石化检查 | 每次架构/工具链变更 | 接入 PR 模板或确定性行数/断链检查（零额外推理费） |

### 6.3 何时用 / 何时别用
| 条件 | 用（配置异味治理） | 别用（改走确定性闸门） |
|---|---|---|
| 维护跨会话、多贡献者的仓库级 Agent 规范文件 | ✓ 按 6 类异味清单做门禁与精简 | — |
| 需要强保证格式、类型、权限或安全边界不被突破 | — | ✗ 别往 `AGENTS.md` 加粗叹号，直接写进 Linter / Cedar / SHACL 确定性传感器 |

### 6.4 照做会踩的 3 个坑 + 检测信号
| 坑 | 检测信号 | 怎么绕 |
|---|---|---|
| 靠 `AGENTS.md` 写代码风格与安全禁令 | 文件破 300+ 行、Agent 仍反复违规 | 把全部可机检规则下沉到确定性传感器/钩子，文档只保留「非显而易见的项目暗坑」 |
| 用自动脚本生成一次再也不管 | 代码库提交 50+ 次而配置文件 `git log` 停在首次提交 | 在 PR 门禁中对关键目录变动触发配置同步提醒 |
| 盲目拆分文档却只留裸链接 | Agent 频繁漏读子文档或一次性全量加载爆窗 | 每条指针写明触发条件（「改 X 时读 Y」） |

### 6.5 工程配方
- **硬门禁清单**：① 常驻文件行数 ≤200 行（对齐 Anthropic Claude Code `MEMORY.md` 200 行/25KB 上限）；② 零代码风格/缩进/格式化条文（由 Linter 承接）；③ 每条外部路径必带 1 句触发场景；④ 每季对照 `git log` 排查 `Init Fossilization`。

## 7. 质量与边界
- **quality: A**（IEEE SCAM 2026 同行评审 Research Track + 知名实证 SE 团队 UFMG Marco Tulio Valente + 100 个真实高星开源仓 + 人工逐条核验精确率 + 公开 Zenodo 数据包）。

## 8. 与仓库判断的关系
- 写入 `10_topics/re-03-knowledge/claims.md`（`03-L19`）并共同撑起 **`E-42`**：从真实开源 coding agent 生态直接印证了本仓 `P1a`（确定性约束不应留在被动上下文散文里）与 `E-36` / `E-43`（常驻上下文膨胀必然导致遵循衰减与规则冲突）。

## 9. 还没解决 / 下一步
- 量化逐项消除 6 类异味在受控 SWE 基准上对 token 消耗、首次通过率与合规率的因果净收益。

## 10. 原文
- 本地 PDF：[2606.15828-agents-md-smells.pdf](./2606.15828-agents-md-smells.pdf)
- arXiv：https://arxiv.org/abs/2606.15828
- 复现数据：https://doi.org/10.5281/zenodo.20600327
