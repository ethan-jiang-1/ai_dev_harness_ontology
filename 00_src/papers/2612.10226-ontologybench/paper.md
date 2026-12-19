---
converter: pymupdf
arxiv: "2612.10226"
pages: 29
---


<!-- page 1 -->
OntologyBench: Benchmarking How Agents
Construct, Utilize, and Refine Ontologies for
Enterprise Data
Yisen Gao1, Boyi Zhang1, Hong Ting Tsang1, Runyu Zhou1, Qiqi Wu1,
Lijinfen Wan1, Qidi Kong1, Minho Joh1, Jinyu Wu1, Jiawei Zhou1, Haoyu Huang1,
Zhongwei Xie1, Yufei Li1, Qiao Xiao1, Jiaxin Bai2, Yangqiu Song1
1Department of Computer Science and Engineering, The Hong Kong University of Science and Technology
2Department of Computer Science, Hong Kong Baptist University
ygaodi@connect.ust.hk
Code: https://github.com/HKUST-KnowComp/OntologyBench
Data: https://huggingface.co/datasets/Eason-nuo/OntologyBench
Abstract. Enterprise data agents increasingly rely on an ontology (a structured semantic layer specifying
physical schemas, column mappings, and domain concepts) to reason over heterogeneous enterprise data.
Although recent work proposes constructing such ontologies automatically with large language models
(LLMs), no benchmark evaluates built ontologies against data-verified ground truth or measures whether they
genuinely improve downstream analytics. We introduce ONTOLOGYBENCH, a benchmark of 109 enterprise
data units drawn from four public sources (Power BI projects, SQLite databases, relational databases, and
multi-domain data lakes), each paired with a human-verified, executable gold ontology in the three-layer
Apache Ossie format. ONTOLOGYBENCH evaluates a closed loop of three tasks: constructing an ontology
from raw data (T1), utilizing an ontology to answer 311 audited analytical questions (T2), and refining a
built ontology from downstream execution failures (T3). Across 1,308 construction runs, 9,641 downstream
attempts, and nine repair configurations spanning four harnesses and four LLMs, we establish four main
findings. First, human-verified gold ontologies consistently improve every downstream solver by 8.2 to
13.2 points over raw data at negligible compute overhead. Second, automatically built ontologies reach an
objective score of at most 0.59 (0.64 subjectively), yield no statistically significant downstream gain, and
actively cause negative transfer when physical quality or join precision is low, accounting for over one-third
of the gap to gold. Third, general-purpose coding agents outperform dedicated ontology builders across
all configurations because they flexibly write code to parse raw files, verify data invariants, and iteratively
self-check their outputs, whereas dedicated builders remain far less flexible in parsing and verification.
Fourth, in T3, even with unlimited repair time, solver reasoning notes, and leakage-free reference feedback,
structural improvements remain modest and largely localized to seen units: agents reliably recover failed
training questions, yet achieve zero significant generalization on held-out questions and still trail gold by
a wide margin. Together, these results pinpoint verifiable physical grounding, business semantics, and
cross-unit generalization as the core bottlenecks of automated enterprise ontology engineering.
Keywords: Ontology Construction, Semantic Layer, Enterprise Data Agents, Ontology Refinement, Benchmark
1
arXiv:2612.10226v1  [cs.AI]  7 Dec 2026

<!-- page 2 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
1 Introduction
Large language model (LLM) agents have progressed rapidly from single-turn question answering to tool-
augmented workflows and multi-step deep research [7, 21, 22, 24]. Beyond general-purpose assistance,
they are increasingly deployed in real enterprise production environments [6], where dedicated data
and enterprise agents [15, 23] write code and SQL queries to solve analytical problems over internal
data. Yet enterprise data is rarely clean or well-structured: it often lives in heterogeneous data lakes
comprising hundreds or thousands of database tables, Power BI exports, multi-sheet spreadsheets, and
raw files that far exceed any model’s context window. Even when an agent can write valid SQL or Python,
critical semantics are missing from the raw schema: the columns required to answer a question are often
split across heterogeneously formatted tables under mismatched names, with no explicit specification of
how they join or what their codes and metrics mean. Left to discover, parse, and join these sprawling
repositories from scratch on every query, raw data agents still fall short.
To make agents effective in enterprise settings, ontologies (often referred to as semantic layers in
industry) have attracted growing attention as a bridge between complex enterprise data and analytical
agents [1, 3]. Following industrial standards such as Palantir Foundry and Open Semantic Interchange
(OSI, Apache Ossie) [1], an ontology is an explicit, machine-readable specification composed of three
layers: a semantic layer (S) that specifies how raw sources are parsed, which keys and grains are unique,
how tables join and with what cardinality, and what units, codes, and sentinel values mean; a mapping
layer (M) that binds physical columns to business roles and conditional interpretations; and an ontology
layer (O) that defines entity concepts, relationships, inheritance hierarchies, and domain constraints. Early
deployments relied on human analysts to author and maintain this artifact before exposing it to agents.
As agentic automation has matured, however, the field has moved decisively toward automating the entire
lifecycle: letting LLMs construct, utilize, and refine ontologies directly from raw data [4, 16, 23].
This shift exposes a blind spot between two rapidly growing lines of work. On one side, ontology-
grounded agents [17, 19] assume that an accurate, authoritative ontology is already given before querying.
On the other side, automated ontology construction systems [4, 16, 23] induce schemas directly from raw
tables, yet validate them mainly through internal graph heuristics or self-contained downstream tasks.
Whether an automatically constructed, imperfect ontology genuinely helps a capable downstream agent,
or instead misleads an agent that would otherwise answer correctly, has never been systematically tested.
This raises three linked questions across the lifecycle:
• Q1 (Construct): Can agents construct accurate ontologies directly from raw enterprise data?
• Q2 (Utilize): Can agents utilize an ontology to improve downstream performance, or do noisy,
partially correct ontologies cause negative transfer?
• Q3 (Refine): Can agents refine a defective ontology based on downstream execution failures so
that the improvement generalizes to unseen questions?
Existing benchmarks cannot answer these questions because they lack verified ground truth on both
the ontology and the downstream side. Data-agent benchmarks [8, 10–12, 20] supply raw files and
analytical questions, yet provide no reference ontology, and even their own reference answers contain
substantial errors that obscure solver failures. Without data-verified gold ontologies, ontology quality
itself cannot be measured rigorously: relational database benchmarks supply foreign key graphs without
business or parse semantics [18], while ontology learning and knowledge graph construction benchmarks
evaluate schema induction from text rather than declarations executable against tables [2, 3]. Moreover,
existing system evaluations couple ontology construction with downstream answering on their own tasks,
lack leakage controls, and evaluate descriptions only on matched items (which hides omitted entities and
mappings), making it impossible to separate ontology quality from solver skill or isolate negative transfer.
ONTOLOGYBENCH. We introduce ONTOLOGYBENCH, the first benchmark that evaluates the full
construct, utilize, and refine ontology loop over heterogeneous enterprise data with data-verified gold
2

