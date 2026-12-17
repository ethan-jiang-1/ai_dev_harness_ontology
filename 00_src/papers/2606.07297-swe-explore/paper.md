<!-- page 1 -->

SWE-Explore: Benchmarking How Coding Agents
Explore Repositories
Shaoqiu Zhang1∗, Yuhang Wang1∗, Jialiang Liang2∗, Yuling Shi1, Wenhao Zeng1,
Maoquan Wang4, Shilin He5, Ningyuan Xu4, Siyu Ye3, Kai Cai4, Xiaodong Gu1†
1Shanghai Jiao Tong University
2Xinjiang University
3University of Illinois at Urbana-Champaign
4Independent Researcher
5The Chinese University of Hong Kong
§ https://github.com/Qiushao-E/SWE-Explore-Bench
https://huggingface.co/datasets/SWE-Explore-Bench/SWE-Explore-Bench
Abstract
Repository-level coding benchmarks such as SWE-bench have driven a rapid
surge in the capabilities of coding agents. Yet they usually treat coding tasks as
a holistic, binary prediction problem (e.g., resolved or unresolved), neglecting
fine-grained agent capabilities such as repository understanding, context retrieval,
code localization, and bug diagnosis. In this paper, we introduce SWE-Explore, a
benchmark that isolates the evaluation of repository exploration, a critical capability
of coding agents. Given a repository and an issue, SWE-Explore asks an explorer
to return a ranked list of relevant code regions under a fixed line budget. SWE-
Explore covers 848 issues across 10 programming languages and 203 open-source
repositories. For each instance, we derive line-level ground truth from independent
agent trajectories that successfully solved the same issue, distilling the specific
code regions their solution paths actually consulted. We evaluate exploration along
coverage, ranking, and context-efficiency dimensions, showing that these metrics
strongly track downstream repair behavior. Across a broad set of retrieval methods,
general coding agents, and specialized localizers, we find that agentic explorers
form a clear tier above classical retrieval. While file-level localization is already
strong for modern methods, line-level coverage and efficient ranking remain the
key axes differentiating state-of-the-art explorers.
1
Introduction
Repository-level coding benchmarks, such as SWE-bench [11], have driven a rapid surge in the
capabilities of automated coding agents [6, 7, 33]. The ecosystem around these benchmarks has
expanded quickly: new evaluation distributions now cover multilingual repositories, multimodal
software issues, and harder, long-horizon professional tasks [2, 29, 30, 32]. In parallel, scalable
training-oriented resources like SWE-smith [30], SWE-Gym [15], and SWE-Dev [23] are actively
fueling agent development.Supported by these robust resources, frameworks such as SWE-agent [28],
AutoCodeRover [34], Agentless [27], OpenHands [24], Claude Code [1], Mini-SWE-Agent [28], and
AweAgent [3] have successfully turned repository-scale issue resolution into a practical, everyday
testbed for software engineering agents.
However, the widespread adoption of these benchmarks stems from a protocol that is both their
strength and primary limitation: each repair attempt is reduced to a single pass/fail prediction, as
∗Equal contribution
†Corresponding author: Xiaodong Gu, xiaodong.gu@sjtu.edu.cn
Preprint.
arXiv:2606.07297v1  [cs.SE]  5 Jun 2026

<!-- page 2 -->

