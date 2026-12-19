---
converter: pymupdf
arxiv: "2608.15008"
pages: 54
---


<!-- page 1 -->
Harness the Memory: A Holistic Evaluation of
Memory Substrates in Memory Agents
Wei-Chieh Huang1 Weizhi Zhang1,† Yuchen Wu2 Yankai Chen3,4,† Eric Hanchen Jiang5
Wooseong Yang1 Yiwei Yang2 Henry Peng Zou1 Hanrong Zhang1 Ying Nian Wu5
Haolun Wu3 Kai-Wei Chang5 Philip S. Yu1 Xue Liu3,4 Aylin Caliskan2,†
1University of Illinois Chicago
2University of Washington
3McGill University
4MBZUAI
5University of California, Los Angeles
†Corresponding authors
Abstract
Memory is becoming core infrastructure for long-horizon LLM agents, yet existing
evaluations offer limited guidance on which memory substrate, namely the under-
lying medium in which memory is represented and stored, should be used under
different operating regimes. We introduce a unified suite of 26 performance and
efficiency metrics, including auxiliary-LLM costs attributed to the write, read, and
management stages, and apply it identically to 11 memory methods in a controlled
harness that varies only the memory substrate. The methods cover dense and
sparse indices, text records, structural stores, hierarchical stores, refinement-based
memories, parametric updates, and activation-compatible context mechanisms, and
we evaluate them with three backbone models on four benchmark suites spanning
user-centric question answering and agent-centric decision-making. Our results
show that no single substrate consistently dominates: broad retrieval benefits long-
context factual QA, while excessive retrieval can harm sequential decision-making
by shifting attention away from action-critical context. Scalability introduces a
further routing axis, as substrates that perform well at moderate history lengths can
become costly or brittle at longer horizons. These regime-dependent reversals make
substrate selection a design axis. Choosing a substrate per observable operating
regime improves over the best fixed substrate on our benchmarks, while query-level
routing leaves most of the oracle headroom open. The findings provide empirical
guidance for designing efficient, reliable, and regime-aware long-term memory for
LLM agents. Code is available at https://github.com/Jasonya/SubMem.
1
Introduction
Foundation model agents are rapidly advancing from single-turn assistants into long-horizon settings
that demand persistent memory: coding assistants resolving issues and developing code in real
repositories [1, 2], web agents navigating realistic websites [3], personal companions tracking
evolving user preferences across hundreds of sessions [4, 5], and scientific discovery agents refining
hypotheses over iterative cycles [6]. Despite spanning vastly different domains, these agents share a
common challenge: writing new experience into a persistent store, reading relevant knowledge at
decision time, and managing an ever-growing memory under finite compute and storage budgets [7].
No single memory design excels at all three along the axes of accuracy, efficiency, and cost [8, 9]: a
vector index writes cost-effectively but struggles with multi-hop retrieval [10]; a knowledge graph
reasons relationally but requires orders of magnitude more LLM calls to construct (Appendix B.5); a
KV cache integrates tightly with the model but sacrifices scalability [11]. This diversity of trade-offs
motivates the long-term goal of a universal, adaptive memory system that dynamically selects
40th Conference on Neural Information Processing Systems (NeurIPS 2026). Track on Evaluations and Datasets.
arXiv:2608.15008v2  [cs.CL]  4 Nov 2026

