
<!-- page 1 -->
VeriGraph: Towards Verifiable Data-Analytic Agents


                                                                    Jiajie Jin1∗, Zhao Yang1∗, Wenle Liao1 , Yuyang Hu1 ,
                                                                Guanting Dong1 , Xiaoxi Li1 , Yutao Zhu1 , Zhicheng Dou1†
                                                           1
                                                             Gaoling School of Artificial Intelligence, Renmin University of China
                                                                             {jinjiajie, dou}@ruc.edu.cn
arXiv:2606.16603v1 [cs.CL] 15 Jun 2026




                                                                                         Abstract
                                                     LLM-based agents have demonstrated strong capabilities in data-intensive an-
                                                     alytical tasks, yet their outputs are rarely verifiable: a reliance on linear text
                                                     trajectories makes their reasoning difficult to audit. In particular, deterministic
                                                     computations over raw data and semantic deductions over natural-language claims
                                                     are often entangled in an unstructured stream, leaving numerical conclusions hard
                                                     to reproduce and qualitative judgments hard to inspect. To address this, we pro-
                                                     pose VeriGraph, a traceable neuro-symbolic reasoning framework that enables
                                                     agents to construct an explicit heterogeneous evidence directed acyclic graph
                                                     (DAG) during execution. VeriGraph introduces three evidence-expansion primi-
                                                     tives, namely computational, grounding, and derivational expansion, to connect
                                                     raw data, interpreter variables, computed results, and natural-language claims in a
                                                     unified graph. Under this formulation, structural traceability is reduced to graph
                                                     reachability from raw data sources to terminal claims, while semantic support
                                                     is measured by claim-level evidence evaluation. To improve graph construction,
                                                     we further design a graph-based policy optimization strategy with a composite
                                                     reward that jointly supervises answer correctness, computational integrity, and
                                                     derivational coherence. Experiments on four benchmarks show that VeriGraph-
                                                     8B achieves the highest overall score among all baselines. More importantly,
                                                     VeriGraph produces auditable evidence graphs with substantially stronger claim
                                                     grounding, achieving a 87.61% Grounding Rate under our claim-level evidence
                                                     support evaluation. These results suggest that explicit evidence-graph construction
                                                     is a promising path toward verifiable data-analytic agents. Our code is available at
                                                     https://github.com/ignorejjj/VeriGraph.


                                         1     Introduction
                                         Large Language Model (LLM)-based agents [55, 32] have recently demonstrated strong capabilities
                                         in tool use [49, 46, 39], code generation [18, 19], and multi-step reasoning [21, 27]. A particularly
                                         impactful application of these capabilities is the data-analytic agent, which couples an LLM with a
                                         code interpreter to tackle data-intensive analytical tasks such as financial analysis [22, 20] and data
                                         science [38, 52]. In such tasks, however, trustworthy generation requires more than final-answer
                                         accuracy [22, 51, 30]: outputs must be verifiable, i.e., users must be able to check how each conclusion
                                         is obtained, especially when the answer depends on external data, numerical computation, and multi-
                                         step interpretation [60, 15]. For instance, a claim like “Q3 revenue grew 12.3% year-over-year” is
                                         trustworthy only when the number is computed from the underlying transaction tables rather than
                                         asserted by the model, and that computation is exposed for the reader to verify. This entails two
                                         evidence requirements. Quantitative claims must be reproducible from raw data through deterministic
                                         computations, and qualitative judgments must be grounded in inspectable reasoning chains.
                                             ∗ Equal contribution.
                                             † Corresponding author.




                                         Preprint.

<!-- page 2 -->
Query: Analyze Nvidia (NVDA) stock price trend                                   Data Source:      NVDA-25-Report,                 Market-DB
 (a) Linear Reasoning Paradigms ( ReAct / CodeAct )
                                                                                                                                           Final
   Query             Thought             Action          Observe            …          Thought        Action              Observe
                                                                                                                                          Answer

                                                                                                        Untraceable
 (b) VeriGraph (Ours)                                            Agent-based Evidence Graph Construction                   End-to-End Verifiability
                                TotalRev                                                             c2: DCShare = 89.7%
                                                                                                                                         c3: High DC
                                                                DCShare                                                                  Dependence
           Extract             Calculate data center                Grounding                       Derive insights
           revenue                revenue share                    claims in data
NVDA report
                                DataCenterRev                                                      c1: DCRev = $193.7B

           Node Types           Data Node          Claim Node             Edge Types         Computational            Grounding       Derivational


      Figure 1: Comparison between our proposed VeriGraph and linear reasoning paradigms.