<!-- page 3 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
ontology. ONTOLOGYBENCH spans 109 data units (2,748 raw files) drawn from four public sources
ranging from clean relational schemas to raw data lakes: BI-Bench [8], FDABench [20], RelBench [18],
and KramaBench [10], covering enterprise, scientific, biomedical, and public-sector domains. For every
unit, we construct a three-layer Apache Ossie gold ontology [1] extended with executable data-level
semantics via AI pre-annotation, targeted review across seven human annotator groups, and exhaustive
verification against raw data, while auditing and repairing defective downstream reference answers. We
evaluate two dedicated ontology builders (OGDA and Auto Ontology) and two general-purpose coding
agents (Codex and Claude Code) across four LLMs (GPT-6.1-sol, Claude Opus 5.5, DeepSeek-V4.1-Flash,
and GLM-5.3-Flash) over all three tasks.
ONTOLOGYBENCH operationalizes these three questions into a closed-loop evaluation (Figure 1):
• T1 Construct. Given raw data with schema ground truth masked, build a three-layer ontology from
scratch, evaluated against gold with eleven objective metrics and a coverage-aware LLM judge.
• T2 Utilize. Given no ontology, the gold ontology, or a T1-built ontology, answer 311 downstream
analytical questions to test whether agents effectively exploit ontologies and when imperfect ones
hurt performance.
• T3 Refine. Given its T1 ontology and downstream execution failures on a training split, refine the
ontology and evaluate whether structural quality and downstream accuracy improve on held-out
questions.
Findings. Our evaluation reveals a sharp divide between human-verified and automatically built ontolo-
gies:
1. Verified ontologies consistently help every solver. Providing the gold ontology yields consistent,
statistically significant gains (+8.2 to +13.2 points) across every tested solver and data source at
negligible compute overhead.
2. Automatically built ontologies fall short and can actively mislead. Even the strongest builders
leave substantial headroom and yield no statistically significant downstream improvement over raw
data; imprecise ontologies actively cause negative transfer, overriding correct solver priors.
3. Coding agents outperform dedicated builders through flexible parsing and self-checking.
General-purpose coding agents consistently outrank dedicated builders on both objective and
subjective evaluations because they flexibly write code to parse heterogeneous files, probe data
invariants, and iteratively self-check their outputs, whereas dedicated builders lack this flexibility
and omit key semantic constructs.
4. Feedback-driven repair remains localized and rarely generalizes. Even with unlimited repair
time, solver reasoning notes, and leakage-free reference feedback, structural improvements con-
centrate on seen units and reliably recover training failures, yet fail to generalize significantly on
held-out same-unit or cross-unit questions and remain well below gold.
2 Related Work
From schema discovery to automated ontology construction. Classical data management studies
discover joinable columns and match schemas across data lakes [5, 9], while recent relational benchmarks
and graph methods infer primary and foreign keys over multi-table schemas [14, 18]. Moving beyond
physical keys toward richer business semantics, industrial semantic-layer standards such as Apache
Ossie (Open Semantic Interchange) [1] organize enterprise knowledge into vendor-neutral semantic,
mapping, and ontology layers. Building on LLMs, recent benchmarks and systems automate ontology
learning, construction, and evolution: LLMs4OL evaluates ontology typing and taxonomy extraction
from text [2]; AutoSchemaKG induces schemas from web-scale text [3]; NVIDIA Auto Ontology
3

<!-- page 4 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
RAW
DATA
ONTOLOGY
TASKS
Heterogeneous Enterprise Data
BI & Sheets
Excel · CSV
Relational DBs
SQL · Multi-table
Semi-Structured
HTML · Fixed-width
Data Lakes
Nested · Domain
Three-Layer Enterprise Ontology
S
Semantic Layer
| Parsing · Grains · Joins · Metrics
M
Mapping Layer
| Column Bindings · Conditional Rules
O
Ontology Layer
| Concepts · Hierarchies · Constraints
Gold Ontology
Human-Verified
Data-Executable
Closed-Loop Lifecycle
T1 · Construct
• Raw Data →S / M / O
• Intrinsic Eval vs. Gold
T2 · Utilize
• none / built / gold
• Unlocks vs. Neg. Transfer
T3 · Refine
• Train Failures →Repair
• Held-out Generalization
annotate
built
use
repair
held-out re-evaluation
Figure 1: Overview of ONTOLOGYBENCH. Top: heterogeneous enterprise data repositories across four sources.
Middle: the three-layer Apache Ossie ontology (S, M, O) with data-verified gold references. Bottom: closed-loop
evaluation across T1 (Construct), T2 (Utilize), and T3 (Refine).
compiles enterprise ontologies from databases to ground agent queries [16]; OGDA constructs ontologies
via a proposer-verifier loop with data-level hypothesis tests [23]; and EvoOntology maintains a self-
evolving ontology layer [4]. However, prior work either stops at isolated foreign keys or text-induced
graphs, or evaluates end-to-end systems on self-contained tasks without a shared, data-verified ground
truth. ONTOLOGYBENCH adopts Apache Ossie unchanged as its base format and unifies evaluation
across heterogeneous enterprise lakes, covering parse rules, composite and non-equi joins, directional
cardinalities, minimal grains, and business semantics.
Data agents and benchmarks. On the downstream side, text-to-SQL benchmarks such as BIRD [13]
and Spider 2.0 [11] evaluate query generation over known schemas, while heterogeneous data-agent
benchmarks and systems such as DS-STAR [15], BI-Bench [8], FDABench [20], DACOMP [12] and
KramaBench [10] test end-to-end analytics over raw projects and data lakes without providing reference
ontologies (and often contain unaudited reference-answer errors). Conversely, ontology-grounded agents
such as OG-RAG [19] and AgentOnto [17] demonstrate that ontologies can guide retrieval and enterprise
analytics, yet assume an accurate ontology is already given. ONTOLOGYBENCH bridges these two lines
by auditing real enterprise data and analytical tasks from existing benchmarks and pairing every unit with
an executable gold ontology, enabling controlled evaluation of ontology construction (T1), downstream
utility versus negative transfer (T2), and feedback-driven repair (T3).
3 Problem Formulation and Benchmark Construction
3.1 Problem Formulation
Data unit. A data unit U = (F,Q) consists of a collection of raw files F stored in heterogeneous forms
(e.g., tables, spreadsheets, raw text files, and data dictionaries) together with a set of analytical questions Q
paired with reference answers. Crucially, F is given only as an unlinked data lake: cross-file relationships,
foreign keys, parse specifications, and schema metadata are not provided.
4

<!-- page 5 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Ontology. An ontology O for a data unit U is a structured, machine-readable specification organized
into three layers:
• Semantic layer (S) grounds raw files into queryable semantic tables. It specifies file-level parse
rules and reshaping transforms (such as unpivoting wide tables), primary keys and table grains,
physical join paths (including composite keys, non-equi join types, and directional cardinalities),
derived metric definitions, and column-level datatypes, units, coded value labels, and sentinel
markers.
• Mapping layer (M) bridges the physical representation in S and the conceptual schema in O. It
binds physical columns and expressions to domain concepts and entity roles, reconciles naming and
formatting mismatches across tables, specifies how keys identify entity instances, and defines con-
ditional mappings for polysemous columns whose meaning depends on companion discriminator
fields.
• Ontology layer (O) captures the abstract, storage-independent semantics of the domain. It
defines entity types and value types, semantic relationships with directional roles and descriptions,
inheritance hierarchies across entity classes, and executable domain constraints (such as value
bounds, enumerations, and structural invariants) that hold over the underlying data.
T1 Construct. Given only the unlinked raw files F, with all explicit schema ground truth and inter-file
links absent and the question set Q completely hidden, the task is to induce and construct an accurate
three-layer ontology O directly from F. The constructed ontology must be internally valid, consistent with
the raw data, and aligned with the domain semantics captured by a human-verified reference ontology.
T2 Utilize. Given a question q ∈Q, the raw files F, and an ontology O, the task is to answer q over F by
leveraging the semantic and structural specifications in O. Specifically, T2 evaluates whether an agent
can accurately interpret the declared semantics in O, ground them onto the underlying files in F, and
exploit them to complete downstream analytical tasks more effectively.
T3 Refine. We partition the question set into a training split Qtrain and a disjoint held-out test split
Qtest (Q = Qtrain ⊔Qtest). Given an initial ontology O, the raw files F, and downstream failure feedback
observed on Qtrain (without access to Qtest), the task is to refine O into an improved ontology O′ that
corrects underlying structural and semantic defects rather than overfitting to training items, measured by
both intrinsic quality and generalization on the unseen split Qtest.
3.2 Data Sources and Units
We construct ONTOLOGYBENCH from four complementary public sources, each contributing data units
U = (F,Q) that differ in scale, schema structure, and raw file form (Table 1). Specifically: (i) BI-
Bench [8] contributes 83 Power BI business intelligence projects comprising 868 raw CSV exports (some
stored in wide or transposed layouts) and 94 analytical questions across commerce, finance, operations,
and healthcare; (ii) FDABench [20] contributes 10 relational databases from the BIRD SQLite split
(65 exported table files and 118 audited questions) spanning retail sales, sports, finance, bioinformatics,
and public statistics; (iii) RelBench [18] contributes 10 large-scale multi-table relational databases (73
table files, used for T1 construction only without Q) covering e-commerce, SAP ERP, clinical trials,
and online communities; and (iv) KramaBench [10] contributes 6 complex domain data lakes across
archeology, astronomy, biomedical research, environmental monitoring, legal consumer protection, and
wildfire response, totaling 1,742 raw files and 99 questions. Overall, ONTOLOGYBENCH spans 109 data
units, 2,748 raw files, and 311 audited downstream questions (filtered from 331 original candidates; §3.5)
across enterprise, scientific, and public-sector domains, providing a rich heterogeneous data-lake testbed
for ontology construction, utilization, and repair. In every case, shipped schema ground truth (Power BI
relationships and transforms, SQLite DDL, BIRD column descriptions, and RelBench key manifests) is
masked from F during evaluation, leaving only the unlinked raw files.
5