<!-- page 2 -->
LoCoMo
LongMem-
Eval
Other
HotPot/
MuSiQue DMR
DialSim
0
10
20
30
40
No. of systems
(a)
29
18
22
4
2
1
62% LoCoMo + LongMemEval
66% dialogue-centric
No agentic benchmark
0
25
50
75
100
% of systems reporting
Accuracy
Per-type
Any Eﬃc.
Latency
Token
Runtime
Mem. Size
API calls
(b)
100%
67%
21%
12%
10%
4%
4%
2%
↑Performance ↓Eﬃciency
N =52
systems
GPT Family
(81%)
Non-GPT
(19%)
1
2
3
No. of general benchmarks used
0
1
2
3
4
No. of eﬃc. metrics reported
(c)
26
14
5
LightMem
Mem0
Memoria
Mem-α
H-MEM
MIRIX
A-Mem
Zep
MemMachine
Memory-R1
GPT Family
Non-GPT
Figure 1: Evaluation landscape of 52 memory-augmented LLM systems (2023–2026). (a) Benchmark
adoption: 62% of usage concentrates on LoCoMo and LongMemEval. (b) Metric coverage: every
system reports accuracy but only 21% report any efficiency metric; 81% of systems use GPT-family
backbones. (c) Breadth and efficiency: half of systems use a single benchmark with no efficiency
metrics; no system simultaneously achieves broad coverage and comprehensive efficiency reporting.
or composes substrates, namely the underlying media in which memory is represented and stored,
depending on the query, the task, and the deployment constraints.
Designing such a system requires understanding when each substrate is preferable and, critically,
under what operating regime. Recent work on agent harnesses, the scaffolding around a model
that decomposes tasks, manages context across sessions, and evaluates outputs, has shown that this
scaffolding is often the primary lever for agent performance beyond raw model capability [12, 13].
The memory substrate is the infrastructure layer of any such harness: its design constrains every
other harness decision, from write cost and read latency to whether stored knowledge is inspectable
and how the system degrades as histories grow. Yet the same substrate can be the quality leader
on one task and a strictly dominated choice on another, so a universal harness should not commit
to a single substrate at design time [14]. Selecting between substrates per regime then becomes a
design axis of the harness. Producing the empirical signal for that selection requires evaluating the
harness itself: isolating the memory substrate as a controlled variable while holding the rest of the
scaffolding fixed, across regimes that stress fundamentally different memory operations.
Yet current evaluations provide almost no such signal. As shown in Figure 1, a landscape analysis of
52 recent memory-augmented systems exposes three limitations that leave the path toward universal
agent memory empirically ungrounded. First, evaluations are benchmark-concentrated: 62% of
all benchmark and system pairs draw from just two dialogue-centric datasets, LoCoMo [15] and
LongMemEval (LME) [16], while agentic tasks remain almost unexamined (Figure 1 a). Second,
metric and backbone coverage is narrow: every system reports accuracy, but only 21% measure any
efficiency dimension; management cost and compression ratio are unreported. Furthermore, 81% of
systems use the GPT-family as their primary backbone, making it impossible to disentangle substrate
effects from model-specific behavior (Figure 1 b). Third, evaluation scope is shallow: half of all sys-
tems test on a single benchmark with zero efficiency metrics, and no system simultaneously achieves
broad coverage and comprehensive efficiency reporting (Figure 1 c). The full per-system survey, inclu-
sion criteria, and aggregate statistics are reported in Appendix A. As a result, we know which system
tops a given leaderboard in terms of accuracy, but not under what operating regime a different substrate
would be preferable, precisely the selection signal that a regime-aware memory harness needs.
We close this gap with a controlled harness evaluation that isolates the memory substrate, the
storage-and-access layer of the harness defined in Appendix B.1, as the sole experimental variable.
Adopting the taxonomy of [17], we partition the design space into external memory (information
in data structures outside the model) and internal memory (information encoded in model weights
or activations), and implement 11 methods spanning all seven substrate families, as shown in
Figure 2. All substrates are evaluated on identical interaction histories under three backbones and
four benchmarks covering both user-centric question answering and agent-centric decision-making.
The harness evaluation yields three findings. First, the optimal substrate reverses between regimes.
On QWEN3-32B-AWQ, structural graphs lead dialogue QA but are Pareto-dominated on agentic
tasks, while refinement memories lead embodied planning but trail on QA (Section 5.1). No substrate
leads on quality in both regimes, since the quality end of the performance–latency frontier moves
2

<!-- page 3 -->
Text Record
M3 Paper Gist "User relocated Tokyo→SF; ML eng"
ReadAgent, Mem0
M6 Tree L1 Life▸L2 Reloc▸L3 Detail▸L4 Job …
Hierarchical RAPTOR, Zep
M4 Notes Note#42 (work)←link→Note#3 (city)
Structural A-Mem, LightRAG
M5 Graph (User)─lives_in→(SF)
M7 Strategy If reloc→extract org/destination/time
Refinement
M8 Skill Skill:personal_info {3 members}
ReasoningBank, MemSkill
Flat Index
M1 Dense Vector (embedding) [0.23, -0.41, …]
M2 Sparse Vector (BM25) {moved:1, tokyo:1…}
RAG, Vector Index
M9 LoRA Q:“ Where live?” A:"San Francisco"→ LoRA 
ΔW (r=8)
Weight
LoRA, Weight Editing
M10 Full Context[t₁|t₂|…|tₙ] raw buffer→trunc
Activation
M11 Episode-Clustered Re-prefill
Eps₃[c=0.31,..] →25% token budget
SnapKV, EpiCache
External Memory Substrate
Internal Memory Substrate
Information stored in structures outside the 
model, including vectors, text records, graphs, 
trees, and distilled abstractions, written and 
retrieved through explicit operations.
Information encoded in model weights or KV-cache activations, accessed implicitly during 
generation with no separate retrieval step.
"I moved from Tokyo to SF last month. I work as an ML engineer at Anthropic."
Thinking about how to put it in memory…
User
Agent
Memory Substrate
Unified Evaluation Harness
Actions
Models
Write()
Qwen3-8B
Read()
Qwen3-32B-AWQ
Manage()
Gemma4-26B-A4B
User-Centric
Agent-Centric
LoCoMo
MemoryAgent
Bench
ALFWorld
BigCode
Bench
Evaluation
Performance: Exact match, token F1, BLEU-1, 
LLM judge, Compression ratio, recall@k, task 
success, goal-condition success, steps-to-
goal, pass@1, substring exact match
Efficiency: Memory size, inference time, write 
latency, retrieval latency, write tokens, write 
calls, retrieved tokens, read tokens, read 
calls, management tokens, management 
calls, total token, total LLM call, total wall-
clock, per-query latency
Figure 2: Overview of the harness evaluation. 11 memory methods (M1–M11) spanning seven
substrate families are evaluated on identical interaction histories across four benchmarks, instrumented
with 26 metrics in two families (performance and efficiency).
from M5 on QA to M7 on ALFWorld and M2 on BigCodeBench-Hard. Second, retrieving more
entries helps QA but hurts agentic decisions, and an attention probe on one backbone suggests why:
as retrieval depth grows, the model’s attention shifts away from the task context toward the retrieved
block, which is exactly where the answer lives in QA but not in agentic tasks, where the policy
needs to attend to the current observation instead (Section 5.2). Third, a scalability study shows that
the substrates whose quality grows most with history length, led by our harness approximation of
skill bundles (M8), also pay the steepest latency growth, while only the flat indices stay cheap at
long horizons (Section 5.3). Together, these findings yield a regime-conditioned design rule, trade
read breadth for write depth on agentic tasks (retrieve fewer entries per query and invest more in
distilling and structuring memory at write time) while retrieving broadly on long-context QA, and a
broader implication: no single substrate serves every regime, so substrate selection is a design axis of
universal agent memory, whether it is realized as a multi-substrate or multi-agent system. Choosing
a substrate per observable regime beats the best fixed substrate on our benchmarks, while finer query-
level routing remains largely open (Appendix E.3). Our contributions are summarized as follows:
• A unified metric suite for agent memory. A suite of 26 performance and efficiency metrics
applied identically to all 11 methods. It covers memory quality (compression ratio and the MAB
LRU, TTL, and CR capabilities) and, to our knowledge, provides the first cost accounting that
attributes auxiliary-LLM tokens and calls to the write, read, and management stages across substrate
families.
• A controlled, cross-regime harness evaluation. A comparison that isolates the memory substrate
across 11 methods and seven substrate families of the external and internal taxonomy, three
backbones, and four benchmarks spanning user-centric and agent-centric regimes. It maps each
method onto a unified performance–latency landscape and identifies which substrate families are
dominated under which operating regime.
• A diagnostic study of retrieval scaling and context scalability. A retrieval-depth sweep paired
with attention probing that diagnoses how retrieval breadth reshapes attention allocation across
regimes, together with a scalability analysis that characterizes how each substrate family scales
with input growth, yielding actionable design rules for regime-aware memory.
3