Current agent paradigms provide little support for this requirement. As illustrated in Figure 1, prevail-
ing frameworks [49, 46] solve problems through a linear trajectory of thought–action–observation
steps and ultimately expose only a final answer. This linear transcript entangles two forms of evi-
dence that should be tracked separately. First, intermediate computational artifacts (e.g., interpreter
variables) appear only as transient observations, so numerical claims lose their programmatically
recoverable provenance [13, 51]. Second, the semantic steps that transform computed values into
higher-level judgments remain in free-form text, making supported reasoning difficult to distinguish
from confabulation [16, 3, 11, 31]. Recent data-agent work [38, 51, 48] improves end-task accuracy
within this paradigm, but still leaves evidence construction outside the learning objective.
Our key observation is that data-intensive reasoning naturally spans two coupled spaces: a determin-
istic code space, where raw data undergo numerical transformations, and a semantic reasoning space,
where computed results are interpreted and synthesized into higher-level judgments. The provenance
crossing these spaces is better represented as a DAG than as a linear transcript. Motivated by this
view, we propose VeriGraph (Verifiable Evidence Graph), a traceable neuro-symbolic reasoning
framework that reformulates the agent’s objective from emitting an unstructured text stream to incre-
mentally constructing an explicit heterogeneous evidence DAG. Its data nodes preserve executable
provenance over interpreter variables and computed results, while its claim nodes expose semantic
derivations among natural-language facts and judgments.
To construct the graph during execution, VeriGraph introduces three reasoning primitives aligned
with the graph’s expansion modes: computational expansion, which automatically traces variable
dependencies in executed code; grounding expansion, which anchors a computed value as an atomic
claim with deterministic, re-executable provenance; and derivational expansion, which derives a
new claim from established premises with an explicit justification. These primitives are embedded
directly in the agent’s code action space, allowing computation and evidence construction to proceed
in one interaction loop. Under this formulation, traceability reduces to graph reachability (§3.2): a
conclusion is verifiable if and only if every constituent claim can be traced backward through the
graph to raw data sources. Rather than claiming to completely eliminate hallucinations, VeriGraph
makes the reasoning topology explicit so that failures can be localized to the precise unsupported
computation, grounding, or derivation step.
Training then focuses on making graph construction reliable rather than merely imitating trajectories.
We use synthesized graph-augmented trajectories only as a cold-start stage, teaching the model the
basic syntax of the expansion primitives before policy learning. The central challenge is graph-level
credit assignment: outcome-only rewards judge the final answer but ignore whether it is supported
by connected computations and justified derivations. We therefore introduce graph-based policy
optimization, whose composite reward mirrors the graph’s layered architecture and decomposes credit
across answer correctness, computational integrity, and derivational coherence (§3.4).
We evaluate VeriGraph on four data-intensive benchmarks, including TableBench [47], InfiAgent-
DABench [14], DSBench [23], and DAB-Step Research [8]. VeriGraph-8B achieves the highest
Overall score among evaluated baselines while producing explicit evidence graphs, suggesting
the effectiveness of structured evidence construction for data-intensive reasoning. We evaluate


                                                                            2

<!-- page 3 -->
verifiability on a second axis with Grounding Rate (GR), which decomposes each answer into atomic
claims and measures what fraction can be recovered from the evidence artifact exposed by the method.
The core contributions of this paper are summarized as follows:

• A traceable neuro-symbolic reasoning framework with an explicit evidence graph. We propose
  VeriGraph, which externalizes an LLM agent’s implicit reasoning into an executable heterogeneous
  evidence DAG via computational, grounding, and derivational expansion primitives, enabling
  conclusions to be traced back to raw data and deterministic computations.
• Graph-based policy optimization for auditable reasoning. We identify graph-level credit
  assignment as the key training challenge and design a composite reward whose terms mirror the
  graph’s layered architecture, jointly supervising answer correctness, computational integrity, and
  semantic coherence of derivational edges.
• Comprehensive experimental validation. On TableBench, DSBench, InfiAgent-DABench, and
  DAB-Step Research, our 8B VeriGraph achieves the highest Overall score among all baselines.
  We further show through grounding analysis and ablations that both graph-structured primitives
  and graph-aware rewards are essential to traceability and accuracy gains.

2     Related Work
LLM Agents for Data-Intensive Reasoning. LLM agents equipped with code interpreters or
SQL engines are widely used for data-intensive analysis [49, 46, 33]. Existing work improves them
by redesigning agent pipelines [12, 29, 52, 13] or scaling task-specific training, from tabular fine-
tuning [47, 48, 44] to trajectory synthesis [38, 51] on various benchmarks [47, 23]. However, these
systems largely optimize the accuracy of the final-answer on flat trajectories [49, 46, 38, 51], leaving
implicit the links between code variables and supported claims. Consequently, even strong data
agents [13, 51] remain difficult to audit. VeriGraph addresses this traceability gap by constructing a
DAG of executable evidence rather than a linear transcript.

