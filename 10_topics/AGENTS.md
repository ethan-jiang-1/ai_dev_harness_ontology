---
updated: 2026-11-28
---

# 10_topics/AGENTS.md — 判断层综合、归派与升级门禁

> **裁决顺序（[ADR 0012](../meta/adr/0012-instruction-layer-single-home.md)）**：[CHARTER](../CHARTER.md) > [meta/schema](../meta/schema.md) / [conventions](../meta/rules/conventions.md) > 根目录 [AGENTS.md](../AGENTS.md) > 本页 > 各派与子主题 README。本页是进入 `10_topics/` 写入判断时的**薄门禁卡**，不复制上游规则表与动态计数。
> **结构主键**：六派 = `RE-01..RE-06`；目录 `10_topics/re-NN-<派>/`；索引 [registry](../meta/status/registry.md)。新开线按 [process](../meta/rules/process.md) 走 ADR + registry。
> **改判边界**：改已有 E/L 的方向/证据等级或撤回按根 AGENTS §2 归 owner；本页的 L→E 是证据/结构升格，按路线 B 的证据门槛执行。

## 1. 什么叫「合格判断」（干货三本质 + 长期质量三测试）

`10_topics/` 是「Agent + 人的判断台」，不是摘要合集。任何进入 `claims.md`（`L-xx`）或 `conclusions.md`（`E-xx`）的判断，必须同时满足（细则见 [conventions §干货](../meta/rules/conventions.md#干货一条知识成不成入仓闸)）：

- **干货三本质**：① 有人真做成了（非空泛建议）；② 做法可被另一团队照着重做（带参数/取舍/绕坑）；③ 回答「本体 + LLM 落地」特有的坎。
- **长期质量三测试**：① **可重复**（不靠个人手感）；② **自带检测**（有闸门/三态/负控制）；③ **抗腐化**（写清失效边界与重测条件，不绑死单模型快照）。一次性调参技巧只记候选，不升 E。
- **四类伪判断即刻拒收**：状态/待办伪装成判断（去 `frontier.md` 标缺口）；纯框架命名冒充发现；无信息量的关系陈述（「A 与 B 不矛盾」）；恒真的空洞否定句或自我加冕。

## 2. 归派边界与 N / I / S 三层严隔离

- **归派三问（4+1+1）**：`01-04` 问介入时刻（约束/判定/知识/状态），`05` 问本体来源与演化，`06` 问测量尺子与可行性；底座放 `00-harness/`。跨派按**主效应**归派并标双重身份；子主题一律按**子机制**命名，不按素材类型分目录（[ADR 0003](../meta/adr/0003-subtopics-and-source-types.md)），原始 PDF/网页不进 `10_topics/`。
- **N 规范层（[trunk.md](./trunk.md)）**：只定词与合格性，**绝不拿标准证效果**；无 N 锚的工作词一律标 `local` 并首现解释。
- **I 资料层**：论文/开源一律引 `00_src/.../digest.md`（不引 `card.md` 当内容）；材料卡四条 lane 引 `.card.md`。反例与正例同权，冲突保留在 `C-xx` 不做虚假平均。
- **S 线索层**：未过准入的 `signal` 锁死在对应派 `frontier.md` 候选队列，**绝不进入 `claims.md`、`conclusions.md`、派 README 或交付物**。

## 3. `L → E` 升级、路线 B 与撤源连坐纪律

1. **先派内后跨派**：改一个派先写本派 `sources.md` 与 `claims.md`（`L-xx`）；仅当跨派成立或需供 `20_deliverables/` 抽取时才升格进 [conclusions.md](./conclusions.md)（`E-xx`）。
2. **严守路线 B（E 窄表 + 做法下沉）**：每条现役 `E-xx` 必须配**一句「做法」+ 指向对应 `mechanism.md` 的链接**；分步参数/停线/回滚写进 `mechanism.md`，不把 E 表撑胖。
3. **等级对档与诚实标注**：每条判断必标证据等级（`已证 / 已核 / 推测 / 存疑`，未标按 `推测`）；`probation` 源必须显式保留限定；结论强度不得超过最弱承重源。
4. **撤源连坐**：上游清退某源后，**必须同步将受影响 `L-xx` / `E-xx` / `O-xx` 标为 `withdrawn` 留痕，并连带清零本派 `README.md`、`findings.md`、子主题页与 `THESIS.md` 里的旧「已核」**，严禁只撤源头不改中游或偷偷换锚。

## 4. 改完 `10_topics/` 必做的四步收口

1. **自问变化**：若没有改变任何判断，只更新 `sources.md`；若改变判断，同步更新受影响横切五件套：[conclusions.md](./conclusions.md)、[evidence-anchors.md](./evidence-anchors.md)、[objects.md](./objects.md)、[execution-forms.md](./execution-forms.md)、[seams.md](./seams.md) 及 [THESIS.md](../THESIS.md)。
2. **禁止动态计数扩散**：不在 `10_topics/README.md` 或派 README 硬编码易漂移的全仓总数（总数唯一权威在 [state.md](../meta/status/state.md)）。
3. **顺流通知下游**：若活跃 `E-xx` 发生实质修订或撤回，按根 [AGENTS.md](../AGENTS.md) 修复回路同步回写 `20_deliverables/`。
4. **门禁验证**：运行 `python3 meta/tools/check_repo.py`，达到 **Exit 0（0 errors / 0 warnings）** 方可收口。