<!-- page 6 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 1: Data sources in ONTOLOGYBENCH.
Source
Units
Raw files
Orig. Q
Fil. Q
Forms
BI-Bench [8]
83
868
100
94
CSV exports (some wide or transposed)
FDABench [20]
10
65
127
118
Parquet exports of SQLite tables
RelBench [18]
10
73
-
-
Parquet exports of relational tables
KramaBench [10]
6
1,742
104
99
CSV, multi-sheet xlsx, fixed-width text (.dat,
.lst, .tle, .sp3), HTML tables, CDF, GeoPack-
age, NumPy archives, data dictionaries
Total
109
2,748
331
311
3.3 Ontology Format
Each ontology O is serialized in the Apache Ossie format [1] as three linked YAML files corresponding
to the semantic layer (stored as Ossie’s semantic_model file), mapping layer (mapping), and ontology
layer (ontology), preserving Ossie’s native description and ai_context fields for concept definitions
and usage hints.
Because core Ossie targets pre-loaded warehouse tables, it omits several execution-critical realities
of raw data lakes: how an arbitrary file is parsed and reshaped into a table, when tables link through
non-equality joins (such as time windows, as-of matching, or spatial containment), what coded values
or row-dependent units mean, and how a single polysemous column shifts meaning according to a
companion discriminator column. Rather than breaking compatibility with a bespoke schema, we
store these additions (along with conditional mappings and item-level audit metadata) inside Ossie’s
official custom_extensions slot under the vendor tag EOB, keeping every file valid under standard Ossie
schemas. A companion checker verifies these extensions and all cross-layer references (such as ensuring
every mapping resolves to an existing modeled column), and internal annotation metadata (provenance,
confidence, and review notes) is stripped before any ontology is exposed to a downstream solver (§4.2).
3.4 Gold Ontology Annotation
AI pre-annotation. Writing a three-layer ontology from scratch for a BI project with over 300 columns or
a scientific data lake with 22 tables (some exceeding one million rows) is impractical for human annotators.
We therefore generated a primary draft for each of the 109 units using Claude Code (Claude Opus 5.5,
xhigh effort) with access to the raw files, source schema artifacts (Power BI models, SQLite DDL,
BIRD descriptions, and RelBench key manifests), downstream questions, and search. The annotation
agent was instructed to convert shipped ground truth faithfully (flagging suspected source errors only
in internal notes), verify every structural claim directly against the data (key uniqueness, join inclusion,
value distributions, and sentinel values), attach a calibrated confidence score in [0,1] to each item, and
never leak question-specific hints into solver-visible fields. Each draft was required to pass the official
Ossie validators, our extension checker, and an answerability check. Across all 109 units, this produced
12,902 confidence-scored declarations, of which 12,464 (96.6%) were high-confidence (≥0.8) and 438
(3.4%) were low-confidence (< 0.8).
Human review. Rather than spreading manual effort uniformly, seven reviewers audited the highest-risk
subset: all low-confidence items, all 380 AI-inferred joins, all 183 natural-language-only rules, and every
downstream question that the draft failed to reproduce (2,105 ontology items and 258 questions in total).
Disputed cases followed three fixed adjudication rules: (i) record cardinality strictly as the empirical
relation between table grains, (ii) strip unverifiable currency, unit, or code assertions unless backed by
positive evidence (hedging speculative claims), and (iii) reject keyless joins inferred only from arithmetic
agreement. Overall, 1,383 reviewed items (65.7%) were accepted and 722 (34.3%) were modified or
rejected, yielding 337 logged errors (2.6% of all draft items, primarily unit, sentinel, cardinality, grain,
6

<!-- page 7 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
and hedging fixes; Table 3) alongside 124 defective source reference answers (§3.5).
Executable verification and discrepancy audit. For the remaining high-confidence declarations (≥0.8),
we first run an executable structural check directly against the raw files. 100% of all 22,368 executable
checks pass across table loading, parse consistency, field expressions, primary keys, table grains, mapping
expressions, and join inclusion and cardinality, fixing 51 structural defects from the draft with zero
regressions. Second, based on T1 performance, we inspect the error cases of strong models and select 11
units for further human screening and review (confirming 8, adding missing join conditions in 3), yielding
the gold ontology.
0.25
0.50
0.75
1.00
Ossie Schema
(1.000)
Cross-Layer Ref.
(1.000)
Table Loading
(1.000)
Parse Rules
(1.000)
Field Exprs.
(1.000)
Primary Keys
(1.000)
Table Grains
(1.000)
Mapping Exprs.
(1.000)
Joins & Card.
(1.000)
Zero Regression
(1.000)
T2 GT Reprod.
(1.000)
11-Dimension Gold Verification Profile
Figure 2: Eleven-dimension independent verification
profile of the gold ontology: 100% across all eleven
dimensions.
Scale, quality profile, and draft-to-gold compar-
ison. Tables 2 and 3 summarize the three-layer
scale and annotation audit statistics across all 109
units, while Figure 2 plots the eleven-dimension
non-circular verification profile against schema val-
idators, physical data invariants, and downstream
execution. On the 311 filtered T2 tasks, the gold
ontology achieves 100% downstream ground-truth
reproduction (311 of 311 across BI-Bench, Kram-
aBench, and FDABench, plus 138 of 138 verifiable
SQL splits on RelBench). Compared against the
gold ontology, the initial Claude Code draft achieves
0.998 on our eleven-metric objective suite (S 0.997,
M 1.000, O 0.998) and 0.973 on the two-judge sub-
jective suite (DeepSeek 0.966, GLM 0.980), show-
ing that the draft captured the global structure well
while targeted human review and executable verifica-
tion eliminated unsupported assertions and high-risk
edge-case errors.
Table 2: Three-layer scale of the gold ontology across all 109 units.
Semantic Layer (S)
Ontology Layer (O)
Mapping Layer (M)
Source
Units
Tables
Fields
Joins
Metrics
Entities
Value Types
Concept Rels
Constraints
Concept Maps
BI-Bench
83
868
6,779
901
440
943
2,748
4,977
1,537
819
FDABench
10
67
508
85
5
95
238
494
180
77
RelBench
10
75
713
97
55
120
345
740
258
98
KramaBench
6
147
1,235
144
33
145
407
1,018
300
121
Total
109
1,157
9,235 1,227
533
1,303
3,738
7,229
2,275
1,115
Table 3: Gold ontology audit statistics across the four sources: draft confidence, human review outcomes, repaired
structural and semantic errors, and defective source reference answers.
Source
Draft
Items
High Confidence
(≥0.8)
Reviewed
Accepted
Modified /
Rejected
Structural
Errors
Semantic
Errors
Questions
Wrong
BI-Bench
9,048
8,687 (96.0%)
1,799
1,118
681
14
289
0
FDABench
856
844 (98.6%)
44
40
4
0
4
113
RelBench
1,207
1,189 (98.5%)
64
55
9
3
11
-
KramaBench
1,791
1,744 (97.4%)
198
170
28
34
33
11
Total
12,902
12,464 (96.6%)
2,105
1,383
722
51
337
124
7