<!-- page 4 -->
2
Memory Substrates and Configuration
Memory system configurations are highly complex, with many tunable parameters and modular design
choices, so rather than asking which method is inherently superior, we examine which configurations
yield specific benefits and trade-offs under different task settings and operating regimes, the empirical
prerequisite for any universal memory system that selects substrates dynamically.
Substrate overview.
We study eleven memory substrates arranged into seven families (Table 4
in Appendix B). On the external side, the eight methods span a structure spectrum. > Flat Index:
M1 Dense Vector and M2 Sparse Vector [18, 19] require no LLM calls and establish the retrieval
floor. @ Text Record: M3 Gist Index [20] adds write-side gisting and read-side page selection.
 Structural introduces relational links: M4 Evolving Notes [21] writes interlinked notes with
evolution-triggered rewrites, and M5 Dual-Level Graph [22] builds a dual-level entity-relation graph.
ú Hierarchical: M6 Hierarchical Tree [23, 24] recursively clusters and summarizes memory into a
multi-level hierarchy retrieved via collapsed-tree dense search. Z Refinement distills experience
rather than accumulating it: M7 Distilled Strategies [25] judges trajectories and extracts reusable
strategies, and M8 Skill Bundles [26] clusters experiences into skill bundles. On the internal
side, the j Weight family, M9 Adapter Tuning [27], bakes knowledge into weights via fine-
tuning, while the W Activation family includes M10 Full Context and M11 Episode-Clustered
Re-prefill [28], which clusters turns into episodes and re-prefills selected episodes at read time.
We report Zep [29], Mem0 [30], and MemGPT [31] in an auxiliary-cost analysis (Appendix B.5)
rather than the main controlled comparison because their defining mechanisms are management
and controller policies outside the single-variable frame, and their production pipelines introduce
substantially different auxiliary-LLM budgets.
Scope of the comparison.
We define a substrate by four properties, its representation and its write,
read, and management operations (Appendix B.1). These mechanisms act at different stages of one
pipeline and can be composed, so each comparison contrasts configured substrates under a shared
harness rather than mutually exclusive replacements. Shared settings and per-substrate hyperpa-
rameters follow a fixed calibration protocol (Appendix B.2). Two methods are harness-compatible
approximations of their reference systems. M8 replaces MemSkill’s PPO-trained controller with a
zero-shot LLM over all skill bundles, and M11 replaces EpiCache’s in-place KV-cache edits with
utterance-level re-prefill. Results reported for M8 and M11 refer to these approximations.
3
Experiment Design
Our goal is to isolate the implemented memory substrate family under a shared harness, backbone,
prompting, and auxiliary-LLM setting. We ask two questions: (1) how much of an agent’s behavior,
in terms of task performance and efficiency, is attributable to the substrate alone, and (2) whether that
attribution is stable across operating regimes. We test every substrate on both user-centric benchmarks,
where the agent retrieves facts from long conversational histories, and agent-centric benchmarks,
where the agent must execute precise action sequences. Three configurations are excluded by design:
M7 only applies to trajectory-bearing agent-centric tasks (its strategy-distillation pipeline has no
analog on dialogue inputs), M9 is incompatible with the A4B MoE routing in GEMMA-4-26B-
A4B-IT, and M10 (full context) is omitted from both agent-centric benchmarks (ALFWorld and
BigCodeBench-Hard) because the cumulative context exceeds every tested context window.
Benchmarks.
We select four benchmarks that collectively span the user-centric and agent-centric
divide. On the user-centric side, LoCoMo [15] provides ten multi-session dialogues with 1,986 ques-
tions across five categories, and MemoryAgentBench (MAB) [32] factors long-context memory into
four capabilities, Accurate Retrieval (AR, instantiated on MemoryAgentBench’s LongMemEval-S∗
subset [16]), Long-Range Understanding (LRU), Test-Time Learning (TTL), and Conflict Resolution
(CR); we additionally use CR as our scalability probe by sweeping content length. In the result
tables we surface AR under its LongMemEval-S (LME-S) label as a separate column alongside the
LRU, TTL, and CR capabilities. Together these benchmarks stress recall-oriented capabilities, the
regime where broad retrieval helps. On the agentic side, ALFWorld [33] provides 134 valid-unseen
embodied-planning tasks evaluated in a cross-episode regime (recovery from a shared pre-built
bank of successes and failures), and BigCodeBench-Hard (BCB-Hard) [34] provides 148 code
4