Existing Benchmark
Agent
</>
?
Explore
Patch
Verify
Resolve Rate
!
End-to-End
vs.
SWE-Explore Benchmark
Issue
+
Repository
Agent
...
Which
contexts are
necessary?
Seen
Unseen
?
?
?
Exploration Quality
Direct Evaluation
Issue
+
Repository
Figure 1: Motivation of SWE-Explore. A holistic metric of resolution rate conflates exploration,
localization, and patch synthesis. SWE-Explore isolates repository exploration as a line-level
evaluation target.
shown in Figure 1. While this binary metric makes models directly comparable, it obscures the
underlying mechanics of success. A holistic pass/fail score cannot reveal which specific step—reading
the relevant code, localizing the bug, generating the patch, or validating the fix—actually succeeded
or failed. Once we step back from this single prediction, two distinct failure modes emerge. An
agent either fails to explore the relevant code for the fix, or it retrieves sufficient evidence but fails to
synthesize a correct patch. While the latter is readily captured by existing executable benchmarks,
the former is largely hidden. A real-world repository contains thousands of files. Determining which
specific lines carries the evidence for a given issue is a daunting challenge, even for the agents
that ultimately solve it. This decomposition is increasingly recognized by recent work on context
management and bug localization [5, 13, 22, 26, 31, 37].
Consequently, the capability of coding agents in repository exploration remains under-measured.
Despite recent efforts to study agentic localization and retrieval [5, 13, 22, 26, 31, 35, 37], existing
evaluations still lack a common, precise target for comparing classical retrievers, search agents, and
long-context selectors. Measuring file or function level localization only indicates whether an agent
reached the right general neighborhood, no metric reveals exactly which lines of code were explored.
Without visibility into line-level coverage, we cannot rigorously evaluate how well an agent explores
a repository before it begins to write code.
In this paper, we introduce SWE-Explore, a benchmark that turns repository exploration into a
comparable evaluation target. Given an issue and a repository, an explorer is asked to return a ranked
list of code regions; we then score that list against ground truth derived from independent agent
trajectories that successfully solved the same issue, asking how early it surfaces the evidence those
trajectories actually relied on. The output format is deliberately simple: sparse retrievers, interactive
agents, and long-context selectors are all compared as producers of the same ranked region list under
a fixed line budget. This lets SWE-Explore evaluate exploration behavior without requiring the
explorer to write or validate a patch.
To check that a higher exploration score actually leads to better repair, SWE-Explore is paired with
a controlled downstream protocol: we feed each explorer’s output—and only that output—as the
available repository context to a fixed coding agent, and measure whether the resulting patch passes
the original test suite. This protocol is not a replacement for the primary benchmark but a way to
verify that what our exploration metrics measure is the same thing that drives downstream success. In
this sense, the downstream protocol serves as an external validity check, while the benchmark itself
remains a lightweight context-selection task.
In summary, our contributions are as follows:
• A new evaluation target. We isolate repository exploration from end-to-end repair and formalize
it as a ranked, line-level context selection task, so that retrievers, search agents, and long-context
selectors can be compared on the axis they are designed to improve.
2

<!-- page 3 -->

Table 1: Comparison of SWE-Explore with existing repository-level coding and exploration bench-
marks across six design dimensions covering ground-truth granularity, evaluation protocol, and
ranked-region assessment.
Benchmark
Exec.
Based
Multi-
Lingual
Line-Level
GT
Trajectory-
Grounded GT
Joint Expl.
+ Repair Eval
Ranked
Region Eval
Loc-Bench [5]
✗
✗
✗
✗
✗
✗
SWE-bench Verified [6, 11]
✓
✗
✗
✗
✗
✗
SWE-bench Multilingual [30]
✓
✓
✗
✗
✗
✗
SWE-bench-Pro [7]
✓
✓
✗
✗
✗
✗
ContextBench [13]
✓
✓
✗
✗
✓
✗
SWE-ContextBench [37]
✓
✗
✗
✗
✗
✗
SWE-Explore (Ours)
✓
✓
✓
✓
✓
✓
• Trajectory-grounded supervision. We propose a novel method to annotate ground truth lines
from successful agent trajectories, with least requiring manual annotation.
• A studied metric set, validated against repair. We systematically compare coverage, ranking,
and budget-efficiency metrics, and use a controlled downstream protocol—where each explorer’s
output is the only context visible to a fixed coding agent—to show that the metrics we keep are
predictive of repair success across a broad set of explorers.
2
Related Work
2.1
Coding Benchmarks
Repository-level benchmarks have established executable issue resolution as the central evalua-
tion target for coding agents. SWE-bench couples issue descriptions, repository snapshots, and
harness-based verification [11], with Verified [6] and Live [33] variants tightening quality and con-
tamination control. Subsequent work broadens the scope along several axes: multilingual coverage
(SWE-bench Multilingual[30], Multi-SWE-bench[32]), multi-turn and rebased settings (SWE-bench
Multimodal[29], SWE-rebench[2]). A second line of work pushes evaluation toward intermediate be-
havior: ContextBench [13] introduces human-annotated gold contexts and scores retrieval over agent
trajectories [13], while SWE-Pruner [26] and SWE-ContextBench [37] respectively benchmark con-
text compression and experience reuse. Related efforts also examine adjacent repository-level abilities,
including hierarchical debugging and correctness checking, programmer behavior patterns, multi-
agent debate, experience-driven repair, and repository-level question answering [4, 12, 16, 19, 21].
These benchmarks either target the full issue-to-patch pipeline or evaluate isolated facets of inter-
mediate behavior; what is missing is a single benchmark in which trajectory-grounded, line-level
exploration quality and its downstream effect on issue resolution can be measured jointly, as shown
in Table 1. This matters because exploration quality is not fully captured by either coarse context
labels or final resolve rate: an explorer may reach the right file but miss the decisive span, or surface
the right evidence too late in a ranked output. SWE-Explore is complementary rather than competing:
it derives line-level supervision directly from successful agent trajectories, evaluates exploration as a
ranked region-list task, and pairs the exploration score with a restricted-context executable validation
on the same instances.
2.2
Explorer Methods
Localization and explorer methods study how relevant code is found inside a repository. Classical
retrieval and bug-localization work ranks code artifacts from natural-language reports, with TF–
IDF [18] and BM25 [17] as lightweight baselines and IR-based bug localization targeting likely faulty
files [36]. Semantic code search and repository retrieval broaden this setting to natural-language-
to-function search and cross-file code completion [8, 14], while nDCG [9] provides a standard way
to reward useful evidence appearing early in a ranked list. Long-context compression work further
highlights that selecting, compressing, and preserving code context are themselves central design
3

