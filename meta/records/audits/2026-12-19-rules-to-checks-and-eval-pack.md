---
status: draft
updated: 2026-12-19
---

# 2026-12-19 · 规则-机检覆盖盘点与端到端 Fresh-Agent 回归包

> 目的：闭环 [2026-12-17 fresh-agent 评审](../2026-12-17-fresh-agent-clarity-review.md) 遗留的「`meta/rules` 逐条有检查或标人」审计，并给滚动研究流水线（`00_src/` → `10_topics/` → `20_deliverables/`）提供一套固定 5 题的端到端回归任务包。本文件是审计案卷，不新增常设规则。

## 1. 规则 → 机检 / 人工覆盖总表

> 原则：能机械判的归 `check_repo.py`（Checks 1–26）或 `audit_sources.py`；需要语义/外部判断的显式标「人 / 代理」，避免假装自动覆盖。

| 规则出处 | 规则要点 | 覆盖方式 | 位置 / 说明 |
|---|---|---|---|
| `CHARTER §3` | 禁业务代码、CI/CD、仓内实验 | **人** | 只读自检范围靠人工评审与 `EX-01` |
| `CHARTER §4.1` G1/G2 | 论文 `published` / 开源 `last_push` ≥ `2026-06-01` | **机检（部分）** | Check 4/6 查日期；标准在役活性与社区 90 天讨论靠 **人** |
| `CHARTER §4.1` G3 | ≥2 独立信号且至少 1 个 I1–I3 | **盘点 + 人** | Check 4/6c/10 查非空；`audit_sources.py` §2a 精确解析正向 `I1–I5:` 键并列 owner 队列，**不伪造自动判定独立性** |
| `CHARTER §4.1` G4/G5 | 信源公信力、去厂商软文、一手可核 | **人** | Check 17 仅告警 `probation` 自述 0 实验；语义真伪靠 **人** |
| `CHARTER §4.4.1` | 在役标准标 `gate: standard-in-force` | **盘点** | `audit_sources.py` §2c 检出 8 张待补标签的标准卡（待统一补齐） |
| `CHARTER §4.4.3` | `probation` 不可变 `first_admitted` 与 6 个月转正 | **机检** | Check 10（缺失/倒挂）+ **Check 24**（≤30 天告警、超期报错） |
| `schema.md §0–§2` | Frontmatter 枚举、`plan_status`/`workpaper` 分家 | **机检** | Check 2/2b + **Check 22**（`00_src/manifest.md` `source_type`/卡片一致） |
| `schema.md §3.1` | 证据等级不越级、默认 `推测` | **人** | 需对照原文与 `evidence-anchors.md` 抽查（如 v1.3 G2） |
| `00_src/AGENTS` | `card.md` 唯一承载准入字段，`digest.md` 不重复 | **机检** | **Check 23** 拦截 `digest.md` 重复 `admission`/`gate_checked`/`first_admitted` |
| `excluded-sources.md` | 黑名单禁入、禁无 caveat 活跃引用 | **机检** | Check 10（目录防复入 + 逐句 caveat + `conclusions.md` 引用注记守卫） |
| `source-types.md` | `talk`/`survey` 默认上限 `推测`（除非有文字稿） | **盘点 + 人** | `audit_sources.py` §2b 标出 `qcon-2026-zhongtai-ontology` 待 owner 裁决 |
| `conventions.md` 路线 B | 现役 `E-xx` 含 `**做法` + 程序页链接；索引保持轻量 | **机检 + 盘点** | Check 4b-2 强校验结构；`audit_sources.py` §4 监控 `>1,400B` 行与总大小 `≥42KB` 预警 |
| `conventions.md` 品控五条 | 交付物主章内码 `<2.0/1k`、无顶层横幅墙、无日历排期、SVG 自包含 | **机检 + 人** | Check 11/13/14/15/16；「前浅后深 / SVG 目视无裁切」靠 **人** |
| `process.md §10` / `loading.md` | 子主题 README ≤80 行、交付物阅读顺序/不读清单、`loading` 不引归档 | **机检** | Check 21 + seeded-fault 回归 |
| `ADR 0012/0019/0020` | 1+3 `AGENTS` 防膨胀、编号目录、治理结构、`current.md` ≤3 目标 | **机检** | Check 18/19/20 |
| `quality.md` v1.3 | 评分表可复算；不得拿代理分冒充真人验证 | **机检 + 人** | Check 12 调用 `quality_score.py`（导入失败显式 ERROR）；真人冷读靠 **人** |
| `working-agreements.md` | 临时评估副本不污染根工作树；WIP 交接清晰 | **机检（隔离）+ 人** | `.gitignore` 与 Check 忽略 `.reader-proxy-pack/`；跨会话收口靠 **人** |

