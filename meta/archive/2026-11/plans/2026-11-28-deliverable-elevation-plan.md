---
plan_status: completed
updated: 2026-11-28
scope: deliverables/01–03 + 10 + START 提质、治理/机检升级、ADR 0017 零跳号连续编号与机制 SVG 建设
---

# 交付物提质与结构优化推进计划（Phase 0–3 · 已收口归档）

> **立项依据**：在完成 Wave-1/Wave-2 高影响补源（`E-33..E-41`、25 论文、17 开源）后，系统解决下游交付物「补丁横幅叠僵尸正文、Wave-2 顺流断裂、12–15× 内码墙、7/10 SVG 过期、空壳微文件与跳号目录、保姆日历排期」六大结构性病灶，把 `START / 01 / 02 / 03` 阅读与工程评审质量拉齐至仓内标杆 `10-production-landscape`。
> **绝对红线**：严守 [CHARTER.md](../../../../CHARTER.md)（不写可执行软件/脚本；规格片段一律标 `示例/未测`）、[ADR 0010](../../../../adr/0010-three-layer-information-flow.md)（判断顺流而下、只抽不增）、[ADR 0015](../../../../adr/0015-retire-04-and-renumber-05-to-10.md)（不污染 `10` 实证纯度、不复活 `04`、保留 `02` 附录 D §10 打捞契约）与 [ADR 0007](../../../../adr/0007-no-external-asset-gate.md)（无外部签核阻塞门）。

## 执行阶段（全部完成 · 2026-11-28 收口）

### Phase 0｜止血与真相归位（已完成）
- [x] 修正 3 处无源 `84.4% vs 48.6%` D2 错数，回写为 `E-36` / `2610.20959` 真实 `+S+C` 实测（全仓 `grep` 0 命中）。
- [x] 归档 Wave-2 计划释放 `active ≤ 1` 槽位；刷新 `meta/status/state.md` 全部 7 处漂移（含校正 `probation` 为 `10 论文 + 4 web + 1 开源`、`L=113`、`01/02/10` 计数）。
- [x] 同步上游 `10_topics/06-measure/metrics/coverage.md` 与 `10_topics/objects.md`（+27 硬对象至 `121`）；清除 `10_topics/conclusions.md` 旧 `04/05`、`02/04-approach.md` 同页矛盾、全仓 `R9（设计）` 与 `START.md` 止血。

### Phase 1｜治理口径、评分卡 v1.3、只读机检 Checks 11–15 与 ADR 0017（已完成）
- [x] 在 `meta/rules/conventions.md` 写入「交付物内容品控五条」并在 `20_deliverables/README.md` 加指针。
- [x] `meta/deliverables/quality.md` 升至 `v1.3`（minor，不动 12 维/权重/5 门槛骨架，补齐反脱牙、正式非可执行规格、零顶层免责墙、内码 `<2/1k`、机制 SVG 与 G5 禁补丁叠僵尸）。
- [x] `meta/tools/check_repo.py` 扩展纯标准库只读 **Checks 11–15**（SVG XML/引用/时效、`state.md` 全字段含 `probation`/`L`、补丁腐化与跨份同步、双口径内码与内容卫生报告、交付物全层级 `01..N` 连续编号硬校验）。
- [x] 落地 [ADR 0017](../../../../adr/0017-deliverable-structural-slimming.md)：删除 7 个微壳目录 README、消解 `01/03-capabilities/` 套娃、将四份交付物内部重构为全层级零跳号 `01..N` 连续编号（正文 `01-chapters/`、查阅参考独立成夹、`02-recipes/01..07` 自解释编号、`10` 连续 `01..11`），全仓同步 114 个 Markdown 链接。

### Phase 2｜单一旗舰标杆重做（已完成）
- [x] 换血重写 `02` 约束配方章（`04-constraint-r06-r08-r09.md`），压 POLAR 为历史脚注，配正式 `.cedar` / JSON / MFOTL 契约（标 `示例/未测`）。
- [x] 换血重写 `02` 判定配方章（`03-judgment-r04-r05.md`），压 OA-RAG 为历史脚注，配正式 W3C SHACL `.ttl` / Typed DAG JSON / 三态报告 JSON（标 `示例/未测`）。
- [x] 重建 `02/04-appendices/04-artifact-pack.md` 为「2026 现役机理契约包」（原样保留 ADR 0015 打捞的 §10 访问控制链清单与门槛）。
- [x] 绘制并嵌入 **4 张高密度机制 SVG**（`constraint-defense-in-depth.svg`、`silent-fail-open-traps.svg`、`context-vs-compaction-tension.svg`、`evidence-dag-vs-self-report.svg`）。

### Phase 3｜按读者主路径全仓顺流推广与复评（已完成）
- [x] 重铸 `START.md`（零内码墙）并重绘 `20_deliverables/_figures/three-layers.svg`（双视角纳入 `10-production-landscape` 与 `01..N` 契约）。
- [x] 全量升级 `03-mechanism-reference`（Wave-2 `E-37..E-41` 全量注入 7 张位置卡 + 横切页 + 台账，消除 `05-action.md` 补丁腐化，补画 `constraint-spectrum-matrix.svg` 并重绘 `03-six-positions.svg`，主章内码 `8.45→0.74/1k`）。
- [x] 全量推广标杆至 `02-engineering-playbook` 其余章节（`01-overview`/`02-guide`/`03-map`/`04-approach`/`05-boundaries`/`06-acceptance`、`01-readiness-r00`/`02-knowledge-r01-r03`〔补 `Same Context` 停查警告、`IndusSpec-KG` 边界并**关闭 D4 R3 extractor 正式契约**〕/`05-state-r07`/`06-offline`/`07-regulated`、`03-operations/` 接入 `AgentDebugX` 19 类长轨归因并清零日历盒、`01-interfaces.md` 与 `03-case.md` 重写，重绘 `02-recipes-map.svg`，主章内码 `8.28→1.74/1k`）。
- [x] 全量升级 `01-capability-status`（拆清 `03-map.md` 16 块 `>` 墙、换血 `04-capabilities.md` §3.6、重绘 `01-capability-map.svg`，主章内码 `13.98→0.53/1k`）。
- [x] 轻度打磨 `10-production-landscape`（严守实证纯度：重绘 `10-map.svg`/`evidence-ledger.svg`/`cost-anchors.svg` 至 8 条 A 类与五类价 + 两条客户投入、`06-okf-wiki.md` 补取自 SPEC v0.2 极简示范、`09-decision.md` 去「90 天」框保留四数与停线）。
- [x] 跑通 `check_repo.py`（Checks 1–15 **0 errors / 0 warnings**），按 `quality.md` v1.3 完成全量复评落 [2026-11-28-quality-review.md](../../../../20_deliverables/_workpapers/2026-11-28-quality-review.md)，收口归档本计划。

## 收口验收结果
1. `python3 meta/tools/check_repo.py` 退出码 `0`（**0 errors，0 warnings**）。
2. 主章散文内码密度全线压至 `< 2.0/1k`：`01=0.53/1k`、`02=1.74/1k`、`03=0.74/1k`、`10=0.55/1k`。
3. v1.3 复评五条硬门槛（G1–G5）全过、D2 12 项回查 12/12 吻合（0 红旗）；分数：`02=87.8`、`01=86.4`、`03=84.8`；`10=91.0`（单独评表）。