<!-- page 4 -->

`
Benchmark Construction
Evaluation & Validation
Solved
Runs
1
2
Read
Actions
3
Line
Regions
Consensus
Human
QA
Solved Trajectories
Run 1
Run 2
Run 3
Run N
Repo-Relative 
Line Regions
1
2
3
4
5
6
7
8
9
...
per 
run
per 
file
Trajectory-Grounded Benchmark Record
Issue (problem statement)
Modified files
Optional context
Metadata & 
provenance
Benchmark
Record
A
Upstream Scoring (Using P)
Issue  + Repo 
Explorer
Metrics
P ≤ B
context
Supports scoring
Supports validation
Human QA
correctness
deduplication
finalization
Read Types
tool view
shell read
grep hit
...
Consensus
Aggregation
Ccore
(high confidence)
Copt
(lower confidence)
P: ranked regions
C_core
C_opt
4
5
Repository   (code base)
P
ranked regions
Source Trajectories
solution-verified coding-agent runs
LLM Agents
IDE Agents
Coding Tools
Coverage
Rank@k
Utility
Restricted-Context Validation
(Using P_B)
`
Restricted repo
Test harness
resolved
failed
B
Fixed patch scaffold
Figure 2: Overview of SWE-Explore. From solution-verified trajectories, SWE-Explore extracts read
actions, aggregates them into core and optional context, and evaluates explorers using both upstream
exploration metrics and downstream restricted-context validation.
choices for code models and agents [20, 25]. These evaluations supply useful methodology, but their
targets are usually query–snippet relevance, next-line completion relevance, or bug-file relevance
rather than the line regions consulted during successful issue resolution.
Recent LLM-based methods move from static retrieval toward interactive exploration.
Au-
toCodeRover combines LLM reasoning, code search, and program analysis [34]; LocAgent [5],
OrcaLoca [31], and CoSIL [10] evaluate localization over files, functions, ranked entities, or iterative
code-graph search; and CodeScout studies pre-exploration for problem-statement improvement [22].
General-purpose coding agents further show that navigation, context management, tool use, and patch
generation are tightly coupled in practical repair [1, 3, 24, 27, 28]. What remains less systematic is a
common target for comparing lexical retrievers, dense retrievers, rerankers, and agentic explorers as
ranked, line-level region producers. SWE-Explore fills this gap with trajectory-grounded line-level
targets and a fixed-scaffold downstream protocol in which only the selected context varies.
3
SWE-Explore Benchmark
3.1
Task Formulation
SWE-Explore formulates repository exploration as a standalone functionality. Given an issue q and a
repository snapshot R, SWE-Explore returns a ranked list of relevant code regions:
f : (q, R) 7→P = (r1, r2, . . . , rK),
where P = (r1, r2, . . . , rK) is the ranked region list. Each region ri = (pi, si, ei) consists of a file
path pi and a line range [si, ei]. SWE-Explore does not require a final patch, does not access the
ground truth, and is not required to interact with the repository. As shown in Figure 2, the benchmark
scores P against trajectory-grounded supervision derived per instance (§3.3) using the metric family
in §3.4. Independently, we use a restricted-context repair bridge (§3.4) as a one-time methodological
validation that these metrics track repair behavior; the bridge is not part of the standard evaluation
loop, and a new explorer can be benchmarked using only the metrics above.
3.2
Data Sources
SWE-Explore is built on three public repository-level data sources: SWE-bench Verified [6, 11], SWE-
bench-Pro [7], and SWE-bench Multilingual [30]. After the solution-verification filter described in
§3.3, we retain 848 instances spanning 10 programming languages and 203 open-source repositories.
4

<!-- page 5 -->