Verifiable Generation and Structural Reasoning. Trustworthy-generation work mainly pursues
textual attribution and post-hoc verification, including citation or evidence grounding [11, 31, 26]
and retrieval mechanisms [36, 1, 34, 6]. These methods improve semantic support, but typically treat
evidence as text spans rather than deterministic computations with variable provenance. Structural
reasoning systems compile problems into programs or symbolic queries [10, 2, 17, 53], while verifier-
based methods add stronger checks [3, 7]. Closest to our motivation, recent graph-based frameworks
evaluate tool-agent trajectories beyond final-answer matching [24], verify reasoning through DAG
node blocks [9], or reinforce medical reasoning with critical evidence graphs [35]. These works
contextualize the value of graph structure, but mostly use graphs to evaluate or reward reasoning
paths in general tool-use or domain-specific settings. VeriGraph instead makes a heterogeneous
evidence DAG the online action interface for data agents, coupling executable code provenance with
grounded and derived claims.

Reinforcement Learning for LLM Agents. Reinforcement learning has become a standard recipe
for training LLM agents [4, 40, 58], driving progress in mathematical reasoning [5, 41], search-
augmented QA [21, 43, 28], and coding [25, 37]. Data-analytic agents follow the same recipe,
optimizing GRPO-style objectives against final-answer correctness over flat trajectories [38, 51, 48,
40, 5]. However, outcome rewards cannot distinguish a correct answer supported by valid evidence
from one reached through unsupported claims. Process rewards such as execution correctness [51] or
tool-use efficiency [59] help supervise actions, but still ignore graph-level provenance. VeriGraph
lifts reward design to the evidence graph, rewarding answer correctness together with raw-data
connectivity and local derivation validity.

3     Methodology
3.1   Problem Formulation

We consider data-intensive analytical tasks specified by a tuple (q, F, d), where q is a user query,
F = {f1 , . . . , fn } is a set of heterogeneous data sources (e.g., CSV tables or databases), and d


                                                   3

<!-- page 4 -->
(a) Agent Loop                                  (b) Evidence Graph Expansion                                      Data Node         Claim Node
           Structured Observation 𝑺𝒕                   compute
                                                                                                               mkt                    df
                      {x: …}                      invMean = mkt[“DC_invest”].mean()

                                                       ground
      𝐻𝑡 history       𝑉t var info   𝐺t−1 graph   c4 = bind(
                                                    “Leading companies invest average
           policy 𝜋𝜃                 env 𝜺          of {inv:.1%} in data centers.“,
                                                    inv = invMean)

           Action 𝜶𝒕 (executable code)                 derive
                                                  c7 = infer(
                                                    premises=[c2,c5],
                                                                                                                          selected
                                                    reasoning=“Since 62%>48% by 14pp…”,
       compute            ground       derive       conclusion=“Nvidia invest high …”)                                      node


  (c) Graph-Based Policy Optimization                                                    Graph-Aware Reward
                                                     (1)        𝑅outcome         final                         +
              𝑟 (1)                               𝐺𝑇                                    ∗                                       𝑅𝑜
                                                           rubric-based judge subgraph 𝐺𝑇
                                                   (2)
                                                                𝑅process          𝛼1     𝛼2       𝛼3      𝛼4         𝛼T
      𝜋𝜃      𝑟 (2)                               𝐺𝑇                                                                                         ∑
                                                            per-step exec acc                                   …                𝑅𝑝
                      …
              𝑟 (𝑛)                                  (𝑛)            𝑅infer                             +1: correct
                                                  𝐺𝑇
                                                            verify each infer
                                                                                (𝑝i , 𝑟i , 𝑐i )        - 1: hallucination
                                                                                                                                 𝑅𝑖
                      VeriGraph Rollout
                                                           policy update

Figure 2: Overview of the VeriGraph framework: The agent iteratively generates code to construct a
heterogeneous evidence DAG, optimized via a graph-aware composite reward.


denotes task-specific metadata. Given a ground-truth answer a∗ , the goal is to produce a response o
that is not only accurate, but also auditable: every factual or numerical claim in o should be supported
by evidence ultimately originating from F.
Standard data agents instantiate this task as a ReAct-style interaction [49, 46] with a stateful execution
environment E (e.g., a Python interpreter). At step t, the agent emits a natural-language Thought τt
and a code Action αt , then receives an Observation zt = E(αt ). The interaction history to step t is:
                                                                                
                         ht = q, F, d, τ0 , α0 , z0 , . . . , τt−1 , αt−1 , zt−1 ,                      (1)
