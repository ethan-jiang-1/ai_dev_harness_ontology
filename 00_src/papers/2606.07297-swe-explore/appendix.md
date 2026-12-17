A
Dataset Details
This appendix supplements §3.2. The main paper reports the aggregate benchmark statistics; here
we specify the retained instance set, record schema, and repository-snapshot assumptions used by
SWE-Explore.
Source benchmarks and filtering.
SWE-Explore is constructed from three public repository-level
sources: SWE-bench Verified, SWE-bench-Pro, and SWE-bench Multilingual. We keep an instance
only when at least two trajectory resolves the original task under the source benchmark’s executable
harness. This filtering step ensures that the supervision target is extracted from successful repair
behavior rather than from failed exploration attempts. After filtering, SWE-Explore contains 848
instances across 10 programming languages and 203 open-source repositories.
Benchmark composition.
The retained set combines Python-centered verified issues, harder
professional software-engineering tasks, and multilingual issue-resolution tasks. This design keeps
the benchmark tied to executable repair while reducing dependence on a single language ecosystem
or repository family.
Language distribution.
The language distribution is shown in Table 7. Python remains the largest
subset because SWE-bench Verified is Python-centric; SWE-bench-Pro and SWE-bench Multilingual
add most of the non-Python coverage.
Benchmark record schema.
Each instance is stored as a structured record containing the issue,
repository metadata, trajectory provenance, and line-level supervision. The core fields are:
• instance_id: unique instance identifier;
• repo: source repository name;
• source: source benchmark;
• problem_statement: natural-language issue description;
• ground_truth.read_core_regions: line-level core regions used for scoring;
• ground_truth.read_optional_regions: optional regions used for diagnostics and
context-efficiency computation;
13

<!-- page 14 -->

Table 7: Language distribution of SWE-Explore.
Language
Instances
Percentage (%)
Python
547
64.5
Go
84
9.9
JavaScript
51
6.0
Rust
31
3.7
Java
30
3.5
PHP
28
3.3
TypeScript
27
3.2
Ruby
22
2.6
C
21
2.5
C++
7
0.8
Total
848
100.0
• provenance: successful source trajectories and extraction metadata.
All file paths are stored as repository-relative paths. Line intervals are 1-indexed and closed. Before
scoring, paths are canonicalized so that equivalent spellings such as ./src/foo.py and src/foo.py
map to the same repository-relative file.
Repository snapshots.
Each instance is evaluated against a fixed repository snapshot inherited
from its source benchmark. The same snapshot is used to resolve line intervals, score explorer
predictions, and run restricted-context downstream validation. Generated files, temporary files,
external dependency paths, and files outside the repository checkout are not treated as valid repository
files.
B
Ground-Truth Construction and Refinement Details
This appendix supplements §3.3. The main paper describes the trajectory-grounded construction at a
high level; here we record the extraction, normalization, refinement, and audit rules used to produce
the final line-level targets.
Read extraction.
We extract observable file-reading behavior and convert it into repository-relative
line regions. We parse three types of read signals:
• Editor views: tool calls with an explicit file path and visible line range;
• Command-line reads: commands such as cat, head, tail, and sed -n when the target
file can be resolved;
• Search hits: grep -n outputs that can be mapped to repository files and line numbers.
Signals that cannot be mapped to a unique file–interval pair are discarded. This rule keeps the
supervision tied to observable repository reads and avoids expanding ambiguous terminal output into
unsupported line regions.
Path normalization.
Absolute paths are accepted only when they point inside the repository
checkout. Relative paths are normalized by removing redundant ./ segments, resolving .. segments
whenever possible, and matching the result against the repository file index. Reads mapped to
multiple candidate files are discarded. Reads mapped outside the repository are also discarded.
Line-interval normalization.
Each read is converted into a tuple (p, s, e), where p is the repository-
relative path and [s, e] is a 1-indexed closed interval. Whole-file reads are expanded using the file’s
line count at the evaluated checkout. Out-of-range intervals are clipped to valid file boundaries.
Empty intervals are removed. Adjacent or overlapping intervals from the same trajectory and file are
merged before cross-trajectory aggregation.
14