Python (547)
Go (84)
JavaScript (51)
Rust (31)
Java (30)
PHP (28)
TypeScript (27)
Ruby (22)
C (21)
C++ (7)
848
instances
Figure 3: Language distribution of the 848
retained SWE-Explore instances across 10
different coding languages.
Table 2: Per-instance averages of the ground-truth core
context |Rcore| at the file, region, and line granularity.
Mean
Max
Issue Text
Length (Words)
191.2
1,892
Ground-Truth
# Files
4.3
15
Context
# Regions
4.7
15
# Lines
1,578
16,136
Provenance
# Source Trajectories
2.9
4
# Modified-by-Patch Files
1.4
66
Codebase
# Files (non-test)
759
7,649
# Lines (non-test)
179.6K
1.4M
As Table 2 and Figure 3 summarizes, each instance carries on average 4.3 ground-truth files, 4.7
regions, and 1,578 visible lines, embedded in repositories that average 759 files and 180K lines of
non-test source code. Per-source breakdowns and the full benchmark distribution are deferred to
Appendix A.
3.3
Ground-Truth Annotation
SWE-Explore keeps only instances for which we observe at least two successful issue-resolution
trajectories from strong LLMs such as GPT-5.4, Gemini-3-Pro, Sonnet-4.6, GLM-5.1, and Kimi-K2.6.
Instances without two successful trajectories are excluded, because their trajectory-derived context
would not support the cross-run agreement signal used below. After this filter, 848 instances are
retained across the three source datasets.
Trajectory Source.
Directly annotating necessary context by hand is costly at our scale and difficult
to make consistent: hundreds of repository-level issues span ten languages, and annotators may
draw different boundaries around helpers, configuration, and tests. SWE-Explore instead derives
supervision from solution-verified agent trajectories: successful runs by strong coding agents such as
GPT-5.4, Gemini-3-Pro, Sonnet-4.6, GLM-5.1, and Kimi-2.6 under the original harness. For each
retained instance, we collect its successful trajectory set T with |T| ≥2.
We treat regions repeatedly surfaced across independent successful trajectories as a behavioral signal
for core context: they are the code spans that different solution paths naturally explored while
resolving the same issue. Given T, we first intersect read regions across trajectories to obtain
conservative core candidates, then use an LLM-based refinement step to promote a small subset of
model-specific optional reads when they are load-bearing for the issue. Finally, the authors manually
audit every refined ground truth against the issue and trajectories, removing unsupported regions.
Extracting reads.
From each trajectory we collect all read actions that resolve to an explicit file–
interval pair—editor-style view tool calls, command-line reads (cat/head/tail/sed -n), and grep
-n line hits within R—and normalize them into regions (p, s, e). Actions we cannot unambiguously
map to such a pair (e.g., free-form terminal interaction) are discarded rather than heuristically
expanded, keeping the supervision record strictly grounded in observable reads.
Generating regions.
Let R(τ) be the set of (p, s, e) regions extracted from trajectory τ as described
above. We first compute a conservative intersection candidate Rint = T
τ∈T R(τ) and collect model-
specific optional reads outside this intersection as R(m)
opt
=
 S
τ∈Tm R(τ)

\ Rint, where Tm ⊆T
is the successful trajectories from model family m. Intersection and union are taken file-wise at
the line level, so two overlapping reads of parser.py:40–80 and parser.py:60–100 contribute
parser.py:60–80 to Rint.
The final ground-truth core Rcore used in this paper is the refined version of Rint: an LLM-based
refinement step promotes a small subset of optional reads when they are load-bearing for the issue,
and the authors then manually audit the resulting regions. Unless otherwise stated, all later uses of
5

<!-- page 6 -->

Input to Explorer
Issue
Instance: caddyserver__caddy-5626
Repo: caddyserver/caddy
Task: Caddyfile parsing issue
Issue :Caddyfile parser edge case
Repository Snapshot
File Tree (repo-relative)
caddyconfig/caddyfile/
adapter.go
core
dispenser.go
core
lexer.go
core
parse.go
core
test.go
core
utils.go
opt
config.go
opt
caddyfile.go
opt
reader.go
opt
...
Code Viewport: parse.go
1
package caddyfile
2
3
import (
4
"fmt"
5
)
...
...
120
func Parse(...) {
121
...
...
...
340
// parse directive
341
...
...
...
730
}
Scoring target
parse.go [1-730]
core
= target
opt
= diag.
Ground Truth & Evaluation
Ccore
adapter.go
[26-30]
dispenser.go
[1-504]
lexer.go
[1-120]
parse.go
[1-730]
parse_test.go
[248-252]
Copt
lexer.go
[121-340]
parse_test.go
[1-826]
adapter.go
[1-120]
...
Explorer Output P
Rank
File
Region (lines)
GT label
1
parse.go
[1-730]
core
2
dispenser.go
[1-504]
core
3
lexer.go
[1-120]
core
4
adapter.go
[1-120]
core hit
5
parse_test.go
[248-252]
core
Evaluation Scores
Prec.@1
1.00
nDCG@500
0.61
Hit@File
   