and the agent samples (τt , αt ) ∼ πθ (· | ht ) until termination or a maximum of T rounds. We retain
this interaction interface, but reinterpret the rollout as incrementally constructing an evidence graph
G. A response is verifiable only when every claim in o is traceable to the raw sources in F.

3.2    Overview of VeriGraph

As illustrated in Figure 2(a)–(b), VeriGraph couples a standard agent loop with explicit graph
maintenance: each action observes the current history, namespace, and partial graph, then expands
the evidence DAG while solving the task. We instantiate this evolving structure as a heterogeneous
DAG and formalize auditing as tracing terminal claims back to raw data.
We define the evidence graph as a DAG G = (V, E) whose vertex and edge sets are each partitioned
into heterogeneous types:
                              V = Vdata ∪ Vclaim ,         E = Ecomp ∪ Eground ∪ Ederive .                                                    (2)
Here, Vdata contains raw sources and intermediate computational artifacts, while Vclaim contains
natural-language claims. The three edge types capture the provenance relations used in construction:
Ecomp ⊆ Vdata × Vdata records computational dependencies, Eground ⊆ Vdata × Vclaim grounds
artifacts into atomic claims, and Ederive ⊆ Vclaim × Vclaim records semantic derivations.

3.3    Evidence Graph Construction

Figure 2(b) illustrates one graph-expansion step. At each step t, the agent conditions on a structured
observation St = (Ht , Vt , Gt−1 ), where Ht is compressed recent history, Vt is the interpreter


                                                                4

<!-- page 5 -->
namespace, and Gt−1 is the current graph, and produces an action that simultaneously advances the
task and extends the graph:
            (τt , αt ) ∼ πθ (· | St ),   Gt = Gt−1 ∪ ∆Gtcomp ∪ ∆Gtground ∪ ∆Gtderive ,               (3)
                                                     | {z }    |        {z         }
                                                        auto-traced      agent-invoked

where ∆Gtcomp is extracted automatically from execution, while ∆Gtground and ∆Gtderive are created
by agent-invoked primitives embedded in αt : computational expansion tracks how artifacts are
produced, bind states what an artifact means, and infer records how the agent reasons over those
meanings. Full rollout pseudocode is provided in Appendix A.1.

Computational Expansion. Executing code automatically expands the code space. Let
NewVars(E, αt ) denote the set of variables created or modified by action αt , and Deps(v, αt )
the variables read to compute v. The computational subgraph update is:
                                                                                    
       ∆Gtcomp = NewVars(E, αt ), (u, v) | v ∈ NewVars(E, αt ), u ∈ Deps(v, αt ) . (4)
                                       

In practice, NewVars comes from pre/post namespace snapshots and Deps from a static AST walk
over αt (no sys.settrace; Appendix A.2).

Grounding Expansion. The bind primitive externalizes the semantic interpretation of an exe-
cutable artifact. It grounds a runtime variable as an atomic claim whose content is expressed in
natural language. Given a data node vd ∈ Vdata and a natural-language description l of its value:
                       vc = bind vd , l , ∆Gtground = {vc }, {(vd , vc )} ,
                                                                        
                                                                                                  (5)
where vc ∈ Vclaim is a new atomic claim node. Because bind can be applied only to existing artifacts,
every grounded claim is anchored to executable evidence. This runtime check enforces provenance,
not semantic truth: a misleading description of an existing artifact would still be exposed as a specific
grounding edge that must be inspected by the downstream judge or auditor.

Derivational Expansion. The infer primitive externalizes the agent’s natural-language reasoning
over established claims. Rather than introducing new executable evidence, it explicitly records how a
higher-level conclusion is derived from a set of premises. Given premises P ⊆ Vclaim , a reasoning
annotation r, and a derived conclusion c:
                                                                                      
             vnew = infer P, r, c , ∆Gtderive = {vnew }, (p, vnew ) | p ∈ P .
                                                               
                                                                                                  (6)

This renders each derivational step explicit and auditable.

Terminal Extraction. Generation concludes when the agent invokes a dedicated
submit_answer(Vfinal ) primitive that designates a subset of established claims as terminal
nodes:
             Vfinal ⊆ Vclaim , G ∗ = AncestorsG (Vfinal ), o = Compose(Vfinal , G ∗ ).         (7)
                         ∗
The ancestor subgraph G induced by backward traversal from Vfinal retains only the nodes and edges
supporting the final response, yielding a compact evidence chain. Because bind references only
existing variables and infer only prior claims, G remains acyclic throughout execution.

3.4   Graph-Based Policy Optimization