<!-- page 8 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
3.5 Answer Errata and Question Pool
With the verified gold ontology in place to benchmark ontology construction in T1, we next build the
downstream question-answering pool for T2 and T3. Because RelBench’s official downstream tasks are
predictive machine-learning tasks over tables rather than semantic and analytical question answering, we
construct the downstream evaluation pool over the remaining three sources: BI-Bench, FDABench Lite,
and KramaBench.
During human review of the downstream tasks, we found that 124 of the 258 inspected questions
had defective source reference answers and 45 had ambiguous wording. Wherever a question could be
repaired from the raw data, we prioritized fixing it rather than discarding it: updating defective reference
answers (47 tasks in the final pool across FDABench Lite and KramaBench), aligning multi-variant gold-
verified reference sets (covering alternative valid SQL projections, code-versus-name representations,
and canonical temporal or rounding forms), and clarifying ambiguous phrasing or unit conventions, while
preserving all original answers alongside our published errata. Tasks that could not be repaired, such as
those referencing files absent from the data lake, requiring unavailable external physics packages in an
offline sandbox, or containing unresolvable ambiguities, were excluded directly (20 of 331 candidate
tasks removed across the three sources). This yields our final T2 pool of 311 audited questions over 94
units (99 KramaBench, 94 BI-Bench, and 118 FDABench Lite; Table 1), all achieving 100% reproduction
under the gold ontology.
3.6 Splits for Repair
T3 requires that the repairer never sees the questions it is scored on. We construct a single model-agnostic
partition over the downstream question pool, separating it into a training split (whose execution failures
are exposed as repair feedback) and two disjoint held-out evaluation splits: a same-unit split drawn from
units seen during training and a cross-unit split drawn from completely unseen units (Table 4).
Table 4: Statistics of the T3 repair splits.
Split
Ontologies (Units)
Raw Files
Questions
Relation to Training Units
Training
50
633
118
Feedback source
Held-out (Same-Unit)
20
303
86
Subset of training units
Held-out (Cross-Unit)
44
1,997
107
Disjoint (unseen units)
4 Evaluation Protocol
We evaluate the three tasks in ONTOLOGYBENCH under a unified principle: every score is grounded in
either the raw files or audited downstream execution, rather than string matching on arbitrary concept
names. Below we define the abstract evaluation protocol for ontology construction (T1), downstream
utilization (T2), and feedback-driven repair (T3).
4.1 T1: Column-Anchored Intrinsic Scoring
Physical column anchoring and eleven objective metrics. A built ontology and the gold ontology
are free to name modeled tables, logical columns, and domain concepts differently, making name-based
matching brittle. Rather than matching strings, we ground every declaration to its physical origin in
the raw data lake. An anchor is a pair (lake_file, source_column), extracted from each table’s
declared raw file path and each field’s source column expression (with gold tables mapped through a fixed
correspondence table). When a modeled table unions multiple files (for example, four regional order
CSVs), its columns and joins are expanded per raw file so that union-level and file-level modeling yield
identical anchor sets. Built on this shared physical basis, we evaluate structural and semantic fidelity
8

<!-- page 9 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
with eleven orthogonal metrics across the three layers (Table 5), while tracking primary key exact match,
unweighted join F1, and raw column coverage separately as diagnostics rather than double-counting:
• Semantic layer (S, 5 metrics): We first evaluate parse correctness by loading non-columnar files
under both gold and built declarations with the same executable reader and comparing row counts
and column value multisets directly rather than header names. We then score minimal unique
grain (accepting any key matching gold or verified as minimally unique directly in the raw files),
semantic join F1 over table-to-table join edges stripped of table names and represented as physical
anchor pairs (with composite keys kept intact and weighted by cardinality and join-type accuracy),
attribute semantics (units, value labels, and sentinels anchored to each physical column), and
derived metrics F1 (operator sets over physical column anchors).
• Mapping layer (M, 3 metrics): Each entity concept is represented by the set of physical anchors
mapped to it. Gold and built concepts are paired one-to-one using the Hungarian algorithm on
anchor-set Jaccard similarity (≥0.5), forbidding name-only fallback; this gives concept match F1.
Using these aligned concept pairs, we score column binding F1 over (anchor, aligned_entity)
pairs and conditional mapping F1 over polysemous mappings matched by physical anchor overlap
and discriminator columns.
• Ontology layer (O, 3 metrics): First, concept relations F1 uses the aligned concept pairs from M
to translate each predicted entity-to-entity relationship onto the gold entity space and computes
edge F1. Second, hierarchy F1 evaluates extends inheritance edges via their transitive closure,
aligning anchor-less abstract parents (such as Event) by matching their sets of aligned descendant
entities. Third, executable constraints F1 checks recall against gold ValueType.requires rules
while executing every built SQL constraint in DuckDB against the raw data for precision (passing
if syntactically valid and satisfied on ≥99% of non-null rows, with tautological or malformed rules
kept in the precision denominator to prevent gaming).
Layered subjective quality. Structural metrics alone cannot evaluate the natural-language descriptions
and ai_context usage hints that downstream agents rely on. To keep evaluation tractable and avoid
rewarding sparse outputs that skip hard items, we score a fixed 6,360-item set of semantically consequen-
tial elements across all 109 gold units (3,119 overviews, tables, and high-semantics fields in S; 1,938
field and conditional mapping paths in M; and 1,303 EntityType concepts in O). Missing or empty
items score zero without invoking a judge, while the conditional average over emitted items (Covered) is
reported alongside to separate coverage from prose quality. Each item combines its description and
ai_context instructions and is rated on a 0 to 3 scale. S and O items are judged on three criteria: factual
accuracy (consistency with the data and domain), groundedness (avoiding unsupported assertions such as
guessed currencies, units, or rules), and completeness (capturing key analytical caveats such as sentinel
markers or scope limits). M items are judged on two criteria: role fidelity (explaining how a column maps
to its entity role) and clarity on ambiguous columns (documenting polysemous or conditional behavior).
Every run is scored independently by DeepSeek-V4.1-Flash and GLM-5.3-Flash using the gold text as a
reference; we report their mean in the main results and provide per-judge scores, agreement, and bias
checks in Appendix C.
4.2 T2: Leakage-Controlled Downstream Evaluation
Given raw files F, an optional ontology O, and analytical questions Q, T2 measures whether O helps a
solver agent answer Q accurately and efficiently over F.
Workspace isolation and ontology sanitization. Each run places the solver in a fresh sandboxed
workspace containing a read-only, masked copy of F and, when provided, a sanitized ontology/
directory. Before any ontology is exposed to the solver, all internal annotation metadata (provenance,
review status, confidence scores, and review notes) is stripped so that notes citing benchmark questions
9

<!-- page 10 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 5: Eleven-metric T1 objective suite across the Semantic (S), Mapping (M), and Ontology (O) layers.
Layer
Metric
Scoring rule and verification
S (5)
Parse correctness
Load non-columnar files (CSV, xlsx, text, fixed-width) with the same reader under
gold and built declarations; pass if row counts match and ≥90% of gold column value
multisets are recovered.
Minimal unique grain
Pass if the declared grain matches gold or forms a minimal unique key in the raw data
(dropping any single column breaks uniqueness; binary formats excluded).
Semantic join F1
F1 over undirected column-level join edges (composite keys matched whole; distinct-
column self-joins kept), weighted by cardinality accuracy (1.0 exact, 0.75 too-loose, 0.0
too-tight/missing) and 0.5× when a non-equi join type (as-of, range, spatial, fuzzy) is
misclassified.
Attribute semantics
Macro average per unit over normalized units (fixed, scaled, or column-referenced), value
labels (non-trivial labels, ≥50% key precision), and sentinel values (na_values with
superset guard), excluding speculative gold items.
Derived metrics F1
F1 over declared semantic metrics represented by their aggregation operator set and
referenced physical column anchors.
M (3)
Column binding F1
F1 over all physical (anchor, aligned_entity) pairs using the one-to-one concept
alignment below, penalizing both missing mappings and wrong-entity bindings.
Concept match F1
Represent each entity concept by its mapped physical column set and match gold to built
concepts one-to-one via the Hungarian algorithm (zeroing edges with Jaccard < 0.5).
Conditional mapping F1
F1 over non-trivial conditional/polysemous column mappings (excluding when = true),
matched one-to-one by physical anchor Jaccard (≥0.5) with overlapping discriminator
columns.
O (3)
Concept relations F1
F1 over entity-to-entity relationships mapped through aligned concepts (forbidding name
fallback on column-anchored concepts; self-loops kept).
Hierarchy F1
Transitive-closure inheritance F1 over extends edges, aligning anchor-less abstract
parents (such as Event) via descendant-set matching.
Executable constraints F1
F1 over ValueType.requires clauses verified in DuckDB (≥99% non-null row hold
rate; tautologies such as IS NOT NULL filtered from recall but kept in the precision
denominator).
cannot leak. The solver writes structured answer files (and CSV outputs for table questions), while all
trajectories, tool calls, and token counts are logged and audited post hoc for workspace isolation.
Answer grading. Submitted answers are graded automatically against audited ground truth using each
source benchmark’s official metric: BI-Bench and FDABench use binary exact table execution accuracy
(EX, comparing multiset rows against all gold-verified reference variants under canonical date, time, and
rounding normalization), whereas KramaBench uses its official continuous [0,1] task score (covering exact
or approximate numeric tolerances, list F1, multi-variant reference sets, and token F1 for approximate
strings).
4.3 T3: Feedback-Driven Repair
Given an initial ontology O, the raw files F, and a partition of the question set into Qtrain ⊔Qtest, T3
evaluates whether an agent can diagnose and fix genuine defects in O from downstream failure feedback
without overfitting to the training split.
Feedback interface and information boundary. For each training question in Qtrain that a fixed solver
misses in T2, the repairer receives the question text, the solver’s answer and reasoning notes, the
verified reference answer, and the evaluator’s mismatch detail, while all held-out questions Qtest and
gold ontologies remain strictly hidden. Given read-only access to the raw files F and the initial ontology
O, the repairer diagnoses systematic defects, updates O into O′ (including generalizing fixes across
units), and validates every modified unit against the official Ossie and EOB checkers. Before downstream
re-evaluation, all edited files are audited to strip any leaked question-specific hints or reference values
without altering structural definitions.
10