Figure 4: Example of a SWE-Explore instance. Left: an issue plus a repo snapshot with the
highlighted core span. Right: trajectory-derived core regions Ccore (scoring target) and optional
regions Copt, an explorer’s ranked prediction scored against Ccore.
Rcore refer to this refined and audited ground truth, and Rcore is the only scoring target in the main
experiments. Figure 4 shows an example instance of SWE-Explore Bench. Details and ablations
comparing pure intersection, refined core, and union variants are deferred to Appendix B.
3.4
Metrics
With ground truth in hand, the next question is how to score an explorer’s ranked region list against
it. Let L(r) ⊆{(p, ℓ)} be the set of (p, ℓ) pairs covered by region r, and for budget B let P≤B be
the longest prefix of P whose cumulative |L(·)| does not exceed B. Write L(P) = S
i L(ri) and
Y = L(Rcore).
Coverage and accuracy.
Precision and recall are defined at the line level, PREC = |L(P) ∩
Y |/|L(P)| and REC = |L(P) ∩Y |/|Y |, with F1 their harmonic mean. We also report two coarser
hit rates that capture the practically important event of overlapping the right code even when line
spans are imprecise: a file-level HITFILE = |{p : ∃i, pi = p} ∩FILES(Y )|/|FILES(Y )|, and a
region-level analogue HITREGION = |{r ∈Rcore : ∃i, L(ri) ∩L(r)̸ = ∅}|/|Rcore|, which counts
the fraction of core regions for which the explorer surfaced at least one overlapping prediction.
Ranking under budget.
We adapt nDCG to a line-budget setting. Each predicted region ri is
assigned a gain gi equal to the number of core lines it covers; regions are processed in their predicted
order, and DCG@B accumulates the discounted gain over the longest prefix whose cumulative line
count stays within the budget B:
DCG@B =
X
i∈P≤B
gi
log2(i + 2).
NDCG@B normalizes this against the best DCG attainable on the same instance under the same
line budget; the ideal-ordering procedure is described in Appendix C. Using a line budget instead
of a rank cutoff means a single verbose region that exhausts the budget without proportional gain is
penalized just as heavily as omitting useful content. We additionally report first useful hit (FUH),
defined as 1 −i⋆/|P| where i⋆is the smallest rank whose visible lines intersect the core target Y
(and 0 if no rank in P does); higher FUH means the explorer surfaced useful evidence earlier.
Efficiency and noise.
Context efficiency is the fraction of predicted visible lines that fall inside
L(Rcore) ∪L(R(m)
opt ), quantifying how much of the selected context is grounded evidence versus
off-target. A complementary noise rate, defined as the fraction of predicted regions overlapping
neither Rcore nor R(m)
opt , serves as a region-level diagnostic.
6

<!-- page 7 -->