<!-- page 5 -->
tasks graded with retrieval over a cross-task pool of successes and failures. These benchmarks
stress the opposite regime, where retrieval noise is toxic and the substrate must distill experience
into compact, high-precision representations. Full benchmark setups, capability definitions, and
pool construction details are in Appendix C, which also maps each benchmark onto the stages of
the memory lifecycle it exercises (Appendix C.3).
Models, inference, and metrics.
The backbone models are QWEN3-8B, QWEN3-32B-AWQ [35],
and GEMMA-4-26B-A4B-IT [36], tested on all four benchmarks using vLLM [37] on 4×H200
GPUs, the single configuration behind every latency and wall-clock number we report. For con-
sistency, the auxiliary LLM is fixed to GPT-4O-MINI [38] across all methods that require one for
memory writing, management, or input organization. LLM-as-a-judge evaluation also uses GPT-
4O-MINI with fixed judging templates, and three further judges agree substantially with its labels
(Appendix E.2). We instrument every run with the 26 metrics defined in Table 9 in Appendix D,
organized into task-performance metrics and efficiency metrics, including benchmark-native primary
metrics such as Pass@1 on BCB-Hard, task success on ALFWorld, and SubEM on MAB, as well
as storage, latency, token, call, total-time, and cost measurements.
Ablations.
We isolate two design axes while holding the substrate implementation, backbone,
and prompt template fixed. First, a top-k retrieval-breadth sweep on M1, M2, M4, and M6, plus
M7 on ALFWorld: k ∈{1, 2, 5, 10, 20} on LoCoMo and k ∈{1, 2, 3, 4, 5} on ALFWorld, with a
no-memory baseline that receives the same template with an empty retrieved block, so the curves
attribute quality to retrieval rather than scaffolding. Second, a context-window stress on MAB
CR under three conversation-length regimes (6K, 32K, 262K tokens) with the question pool, gold
answers, and judge held constant. Together these ablations separate substrates whose advantage
comes from retrieval breadth from those driven by recency-aware update semantics.
4
Results
We organize the results along the user-centric and agent-centric divide that defines our harness. Table 1
reports user-centric results on LoCoMo, LME-S, and MAB, where the substrate must surface relevant
facts from accumulated dialogue history; Table 2 reports agent-centric results on ALFWorld and
BigCodeBench-Hard, where the substrate must inform sequential decisions without diluting attention
over action-critical context. Full per-metric breakdowns across all 26 metrics are in Appendix F. The
memory-quality metrics that the suite computes by one rule for every method already separate the
substrates before the regime divide. On LME-S, the compression ratio P5 ranges from 1.00 for the
verbatim flat stores (M1, M2) through 2.80 for M6 to 12.50 for M8 (Appendix F.2), and the MAB
columns of Table 1 rank the substrates differently on LRU, TTL, and CR.
4.1
User-centric Benchmark
No single substrate wins every capability, ruling out single-substrate universal memory by
design. Table 1 shows that the best substrate changes with the capability being tested, and this
pattern is broadly visible across backbones despite model-specific interactions. On LoCoMo and
LME-S, M5 performs best across model bands, suggesting that combining entity-level graph traversal
with chunk-level vector search is useful for fact retrieval over long dialogue histories. On MAB
LRU, less lossy access mechanisms often perform better: M10 leads QWEN3-8B, while M3 leads
QWEN3-32B-AWQ. On MAB TTL, M3 leads both Qwen bands and M1 and M8 share the GEMMA-
4 lead, whereas the M9 adapter-tuning implementation performs poorly because newly acquired
facts are not directly inspectable or selectively queried. On MAB CR, M5 leads two of three models,
consistent with the value of explicit update semantics for recency-sensitive conflicts. Cost separates
otherwise competitive methods: M2 is consistently cheap, while M5 can be 10–100× slower and
is only worthwhile when its structural mechanism matches the task bottleneck.
4.2
Agent-centric Benchmark
The same retrieval operation that sharpens code generation starves embodied planning, splitting
the agent-centric regime in two. On ALFWorld with the two Qwen backbones, the substrates that
win are those that denoise accumulated experience before it reaches the policy: M11, in its utterance-
5