<!-- page 11 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 6: T1 per-source intrinsic scores. Obj.: eleven-metric objective score; Subj.: two-judge mean subjective
score. (Bold: best; underlined: second best.)
BI-Bench
FDABench
RelBench
KramaBench
Harness
LLM
Obj.
Subj.
Obj.
Subj.
Obj.
Subj.
Obj.
Subj.
Claude Code
Claude Opus 5.5
0.695
0.693
0.712
0.740
0.696
0.717
0.250
0.426
DeepSeek-V4.1-Flash
0.619
0.632
0.580
0.704
0.707
0.664
0.233
0.368
GLM-5.3-Flash
0.577
0.613
0.558
0.666
0.681
0.692
0.180
0.363
Codex
GPT-6.1-sol
0.637
0.706
0.662
0.730
0.715
0.722
0.270
0.395
DeepSeek-V4.1-Flash
0.589
0.603
0.648
0.679
0.629
0.678
0.167
0.296
GLM-5.3-Flash
0.459
0.461
0.309
0.304
0.440
0.403
0.134
0.268
Auto Ontology
GPT-6.1-sol
0.279
0.454
0.316
0.563
0.390
0.525
0.048
0.193
DeepSeek-V4.1-Flash
0.277
0.430
0.299
0.492
0.383
0.484
0.048
0.178
GLM-5.3-Flash
0.279
0.437
0.306
0.532
0.389
0.493
0.048
0.189
OGDA
GPT-6.1-sol
0.357
0.511
0.348
0.602
0.397
0.583
0.110
0.306
DeepSeek-V4.1-Flash
0.369
0.524
0.368
0.612
0.375
0.535
0.127
0.311
GLM-5.3-Flash
0.376
0.542
0.385
0.635
0.436
0.624
0.098
0.293
Evaluation protocols. We evaluate the refined ontology O′ along two complementary axes: (i) intrinsic
quality change, measuring whether T1 objective and subjective scores improve relative to O both
overall and on modified units, separated by in-scope (seen) versus out-of-scope (unseen) units; and
(ii) downstream generalization, measuring paired accuracy changes on unseen same-unit and cross-unit
questions in Qtest (with leakage-free Qtrain recovery as a local repair diagnostic), while using unchanged
units to calibrate stochastic rerun noise.
5 T1 Results: Ontology Construction
Experimental setup. We evaluate four ontology builders across two paradigms: two dedicated systems
and two general-purpose coding agents. Among dedicated builders, Auto Ontology [16] imports raw
files into DuckDB and compiles an Ossie ontology via an embedding- and reranker-assisted metadata
pipeline, while OGDA [23] iteratively proposes entities and links and validates structural hypotheses
against the data. Among coding agents, Codex and Claude Code operate inside a network-denied sandbox
under a shared prompt. All four harnesses are evaluated with two shared models (GLM-5.3-Flash and
DeepSeek-V4.1-Flash) plus frontier proprietary backbones (GPT-6.1-sol on both dedicated builders, and
each coding agent’s native frontier model: GPT-6.1-sol for Codex and Claude Opus 5.5 for Claude Code),
yielding 12 configurations across all 109 units (runtime details in Appendix F).
Coding agents outperform dedicated builders in quality. Across all four sources and all three layers
(Tables 6 and 7; full per-metric and per-judge breakdowns in Appendices A to C), general-purpose coding
agents consistently outrank dedicated ontology builders under both objective and subjective scoring, with
Claude Code (Claude Opus 5.5) and Codex (GPT-6.1-sol) leading in identical order and complementing
each other across S-layer metrics and O-layer structure. Inspecting coding-agent trajectories reveals
why: rather than inferring schemas from static metadata alone, they execute a three-stage closed loop
that profiles raw files with Python (verifying parse rules, minimal grains, join overlaps, sentinels, and
formulas), synthesizes the three-layer YAML programmatically, and runs iterative self-validation before
finishing. Dedicated builders instead operate as open-loop pipelines that omit entire constructs such as
derived metrics, conditional mappings, value constraints, and hierarchies. Consequently, while OGDA
writes strong descriptions for the elements it covers, omitting entities and analytical caveats lowers its
full-set subjective score; Auto Ontology covers raw columns broadly but struggles with concept binding
and S-layer semantics. Figure 3 shows a clear quality-versus-cost tradeoff under standard API pricing:
11

<!-- page 12 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 7: T1 layer breakdown across all four datasets. (Bold: best; underlined: second best.)
Objective (11 metrics)
Subjective (2-judge mean)
Harness
LLM
S
M
O
Avg.
S
M
O
Avg.
Claude Code
Claude Opus 5.5
0.640
0.598
0.527
0.588
0.696
0.724
0.513
0.644
DeepSeek-V4.1-Flash
0.567
0.562
0.474
0.535
0.639
0.658
0.479
0.592
GLM-5.3-Flash
0.509
0.534
0.454
0.499
0.649
0.671
0.432
0.584
Codex
GPT-6.1-sol
0.561
0.597
0.555
0.571
0.663
0.735
0.516
0.638
DeepSeek-V4.1-Flash
0.504
0.586
0.434
0.508
0.631
0.675
0.385
0.564
GLM-5.3-Flash
0.338
0.393
0.275
0.335
0.384
0.479
0.214
0.359
Auto Ontology
GPT-6.1-sol
0.233
0.455
0.086
0.258
0.516
0.507
0.278
0.434
DeepSeek-V4.1-Flash
0.220
0.455
0.079
0.252
0.455
0.475
0.258
0.396
GLM-5.3-Flash
0.226
0.456
0.084
0.255
0.464
0.493
0.280
0.413
OGDA
GPT-6.1-sol
0.342
0.477
0.091
0.303
0.654
0.570
0.277
0.501
DeepSeek-V4.1-Flash
0.343
0.489
0.097
0.310
0.635
0.565
0.286
0.495
GLM-5.3-Flash
0.354
0.503
0.114
0.324
0.647
0.609
0.316
0.524
$0.03
$0.05
$0.10
$0.25
$0.50
$1.00
$2.00
$5.00
Mean API Cost per Unit (USD, log scale)
0.2
0.3
0.4
0.5
0.6
T1 Objective Score (11-metric)
CC + Claude
Codex + GPT
CC + DeepSeek
Codex + DeepSeek
CC + GLM
Codex + GLM
OGDA + GLM
OGDA + DeepSeek
OGDA + GPT
AO + GLM
AO + DeepSeek
AO + GPT
Claude Code
Codex
OGDA
Auto Ontology
Figure 3: T1 objective score versus mean API cost per unit (USD, log scale), computed from total input and output
tokens at standard list prices.
open-weight coding agents achieve strong quality at moderate spend (around $0.50 per unit), frontier
models push quality further at higher cost, Auto Ontology occupies the lowest-cost corner, and OGDA
outperforms Auto Ontology across both quality metrics at mid-range spend.
Heterogeneous data lakes remain the main bottleneck. As shown in Table 7, even the strongest
coding agents leave over 40% of the objective score unrealized, losing points primarily on conditional
mappings, derived metrics, parse correctness, attribute semantics, and O-layer structure. Across data
sources (Table 6), heterogeneous data lakes in KramaBench are by far the hardest regime for every builder:
non-trivial layouts such as fixed-width files, multi-row headers, footnotes, HTML tables, and scientific
formats impede accurate parsing before schema or join inference can succeed, and large multi-file lakes
also trigger timeouts for database-import pipelines such as Auto Ontology.
Auditing family bias toward Claude. Because the gold ontology was revised from a Claude draft, we
check whether T1 rankings are biased toward Claude (Appendix D). First, on data-verifiable metrics, the
two leading builders show complementary strengths rather than a uniform Claude advantage: Claude
Code leads on derived-metric coverage and attribute semantics, whereas Codex leads on O-layer structure
and column binding. Second, on the subset of units whose structure human reviewers edited, the gap
12

