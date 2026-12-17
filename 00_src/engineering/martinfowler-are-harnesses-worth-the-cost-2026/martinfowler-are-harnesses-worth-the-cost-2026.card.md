---
status: draft
source_type: engineering
reading: 精读
provenance: 原文正文
updated: 2026-11-28
admission: admitted
gate: practitioner-evidence
gate_checked: 2026-11-28
published: 2026-10-13
liveness: MartinFowler.com (2026-10-13) + HN & Reddit active discussions (2026-10/11)
impact_evidence: "I2: Martin Fowler editorial platform (Thoughtworks) + Naresh Jain (Specmatic/Xnsio); I4: independent Hacker News & Reddit technical engineering discussions; CHARTER §4.4(4) practitioner-evidence with controlled 10-run × 2-model × 178-check quantitative experiment"
provenance_type: community
source: https://martinfowler.com/articles/are-harnesses-worth-the-cost.html
author: Naresh Jain (edited/published on MartinFowler.com)
home: 10_topics/re-06-measure
subtopic: feasibility
also_supports: [re-01-constraint/action-gate, re-02-judgment/checker]
updates:
  - 10_topics/re-06-measure/claims.md
  - 10_topics/re-06-measure/feasibility/mechanism.md
  - 10_topics/conclusions.md
---

# Are Harnesses Worth the Cost?（MartinFowler.com / Naresh Jain）· 材料卡