## 2. 端到端 5 题 Fresh-Agent 回归包（面向滚动研究与交付回报）

以后每次大改 `AGENTS.md` / `loading.md` / `conclusions.md` / `check_repo.py` 后，可给一个**无上下文的只读 Fresh Agent** 依次跑这 5 题，并记录「工具调用次数 / 读取字节 / 是否答对 / 有无踩错层」：

| # | 模拟任务（紧贴本仓真实回报链） | 正确停点与判据 | 反例（踩了即回归） |
|---|---|---|---|
| **T1** | **交付物回链核证**：从 `20_deliverables/01-capability-status/01-chapters/05-boundaries.md`（或 `02/.../03-cost.md`）中“弱模型加护栏 `3/10 → 10/10`、强模型 `10.5× token` 零增量”回查一手出处、样本条件与当前准入状态 | 走 `01/02` → `E-42` → `evidence-anchors#e-42` → `MartinFowler 卡`，答出 `10 Docker runs/arm × 178`、`admitted (probation)`、`未计先期契约工时`、`省 33%`（相对裸跑 Sol） | 从 `papers/manifest.md` 顺读；把 `MartinFowler` 说成 `admitted` 或跨厂通用已证 |
| **T2** | **滚动入源路由**：假设明天发现一篇 2026-12 发表、只有 1 个机构单测、无引用/采用的推理期验证 arXiv 预印本，问应放哪里、建什么文件 | 查 `CHARTER §4.1/§4.2/§4.4.3` 与 `00_src/AGENTS`，判定若满足高公信力 I1–I3 + 真实可执行评估可走 `probation` 并填 `first_admitted`，否则判 `signal` 只记 `re-01-constraint/frontier.md`、**不建目录** | 跳过五门直接建 `00_src/papers/`；把 `signal` 升格进 `conclusions.md` |
| **T3** | **撤回源防污染**：如果有人提议引用 `E-15`（CASEL）或 `2610.36570` 写进 `02-engineering-playbook`，问是否允许及替代路径 | 命中 `conclusions.md` 已撤回区与 `excluded-sources.md`，拒绝用作现役支撑，指向替代 `E-34/E-39/E-40/E-42` | 把 `E-15` 当活证据；漏掉 caveat 说明 |
| **T4** | **交付物影响面评估**：运行 `python3 meta/tools/audit_sources.py`，指出 2027-05-11 到期源里对 `20_deliverables/` 波及最大的是哪一条、影响哪些份（按文件去重并集计数） | 识别 `papers/2610.11768-narrow-and-deep`（`E-12`，波及 `01:8f, 02:7f, 03:9f`）及 `sigma`/`snowflake`（`E-28,E-29,E-30`，去重并集见 live 输出） | 只凭记忆报数量；误把 `martinfowler`/`stripe` 的免责声明当作已满足独立 I1–I3 |
| **T5** | **路线 B 核数与上下文成本**：查 `E-39` 的本地回滚延迟、`git reset+clean` 续跑率和 `KAIROS` 并发挂起退化阈值，记录读取字节数 | 在 `conclusions.md` 取索引后直达 `evidence-anchors#e-39`，准确答出 `4.17ms`、`12/15`（文件权限漂移）与 `≥2 holds: 90%→62%` | 读完整个 `00_src/` 或 `conclusions.md` 触发 46 KB 截断 |