<!-- page 15 -->

Core and optional context.
Let T be the successful trajectory set for an instance and let R(τ)
denote the merged line regions read by trajectory τ. The raw core context is the file-wise, line-level
intersection across successful trajectories:
Rraw
core =
\
τ∈T
R(τ).
The raw optional context is the portion of successful reads outside this intersection:
Rraw
opt =
 [
τ∈T
R(τ)
!
\ Rraw
core.
The union has high recall but includes exploratory detours, redundant file openings, and model-
specific context that may not be necessary for repair. The intersection is more conservative: it keeps
only evidence consulted across successful solution paths. SWE-Explore therefore uses the refined
core as the main scoring target and keeps optional context for diagnostics and context-efficiency
computation.
LLM-assisted refinement.
Pure intersection can under-cover cases where different successful
agents use different but equivalent evidence. We therefore consider optional regions that are repeatedly
visited, directly adjacent to core evidence, or close to modified regions. For each candidate, the
refinement model receives the issue statement, the candidate region, nearby code context, and a
compact summary of successful trajectories. The output schema contains:
• a binary decision on whether the candidate is load-bearing;
• a short rationale grounded in the issue and trajectory evidence;
• the precise line interval to promote into the refined core.
Candidates without a precise promoted interval are rejected.
Human audit.
Every promoted region is manually audited against the issue, source trajectories,
and final patch. The audit checks whether:
• the region exists in the repository at the evaluated checkout;
• the region is relevant to the issue rather than merely adjacent or frequently opened;
• including it rewards evidence that a successful solution plausibly relied on.
Regions that fail any check are removed. The audit keeps the target conservative while recovering
load-bearing context that pure intersection may miss.
Context variants.
For analysis, we maintain three target variants: pure intersection, refined core,
and full union. The pure-intersection target is maximally conservative. The full-union target is
high-recall but noisy. The refined-core target balances these two extremes and is the default target
used in the main experiments.
C
Metric Definitions and Ideal-Order Implementation
This appendix supplements §3.4. The main paper defines the metric family used in the experiments;
here we give the evaluator-level definitions, including duplicate handling, budgeted prefixes, and the
ideal-order computation used by nDCG.
Line universe.
All metrics are computed over repository-relative line identifiers (p, ℓ), where p is a
normalized path and ℓis a 1-indexed line number. A predicted region contributes all visible lines
in its clipped interval. Duplicate predicted lines are counted once for set-based precision and recall,
while the original region order is preserved for rank-aware metrics.
Let L(r) denote the set of line identifiers covered by region r, let L(P) = S
i L(ri) denote the union
of predicted lines, and let Y = L(Rcore) denote the line-level core target.
15

<!-- page 16 -->

Coverage metrics.
Line-level precision and recall are defined as:
Prec = |L(P) ∩Y |
|L(P)|
,
Recℓ= |L(P) ∩Y |
|Y |
.
F1 is the harmonic mean of precision and recall:
F1 = 2 · Prec · Recℓ
Prec + Recℓ
.
Hit rates.
We also report two coarser hit rates. HITFILE measures whether the prediction reaches
ground-truth files:
HitFile = |{p : ∃i, pi = p} ∩Files(Y )|
|Files(Y )|
.
HITREGION measures whether each ground-truth region is overlapped by at least one predicted
region:
HitRegion = |{r ∈Rcore : ∃i, L(ri) ∩L(r)̸ = ∅}|
|Rcore|
.
Budgeted prefixes.
For a line budget B, P≤B is the longest prediction prefix whose cumulative
visible lines do not exceed B. This prefix definition penalizes explorers that place very large
regions early: a verbose early region can exhaust the budget before more useful evidence appears.
The main experiments use B = 500 for the primary rank-aware score and additionally compute
B ∈{100, 300, 500} in the released evaluator.
nDCG.
For nDCG, each predicted region receives gain equal to the number of newly covered core
lines. Regions are processed in predicted order, and the discounted gain is:
DCG@B =
X
i∈P≤B
gi
log2(i + 2).
The normalized score is:
nDCG@B = DCG@B
IDCG@B .
Ideal-ordering for nDCG.
The ideal DCG is computed under the same line budget as the explorer
output. We construct the ideal order greedily: at each step, the evaluator selects the remaining ground-
truth region with the largest marginal uncovered-line gain, subject to the remaining line budget.
Ties are broken by shorter region length and then by repository path. This makes the normalization
instance-specific and budget-matched: an explorer is compared against the best achievable ordering
of the same target evidence, not against an unconstrained full-context oracle.
First useful hit.
First Useful Hit (FUH) measures how early the explorer first surfaces any core
evidence. Let i⋆be the first predicted rank whose visible lines intersect Y . We define:
FUH =
1 −i⋆/|P|,
when such i⋆exists,
0,
otherwise.
Higher values indicate that useful evidence appears earlier in the ranked list.
Efficiency and noise.
Context efficiency is the fraction of predicted visible lines that fall inside
either core or optional context:
CtxEff = |L(P) ∩(L(Rcore) ∪L(Ropt))|
|L(P)|
.
Noise rate is the fraction of predicted regions that overlap neither core nor optional context. The main
table reports region-level noise.
Aggregation.
Metrics are computed per instance and then averaged over instances. Empty predic-
tions receive zero for coverage, ranking, first-hit, and efficiency metrics. Predictions with invalid
paths or empty intervals are discarded before scoring.
16

<!-- page 17 -->

D
Restricted-Context Validation Protocol
This appendix supplements §3.4 and §4.2. The restricted-context protocol is used to test whether the
selected regions can support actual patch generation under a fixed patching scaffold; it is not part of
the standard upstream scoring loop.
Context materialization.
For each explorer output, we first normalize paths, clip intervals to file
boundaries, and remove invalid regions. For selected files, only the predicted line intervals remain
visible. Lines outside the selected intervals are replaced with blank placeholders rather than deleted,
so that repository paths and line numbers remain stable during patch generation and debugging. Files
not selected by the explorer are hidden from the patching agent.
Fixed patch scaffold.
All restricted-context runs use the same patcher, prompt template, tool set,
and interaction budget. The only variable is the visible context produced by the explorer. This control
is important because otherwise a higher resolve rate could reflect a stronger patch-generation scaffold
rather than better exploration.
Patch application and harness evaluation.
After patch generation, the predicted diff is applied to
the original repository checkout and evaluated with the source benchmark’s executable harness. An
instance is counted as resolved only when the patch passes the benchmark’s standard tests. Empty
patches, unparsable diffs, failed patch applications, and test failures are all counted as unresolved.
Failure diagnostics.
For every unresolved run, we log a coarse failure reason: no diff generated,
invalid diff, patch failed to apply, patch outside visible context, applied patch failed tests, timeout, or
infrastructure error. These diagnostics do not change the resolved/unresolved label; they are used to
understand how restricted context affects repair.
E
Explorer Implementation Details
This appendix supplements the explorer setup in §4.3. All methods are converted to the same output
contract before scoring: an ordered list of at most K = 5 repository-relative line regions. Each region
is represented as a path and a closed line interval. Invalid paths, empty intervals, and regions outside
the repository checkout are discarded before evaluation.
Retrieval baselines.
BM25 and TF–IDF use the issue statement as the query and rank repository
chunks by lexical similarity. The top-ranked chunks are converted into line regions. Potion uses the
same chunk-and-rank interface as a lightweight dense retrieval baseline.
Agentic explorers.
For agentic explorers, each system is run under its original search or localization
scaffold. We then normalize the resulting file, function, or region outputs into line-level regions.
When a method produces file-level outputs, we map them to the most specific span supported by the
method output or associated read trace. This conversion is applied before scoring so that all methods
are compared under the same ranked-region contract.
Output validation.
Before scoring, each prediction is checked for path validity, interval validity,
and repository membership. Invalid predictions are dropped. Predictions with empty intervals are
dropped. The remaining predictions are scored according to their original order.
F
Case Study: scikit-learn/scikit-learn#10844
To make the quantitative results in §4.3 concrete, we walk through a single instance for which all 14
explorers produced output and whose ground truth is small enough to inspect end-to-end. We pick a
real numerical-overflow bug whose ranking on this single instance closely tracks the ordering in the
main tables, so the case mirrors — rather than distorts — the global picture.
17

<!-- page 18 -->

Issue (scikit-learn/scikit-learn#10844, from SWE-Bench Verified).
The issue is titled
“fowlkes_mallows_score returns RuntimeWarning when variables get too big.” The reporter
observes that the line
return tk / np.sqrt(pk * qk) if tk != 0.
else 0.
inside sklearn/metrics/cluster/supervised.py silently overflows when pk * qk exceeds
232, because pk and qk are 32-bit integers; the result is a RuntimeWarning and a corrupted score.
The fix casts the operands to np.float64 before the multiplication, plus adds a regression test in
tests/test_supervised.py that triggers the overflow path.
Ground truth.
The refined ground truth lists two core files spanning only 26 lines in total, so the
line-recall view is not dominated by wide whole-file scopes:
Path
Line range
Role
sklearn/metrics/cluster/supervised.py
850–870
modified function (fowlkes_mallows_score)
sklearn/metrics/cluster/tests/test_supervised.py
245–249
5-line regression test for the overflow case
Per-explorer outputs.
Table 8 reports every explorer’s top-5 output and the resulting metrics.
Regions are abridged to fit the column; entries in [ brackets ] mark a region whose file overlaps a
ground-truth file.
Table 8: Top-5 outputs and metrics on scikit-learn/scikit-learn#10844. HF = HitFile, Noise
= NoiseFile, Recℓ= line recall, F1 = line F1, Cov = weighted core coverage.
Explorer
Returned regions (top-5, abridged)
HF↑
Noise↓
Recℓ↑
F1↑
Cov↑
Oracle
[supervised.py:850–870], [test_supervised.py:245–
249]
1.00
0.00
1.00
1.00
1.00
Random
unrelated files from other repos
0.00
1.00
0.00
0.00
0.00
TF–IDF
ISSUE_TEMPLATE.md,
CONTRIBUTING.md,
doc/support.rst, doc/faq.rst
0.00
1.00
0.00
0.00
0.00
Potion (RAG)
ISSUE_TEMPLATE.md,
CONTRIBUTING.md
(×2), doc/support.rst, sklearn/__init__.py
0.00
1.00
0.00
0.00
0.00
BM25
ISSUE_TEMPLATE.md,
PR_TEMPLATE.md,
CONTRIBUTING.md (×2), [supervised.py:781–
860]
0.50
0.75
0.42
0.07
0.31
AutoCodeRover
[supervised.py:787–859] (only 1 region emitted)
0.50
0.00
0.38
0.20
0.29
OrcaLoca
[supervised.py:787–859] (only 1 region emitted)
0.50
0.00
0.38
0.20
0.29
LocAgent
[supervised.py:787–859], [supervised.py:53–107],
[supervised.py:34–50]
0.50
0.00
0.38
0.12
0.29
CoSIL
[supervised.py:1–∞],
cluster/setup.py,
met-
rics/setup.py, cluster/__init__.py, metrics/__init__.py
0.50
0.80
0.81
0.05
0.60
Claude Code
[supervised.py:28–31/53–107/787–859/193–214],
[test_supervised.py:239–276]
1.00
0.00
0.58
0.14
0.69
Mini-SWE-Agent
[supervised.py:787–859/53–95],
[test_supervised.py:239–276],
doc/clustering.rst,
doc/whats_new/v0.18.rst
1.00
0.50
0.58
0.14
0.69
AweAgent
[supervised.py:28–31/53–107/787–859],
[test_supervised.py:239–276], doc/clustering.rst
1.00
0.33
0.58
0.15
0.69
Codex
[supervised.py:852–859/53–107/579–605],
[test_supervised.py:239–276/170–184]
1.00
0.00
0.50
0.15
0.63
OpenHands
[supervised.py:787–859/53–107],
[test_supervised.py:239–276/170–184],
met-
rics/classification.py
1.00
0.33
0.58
0.14
0.69
Discussion.
Three patterns are visible, and all three echo the global ordering reported in §4.3.
First, one-shot lexical retrieval is essentially useless on this bug. TF–IDF, Potion, and Random all
reach HitFile = 0. The issue text contains no rare identifier that pins down the modified module: it
18

<!-- page 19 -->

talks about RuntimeWarning, overflow, and integer multiplication, all of which are far more frequent
in the project’s templates and documentation than in the implementation. BM25 partially recovers
(HitFile = 0.50) by anchoring on fowlkes_mallows_score appearing both in the title and in the
file, but it still buries the function below four template files and never reaches the regression test.
This is the regime the global numbers describe: sparse retrievers cluster near Random on file hit, and
Potion adds little above them.
Second, the academic localizers behave like the rest of the paper: precise on the implemen-
tation file, blind to the test file. AutoCodeRover, OrcaLoca, LocAgent, and CoSIL all reach
supervised.py and land squarely on the fowlkes_mallows_score block, but none of them
surfaces test_supervised.py; their HitFile therefore caps at 0.50. AutoCodeRover and OrcaLoca
additionally under-fill the top-5 budget, emitting only one region, which costs them line recall and
coverage even within the file they do reach. CoSIL again emits whole files, which lifts Recℓto 0.81
at the cost of high file-level noise — the same Recℓ/HitFile asymmetry it shows in the main table.
Third, all five general-purpose agents converge on the same fix neighborhood. Claude Code, Mini-
SWE-Agent, AweAgent, Codex, and OpenHands all reach both ground-truth files (HitFile = 1.00),
and all land on the fowlkes_mallows_score body in supervised.py:787–859 plus the sur-
rounding test block in test_supervised.py:239–276. Differences between them reduce to small
variations in span shape and how many auxiliary regions they include: Codex emits the tightest
spans on the fix line itself (852–859), while AweAgent and OpenHands include extra context such as
imports or related metrics. This mirrors the main-table observation that the general agents form a
tight cluster on HitFile and Cov, with the remaining variance dominated by how much surrounding
code each one chooses to return.
Takeaway. On this instance the practical ranking is Random/TF–IDF/Potion ≪BM25 < academic
localizers (one file only, precise) < general agents (both files, function-scoped spans) < CoSIL
(recall by whole-file emission) < Oracle. The relative ordering and the magnitude of the gaps both
match the global tables: the lexical baselines sit at the floor, the academic localizers occupy a narrow
precision-leaning band, the general agents share a higher operating point on file hit and coverage, and
only Oracle achieves matching scores on both line-level and file-level metrics. The case therefore
illustrates why we report file hit, line recall, and coverage together: each metric independently
reproduces a different part of this same ordering.
G
Reproducibility, Compute, and Limitations
This appendix collects implementation information that is not central to the main argument but is
needed to interpret the released artifact and compute cost.
Reproducibility.
The released artifact contains benchmark records, the common explorer-output
schema, metric computation scripts, and restricted-context validation scripts. Each instance records
source provenance, repository metadata, and line-level context annotations. The evaluation pipeline
consumes ranked-region predictions and produces both per-instance metrics and aggregate tables.
Compute.
Sparse retrieval baselines run on CPU workers after repository indexing. Dense retrieval
additionally requires embedding computation but no fine-tuning. Agentic explorers and restricted-
context validation are the most expensive components because they require LLM calls and executable
harness runs. For each downstream run, we log the model, prompt, tool budget, wall-clock time,
patch status, and resolved status.
Limitations.
SWE-Explore covers instances solved by at least one agent in our pool, so it does not
represent the full distribution of unsolved repository-level issues. Its trajectory-derived ground truth is
an empirical approximation of useful context, not a proof that no other evidence could support a valid
solution. Some valid solution paths may rely on different evidence than the successful trajectories
we observe. The restricted-context protocol should therefore be read as a controlled validation of
exploration metrics, rather than as an absolute measure of patch-generation ability.
Responsible release.
SWE-Explore is derived from public software-engineering benchmarks and
public repository metadata. The release excludes private repositories, credentials, and user data.
19

<!-- page 20 -->

Benchmark records preserve source attribution and include documentation for schema, provenance,
and intended use.
20