<!-- page 13 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 8: Main T2 results across 311 questions under source-official metrics. Significance: (sig.) p < 0.05, (ns)
p ≥0.05; exact p values in Appendix G.
Solver
Ontology
BI-Bench
FDABench
KramaBench
Overall
vs. none
gold −self
Codex + GLM-5.3-Flash
none
79.8
69.5
75.3
74.5
-
-
self
77.7
77.1
77.6
77.4
+3.0 (ns)
-
gold
85.1
88.1
89.4
87.6 +13.2 (sig.)
+10.2 (sig.)
Codex + DeepSeek-V4.1-Flash
none
76.6
78.8
84.7
80.0
-
-
self
80.9
74.6
84.9
79.8
−0.3 (ns)
-
gold
86.2
90.7
94.9
90.7 +10.6 (sig.)
+10.9 (sig.)
Claude Code + DeepSeek-V4.1-Flash none
74.5
74.6
85.6
78.1
-
-
self
73.4
77.1
90.6
80.3
+2.2 (ns)
-
gold
87.2
83.9
94.7
88.4 +10.3 (sig.)
+8.1 (sig.)
Codex + GPT-6.1-sol
none
88.3
79.7
94.4
86.9
-
-
self
81.9
82.2
90.0
84.6
−2.4 (ns)
-
gold
92.6
94.9
98.0
95.2
+8.2 (sig.)
+10.6 (sig.)
Claude Code + Claude Opus 5.5
none
86.2
81.4
93.0
86.5
-
-
self
83.0
89.0
91.7
88.0
+1.5 (ns)
-
gold
95.7
95.8
98.2
96.5 +10.0 (sig.)
+8.5 (sig.)
Table 9: Cross-builder transfer: Codex solvers evaluated with ontologies built by all four harnesses using the same
LLM. (Bold: best overall; underlined: best built ontology.)
Solver LLM
none
Auto Ontology
OGDA
Codex
Claude Code
gold
Best built −gold
BI-Bench (94 questions)
GLM-5.3-Flash
79.8
75.5
76.6
77.7
72.3
85.1
−7.4
DeepSeek-V4.1-Flash
76.6
77.7
78.7
80.9
73.4
86.2
−5.3
GPT-6.1-sol
88.3
86.2
89.4
81.9
-
92.6
−3.2
FDABench (118 questions)
GLM-5.3-Flash
69.5
73.7
78.8
77.1
75.4
88.1
−9.3
DeepSeek-V4.1-Flash
78.8
78.8
78.0
74.6
83.1
90.7
−7.6
GPT-6.1-sol
79.7
85.6
83.1
82.2
-
94.9
−9.3
KramaBench (99 questions)
GLM-5.3-Flash
75.3
85.9
80.2
77.6
82.2
89.4
−3.5
DeepSeek-V4.1-Flash
84.7
87.3
85.0
84.9
84.7
94.9
−7.6
GPT-6.1-sol
94.4
89.6
90.1
90.0
-
98.0
−7.9
between the two frontier models is slightly smaller than on unedited units. Together, these checks indicate
that T1 rankings reflect genuine construction differences rather than draft-family bias.
6 T2 Results: Downstream Utility of Ontologies
Experimental setup. We evaluate five sandboxed coding-agent solvers over the 311 T2 questions:
Codex (GLM-5.3-Flash, DeepSeek-V4.1-Flash, GPT-6.1-sol) and Claude Code (DeepSeek-V4.1-Flash,
Claude Opus 5.5). Each solver is tested under none (raw files only), gold (human-verified ontology),
self (its own T1 ontology, falling back to none if missing), and cross-built ontologies under two transfer
settings (varying the builder harness under a fixed LLM, and varying the builder LLM under a fixed
harness), totaling 31 configurations. Source-official metrics and the 311-question mean are scaled 0 to
100, with significance assessed via a paired permutation test (p < 0.05; Appendix G).
Gold ontologies help every solver, while self-built ones do not. Table 8 shows a stark divide between
verified and self-built ontologies. Providing gold significantly improves every solver over raw files, win-
ning across all fifteen solver-source pairs including the strongest frontier models, with gains concentrated
13

<!-- page 14 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 10: Cross-model transfer: overall 311-question score when pairing each solver with ontologies built by
different LLMs under the same harness. (Bold: best; underlined: self.)
Ontology builder LLM (same harness)
Solver
none
GLM
DeepSeek
GPT / Claude
gold
Codex + DeepSeek-V4.1-Flash
80.0
84.1
79.8
81.6
90.7
Codex + GPT-6.1-sol
86.9
85.1
84.9
84.6
95.2
Claude Code + DeepSeek-V4.1-Flash
78.1
82.0
80.3
82.5
88.4
Claude Code + Claude Opus 5.5
86.5
86.9
87.0
88.0
96.5
0
10
20
30
40
50
60
Attempts where gold beats self (total = 185)
Codex + GLM
Codex + DeepSeek
CC + DeepSeek
Codex + GPT
CC + Claude
34
12
26% misled
24
18
43% misled
25
8
24% misled
19
18
49% misled
18
9
33% misled
(a) Why Built Ontologies Lose to Gold
Missing knowledge
Misled by ontology
= 0
(n=370)
(0, 0.5)
(n=547)
[0.5, 0.8)
(n=361)
>= 0.8
(n=834)
−5
−4
−3
−2
−1
0
1
2
Accuracy change vs. none (pp)
-4.05
-2.56
-1.66
+1.08
Imprecise joins
hurt (< 0.8)
(b) Join Precision (Strong Solvers)
Parse >= 0.8
(n=994)
S >= 0.7
(n=1,309)
O >= 0.8
(n=388)
−3
−2
−1
0
1
2
3
4
+1.01
+2.98
-2.58
(c) S-Layer vs. O-Layer (All Solvers)
Figure 4: T2 failure mechanisms and quality drivers: (a) decomposition of the 185 attempts where gold beats
self; (b) downstream accuracy change by semantic join precision (strong solvers); (c) S-layer grounding versus
O-layer elaboration (all solvers).
on hard analytical tasks where raw tables omit cleaning rules, metric formulas, or domain context. In
contrast, providing a solver’s own T1 ontology (self) never yields a statistically significant improvement
and consistently trails gold. Inspecting none-condition solver trajectories explains why: in virtually every
run (100% schema inspection and over 95% file and join-key probing), coding-agent solvers already
explore file layouts, column types, and cross-table keys interactively before answering. Because the
solver performs an implicit on-the-fly schema discovery step during problem solving, a self-built ontology
largely duplicates this exploration without contributing the verified domain semantics that gold provides.
Cross-builder and cross-model transfer still fall short. Swapping in ontologies from other builders or
stronger LLMs does not close the gap to gold (Tables 9 and 10). Under same-LLM cross-builder transfer
(Table 9), built ontologies yield weak or even negative gains on BI-Bench and modest, inconsistent gains
on FDABench; on the harder KramaBench data lakes, ontologies provide clearer benefits for weaker
models (GLM-5.3-Flash and DeepSeek-V4.1-Flash), though not for GPT-6.1-sol. Notably, intrinsic T1
quality does not translate monotonically into downstream accuracy: on KramaBench, ontologies from
the two dedicated builders (Auto Ontology and OGDA) outperform Codex’s own ontologies. Under
same-harness cross-model transfer (Table 10), pairing a solver with ontologies built by different LLMs
likewise produces minor differences and never matches gold (the small edge of GLM-built ontologies on
DeepSeek solvers reflects fallback to none on missing outputs and fewer false-positive joins). Across
all five solvers, the best automatically built ontology recovers only 3% to 43% (median 31%) of the
gain achieved by gold. Together, both transfer experiments show that current automatically constructed
ontologies remain insufficient to reliably boost strong coding-agent harnesses, whose built-in exploratory
loop already recovers most of the surface structure these ontologies contain.
Error decomposition and join precision thresholds. To understand why built ontologies underperform,
Figure 4(a) decomposes every attempt where gold beats self. Roughly two-thirds of the gap comes
from missing knowledge, where the solver fails under both raw files and self and only gold supplies
the required semantics, while over one-third (and nearly half on Codex with GPT-6.1-sol) is pure
negative transfer, where the solver answers correctly from raw files alone but is misled by an erroneous
14