<!-- page 6 -->
Table 1: Memory substrates on LoCoMo, LME-S, and MAB (LRU, TTL, CR). P4 ↑: LLM-judge
score; E15 ↓: per-query latency (s). Within each model band, green and red mark the per-column
best and worst; bold marks the per-model P4 winner on each benchmark.
LoCoMo
LME-S
MAB LRU
MAB TTL
MAB CR
Model
Sub.
Family
P4 ↑
E15 ↓
P4 ↑
E15 ↓
P4 ↑
E15 ↓
P4 ↑
E15 ↓
P4 ↑
E15 ↓
QWEN3-8B
External
M1
> Flat
0.561
0.77
0.478
7.30
0.578
9.94
0.560
0.92
0.270
1.65
M2
> Flat
0.470
0.33
0.480
1.75
0.620
3.23
0.470
0.33
0.270
1.39
M3
@ Text
0.562
4.18
0.495
55.58
0.563
146.65
0.640
27.15
0.240
2.30
M4
 Struct
0.545
6.36
0.430
225.67
0.493
274.06
0.480
12.65
0.270
1.50
M5
 Struct
0.648
27.84
0.537
187.21
0.578
313.18
0.540
23.70
0.440
6.01
M6
ú Hier
0.556
1.39
0.507
19.96
0.493
59.98
0.290
3.24
0.290
3.30
M8
Z Refine
0.509
3.03
0.490
102.85
0.592
197.09
0.560
1.02
0.340
2.07
Internal
M9
j Weight
0.379
1.76
0.250
51.50
0.300
85.00
0.220
8.50
0.260
1.95
M10
W Act
0.589
4.55
0.120
6.61
0.676
6.58
0.480
2.28
0.270
1.64
M11
W Act
0.307
2.03
0.090
14.61
0.634
21.30
0.560
0.56
0.240
1.76
QWEN3-32B-AWQ
External
M1
> Flat
0.582
2.59
0.548
12.00
0.676
32.39
0.810
1.81
0.300
0.85
M2
> Flat
0.487
2.37
0.497
7.31
0.662
23.14
0.780
1.20
0.280
0.50
M3
@ Text
0.586
6.47
0.560
67.42
0.775
477.97
0.850
94.29
0.270
1.19
M4
 Struct
0.452
8.70
0.490
234.00
0.535
278.93
0.710
17.18
0.290
2.35
M5
 Struct
0.683
29.22
0.627
194.08
0.578
333.95
0.630
26.02
0.310
3.00
M6
ú Hier
0.573
5.20
0.593
20.27
0.577
73.16
0.330
3.77
0.270
1.13
M8
Z Refine
0.533
5.53
0.533
106.78
0.592
228.66
0.810
1.93
0.320
1.08
Internal
M9
j Weight
0.399
4.73
0.290
171.70
0.422
253.63
0.250
22.15
0.170
3.27
M10
W Act
0.669
16.25
0.190
22.98
0.620
27.43
0.760
2.43
0.270
0.51
M11
W Act
0.274
4.17
0.113
52.39
0.620
25.00
0.810
1.45
0.320
3.41
GEMMA-4-26B-A4B-IT
External
M1
> Flat
0.574
0.93
0.515
8.49
0.676
16.50
0.770
14.50
0.460
4.09
M2
> Flat
0.555
0.49
0.513
3.37
0.662
9.18
0.730
0.20
0.460
3.88
M3
@ Text
0.599
4.81
0.530
31.78
0.720
238.78
0.750
36.21
0.430
3.67
M4
 Struct
0.476
6.61
0.523
230.39
0.535
267.00
0.720
16.12
0.460
3.97
M5
 Struct
0.719
25.95
0.667
190.93
0.451
332.94
0.720
25.79
0.550
8.23
M6
ú Hier
0.592
1.42
0.593
17.19
0.507
62.76
0.250
22.00
0.400
6.50
M8
Z Refine
0.554
3.22
0.537
103.80
0.535
228.16
0.770
1.68
0.500
2.82
Internal
M10
W Act
0.688
5.17
0.110
6.91
0.577
10.38
0.460
1.36
0.450
4.24
M11
W Act
0.330
2.16
0.115
18.50
0.318
76.00
0.480
1.50
0.180
1.48
level re-prefill approximation of EpiCache, doubles NoMem on QWEN3-8B by re-prefilling only the
matched episode rather than the full trajectory buffer, and M7 achieves the table’s peak TSR of 32.1%
on QWEN3-32B-AWQ by distilling trajectories into compact, reusable strategies, significantly above
flat retrieval with M2 (21.6%, exact McNemar p=0.016, Appendix E.1). Both substrates share a
common operation: they suppress task-irrelevant tokens before retrieval, either by clustering raw
turns into episodes (M11) or by abstracting trajectories into reasoning templates (M7). Skill-based
agent memories take the same route and store reusable skills distilled from past trajectories [26, 39].
Substrates that lack this denoising step show inconsistent gains across backbones. On QWEN3-32B-
AWQ, flat retrievers range from slightly below NoMem (M2, 21.6 vs. 22.4) to well above it (M1,
27.6), and the text and structural stores (M3 26.9, M4 26.9, M5 23.1) likewise match or exceed
NoMem, yet none close the gap to the refinement winner M7 (32.1). These gaps to NoMem lie
within the bootstrap intervals of Appendix E.1, so we read them as descriptive. On QWEN3-8B,
however, flat retrievers straddle NoMem (M1 5.2 below, M2 6.7 above 5.7), and on GEMMA-4 the flat,
text, and hierarchical stores share the lead (10.4), suggesting that the value of raw-text retrieval on
embodied planning is backbone-dependent rather than universally harmful. On embodied planning,
retrieved trajectories compete for attention with the current observation and admissible-action list,
so on the Qwen backbones the substrate’s value lies in noise removal rather than recall. Memories
that compress raw experience into actionable abstractions help most, while raw retrieval gains less
because it dilutes the cue the policy depends on. This is consistent with the action bottleneck reported
for agentic RL, where the training signal concentrates on the few action tokens of a trajectory [40].
6

