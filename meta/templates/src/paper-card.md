---
status: draft            # seed | draft | stabilized | superseded
source_type: preprint    # paper | preprint
reading: 未读            # 未读 | 综述级 | 摘要级 | 精读 | 已消化
provenance: 未核         # 原文正文 | 原文摘要 | 综述转述 | 未核
updated: YYYY-MM-DD
admission: signal        # admitted | admitted (probation) | signal | excluded（CHARTER §4）
gate_checked: YYYY-MM-DD # 最后一次过门
first_admitted: YYYY-MM-DD # 仅 admitted (probation) 必填；首次准入日，不因复核重置
published: YYYY-MM-DD    # G1：首次提交/发表 ≥ 2026-06-01
liveness:                # G2：最近一次版本/实现/讨论/采用
impact_evidence: ""      # G3：I1..I5 逐条；admitted 至少两条、至少一条 I1–I3
provenance_type: academic # standard-body | academic | foundation | community | company | individual
region:                  # 机构/国家
venue:                   # 会议/期刊/arXiv preprint/生产系统
reliability: medium      # high | medium | low
impact: medium           # high | medium | low
arxiv:
title:
authors:
pdf: <stem>.pdf          # 同目录 PDF
home:                    # 归位：10_topics/re-NN-<派>
subtopic:                # 子主题目录（主归位，可空）
also_supports: []        # 其余被喂到的子主题（可空）
evidence_role: unclear  # execution-test | mechanism-only | harness-evidence | boundary-ruler | unclear
execution_form: unknown  # engine | compiled | context | label | none | unknown
updates: []              # 本卡修正后需要回改的 10_topics 文档
---

# {短标题} · 来源卡

> **这是来源卡，不是消化正文。** 只回答「这篇是什么、我从哪读的、原文/图在哪」。
> 机制、数字、判断、工程用法都在同目录 `digest.md`；下游默认只读 digest。

## 一句话（作者主张）

不复述摘要句式：作者认为这篇解决了什么问题，用什么机制。

## 问题与设定

任务、数据、模型、基线、样本量；3–5 行即可。详细设定进 digest。

## 机制 / 数字索引

只列「有哪些节、表、图」，不展开：

| 想看 | 位置 |
|---|---|
| 机制 | §… / Fig. … |
| 主要数字 | Table … |
| 作者局限 | §… |

## 图表索引

| 图/表 | 页码 | 说明 | 是否已提取 |
|---|---|---|---|
|  |  |  |  |

## 作者自述局限

- 

## 原文

- PDF：同目录 `<stem>.pdf`
- arXiv：
- 代码/数据（如有）：