Given the evidence-graph construction process above, the central training question is how to make
the agent learn not only to answer the task, but also to leave behind a faithful support graph. Standard
outcome-supervised RL provides only a terminal signal, e.g., whether the final answer is correct.
For our setting, this signal is under-specified: the intermediate objects that determine traceability
are evaluated only indirectly. Therefore, a rollout may receive similar final-answer feedback despite
failed executions, unsupported semantic jumps, or incomplete provenance chains, making it difficult
to assign credit to graph-building decisions that actually determine evidence quality.
We address this with graph-based policy optimization, which aligns reward assignment with the
order in which the graph is constructed, as illustrated in Figure 2(c). For each rollout that produces


                                                    5

<!-- page 6 -->
Table 1: Performance on four data-intensive benchmarks. Traceability reflects an output’s structural
capacity for evidence tracing: Comp. (computational provenance) and Deriv. (derivational prove-
nance). GR measures claim support recoverable from the method’s exposed evidence artifact.

                     Traceability                           TableBench          DABStep-R
 Method                             DABench DSBench                                           Overall   GR
                     Comp. Deriv.                     Fact Num. Anal. Avg. Content Format

 Direct inference
 GPT-5.2               ✗      ✗      19.46   14.72    85.42 77.83 48.40 66.63   4.61   4.81    48.75     –
 Gemini-2.5-Pro        ✗      ✗      31.91   27.61    82.29 82.62 45.19 67.22   4.82   4.85    55.86     –
 Claude-4.5-Sonnet     ✗      ✗      32.30   25.77    87.50 85.39 53.64 72.61   4.80   4.64    56.27     –
 Claude-4.5-Opus       ✗      ✗      36.58   30.67    84.38 87.41 55.69 74.04   4.68   4.73    58.85     –
 Qwen3-32B             ✗      ✗      22.57   29.75    88.54 84.13 48.40 69.98   4.65   4.64    53.80     –
 Qwen3-30B-A3B         ✗      ✗      26.46   26.69    84.38 85.89 46.06 69.38   4.49   4.53    53.18     –

 ReAct data agents
 GPT-5.2               ✓      ✗      80.93   44.48    75.00 79.09 52.48 67.70   3.26   3.42    64.98    74.17
 GPT-5.4               ✓      ✗      87.16   53.07    77.08 84.63 62.10 74.52   3.71   3.62    72.01    78.52
 Claude-4.5-Sonnet     ✓      ✗      86.77   44.79    72.92 72.07 43.01 62.52   4.55   4.51    71.17    74.16
 Claude-4.5-Opus       ✓      ✗      89.49   53.07    86.15 86.46 57.43 74.40   3.67   3.92    73.22    73.57
 Qwen3-8B              ✓      ✗      80.54   38.04    60.42 72.54 52.19 62.80   3.39   3.41    62.35    59.52
 Qwen3-Coder-30B       ✓      ✗      58.37   28.53    65.62 60.15 35.86 50.78   3.21   3.52    51.25    73.86
 QwQ-32B               ✓      ✗      80.54   46.01    77.08 70.03 51.31 63.16   3.20   3.20    63.43    69.89
 Qwen3-32B             ✓      ✗      84.82   56.44    78.12 79.09 50.73 67.34   3.81   3.72    70.98    71.95
 Qwen3-30B-A3B         ✓      ✗      83.66   47.24    68.75 72.54 51.60 63.52   3.09   3.21    64.36    64.08

 Specialized data agents
 DataMind              ✓     ✗       83.27   14.72    73.96 82.12 50.73 68.94   2.47   2.86    55.06    71.64
 DeepAnalyze           ✓     ✗       75.60   47.64    80.21 71.92 50.40 67.51   3.61   3.93    66.54    61.35
 VeriGraph-8B          ✓     ✓       85.99   66.43    87.23 83.63 57.78 73.58   3.31   3.56    73.68    87.61



GT , training observes three objects created by the policy: the action sequence, the derivational
expansions, and the extracted terminal evidence subgraph. We attach rewards to these objects
at three corresponding granularities: action-level execution rewards supervise the computational
backbone, edge-level verification rewards supervise infer expansions, and a terminal outcome
reward supervises whether the selected evidence subgraph supports the final answer.

Cold-Start via Trajectory Distillation. Base models are pretrained with result-oriented objectives
and cannot natively emit the intermediate evidence graphs our framework requires, leaving the RL
reward signal too sparse to optimize from such an initialization. We therefore introduce a cold-start
stage that distills trajectories from a strong teacher operating inside the full VeriGraph runtime,
yielding roughly 36K supervised examples after rejection sampling and rule-based filtering.
We organize these examples at two complementary granularities. The first granularity consists
of atomic samples, each isolating a single primitive that the agent must master, including next-
action prediction under compressed observations, first-step planning from the user query, and final
report generation from a completed evidence subgraph. The second granularity consists of full
trajectories, which preserve the end-to-end construction of an evidence graph and expose the model
to long-horizon dependencies. To keep the training distribution faithful to inference, each retained
trajectory is replayed through the runtime so that its intermediate results are recovered under the
same sliding-window compression used at deployment.
Training proceeds as a two-stage curriculum. The atomic stage shuffles the three types of samples so
that the model internalizes the syntax and post-conditions of each primitive without entanglement.
The trajectory stage then composes these primitives into coherent multi-turn graph construction. This
separation also enables the ablation in §4.4 to attribute gains to the two stages independently. Further
details on data construction and training are provided in Appendices B.1.1 and B.2.