<!-- page 15 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 11: T2 computational overhead per question across all five solvers, with relative change vs. none in
parentheses.
Wall-clock time (s / q)
Output tokens (k / q)
Solver
none
self
gold
none
self
gold
Codex + GLM-5.3-Flash
56.2
58.0 (+3.2%)
59.2 (+5.2%)
2.29
2.39 (+4.2%)
2.31 (+1.0%)
Codex + DeepSeek-V4.1-Flash
30.6
38.7 (+26.6%)
31.0 (+1.5%)
4.31
4.62 (+7.1%)
4.44 (+2.9%)
Claude Code + DeepSeek-V4.1-Flash
47.8
51.1 (+6.9%)
39.6 (−17.1%)
5.74
5.82 (+1.4%)
4.53 (−21.1%)
Codex + GPT-6.1-sol
35.4
41.8 (+18.2%)
37.0 (+4.5%)
1.46
1.53 (+4.7%)
1.45 (−0.7%)
Claude Code + Claude Opus 5.5
25.9
28.6 (+10.7%)
28.7 (+11.2%)
1.23
1.51 (+23.4%)
1.43 (+16.4%)
ontology. Binning downstream attempts by intrinsic T1 quality reveals a clear threshold: on strong
solvers, ontologies scoring below 0.50 overall hurt accuracy, whereas those at or above 0.50 turn modestly
positive. Join precision is especially decisive (Figure 4(b)): imprecise join graphs degrade performance
across every regime below 0.80 because even partially correct join paths appear credible enough for
solvers to follow, and downstream gains materialize only once semantic join precision reaches at least
0.80.
Layer-level drivers across S, M, and O. Separating downstream performance by ontology layer reveals
that physical grounding outweighs conceptual abstraction (Figure 4(c)). High S-layer quality, especially
accurate parse rules, verified grains, and reliable cross-table joins, consistently drives positive downstream
gains, supported by faithful M-layer column-to-concept bindings that anchor business terms to the exact
source columns without distorting raw spellings. Conversely, high O-layer scores without equally strong
S- and M-layer grounding correlate with negative transfer: elaborate concept hierarchies and verbose
descriptions cannot compensate for wrong joins or misparsed tables, and often steer solvers toward
plausible but incorrect table paths. Even when built ontologies cross quality thresholds, they remain
structurally thinner than gold in operational details such as metric formulas, source spelling caveats,
and cross-table filtering rules. In short, downstream accuracy is driven primarily by accurate physical
grounding in the S and M layers; without it, richer O-layer conceptual elaboration does not help and can
actively mislead solvers.
Computational overhead. Beyond accuracy, noisy ontologies also impose a compute penalty (Table 11).
Across solvers, gold keeps average latency and output token consumption close to none (and reduces
both substantially on Claude Code with DeepSeek-V4.1-Flash), whereas self consistently increases
wall-clock time as solvers spend extra steps reconciling conflicting ontology claims against the raw data.
Qualitative case studies. Concrete examples from the flips in Figure 4(a) illustrate both failure and
success modes. Under negative transfer, built ontologies introduce: (i) scope hallucination (KramaBench
legal), where an ontology’s overly broad state definition causes Codex with GPT-6.1-sol to include Puerto
Rico instead of restricting to the 50 US states as it does under none; (ii) over-normalization (a BI-Bench
transit unit), where a built mapping renames a misspelled source column (Sesason) and induces solvers
to “correct” the expected ticket-type value, breaking exact matching across all five solvers; and (iii) wrong
table routing (KramaBench biomedical), where poorly parsed built ontologies steer both frontier solvers
into an unrelated phosphosite table instead of the required gene table. Under unlocks, gold supplies
operational semantics absent from raw files: (i) cleaning rules (KramaBench archeology) specifying how
to normalize bibliography strings so all five solvers converge on the exact entity count; (ii) implicit metric
definitions (FDABench superstore) providing the exact customer-cost formula instead of naive revenue or
margin guesses; and (iii) dimension routing (a BI-Bench sales unit) directing solvers to take sales zones
from the territory lookup table rather than an incomplete column on the fact table.
15

<!-- page 16 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
Table 12: Intrinsic ontology quality before and after T3 repair across the 94 T2 units (eleven-metric objective score
and two-judge layered subjective score; missing units score 0). Modified restricts objective scoring to the Nmod
edited units.
Objective (All 94)
Objective (Modified)
Subjective (2-Judge)
Repairer
Base
Nmod
Before
After
Before
After
Before
After
Claude Code + Claude
self
26
0.669
0.682 (+0.013)
0.548
0.596 (+0.048)
0.683
0.694 (+0.011)
Claude Code + DeepSeek
self
41
0.591
0.597 (+0.006)
0.508
0.522 (+0.015)
0.625
0.627 (+0.002)
Claude Code + GLM
self
73
0.550
0.556 (+0.006)
0.555
0.563 (+0.008)
0.604
0.608 (+0.004)
Codex + GPT
self
46
0.615
0.615 (0.000)
0.599
0.599 (0.000)
0.685
0.691 (+0.005)
Codex + DeepSeek
self
32
0.570
0.577 (+0.007)
0.516
0.536 (+0.020)
0.594
0.596 (+0.002)
Codex + GLM
self
37
0.423
0.434 (+0.011)
0.420
0.448 (+0.028)
0.433
0.451 (+0.017)
Claude Code + Claude
CC + GLM
62
0.550
0.566 (+0.016)
0.492
0.516 (+0.024)
0.604
0.616 (+0.012)
Codex + GPT
CC + GLM
68
0.550
0.562 (+0.012)
0.516
0.533 (+0.017)
0.604
0.608 (+0.004)
Codex + DeepSeek
CC + GLM
43
0.550
0.555 (+0.005)
0.491
0.503 (+0.012)
0.604
0.606 (+0.002)
7 T3 Results: Feedback-Driven Ontology Repair
Experimental setup. We evaluate nine repair configurations over the 94 T2 units: six self-repair config-
urations (each coding-agent builder repairing its own T1 ontology) and three fixed-input configurations
(Claude Code with Claude Opus 5.5 and Codex with GPT-6.1-sol or DeepSeek-V4.1-Flash repairing the
same Claude Code + GLM-5.3-Flash ontology). Each configuration runs independent per-dataset repair
sessions with no wall-clock timeout, given read-only lake access, schema validators, and training-split
failure diagnostics (question, solver answer and reasoning notes, verified reference answer, and mismatch
detail; Appendix E.1). All runs pass schema validation, and a pre-evaluation diff audit removed four
isolated text hints while confirming zero systemic answer copying. Each repaired ontology is re-evaluated
on the 311 T2 questions (Train, Held-out Same-unit, and Held-out Cross-unit) using its feedback solver,
with significance tested by a two-sided exact McNemar test (p < 0.05 marked with ∗).
Repair improves intrinsic quality mostly on in-scope units. As shown in Table 12 and Figure 5(a),
given unlimited time, per-dataset lake access, and solver reasoning notes, agents make genuine structural
edits rather than text-only patches: almost all edited units include non-description structural updates
(plus four newly constructed units missing from T1). Across all nine configurations, eight improve their
eleven-metric objective score and all nine improve on both subjective judges independently (config-level
ρ = 0.983; per-judge and per-source breakdown in Appendix H), led by file parse correctness, semantic
joins, attribute semantics, and conditional mappings. However, separating the 50 in-scope units (seen
in training feedback) from the 44 unseen out-of-scope units reveals a sharp localization effect: seven of
nine configurations cluster near zero out-of-scope gain (median +0.001 unseen vs. +0.011 seen), with
only Claude Code + Claude Opus 5.5 generalizing structural edits across unseen units. Overall, even the
strongest repairers close only a small fraction of the remaining gap to gold.
Downstream gains close the gap on Train, but stall on Held-out. Downstream re-evaluation (Table 13
and Figure 5b) mirrors this locality. On the training split, leakage-free repair reliably recovers 40% to
73% of previously failed questions: every configuration improves (five of nine significantly), lifting the
nine-configuration mean from 82.2% to 88.7% (+6.5 pp) and nearly closing the gap to gold (90.5%).
In sharp contrast, held-out generalization stalls across both held-out splits, exposing three bottlenecks:
(i) Same-unit asymmetry. On unseen questions sharing tables with training failures, self-repair yields
modest positive shifts on edited units (led by Codex + DeepSeek, Claude Code + DeepSeek, and Codex +
GPT), whereas fixed-input repair of the weaker Claude Code + GLM base fails to transfer despite larger
intrinsic gains; averaged across all nine configurations, same-unit accuracy stays flat (82.8% to 82.9%,
still 5.8 pp below gold). (ii) Zero cross-unit transfer. Although repairers proactively edit nearly half of
unseen cross-unit databases, cross-unit accuracy drifts slightly negative (80.9% to 80.5%, 10.3 pp below
gold), because domain-specific failures on seen databases rarely predict distinct schema traps in unseen
16

