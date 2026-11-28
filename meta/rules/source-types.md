# 素材类型与证据天花板

`source_type` 表示**素材是什么**；`provenance` 表示**读到什么程度**。两者正交，不能用一个 `status` 代替。

| source_type | 例子 | 能支撑的最高等级 | 备注 |
|---|---|---|---|
| `paper` | 顶会/期刊论文 | `已核` | 读摘要或正文 |
| `preprint` | arXiv / SSRN | `已核` | 注意版本；优先最新版 |
| `standard` | 法规、标准、W3C 规范 | `已核`（规范要求） | 条款可直接引 |
| `open-source` | 可读代码的真实项目 | `已核`（commit + 文件/符号定位） | `已证` 需 `EXP-xxx` 在仓库外复现；README/star 不支撑结论 |
| `blog` | 工程博客、公众号 | `已核`仅限「作者报告了 X」 | 一般性结论默认 `推测` |
| `engineering` | 内部复盘、事故报告 | 同上 | 一手观察，但不可复现 |
| `talk` | 演讲、幻灯片 | `推测` | 除非有完整文字稿 |
| `survey` | 综述、二手介绍 | `推测` / 转述 | 只作索引，不当论文结论 |

## 三条规则

1. **博客不是论文，防噪靠二维门。** 一线 AI coding agent / harness 工程团体与高信誉技术 KOL 的一手深度文章/复盘，只有在过 [CHARTER §4.4 第 4 项](../../CHARTER.md#44-四个窄例外二维防噪门信源公信力--硬证据载体)（带可核代码/基准或量化生产规模+失败披露 + 独立社区/同业实质印证）时才可入 `src/engineering/`；纯观点贴、产品软文、二手综述一律拒收或只留 `signal`（红牌表见 [engineering/README](../../src/engineering/README.md)）。即使入库，也不能因为「作者是名家」就将一般性结论升到 `已核`。
2. **博客/工程素材先入 `src/engineering/`（生产案例入 `src/production/`，规范标准入 `src/standards/`，非 arXiv 顶会入 `src/conferences/`，详见 [ADR 0018](../../adr/0018-src-epistemic-lanes.md)）。** 只有改变某条 `E/Q/C` 或填一个开放问题时，才进 `topics/`；否则留在 `frontier.md` 候选队列。
3. **写清 scope。** 博客卡必须写「这是作者在什么场景下的观察」，不能只写结论。
4. **代码是一手原文，README 不是。** 能指到 `文件:符号` 才算 `已核`；README/文档承诺只能支撑「作者声称 X」，默认 `推测`。
5. **跑通 ≠ 有效。** 跑通官方示例只证明代码能执行，不证明机制有效；要升 `已证`，需 `EXP-xxx` 在本仓库外复现，并写清对照。

## 与证据等级的关系

- `paper` / `preprint` / `standard`：可按 [schema §3.1](../schema.md#31-证据等级四档) 升到 `已核`。
- `open-source`：代码定位（`文件:符号`）可到 `已核`；`已证` 需 `EXP-xxx` 复现。README/star/单测覆盖率不能升等级。
- `blog` / `engineering`：卡片可以 `已核`，但指的是「作者报告了 X」；把 X 推广为一般规律时，标 `推测`。
- `talk` / `survey`：默认 `推测`；引用时写「转述自」并标 `待核`。
