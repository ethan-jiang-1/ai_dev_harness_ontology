# 本轮变更（changes）

## 改了哪些判断/页面

| 位置 | 改前 | 改后 | 依据（本轮 evidence） |
|---|---|---|---|
| 3 张 engineering 卡 `admission` | `admitted` | `admitted (probation)` | G3 只到单信号；Q3 单信号诚实标 probation |
| 3 张 engineering 卡 `first_admitted` | 无 | `2026-11-28` | 卡片首次入库日；6 个月到 2027-05-28 |
| 3 张 engineering 卡 `impact_evidence` | 原 I2/I3/I4 标注 | 写明同机构/自产信号不计、独立信号不足 | 本轮 G3 复核 |
| 15 张 probation 卡 `first_admitted` | 仅 `gate_checked` | 按 2026-11-11/14/28/29 首次准入分组写入 | 清单/审计/账本历史；D-04 |
| `00_src/manifest.md` / `meta/status/state.md` / `current.md` | engineering 计入 admitted；probation 15 | engineering 3 张计入 probation；probation 18；材料卡 14 admitted +7 probation | 本轮重裁 |
| `10_topics/conclusions.md` E-42/E-43 与 L 行 | 工程卡 `admitted` | `admitted (probation)` + 窄限定 | 本轮重裁；E 方向未改 |
| 03 证据台账 E-42/E-43 / 02 成本段 | 未写工程卡 probation / 只写部分 | 加来源准入限定 | 不让交付物看起来比源更硬 |
| `meta/schema.md` | 无 `first_admitted` | 新增 probation 卡必填字段与定义 | D-04/D9 可审计 |

## 没改什么 / 为什么

- 不改 E-42 / E-43 的方向与 grade；多源与多论文仍支撑原判断，只把工程卡降为 probation 并保留限定。
- 不引入新源；三张工程卡仍具 Genes 级一手实测，只是未达到 G3 的第二个独立信号。
- 不补外部真人/客户验证；不伪造 adoption。

## 收口

- [x] `claims.md` / 子主题 / `conclusions` / 交付物同步（按影响范围）
- [x] `sources.md` 与卡片回改
- [x] `meta/status/state.md` / `current.md` / `state-log.md` 同步（需要时；registry 仅在线映射变更时改）
- [x] 轮目录转只读；下一次复核/触发条件：2027-05-28 前补第二独立信号；或新材料推翻 G3
- [x] `python3 meta/tools/check_repo.py` → 0 errors / 0 warnings