Table 3:
Downstream resolve rate under
the restricted-context validation environment
(GPT-5.4 with Mini-SWE-Agent, K=5).
Explorer
Resolve Rate (%)
Oracle
59.7
Random
4.7
TF-IDF
26.0
RAG
23.3
BM25
12.7
CoSIL
59.3
Mini-SWE-Agent
50.0
Openhands
47.7
OrcaLoca
45.3
AutoCodeRover
44.7
LocAgent
44.7
AweAgent
41.3
Codex
50.3
Claude Code
48.0
Table 4: Explorer-level correlation between each up-
stream exploration metric and downstream resolve
rate, computed across all explorers in our pool. ↓
marks lower-is-better.
Metric
Pearson r
Spearman ρ
CtxEff
+0.950
+0.739
FUH
+0.928
+0.675
Rec@100
+0.926
+0.845
HitFile
+0.925
+0.695
nDCG@500
+0.921
+0.460
nDCG@300
+0.920
+0.458
nDCG@100
+0.917
+0.480
HitReg
+0.901
+0.695
Prec
+0.890
+0.671
NoiseReg ↓
−0.812
−0.562
NoiseFile ↓
−0.808
−0.590
Rec@300
+0.769
+0.796
Rec@500
+0.710
+0.796
F1
+0.673
+0.810
Recℓ
+0.617
+0.796
Validation by downstream repair.
To check that the metrics above track downstream repair
behavior, we construct a one-time restricted-context environment: for a given explorer output P, we
hide everything in the repository outside S
i(pi, [si, ei]), and ask a fixed coding agent to produce a
patch that is then judged by the original SWE-bench harness. This is a one-time sanity check on the
metrics and is not part of the standard evaluation procedure, and §4.2 uses it to quantify how well
each metric predicts resolve rate; full implementation details—the sanitized container, the line-budget
value B, the test-callback interface, and the patch scaffold—are given in Appendix D.
4
Experiments
4.1
Setup
Explorers.
We evaluate explorers from four families. Two baselines bound the dynamic range:
Oracle returns Rcore directly, and Random returns uniformly sampled regions. Sparse retrievers are
represented by BM25 [17] and TF–IDF [18]. As a lightweight dense retriever we use a RAG pipeline
instantiated with Potion, a static word-embedding retriever distilled from a sentence transformer.
Finally, the agentic explorers cover five general-purpose coding agents (Claude Code [1], Codex,
OpenHands [24], Mini-SWE-Agent [28], AweAgent [3]) and four published academic localization
agents (AutoCodeRover [34], LocAgent [5], OrcaLoca [31], CoSIL [10]); Oracle in particular plays
a central role in validating our ground-truth construction (§4.2).
Metrics.
Following the analysis in §3.4, we report a combination of strongly predictive metrics
and standard baselines. The primary metrics are Precision, nDCG@500, HitFile, and Context
Efficiency, selected for their high correlation with downstream behavior and low mutual redundancy.
We additionally report Recall, F1, and hit/noise region rates as conventional references, even though
several of these exhibit weaker predictive power individually. Full metric definitions are in §3.4.
Choice of K.
On our refined ground truth, the per-instance number of core regions averages roughly
4.7 after the LLM-refinement step (§3.3). We therefore fix K=5 for every explorer in this paper:
each explorer is asked to return its five most relevant regions, which keeps the comparison both fair
across systems and aligned with the size of the supervision target.
4.2
Downstream validation.
Before using upstream exploration metrics as the main evaluation target, we ask whether they track
downstream repair behavior. On a shared n=150 subset of SWE-Explore Bench, each explorer
7

<!-- page 8 -->

Table 5: Exploration quality at K=5 across different LLMs powering the same Mini-SWE-Agent
scaffold. Bold marks the best result per column; underline marks the second best.
Coverage & Accuracy
Ranking
Efficiency & Noise
Model
HitReg
Prec
Recℓ
F1
HitFile
nDCG@500
Rec@500
FUH
CtxEff
NoiseReg↓
GPT-5.4
0.516
0.542
0.154
0.194
0.655
0.905
0.154
0.927
0.771
0.258
GPT-5.4-mini
0.531
0.509
0.185
0.215
0.649
0.924
0.183
0.956
0.754
0.265
Kimi-K2.6
0.413
0.475
0.117
0.149
0.509
0.739
0.115
0.759
0.676
0.316
Sonnet-4.5
0.428
0.519
0.118
0.154
0.535
0.779
0.116
0.802
0.715
0.279
GLM-4.7
0.289
0.414
0.122
0.148
0.343
0.557
0.105
0.572
0.536
0.465
Gemini-3-Pro
0.268
0.420
0.052
0.079
0.369
0.605
0.052
0.620
0.540
0.467
Table 6: Exploration quality at K=5. Bold marks the best non-oracle result per column; underline
marks the second best. HitReg / HitFile are region-/file-level hit rates; Recℓis line-level recall. ↓
indicates lower is better; all others are higher-is-better. All agentic explorers are driven by GPT-5.4
as the underlying model.
Coverage & Accuracy
Ranking
Efficiency & Noise
Explorer
HitReg
Prec
Recℓ
F1
HitFile
nDCG@500
Rec@500
FUH
CtxEff
NoiseReg↓
Oracle
0.915
1.000
0.953
0.964
0.923
0.858
0.576
1.000
1.000
0.000
Random
0.003
0.002
0.004
0.002
0.004
0.004
0.001
0.006
0.002
0.997
BM25
0.065
0.055
0.021
0.024
0.079
0.132
0.021
0.141
0.087
0.910
TF-IDF
0.121
0.117
0.049
0.054
0.140
0.223
0.049
0.240
0.190
0.821
Potion
0.069
0.055
0.025
0.026
0.088
0.136
0.025
0.146
0.100
0.897
OpenHands
0.514
0.489
0.179
0.209
0.645
0.867
0.177
0.895
0.737
0.245
Mini-SWE-Agent
0.505
0.530
0.151
0.190
0.640
0.885
0.151
0.907
0.754
0.253
AweAgent
0.534
0.577
0.140
0.182
0.682
0.954
0.140
0.975
0.829
0.191
AutoCodeRover
0.272
0.680
0.233
0.291
0.280
0.720
0.165
0.730
0.738
0.034
LocAgent
0.472
0.642
0.191
0.241
0.540
0.950
0.173
0.977
0.799
0.195
OrcaLoca
0.126
0.295
0.033
0.049
0.129
0.311
0.030
0.313
0.317
0.003
CoSIL
0.544
0.581
0.788
0.602
0.544
0.824
0.412
0.920
0.898
0.471
Claude Code
0.531
0.598
0.154
0.202
0.667
0.938
0.154
0.963
0.829
0.186
Codex
0.516
0.523
0.194
0.223
0.649
0.901
0.190
0.936
0.762
0.249
provides its K=5 ranked regions; the resulting context is then given to a fixed Mini-SWE-Agent
patcher backed by GPT-5.4 and Gemini-3-Pro, and we average the SWE-bench harness resolve rate
over the two patchers. Table 4 reports the explorer-level Pearson and Spearman correlations between
each upstream metric and this downstream resolve rate.
Stable signals.
The strongest metrics are not purely file-level or purely recall-based. Context
Efficiency has the highest Pearson correlation (r=0.950), suggesting that useful context must be both
relevant and compact. Rec@100 is the strongest rank-correlated signal (ρ=0.845), indicating that
early coverage under a tight line budget is especially predictive of repair. HitFile, HitRegion, and
FUH remain strong Pearson signals: they capture whether the explorer reaches the right file, overlaps
the right evidence, and surfaces useful evidence early. Precision is also predictive, but it is most
informative when interpreted together with coverage-oriented metrics.
Useful but incomplete signals.
Rank-aware metrics such as nDCG@500 have very high Pearson
correlation but weaker Spearman correlation, indicating that they separate broad quality tiers well but
are less stable for ordering nearby explorers. Recall-style metrics show a budget effect: Rec@100 is
strong in both views, while broader recall metrics and F1 are more rank-sensitive than scale-sensitive,
reflecting their tendency to reward broad reading even when the selected context is not compact.
Noise rates have the expected negative correlation, but serve better as diagnostics than as standalone
success measures. Together, these results justify reporting a mixed metric set rather than a single
score. In Table 6 and Table 5, we therefore emphasize HitRegion, HitFile, Precision, nDCG@500,
FUH, and Context Efficiency, while retaining Recall, F1, Recall@500, and noise-region rate as
complementary diagnostics.
8

