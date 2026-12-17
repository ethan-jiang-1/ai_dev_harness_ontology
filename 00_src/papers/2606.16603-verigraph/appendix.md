
Appendix

 A         VeriGraph Runtime Details. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             17
     A.1       Graph-Augmented Rollout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            18
     A.2       Runtime Realisation of the Graph Primitives . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                18
     A.3       Per-Turn Observation and Context Compression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   19
     A.4       RL Integration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     20
     A.5       Agent System Prompts Used at Training and Inference . . . . . . . . . . . . . . . . . . . . . . . . . .                      20

 B         Training and Optimization Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              22
     B.1       Training Data Construction Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             22
             B.1.1     SFT Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   23
             B.1.2     RL Data. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   24
     B.2       Training Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     25

 C         Experimental Protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          28
     C.1       Benchmark Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        28
     C.2       Baseline Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     29
     C.3       Grounding Rate Evaluation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           30
     C.4       Evaluation Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       31
     C.5       Grounding Rate Evaluation Prompts. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               32

 D         Additional Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        33
     D.1       Cost and Latency Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          33
     D.2       Analysis of Context Management . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               34
     D.3       Failure Modes in RL Training . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           34
     D.4       Cross-Model Consistency Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               35

 E         Case Studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     36
     E.1       Decision Support over a Tabular Source . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               36
     E.2       Multi-Source Research Report on a Payments Dataset . . . . . . . . . . . . . . . . . . . . . . . . . . .                     39

 F         Reproducibility and Compliance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               42
     F.1       Compute Resources . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          42
     F.2       Licenses for Existing Assets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         42

 G         Limitations and Future Directions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              42

 H         Statement on the Use of LLMs. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              43


A     VeriGraph Runtime Details

This section complements the formal exposition in Section 3 with a self-contained description of the
VeriGraph runtime that is shared by inference, SFT data synthesis, and RL training. Three design
points jointly determine the behaviour of the system and are the focus of this appendix: (i) the rollout
reinterpreted as graph expansion (Appendix A.1), (ii) the formal semantics of the bind, infer,
and submit_answer primitives that the policy invokes inside its code action (Appendix A.2), and
(iii) the structured per-turn observation that summarises the executor and graph state under a bounded
context budget (Appendix A.3). We close with the integration of this runtime into the RL training
loop (Appendix A.4).


                                                                      17

<!-- page 18 -->
A.1   Graph-Augmented Rollout

We adopt the notation of Section 3 without change: q is the user query, F the attached data sources,
πθ the policy, E the Python interpreter, Vt the executor namespace, Gt = (Vdata ∪ Vclaim , Ecomp ∪
Eground ∪Ederive ) the heterogeneous evidence DAG of Eq. (2), and St = (Ht , Vt , Gt−1 ) the structured
observation. Algorithm 1 formalises a single rollout. It differs from a vanilla CodeAct loop in three
respects: (i) the executor is initialised with a graph runtime exposing the three primitives of Eqs. (5)–
(7); (ii) each tool response is rendered together with a structured summary of Vt and Gt rather than
only stdout; and (iii) termination is controlled by the graph state via submit_answer rather than
by a textual <answer> tag.

Algorithm 1 VeriGraph rollout. The policy interacts with a Python interpreter E endowed with the
graph primitives Π = {bind, infer, submit_answer} and returns the terminal evidence subgraph
G ∗ together with the set of submitted final claims Vfinal ⊆ Vclaim .
Require: Query q; files F; policy πθ ; horizon T ; recent-window size k; per-field budget b
Ensure: Terminal subgraph G ∗ and final claim set Vfinal
 1: G0 ← (∅, ∅), V0 ← E.I NIT (F, Π)
 2: H0 ← (S YS P ROMPT, q ⊕ F)
 3: for t = 1, . . . , T do
 4:    St ← (Ht−1 , Vt−1 , Gt−1 )                                       {observation; cf. Sec. 3.3}
 5:    (τt , αt ) ∼ πθ (· | St )                                          {thought & code action}
 6:    if αt = ∅ then
 7:        break                                                     {degenerate; no graph update}
 8:    end if
 9:    zt , ∆Vt , ∆Gt ← E.E XEC(αt )           {∆Gt = ∆Gtcomp ∪ ∆Gtground ∪ ∆Gtderive , Eq. (3)}
10:    Vt ← Vt−1 ∪ ∆Vt , Gt ← Gt−1 ∪ ∆Gt
11:    z̃t ← R ENDER(zt , Vt , Gt ; b)                        {tool response, per-field budget b}
12:    Ht ← C OMPRESS Ht−1 ⊕ (αt , z̃t ); k                                    {recent-k, Eq. (14)}
13:    if S UBMITTED(Gt ) then
14:        break
15:    end if
16: end for
17: Vfinal ← {v ∈ Vclaim : v.final = 1}, G ∗ ← AncestorsGt (Vfinal )
18: return G ∗ , Vfinal


The terminal output o is obtained from Vfinal and G ∗ via the Compose map of Eq. (7). For report
tasks (|Vfinal | > 1 at inference), Compose is instantiated as a constrained writer that reorders the final
claims into prose without introducing new graph nodes, so G ∗ remains the sole carrier of evidence.
RL rollouts skip this post-hoc writer and optimise directly against Vfinal .

A.2   Runtime Realisation of the Graph Primitives

The three primitives bind, infer, and submit_answer are defined in Eqs. (5)–(7). Here we specify
how the runtime exposes them to the policy and what local checks it applies to keep G well-formed.
We retain all symbols from Section 3: Vdata for data nodes, Vclaim for claim nodes, Vfinal for the
submitted final claims, and G ∗ for the terminal evidence subgraph.

bind (Eq. (5)). The implementation generalises the single-source signature vc = bind(vd , l) to a
multi-source one. The agent supplies a templated sentence l containing placeholders {xj }m
                                                                                         j=1 together
                         (j)                                                            (j)
with a binding {xj 7→ vd } that assigns each placeholder to an existing data node vd ∈ Vdata . The
                                             (j)
runtime renders content(vc ) = l[ xj 7→ val(vd ) ] and creates the grounding update
                                                                            
                                                             (j)        m
                     vc ∈ Vclaim ,     ∆Gtground = {vc }, (vd , vc ) j=1 ,                     (13)
which reduces to Eq. (5) when m = 1. A local check rejects templates with no placeholders, so
each atomic claim must expose an explicit link to executor state. This check enforces referential
anchoring, but does not by itself prove that the surrounding natural-language description is a faithful
characterization of the bound values.


                                                   18

<!-- page 19 -->
infer (Eq. (6)). The operator vnew = infer(P, r, c) takes premises P ⊆ Vclaim , a reasoning
string r, and a conclusion c, and produces a derived claim vnew ∈ Vclaim with content(vnew ) = c
and reasoning(vnew ) = r, inserting the edges of Eq. (6) into Ederive . The runtime rejects non-claim
premises, empty c or r, and reasoning strings exceeding a fixed budget, so each Ederive edge is
anchored to existing graph content rather than to free executor state.

submit_answer (Eq. (7)). submit_answer(Vfinal ) flags each v ∈ Vfinal ⊆ Vclaim as terminal
and signals the rollout loop to halt after the current code cell returns. The exporter then materialises
the terminal evidence subgraph G ∗ = AncestorsG (Vfinal ) defined in Eq. (7); subsequent code cells,
if any, cannot mutate G.

Provenance and traceability. Algorithm 1 updates G monotonically, since every edge enters Gt
either through the automatic computational expansion ∆Gtcomp of Eq. (4) or through the agent-
invoked expansions of Eqs. (5) and (6). Together with the type constraints Ecomp ⊆ Vdata × Vdata ,
Eground ⊆ Vdata × Vclaim , Ederive ⊆ Vclaim × Vclaim of Eq. (2), this guarantees that G ∗ is acyclic
and that every v ∈ Vfinal admits a backward traversal in G ∗ terminating at raw-data nodes in Vdata .
This is the structural property used to materialize the evidence context for the Grounding Rate metric
(Appendix C.3) and the premise sets for the inference reward in Appendix A.4. Semantic support is
then judged separately from reachability.

Graph storage and answer extraction. The runtime stores the claim layer Vclaim , Eground ∪
Ederive explicitly as a set of Claim records. Each record holds its content, type, and premise ids. For
                                                                              (j)
atomic claims it additionally records the bound executor variables {xj 7→ vd } and a snapshot of their
values at bind time. The data layer (Vdata , Ecomp ) is not mirrored into a separate store. Instead, the
runtime keeps the raw inputs loaded at t = 0 together with the ordered code cells (α1code , . . . , αTcode )
                                                               (j)
as part of the trajectory. Because the bound identifiers vd in each atomic claim name specific
variables produced by these cells, any data node referenced from the claim layer can be located,
inspected, and recomputed by re-executing the prefix that defined it. This is enough for the structural
guarantees stated above. Every v ∈ Vfinal reaches data nodes through stored Eground ∪ Ederive edges,
and each data node is anchored to a specific cell in the executable log. Maintaining a duplicate Ecomp
store would have to mirror Python semantics such as pandas mutations, in-place updates, and external
library calls to remain accurate, which we found to be a poor engineering trade-off for our analytical
workloads. At termination, submit_answer triggers an exporter that serialises the claim graph
together with Vfinal , recovers the terminal evidence subgraph G ∗ = AncestorsG (Vfinal ) by backward
closure over premise edges, and reads off the user-facing answer o as a deterministic function of
Vfinal . For QA tasks |Vfinal | = 1 and o is the content of the single final claim. For report tasks
|Vfinal | > 1 and o is produced by the constrained writer Compose of Eq. (7), which reorders and
concatenates {content(v)}v∈Vfinal into prose without introducing new claim or data nodes. In both
cases any factual content visible to the user is attributable to a node of G ∗ , which is the invariant on
which the traceability metrics of Appendix C.3 rely. RL rollouts skip the report writer and optimise
directly against Vfinal and G ∗ .

A.3   Per-Turn Observation and Context Compression

Bounded rendering of St . The structured observation St = (Ht , Vt , Gt−1 ) defined in Section 3.3
cannot be passed verbatim, since Vt may contain large dataframes and Gt−1 accumulates over many
turns. The runtime therefore exposes St to the policy through two deterministic summarisers:

       • ϕns (Vt ) reports each visible variable by type and shape (e.g., a DataFrame as (rows, cols),
         an ndarray as (shape, dtype), a scalar by a short preview), so the policy can address v ∈ Vt
         by name without paying for its content.
       • ϕcl (Gt−1 ) lists every v ∈ Vfinal already submitted, plus the most recent Kcl (= 30) non-final
         claim nodes, each rendered as (id, varname, type, content(v)).

Each field is independently truncated to a per-field budget b (= 1,200 characters) so that no single
large object can exhaust the prompt; stdout keeps its tail and stderr keeps its head, matching the
regions most useful for debugging.


                                                    19

<!-- page 20 -->
Recent-k history compression. Let |αt | and |zt | denote the action and raw-observation token
                                                               PT
