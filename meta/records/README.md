# meta/records/ — 权威案卷

> 本页是**当时发生了什么、授权了什么、裁了什么**的案卷索引，只追加、不覆盖，**不作现行规则**。现行规则在 [meta/rules/](../rules/conventions.md)；结构决策在 [meta/adr/](../adr/README.md)；当前状态在 [meta/status/current.md](../status/current.md)。

## 核心登记簿

| 文件 | 是什么 |
|---|---|
| [`decisions.md`](decisions.md) | 人裁 / owner 授权 / agent 代裁登记（D-xx），只追加；是内容判断变更的授权凭据 |
| [`workpapers/README.md`](workpapers/README.md) | 交付物冷读、评分、内容审计、缺口盘点工作底稿索引（原 `20_deliverables/_workpapers/`） |
| [`2026-12-17-fresh-agent-clarity-review.md`](2026-12-17-fresh-agent-clarity-review.md) | 独立 fresh-agent 冷启动评审（基线 + 迁移后复评） |

## 审计与校验案卷（`audits/`）

| 文件 | 是什么 |
|---|---|
| [`2026-11-11-material-gate.md`](audits/2026-11-11-material-gate.md) | 2026-11-11 素材准入审计（新增材料） |
| [`2026-11-11-source-purge.md`](audits/2026-11-11-source-purge.md) | 2026-11-11 来源清除（论文 + 旧网页） |
| [`2026-11-11-term-baseline.md`](audits/2026-11-11-term-baseline.md) | 2026-11-11 术语基线审计 |
| [`2026-11-12-04b-okf-provenance.md`](audits/2026-11-12-04b-okf-provenance.md) | 2026-11-12 04b 逐句 provenance 审计 |
| [`2026-11-12-instruction-layer-audit.md`](audits/2026-11-12-instruction-layer-audit.md) | 2026-11-12 指令层结构审计 |
| [`2026-11-28-source-quality-audit.md`](audits/2026-11-28-source-quality-audit.md) | 2026-11-28 上游源头信噪比清洗与补源审计（tombstone） |
| [`2026-12-17-progressive-disclosure-audit.md`](audits/2026-12-17-progressive-disclosure-audit.md) | 2026-12-17 渐进披露/入口/加载集审计与修复 |
| [`2026-12-19-harness-design-i4-citations.md`](audits/2026-12-19-harness-design-i4-citations.md) | 2026-12-19 `2609.20804` 第二独立信号审计（OpenAlex 25 独立引用，I4 过 G3） |
| [`2026-12-19-rules-to-checks-and-eval-pack.md`](audits/2026-12-19-rules-to-checks-and-eval-pack.md) | 2026-12-19 规则-机检覆盖盘点与端到端 5 题 Fresh-Agent 回归包 |

## 规则

1. **只追加，不覆盖**：新审计、授权、裁决与读后记录写成 `YYYY-MM-DD-<slug>.md`，登记到本页或对应索引；历史记录不改写，只做更正说明。
2. **案卷不是证据**：这里的文件可以用于追溯授权和历史事实，不进 `E/L/O`，不作现役研究判断。
3. **搬入说明**：原 `meta/audits/` 本级并作 `meta/records/audits/`，原 `20_deliverables/_workpapers/` 并作 `meta/records/workpapers/`（2026-12-17 治理迁移，见 [计划](../archive/2026-12/plans/2026-12-17-absorb-sdlc-eval-governance.md)）。
