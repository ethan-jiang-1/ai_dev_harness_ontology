---
status: draft
updated: 2026-12-17
---

# 结构决策（ADR）

> 这里是“为什么长成这样”，不是“现在是什么”。现行规则见 [meta/README](../README.md)，当前状态见 [state](../status/state.md)。

| 编号 | 决策 | 一句话 |
|---|---|---|
| [0001](0001-research-repo-over-code.md) | 以文档为主要交付物，而非代码仓 | 验证性实现放仓库外，靠 `EXP-xxx` 回链 |
| [0002](0002-three-axes.md) | 以派为主轴，时刻与部件作横切索引 | 派是稳定综合单元；时刻不建目录 |
| [0003](0003-subtopics-and-source-types.md) | 子主题第二层，素材类型留在 `00_src/` | 子主题按子机制，不按来源类型；薄页有纪律 |
| [0004](0004-open-source-source-type.md) | 新增第三类源材料 open-source | 不 vendor，pin commit，代码是一手原文 |
| [0005](0005-repo-self-check.md) | 允许 `meta/tools/` 的只读自检 | 文档纪律需要可执行的门，不是代码仓 |
| [0006](0006-execution-form-axis.md) | 增加执行形态轴 | 位置与形态正交；形态不建目录，建横切页 |
| [0007](0007-no-external-asset-gate.md) | 不设外部资产前置 | 删除 D0/试点线；agent 不得自行创造人类前置 |
| [0008](0008-thin-subtopics-merge-audit.md) | 薄子主题合并审计 | 15 个薄页本轮不合并；给出门槛与下轮复核点 |
| [0009](0009-object-layer.md) | 证据对象层（O-xx） | 交付物可引 O 作地址、主句仍落 E；**已接受（方案 A）** |
| [0010](0010-three-layer-information-flow.md) | 三层信息流 | `00_src` 给 Agent 干货、`10_topics` 给 Agent+人判断、`20_deliverables` 给人成品；主路径自包含 |
| [0011](0011-source-standing-and-term-baseline.md) | 源位阶与术语基线 | `normative` 定词、`informative` 佐证；术语定义不许引资料性源 |
| [0012](0012-instruction-layer-single-home.md) | 指令层单一出处与常设修复回路 | AGENTS 唯一任务路由；规则一个家；判断顺流、证据逆流；常设修复回路（计划与底稿家见 0016） |
| [0013](0013-source-whitelist-blacklist.md) | 来源白名单 / 黑名单 | 白名单=admitted 卡不另设文件；黑名单=常设禁引清单，采/引前必查 |
| [0014](0014-deliverable-scope-single-home.md) | 交付物定位单一出处 | 定位权威→各份 `SCOPE.md`，总索引在 meta/deliverables/scope.md；AGENTS/README 是指针；答不了标 gap、不偷换问题 |
| [0015](0015-retire-04-and-renumber-05-to-10.md) | 退役 04，实证份改为 10 系列 | 04 的示例对象过期（教人从第 5 步开始）；判据打捞进 topics/02，35 文件删除；05→10 与 01–03 分架 |
| [0016](0016-unify-meta-structure.md) | 统一 `meta/` 治理结构与工作底稿分家 | 单入口 + `schema.md` + `rules/`/`workflow/` 二分 + 模板收归 `meta/templates/` + 计划与 `_workpapers/` 分家 |
| [0017](0017-deliverable-structural-slimming.md) | 交付物轻量化减脂与零跳号连续编号 | 删除 7 个空壳子目录 README、消解单文件套娃与顶层冲突，四份交付物全层级目录/文件/章标题统一为严格 `01..N` 连续编号，Check 15 机检防旧名回流 |
| [0018](0018-src-epistemic-lanes.md) | `00_src/` 升级为六条认知分流 lane 与统一 `00_src/manifest.md` | 拆解大杂烩 `src/web/` 为 `standards / production / engineering / conferences` 四条独立 lane（与 `papers / open-source` 并列为六条 lane），按认知分工与证据天花板隔离防噪，并增设一线工程博客红牌表 |
| [0019](0019-numbered-pipeline-directories.md) | 三层流水线目录加编号前缀 | `src/` → `00_src/`、`topics/` → `10_topics/`、`deliverables/` → `20_deliverables/`；数字即流水线顺序，内部契约与历史判断不变 |
| [0020](0020-governance-framework-adoption.md) | 借鉴兄弟仓治理框架 | 引入写边界/结论人所有、`meta/records` + decisions、状态分家（current/state/registry/open-items）、六条 `RE-xx` 线与刷新轮、`process/gates` 单一出处；不搬其内容与证据分级 |

**新增 ADR 的判据**：改变目录/层级/字段契约，或引入新的源类型/验证方式。只改内容判断，不写 ADR。