<!-- page 7 -->
Table 2: Memory substrates evaluated on ALFWorld-unseen and BigCodeBench-Hard. Within
each model band, green marks the best substrate value on a metric, red marks the worst. Pavg is
the mean per-task partial-success score. Bold marks the per-model performance winner (TSR for
ALFWorld, Pass@1 for BCB). M10 is omitted from both agent-centric benchmarks because the
cumulative context exceeds the tested context windows; M9 is omitted from the GEMMA-4 band
because it is incompatible with the A4B MoE routing.
ALFWorld-unseen
BigCodeBench-Hard
Model
Sub.
Family
TSR ↑Steps|S ↓
Pavg ↑Ep90
2
↓
E15 ↓
Pass@1 ↑Eavg
2
↓E15 ↓
QWEN3-8B
-
NoMem
5.7
12.2
13.5
13.2
488
8.1
3.8
4
M1
> Flat
5.2
5.9
6.6
16.1
672
9.5
5.0
5
M2
> Flat
6.7
6.0
9.4
15.7
647
10.1
4.9
5
M3
@ Text
5.2
8.3
8.4
16.3
653
8.1
5.3
5
M4
 Struct
7.5
7.9
8.5
14.8
605
10.1
4.6
5
M5
 Struct
9.0
17.4
12.5
15.7
620
15.5
28.3
28
M6
ú Hier
4.5
15.0
8.3
15.6
656
12.2
4.8
7
M7
Z Refine
7.5
13.7
9.6
16.0
629
12.2
4.6
17
M8
Z Refine
8.2
18.5
9.5
15.3
620
14.9
5.1
19
M9
j Weight
3.0
19.5
3.2
22.0
921
7.4
12.7
13
M11 W Act
11.9
14.2
14.5
13.5
553
13.5
16.8
17
QWEN3-32B-AWQ
-
NoMem
22.4
11.3
23.7
20.3
583
17.6
3.9
4
M1
> Flat
27.6
9.6
16.2
31.1
1.08k
18.2
5.0
5
M2
> Flat
21.6
10.8
15.4
30.8
1.09k
19.6
5.0
5
M3
@ Text
26.9
9.9
21.8
30.3
950
18.2
5.4
8
M4
 Struct
26.9
12.4
24.3
28.6
816
17.6
4.9
20
M5
 Struct
23.1
11.4
23.0
27.4
851
16.2
31.2
31
M6
ú Hier
23.9
9.9
22.8
26.8
817
16.2
4.4
7
M7
Z Refine
32.1
11.1
29.9
27.2
716
17.6
4.3
21
M8
Z Refine
22.4
12.4
21.3
28.0
886
13.5
4.6
22
M9
j Weight
29.9
12.1
27.4
21.4
612
14.2
14.6
15
M11 W Act
26.9
12.3
24.7
22.0
783
13.5
21.3
21
GEMMA-4-26B-A4B-IT
-
NoMem
7.5
11.3
17.3
16.4
671
14.2
19.8
20
M1
> Flat
10.4
15.0
16.3
21.6
786
18.2
21.9
22
M2
> Flat
9.7
11.5
17.2
21.4
753
19.6
20.6
21
M3
@ Text
10.4
14.8
14.9
20.5
781
14.2
23.4
23
M4
 Struct
8.2
14.5
13.9
22.5
942
18.9
22.4
23
M5
 Struct
4.5
8.5
9.4
19.9
749
20.9
45.6
46
M6
ú Hier
10.4
11.4
18.1
21.1
741
18.9
24.3
28
M7
Z Refine
8.2
10.1
17.8
21.1
788
16.9
24.1
37
M8
Z Refine
8.2
12.5
18.5
20.1
763
18.2
21.2
26
M11 W Act
9.0
11.7
20.1
17.1
710
16.9
31.6
32
On BigCodeBench-Hard the picture inverts because retrieved code snippets do not compete with the
task prompt, they extend it: a working solution to a related problem is reusable scaffolding rather
than a distractor. Retrieval therefore helps broadly on QWEN3-8B and GEMMA-4, with M5 leading
both (15.5% and 20.9% Pass@1) by surfacing structurally related code through its graph and vector
hybrid, and M2 lifts Pass@1 above NoMem on every backbone. Yet the cost trade-off is steep:
on QWEN3-32B-AWQ M2 (19.6%) overtakes M5 (16.2%) at roughly 1/6 the latency, and across
backbones M5 pays 2 to 6 times the inference cost of flat substrates, making it a strictly dominated
choice when latency matters. These Pass@1 gaps are small, so we read the BigCodeBench-Hard
rankings as descriptive and rest the cost argument on the latency gaps. The two benchmarks therefore
stress opposite memory operations: ALFWorld rewards substrates that abstract noise away before
retrieval, while BigCodeBench rewards substrates that retrieve broadly without paying for abstraction,
an asymmetry consistent with the attention shift of Section 5.2.
7

