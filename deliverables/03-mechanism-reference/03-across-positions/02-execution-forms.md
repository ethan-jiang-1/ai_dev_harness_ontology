---
status: draft
deliverable_status: draft
updated: 2026-11-28
section: execution-forms
evidence: [E-20, E-21, E-22, E-24, E-33, E-34, E-36, E-38, E-39, E-41]
---

# 形态：机器拿本体到底做了什么

> 同一份本体放在同一位置，机器拿它做的事可能天差地别：**「装了引擎」不等于「会拦截」，「开了严格模式」不等于「验了公理」，「能执行」更不等于「有写授权」**；完整源码对象地址见 [objects.md](../../../topics/objects.md)（可选）。

## 1. 五种执行形态

| 形态 | 机器实际做什么 | 判别依据 | 绝不代表 |
|---|---|---|---|
| **引擎求值（`engine`）** | 推理器、校验器或策略引擎直接对本体/规则求值 | 存在确定性求解调用，输出随本体规则改变 | 一定会阻断或有写授权 |
| **编译落地（`compiled`）** | 先把本体或契约编译成强类型 Schema、词表、策略或状态机，再由常规代码执行 | 存在显式编译步骤，运行期执行的是编译产物 | 编译无损或语义完整 |
| **上下文供给（`context`）** | 投影或整理为文本/结构化提示注入模型窗口 | 没有外部求值器，全靠模型自觉采纳 | 「弱执行」（它本质是不执行） |
| **标签分类（`label`）** | 只作为字段类型名、敏感等级或类目清单 | 仅作元数据标记 | 自动参与策略求值 |
| **非执行（`none`）** | 仅用于离线分析、基准评测、前置工具裁剪或概念设计 | 推理控制回路里不消费本体 | 机制无效 |

## 2. 执行链五层：求值 → 决策 → 执行 → 授权 → 审计

| 层 | 核心问题 | 现役代码中的典型示例 | 这一层最常见的断裂 |
|---|---|---|---|
| **求值** | 规则算出了什么？ | `ontop` 重写 SQL、`pySHACL` / `TopQuadrant` 验图、`cedar-for-agents` 编策略 | 空目标静默返回真、默认不开推理、漏算失败结果节点 |
| **决策** | 通过、违反还是未判定？ | `open-ontologies` 三态输出、`trustgraph` 阻断标记 | 外壳把「未判定」折叠进「通过」或统一错误码 |
| **执行** | 真的改变运行走向了吗？ | `trustgraph` 删主语三元组、`cedar-for-agents` 拒调工具、`KAIROS` 挂起写请求 | 异常默认放行、只删单侧、同进程标志被绕过 |
| **授权** | 凭据是否足以推动落盘？ | `KAIROS` 进程外边界 + `altk-evolve` 摘要收据 + `oxigraph` 单写者事务 | 并发挂起退化、跨版本复用旧批准、混淆外传盲区 |
| **审计** | 事后能否重放与归因？ | `AgentDebugX` 统一轨迹与 19 类枚举、`Guarded Commits` 构件回放 | 缺时间戳/审批字段、日志与快照脱节 |

<a id="3-五个项目的代码级核对"></a>
## 3. 十四项现役开源项目的源码级核对

所有项目均按固定 commit 做了只读源码核查（除早期 4 项附单测外均未联网跑全套测试），结果直接击碎「按名字猜能力」的误区：

| 开源项目 | 对应位置 | 形态 | 机器实际做什么 | 实测或源码暴露的硬边界 |
|---|---|---|---|---|
| **cedar-for-agents** | action | `compiled` | 将 MCP 工具签名与限流、时窗编译成强类型 Schema 与默认拒绝策略 | 不追查跨步工具返回因果污染，须配时序监控 |
| **rdflib-pyshacl** | checker | `engine` | 执行 W3C SHACL Core/SPARQL 校验并支持元验证 | **空目标默认返回 `conforms=True`**；默认关推理 |
| **TopQuadrant/shacl** | checker | `engine` | 基于 Jena ARQ 执行 SHACL 校验与规则推导 | **同存空目标跳过**；`DASH.FailureResult` 不反转总结果 |
| **open-ontologies** | checker（CI 门） | `engine` | SHACL 转 SPARQL 或走 verified 三态校验并输出蕴含差异 | 只是 CI 规则门非单次写授权；外壳把未判定压成 exit 2 |
| **semantica** | checker | `compiled` | 派生 SHACL 并调用 `pySHACL` 离线校验 | 不在在线回路内自动拦截，默认关推理 |
| **oxigraph** | commit / determinism | `engine` | 提供无锁读快照与单写者 ACID 事务提交 | 纯存储事务，**不含推理引擎与写授权策略** |
| **altk-evolve** | commit / memory | `compiled` | 生成 SHA-256 摘要收据并做实体类型/来源和解与合规保留 | 授权标记仅靠 Python 约定**同进程可绕过**；双客户端重置清空全局插件 |
| **openfga** | policy（通用） | `compiled` | 可编译关系图授权类型系统 | 不消费 OWL/SHACL 本体公理；`v2Check` 遇错静默降级 `v1` |
| **OPA** | policy（通用） | `engine` | Rego 编译与策略决策服务 | 通用策略引擎，不解析 RDF/OWL/SHACL |
| **trustgraph** | read-path | `engine` | 加载 SHACL-AF 规则，删除命中的主语侧三元组 | 宾语方向不删、异常默认放行、无策略即开放、缓存 60s 不带版本 |
| **sib-swiss/sparql-llm** | read-path | `compiled` | 编译期加载 VoID 分区词表，在发送前拦幻觉前缀与非法谓词 | 不查业务语义写反；无 VoID 退化为纯语法校验 |
| **topoteretes/cognee** | memory | `engine` | 严格模式仅按本体类或个体词表过滤实体节点 | **不校验边谓词、定义域/值域与基数，不拦原生文本进向量库** |
| **ontop** | supply | `engine` | TBox 饱和并将 SPARQL 重写展开为原生 SQL | 只读查询供给，不校验输出、不承担写授权 |
| **AgentDebugX** | 归因旁路 | `context` | 归一化异构日志为统一轨迹与 19 类失效枚举，先启发初筛再深调 | 事后恢复不能替代在线动作闸；高危重跑须保留人工审批门 |

## 4. 这张对照表不能证明什么

1. **不能证明「某一种形态必然更强」**：同属引擎求值，有的只重写查询、有的只删单侧、有的遇空集静默放行；选型先问「机器执行了什么语义」，再问「有没有权阻断」。
2. **不能把代码审计当成跨形态效应对比**：目前尚无同一本体在上下文、编译与引擎三种形态下的同题控制实验。
3. **不能忽视外层胶水代码的退化**：许多底层引擎支持三态或严格拒收，但外层脚本的退出码映射、降级分支或全局单例重置会把安全边界悄悄凿穿。

## 5. 上游指针

- 全量形态矩阵：[topics/execution-forms.md](../../../topics/execution-forms.md) · 硬对象锚点：[topics/objects.md](../../../topics/objects.md) · 工程选型：[02 地图](../../02-engineering-playbook/01-chapters/03-map.md#24-选形态五种别把-context-当低配-engine)
