---
status: draft
updated: 2026-12-17
---

# 2026-12-17 · 渐进披露审计（入口/加载/信息架构）

> 范围：只审**渐进披露与信噪比**——入口、路由、加载集、入口文档里的规则副本与动态快照、子主题 dashboard 预算、层级 README 的角色。不审研究结论与证据等级。
> 方法：两个独立、只读、无本会话上下文的 agent：一个做入口/指令层审计，一个按 9 个只读/修复/入库路径实际走一遍；均只跑 `python3 meta/tools/check_repo.py`，不写文件。基线为 Exit 0 / 0 errors / 0 warnings。

## 发现与修复

| 类别 | 发现 | 处置 |
|---|---|---|
| 读/写前置 | 根 AGENTS 的「全局前置」不区分只读查询与写仓库，查一条 E 也要先过 CHARTER/schema/gates；15 分钟路径与该前置互相打架 | 前置限定为**写仓库**；根 AGENTS 新增「只读查询」路由行；loading 增加读前「停止点」表 |
| 加载契约 | `loading.md` 承诺每份交付物 README 有「加载集」，实际只有目录/阅读顺序；承诺的「digest 即唯一入口」对四条材料卡 lane 不成立 | 契约改指实际表面（README「阅读顺序」+ `01-chapters/02-guide.md`「不要先读」）；逐处区分 `digest`（论文/开源）与 `<stem>.card.md`（材料卡 lane） |
| 过期默认路径 | loading 的反向链把归档计划与旧 E1–E9/H1–H6 当起点；15 分钟路径硬编码「有效主力 E」清单，遗漏 E-33–E-43 等；02/03/01 的节号是搬迁前旧标签 | 改用当前 `01 §6.2 X1–X9`、`03` 边界章与当前节名；删除硬编码有效清单；旧计划只留历史指针，离开默认路径 |
| 闸门漂移 | 来源层门禁卡把「单信号」写成可直接 `admitted (probation)`，与 CHARTER §4.4.3 / §4.2 冲突；gates 的 `admitted` 两条信号无 probation 分支；模板/字段清单漏 `first_admitted` | 门禁卡回到 CHARTER 判据；gates 区分 `admitted` 与 §4.4.3 窄窗；Templates/Schema/README 补 `first_admitted`；`first_admitted` 仅由 decisions 例外登记外推 |
| 权威链 | 三份工位 AGENTS、scope.md 各写了一套裁决顺序（quality 的位置互相矛盾） | 统一为 `CHARTER > meta/schema & meta/rules > 根 AGENTS > 工位 AGENTS`；交付物层再接 `scope.md > 各份 SCOPE`；`quality.md` 明确为评分口径 |
| 入口规则副本 | `00_src/README` 复制完整 G1–G5 表与源台账；`10_topics/README` 复写准入/N-I-S/增长流程；`20_deliverables/README` 复写抽取规则；三份 portal 都可能各自漂移 | 规则副本改为指针；`00_src/README` 删除完整台账与动态计数，单指向 manifest/state；10/20 README 只留本层地图与入口 |
| 入口过期指针 | 根 README 的「最新评分」仍指 2026-11-28；00_src 的 probation 细目缺 3 张工程卡；open-source README 仍写「现有 8 个项目」；ADR 索引摘要停在旧结构；manifest 含字面 `\n` | 更新到 2026-12-17 final review / state/current；删除重复计数；修 open-source 表述、ADR 摘要与 manifest 引用块 |
| dashboard 预算 | 子主题 README 有 3 个超过 process §10 的 60–80 行（91/84/82） | determinism 移除与 mechanism 重复的失效/继承段；representation/lifecycle 收紧，均 ≤80；Check 21 固化，防止回流 |
| 导航定位 | 02 正文所有章节无 `E-xx`，被指错时只能从总账搜；10 README 缺「阅读顺序」 | 02 README 加「证据映射」入口指向 traceability；10 README 补阅读顺序；Check 21 要求四份 README 都有阅读顺序、guide 都有「不要先读/不读」 |

## 机检

- 新增 **Check 21**（`meta/tools/check_repo.py`）：子主题 README ≤ 80 行；四份交付物 README 有 `## 阅读顺序`；对应 `02-guide.md` 有「不要先读」/「不读」；`loading.md` 不把归档当默认加载路径。
- 新增三个 seeded-fault 测试（子主题行数预算、交付物阅读顺序、loading 不引归档），`python3 meta/tools/test_check_repo.py` 11 项通过。

## 未改（边界）

- 不改任何研究判断、E/L/O 编号、证据等级、来源准入结果与 owner 决策。
- 02 的逐章证据映射仍通过 `04-appendices/02-traceability.md`；本轮只在入口加指针，没有把 E 编号塞进正文。
- 归档案卷、旧审计与其他历史文本不改写；`meta/records/` 只追加。