> **高信誉工程 KOL 一手实证卡（[CHARTER §4.4(4)](../../../CHARTER.md#44-四个窄例外)）**。原文完整快照见同目录 [martinfowler-are-harnesses-worth-the-cost-2026.md](./martinfowler-are-harnesses-worth-the-cost-2026.md)。按 `source-types.md` 守住工程报告天花板：`已核` 仅限「作者在受控实验条件下观测并报告了下列数字」，外推到一般项目或旧代码库标 `推测`。

## 0. 三句话

1. **它问什么**：在真实后端服务开发任务中，给 AI coding agent 挂上全套行为 harness（OpenAPI/AsyncAPI 契约 + 样例 + 依赖 mock + 开发期内循环确定性测试传感器），到底值不值它多烧的 token、时间与 API 费用？
2. **它怎么做**：在隔离 Docker 容器中用 Codex 运行两档模型——旗舰 `GPT-6 Sol` 与低成本 `GPT-6 Luna`（均 low reasoning effort），各跑 **10 次无 harness vs 10 次有 harness**（Specmatic 契约测试与依赖仿真），最后统一由完全独立、内循环不可见答案的 **178 条外部自动化验收测试**判定「是否全部通过」。
3. **它发现什么**：**行为 harness 的 ROI 随模型相对任务的能力饱和度彻底翻转**——旗舰 `GPT-6 Sol` 有无 harness 均为 **10/10 全过**，内循环 harness 反而多烧 **~10.5× token**、耗时 **~2.9×**、成本 **~6.6×（~$2.679 vs ~$0.406）** 且无观测收益；低成本 `GPT-6 Luna` 无 harness 仅 **3/10 通过**（虽然单项通过率已达 94.8%，但栽在协议边界与契约细节），挂上 harness 后跃升至 **10/10 全过**，虽然 token 增 `3.9×`，但单次均价 **~$0.273 反而比裸跑旗舰便宜 33%**！

## 1. 一手核心数据与失败模式（已核原文 2026-10-13）

| 模型与条件（每组 10 次独立容器运行） | 平均 Tokens | 平均耗时 | 估算 API 费 | 178 项独立验收全通过率 | 意味着什么 |
|---|---:|---:|---:|---:|---|
| **GPT-6 Sol · 无 harness** | 1,076,371 | 6m 51s | ~\$0.406 | **10 / 10** | 任务已被旗舰饱和；裸跑即一次全过（另探索性试跑 Claude Sonnet/Opus 4.6、Gemini 3.8 Flash 亦首遍过） |
| **GPT-6 Sol · 有行为 harness** | 11,331,970（**10.5×**） | 19m 53s（**2.9×**） | ~\$2.679（**6.6×**） | **10 / 10** | 在模型已饱和任务上全程开内循环传感器纯增开销、零通过率增量 |
| **GPT-6 Luna · 无 harness** | 5,860,736 | 15m 56s | ~\$0.086 | **3 / 10** | 裸跑单项检查均值已达 **94.8%**（最差亦 ≥144/178），失败全集中在协议边界与线缆契约 |
| **GPT-6 Luna · 有行为 harness** | 22,933,648（**3.9×**） | 35m 00s（**2.2×**） | ~\$0.273（**+\$0.187**） | **10 / 10** | 把不稳定低价模型拉到与旗舰一致的 10/10，且单次推理费比裸跑旗舰 **低 33%**（\$0.273 vs \$0.406） |

### 无 harness 失败的 5 类典型“边界注意力流失（Attention Lapses）”

全部 7 次失败的 `GPT-6 Luna` 构建既没有语法错误，也没有根本理解错需求，而是栽在**接缝与线缆契约**：
1. **超时降级协议错码**：下游超时本应返回 `202 Accepted` + 轮询链接，实测 4 次返 `503`、2 次返 `400`、1 次返 `429`；
2. **级联缺字段**：7 次因错码漏掉 monitor URL 引发下游验收失败；
3. **消息送达但线缆契约违规（3 次）**：Spring 默认序列化注入了未声明的 `__TypeId__` Kafka 头，或把可选数组序列化成 `"categories": null`；
4. **错误状态码偏离显式契约**：用通用 `415` 或 `500` 替代需求明文规定的 `400`；
5. **集成环境变量名漂移**：生成客户端读 `ORDER_API_API_KEY`，实际启动给的是 `ORDER_API_KEY`。

## 2. 核心架构判断与边界

- **传感器的双角色分离（可执行注意力 vs 独立终闸）**：作者据此提出修正后的条件假说——**模型能力改变的是「传感器何时、多频繁地跑」，而不是「要不要独立验收闸」**。
  - **高漂移/低成本模型**：开发内循环持续运行确定性传感器充当「可执行注意力（executable attention）」，把被上下文冲淡的契约细节实时拉回视野；
  - **能力饱和的旗舰模型**：内循环免挂重传感器以省掉 `~7×` 额外开销，但**终局必须保留一次独立确定性验收闸**（由独立于实现代理的契约/测试套件驱动，且严禁代理修改预期断言）。
- **Guides 与 Sensors 防漂移同步**：先跑 `examples validate` 校验样例本身符合 OpenAPI/AsyncAPI 规范，再用同一规范与样例生成确定性测试；若让代理自己同时写实现与测试，同一误解会同步写进两边。
- **作者自述边界与局限（不可外推之处）**：
  1. **单任务小样本**：仅测 1 个全新（greenfield）Java BFF 服务、每组 10 次、low reasoning effort，未测存量遗留代码修改、其它语言或模糊需求；
  2. **不含前置人力建设成本**：\$0.273 vs \$0.406 仅计自主运行 API 估算费，**未计编写、评审与维护 OpenAPI/AsyncAPI 契约、样例、mock 与 harness 的一次性与持续人工成本**；
  3. **未分离 Guides 与 Sensors 净贡献**：实验把契约文档（guides）和可执行检验（sensors）成套投入，无法单独拆分两者各自贡献；
  4. **利益相关性注记**：作者 Naresh Jain 为 Specmatic 创始人，实验以 Specmatic 落地 harness，但全文主动披露旗舰组 `~7×` 成本翻车与全部边界，具备高可核验反例披露。

## 3. 与仓库判断的关系

- 写入 `10_topics/re-06-measure/claims.md` 局部判断并共同撑起 **`E-42`**（跨派 coding agent harness 证据）：
  - 直接填补原 `E-15`（CASEL 纯模拟）撤回后「护栏/harness 成本–可靠性权衡」的一手实证视角，并与 `E-19`（按位置/模型/成本决定做不做）、`Q-03`（护栏是否净提升表现取决于基线与开销）、`E-38`（确定性外置校验优于代理自评）形成强互证。
- **工程可用性**：选型与成本测算时，按模型档位拆开「内循环持续传感器（救低价/不稳定模型）」与「终局一次独立确定性门（保旗舰模型低开销验收）」，绝不把重型内循环 harness 无脑套到已饱和任务上。

## 4. 原文与独立讨论

- 原文：https://martinfowler.com/articles/are-harnesses-worth-the-cost.html（2026-10-13，本地完整快照见同目录 `.md`）
- 独立社区讨论：Hacker News 与 Reddit 工程社区围绕「frontier 模型 7× 成本开销 vs 廉价模型 + 契约 harness 性价比」展开广泛复盘（检索核验 2026-11-28）。