<!-- page 9 -->

4.3
Exploration Quality
Table 5 and Table 6 report upstream exploration quality for all explorers and models at K=5. We
highlight the following observations.
Agentic exploration is a clear step above non-agentic retrieval.
Sparse retrievers (BM25, TF–
IDF) and the lightweight dense retriever remain close to Random on most metrics, while every
agentic explorer is substantially higher than them. This confirms that repository exploration is
not well captured by one-shot lexical or embedding retrieval alone: multi-step interaction with the
repository is already necessary to reach the metric range occupied by modern coding agents.
Low F1 is mostly a recall problem.
Despite strong file-level hit rates and ranking scores, most
non-oracle explorers still have low F1, and the limiting term is usually line-level recall rather than
precision. The general-purpose coding agents all reach high HitFile and nDCG@500, but their Recℓ
remains only around 0.14–0.19; AutoCodeRover is highly precise, yet also recall-limited. This
suggests that broad enough repository exploration remains a central bottleneck for current code-agent-
style explorers: they often find plausible files early, but miss many of the specific spans needed to
cover the full ground-truth context.
LLM choice shifts the operating point, but not the bottleneck.
Table 5 controls the scaffold by
running the same Mini-SWE-Agent explorer with different LLMs. The GPT-family models form
the strongest tier, but with slightly different profiles: GPT-5.4 is cleaner and more compact, while
GPT-5.4-mini surfaces more core regions and ranks useful evidence earlier. Kimi-K2.6 and Sonnet-
4.5 form a middle tier, and GLM-4.7 and Gemini-3-Pro lag mainly in coverage and ranking. The
larger pattern is more important than the exact ordering: across all LLMs, file-level hits remain much
stronger than line-level recall, so replacing the base model alone does not remove the exploration
bottleneck. High-recall region discovery still appears to require better exploration mechanisms, not
just a stronger patching model.
General coding agents behave surprisingly similarly.
Claude Code, Codex, OpenHands, Mini-
SWE-Agent, and AweAgent have closely matched profiles across coverage, ranking, and efficiency
metrics. This is notable because they differ in implementation and harness complexity, yet their
exploration outputs occupy nearly the same operating point: high file hit, high early ranking, compact
context, and low line recall. The similarity suggests that a complex repair harness is not necessarily
required to study the exploration subproblem; a simpler explorer interface can expose much of the
same behavior.
Specialized localizers only help when they broaden search.
The academic agents do not uni-
formly dominate general coding agents. AutoCodeRover is precise but conservative, OrcaLoca has
very low noise but misses many relevant regions, and LocAgent resembles the general-agent profile
rather than changing the recall frontier. CoSIL is the main exception: it achieves by far the highest
non-oracle Recℓand F1, suggesting that its iterative code-graph search is an important component
for high-recall exploration. In contrast, explorers that rely more heavily on shell-style navigation or
narrow search actions may reach the right files while still under-covering line-level evidence.
Line-level evaluation adds information beyond file hits.
HitFile remains a strong and useful
signal, as shown by the downstream correlations in §4.2; however, it does not distinguish whether an
explorer actually surfaces the relevant spans inside those files. The contrast between high HitFile and
much lower Recℓacross most agentic explorers supports SWE-Explore’s line-level design: file-level
localization captures reaching the right neighborhood, while line-level metrics measure whether the
evidence needed by successful trajectories is actually exposed.
4.4
Controlled Context Degradation
The previous sections show that explorer behavior differs along coverage, precision, ranking, and
efficiency, and that these differences affect downstream repair. Here we ask a more controlled
robustness question: is a patcher more sensitive to missing relevant context or to redundant irrelevant
context? In the restricted-context validation environment (§3.4), we synthetically perturb Oracle
context by exposing only an α ∈{0, 25, 50, 75, 100} fraction of core regions (missing-context
9

<!-- page 10 -->

0
25
50
75
100
GT fraction α (%)
0
20
40
60
Resolve rate (%)
Easier subset | GPT-5.4-mini
0
25
50
75
100
GT fraction α (%)
0
20
40
60
Easier subset | GPT-5.4
0
25
50
75
100
GT fraction α (%)
0.0
2.5
5.0
7.5
10.0
Resolve rate (%)
Harder subset | GPT-5.4-mini
0
25
50
75
100
GT fraction α (%)
0.0
2.5
5.0
7.5
10.0
Harder subset | GPT-5.4
GT scaling
Noise injection
Figure 5: Resolve rate as the visible context degrades from the Oracle’s full core set Rcore to either
α% of Rcore alone (GT scaling, solid) or α% of Rcore padded back to full size with random non-core
regions (noise injection, dashed).
condition), or by filling the removed budget with randomly sampled non-core regions (redundant-
context condition). We sweep α on two stratified n=150 subsets of SWE-Explore under both a weak
patcher GPT-5.4-mini and a strong patcher GPT-5.4; Figure 5 reports all four panels.
Missing context is the dominant failure mode.
On the easier subset, downstream resolve rate
changes sharply only after enough core evidence is present: performance stays low through partial
context, then jumps between α=50 and α=75. This threshold-like pattern suggests that patchers
are not simply accumulating value smoothly from every additional region; instead, several pieces
of core evidence must be present together before a correct fix becomes likely. Redundant context
is less damaging once this threshold is crossed: the redundant-context curve closely tracks the
missing-context curve for α ≥75, indicating that modern patchers can tolerate extra irrelevant
code when the essential evidence is already visible. This agrees with the metric analysis above:
in the high-coverage regime, missing core evidence matters more than moderate precision loss, so
recall-oriented improvements are more valuable than small filtering gains. Redundancy hurts most
when core evidence is scarce, especially at α=0, where random non-core code lowers resolve rate
by 7–9 pp. The harder subset shows a much narrower range, suggesting that when the issue itself
exceeds the patcher’s capability, improving context alone has limited effect.
The easier-subset dip suggests caution with empty-context baselines.
Both easier-subset curves
dip from α=0 to α=25, especially under the stronger patcher. A plausible explanation is memoriza-
tion: with no repository context, the model may rely on an issue-only prior, while a small incomplete
slice of Rcore pushes it to reconcile partial evidence. Because the dip disappears on the harder subset,
we treat it as a caveat rather than the main effect: empty-context baselines on canonical repositories
may be inflated and should be interpreted carefully.
5
Conclusion
We presented SWE-Explore, a benchmark for evaluating repository exploration independently from
patch generation through ranked, line-level context selection. Using trajectory-derived supervision,
SWE-Explore compares retrievers, search agents, and long-context selectors by the evidence they
surface rather than only by final repair outcomes. Our experiments show that exploration metrics track
downstream repair, that current agents are strong at finding relevant files but remain recall-limited at
the line level, and that missing core evidence hurts more than moderate redundant context. We hope
SWE-Explore provides a focused target for building explorers that read repositories more broadly
and expose the spans repair agents actually need.