Graph-Aware Reward Design. Concretely, the three rewards supervise progressively coarser
objects produced by the same rollout: actions {αt }Tt=1 , derivational expansions I = {(Pi , ri , ci )}i ,


                                                      6

<!-- page 7 -->
and the terminal evidence subgraph G ∗ from Eq. 7. We therefore use a composite reward that follows
the construction order of the graph itself:
               R(τ, GT ) = Rprocess ({αt }Tt=1 ) +          Rinfer (I)         + Routcome (G ∗ , q, a∗ ) .           (8)
                           |        {z        }             | {z }               |        {z          }
                             computational integrity   derivational validity      terminal subgraph quality

The relation among the three terms is hierarchical: Rprocess keeps the computational backbone
executable, which is a prerequisite for valid bind operations; Rinfer then checks whether the resulting
claim graph contains justified semantic transitions; Routcome finally scores whether the selected
terminal subgraph actually answers the task faithfully. We do not introduce a separate grounding
reward: a bind call is accepted only when it references an existing runtime artifact, so grounding
validity is enforced structurally by the environment.
The process term operates at action level and aggregates per-step execution feedback over the
computational backbone:
                                                  T
                                         1X
                              Rprocess =       I[exec(αt ) = success].                                               (9)
                                         T t=1
This term encourages the policy to produce executable code paths and stable intermediate variables,
rather than reaching the correct answer through brittle or partially failed traces.
The inference term operates at the derivational-edge level. For each infer invocation i =
(Pi , ri , ci ) ∈ I, an external verifier checks whether conclusion ci follows from premises Pi un-
der reasoning annotation ri :
                1 X
  Rinfer =            Verify(q, Pi , ri , ci ), Verify(·) ∈ {−0.5, +1}, Rinfer := 0 if I = ∅. (10)
               |I|
               i∈I
This term penalizes unsupported semantic jumps even when the final answer happens to be correct.
The outcome term operates at the graph-answer level. An LLM-as-judge scores the extracted terminal
subgraph together with the final answer against a task-specific rubric (Appendix C):
                      Routcome = I[terminal extraction] · Judge(q, G ∗ , a∗ ) / S,                                  (11)
where Judge(·) evaluates answer correctness, completeness, and faithfulness, and S is the maximum
rubric score.
We optimize the policy using DAPO [50], treating R(τ, GT ) as the trajectory-level return:
                         "    N                                                      #
                           1 XX             πθ (n)            πθ                    (n)
    J (θ) = E(q,F ,d)∼D            min           Â , clip         , 1−ϵl , 1+ϵh Â        ,                        (12)
                           N n=1 t         πθold             πθold
                                                                                                              (n)
where N is the group size and Â(n) the group-normalized advantage from R(τ (n) , GT ); per-tuple
verifier overhead is O(N (|I| + 1)), kept within ∼ 1.3× outcome-only rollout cost via batching and
a small dedicated verifier (Appendix B.2).

4     Experiments
4.1   Experimental Setup

Benchmarks and Metrics. We evaluate VeriGraph on four data-intensive benchmarks covering
three task types and multiple domains. Table QA: TableBench [47] (∼700 single-table questions
over fact-checking, numerical reasoning, and data-analysis subsets). Data Analysis: InfiAgent-
DABench [14] (257 single-CSV questions) and DSBench [23] (466 multi-table tasks with long
contexts). Multi-step Research: DAB-Step Research, a 100-case subset we curate from DABstep [8],
in which each task jointly reasons over tables and unstructured documentation. Accuracy on QA and
data-analysis tasks is judged by an LLM. For research tasks, an LLM judge scores each output on
Content and Format, following prior work [51]. We treat evaluation as two-dimensional: benchmark
scores measure answer correctness and completeness, while Grounding Rate (GR) measures
whether the answer’s stated claims are recoverable from the evidence artifact exposed by each method.
Detailed protocols and prompts are in Appendix C.3, with a cross-model consistency check for the
LLM-based judgments in Appendix D.4.


                                                        7