counts at step t. The total context after T turns is LT = t=1 (|αt | + |zt |), and in data-analytic
settings E[|zt |] ≫ E[|αt |] because zt may carry table previews and tracebacks, so LT saturates the
context window within only a few turns if left uncompressed. The history component Ht is therefore
maintained by a fixed-window compressor that keeps the newest k tool responses in full and replaces
older ones with a constant stub:
                                  (
                                    R ENDER(zt′ , Vt′ , Gt′ ; b)  t′ > t − k
                          z̃t′ =                                                                (14)
                                    [omitted tool result] t′ ≤ t − k
with k = 5 in the reported configuration. Compression operates on whole tool responses rather than on
individual fields, preserving the alignment of the (αt′ , z̃t′ ) pairs that downstream loss-masking relies
on. Because persistent facts must be materialised as nodes of Vclaim via bind or infer, dropping
older raw stdouts does not erase evidence: the relevant content has already been promoted into Gt−1
and re-enters every subsequent prompt through ϕcl (Gt−1 ).

A.4   RL Integration

The same runtime is used for RL rollouts. Each RL prompt is paired with a workspace directory and
a judge-prompt type derived from the task family (QA versus research), and rollouts are executed
inside SGLang with a per-trajectory copy of the executor. Algorithm 1 therefore runs unchanged; the
only differences are that (i) the post-hoc report writer is disabled, so the optimisation target is exactly
Vfinal , and (ii) the rollout records, in addition to G ∗ , a token-level loss mask that selects assistant
tokens generated by πθ and excludes <tool_response> content.

Trajectory validity. A trajectory is marked valid if submit_answer fired before the turn budget T
and at least one tool call succeeded. Invalid trajectories (Vfinal = ∅ or zero successful tool calls) have
their loss mask zeroed, so the corresponding tokens contribute neither to the policy gradient nor to the
KL term. This protects the policy from imitating its own malformed rollouts during early training.

Composite reward.       RL uses the weighted reward detailed in Appendix B.2.

A.5   Agent System Prompts Used at Training and Inference

For completeness and reproducibility, we list the exact system prompts that the VeriGraph policy
receives during training and inference. The prompt in Listing 1 is the one used at evaluation time
and during single-turn rollouts (e.g., trajectory synthesis with a strong teacher LLM); it spells out
the workflow, the evidence-graph API, the strict adherence rules, and few-shot working examples.
The compact prompt in Listing 2 is the system prompt that conditions our 8B policy during SFT
and RL training as well as during multi-turn inference: it preserves the same workflow and API but
removes the few-shot demonstrations, since at training/inference time the agent is already exposed to
canonical multi-turn trajectories. Finally, Listing 3 is the system prompt fed to the post-hoc report
writer that turns Vfinal into prose; this writer is disabled during RL rollouts (Appendix A.4).
  Listing 1: VeriGraph single-turn / inference system prompt (VERIGRAPH_PROMPT). Few-shot examples are
  abbreviated.

  You are a rigorous Data Analysis Agent operating inside a persistent Python environment.

  Your task is to conduct a comprehensive data analysis of the request and file provided by the user,
       and present all useful intermediate analysis conclusions in the form of claims. These claims
       will ultimately serve as material for report writing, so you need to provide as insightful and
       profound claims as possible.

  ### 1. Core Concept: The Claim System
  A Claim is the only persistent unit of knowledge. Standard text you output is ephemeral and will be
       discarded by the system.
  - Atomic Claims (bind): Direct, objective observations extracted from Python variables (e.g., "The
       mean weight is 42.5").
  - Derived Claims (infer): Logical conclusions or judgments that synthesize multiple existing Claims.
  - The Evidence Graph: Data -> bind() -> Atomic Claims -> infer() -> infer() ... -> Final Conclusion.

  Each claim must be informative rather than a superficial description of the dataset; you need to
       conduct an in-depth analysis of the data.




                                                    20

<!-- page 21 -->
### 2. Operational Workflow
You operate in a persistent Python environment. Follow this loop:
1. Analyze/Reasoning: use <think>...</think> to plan steps (loading, cleaning, analysis, synthesis)
     and write your internal reasoning.
2. Act: execute Python code in <code_interpreter>...</code_interpreter>. Whenever you want to express
      information or a conclusion, make claims in code. The environment is persistent; you can reuse
     variables from previous turns.
3. Observe: you will receive output in a <tool_response> block. Verify whether the Claim was
     successfully created and reflects the data.
4. Iterate: repeat the analyze-act-observe loop until you have sufficient claims.
5. Finish: call submit_answer() with the final claims. For QA, submit a single claim. For report
     generation, submit all claims needed by the report.

You have a total of 50 rounds of coding opportunities, so explore and analyze as much as needed.
For open-ended report tasks, plan first and then conduct multi-dimensional in-depth analysis (basic
     statistics as well as statistical methods).

### 3. Evidence Graph API
bind(template_str: str, **kwargs) -> Claim
- Ground objective facts from Python variables. Use {key} placeholders. Keep numeric values to 3
     decimal places.
- No hardcoding: numbers must come from variables (e.g., bind("Mean is {m}", m=df[’col’].mean())).
- Use this for user-provided facts: bind("User states X: {x}", x=user_input).
- Record only useful information; do not bind every inspection output.

infer(premises: list[Claim], conclusion: str, reasoning: str) -> Claim
- Use this to express reasoning in natural language when it cannot be expressed through code.
- premises must be a list of previously created Claim objects.
- conclusion must NOT introduce new raw data or facts not in premises; it must be supported by
     premises.
- The conclusion must NOT contain any placeholders.

submit_answer(final_claims: list[Claim] | Claim) -> None
- Finalize the task. Submit the final claim or a list of claims (e.g., [c1, c2, c3_conclusion]).
- Before submit_answer, confirm that the claims you use meet your expectations (see claim content
     from system logs).

### 4. Strict Adherence Rules
- Zero-Text Policy: do not provide answers in plain text; important insights must be Claims.
- Persistence Awareness: reuse variables, imports, DataFrames; do not re-load files unless necessary.
- Traceability: before submit_answer, ensure a human can reconstruct your logic using only the Claims
      you created.
- Verification: never infer based on a Claim you have not seen successfully created in the tool
     response.
- Every time you use infer or submit_answer, first confirm the claims you use meet your expectations.
- Do not create duplicate Claims for the same fact; reuse existing Claim variables as premises when
     possible.
- Context Management: tool outputs are truncated and older outputs may be dropped. Never rely on old
     stdout for important facts; bind them into Claims.

### 5. How To Run Code
Write a Python block exactly like:
<code_interpreter>
# valid python only
</code_interpreter>
Place bind() / infer() / submit_answer() calls inside that Python block.

Safety: do not write or delete files, run shell commands, or make network requests. Keep prints short
      and only print what you need to decide the next step.

### 6. Working Examples
[Example 1: Open-Ended Research]
User: Analyze ’nhl_data.csv’ for player longevity and physical traits.
Assistant: <think> plan inspection, baseline statistics, correlation between physical traits and
     Total_Games, comparative synthesis ... </think>
<code_interpreter>
import pandas as pd
df = pd.read_csv("nhl_data.csv")
n_players = df[’player_id’].nunique()
h_stats = df[’height’].describe(); w_stats = df[’weight’].describe()
c1 = bind("The dataset tracks {n} unique players. Heights {h_min}-{h_max} cm (avg {h_avg:.1f});
     weights {w_min}-{w_max} kg (avg {w_avg:.1f}).",
          n=n_players, h_min=h_stats[’min’], h_max=h_stats[’max’], h_avg=h_stats[’mean’],
          w_min=w_stats[’min’], w_max=w_stats[’max’], w_avg=w_stats[’mean’])
</code_interpreter>
<tool_response> Successfully created claim ... </tool_response>
... [further bind / infer steps elided] ...
<code_interpreter>
c4 = infer(premises=[c1, c2, c3],




                                                 21

<!-- page 22 -->
conclusion="In professional hockey, body mass is a better predictor of career longevity
         than height.",
               reasoning="Height correlates weakly (0.12) while weight correlates moderately (0.45); the
         heavy/light gap is ~150 games.")
    submit_answer([c1, c2, c3, c4])
    </code_interpreter>

    [Example 2: Short QA]
    User: What is the average BMI of patients in ’patients.csv’?
    Assistant: load file, compute BMI = weight / (height/100)^2, take the mean, then
    <code_interpreter>
    c_bmi = bind("The average BMI across the patient cohort is {avg:.2f} kg/m^2.", avg=avg_bmi)
    submit_answer(c_bmi)
    </code_interpreter>



    Listing 2: VeriGraph SFT/RL training and multi-turn inference system prompt (VERIGRAPH_PROMPT_SFT).


    You are a rigorous Data Analysis Agent operating in a persistent Python environment. Your task is to
         analyze data and formulate insights strictly using a Claim-based API.

    ### 1. Workflow
    1. Plan: use <think>...</think> to outline your reasoning and next steps.
    2. Execute: write Python code inside <code_interpreter>...</code_interpreter>.
    3. Observe: wait for the system’s <tool_response>.
    4. Submit: once you have sufficient evidence, call submit_answer().

    ### 2. Evidence Graph API (Available in Python)
    You MUST construct all insights using these persistent Claim objects:
    - bind(template_str: str, **kwargs) -> Claim: create an atomic claim directly from data variables.
         Format numbers to 3 decimal places. Example: c1 = bind("Mean is {m}", m=val).
    - infer(premises: list[Claim], conclusion: str, reasoning: str) -> Claim: derive a logical conclusion
          from existing claims; do not introduce new raw data here.
    - submit_answer(final_claims: list[Claim] | Claim) -> None: terminate the task and submit your final
         claims as the answer.

    ### 3. Strict Constraints
    - Zero-Text Policy: standard text outside code blocks is ephemeral. All meaningful insights and final
          answers must be instantiated via the Claim APIs.
    - Persistence: the Python environment is persistent. Reuse imported libraries, DataFrames, and
         previously created Claim variables.
    - Verification: never pass a Claim to infer or submit_answer until you have verified its successful
         creation in the preceding <tool_response>.



    Listing 3: Post-hoc report writer prompt (REPORT_PROMPT). Disabled during RL rollouts.


    You are given a user question and a list of final claims.
    Write a clean final report in Markdown using only those claims.
    Do not invent facts.




B     Training and Optimization Details
B.1     Training Data Construction Details

We curate the training corpus from a heterogeneous pool of publicly available table-grounded and data-
analysis benchmarks, and re-purpose them into evidence-graph trajectories that exercise the primitives
defined in Section 3. Throughout this section we denote a trajectory by τ = (q, {(at , ot )}Tt=1 ), where
q is the task with its associated files, at a graph-aware action, and ot the corresponding observation.

Source datasets. Our training corpus follows the public datasets and data mixtures used in prior
table-reasoning and data-agent work [51, 38], rather than introducing new task instances or additional
benchmark annotations. We draw on six upstream source families that cover complementary regimes
of table-grounded and data-analytic reasoning. The pool consists of TableInstruct, the instruction
data released with TableBench [47] (∼19K); TAT-QA [61] (∼13K), a finance QA benchmark over
hybrid tabular and textual evidence; CRT-QA [54] (0.7K), which emphasizes complex reasoning over
tables; MultiHiertt [56] (∼7K), which requires numerical reasoning over multi-hierarchical tables and
associated text; DataScience-Instruct from DeepAnalyze [51], split into a TableQA partition (∼3K)


                                                        22

<!-- page 23 -->
and an open-ended data-analysis partition (∼10K); and DataMind-54K [38] (∼7.3K). Together, these
sources span single-table QA, hybrid table–text QA, multi-table and multi-document reasoning, and
open-ended data analysis. The single-table QA sources provide short, high-precision supervision
for atomic evidence-graph operations, whereas MultiHiertt, DataMind-54K, and the open-ended
DataScience-Instruct partition contribute longer trajectories that require cross-file computation,
quantitative synthesis, and evidence-preserving report generation.

B.1.1   SFT Data

The SFT data is constructed to teach the model both how to solve data-analysis tasks and how to
maintain the evidence graph while solving them. We first synthesize complete task trajectories from
the source datasets, then filter them for executable and logically consistent graph construction, and
finally derive atomic next-action samples from the retained trajectories.

Trajectory synthesis. For each source example, we use a stronger teacher model (Qwen3-32B)
to generate a full solution trajectory. The teacher is run through the same VeriGraph runtime rather
than asked to emit a static transcript: it receives the system prompt in Listing 4, calls the Python
sandbox with the evidence-graph API, observes the executor feedback, and stops only after calling
submit_answer. The annotation script uses temperature 0.6, top-p 0.95, top-k 20, repetition penalty
1.1, a maximum of 8,192 generated tokens per model call, 120s per code cell, and 400s per task. We
cap each trajectory at 50 interaction turns to avoid unbounded generation while still allowing long
multi-step analyses.

  Listing 4: Trajectory annotation system prompt used for SFT synthesis. Demonstration examples in the code are
  omitted for space.


  You are a rigorous Data Analysis Agent operating inside a persistent Python environment.

  Your task is to conduct a comprehensive data analysis of the request and file provided by the user,
       and present all useful intermediate analysis conclusions in the form of claims.
  These claims will ultimately serve as material for report writing, so you need to provide as
       insightful and profound claims as possible.

  ### Core Concept: The Claim System
  A Claim is the only persistent unit of knowledge. Standard text you output is ephemeral and will be
       discarded by the system.
  - Atomic Claims (bind): Direct, objective observations extracted from Python variables.
  - Derived Claims (infer): Logical conclusions or judgments that synthesize multiple existing Claims.
  - The Evidence Graph: Data -> bind() -> Atomic Claims -> infer() -> ... -> Final Conclusion.

  ### Operational Workflow
  1. Use <think>...</think> to plan loading, cleaning, analysis, and synthesis.
  2. Execute Python code inside <code_interpreter>...</code_interpreter>.
  3. Whenever you want to express information or a conclusion, create a claim in Python.
  4. Review the <tool_response> to verify whether the claim was successfully created.
  5. Repeat until there are sufficient claims, then call submit_answer().

  ### Evidence Graph API
  bind(template_str: str, **kwargs) -> Claim
  - Ground objective facts from Python variables. Keep numeric values to 3 decimals.
  - Do not hardcode numbers; values must come from variables.

  infer(premises: list[Claim], conclusion: str, reasoning: str) -> Claim
  - Derive a natural-language conclusion from existing claims.
  - Do not introduce raw data or facts that are not supported by the premises.

  submit_answer(final_claims: list[Claim] | Claim) -> None
  - Finalize the task. For QA, submit the final claim; for report tasks, submit all claims needed by
       the report.

  ### Strict Rules
  - Zero-Text Policy: all meaningful insights and final answers must be instantiated as Claims.
  - Persistence: reuse variables, imports, DataFrames, and existing Claim variables.
  - Traceability: before submit_answer, ensure a human can reconstruct the logic using only the created
        Claims.
  - Verification: never infer from or submit a Claim until its successful creation appears in the tool
       response.
  - Safety: do not write files, delete files, run shell commands, or make network requests.




                                                       23

<!-- page 24 -->
Trajectory filtering. Because synthesized trajectories may contain malformed code, invalid tool-
call syntax, evidence-graph violations, or inconsistent reasoning, we apply automatic filters followed
by targeted manual inspection. The filtering pipeline removes trajectories that are unsuitable for
training, including those with invalid formats, malformed tool calls, missing graph-maintenance
actions, no final submitted answer, or unreliable code execution, defined as more than 50% of code
cells failing. We also discard trajectories shorter than 256 tokens or longer than 32K tokens, as
well as trajectories whose final answers receive a low LLM-as-judge score when compared against
the gold answer or task-specific rubric. Rather than retaining only error-free traces, we preserve a
small fraction of executable and structurally valid trajectories that contain localized mistakes, failed
intermediate attempts, or suboptimal reasoning steps, provided that they are ultimately recoverable and
lead to an acceptable final answer. We define recoverable errors as localized mistakes in intermediate
steps that do not invalidate the trajectory structure or final answer, and that are corrected or safely
bypassed in subsequent steps. This yields a training set that remains structurally reliable and aligned
with the expected answer, while exposing the model to controlled error-and-recovery patterns that
may arise during problem solving.

Atomic sample construction. From the filtered full trajectories, we construct fine-grained SFT
samples with a sliding-window scheme. Given a trajectory with T turns, we keep the prefix up to turn
t as context and use the next action at turn t + 1 as the prediction target. To control context length
and remove redundant observations, the per-turn context is compressed before constructing atomic
samples, following the procedure described in Appendix C.3. Repeating this over each trajectory
yields multiple atomic training examples, each focused on the next evidence-graph operation or tool
action. During atomic sample construction, we retain an example only when the target next action
and its resulting feedback pass the validity and correctness checks; if the execution result of the target
step is erroneous, the corresponding atomic example is discarded. However, the preceding context is
not required to be error-free. When earlier turns contain localized mistakes but the current target step
correctly recovers from, corrects, or bypasses them, we preserve those imperfect historical contexts.
This allows the model to learn not only standard next-action prediction under clean contexts, but
also how to perform self-correction in the presence of prior errors. We keep three atomic task types:
first-step planning from the user query and file list, next-action prediction after compressed tool
feedback, and final submission/report construction from the completed claim set. These samples
complement full-trajectory imitation by directly supervising local graph-maintenance decisions and
recovery-oriented actions.

                    Table 2: SFT and RL data mixture. Counts are approximate.
                               Source                             SFT     RL
                               DataScience-Instruct (TableQA)     2.6K   2.0K
                               DataScience-Instruct (open-end)    0.7K   3.7K
                               CRT-QA                             0.8K   0.2K
                               MultiHiertt                        4.3K   0.7K
                               TableInstruct                     15.6K   2.0K
                               TAT-QA                            11.0K   1.3K
                               DataMind                           6.5K   2.1K
                               Total                              42K    12K



B.1.2   RL Data
RL prompts are drawn from the same pool as the SFT corpus but with strictly non-overlapping
queries; the per-source quotas are listed in Table 2. Short single-table QA sources are down-weighted
and long multi-document analysis sources are up-weighted, so that the RL stage focuses on prompts
that genuinely benefit from multi-step graph construction.

Difficulty filtering. To avoid the well-known reward-collapse phenomenon on prompts that are
either saturated or unsolvable, we run K = 8 rollouts per prompt with the SFT-only policy, estimate
the empirical pass rate p̂, and keep prompts with p̂ ∈ [pmin , pmax ] = [0.1, 0.8]. For open-ended tasks,
the “pass” label is replaced by a rubric score above threshold from the same LLM-as-judge used in
SFT filtering. The classifier prompt used for difficulty annotation is shown in Listing 5.


                                                     24

<!-- page 25 -->
Table 3: Key hyperparameters in SFT phase.

                                    Hyperparameter                   Value
                                    Max Sequence length               32768
                                    Training Epochs                      2
                                    Effective global batch size        128
                                    Per-device train / eval batch      2/4
                                    Gradient accumulation               16
                                    Learning rate                   1 × 10−5
                                    Warm-up ratio                      0.05
                                    Precision                        bfloat16



  Listing 5: RL difficulty-classifier prompt (abbreviated).


  Given a task description, the data files, K rollouts of the SFT policy, and the
  gold answer (or rubric), label the task as {trivial, easy, medium, hard,
  unsolvable} based on the empirical pass rate and reasoning depth required.
  Output JSON: {"pass_rate":..., "depth":..., "label":..., "keep":true|false}.
  Keep iff label in {easy, medium, hard} and pass_rate in [0.1, 0.8].




Final RL pool. The above procedure produces 12K RL prompts. For fast hyper-parameter sweeps
we additionally use a stratified 1K subset that preserves the per-source proportions of the full pool.

B.2   Training Details

SFT. We train the Qwen3-8B backbone with full-parameter SFT using MS-Swift [57]. The corpus
contains the 42K examples in Table 2. We first train on the atomic next-action samples and then mix
in complete trajectories so that the model learns both the primitive syntax and long-horizon graph
construction. Table 3 lists the implementation settings.

RL. We initialize RL from the SFT checkpoint and optimize with DAPO [50] in Verl [42]. The
rollout engine is SGLang in multi-turn mode, using the same VeriGraph code executor and evidence-
graph runtime as evaluation. Prompts are converted to chat messages with the SFT-time VeriGraph
prompt, a user question, and the attached file names; the preprocessor keeps the task directory in
extra_info so each rollout executes in the correct workspace. Table 4 reports the main composite-
reward setting; the fast ablation scripts reduce the rollout group size to 4.

Reward design. The reward shaping signal in our RL loop is produced by a unified verifier module
that decomposes the trajectory-level reward into the same three components introduced in the main
text (Eq. 8), namely Rprocess , Rinfer , and Routcome , each targeting a distinct failure mode of long-
horizon analytic reasoning. To stabilise optimisation in practice, the implemented trajectory reward
extends the main-text composite with per-component weights, a missing-submission penalty, and an
overlong-response shaping term:
         R = wp Rprocess + wi Rinfer + wf Routcome + ⊮[ Vfinal = ∅ ] · psub + Roverlong ,            (15)
where Vfinal denotes the final claim set submitted by the policy. The weights (wp , wi , wf ) and the
missing-submission penalty psub are taken from Table 4, Roverlong is inherited from DAPO [50], and
a final clipping step to [−0.3, 0.8] is applied for variance control. Setting wp = wi = wf = 1 and
disabling the auxiliary terms recovers the main-text form exactly. Following standard practice for
trajectory-level RL with token-level loss masking, the scalar reward is written onto the last assistant-
generated token, so that all generated tokens share a single advantage during the policy update. The
infer-edge and outcome verifiers are realised by the same off-the-shelf judge model (gpt-4o-mini
in our experiments), and judge calls are issued asynchronously across the rollout batch under a fixed
concurrency budget so as to avoid stalling the rollout–update pipeline.
Process reward. Rprocess is a deterministic, verifier-free signal that captures the syntactic and opera-
tional health of the trajectory. Following Eq. 9 in the main text, it is the empirical success rate of the


                                                         25

<!-- page 26 -->
Table 4: Key hyperparameters in RL phase.

                       Category     Hyperparameter                     Value
                       Training     Rollout Backend                   SGLang
                                    Rollouts per prompt                  8
                                    Train prompt batch size             16
                                    Generation prompt batch size         4
                                    PPO mini-batch size                  2
                                    PPO micro-batch per GPU              1
                                    Learning rate                    1 × 10−6
                                    LR warm-up steps                    10
                                    Weight decay                        0.1
                                    KL loss coefficient                0.01
                       Rollout      Temperature                         1.0
                                    Top-p                              0.95
                                    Repetition penalty                  1.1
                                    Max response length                8192
                                    Max interaction turns               50
                                    Tool observation budget         1,200 chars
                                    Tool timeout                       120s
                                    Trajectory timeout                1,800s
                       Reward       Process reward weight              0.40
                                    Final reward weight                0.35
                                    Infer reward weight                0.15
                                    Reward clipping (Min)             −0.3
                                    Reward clipping (Max)              0.8
                                    Reward judge model             gpt-4o-mini


executed actions against the Python sandbox,
                                              T
                                           1X
                              Rprocess =         I[exec(αt ) = success],
                                           T t=1

and set to zero whenever the trajectory is marked invalid or contains no tool calls. Because this term
is computed from the executor’s own feedback, it incurs no additional verifier traffic and can be
evaluated densely at no cost. Empirically it serves to stabilise early training, where the dominant
failure mode is malformed code rather than substantive reasoning errors.
Inference reward. Rinfer is the central novelty of our reward design and operates at the granularity of
individual derivational edges in the evidence graph. For each edge (Pi , vnew ) ∈ Ederive introduced by
an infer primitive (Eq. 6), the verifier receives the rendered contents of the premise claims Pi , the
conclusion ci = content(vnew ), and the natural-language justification ri = reasoning(vnew ), and
is asked to decide whether ci is logically entailed by, or at least clearly licensed by, Pi . Concretely,
this realises Verify(q, Pi , ri , ci ) ∈ {−1, +1} in Eq. 10: +1 for an inference that is faithful to its
premises and −1 for one that introduces an unsupported leap, a hallucinated quantity, a speculative
causal attribution, or a contradiction. The per-trajectory inference reward is the mean of these scores
over all derivational edges in G ∗ , and is defined to be zero when no infer edge is present. The exact
judge prompt is given in Listing 8. Crucially, this term penalises locally invalid reasoning even when
the final answer happens to be numerically correct, and thereby couples optimisation pressure to the
structural integrity of the evidence graph rather than to its terminal output alone.
Outcome reward.          Routcome instantiates the main-text definition (Eq. 11), Routcome =
I[terminal extraction]·Judge(q, G ∗ , a∗ )/S, and measures the quality of the submitted answer relative
to the task specification. It is computed only for valid trajectories that terminate via submit_answer
with a non-empty Vfinal ; trajectories that fail to submit incur the fixed penalty psub in Eq. 15 so that
the verifier is never invoked on degenerate rollouts. To accommodate the heterogeneity of the RL
pool, the outcome verifier dispatches between two task-conditioned judge prompts. For closed-form
analytic tasks with a gold answer, the verifier evaluates Vfinal against the reference along the axes of
accuracy, completeness, and hallucination (Listing 6). For open-ended research tasks for which no
gold answer exists, the verifier instead scores the relevance, analytical depth, and logical soundness of


                                                   26

<!-- page 27 -->
the submitted claims against the user request, conditioning additionally on a compact summary of the
rollout evidence so that the score reflects whether the claims are supported by what the agent actually
observed rather than by external priors of the judge (Listing 7). In both cases the judge is required to
emit a structured JSON object with an ordinal score s = Judge(q, G ∗ , a∗ ) ∈ {0, 1, 2, 3} accompa-
nied by a brief justification; with maximum rubric score S = 3 this yields Routcome = s/S ∈ [0, 1],
and a malformed or unparseable judge response is treated as s = 0.
  Listing 6: Outcome verifier system prompt for closed-form QA tasks.


  You are an expert data analysis evaluator. Your task is to evaluate the quality of a set of
       analytical findings (claims) generated by an AI agent in response to a specific question. You
       will be provided with the user’s question, the ground truth (golden answer), and the agent’s
       generated claims.

  Please evaluate the agent’s claims based on how well they align with the golden answer.

  ### Evaluation Criteria:
  1. Accuracy: Do the claims state facts that are correct according to the golden answer?
  2. Completeness: Did the agent capture the core message and key points of the golden answer?
  3. Hallucination: Did the agent invent data points, trends, or facts that contradict or are
       unsupported by the golden answer?

  ### Scoring Rubric (0-3):
  * [3] Excellent (Fully Accurate & Complete): The claims perfectly capture the key points of the
       golden answer. There are no factual errors, no severe omissions, and zero hallucinations.
  * [2] Partial (Minor Errors or Omissions): The claims capture the core of the golden answer but miss
       some minor details, or include slight, harmless extra information. No severe hallucinations or
       direct contradictions.
  * [1] Poor (Severe Errors or Hallucinations): The claims contain significant factual errors,
       contradict the golden answer, miss the primary core message, or suffer from major hallucinations.

  * [0] Invalid: The response is entirely empty, nonsensical, or completely unrelated to the question.

  ### Input Data:
  [Question]: {question}
  [Golden Answer]: {golden_answer}
  [Agent Output]: {agent_claims}

  ### Output Format:
  You must output your evaluation in the following JSON format. Provide a concise step-by-step
       reasoning BEFORE giving the final integer score.
  {"reasoning": "Briefly compare the claims against the golden answer based on accuracy, completeness,
       and hallucination.", "score": <int between 0 and 3>}



  Listing 7: Outcome verifier system prompt for open-ended research tasks.


  You are a Senior Data Scientist and an expert evaluator. Your task is to evaluate the quality of
       exploratory data analysis findings (claims) generated by an AI agent for an open-ended research
       topic. There is no predefined correct answer.

  Please evaluate the agent’s claims based on their analytical value, logical soundness, and relevance
       to the research topic.

  ### Evaluation Criteria:
  1. Relevance: Do the claims directly address the core intent of the research question?
  2. Depth & Insightfulness: Do the claims demonstrate deep analytical thinking (e.g., correlations,
       anomalies), or are they just superficial observations?
  3. Logical Soundness: Are the conclusions drawn plausible and logically supported by standard data
       analysis practices?

  ### Scoring Rubric (0-3):
  * [3] Excellent (Highly Insightful & Logical): Highly relevant and logically sound. The claims go
       beyond obvious, surface-level observations to provide valuable, deep analytical perspectives.
  * [2] Fair (Relevant but Superficial): The claims are relevant and generally logical, but lack
       analytical depth. They mostly state obvious facts or simple summaries without extracting deeper
       insights.
  * [1] Poor (Flawed or Irrelevant): The claims draw highly questionable or illogical conclusions, lack
        structural coherence, or fail to meaningfully address the core research topic.
  * [0] Invalid: The response is entirely empty, nonsensical, or completely ignores the research topic.

  The user prompt additionally appends a compressed multi-turn evidence summary
  (at most 6 messages, 280 chars each) so that the judge can verify whether the
  final claims are supported by what actually happened during the rollout.




                                                      27

<!-- page 28 -->
### Output Format:
    {"reasoning": "Briefly evaluate the claims focusing on relevance, analytical depth, and logical
         soundness.", "score": <int between 0 and 3>}




    Listing 8: Infer verifier system prompt, applied once per infer edge.


    You are an expert evaluator for natural language inference in a claim-based data analysis workflow.

    Your task is to evaluate whether a single infer step is logically valid based on its premises.

    You will be given:
    1. The original user question
    2. A set of premise claims
    3. The inferred conclusion
    4. The reasoning text

    ### Scoring Rules
    * [1] Good inference
      - The conclusion is supported by the premises.
      - The reasoning is logically sound and faithful to the premises.
      - No unsupported leap, hallucination, contradiction, or speculative extension is introduced.
    * [-1] Bad inference
      - The conclusion is not supported by the premises, or overstates what the premises justify.
      - The reasoning introduces unsupported assumptions, speculative causal interpretation, hidden leaps,
          contradiction, or distortion.

    ### Important Instructions
    - Judge ONLY whether this infer step itself is valid from the premises.
    - Do NOT judge based on whether the final answer is correct.
    - If the conclusion adds new causal/mechanistic/speculative interpretation not grounded in the
         premises, assign -1.
    - Be conservative: assign 1 only when the inference is clearly justified by the premises.

    ### Output Format
    {"reasoning": "Briefly explain whether the conclusion is supported by the premises and whether there
         is any unsupported leap.", "score": 1 or -1}




Reward-Model Overhead. The composite reward adds verifier traffic on top of standard outcome-
only RL only through Rinfer (one verifier query per infer edge) and Routcome (one judge query per
rollout); Rprocess is computed
                               locally from execution feedback at no extra cost. Per task tuple this
incurs O N · (|I| + 1) verifier calls, where |I| is empirically bounded by the number of derivational
steps in a rollout (typically ≤ 10). We batch verifier calls across rollouts and use a small dedicated
verifier rather than the policy itself, so the verifier is not on the critical path of the policy update;
end-to-end this keeps reward-model overhead within roughly 1.3× the rollout cost of an outcome-only
baseline at the same N .


C      Experimental Protocol

C.1     Benchmark Details

Datasets. We evaluate VeriGraph on four data-intensive benchmarks that collectively span single-
table QA, multi-table data analysis, and multi-step research across heterogeneous sources. For all
benchmarks, we utilize the official released splits without any further re-annotation. Specific details
for each benchmark are delineated below:

         • TableBench [47] (Table QA): TableBench is a comprehensive single-table question-
           answering benchmark encompassing four distinct reasoning skills: fact checking, numerical
           reasoning, data analysis, and visualization. We utilize the public test split and evaluate
           the ∼700 textual questions from the fact-checking, numerical-reasoning, and data-analysis
           subsets; the visualization subset is excluded, as it requires plot-based grading that is orthog-
           onal to our focus on claim-grounding evaluation. Each instance comprises a single CSV or
           Markdown table paired with a natural-language question, where the expected answer is a
           short string, a numerical value, or a list.


                                                         28

<!-- page 29 -->
• InfiAgent-DABench [14] (Data Analysis): InfiAgent-DABench targets closed-form data
         analysis on individual CSV files. We employ the official evaluation split consisting of 257
         questions; each question specifies an analysis task—such as descriptive statistics, filtering-
         then-aggregation, or group-wise comparison—alongside an output format constraint. The
         gold answers are concrete values or short tuples; models are required to load the CSV,
         execute the analysis, and generate an answer that strictly adheres to the specified format.
       • DSBench [23] (Multi-table/Long-context Data Analysis): DSBench evaluates agents on real-
         istic data-science workflows involving multiple related tables and supplementary documents.
         We focus on the data-analysis track and evaluate 466 tasks; each task provides a bundle of
         CSVs—often containing hundreds of columns and tens of thousands of rows—plus a task
         description. The goal is to provide a numerical or short-text answer that necessitates joining,
         filtering, and aggregating across multiple tables. Given that the inputs frequently exceed
         standard context windows, DSBench specifically tests an agent’s capability to navigate large
         workspaces through code execution.
       • DAB-Step Research (Multi-step Research): DAB-Step [8] is a multi-step benchmark
         requiring joint reasoning over structured tables and unstructured policy or documentation
         files within a payments-processing context. While the original benchmark focused on simple
         QA, we evaluate on the 100-case subset released by DeepAnalyze [51], adopting their official
         split for direct comparability. Each instance includes a question demanding cross-source
         reasoning, the associated tabular inputs, and relevant documentation snippets. The outputs
         are open-ended research-style responses rather than short answers; following [51], an LLM
         judge scores each response on Content (factual correctness and completeness relative to the
         gold reference) and Format (structure, citation discipline, and presentation) on a 0–5 scale,
         and we report the average scores.

Grounding Rate (GR). On all four benchmarks we additionally report the Grounding Rate defined
in Appendix C.3. GR is computed from the model’s own output and evidence context and therefore
does not depend on dataset-specific gold annotations, which makes it directly comparable across the
four benchmarks above.

C.2   Baseline Details

We group baselines into three categories. All baselines receive the same user question and the same
attached files. For QA-style benchmarks we extract the content inside <answer>...</answer>
when present; for report-style tasks we pass the full generated report to the judge.

(i) General-purpose LLMs, direct prompting. The direct-inference baselines in Table 1 are
GPT-5.2, Gemini-2.5-Pro, Claude-4.5-Sonnet, Claude-4.5-Opus, Qwen3-32B, and Qwen3-30B-A3B.
They do not receive a Python tool. The evaluator renders each attached file into text before prompting:
text-like files are read directly, spreadsheet / parquet / pickle files are converted through pandas
previews, and the input is truncated to at most 20K characters per file and 60K characters in total.
The exact system and user prompt template is shown in Listing 9.
  Listing 9: Direct-inference baseline prompt template.


  System:
  You are a rigorous data analysis assistant.

  You will receive a user question plus the textual contents of any attached files.
  Files may be tables, HTML pages, JSON, Markdown, logs, source code, or other text-like data.

  Your task:
  1. Use only the provided question and file contents.
  2. Inspect the file contents carefully before answering.
  3. If the attached content is tabular, reason from the rows, columns, headers, and values shown.
  4. If the attached content is HTML, reason from the visible text and relevant structured markup.
  5. If the evidence is incomplete or truncated, say what can be answered from the visible content and
       avoid inventing missing facts.
  6. Provide the final answer inside <answer></answer> tags. For report-style requests, put the full
       report inside those tags.

  User:
  Question:




                                                          29

<!-- page 30 -->
{question}

  Attached file contents:
  {rendered_file_block}

  Answer the question using the provided content. Put the final answer inside <answer></answer> tags.




(ii) ReAct / CodeAct data agents. The ReAct-style baselines are GPT-5.2, GPT-5.4, Claude-4.5-
Sonnet, Claude-4.5-Opus, Qwen3-8B, Qwen3-Coder-30B, QwQ-32B, Qwen3-32B, and Qwen3-
30B-A3B. Each model is wrapped by the same CodeAct scaffold: it can issue Python code in
<code_interpreter> blocks, receives executor output in a tool-response block, and must finish
with <answer>...</answer>. The maximum interaction budget is 30 Python calls, with a 1,200-
character cap on each tool observation. The prompt in Listing 10 is the system prompt used by the
scaffold; the implementation includes an additional one-shot height/weight correlation example after
these instructions.
  Listing 10: ReAct / CodeAct baseline system prompt.


  You are a rigorous Data Analysis Agent operating within a persistent Python environment. Your core
       objective is to solve user’s question through iterative code execution and produce a final
       answer.

  ## Iterative Workflow
  1. Analyze: Write your internal reasoning process inside <think> tags.
  2. Act: Execute Python code using the <code_interpreter> format.
  3. Observe: You will receive the output in a <tool_response> block. Repeat until you have sufficient
       data.
  4. Answer: Provide your final answer inside <answer></answer> tags. Whether the answer is a specific
       small number or a report, enclose it with <answer> and </answer> tags.

  Before conducting the analysis, you should first check the data and the question to understand the
       user’s intent.

  ## Tool Usage Format
  To execute code, strictly use the following tag structure.
  <code_interpreter>
  # Write valid Python code here
  import pandas as pd
  print("Hello World")
  </code_interpreter>

  ## Python Environment Rules
  - Persistence: Variables persist across turns (Jupyter-style). You can directly use the variables
       defined in the previous turns.
  - Output: Use print() to display results you need to see. Due to the limitation on the length of your
        context, consider the length of printed content and only print what is necessary.
  - Files: If a file path is provided, it is in the current directory. Do not write new files.
  - Do not write anything into local files.

  ## Answer Format
  If you have sufficient information to solve the user’s problem, terminate the tool invocation and
       wrap your answer with <answer> and </answer>.
  - For short-answer questions, directly provide the short answer inside.
  - For report-generation questions, wrap the report content inside <answer> and </answer>. Do not
       write your report in code.




(iii) Specialized data agents. For DataMind [38] and DeepAnalyze [51], we use the official model
checkpoints and public inference scaffolds, keeping their native prompting and code-execution
conventions. We only adapt file paths and answer extraction to match our benchmark harness.
DeepAnalyze is run with a 30-round code-execution budget; generated <Code> blocks are executed
and returned as <Execute> observations until the model emits <Answer> or the round budget is
exhausted.

C.3   Grounding Rate Evaluation

To quantify the second evaluation axis used in Section 4.1, we define the Grounding Rate (GR) as
claim-level support recoverability from the evidence artifact exposed by a method.


                                                        30

<!-- page 31 -->
For each sample xi , we first take the model’s final output text ai and decompose it into a set of atomic
factual claims using an independent LLM call:
                                       Ci = {ci1 , ci2 , . . . , ci|Ci | }.
The decomposition prompt requires the LLM to split the answer into minimal standalone factual
claims, preserve the original meaning, avoid introducing new facts, and remove purely rhetorical
or hedging text. If the answer is empty or contains no factual content, the claim set is empty. Each
atomic claim is therefore treated as a minimal, semantically self-contained factual statement, and the
decomposition process does not introduce information beyond the final answer.
For each atomic claim cij , we then construct the evidence artifact exposed by the method:
       • CodeAct: the complete solving trajectory is used as the evidence context, i.e., thought +
         code + observation;
       • VeriGraph: the final evidence subgraph G ∗ is used as the evidence context, concretely
         realized as the set of claim nodes reachable from the terminal claim node along ancestor
         relations.
This matches the user-facing audit interface of each method: a linear agent exposes a trajectory,
whereas VeriGraph exposes a terminal evidence subgraph.
Given the evidence context, we represent its contents as a set of evidence units. To retrieve candidate
evidence for each claim, we score evidence units using three complementary heuristics:
      1. numeric overlap;
      2. lexical token overlap;
      3. exact substring match.
For numeric overlap, we first extract numeric expressions from both the atomic claim and each
evidence unit using a separate LLM-based numeric extractor. The extractor is constrained to return
only numeric expressions explicitly appearing in the input, including integers, decimals, percentages,
currency amounts, ratios, year-like numbers, and signed numbers, without inventing additional values.
For each claim cij , we keep the top-k evidence units with the highest heuristic scores, denoted as
its candidate evidence set Eij . The same segmentation, retrieval, and top-k selection procedure is
applied to all methods before judging. An independent LLM judge then determines whether Eij is
sufficient to support the claim cij . The judge is given the user question, the atomic claim, and the
candidate evidence units, and returns binary labels indicating whether the evidence is relevant to the
claim and whether it sufficiently supports the claim. We use the support label to define:
                                            s(cij ) ∈ {0, 1},
where s(cij ) = 1 only if the candidate evidence sufficiently supports the claim, and s(cij ) = 0 other-
wise. The judge is instructed to be conservative: evidence that is missing, unrelated, contradictory, or
too weak is treated as unsupported.
The Grounding Rate (GR) is finally defined as:
                                          P P|Ci |
                                                  i         s(cij )
                                       GR =           Pj=1          .
                                                        i i|
                                                         |C
GR measures the proportion of atomic claims in the model’s final answer that can be explicitly
supported by the evidence artifact the method produces. Because the denominator contains only
emitted claims, we report GR alongside task scores that measure correctness and completeness. This
evaluation separates factual claim decomposition, candidate evidence retrieval, and final support
judgment, reducing the chance that unsupported claims are counted as grounded merely due to
surface-level overlap. The exact prompts used for atomic claim decomposition, numeric expression
extraction, and evidence judging are provided in Section C.5.

C.4   Evaluation Prompts

The judge prompt for QA accuracy, the rubric prompt for research-task scoring, and the prompt for
our Grounding Rate judge are listed in Listings 11–12.


                                                      31

<!-- page 32 -->
Listing 11: QA accuracy judge prompt template.


  Compare the predicted answer against the golden answer.
  Return whether the prediction is correct, allowing equivalent numeric formats and units.



  Listing 12: Grounding Rate judge prompt template.


  Given an atomic claim and a candidate evidence set drawn from the method’s own evidence context,
       decide whether the evidence is sufficient to support the claim. Return a binary support decision.




For RL training, the outcome judge receives the task query, task metadata, the golden answer
or official rubric, the terminal answer emitted by the agent, and the serialized terminal evidence
subgraph. The judge assigns an ordinal score s ∈ {0, 1, . . . , S}, where S is the maximum score
of the corresponding task rubric. Exact-answer QA tasks use their binary or normalized accuracy
rubric, whereas open-ended research tasks use the official content / format rubric inherited from the
benchmark.
The rubric checks three aspects in order:
       1. Answer correctness: whether the final answer matches the golden answer or satisfies the
          task-specific content rubric.
       2. Completeness: whether all requested quantities, comparisons, and caveats are covered.
       3. Faithfulness to evidence: whether the terminal answer is supported by the submitted
          evidence graph rather than by unsupported statements outside the graph.
The normalized reward used in Eq. 11 is s/S. If terminal extraction fails or no terminal claim is
submitted, the outcome reward is set to zero.

C.5     Grounding Rate Evaluation Prompts

We use three LLM prompts in the Grounding Rate evaluation pipeline: one for decomposing final
answers into atomic factual claims, one for extracting numeric expressions used in numeric-overlap
retrieval, and one for judging whether the retrieved candidate evidence supports each atomic claim.
  Listing 13: Atomic claim decomposition prompt.


  You decompose an answer into atomic factual claims.

  Return strictly valid JSON with this schema:

  {
      "claims": ["claim 1", "claim 2"]
  }

  Rules:
  - Split the answer into minimal standalone factual claims.
  - Keep the original meaning.
  - Do not add new facts.
  - Remove purely rhetorical or hedging text.
  - If the answer is already one atomic claim, return one item.
  - If the answer is empty or contains no factual content, return {"claims": []}.
  - Output JSON only.



  Listing 14: Numeric expression extraction prompt.

  You extract numeric expressions from text.

  Return strictly valid JSON with this schema:

  {
      "numbers": [
        {




                                                      32

<!-- page 33 -->
"text": "original numeric expression as it appears in the input"
            }
        ]
    }

    Rules:
    - Extract only numeric expressions that are part of the answer/claim content.
    - Include integers, decimals, percentages, currency amounts, ratios, year-like numbers, and signed
         numbers.
    - Do not invent numbers.
    - Preserve the surface form from the input text as closely as possible.
    - If there are no numeric expressions, return {"numbers": []}.
    - Output JSON only.




    Listing 15: Grounding Rate evidence judge prompt.


    You are a rigorous evidence judge following an ALCE-style claim support protocol.

    You will receive:
    1. A user question
    2. One atomic claim
    3. Candidate evidence units from the method-specific context

    Your task is to decide:
    - supported: whether the provided evidence units contain enough evidence to support the claim
    - relevant: whether the provided evidence units are genuinely relevant to the claim rather than
         mostly unrelated

    Return strictly valid JSON:

    {
        "supported": 0 or 1,
        "relevant": 0 or 1,
        "reasoning": "brief explanation"
    }

    Judging rules:
    - supported = 1 only if the evidence shown is sufficient for the claim.
    - relevant = 1 if the evidence shown is directly about the claim, even if it is not fully sufficient.
    - If the evidence is missing, unrelated, contradictory, or too weak, supported = 0.
    - Be conservative.
    - Output JSON only.




D       Additional Analysis

D.1         Cost and Latency Analysis

Figure 5 reports the average token cost and wall-clock latency of representative Qwen3-based direct
and tool-using systems. For tool-using systems, token counts are separated into reasoning tokens and
code/action tokens; direct-prompting baselines are shown as single-stream answer generation. The
latency measurements include Python-execution overhead for tool-using systems and evidence-graph
materialisation for VeriGraph. As expected, VeriGraph incurs additional runtime on the long-evidence
benchmarks where it builds larger terminal graphs, while the inference-time cost remains a single
rollout without extra verifier calls.
Beyond the overall cost comparison, Figure 5 also reveals a clear difference in how VeriGraph
and ReAct allocate their token budgets. Compared with ReAct, VeriGraph tends to spend a larger
fraction of its tokens on code/action generation, whereas ReAct consumes most of its tokens in the
reasoning stream. This suggests that VeriGraph effectively shifts part of the reasoning burden from
unconstrained natural-language deliberation to executable programs. In other words, operations
that require repeated reflection and verification in ReAct can be externalized into code execution
in VeriGraph, allowing intermediate computations and evidence aggregation to be performed more
deterministically. This design explains why VeriGraph may introduce additional execution latency,
but also supports more structured and verifiable reasoning. Overall, the results indicate that VeriGraph
trades moderate overhead for explicit computation and graph-based evidence organization, rather
than relying primarily on extended internal reasoning.


                                                           33

<!-- page 34 -->
VeriGraph-8B      ReAct-32B       ReAct-A3B                 Direct-32B    Direct-A3B

                        (a) Token cost                                                                (b) Wall-clock latency
                                                                                                600
                                                              Action / answer
                                                              Reasoning
  Avg tokens (K)   20                                                                           500

                                                                                                400




                                                                                 Avg time (s)
                   15

                                                                                                300
                   10
                                                                                                200

                   5
                                                                                                100

                   0                                                                             0
                          DSBench     DABstep-R    DABench      TableBench                              DSBench     DABstep-R      DABench   TableBench

Figure 5: Token cost and wall-clock latency across representative Qwen3-based baselines. (a)
Average generated tokens, where tool-using systems are split into reasoning and code/action tokens
and direct systems use a single answer-generation stream. (b) Average wall-clock time per example.


D.2                 Analysis of Context Management

Table 5 compares the baseline runtime with the context-compressed variant across four representative
benchmarks. The main pattern is that context compression does not necessarily reduce generation
volume: in several settings the code-token budget actually increases, because the policy can afford to
emit a more explicit executable trace once earlier history has been compacted. Even so, the wall-clock
time is lower on most benchmarks, which is consistent with the reduced effective sequence length
seen by the model at each step. In other words, compression shifts computation away from repeatedly
reprocessing a long transcript and toward a slightly longer code trace, and the latter is cheaper than
carrying the full uncompressed context through every turn.


Table 5: Context-management comparison between the baseline runtime and the context-compressed
variant. Token counts and wall-clock time are rounded to whole numbers; aggregate scores are
rounded to three decimals.
                                                          VeriGraph                                            VeriGraph-context
                            Dataset         Thought       Code        Time       Score                 Thought      Code        Time    Score
                            DSBench               8431     5826          515     66.43                   13953       5824         368   65.12
                            DABstep-R             4950    16649          528      3.31                    5890      17328         413    3.02
                            DABench                858     1316           25     85.99                     666       1291          20   84.05
                            TableBench            1460     1997           56     73.58                    1603       2639          61   72.06


The table suggests a clear efficiency trade-off. Across DSBench, DABstep-R, and DABench, the
compressed-context variant reduces runtime while maintaining broadly similar aggregate scores, and
it does so even when the number of generated code tokens rises. This indicates that the dominant
cost is not token emission itself, but the repeated processing of a long conversational history. Context
compression lowers that overhead by shortening the sequence carried into later turns, so the model
can spend more of its budget on problem-specific code generation rather than on re-reading prior
text. The tablebench result is a mild exception on runtime, but the overall trend remains that context
compression improves execution efficiency with only limited impact on the final score.

D.3                 Failure Modes in RL Training

This subsection summarizes the main failure modes we observed when optimizing the VeriGraph
policy with reinforcement learning. Since the reward design is specified in Appendix B.2, we focus
here on practical sources of instability and on the supervision signals required to make RL reliable
for evidence-graph construction.


                                                                                34

<!-- page 35 -->
Outcome-only RL is too coarse for graph construction. Optimizing only the terminal answer
reward provides no explicit feedback on the quality of the intermediate evidence graph. In our
experiments, this induces a length bias: when multiple correct trajectories appear in a group, longer
rollouts receive more total token-level updates because the same trajectory-level advantage is assigned
to every generated token. As a result, outcome-only RL can favor verbose and redundant derivations,
even when a shorter trajectory is equally correct and yields a cleaner support graph. For graph
construction, additional steps are not inherently beneficial; they enlarge the failure surface and
increase the risk of unsupported claims or unnecessary detours.


Direct RL from the base model rarely reaches valid terminal states. Before the policy learns
the atomic graph-writing format, many rollouts fail before they can be judged: the model may omit
required primitives, violate the output schema, or terminate without producing a submittable final
claim set. In this regime, the final judge is rarely invoked, making the reward extremely sparse and
largely uninformative. We therefore use a cold-start stage with distilled graph-augmented trajectories,
which gives the policy sufficient syntactic and operational competence to explore the intended RL
objective rather than spending most updates on format violations.


Executability can mask weak semantic transitions. The process reward provides the first dense
signal by checking whether executed actions are valid. This is crucial in early training, where
malformed code is a dominant failure mode. However, executability alone does not ensure that a
trajectory is useful for evidence construction. A rollout can be fully executable while still containing
weak or unsupported semantic transitions. Edge-level supervision on infer is therefore essential: it
distinguishes locally justified derivations from merely plausible ones and prevents process correctness
from degenerating into graph-level noise.


Reliable training requires layered supervision. In practice, the strongest signal comes from
combining process, infer, and outcome rewards. The process reward keeps the policy within the
executable action space, the inference reward improves the quality of the support graph, and the
outcome reward anchors optimization to end-task correctness. Our experience suggests that these
signals should be used hierarchically rather than interchangeably: process supervision makes RL
trainable, inference supervision makes the graph meaningful, and outcome supervision keeps the
policy aligned with the final objective.


D.4   Cross-Model Consistency Analysis

To examine whether the observed scores are stable across judge backends, we compare two different
large models on four consistency views: final-answer judging, infer-step judging, grounding recall
(GR), and the research subset of LLM-as-judge. Figure 6 reports two confusion matrices for
categorical judgments, a paired-score plot for GR, and a normalized score-difference boxplot for
research-style report evaluation. These analyses are intended as evaluator diagnostics rather than
additional task-performance metrics. For the categorical settings, agreement corresponds to mass on
the diagonal of the confusion matrices. For GR and research-style judging, we inspect the distribution
of paired scores or signed differences to identify whether the choice of evaluator backend changes
the measured signal.
The final-answer judge shows substantial diagonal mass, indicating that the two models usually agree
on binary answer correctness, while the off-diagonal cases capture examples where holistic answer
quality remains model-sensitive. The infer-step judge is similarly concentrated on the diagonal,
suggesting that local verification of individual inference operations is reproducible across backends.
The GR panel provides a score-valued view: most paired citation-recall scores lie close to the identity
line, with high exact agreement and low mean absolute error. Finally, the research LLM-as-judge
panel compares GPT-5.4 and QwQ-32B after normalizing report-level content and format scores.
Its signed differences are centered near zero but have a wider spread than the categorical judges,
which is expected because report evaluation uses a finer-grained five-point scale. The final-answer,
infer-step, GR, and research comparisons each use 50 sampled paired examples.


                                                  35

<!-- page 36 -->
35
                                                                                                                                                    35
                                                  4              6           30                                           5              5




                                                                                       GPT-4o-mini score
                                      1                                                                      1                                      30




                      QwQ-32B score
                                                 8%            12%                                                      10%            10%
                                                                             25
                                                                                                                                                    25
                                                                             20                                                                     20
                                                                             15                                                                     15
                                                 37             3            10                                          39              1
                                      0         74%            6%                                          -0.5         78%             2%
                                                                                                                                                    10

                                                                             5                                                                      5

                                                                             0                                                                      0
                                                 0              1                                                       -0.5             1
                                                  GPT-5.4 score                                                           GPT-5.4 score
                                      (a) Non-research final-answer judge                                               (b) Infer-step judge

                                                                                                           1.0
                                1.0             n=50
                                                exact=0.80
            GPT-4o-mini score




                                                MAE=0.07
                                0.8                                                                        0.5

                                0.6                                                                        0.0
                                0.4
                                                                                                     −0.5
                                0.2

                                0.0                                                                  −1.0
                                          0.0          0.5             1.0                                        GPT-5.4 score - QwQ-32B score
                                                                                                                       on dabstep research
                                                  GPT-5.4 score
                                                (c) GR paired scores                                              (d) Research final-answer judge

Figure 6: Cross-model consistency analysis. (a) Final-answer judge confusion matrix. (b) Infer-step
judge confusion matrix. (c) Paired grounding recall (GR) scores under two judge backends, with
exact agreement and mean absolute error reported in the statistics box. (d) Signed normalized score
difference between GPT-5.4 and QwQ-32B on the research subset of LLM-as-judge. For this subset,
content and format scores are averaged and normalized to the [0, 1] range before differencing.



E     Case Studies

To concretely illustrate how VeriGraph operationalizes claim-level verifiability across qualitatively
different analytic regimes, we present two complementary case studies that bracket the spectrum of
tasks targeted by our framework. The first (Appendix E.1) is a compact, closed-form decision-support
task in which a single small table admits a short deterministic derivation and a single recommended
action; it is intended to expose, in fully traceable form, the elementary edge types (computation, bind,
infer) that constitute an evidence graph. The second (Appendix E.2) is an open-ended, multi-source
research-report task drawn from the DABstep-research, in which the agent must synthesize dozens
of statistics computed over heterogeneous files into a multi-paragraph narrative; it is intended to
demonstrate that claim-level provenance remains tractable, and uniformly auditable, as the answer
surface and the underlying reasoning chain grow by an order of magnitude. Together, the two cases
show that the same graph abstraction governs both extremes, yielding answers whose every numeric
assertion can be traced back along a single edge to the computation node that produced it.


E.1   Decision Support over a Tabular Source

We revisit, in fully expanded form, the warehouse-restocking instance previewed in Figure 4(c). The
user issues a decision-support query asking which of three warehouses should be prioritized for
restocking, given a single tabular source listing each warehouse’s current inventory, daily demand,
and replenishment lead time (Table 6). Despite its modest size, the instance exercises the full
VeriGraph pipeline end to end: deterministic computation over raw cells, bind operations that lift
numeric results into verifiable claims, and a terminal infer step that composes those claims into the
recommended action.


                                                                                  36

<!-- page 37 -->
Table 6: Raw table used in the warehouse-restocking case study.
                  Warehouse                      Inventory                      Daily demand                            Lead time
                          A                           120                                30                                        6
                          B                           200                                20                                        4
                          C                            90                                15                                        3


The agent first computes three executable quantities for each warehouse. The days-to-stockout value
measures how many days current inventory can support demand:
                                                                       inventoryi
                                                    daysi =                        .
                                                                     daily_demandi
The replenishment gap compares this quantity with lead time:
                                                   gapi = daysi − lead_timei .
Finally, the non-negative shortage-risk score is
                                                      riski = max(0, −gapi ).
This gives daysA = 4, daysB = 10, and daysC = 6; gapA = −2, gapB = 6, and gapC = 3;
and risk scores riskA = 2, riskB = 0, and riskC = 0. Warehouse A is the only warehouse whose
inventory is expected to run out before replenishment arrives.

         data              claim             answer                 compute             bind                    infer


                                                                                  c2 : gap = 2
                                                    c1 : stockout in 4d
                                                                                                               c3 : risk highest

                                                        fmt(days)                                            argmax(risk)
                                             dem 30                                     fmt(gap)                        A runs out before refill
                                                                                                                             highest priority
                      120 inv                             /
                                                                                                     risk 2                             Prioritize
                                                                  days 4                                                               Warehouse A
                                                                                           ( ,           )

         table                                                                             2                     3                      3
                                                                                 gap
                                                                                                               lead                    gap
     WarehouseTable                                                                                90                        6                0
                                    lead                                                           inv                      days             risk
                         200                 4                        6                                         15

                         inv            6   lead
                                                         10          gap          0                            dem C (risk = 0)
                                   20
                                                        days                     risk
                                   dem
                                                   B (risk = 0)




Figure 7: Detailed evidence graph for the warehouse-restocking case. The highlighted path is
the selected answer chain for Warehouse A; faded nodes show the alternative computations for
Warehouses B and C. For readability, the figure expands bound runtime values into explicit data
nodes, while the implemented runtime exports the corresponding claim-level DAG.

The evidence graph in Figure 7 separates the answer into three layers. First, data-to-data computation
edges derive A_days, A_gap, and A_risk from the raw table fields. Second, bind edges convert
selected computed artifacts into natural-language claims:

       • c1 : Warehouse A will stock out in 4 days.


                                                                           37

<!-- page 38 -->
• c2 : Warehouse A has a replenishment gap of −2 days.
       • c3 : Warehouse A has the highest restocking risk score, with risk 2 versus 0 for both
         alternatives.

Third, a single infer step combines c1 , c2 , and c3 into the final claim c4 : Warehouse A should be
prioritized for restocking. The faded B/C branches are not part of the final answer path, but they
are important audit evidence: they show that the agent did not choose A merely because A has low
inventory, but because the computed risk comparison makes A the only positive-risk warehouse.
  Listing 16: Abbreviated VeriGraph trajectory for the warehouse-restocking case.


  <think>
  I need to identify the warehouse with the highest stockout risk. I will compute
  days-to-stockout, replenishment gap, and a non-negative shortage-risk score for
  each warehouse, then bind the decisive facts and infer the final recommendation.
  </think>
  <code_interpreter>
  warehouse_table = {
      "A": {"inventory": 120, "daily_demand": 30, "lead_time": 6},
      "B": {"inventory": 200, "daily_demand": 20, "lead_time": 4},
      "C": {"inventory": 90, "daily_demand": 15, "lead_time": 3},
  }

  days = {
      k: v["inventory"] / v["daily_demand"]
      for k, v in warehouse_table.items()
  }
  gap = {
      k: days[k] - v["lead_time"]
      for k, v in warehouse_table.items()
  }
  risk = {k: max(0, -gap[k]) for k in warehouse_table}
  priority = max(risk, key=risk.get)

  c1 = bind(
      "Warehouse A will stock out in {a_days:.0f} days.",
      a_days=days["A"],
  )
  c2 = bind(
      "Warehouse A has a replenishment gap of {a_gap:.0f} days.",
      a_gap=gap["A"],
  )
  c3 = bind(
      "Warehouse A has the highest restocking risk score: A={a_risk:.0f}, B={b_risk:.0f}, C={c_risk:.0f
       }.",
      a_risk=risk["A"], b_risk=risk["B"], c_risk=risk["C"],
  )
  </code_interpreter>
  <tool_response>
  Execution Status: Success
  Current claims:
  [c1] c1 [Context]: Warehouse A will stock out in 4 days.
  [c2] c2 [Context]: Warehouse A has a replenishment gap of -2 days.
  [c3] c3 [Context]: Warehouse A has the highest restocking risk score: A=2, B=0, C=0.
  </tool_response>
  <think>
  The decisive facts are now claims: A runs out before replenishment and has the
  only positive risk score. I can submit the derived recommendation.
  </think>
  <code_interpreter>
  c4 = infer(
      premises=[c1, c2, c3],
      conclusion="Warehouse A should be prioritized for restocking.",
      reasoning=(
           "Warehouse A has only 4 days of inventory against a 6-day lead time, "
           "creating a -2 day replenishment gap, and its risk score of 2 exceeds "
           "the zero risk scores for Warehouses B and C."
      ),
  )
  submit_answer(c4)
  </code_interpreter>



This example illustrates the local auditability targeted by VeriGraph. If the final answer is challenged,
a reviewer can inspect the specific edge where the concern arises: the raw table extraction, the


                                                      38

<!-- page 39 -->
deterministic computation of days, gap, or risk, the bind operation that turns a computed value
into a claim, or the infer operation that combines the three claims into the final recommendation.

E.2     Multi-Source Research Report on a Payments Dataset

Whereas Appendix E.1 examined a closed-form decision over a single tabular source, we now
turn to a substantially more demanding regime that more faithfully reflects practical analyst work-
loads. The instance is drawn from the open-ended split of DABstep and is characterized by an
intentionally under-specified prompt, namely “Create a research report summarizing key observa-
tions or notable points in the data,” paired with seven heterogeneous source artifacts: two textual
schema descriptions (payments-readme.md, manual.md), a fact table of 138,236 payment transac-
tions recorded in 2023 (payments.csv), a merchant directory (merchant_data.json), a fee-rule
catalogue (fees.json), and two reference dimensions (merchant_category_codes.csv and
acquirer_countries.csv). In contrast to the warehouse case, the expected deliverable is an
open-ended, multi-paragraph narrative rather than a single scalar answer, and the space of admissible
claims is correspondingly large. This case therefore probes whether claim-level provenance scales
gracefully when the answer surface itself is generative.

          data             claim                   answer                   compute              bind                 infer

                           agg                      cscale : 138K tx


                                      agg                       chour : 8 AM peak




                                   groupby(aci)                                                  all three exceed
                                                                                                 7.79% baseline
                                        agg               fmt(rate) c : ACI 'G' 42.28%
                                                                     aci




             tbl
                                                            fmt(rate) c                                        crisk : risk
                                        agg                               cred : credit 10.65%               concentration    Research
         payments.csv                                                                                                          Report
                                    by is_credit


                                         agg             argmax(rate)
                                                                 cchan : Martinis-Swift 10%
             tbl
                                   merch x scheme
           fees.json        agg                      cfee : fees 10-99%

                                            agg                        cctry : NL 57.9%


             tbl
                            agg                        ctop : Crossfit largest
      merchant_data.json




Figure 8: Evidence graph for the payments research-report case. Three source tables (left) feed
deterministic group-by computations, and each computation is lifted into a verifiable claim by a
bind edge. The highlighted hero subgraph shows a fan-in infer step that derives an intermediate
claim crisk (drawn with a thicker border to mark it as derived rather than directly bound) from three
independent binds (ACI breakdown, credit versus non-credit, and merchant×card-scheme), all of
which exceed the 7.79% dataset-wide dispute baseline. Faded satellite claims (e.g., hourly peak,
country share, and fee distribution) feed the final Research Report answer node directly. Every
sentence in the report can be traced backwards along a single bind edge to the computation node that
produced its numeric value.

This setting exposes two failure modes that prose-only agents commonly suffer from. First, with
dozens of statistics flowing into a single document, it is easy for the writer to introduce a number
that no upstream computation actually produced, or to silently re-use a stale value after a later
recomputation, and the reader has no efficient way to localize either error. Second, the agent must


                                                                                          39

<!-- page 40 -->
coordinate across multiple files and group-bys (by merchant, card scheme, hour, ACI code, country,
and device), and the chain of pandas operations that justifies any single sentence is typically long.

What the evidence graph contains. Over 29 reasoning turns, the policy first issues schema-
discovery code, then deterministic aggregation code that produces one statistic per group-by, and
finally a sequence of bind edges that lift each computed scalar into a natural-language claim. The
resulting graph contains 33 final claims, an abbreviated list of which is reproduced in Listing 18.
Because every claim is anchored to the exact computation node that produced its numeric value,
the report is no longer a wall of statistics but rather a view over a checkable graph. Table 7 shows
representative claim families together with the upstream computations they bind to.

Trajectory shape. Listing 17 shows an abbreviated slice of the trajectory. A deterministic group-by
produces the per-ACI dispute rate, a single bind step lifts the salient row into a verifiable claim, and
a subsequent fan-in infer step composes a “risk-concentration” claim from the ACI, credit-card,
and merchant-channel binds. The same pattern is repeated for each claim family, and the final report
node is then an infer over the selected claim subset.
  Listing 17: Abbreviated VeriGraph trajectory for the payments research-report case.


  <think>
  The request is open-ended. I will materialise one statistic per group-by,
  bind each into a claim, and only then synthesise the report so that every
  sentence is traceable to a specific computation.
  </think>
  <code_interpreter>
  import pandas as pd, json
  payments = pd.read_csv("payments.csv")
  fees     = pd.DataFrame(json.load(open("fees.json")))
  merchants = pd.DataFrame(json.load(open("merchant_data.json")))

  # --- per-ACI dispute rate ---
  aci_stats = (
      payments.groupby("aci")["has_fraudulent_dispute"]
               .agg(["mean", "count"])
               .sort_values("mean", ascending=False)
  )
  top_aci           = aci_stats.index[0]
  top_aci_rate      = aci_stats.loc[top_aci, "mean"]
  top_aci_count     = int(aci_stats.loc[top_aci, "count"])
  other_aci_rate    = aci_stats.drop(top_aci)["mean"].max()

  c_aci = bind(
      "ACI code ’{aci}’ has a dispute rate of {rate:.2%} over {n} transactions, "
      "compared to a max of {other:.2%} for the remaining ACI codes.",
      aci=top_aci, rate=top_aci_rate, n=top_aci_count, other=other_aci_rate,
  )
  </code_interpreter>
  <tool_response>
  Execution Status: Success
  Current claims:
  [c_aci] ACI code ’G’ has a dispute rate of 42.28% over 25463 transactions,
           compared to a max of 0.00% for the remaining ACI codes.
  </tool_response>
  <think>
  I now repeat the same pattern for the credit-card flag, the
  merchant$\times$card-scheme cross-tab, the hourly profile, the fee
  catalogue, and the per-country split. Each statistic becomes its own bind.
  Once all binds are in place, a single infer step composes the report.
  </think>
  <code_interpreter>
  # ... per-merchant, per-hour, per-card-scheme, fees, country binds ...

  c_risk = infer(
      premises=[c_aci, c_credit, c_merchant_channel],
      conclusion=(
          "Fraud risk is concentrated in specific channels: ACI ’G’ (42.28%), "
          "credit cards (10.65%), and Martinis_Fine_Steakhouse-SwiftCharge (10%)."
      ),
      reasoning=(
          "All three binds independently identify channels whose dispute rate "
          "exceeds the 7.79% dataset-wide baseline by a large margin."
      ),
  )




                                                      40

<!-- page 41 -->
c_report = infer(
      premises=[c_scale, c_overall, c_aci, c_merchant_top, c_hour,
                c_country, c_fee, c_credit, c_risk, ...],
      conclusion="<multi-paragraph report bound to the above claims>",
  )
  submit_answer(c_report)
  </code_interpreter>




Table 7: Representative claim families in the payments research report and the deterministic compu-
tations they are bound to. Each row corresponds to a distinct subgraph in the evidence graph, and the
final report is an infer step over a selected subset of these claims.
 Claim family                         Upstream computation                     Example bound claim
 Dataset scale                        len(payments),                           138,236 transactions across 5 mer-
                                      nunique(merchant),                       chants and 4 card schemes.
                                      nunique(card_scheme)
 Overall fraud rate                   mean(has_fraudulent_dispute)     Overall fraudulent-dispute rate is
                                                                       7.79%.
 ACI breakdown                        groupby(aci).agg(rate, count)    ACI code G: 42.28% dispute rate over
                                                                       25,463 transactions, vs. 0% for other
                                                                       ACI codes.
 Per-merchant ranking                 groupby(merchant).agg(...)       Crossfit_Hanna is the largest mer-
                                                                       chant (55,139 transactions, mean
                                                                       92.07 EUR).
 Hourly fraud profile                 groupby(hour_of_day).mean(...) Hour 8 has the highest dispute rate
                                                                       (6.43%) within the 8–10 AM window.
 Channel risk concentration           join   over  aci,    is_credit, Risk is concentrated in ACI G
                                      merchant×card_scheme             (42.28%), credit cards (10.65%),
                                                                       and Martinis_Fine_Steakhouse-
                                                                       SwiftCharge (10.00%).
 Fee structure                        describe(rate, fixed_amount)     Fee rates span 10%–99% (mean
                                      on fees.json                     54.3%); fixed amounts 0–0.14 EUR
                                                                       (mean 0.069 EUR).
 Geographic concentration             groupby(acquirer_country).size() Netherlands accounts for 57.9% of
                                                                       acquired volume.


Auditability under realistic length. This case makes concrete why the evidence graph matters
more, not less, as the answer becomes longer. The final report contains roughly twenty distinct
numeric claims spread over several paragraphs. Without per-claim provenance, a reviewer who
suspects, for instance, the 42.28% figure for ACI G would have to re-derive it from the raw trajectory
log. With VeriGraph, the same reviewer follows a single edge from the sentence to its bind, and then
from the bind to the deterministic groupby(aci) computation that produced it. The same property
applies to fan-in claims such as the risk-concentration sentence: the reviewer can verify each premise
independently and check that the infer step does not introduce an unsupported numeric value.
A second observation is that the graph cleanly exposes redundancy and mild inconsistency that
prose alone would hide. Several binds in this case, such as two slightly different statements of the
same hourly fraud peak, map to overlapping computation nodes, so that the deduplication needed to
produce a clean report becomes a graph operation rather than a re-reading of free text. We view this
as a representative example of the kinds of audits that become tractable once the answer is a graph.
  Listing 18: Final claim set produced for the payments research-report case (abbreviated).


  [c01]    138236 transactions in 2023, 5 merchants, 4 card schemes.
  [c02]    Overall fraudulent-dispute rate: 7.79%.
  [c03]    ACI ’G’: 42.28% dispute rate over 25463 transactions; other ACI codes ~0%.
  [c04]    Crossfit_Hanna is the largest merchant: 55139 transactions, mean 92.07 EUR.
  [c05]    Per-merchant dispute rates are tightly clustered (7.68%--8.00%).
  [c06]    Acquirer countries: 5 distinct; Netherlands dominates with 57.9%.
  [c07]    Hour 8 is the peak transaction hour; highest hourly dispute rate in 8--10 AM.
  [c08]    Card schemes: GlobalCard / NexPay / TransactPlus / SwiftCharge, 13733--48150 tx.
  [c09]    Fee rates: min 10%, max 99%, mean 54.3%; fixed amounts 0.00--0.14 EUR.
  [c10]    Device mix: ’Other’ (22.4%) and Android most frequent.
  [c11]    Credit-card dispute rate: 10.65% vs. 0.00% non-credit.




                                                       41

<!-- page 42 -->
[c12] 49 distinct merchant category codes (3000--9399).
    [c13] Highest merchant-card-scheme dispute rate: Martinis_Fine_Steakhouse-SwiftCharge (10%).
    [c14] Lowest merchant-card-scheme dispute rate: Belles_cookbook_store-GlobalCard (7.11%).
    [c15] Total transaction value: 12,697,297.46 EUR; mean 91.85 EUR.
    ... (further binds for fee distribution, MCC ranges, and merchant directory metadata)
    [c33] Risk-concentration infer: ACI ’G’, credit cards, and Martinis-SwiftCharge
           jointly account for the channels whose dispute rate exceeds the 7.79% baseline.




F     Reproducibility and Compliance
F.1    Compute Resources

All training and evaluation runs were performed on a cluster of A100-80G GPUs.

        • SFT: 4× A100-80G GPUs, bfloat16, DeepSpeed ZeRO-3, approximate wall-clock time 24
          hours.
        • RL: 8× A100-80G GPUs, with rollout generation and policy updates co-located on the
          same nodes; approximate wall-clock time 48 hours.
        • Inference / evaluation: 4× A100-80G GPUs for agent rollouts and LLM-as-judge eval-
          uation. Average per-benchmark wall-clock time on VeriGraph-8B is approximately 1.5
          hours (TableBench), 0.5 hours (InfiAgent-DABench), 1.0 hour (DSBench), and 0.8 hours
          (DAB-Step Research).

Including preliminary runs, ablations, and failed experiments not reported in the main text, the full
research project consumed roughly 1.5× the budget summarized above.

F.2    Licenses for Existing Assets

We use the following upstream assets in compliance with their respective licenses. All datasets are
used solely for non-commercial research evaluation; we do not redistribute the upstream data or
model weights.

        • TableBench [47]: Apache License 2.0.
        • InfiAgent-DABench [14]: Apache License 2.0.
        • DSBench [23]: MIT License.
        • DABstep [8]: Apache License 2.0.
        • Qwen3-8B [45] (base model): Apache License 2.0.
        • MS-Swift [57] (SFT framework): Apache License 2.0.
        • verl [42] (RL framework): Apache License 2.0.

Our own code and trained checkpoints will be released under the Apache License 2.0, consistent with
the licenses of the upstream training frameworks and base model.

G      Limitations and Future Directions
While VeriGraph achieves strong empirical results, several limitations remain that also point to
promising directions for future work.

Internalizing the evidence graph at scale. Constrained by compute budget and the size of the
available trajectory data, our post-training is performed at a relatively small scale. Although this is
already sufficient to deliver consistent gains, we believe that scaling up post-training, or injecting
structured evidence-graph supervision earlier in the pre-training stage, would let the model internalize
graph construction as a native reasoning skill rather than a learned interface, further improving both
the quality and the efficiency of the resulting reasoning.


                                                    42

<!-- page 43 -->
General task coverage. Our experiments and evaluation focus on data-intensive scenarios, where
traceability and factuality are particularly important and currently under-served. As agent capabilities
continue to mature and real-world deployments expand, we expect attention to shift from raw
accuracy toward auditability and faithfulness across many more task families. Extending VeriGraph
to multimodal reasoning, cross-document synthesis, and long-horizon tasks that span extended time
frames would expose new structural challenges (e.g., visual evidence, retrieval provenance, temporal
dependencies) and new opportunities for evidence-graph supervision.

Richer reinforcement-learning signals. The composite reward we introduce already yields mean-
ingful improvements, but its current realisation is intentionally conservative: it builds on relatively
simple graph-structural features and edge-level verifier checks. A natural next step is to evaluate the
entire evidence graph with more expressive models, for example graph neural networks that score
global coherence and informativeness, or learned critics calibrated against audited reasoning errors.
Incorporating targeted human feedback into the reward design is another promising avenue, which
could guide the policy toward constructing higher-quality, more genuinely useful evidence graphs.

H    Statement on the Use of LLMs
During the preparation of this manuscript, we use LLMs as a general-purpose assistance tool. The
primary role of the LLM is to aid in improving the clarity and readability of the text, as well as to
accelerate the implementation of our research ideas. Specific applications include: (1) Language
and Grammar Correction: Polishing sentence structure, correcting grammatical erros, and refining
word choices to enhance the overall quality of the writing. (2) Paraphrasing and Style Refinement:
Rephrasing sentences and paragraphs to ensure consistency in tone and style throughout the paper.
(3) Code Implementation Assistance: Generating code snippets and providing debugging support to
help implement the proposed algorithms and experimental setups.
It should be noted that all core research concepts, experimental design, data analysis, and conclusions
are developed exclusively by the human authors. Any content or suggestions generated by the LLM,
including code, are critically checked, and substantially edited by the authors to ensure accuracy. The
authors take full responsibility for the final content of this paper.




                                                  43