<!-- page 8 -->
Figure 3: Performance vs. latency across four benchmarks on QWEN3-32B-AWQ. (a) LoCoMo
and (b) LongMemEval-S: absolute P4. (c) ALFWorld-unseen and (d) BigCodeBench-Hard: ∆-
performance vs. inference-time overhead E2/ENoMem
2
(p90 in (c), mean in (d)) anchored at NoMem.
Figure 4: Retrieval breadth k scales oppositely on long-context QA versus sequential decision-
making. Top: LoCoMo (QWEN3-8B, n=1986, k∈{1, 2, 5, 10, 20}). Bottom: ALFWorld-unseen
(QWEN3-32B-AWQ, n=134, k∈{1, 2, 3, 4, 5}). green when the trend is in the preferred direction,
red otherwise. Panel (f) shows mean steps over all episodes, unlike P10, which averages successful
episodes only. Black dashed lines mark NoMem, shown as No Memory baseline in the legend.
5
Discussion
5.1
Performance–Latency Tradeoffs Across Substrate Families
Figure 3 plots every memory substrate against its per-query latency under a shared QWEN3-32B-
AWQ backbone. Panels (a, b) report absolute P4 on long-form dialog QA; panels (c, d) re-anchor at
NoMem so the y-axis becomes the gain over no-memory and the x-axis the inference-time overhead
E2/ENoMem
2
(p90 on ALFWorld, mean on BCB-Hard).
Disjoint Pareto frontiers across regimes. The QA frontier (a, b) rises from the flat indices through
M6, and through M3 and M10 on LoCoMo, to M5, which wins at 10 to 30× the latency of the
baselines. M6’s plotted latency is dominated by a one-off tree build absorbed by the first query
(Appendix F), and its steady-state per-query cost is comparable to the Flat baselines. The agentic
frontier (c, d) ends elsewhere, at flat retrieval on BCB-Hard (M2, +2.0% at 1.28× overhead) and
at the adapter M9 (+7.5% at 1.05×) and refinement-based distillation M7 (+9.7% at 1.34×) on
ALFWorld. That the quality ends of the two frontiers share no substrate confirms the divide of
Section 4.2: the regimes reward fundamentally different operations, recall over a stored corpus versus
concise procedural cues, so a substrate engineered for one provides no advantage at the other. Read
as an allocation rule, a QA deployment moves along its frontier from the flat indices through M6 to
M5, which buys the highest P4 at 10 to 30 times the baseline latency, while an agentic deployment
relies on M2 for code reuse and on M7 for embodied planning.
8

<!-- page 9 -->
Cost is heavy-tailed and frequently unrewarded. Additional latency rarely buys quality mono-
tonically: on LME-S, M4 at 234 s underperforms M2 at 7.3 s, and M9 at 172 s buys little quality
(P4=0.29). The asymmetry sharpens on agentic tasks, where M5, M9, and M11 incur 3.7 to 8.0
times overhead on BCB-Hard while landing strictly below NoMem (∆Pass@1 between −1.4% and
−4.1%). Substrate cost therefore reflects mechanism complexity rather than expected gain: heavy
machinery earns its overhead only when its mechanism aligns with the task bottleneck, and turns into
pure tax otherwise. Attributing cost to stages changes the picture further. M4 and M5 spend most of
their run time in the write phase (E14 of roughly 68–70K s and 56–58K s on LME-S, against mostly
under 5K s for M1, M2, and M10; Appendix F.2), so read-side accounting alone understates their cost.
Because M9 pays for adapter training in GPU time while most other substrates pay in auxiliary-LLM
tokens, we report wall-clock (E14) and token counts (E12) on separate axes rather than converting
them into one currency. Family labels predict performance only weakly (Flat is mediocre on QA
yet leads BCB-Hard; Refine spans M7 best on ALFWorld and M8 near the bottom on two panels),
ruling out family-level routing and motivating the per-substrate analysis we develop next.
5.2
Retrieval Scaling Reverses Across Regimes
Figure 4 sweeps retrieval depth k on LoCoMo with QWEN3-8B and on ALFWorld with QWEN3-
32B-AWQ. On LoCoMo, P4 at k=20 exceeds P4 at k=1 for every substrate: each retrieval raises the
chance of surfacing a gold evidence turn, and surplus context is passively ignorable because factual
QA only requires the model to find and extract. On ALFWorld the sign flips: task success falls with
k (M7 falls by about seven points between k=1 and k=5, while the flat retrievers M1 and M2 fall
below the no-memory baseline of 22.4%), and mean steps per episode rise slightly (panel f). Because
the dashed mean trend and its shaded band flip sign between the two sweeps, which also differ in
backbone, retrieval breadth rather than any individual substrate carries the reversal. The mean trend
rises at every step on LoCoMo and stays below its k=1 value at every larger depth on ALFWorld,
where M7 leads at every depth, so the reversal is not tied to one retrieval depth (Appendix B.2).
Figure 5: Response-token attention under M1
retrieval for (a) LoCoMo and (b) ALFWorld.
Retrieval shifts attention in both regimes, but
its consequence depends on where the an-
swer lives. As shown in Figure 5, we probe
the attention of the response tokens of QWEN3-
8B (eager attention, upper-half layers, head-
summed mass) under M1 retrieval and bin at-
tention into four regions: System, Retrieved,
task Context (transcript, trajectory, observation,
admissible actions), and Cue (question and next-
action prompt). On both tasks, growing k fun-
nels mass out of Context into Retrieved (Lo-
CoMo: 0.34 →0.10 vs. 0.05 →0.66; ALF-
World: 0.19 →0.17 vs. 0.34 →0.44): the
mechanism is identical, what differs is which
region carries the answer. On LoCoMo the load-
bearing facts live in the retrieved utterances, so siphoning attention toward them is precisely the desired
behavior and P4 rises. On ALFWorld the load-bearing region is the observation and admissible-action
list, so the same shift starves the decision and TSR falls; Cue mass also loses ≈4% between k=1
and k=5. The probe covers one backbone and M1, so it is consistent with the TSR decline of the
QWEN3-32B-AWQ sweep rather than a test of it. The implication for memory design is that retrieval
breadth is not a universal hyperparameter but a regime-conditioned one: any routing decision should
be informed by whether the prompt’s answer lives in retrieved memory or in the task context window.
5.3
Scalability Under Growing Input Context
Scalability is a third routing axis: substrates that win at moderate scale can become costly
at long horizons, and vice versa. Figure 6 sweeps content length on MAB Conflict Resolution
from 6K to 262K tokens. Most external substrates improve with scale: M8 climbs from 0.32 to
0.51 and M5 from 0.31 to 0.47, because longer histories give their write-side abstraction and entity-
relation updates more material to disambiguate which fact is current. Quality and cost grow together.
The refinement family, represented here by the harness approximation M8, gains the most quality
9