<!-- page 8 -->
Variant           Infi.   DS   Table DAB Overall GR              ∆                          VeriGraph (trained)       CodeAct @ Qwen3-32B
                                                                                              Prompt-Veri @ Qwen3-32B   CodeAct @ GPT-5.2
  Full VeriGraph-8B 85.99 66.43 73.58 3.31     73.68   87.61       —
                                                                                        1.0                                             1.0
  Training recipe                                                                       0.9                                             0.9
    w/o atomic SFT 82.75 57.28 67.61    3.49   69.34   72.33 −4.34
                                                                                        0.8                                             0.8




                                                                       Grounding Rate
    w/o traj. SFT   26.46 69.63 6.22    2.44   37.78   95.01 −35.90




                                                                                                                                          Task Score
    w/o RL stage    85.10 62.40 71.85   3.12   70.42   85.29 −3.26                      0.7                                             0.7
    outcome-only RL 84.05 65.52 64.62   2.15   65.35   76.46 −8.33                      0.6                                             0.6

  Backbone size                                                                         0.5                                             0.5
    VeriGraph-4B    81.25 65.91 68.44 2.88     68.28   69.41 −5.40                      0.4                                             0.4
    VeriGraph-14B   88.98 70.16 75.74 3.28     75.52   88.67 +1.84                      0.3                                             0.3
                                                                                              DABstep-R DSBench DABench TableBench

Figure 3: Left: ablation on various components and robustness across backbone sizes. Right:
Grounding Rate vs. task performance across four traceability settings, with task performance shown
as points and Grounding Rate shown as bars.

Baselines. We compare against three families of methods: (1) Direct inference: LLMs are fed
the input files and produce final answers; (2) ReAct data agents [49, 46]: equip the agent with a
Python tool in a ReAct loop; (3) Specialized data agents: data agents trained for data-intensive tasks,
including DataMind [38] and DeepAnalyze [51]. See Appendix C.2 for details.

Implementation. Main results use Qwen3-8B [45] as backbone, with at most 50 interaction turns,
8,192 generation tokens, and a 32,768-token context. SFT runs on 36K instances with MS-Swift [57]
(max sequence length 32,768, learning rate 1e−5). RL uses Verl [42] with DAPO [50], 8 rollouts per
prompt and learning rate 1e−6. Full details are in Appendix B.2.

4.2   Main Results

(1) Reaching the proprietary frontier under a stronger evidence contract. With only 8B parame-
ters, VeriGraph matches Claude-4.5-Opus ReAct on Overall (73.68 vs. 73.22). Crucially, this parity
is reached under a strictly stronger evidence requirement: VeriGraph is the only entry in Table 1
that simultaneously exposes computational and derivational provenance, and it attains the highest
GR (87.61, +14.04 over the strongest ReAct baseline). (2) Evidence quality holds even where
surface-level scoring is harshest. On DAB-Step Research, VeriGraph attains the highest GR among
all systems, despite Content/Format scores (3.31/3.56) that trail proprietary direct-inference baselines
(≥ 4.6). The gap stems from the answer being serialized from the terminal evidence subgraph rather
than written as free-form prose, which the LLM judge tends to favor in presentation. The same effect
is visible across all ReAct-style agents (e.g., Claude-4.5-Opus drops from 4.68/4.73 under direct
inference to 3.67/3.92 under ReAct), indicating a stylistic penalty on structured outputs rather than a
deficit in evidence support.

4.3   Traceability Analysis

Figure 3 (right) isolates the relation between task performance and claim grounding. (1) Reliable
grounding is not a by-product of tool use. CodeAct agents can reach competitive task scores, yet
their GR remains substantially below VeriGraph, showing that a correct-looking trajectory may still
leave many final claims hard to audit. (2) Prompted structure helps but is insufficient. Prompt-Veri
improves over flat CodeAct on grounding, but still trails the trained VeriGraph policy, suggesting that
models must learn when and how to materialize evidence rather than only be instructed to output
graph-like traces. (3) VeriGraph improves the accuracy–traceability tradeoff. It pairs the strongest
aggregate GR with strong task performance, supporting explicit evidence-graph construction as a
practical route to verifiable data analysis.

4.4   Ablation Studies

Figure 3 (left) ablates the training recipe behind evidence-graph construction. (1) Trajectory SFT is
the enabling stage. Removing it reduces Overall by 35.90 points and collapses TableBench from
73.58 to 6.22. This indicates that primitive-level imitation can make the model follow the graph
interface well, as reflected by its high GR (95.01), but it does not teach the long-horizon composition
of code execution, bind, and infer needed to solve tasks. The result illustrates why GR is evaluated


                                                               8

<!-- page 9 -->
Compute Edge    Ground Edge    Derive Edge                         DABstep-R     DSBench                               Data    Claim                                   Answer
                     Data Node    Claim Node                                   DABench     TableBench                              Compute     Bind                                  Infer
             Nodes                            39.9                1.0                                                                                          c2 : gap = 2