<!-- page 17 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
0.000
0.005
0.010
0.015
0.020
In-scope Δ Objective (Seen, 50 units)
0.000
0.005
0.010
0.015
0.020
Out-of-scope Δ Objective (Unseen, 44 units)
y = x
(a) Intrinsic Quality Gain: Seen vs. Unseen
CC + Claude
CC + DS
CC + GLM
Codex + GPT
Codex + DS
Codex + GLM
CC + Claude →GLM
Codex + GPT →GLM
Codex + DS →GLM
Self-repair
Fixed-input ( →GLM)
Train
(118 q)
Held-out:
Same-unit (86 q)
Held-out:
Cross-unit (107 q)
75
80
85
90
95
Mean Downstream Accuracy (%)
82.2
88.7
90.5
82.8
82.9
88.8
80.9
80.5
90.8
+6.5 pp
(near Gold)
+0.1 pp
(-5.8 vs. Gold)
-0.4 pp
(-10.3 vs. Gold)
(b) Downstream Accuracy vs. Gold (9-Config Mean)
Before repair
After repair
Gold ontology
Figure 5: T3 summary across all nine repair configurations: (a) per-configuration intrinsic objective score gain on
in-scope (seen) versus out-of-scope (unseen) units; (b) nine-configuration mean downstream accuracy before repair,
after repair, and under gold across Train, Same-unit, and Cross-unit splits.
Table 13: Downstream T3 accuracy (%) before and after leakage-free repair on Train (118 questions) and Held-out
(86 same-unit, 107 cross-unit, 193 overall). ∗denotes McNemar p < 0.05.
Train
Held-out
Same-unit
Cross-unit
Overall
Repairer
Base
Before
After
Before
After
Before
After
Before
After
CC + Claude
self
87.3 88.1 (+0.8)
90.7
86.0 (-4.7)
86.9
86.0 (-0.9)
88.6
86.0 (-2.6)
CC + DeepSeek
self
81.4 89.8 (+8.5)∗
81.4
84.9 (+3.5)
77.6
77.6 (0.0)
79.3
80.8 (+1.6)
CC + GLM
self
82.2 89.0 (+6.8)
82.6
82.6 (0.0)
81.3
78.5 (-2.8)
81.9
80.3 (-1.6)
Codex + GPT
self
83.9 93.2 (+9.3)∗
84.9
87.2 (+2.3)
84.1
86.0 (+1.9)
84.5
86.5 (+2.1)
Codex + DeepSeek self
81.4 90.7 (+9.3)∗
80.2
84.9 (+4.7)
77.6
79.4 (+1.9)
78.8
81.9 (+3.1)
Codex + GLM
self
77.1 79.7 (+2.5)
77.9
77.9 (0.0)
76.6
74.8 (-1.9)
77.2
76.2 (-1.0)
CC + Claude
CC + GLM
82.2 86.4 (+4.2)
82.6
80.2 (-2.3)
81.3
80.4 (-0.9)
81.9
80.3 (-1.6)
Codex + GPT
CC + GLM
82.2 90.7 (+8.5)∗
82.6
81.4 (-1.2)
81.3
80.4 (-0.9)
81.9
80.8 (-1.0)
Codex + DeepSeek CC + GLM
82.2
90.7 (+8.5)∗
82.6
81.4 (-1.2)
81.3
81.3 (0.0)
81.9
81.3 (-0.5)
databases. (iii) Rerun-noise ceiling. Across unchanged held-out units, stochastic solver reruns produce an
empirical ±4.4 pp 95% noise band on the combined held-out split; all nine overall held-out shifts fall
strictly inside this band (zero of nine significant), and every repaired ontology still trails gold by 6.7 to
11.4 points.
What structural repairs generalize, and what do not. As reflected in Figure 5(a), separating the eleven
objective metrics across seen and unseen units clarifies why structural repair transfers unevenly across
regimes: (i) Cross-unit transferable (shared format and convention rules). The only structural gains that
carry over meaningfully to unseen databases are recurring physical and format conventions, led by file
parse rules (improving on both seen and unseen units) and, for the strongest repairer (Claude Code +
Claude Opus 5.5), attribute semantics such as units and sentinel conventions. Because these patterns
repeat across databases within the same data source, a failure on one unit can trigger valid proactive
audits on others. (ii) Same-unit only (database-specific relational structure). Fixes to semantic joins,
entity relations, executable constraints, and derived metrics improve almost exclusively on seen units
(dropping to near zero on unseen units). Because join paths, row grains, and business formulas are
specific to a database’s own tables, repairing them can help unseen queries over those same tables, but
cannot predict the distinct schema traps of an unseen database. (iii) Rarely repaired or non-transferable
(global conceptual organization). High-level conceptual structure, including column-to-concept bindings,
concept boundaries, and inheritance hierarchies, barely changes on either seen or unseen units: isolated
17

<!-- page 18 -->
OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data
query failures rarely prompt agents to reorganize an existing concept model. Together, these patterns
explain why instance-level failure feedback yields localized fixes rather than generalizable ontology
improvement.
8 Conclusion
We introduced ONTOLOGYBENCH, a benchmark of 109 heterogeneous enterprise data units paired
with data-verified three-layer gold ontologies and audited downstream analytical tasks covering the full
construct (T1), utilize (T2), and refine (T3) lifecycle. Our empirical study reveals a sharp divide between
verified and automatically built ontologies: human-verified gold ontologies consistently deliver substantial
downstream gains across every tested solver at negligible compute overhead, whereas automatically
constructed ontologies still fall short of this value, can actively mislead solvers when physical grounding
is imprecise, and receive only localized improvements from feedback-driven repair that rarely generalize
to unseen questions or databases.
Looking ahead, closing this gap requires shifting attention from fluent conceptual elaboration in the
O layer toward verifiable physical grounding in the S and M layers, including accurate raw-file parsing,
minimal grains, high-precision joins, and executable business semantics. Future ontology builders
and downstream solvers should also pair structural declarations with calibrated verification confidence
so agents treat unverified claims as hypotheses to check rather than authoritative facts, and develop
structural repair mechanisms whose gains transfer reliably across unseen queries and domains. We
hope ONTOLOGYBENCH provides a rigorous foundation for advancing automated enterprise ontology
engineering.