<!-- page 10 -->
but also the most latency, from about 1 s at 6K to about 98 s at 262K, the highest in the sweep,
because every refined bundle is prefilled at read time.
Figure 6: MAB CR scalability on QWEN3-32B-
AWQ: P4 (bars, left) and per-query latency (lines,
right, log) at 6K, 32K, 262K tokens.
The structural M4 and M5 and the full-context
M10 reach 60 to 75 s at 262K, and only the flat
indices stay under 10 s. Among the internal sub-
strates, M10 also gains in quality (0.27→0.48),
although at 262K its buffer exceeds the context
window and truncation keeps only the most re-
cent entries, which on this recency task drops
superseded facts; M9 stays at 0.17–0.22, lacking
any mechanism for selective temporal update.
History depth is a selection signal beyond the
current query. Beyond regime (Section 5.1)
and retrieval depth (Section 5.2), the substrates
whose quality grows most with history (M8, M5, M10) pay one to two orders of magnitude more
latency at 262K, while the flat indices stay cheap but gain less. A substrate optimal for short sessions
can thus become a liability over a long-running agent’s lifetime.
NO SUBSTRATE WINS ALONE: COMPOSITION IS A PATH TO UNIVERSAL MEMORY
The three diagnostic axes of Sections 5.1–5.3 converge: no single substrate can simultaneously
serve recall over long histories, action selection under attention pressure, and graceful scaling
to long horizons, because these regimes reward qualitatively different operations. A more
promising path than a better single substrate is a multi-substrate or multi-agent memory system
composed by role, in which refinement substrates curate abstractions, structural and text
substrates hold facts, and activation and flat substrates preserve raw experience. Substrate
selection is therefore a design axis of the harness. Choosing a substrate per observable regime
beats the best fixed substrate on our benchmarks, and an ideal selector over two or three
heterogeneous substrates shows how much a finer router could still gain (Appendices E.3
and E.4).
6
Related Work
Memory-augmented LLM agents.
Agent memory systems span a broad substrate design space,
from external stores (vector indices, text buffers, knowledge graphs, hierarchies, episodic narratives,
distilled skill memories [41, 31, 30, 29, 42, 23, 24, 43, 26]) to internal stores (parametric updates [27]
and KV-cache activations [11, 28]), with hybrids combining several [8, 44, 45]. Most systems
commit to a fixed configuration at design time; we instead isolate the substrate as the experimental
variable and identify when each is preferable.
Memory evaluation benchmarks and practices.
Existing benchmarks cover user-centric [15,
16, 32, 46, 47] and agent-centric settings [33, 34, 48], but the two regimes are typically evaluated
in isolation, and evaluations emphasize end-task accuracy while omitting deployment-critical di-
mensions such as write cost, latency, storage, and management overhead. Our harness addresses
both gaps; details are in Appendix G.
7
Conclusion
We presented a unified metric suite and a controlled harness evaluation of agent memory across
11 substrates, three backbones, four benchmarks, and 26 metrics. The optimal substrate reverses
between long-form QA and agentic decision-making and shifts again with history depth. These
reversals make substrate selection a design axis. Choosing a substrate per observable regime beats
the best fixed substrate on our benchmarks, a router that reads only the question embedding gains
on LoCoMo when its training data come from the same conversations, and most of the gap to
an oracle selector remains open.
10

<!-- page 11 -->
Acknowledgments and Disclosure of Funding
We thank the anonymous reviewers for their constructive feedback. This work is supported by
the BDSC Lab at the University of Illinois Chicago through U.S. National Science Foundation
(NSF) grant POSE-2346158. It is also supported in part by NSF CAREER Award 2337877; the
Schmidt Sciences Award on AI & Advanced Computing through the Science of Trustworthy AI
program; and the University of Washington Tech Policy Lab. Any opinions, findings, conclusions,
or recommendations expressed in this material are those of the authors and do not necessarily
reflect those of the NSF or Schmidt Sciences.