DABstep-R Edges                              38.9
                                                                                                                                   c1 : stockout in 4d                                  c3 : risk highest

                                                                  0.8                                                                        fmt(days)
                                                                                                                                                                     fmt(gap) argmax(risk)
             Nodes     12.5                                                                                                             dem 30                                          A runs out before refill
    DSBench Edges




                                                     Task Score
                                                                                                                                                                                             highest priority
                                                                                                                                                  /
                              17.1                                0.6                                                 120 inv
                                                                                                                                                      days 4                  risk 2             Prioritize
                                                                                                                                                                                                Warehouse A
             Nodes      13.6                                                                                                                                           ( ,         )
 DABench Edges                                                    0.4                                         table                                             gap      2              3            3
                               17.8                                                                                                                                                                  gap
                                                                                                                                                                                       lead
                                                                                                          WarehouseTable                                                     90                6            0
             Nodes        15.9                                    0.2                                                            lead                                        inv              days         risk
TableBench Edges                                                                                                         200             4               6                             15

                                      21.5                                                                                 inv    6
                                                                                                                                 20     lead     10      gap     0                      C (risk = 0)
                                                                                                                                                                                       dem
                                                                                                                                                 days           risk
                                                                  0.0                                                            dem
                                                                                                                                         B (risk = 0)
            0        10    20     30    40           50                 0      20         40         60
                      Avg Count per Graph                                    Graph size (node count)
             (a) Mean graph composition                                 (b) Task score vs. graph size        (c) Warehouse Restocking Case
Figure 4: Evidence-graph analysis. (a) Mean node and edge composition per benchmark. (b)
Smoothed task score versus graph size with uncertainty bands. (c) Example warehouse-restocking
DAG with the selected answer chain highlighted.

jointly with task performance: locally grounded claims do not imply a complete or useful answer.
(2) Atomic SFT stabilizes the graph interface. Omitting it yields smaller but consistent drops in
Overall (−4.34) and GR (to 72.33), suggesting that short primitive-level examples teach the local
preconditions and post-conditions needed for well-typed graph operations. (3) Graph-aware RL is
needed for verifiable gains. The SFT-only policy remains strong (70.42 Overall, 85.29 GR), while
outcome-only RL degrades both accuracy and grounding (65.35 Overall, 76.46 GR). This gap shows
that final-answer rewards can misalign optimization with evidence quality. Our composite reward
instead assigns credit to computation, evidence selection, and derivational validity.

5      Analysis
5.1      Graph Interpretability

Figure 4 analyzes the terminal evidence graphs produced by VeriGraph. (1) Graph topology reflects
the task regime. DAB-Step Research yields the largest graphs because many computed signals
must be promoted into narrative claims. By contrast, data-analysis benchmarks are dominated by
computational edges, while TableBench has a denser claim layer for semantic comparison over tabular
facts. (2) Graph size provides an internal difficulty signal. Task scores decline as terminal graphs
grow, indicating that larger graphs mainly reflect evidence burden, including additional quantities,
joins, comparisons, and cross-source reconciliation, rather than superficial verbosity. (3) Auditability
becomes local. In the warehouse case, the final recommendation can be traced backward through
typed computation, grounding, and derivation edges. This structure localizes potential failures to a
specific calculation, grounded statement, or inference step, instead of forcing reviewers to inspect a
long linear transcript.

5.2      Robustness Across Backbones

Applying the same recipe to Qwen3-4B and Qwen3-14B (Figure 3, left) shows that the benefit is not
tied to a single backbone size. (1) The graph interface transfers across scales. Even VeriGraph-4B
surpasses the vanilla Qwen3-8B ReAct agent in Overall score, indicating that the gains cannot be
explained by capacity alone. (2) Scaling helps but quickly saturates. Moving from 4B to 8B yields
a larger gain (+5.40) than moving from 8B to 14B (+1.84), placing the 8B model near a favorable
accuracy–cost frontier. (3) Different tasks stress different bottlenecks. TableBench continues to
improve with model size, whereas DAB-Step Research changes little from 8B to 14B, suggesting
that report-style synthesis depends on evidence coverage in addition to raw model capacity.

6      Conclusion
We presented VeriGraph, a neuro-symbolic framework that recasts data-intensive agent reasoning as
the incremental construction of a heterogeneous evidence DAG. Through computational, grounding,


                                                                                     9

<!-- page 10 -->
and derivational expansion primitives embedded in the code action space, VeriGraph unifies determin-
istic computation with semantic deduction and reduces structural traceability to graph reachability.
Built on Qwen3-8B, VeriGraph achieves the highest Overall score among evaluated baselines while
producing auditable evidence graphs. These results suggest that evidence structure should be treated
as a first-class optimization target, not merely as a post-hoc explanation attached to an answer.