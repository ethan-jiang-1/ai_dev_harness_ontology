<!-- page 1 -->

The Case for Text-to-SQL Friendly Logical Database Design
Shi Heng Zhang
andy_zhang@sfu.ca
Simon Fraser University
Canada
Zhengjie Miao
zhengjie@sfu.ca
Simon Fraser University
Canada
Jiannan Wang
jnwang@tsinghua.edu.cn
Tsinghua University
China
ABSTRACT
Logical database design has traditionally optimized database schemas,
including tables, columns, keys, constraints, and views, for correct-
ness, integrity, and human-written application queries. LLM-based
Text-to-SQL changes the consumer: the schema is now often read as
text by a language model, so design choices that preserve database
semantics can still change SQL-generation accuracy. We argue that
this creates a new design objective alongside the classical ones —
LLM-friendly logical database design, the property that a schema is
easy for a language model to map from natural language to correct
SQL — and treat it as the optimization target of this paper. We instan-
tiate this objective with three semantics-preserving schema trans-
formations that re-purpose classical schema-design ideas: schema
abstraction (+A: logical views that materialize recurring join paths),
schema partitioning (+P: workload-aware logical partitions that
prune irrelevant context), and schema renaming (+R: descriptive
identifiers that improve downstream column linking and predicate
construction). The three operators compose, and each preserves
the underlying database semantics. When historical question–SQL
pairs are available, they guide both partitioning and abstraction; in
zero-shot settings, renaming applies directly, and abstraction falls
back to an ad-hoc per-question variant. We evaluate the resulting
schemas on BIRD-Union and Spider-Union across multiple Text-to-
SQL pipelines and language model backbones, with gains of up to
4.2% in execution accuracy. The best transformation varies mod-
estly across pipelines and models, with the full +A+P+R consistently
improving; multiple operator combinations are competitive on each
pipeline. These results show that LLM-friendly logical design is
a practical and underexplored database-side optimization target,
complementary to existing Text-to-SQL pipelines.
1
INTRODUCTION
Logical database design depicts how real-world entities and rela-
tionships are organized into a relational database [12]. Traditionally,
this process focuses heavily on system efficiency and optimization,
prioritizing normal forms, data integrity, and eliminating redun-
dancy over schema semantic clarity. While system efficiency is vital,
the resulting schema is still the primary interface for consumption
by developers. A well-designed schema should provide clear and
domain-aligned abstractions, making it easier to reason about the
underlying data and produce the correct SQL queries [10, 20].
In recent years, Text-to-SQL has emerged as a powerful tool
to aid the query-writing process, allowing users to interact with
databases using natural language questions. Driven by the rapid
advancement of large language models (LLMs), this shift has funda-
mentally changed the consumption of the database schema: instead
of being consumed exclusively by developers, the schema is now
read and interpreted as textual context by the LLM. Modern Text-to-
SQL systems [3, 9, 24, 26, 27] have substantially improved execution
accuracy on challenging benchmarks like BIRD [19]. Despite this
progress, most existing work treats the database schema as a fixed
input, focusing exclusively on adapting the model, prompt, or de-
coding process to that schema. Recent empirical studies on schema
robustness (e.g., EvoSchema [29]) demonstrate that LLMs remain
highly fragile to underlying logical design choices and schema evo-
lution, highlighting the urgent need for schema-level optimization.
In this paper, we argue that this shift introduces a new opti-
mization objective for logical database design: Text-to-SQL-friendly
logical design—the property that a schema is easy for a language
model to map from natural language to correct SQL. This objective
operates independently of classical design goals, such that schemas
that model the same underlying data would differ drastically in their
Text-to-SQL-friendliness. For example, highly normalized schemas
often require multi-table joins and bridge tables even for relatively
simple questions [10]; weak or ambiguous identifiers can hinder
lexical alignment between the question and the schema; and large
enterprise schemas introduce substantial irrelevant context that
confuses schema linking and retrieval. Ultimately, the same data-
base schema varies in Text-to-SQL-friendliness depending on how
its logical structure is presented to the model.
This observation motivates a complementary, database-centric
perspective on Text-to-SQL. Rather than only asking how to im-
prove the model for a given schema, we ask whether the schema
itself can be transformed to better support the model. Specifically,
given a database schema and a historical Text-to-SQL workload (op-
tional), our goal is to construct a transformed schema that increases
downstream Text-to-SQL accuracy.
To achieve this, we analyze the underlying process by which a
language model reads and uses a database schema. To successfully
generate a query, the model needs to understand three core dimen-
sions of the schema: its relational structure (how tables connect), its
relevance (which tables matter), and its semantics (what the tables
and columns mean). To help the model navigate these three dimen-
sions, we propose three corresponding transformations: Schema
Abstraction (+A) simplifies the relational structure by exposing
recurring joined paths as logical views, Schema Partitioning (+P)
organizes the schema into localized partitions to keep only the
relevant schema and historical workload, and Schema Renaming
(+R) reduces ambiguity by substituting table and column names
with more descriptive identifiers. By applying these three operators,
we adapt classic database optimization techniques to help language
models achieve higher query execution accuracy.
Example 1 (Running example). Consider a molecular database,
adapted from the BIRD benchmark [19], with relations such as molecule,
atom, bond, and connected, as shown in Figure 1. Although this
schema is reasonable from a normalized relational-design perspective,
it can be difficult for a Text-to-SQL model to use directly.
arXiv:2606.03145v1  [cs.DB]  2 Jun 2026

<!-- page 2 -->

molecule
molecule_id
label
atom
atom_id
molecule_id
element
connected
atom_id
atom_id2
bond_id
bond
bond_id
molecule_id
bond_type
Base Schema (𝒮)
𝑸𝟏: How many elements are there 
for single bond molecules?
× Fails: Incomplete join path(omits 
molecule)
𝑸𝟑: How many chemical compounds 
are identified as carcinogenic?
× Fails: Unresolved lexical ambiguity 
(molecule.label → carcinogenicity)
𝑸𝟐: What atoms are connected in 
single type bonds?
× Fails: Over-joins tables(erroneous 
4-way join with atom twice)
Transformation Target: atom ⋈ bond ⋈ molecule
𝒮′ = 𝒮+
atom_join_bond_join_molecule
atom.*
bond.*
molecule.*
molecule
molecule_id
label
atom
atom_id
molecule_id
element
connected
atom_id
atom_id2
bond_id
bond
bond_id
molecule_id
bond_type
𝒮′ = 
Transformation Target: only relevant tables/columns
Chem_Molecules
molecule_id
carcinogenic_flag
Chem_Atoms
atom_id
molecule_id
element_symbol
𝒮′ = 
Chem_Links
atom_id
atom_id2
bond_id
Chem_Bonds
bond_id
molecule_id
bond_symbol
Transformation Target: molecule.label 
Pruned Partition
Retrieved Partition
Schema
Abstraction
Schema
Partitioning
Schema
Renaming
Figure 1: Running example illustrating how schema transformations mitigate complementary Text-to-SQL failure modes.
To illustrate Schema Abstraction (+A), consider question 𝑄1 in Fig-
ure 1: “How many elements are there for single bond molecules?” The
intended query requires the model to join atom, bond, and molecule.
A baseline model may fail to produce this full path, generating an
incomplete query over only atom and bond, e.g.,
atom Z bond
thereby omitting the required context by the question. By applying
+A, the framework instead exposes a semantic view,
atom_join_bond_join_molecule,
so that the model can express the query as a simple selection and
aggregation over a single higher-level relation.
To demonstrate Schema Partitioning (+P), consider question 𝑄2:
“What atoms are connected in single type bonds?” The correct query
only needs the relationship between bond and connected, projecting
the connected atom identifiers:
1
SELECT connected.atom_id, connected.atom_id2
2
FROM bond JOIN connected ON ...
In contrast, the baseline model may over-join schema elements and
introducing an incorrect four-way join with atom twice, while also
not correctly projecting the connected atom identifiers. By applying
+P, we restrict the context strictly to the relevant partition,
{bond, connected},
and retrieve demonstrations that reference this exact partition, guiding
the model toward the correct join and projection patterns.
Finally, to show the impact of Schema Renaming (+R), consider
question 𝑄3, which states “How many chemical compounds are iden-
tified as carcinogenic?”. This information is in an ambiguous column
molecule.label, making it difficult for the model to infer that this
column is needed in a carcinogenicity predicate. By applying +R, we
expose a clearer, semantically enriched identifier, e.g.,
molecule.label →Chem_Molecules.carcinogenic_flag,
consequently, establishing a direct lexical alignment between the
natural-language question and the schema identifier.
The above example illustrates our core intuition: many Text-
to-SQL failures are consequences of how the database schema is
exposed to the model. This motivates Text-to-SQL-friendly logical
database design: an additional design objective that asks how the
model-facing schema should be organized so that an LLM can more
reliably produce the correct SQL from the natural-language ques-
tions. This objective complements classical logical-design goals
such as enforcing normal forms, ensuring data integrity, and appli-
cation support, but optimizes for a new consumer of the schema:
the language model. Ultimately, it seeks to make schema seman-
tics clearer, reduce irrelevant context, and expose recurring access
patterns as higher-level abstractions.
To show that this objective is actionable, we instantiate it as Logi-
cal Database Design for Text-to-SQL: a database-side framework
that transforms the model-facing schema through three semantics-
preserving operators: schema abstraction(+A), schema partition-
ing(+P), and schema renaming(+R). These operators revisit classical
schema-design ideas under a new optimization target: improving
Text-to-SQL generation accuracy. The framework supports both
zero-shot and workload-aware settings and can be integrated with
existing Text-to-SQL pipelines as a database-side enhancement,
without changing model weights or model architecture.
Our main contributions are as follows:
• A new optimization objective for logical schema design. We
identify and study Text-to-SQL-friendly logical design: the prop-
erty that a model-facing schema makes it easier for a language
model to map natural-language questions to correct SQL. We
argue that this should be treated as an additional logical-design
objective alongside classical goals.
• Schema-design ideas for Text-to-SQL. We instantiate this
objective through three semantics-preserving transformations
that repurpose classical schema-design ideas for the new con-
sumer: schema abstraction, which exposes recurring joins as
logical views; schema partitioning, which organizes the schema
into workload-aware partitions; and schema renaming, which
improves identifier clarity and lexical alignment.
2

<!-- page 3 -->

• An operational framework with zero-shot and history-
aware modes. We develop a database-side framework that ap-
plies these transformations without changing the underlying
database or the Text-to-SQL model. It supports workload-aware
partitioning and few-shot demonstration retrieval when history
is available, and schema-only renaming and ad-hoc abstraction
when history is absent.
• Comprehensive empirical evaluation. Experiments on BIRD-
Union and Spider-Union show that Text-to-SQL-friendly logical
schema design consistently improves strong Text-to-SQL base-
lines across multiple LLM backbones and pipeline architectures,
and reveals where the gains concentrate.
2
RELATED WORK
Traditional Text-to-SQL Approaches. While early encoder de-
coder models established the task, today’s state-of-the-art relies
on LLMs, sophisticated prompting, and self-repair. Prompt-centric
approaches like DIN-SQL [22] and DAIL-SQL [11] improve per-
formance through modular decomposition and execution-guided
reasoning. To tackle enterprise-level databases, systems such as
RSL-SQL [3], OpenSearch-SQL [26], CHESS [24], and RASL [9]
explicitly ground the LLM using schema linking and retrieval aug-
mentation. Concurrently, the field has advanced through complex
reasoning architectures, including Monte Carlo Tree Search [17],
test-driven refinement [27], and multi-agent pipelines leveraging
corrective self-consistency [8, 16, 23, 25]. Despite these tremen-
dous advancements, existing systems treat the database schema as
a static input, which motivates our database-centric approach of
dynamically optimizing the logical schema representation.
Importance of Schema for Text-to-SQL. A smaller but grow-
ing body of work recognizes that modifying the schema heavily
alters downstream Text-to-SQL performance. A recent empirical
study, SNAILS [20], demonstrates that semantically richer column
and table identifiers can boost LLM accuracy by 5–10%. Similarly,
EvoSchema [29] highlights that current LLMs are very susceptible
to schema evolution and logical design shifts. Other efforts to bridge
this semantic gap include expanding schema aliases and prun-
ing [30], attaching rich attribute annotations to DDL prompts [6],
and generating synthetic foreign keys [18]. While these works
validate the importance of schema semantics, none of them sug-
gest pre-computing joins as views to systematically apply dynamic
logical transformations to augment the schema search space.
View Recommendation and Physical Design. View selection
is a classic problem in physical database design. Foundational
work [14] and systems like AutoAdmin [4] frame it as a cost-benefit
optimization, trading maintenance overhead for query savings un-
der storage constraints [5]. Later systems such as DynaMat [15],
Microsoft’s automated design tools [1], and the DB2 Design Advi-
sor [31] extended these ideas using workload-aware what-if costing
and integer programming. While these traditional systems auto-
mate design to optimize query execution, we adopt this same phi-
losophy to optimize query generation for the language model.
Workload-Aware Schema Adaptation. Building on the foun-
dations of index and view selection, the database community has
long utilized historical query workloads to drive structural schema
optimizations. Examples include automatic vertical partitioning for
OLTP workloads (e.g., AutoPart [2]) and graph-based data place-
ment to minimize distributed joins (e.g., Schism [7]). Moreover, the
vision of autonomous database systems [21] encourages monitoring
query access patterns to dynamically restructure the underlying
storage and logical layout. Traditionally, these systems utilize work-
load analysis exclusively to optimize query execution performance.
3
PROBLEM FORMULATION
3.1
Logical Database Design Meets Text-to-SQL
Logical database design creates a relational schema — tables, columns,
data types, and integrity constraints — guided by entity-relationship
modeling and normalization theories to reduce redundancy and
preserve integrity. In Text-to-SQL, this schema is also part of the
input that the generative model conditions on: the same design
choices that impact storage and integrity also dictate how easily a
natural-language question can be expressed as SQL. Yet the effect
of logical design on Text-to-SQL accuracy remains under-explored.
For human developers, query writing becomes considerably eas-
ier when the query requires fewer joins under the given schema,
uses self-descriptive identifiers, and demands little external knowl-
edge; we hypothesize that the same factors translate to Text-to-SQL
systems, which increasingly mimic human query-writing patterns.
3.2
Text-to-SQL-Friendly Database Design as an
Optimization Problem
Database and Schema. Let D be a relational database with schema
S = (R, A, C),
where R = {𝑅1, . . . , 𝑅𝑛} is the set of relations, A is the set of
attributes, and C represents the integrity constraints, including
primary-key and foreign-key constraints.
The Task. Let M be a text-to-SQL system. Given a natural-language
question 𝑞and a schema S, the system generates a SQL query
𝑦= M(𝑞, S).
Let W denote a target workload of user questions. Optionally,
let H denote historical workload associated with the same database,
such as prior questions and query logs. In the zero-shot setting,
H may be empty. We compute 𝑔from (S, H) at offline time and
evaluate accuracy on a held-out workload W disjoint from H. In
the few-shot regime, M additionally receives top-𝑘demonstrations
𝐷𝑞⊆H selected by a retrieval function at inference time.
Our goal is to construct a transformed schema
S′ = 𝑔(S, H),
where 𝑔is a schema transformation function. As illustrated in Fig-
ure 2, we conduct this function 𝑔through a two-phase framework.
In the Offline Schema Transformation phase, the base schema S
and historical workload H are processed through a modular pool
of transformations, namely Schema Abstraction (+A), Schema Parti-
tioning (+P), and Schema Renaming (+R), to produce the optimized
schema S′. In the Online Prompt Assembly phase, this optimized
schema acts as a plug-and-play enhancement that integrates into
the flow of any arbitrary Text-to-SQL pipeline M to process the
user question 𝑞and generate the query 𝑦.
Semantic preservation. Each of the three operator families pre-
serves a different equivalence relation with the base schema. Schema
3

<!-- page 4 -->

+P: Schema Partitioning
Prunes Contextual Noise
+A: Schema Abstraction
Bypasses Complex Joins
+R: Schema Renaming
Resolves Lexical Ambiguity
Modular Transformation Pool 𝑔(S, H)
õ
Base Schema S
Î
Workload H
õ
Optimized Schema S′
Offline Schema Transformation
Æ
Text-to-SQL Pipeline M
(e.g., BaseSQL, DIN-SQL)
 
User Question 𝑞
Ð
Generated SQL 𝑦
Plug & Play
Online Prompt Assembly
Figure 2: The proposed database-centric Text-to-SQL framework. The transformation function 𝑔utilizes offline schema
transformation and online prompt assembly to construct an optimized representation S′ for any downstream pipeline M.
Renaming 𝑔𝑅is a bijection on identifiers, equipped with a mapping
dictionary D𝑅such that every query over the renamed schema
is re-expressible over S. Schema Abstraction 𝑔𝐴introduces logi-
cal views derivable from S via SQL composition, adding no new
information. Schema Partitioning 𝑔𝑃produces a question-specific
sub-schema S𝑃
𝑞⊆S, restricting but never extending the relations
exposed to the model. Therefore, these preservation modes guar-
antee that S′ = 𝑔(S, H) never alters the underlying database se-
mantics; it only changes the logical representation presented to the
model [10, 12, 13]. Formal definitions follow in Section 4.
Example 2. Consider the base schema in Figure 1, with rela-
tions molecule, atom, bond, and connected. For question 𝑄1 “How
many chemical compounds are identified as carcinogenic?”, the orig-
inal input to the Text-to-SQL model is the base schema S. Apply-
ing renaming 𝑔𝑅yields a schema with descriptive identifiers, e.g.,
molecule.label →Chem_Molecules.carcinogenic_flag. Ap-
plying partitioning 𝑔𝑃for 𝑄1 then restricts the model-facing schema
to S𝑃
𝑄1 = {Chem_Molecules}. The composition S′ = (𝑔𝑃◦𝑔𝑅)(S, H)
preserves the underlying database semantics by the modes above; it
only changes the logical representation presented to the model.
Task Objective. Given M, W, we seek a transformation function
𝑔such that the resulting schema S′ = 𝑔∗(S, H) maximizes down-
stream Text-to-SQL accuracy:
𝑔∗= arg max
𝑔
Acc M, W,𝑔(S, H),
(1)
where Acc(M, W, S′) measures the quality of SQL queries gener-
ated by M over workload W when conditioned on schema S′ =
𝑔(S, H), and can be instantiated as
Acc(M, W, S′) =
1
|W|
∑︁
𝑞∈W
Score M(𝑞, S′),𝑦∗
𝑞
,
(2)
where 𝑦∗
𝑞is the reference SQL for question 𝑞, and Score is an evalu-
ation function such as execution accuracy or semantic equivalence.
Throughout this paper, 𝑔is constructed by combining the three
operator families introduced above: each configuration applies a
subset of {𝑔𝐴,𝑔𝑃,𝑔𝑅} jointly, and the seven non-empty combina-
tions are evaluated as distinct configurations in our experiments.
This formulation treats logical schema design itself as an optimiza-
tion dimension for Text-to-SQL. Rather than only adapting the
Text-to-SQL model to the schema, we seek to optimize the schema
representation presented to the model.
Table 1: Text-to-SQL-friendly logical design principles.
Classical design issue
Text-to-SQL bottleneck
Model-facing
operator
Normalization preserves integrity but
fragments data across relations
Complex join-path reasoning
and bridge-table inference
Schema abstraction
(+A)
Weak identifiers are compact but
obscure data semantics
Lexical mismatches between
the question and schema
Schema renaming
(+R)
Full schemas ensure completeness but
enlarge the search space
Irrelevant context distracts
schema linking and retrieval
Schema partitioning
(+P)
3.3
Design Goals and Constraints
A transformed schema for Text-to-SQL should satisfy three goals:
preserve the semantics of the original database, improve the schema’s
accessibility for natural-language-driven query generation, and re-
main compatible with existing Text-to-SQL pipelines. These goals,
however, are not fully aligned. Improving one aspect of the schema
representation may introduce costs in another, making schema de-
sign for Text-to-SQL an inherently constrained optimization prob-
lem. As summarized in Table 1, our framework navigates these
constraints by mapping classical design issues to their correspond-
ing Text-to-SQL bottlenecks, and resolving them through three
targeted model-facing operators.
Normalization vs. reasoning burden. Logical schemas used in
practice are often normalized, e.g., to Third Normal Form (3NF) or
Boyce–Codd Normal Form (BCNF), in order to reduce redundancy
and preserve data integrity [12]. While such designs are desirable
from a classical database perspective, they often increase the rea-
soning burden for Text-to-SQL systems. Even relatively simple user
questions may require multi-table joins, bridge tables for many-to-
many relationships, or nontrivial foreign-key traversal before the
intended query structure becomes apparent.
In the running molecular example, the question about single-
bond molecules requires the model to recover an atom–bond–molecule
access path before it can perform the final aggregation. The chal-
lenge is therefore not to abandon normalization, but to expose
higher-level logical abstractions that reduce unnecessary join-path
reasoning while preserving query semantics.
Semantic clarity vs. lexical ambiguity. A second constraint
arises from the naming and organization of schema elements. In
many real databases, table and column identifiers are abbreviated,
overloaded, or only weakly aligned with natural-language concepts.
Such lexical ambiguity creates friction for schema linking, since
4

<!-- page 5 -->

the model must infer the intended meaning of schema elements
indirectly. For instance, an identifier such as label in the running
example provides little direct evidence that it encodes carcinogenic-
ity. More descriptive names, enriched metadata, or semantically
clearer attribute organization can substantially improve alignment
between user questions and schema structure. However, such en-
richment must be applied carefully: overly aggressive rewriting
may distort established schema conventions or introduce inconsis-
tencies across related schema elements.
Schema completeness vs. contextual noise. A third trade-off
concerns schema scope. Exposing the full database schema ensures
that all potentially relevant information is available to the model,
but it also enlarges the search space and introduces substantial
irrelevant context. This problem becomes especially pronounced
in real-world, large, enterprise-level schemas, where most ques-
tions touch only a small subset of relations. In the running exam-
ple, the question about connected atoms can be answered from a
small schema neighborhood involving bond and connected, but
exposing additional relations may encourage unnecessary joins or
incorrect projections. At the same time, excessive pruning risks
omitting information required to answer the query [10]. A Text-to-
SQL-friendly logical design must therefore balance completeness
against locality, exposing enough context to support correct query
generation while suppressing irrelevant schema regions.
Implications for schema transformation. These trade-offs mo-
tivate the three operators detailed in Section 4: schema abstraction
shortens rigid join paths; schema partitioning isolates coherent
schema neighborhoods; schema renaming improves identifier clar-
ity. Together, they shift part of the reasoning burden from the
model’s inference process into the logical schema representation
itself, constrained by the semantic-preservation modes above.
4
SCHEMA TRANSFORMATION
We consider a transformation space that improves Text-to-SQL per-
formance by modifying the logical schema representation exposed
to the model while preserving the semantics of the underlying
database. In our framework, transformations fall into three broad
categories: schema abstraction, schema partitioning with workload-
aware organization, and metadata enrichment via schema renaming.
These operators may be applied independently or in combination
to construct a Text-to-SQL-friendly schema representation.
To illustrate our framework throughout this section, we employ
a running example based on a real-world chemistry database.
The base schema (S) consists of four highly-normalized tables with
generic identifiers:
• molecule (molecule_id, label)
• atom (atom_id, molecule_id, element)
• bond (bond_id, molecule_id, bond_type)
• connected (atom_id, atom_id2, bond_id)
Figure 1 visually summarizes how our three transformation tech-
niques operate on this base schema to produce a Text-to-SQL-
friendly variant (S′).
4.1
Schema Abstraction
A central challenge in Text-to-SQL is the gap between low-level
relational structure and high-level user intent. Normalized schemas
(typically in 3NF or BCNF [12]), such as those in SPIDER [28]
and BIRD [19] benchmarks, distribute the information needed for
a single question across multiple relations, forcing the model to
infer the join path before selection, aggregation, or projection in
the query. One natural way to reduce this reasoning burden is to
expose higher-level logical abstractions through views. In extreme
cases, one could imagine an “omni-view” that joins every relation
and contains all attributes across the schema, thereby eliminating
the need for explicit JOIN reasoning. In practice, however, such
a representation is neither semantically clean nor operationally
reliable; the example below illustrates why it is not the answer.
Example 3. The ground-truth query 𝑄𝑐𝑜𝑟𝑟returns 498 connections
for atom 19. Adding a join through the bonds and molecule tables,
as in 𝑄𝑤𝑟𝑜𝑛𝑔, deflates the count to 377. The cause is that INNER JOIN
silently drops every tuple whose join key is NULL on either side—so
rows in connected whose bond_id is NULL (or whose corresponding
bonds.molecule_id is NULL) disappear from the result, even though
the selection predicate has not changed.
1
102 How many connections does the atom 19 have?
2
𝑄𝑐𝑜𝑟𝑟= SELECT COUNT(T.bond_id) FROM connected AS T
3
WHERE SUBSTR(T.atom_id, -2) = '19';
4
5
𝑄𝑤𝑟𝑜𝑛𝑔= SELECT COUNT(T.bond_id) FROM connected AS T
6
JOIN bond as b ON b.bond_id = T.bond_id
7
JOIN molecule as m on m.molecule_id = b.molecule_id
8
WHERE SUBSTR(T.atom_id, -2) = '19';
9
10
𝑄𝑐𝑜𝑟𝑟is 498, 𝑄𝑤𝑟𝑜𝑛𝑔is 377 because of joining molecule.
Our approach, therefore, synthesizes a set of workload-relevant
semantic views that simplify common join patterns without col-
lapsing the schema into a single denormalized table. The objective
is to expose higher-level logical access paths that are easier for the
model to align with natural-language questions, while retaining
sufficient structure to preserve correct query semantics compared
to the “omni-view” solution.
Formally, we model schema abstraction as an operator
𝑔𝐴: (S, H) →S𝐴,
where S𝐴augments the schema with higher-level logical abstrac-
tions, such as derived semantic views, that simplify common access
patterns while preserving the semantics of the underlying database.
Example 4. The example below shows the failure that schema
abstraction fixes on the single-bond-molecules question: the base-
line generates the incorrect query 𝑄𝑤𝑟𝑜𝑛𝑔that misses the molecule
table, while the semantic view atom_join_bond_join_molecule
pre-materializes the join path the question requires, allowing the
model to answer the question through a single logical relation.
1
259 How many elements are there for single bond molecules?
2
𝑄𝑐𝑜𝑟𝑟= SELECT COUNT(DISTINCT element)
3
FROM atom_join_bond_join_molecule
4
WHERE bond_type = '-';
5
6
𝑄𝑤𝑟𝑜𝑛𝑔= SELECT COUNT(DISTINCT T1.element) FROM atom AS T1
7
INNER JOIN bond AS T2 ON T1.molecule_id = T2.molecule_id
8
WHERE T2.bond_type = '-'
Constraint. Per the semantic-preservation typing established in
Section 3, views in {𝑉1, . . . ,𝑉𝑛} must be derivable from S via SQL
composition, so 𝑔𝐴introduces no new information. The design
challenge is to balance specificity (a narrow view captures fewer
5

<!-- page 6 -->

questions) and coverage (broader views drift toward the omni-view,
risking semantic distortion through indiscriminate joins).
4.2
Schema Partitioning
Large schemas introduce another difficulty for Text-to-SQL systems:
most questions touch only a small subset of the available relations,
yet the model is often exposed to the full schema. This creates
substantial noise for schema linking and enlarges the search space
for query generation. For example, in the BIRD benchmark [19],
databases contain an average of roughly 40 tables, whereas a typ-
ical question requires access to only a small fraction of them (2.4
on average). This mismatch suggests that much of the schema is
irrelevant for any given query and may distract the model from the
truly relevant relations [10].
To address this issue, we first localize the relevant partition of
the schema for a given question, and then organize it into smaller,
semantically coherent partitions. We refine this organization using
table co-occurrence patterns and recurring join structures observed
in past queries. Each partition may additionally be annotated with
auxiliary information such as typical join paths, representative
query templates, or salient projection patterns.
Given a question 𝑞, we define schema partitioning as the task of
selecting a question-specific sub-schema
SP
𝑞= 𝐿(𝑞, S, H) ⊆S,
where H denotes historical workload information. The goal is to
retain the tables, columns, and join relationships most relevant to
answering 𝑞while suppressing irrelevant schema partitions.
Beyond reducing schema-level noise during schema linking, the
partitioning provides a natural retrieval unit for historical demon-
strations: the system first localizes the schema partition for 𝑞, then
retrieves demonstrations from queries assigned to that partition.
The example below illustrates the benefit of schema partitioning.
Example 5. On the single-type-bond question below, the base-
line produces an unnecessary four-way join in 𝑄𝑤𝑟𝑜𝑛𝑔. In contrast,
partitioning the schema to
SP
𝑞= {bond, connected},
Partition1 = [bond, connected],
and drawing demonstrations from that retrieved partition, Partition1,
expose a simpler and more appropriate query pattern, recover the cor-
rect projection, leading to the correct query 𝑄𝑐𝑜𝑟𝑟.
1
210 What atoms are connected in single type bonds?
2
𝑄𝑐𝑜𝑟𝑟= SELECT T2.atom_id, T2.atom_id2 FROM bond AS T1
3
INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id
4
WHERE T1.bond_type = '-';
5
6
𝑄𝑤𝑟𝑜𝑛𝑔= SELECT T3.element, T4.element FROM bond AS T1
7
INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id
8
INNER JOIN atom AS T3 ON T2.atom_id = T3.atom_id
9
INNER JOIN atom AS T4 ON T2.atom_id2 = T4.atom_id
10
WHERE T1.bond_type = '-';
11
12
History retrieved from the partitions:
13
111 Identify all connected atoms with a triple bond.
14
SELECT T2.atom_id, T2.atom_id2 FROM bond AS T1
15
INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id
16
WHERE T1.bond_type = '#'
Constraint. Per Section 3, SP
𝑞is a strict subset of S (no new tables
introduced), and the partition selection must preserve recall of the
relations required to answer 𝑞. Restricting the demonstration pool
to historical queries assigned to the retrieved partitions extends the
same locality discipline to retrieval, so the few-shot context shares
the partition of the model-facing schema.
4.3
Schema Renaming
The effectiveness of Text-to-SQL systems depends heavily on the
semantic clarity of schema identifiers. In practice, table and column
names often vary widely in interpretability, ranging from intuitive
descriptors to cryptic abbreviations that require domain knowl-
edge to decode. As observed by prior work such as SNAILS [20],
identifier quality has a direct impact on schema understanding and
downstream Text-to-SQL performance.
This dependence is particularly important for LLM-based sys-
tems, which rely heavily on lexical and semantic alignment be-
tween the natural-language question and the schema representation.
When identifiers are opaque, overloaded, or weakly descriptive, the
model must infer their meaning from context, increasing the risk of
schema-linking errors. The following example illustrates this issue.
Example 6. On the carcinogenic-compounds question below, the
generic table name molecule and the ambiguous column identifier
label = ‘-’ defeat the baseline (incorrect 𝑄𝑤𝑟𝑜𝑛𝑔); renaming the
identifiers to Chem_Molecules.carcinogenic_flag = ‘+’ enables
the correct query 𝑄𝑐𝑜𝑟𝑟.
1
291 How many chemical compounds in the database are
↩→identified as carcinogenic.
2
𝑄𝑐𝑜𝑟𝑟= SELECT COUNT(*) FROM Chem_Molecules
3
WHERE carcinogenic_flag = '+';
4
5
𝑄𝑤𝑟𝑜𝑛𝑔= SELECT COUNT(`molecule_id`) FROM `molecule`
6
WHERE `label` = '-';
Formally, we model metadata enrichment and schema renaming
as an operator
𝑔𝑅: S →S𝑅,
where S𝑅preserves the original schema semantics while exposing
more descriptive identifiers and metadata.
Constraint. According to Section 3, 𝑔𝑅is bijective on identifiers,
and the mapping dictionary D𝑅propagates foreign-key constraints
onto S𝑅. These ensure that every query over S𝑅remains re-expressible
over S, so the rename is a non-destructive logical layer rather than
a structural rewrite of the underlying database.
5
SYSTEM IMPLEMENTATION
5.1
System Architecture Overview
We instantiate the operators 𝑔𝐴, 𝑔𝑃, and 𝑔𝑅defined in Section 4 as
a single middleware layer between the physical database and the
Text-to-SQL pipeline. Classic Text-to-SQL pipelines force language
models to interact directly with physical database schemas, which
are engineered to reduce redundancy rather than for Text-to-SQL
friendliness. To bridge this semantic gap, our framework operates
as a middleware layer that decouples the physical database schema
(S) from a highly optimized logical representation (S′).
The architecture is divided into two operational phases to shift
the computational burden to offline preparation. During the of-
fline phase, the framework analyzes S alongside optional historical
query workloads (H) to automatically generate S𝑅and S𝐴. Specif-
ically, this phase generates the logical layer for Schema Renam-
ing (+R) and Schema Abstraction (+A), identifies table partitions
6

<!-- page 7 -->

Views (𝒮𝒱),
Rewritten ℋ (ℋ𝑉) 
𝒮→ 𝒮+ {𝑉1, … 𝑉𝑛}
ABSTRACTION
𝒮→ 𝒮+ 𝑉2
ℋ→ℋ+ ℋ𝑉2
Demonstration 
Selection
Text-to-SQL 
System
Ad-hoc Schema Abstraction
History-Aware Schema Abstraction
Text-to-SQL 
System
Schema (𝒮)
History (ℋ)
Schema (𝒮) 
NLQ (𝑞)
Retrieval
𝑒. 𝑔. : {𝑉2}
Schema (𝒮) 
NLQ (𝑞)
SCHEMA LINKING
SCHEMA LINKING
Predicted 
Tables
ABSTRACTION
Figure 3: The Schema Abstraction (+A) Architecture.
for Schema Partitioning (+P), and performs the necessary query
rewriting for +R and +A.
During online inference, after obtaining the schema-linking re-
sult, the system dynamically retrieves the most relevant partitions
and pre-joined views to construct a highly localized prompt context.
This decoupled architecture assists the language model by removing
the complexities of ambiguous physical identifiers and overwhelm-
ing search spaces, enabling highly accurate SQL generation without
altering the physical schema.
5.2
Schema Abstraction Architecture (+A)
The +A implementation proceeds in four steps (illustrated by the
dashed bounding box in Figure 3):
(1) Mine candidate views. Run frequent-itemset mining in the
offline stage over the AST-extracted table sets in H to obtain
recurring multi-table join patterns {𝑉1, . . . ,𝑉𝑛}.
(2) Synthesize view DDL. For each candidate, we prompt the
LLM with few-shot demonstrations from H to generate the
join predicates and projections; if the LLM struggles to provide
the correct DDL, and when foreign keys are explicit, we fall
back on a deterministic code-based generator to enforce the
correct execution of the join path. Then, we drop any candidate
whose DDL would yield a Cartesian product and cache and
persist the rest, forming S𝐴= S ∪{𝑉1, . . . ,𝑉𝑛}.
(3) Rewrite history. If the abstracted schema was never used
in the few-shot demonstrations, the model might not be able
to identify its use. Therefore, we iteratively prompt the LLM
to rewrite H against S𝐴and accept only rewrites that are
execution-equivalent to the original, producing H𝐴.
(4) Inject at inference. For each incoming question, append every
view in S𝐴that contains a selected table from schema linking
(e.g., {𝑉2} in the figure) to the LLM context, and merge the
corresponding H𝑉𝑖(queries that access the view 𝑉𝑖) into the
demonstration pool.
The LLM-driven step 2 has the distinct advantage of inferring un-
declared semantic foreign keys (e.g., debit_card_specializing),
while the code-based fallback enforces deterministic execution
when foreign keys are declared. Cached ad-hoc views persist across
queries: when a subsequent query requires the same set of tables,
the system retrieves the cached view, transitioning ad-hoc synthe-
sis into a persistent optimization strategy. By allowing the LLM to
query the augmented S𝐴in step 4, this approach eliminates com-
plex join-key reasoning and reduces the likelihood of join errors.
When H is empty (no historical workload; zero-shot in prompt-
ing), steps 1 and 3 are skipped; steps 2 and 4 instead run on demand
at inference, taking the tables identified during schema linking as
the input to step 2 (the bottom path of Figure 3).
Schema (𝒮)
History (ℋ)
Partitions
{𝑃1, 𝑃2, … , 𝑃𝑛}
Schema (𝒮) 
NLQ (𝑞)
Retrieval
𝑒. 𝑔. : {𝑃2}
Demonstration 
Selection
PARTITIONING
SCHEMA LINKING
Text-to-SQL 
System
Pruned 𝒮→ 𝒮𝑞
𝑃2
Pruned ℋ→ℋ𝑃2
Schema Partitioning
Figure 4: The Schema Partitioning (+P) Architecture.
Schema (𝒮)
History (ℋ) 
(optional)
Optimized Schema (𝒮ℛ),
(optional) ℋ𝑅 
Text-to-SQL 
System
Schema Renaming
ENRICHMENT
Figure 5: The Schema Renaming (+R) Architecture.
5.3
Schema Partitioning Architecture (+P)
The +P implementation proceeds in four steps (illustrated by the
dashed bounding box in Figure 4):
(1) Extract table sets. Parse the Abstract Syntax Tree (AST) of
every query in H and record the referenced tables.
(2) Partitions offline. Treat the extracted table sets as a frequent-
itemset problem; form partitions {𝑃1, . . . , 𝑃𝑛} from table com-
binations whose frequency exceeds a tunable threshold 𝜏, and
assign each query in H, alongside Common Join Paths ex-
tracted from H, to the partitions whose tables they reference.
(3) Retrieve at inference. Pass the question 𝑞through a schema-
linking module to predict the required tables; retrieve any par-
tition containing at least one predicted table (e.g., {𝑃2}).
(4) Prune schema and history. Restrict the model-facing schema
to SP
𝑞= Ð
𝑃𝑖retrieved 𝑃𝑖(e.g., SP2
𝑞); restrict the demonstration
pool to historical queries assigned to the retrieved partitions
(e.g., H𝑃2); select top-𝑘demonstrations by semantic similarity
strictly within this bounded pool.
By treating offline partitioning as a frequent-itemset problem
in step 2 rather than relying on static foreign-key topologies or
probabilistic graph communities, the system ensures that the parti-
tions represent genuine, frequently utilized access paths grounded
in H. The partition-retrieval rule in step 3 maximizes recall while
keeping the model-facing schema focused. The hard boundary im-
posed on the demonstration pool in step 4 constrains the few-shot
demonstrations to the exact same partitioned table space as SP
𝑞,
providing a focused context with less noise.
5.4
Schema Renaming Architecture (+R)
The +R implementation proceeds in five steps (Figure 5):
(1) Parse the physical schema. Extract identifiers and foreign-
key constraints from the DDL of S into a structured prompt.
(2) Generate descriptive aliases. Prompt the LLM to rename each
identifier into a Text-to-SQL-friendly alias; when H is available,
include its query patterns in the prompt to disambiguate cryptic
identifiers (e.g., mapping A2 to district_name).
(3) Materialize the logical layer. Instantiate S𝑅as 1:1 logical
views over the base tables (verified by a lightweight integrity
check), and construct the mapping dictionary D𝑅: (𝑡𝑝ℎ𝑦𝑠,𝑐𝑝ℎ𝑦𝑠)
→(𝑡𝑜𝑝𝑡,𝑐𝑜𝑝𝑡) that propagates the base tables’ foreign-key con-
straints onto S𝑅.
7

<!-- page 8 -->

Offline Transformation (+A, +P, +R)
𝒮→𝒮ℛ  ℋ→ℋ𝑅𝐴 {𝑃1, … , 𝑃𝑛} | {𝑉1, … , 𝑉𝑛}
Stage 1: Schema Linking
Schema (𝒮ℛ)
NLQ (𝑞)
e.g., What atoms are conn-
ected in single type bonds?
+P Retrieval
 𝑒. 𝑔. : 𝑃2 ,
 𝑃2= [𝑏𝑜𝑛𝑑, 𝑐𝑜𝑛𝑛𝑒𝑐𝑡𝑒𝑑]
+A Retrieval 
𝑒. 𝑔. : 𝑉2 ,
𝑉2 = 𝑏𝑜𝑛𝑑_𝑗𝑜𝑖𝑛_𝑐𝑜𝑛𝑛𝑒𝑐𝑡𝑒𝑑
Predicted Tables 
𝑒. 𝑔. : 𝑏𝑜𝑛𝑑, 𝑐𝑜𝑛𝑛𝑒𝑐𝑡𝑒𝑑
Assembled Prompt Context
𝒮→𝒮𝑞
𝑃2 + 𝑉2 | ℋ → ℋ𝑃2 ∩ℋ𝑉2
Stage 2 & 3: SQL Generation & Revision
Schema (𝒮)
History (ℋ)
Figure 6: The online prompt assembly integrating +A+P+R.
(4) Rewrite history. Iteratively prompt the LLM to rewrite H
against S𝑅, accepting only rewrites validated by execution
equivalence with the original, producing H𝑅.
(5) Inject at inference. Provide S𝑅and H𝑅to the LLM, so it
operates entirely within the optimized semantic space.
Schema Renaming is non-destructive: the physical schema is
untouched and steps 1–4 only add a logical layer on top. Because
S𝑅has a 1:1 mapping over S, the SQL generated at step 5 ex-
ecutes directly on the underlying engine without any post-hoc
parsing or rewriting. Validating H𝑅via execution equivalence in
step 4 is critical: H𝑅is injected into the prompt at step 5 as few-
shot demonstrations, and undetected semantic drift in the rewrites
would propagate into the generated SQL.
5.5
Base Text-to-SQL Pipeline and Online
Prompt Assembly
5.5.1
Base Text-to-SQL Pipeline (BaseSQL). To evaluate and isolate
the impact of logical schema optimization from complex prompt
engineering heuristics, we evaluate our framework using a stream-
lined three-stage baseline pipeline, BaseSQL. Stage 1 performs
initial schema linking (inspired by DIN-SQL [22]). Stages 2 and 3
handle SQL generation and revision using CHESS [24] prompts,
leveraging Stage 2’s query’s runtime diagnostics for Stage 3 to
correct structural flaws and produce the final SQL query.
5.5.2
Full Pipeline Prompt Assembly (+A+P+R). Our framework
integrates seamlessly into the BaseSQL baseline (or any Text-to-
SQL pipeline) by dynamically assembling an optimized schema and
prompt context along the standard flow. As illustrated in Figure 6,
this integration occurs across three assembly points:
1. Offline Transformation (+A, +P, +R): Computed entirely of-
fline before any query is processed, +R transforms the physical
schema S into the optimized schema S𝑅and rewrites the histori-
cal workload H into H𝑅. Utilizing S𝑅and H𝑅, the offline phases
of +P and +A generate the partitions {𝑃1, . . . , 𝑃𝑛}(e.g., the parti-
tion with [bond, connected]), logical views {𝑉1, . . . ,𝑉𝑛} (e.g.,
bond_join_connected), and rewritten history H𝑅𝐴.
2. Dynamic Schema Assembly (+A, +P): Between stage 1 and
2, the predicted tables trigger the retrieval modules. +P retrieves
relevant partitions (e.g., 𝑃2), pruning the schema down to SP
𝑞(e.g.,
SP2
𝑞) and restricting the historical pool to H𝑃2 for top-𝑘retrieval.
Concurrently, +A appends relevant logical views (e.g., 𝑉2) and their
corresponding history (e.g., H𝑉2) to the historical pool.
3. Stage 2 & 3: SQL Generation and Revision: The final assem-
bled context, comprising the unified schema (SP2
𝑞+ 𝑉2) and the
focused top-𝑘history (H𝑃2 ∩H𝑉2), is provided to the LLM. Both
generation and revision operate within this identical optimized se-
mantic space, with Stage 3 additionally incorporating the runtime
execution feedback of the generated query from stage 2.
6
EXPERIMENTS
We evaluate whether logical schema transformation improves Text-
to-SQL performance across benchmarks, pipelines, LLM backbones,
and workload history availability settings. Our evaluation is de-
signed to answer the following research questions:
• RQ1: Does logical schema transformation improve Text-to-
SQL performance when historical workloads are available?
• RQ2: How do different transformation operators behave across
pipelines and benchmarks?
• RQ3: Are the gains robust across LLM backbones and in zero-
shot settings without historical workloads?
• RQ4: When does schema transformation help, and when can
it hurt?
6.1
Experimental Setup
6.1.1
Benchmarks. We evaluate on two union-style Text-to-SQL
benchmarks, BIRD-Union and Spider-Union, constructed from the
development sets of BIRD [19] and Spider [28], respectively. These
benchmarks are designed to stress schema understanding by ex-
posing the model to larger and less neatly separated schema spaces
than the original per-database evaluation setting.
• BIRD-Union. BIRD-Union combines the 11 databases from
the BIRD [19] development set into a single unified schema.
The resulting benchmark contains 75 tables and 1,534 Text-to-
SQL pairs. We omit evidence and column descriptions from
the prompt, so the model must rely primarily on the natural-
language question, the schema, and optionally historical work-
load information. This setting is challenging because the uni-
fied schema contains semantically diverse domains, ambiguous
identifiers, and a substantially larger schema search space.
• Spider-Union. Spider-Union combines 19 databases from the
development set of the Spider benchmark [28] into a single uni-
fied schema. The resulting benchmark contains 78 tables and
1,004 Text-to-SQL pairs. Compared with BIRD-Union, Spider-
Union generally contains cleaner schema identifiers and less
external domain knowledge, but still stresses schema linking
and table selection due to the enlarged schema context.
Overall, BIRD-Union is the more challenging benchmark be-
cause it combines more complex questions, weaker schema seman-
tics, and the absence of evidence and column descriptions. Spider-
Union provides a complementary setting for testing whether logi-
cal schema transformation remains useful on a benchmark with a
cleaner schema design and less domain-specific evidence.
6.1.2
Pipelines and backbones. We evaluate our framework with
multiple Text-to-SQL pipelines, including BaseSQL, DIN-SQL [22],
MAC-SQL [25], and CSCSQL [23]. For API-based pipelines, we use
8

<!-- page 9 -->

Table 2: History-aware results on BIRD-Union across Text-to-SQL pipelines using top-𝑘=3 retrieved demonstrations on GPT-4.1
mini unless noted. Values above the baseline are italicized; the best score per approach is bolded.
Approach
Baseline
+A
+P
+R
+A+P
+A+R
+P+R
+A+P+R
BaseSQL
49.8
50.9 (+1.1)
50.5 (+0.7)
50.5 (+0.7)
52.4 (+2.6)
51.4 (+1.6)
50.5 (+0.7)
52.3 (+2.5)
BaseSQL (50% Hist.)
48.8
50.5 (+1.7)
51.0 (+2.2)
49.9 (+1.1)
50.3 (+1.5)
50.6 (+1.8)
51.0 (+2.2)
51.9 (+3.1)
DIN-SQL
44.2
45.2 (+1.0)
48.1 (+3.9)
46.7 (+2.5)
46.7 (+2.5)
45.9 (+1.7)
48.2 (+4.0)
48.2 (+4.0)
MAC-SQL
45.9
47.2 (+1.3)
48.0 (+2.1)
46.4 (+0.5)
48.5 (+2.6)
48.5 (+2.6)
48.4 (+2.5)
48.6 (+2.7)
CSCSQL (Qwen2.5-Coder-7B)
49.0
49.4 (+0.4)
50.6 (+1.6)
50.3 (+1.3)
49.0 (+0.0)
50.1 (+1.1)
49.9 (+0.9)
49.7 (+0.7)
Table 3: History-aware results on Spider-Union across Text-to-SQL pipelines using top-𝑘=3 retrieved demonstrations on GPT-4.1
mini unless noted. Values above the baseline are italicized; the best score per approach is bolded.
Approach
Baseline
+A
+P
+R
+A+P
+A+R
+P+R
+A+P+R
BaseSQL
79.5
81.3 (+1.8)
79.5 (0.0)
80.1 (+0.6)
79.9 (+0.4)
79.7 (+0.2)
79.9 (+0.4)
81.3 (+1.8)
BaseSQL (50% Hist.)
77.9
79.5 (+1.6)
77.1 (-0.8)
78.1 (+0.2)
78.1 (+0.2)
78.5 (+0.6)
78.9 (+1.0)
79.3 (+1.4)
DIN-SQL
74.9
76.3 (+1.4)
75.3 (+0.4)
77.5 (+2.6)
76.5 (+1.6)
75.7 (+0.8)
79.1 (+4.2)
77.5 (+2.6)
MAC-SQL
76.5
77.5 (+1.0)
77.3 (+0.8)
78.9 (+2.4)
78.9 (+2.4)
79.7 (+3.2)
77.9 (+1.4)
78.1 (+1.6)
CSCSQL (Qwen2.5-Coder-7B)
82.7
84.1 (+1.4)
83.1 (+0.4)
84.5 (+1.8)
84.1 (+1.4)
83.9 (+1.2)
83.1 (+0.4)
84.5 (+1.8)
the same proprietary LLM backbones and decoding configuration
across the baseline and transformed-schema variants to ensure a
controlled comparison. For local-model experiments, we evaluate
CSCSQL variants based on Qwen2.5-Coder and run inference on a
single NVIDIA A40 GPU using FP16 precision.
6.1.3
Schema transformations. We evaluate three classes of logical
schema transformations: A for schema abstraction, P for schema
partitioning, and R for schema renaming. In zero-shot settings,
the framework applies the schema-only R transformation, with A
falling back to an ad-hoc variant of schema abstraction (Section 5.2).
In history-aware settings, all three operators consume the historical
workload H to produce workload-aware variants, with P addition-
ally supporting partition retrieval and schema organization. We
evaluate each operator individually and in combination.
6.1.4
Metric. We report execution accuracy (EX), the standard met-
ric for Text-to-SQL evaluation. For each pipeline and benchmark,
we compare the original baseline against transformed-schema vari-
ants. Improvements are reported as absolute percentage-point gains
over the corresponding baseline.
6.1.5
Historical workload setting. For history-aware experiments,
we partition the Text-to-SQL pairs into two sets: a historical work-
load and a held-out test workload. Unless otherwise stated, 50%
of the questions are assigned to the historical workload, and the
remaining 50% are used for evaluation. The historical workload is
used in two ways: first, to guide workload-aware schema transfor-
mations such as partitioning and abstraction; second, to retrieve
prompt-time demonstrations for few-shot SQL generation. The
baseline pipelines also draw their few-shot demonstrations from the
historical workload, so the only difference between baseline and
transformed-schema variants is the schema representation itself.
Test questions are excluded from the historical workload to prevent
data leakage while evaluating whether workload-aware schema
organization and retrieval improve downstream generation.
We distinguish between design-time history and prompt-time his-
tory. Design-time history refers to historical workload information
available to the schema optimization module during the construc-
tion of transformed schemas. Prompt-time history refers to the
retrieved question-SQL demonstrations in the Text-to-SQL prompt.
While both refer to the same historical pool, this distinction allows
us to evaluate whether gains come from the transformed schema
itself, from few-shot demonstrations, or their combinations.
We also conduct an ablation study on historical workload avail-
ability by varying the amount of history available to the system,
using 0%, 50%, and 100% of the historical pool (note that few-shot
prompting is not available in the 0% history setting). The test set
remains fixed across these settings.
6.2
Main Results With Historical Workloads
Tables 2 and 3 report the main results on BIRD-Union and Spider-
Union under the history-aware setting. Across both benchmarks,
every pipeline improves under at least six of seven configura-
tions. The remainder of this section unpacks how, where, and when
these gains arise: Section 6.3 examines which operators drive the
gains; Section 6.4 tests robustness across backbones and workload-
history availability; Section 6.5 dissects where the improvements
concentrate and when transformations can regress.
BIRD-Union. On BIRD-Union, logical schema transformation im-
proves performance broadly across pipelines and configurations.
Every evaluated system improves under at least six of the seven
transformed-schema configurations. For BaseSQL with GPT-4.1
mini, performance improves from 49.8 to 52.4 (best under +A+P).
The gains also transfer to existing Text-to-SQL pipelines: DIN-
SQL [22] improves from 44.2 to 48.2 (best under +P+R or +A+P+R),
MAC-SQL [25] improves from 45.9 to 48.6 (best under +A+P+R), and
CSCSQL [23] improves from 49.0 to 50.6 (best under +P). These
improvements are meaningful because the baselines already exploit
9

<!-- page 10 -->

Table 4: Backbone robustness of BaseSQL on BIRD-Union and Spider-Union under the history-aware setting with the same
schema transformation on various LLMs. Values above the baseline are italicized; and the best score per backbone is bolded.
Approach
Dataset
Baseline
+A
+P
+R
+A+P
+A+R
+P+R
+A+P+R
BaseSQL (GPT-4.1 mini)
BIRD-UNION
49.8
50.9 (+1.1)
50.5 (+0.7)
50.5 (+0.7)
52.4 (+2.6)
51.4 (+1.6)
50.5 (+0.7)
52.3 (+2.5)
BaseSQL (Gemini 2.5-flash-lite)
BIRD-UNION
48.1
48.0 (-0.1)
50.7 (+2.6)
48.6 (+0.5)
51.6 (+3.5)
50.6 (+2.5)
51.4 (+3.3)
52.3 (+4.2)
BaseSQL (GPT-5.4 mini)
BIRD-UNION
52.8
55.5 (+2.7)
53.1 (+0.3)
52.9 (+0.1)
54.5 (+1.7)
54.5 (+1.7)
54.0 (+1.2)
53.9 (+1.1)
BaseSQL (GPT-4.1 mini)
Spider-UNION
79.5
81.3 (+1.8)
79.5 (0.0)
80.1 (+0.6)
79.9 (+0.4)
79.7 (+0.2)
79.9 (+0.4)
81.3 (+1.8)
BaseSQL (Gemini 2.5-flash-lite)
Spider-UNION
80.5
80.5 (0.0)
81.7 (+1.2)
81.5 (+1.0)
81.5 (+1.0)
81.3 (+0.8)
82.9 (+2.4)
83.1 (+2.6)
BaseSQL (GPT-5.4 mini)
Spider-UNION
81.7
84.5 (+2.8)
82.5 (+0.8)
82.5 (+0.8)
82.3 (+0.6)
84.1 (+2.4)
84.5 (+2.8)
84.3 (+2.6)
historical workload information in the few-shot prompt: transform-
ing the schema representation provides complementary gains even
when the model has access to relevant past question-SQL pairs.
Spider-Union. A similar pattern holds for Spider-Union. With
GPT-4.1 mini, BaseSQL improves from 79.5 to 81.3 (best under
+A or +A+P+R), DIN-SQL improves from 74.9 to 79.1 (best under
+P+R), MAC-SQL improves from 76.5 to 79.7 (best under +A+R), and
CSCSQL improves from 82.7 to 84.5 (best under +R or +A+P+R). The
benefit of logical schema transformation, therefore, extends to a
cleaner schema benchmark and persists across pipeline designs.
Across BIRD-Union and Spider-Union, every evaluated pipeline
improves under most transformation configurations, and all pipelines
obtain their best results from a transformed schema. Combined
transformations often perform better than individual operators,
indicating that different schema-related bottlenecks can interact.
However, the full combination +A+P+R is not uniformly optimal:
some pipelines benefit most from renaming, others from schema
abstraction, and others from smaller combinations such as +P+R
or +A+P. This heterogeneity suggests that logical schema design
should be treated as an adaptive optimization space, where the
appropriate transformation depends on the downstream pipeline,
workload history, and dominant schema-related failure mode.
6.3
Analysis of Transformation Types
Multiple transformation configurations are competitive on
each pipeline; the strongest combination varies modestly
across pipelines and benchmarks. On BIRD-Union the best is
+A+P for BaseSQL, +A+P+R (tied with +P+R) for DIN-SQL, +A+P+R
for MAC-SQL, and +P for CSCSQL; on Spider-Union the best is
+A+P+R (tied with +A) for BaseSQL, +P+R for DIN-SQL, +A+R for
MAC-SQL, and +A+P+R (tied with +R) for CSCSQL. The full +A+P+R
transformation is consistently strong: it ties or beats every other
configuration in roughly half of the eight pipeline-benchmark cells.
The operator-level analysis below sketches which schema-related
bottleneck each operator addresses.
Schema abstraction (+A). Schema abstraction is particularly effec-
tive when complex, recurring join paths dominate the error space.
For example, applying +A alone to BaseSQL (using GPT-5.4 mini
on Spider-Union) improves EX from 81.7% to 84.5%. This gain is
not merely a uniform improvement. JOIN-path errors account for
29.3% of the 92 baseline failures, and +A repairs these errors at a
33.3% rate, which is 44% higher than its repair rate on non-JOIN
failures (23.1%), empirically confirming that abstraction specifically
targets errors caused by complex join structures.
Schema partitioning (+P). +P is most useful in the history-aware
setting because it changes both the schema context and the demon-
stration retrieval pool. Its benefit is clearest when adding +P to
an existing combination improves performance, such as +A+R ver-
sus +A+P+R or A versus +A+P, suggesting that schema partitioning
and workload-aware organization can provide benefits beyond raw
access to historical SQL alone.
Schema renaming (+R). +R helps when the bottleneck is lexical
alignment between user questions and schema elements. We ana-
lyze its effect by comparing configurations with and without +R,
such as +A+P versus +A+P+R. The gains are not uniform, suggest-
ing that renaming is most useful when identifier ambiguity is a
dominant failure mode, but can be redundant or noisy otherwise.
On Spider-Union with Gemini 2.5, +R alone yields a 0.8 percentage-
point EX gain. Among the cases corrected by renaming, Table-set
Match rises from 64.7% to 94.1%, while filter and predicate-related
metrics remain largely unchanged. This suggests that renaming
primarily helps by improving lexical schema alignment and estab-
lishing the table-level grounding needed for later stages to construct
correct predicates and joins.
6.4
Robustness Across Backbones and
Workload-History Availability
The gains of model-facing schema persist across LLM back-
bones and across the spectrum of historical workload avail-
ability. Two robustness dimensions support this.
Across backbones. Table 4 isolates the effect of LLM backbone
choice for BaseSQL. Across both BIRD-Union and Spider-Union,
transformed schemas improve performance with GPT-4.1 mini,
Gemini 2.5-flash-lite, and GPT-5.4 mini. The results show that the
most effective transformation depends on the backbone. For GPT-4.1
mini and Gemini 2.5-flash-lite, the largest improvements generally
come from combined transformations such as +A+P or +A+P+R, sug-
gesting that these models benefit from simultaneously improving
identifier clarity, schema partitioning, and join-path abstraction.
In contrast, GPT-5.4 mini obtains its strongest gains from schema
abstraction alone (+A), suggesting that stronger models may already
handle some forms of lexical ambiguity and schema partitioning,
while still benefiting from higher-level logical access paths.
Across workload-history availability. Figure 7 and Figure 8
present how performance changes as the amount of available his-
torical workload increases (0%, 50%, 100%). We evaluate these varia-
tions in design-time history across both zero-shot (no prompt-time
history) and few-shot (with prompt-time history) settings. Configu-
rations containing +P are omitted from zero-shot evaluation as par-
titioning requires design-time history to construct partitions, and
10

<!-- page 11 -->

Baseline
+A
+R
+A+R
+P
+A+P
+P+R
+A+P+R
40
42
44
46
48
50
52
54
56
Execution Accuracy (%)
Zero-Shot: 100% Hist.
Few-Shot: 100% Hist.
Zero-Shot: 50% Hist.
Few-Shot: 50% Hist.
Zero-Shot: 0% Hist.
Figure 7: Execution accuracy on BIRD-Union under 0/50/100%
historical workload availability by transformation.
Baseline
+A
+R
+A+R
+P
+A+P
+P+R
+A+P+R
44
46
48
50
52
54
Execution Accuracy (%)
Zero-Shot: 100% Hist.
Few-Shot: 100% Hist.
Zero-Shot: 50% Hist.
Few-Shot: 50% Hist.
Zero-Shot: 0% Hist.
Figure 8: Per-database execution accuracy on BIRD under
0/50/100% historical workload availability by transformation.
applying it without retrieving the associated prompt-time demon-
strations would be impractical. The results show two consistent
trends. First, schema transformation remains beneficial even with
0% design-time history (when comparing the gray bars for opti-
mizations like +A and +A+R with the baseline), confirming that the
framework is effective without any historical workload. Second,
performance generally improves as more historical workload data
becomes available, indicating that workload-aware schema transfor-
mation and retrieval yield additional gains when such information
is available. The conclusion is similar when we consider the BIRD-
per-DB setting (the original BIRD benchmark but still no evidence
or column description), where the main difference is that the gaps
between the 50% and 100% design-time history settings are larger
than on BIRD-Union (when comparing the dark blue bars with the
red bars). Schema transformation is therefore not tied to having
a workload history, functioning as a viable optimization even in
completely history-free environments.
6.5
Per-Domain Analysis and Boundary
Conditions
Table 5 and Figure 9 provide a database-level breakdown on BIRD-
Union, evaluated using BaseSQL with Gemini 2.5-flash-lite. Over-
all, the transformed schema improves performance on 8 out of 11
databases, leaves one unchanged, and degrades performance on two.
This shows that logical schema transformation is broadly useful,
but not uniformly beneficial. The largest gains occur in domains
Table 5: Database characteristics sorted by baseline perfor-
mance. 𝑁1−3 denote the ratio of column identifier natural-
ness [20] (𝑁1: most, 𝑁3: least).
Database Domain
Tbls Cols
𝑁1
𝑁2
𝑁3
FKs Qrys
thrombosis_prediction
3
64
18.8%
4.7%
76.6%
2
82
california_schools
3
89
50.6% 44.9%
4.5%
2
47
financial
8
55
60.0% 12.7% 27.3%
8
46
european_football_2
7
199
51.3% 33.7% 15.1%
30
58
formula_1
13
94
88.3%
7.4%
4.3%
19
86
toxicology
4
11
72.7% 27.3%
0.0%
5
81
card_games
6
115
73.9% 25.2%
0.9%
4
93
debit_card_specializing
5
21
95.2%
4.8%
0.0%
2
34
student_club
8
48
100%
0.0%
0.0%
8
76
superhero
10
31
67.7% 32.3%
0.0%
11
59
codebase_community
8
71
88.7% 11.3%
0.0%
13
105
thrombosis_prediction
california_schools
financial
european_football_2
formula_1
toxicology
card_games
debit_card_specializing
student_club
superhero
codebase_community
0
10
20
30
40
50
60
70
80
Execution Accuracy (%)
Baseline
+R+A+P (All)
Figure 9: Database-level breakdown of execution accuracy
on BIRD-Union: baseline vs. the full +A+P+R transformation.
where the dominant difficulty appears to be schema-level reason-
ing, such as weak identifier semantics, noisy schema context, or
nontrivial relational access paths. For example, gains on domains
such as toxicology, student_club, and formula_1 suggest that
schema abstraction and partitioning can help expose recurring
access patterns and reduce irrelevant context.
The negative cases reveal the boundary conditions of the ap-
proach. The two queries below illustrate the failure mode: the re-
named schema’s identifiers (e.g., Bank_Clients, Energy_Stations)
are plausible aliases but point the model to the wrong table for the
question, leading to a confidently wrong join.
1
Example A (financial). In the branch where the
↩→second-highest number of crimes were committed in
↩→1995 occurred, how many male clients are there?
2
𝑄𝑐𝑜𝑟𝑟= SELECT COUNT(T1.client_id) FROM client AS T1 WHERE
3
T1.gender = 'M' AND T1.district_id = (SELECT T2.district_id
4
FROM account AS T2 WHERE STRFTIME('%Y', T2.date) = '1995'
5
GROUP BY T2.district_id ORDER BY COUNT(*) DESC
6
LIMIT 1 OFFSET 1);
7
8
𝑄𝑤𝑟𝑜𝑛𝑔= SELECT COUNT(T1.client_id) FROM `Bank_Clients`
9
AS T1 INNER JOIN `Bank_Districts` AS T2
10
ON T1.district_id = T2.district_id WHERE T2.district_id =
11
(SELECT district_id FROM `Bank_Districts` ORDER BY
12
`crime_count_95` DESC LIMIT 1 OFFSET 1) AND T1.gender = 'M';
11

<!-- page 12 -->

1
Example B (debit_card_specializing). What is the nationality
↩→of the customer who spent 548.4 in 2012/8/24?
2
𝑄𝑐𝑜𝑟𝑟= SELECT T2.Segment FROM transactions_1k AS T1
3
INNER JOIN customers AS T2 ON T1.CustomerID = T2.CustomerID
4
WHERE T1.Date = '2012-08-24' AND T1.Price = 548.4;
5
6
𝑄𝑤𝑟𝑜𝑛𝑔= SELECT T2.country_code FROM Energy_Sales AS T1
7
INNER JOIN Energy_Stations AS T2 ON T1.station_id =
8
T2.station_id WHERE T1.trans_date = '2012-08-24'
9
AND T1.total_price = 548.4;
When errors are driven less by schema structure and more by
domain-specific value grounding, subtle predicate interpretation,
or fine-grained column selection, schema transformation may pro-
vide limited benefit or even hurt. For example, on thrombosis_
prediction, performance remains unchanged despite a high pro-
portion of complex queries and less natural schema identifiers,
suggesting that the remaining errors may be dominated by med-
ical terminology, value grounding, or predicate semantics rather
than by schema transformation alone. In such cases, abstraction
may introduce unhelpful alternatives, partitioning may prune use-
ful context, or renaming may remove lexical cues present in the
original schema. The largest degradation occurs on card_games
(Δ = −5.4), a wide schema with many semantically dense attributes
but relatively low average join complexity. These results refine the
operator-level conclusion: Text-to-SQL-friendly logical design is
useful but non-monotonic, and no single transformation is uni-
formly optimal across schemas.
Performance breakdown by query complexity. Figure 10 re-
ports performance breakdowns on BIRD-Union by required joins
and by the query difficulty labels provided by the BIRD bench-
mark. This diagnostic analysis decomposes the same experimental
results evaluated in Section 6.5. The goal is to understand where
the complete schema-optimization pipeline improves over the base-
line. The results show that schema transformation improves both
single-table and join-requiring queries, with slightly larger gains
for join-requiring queries. The effect is more pronounced in the
difficulty-based breakdown: gains increase from simple to moder-
ate, then to challenging queries. This suggests that logical schema
transformation is especially helpful when the model faces a greater
schema-induced reasoning burden.
6.6
Error Analysis
Figure 11 utilizes the same result evaluated in Section 6.5 to analyze
the +4.2% execution accuracy gain across six SQL component-match
metrics. It contrasts the baseline and optimized pipelines over the
full evaluation set (𝑛=767), as well as the specific “gain” (𝑛=74) and
“loss” (𝑛=42) query subsets, where the optimized pipeline’s outcome
differs from the baseline. Overall, the optimized pipeline improves
full-set performance across all metrics (by 0.8 to 4.2%). However,
the impact is highly asymmetric across SQL abstraction levels. On
fine-grained components (Literal, WHERE Operators, Aggregate
Functions), the optimized pipeline achieves its most significant full-
set gains, while the gain and loss subsets diverge by at most 5%.
This demonstrates that the optimized schema consistently enhances
filter-level reasoning via better semantic connections, regardless of
ultimate query success. Conversely, on coarse-grained structural
components (Table, JOIN Conditions, SELECT Columns), the gain
and loss subsets diverge drastically (by 22 to 27%), with the loss
subset plummeting well below baseline performance. This clearly
showcases the failure mode: these 42 losses stem almost entirely
0 Join
1 Join
2+ Joins
20
30
40
50
60
70
Execution Accuracy (%)
Breakdown by Required Joins
Simple
Moderate
Challenging
Breakdown by Query Difficulty
Baseline
Optimized (+A+P+R)
Figure 10: Performance breakdown by joins and difficulty
Literal
Match
WHERE Op
Match
Aggregate
Match
Table
Match
JOIN
Match
SELECT Col
Match
50
60
70
80
90
100
Match %
Baseline (Full, n=767)
Optimized (Gain, n=74)
Optimized (Full, n=767)
Optimized (Loss, n=42)
Figure 11: Error Analysis on BIRD-Union
from aggressive schema partitioning inadvertently pruning a re-
quired table or from the retrieval of an incorrect view. Ultimately,
the net improvement of 32 queries is achieved because fine-grained
semantic errors dominate the baseline’s failure space, and the broad
consistency gained from resolving these semantic gaps significantly
outweighs the framework’s penalties.
7
CONCLUSION AND FUTURE WORK
In this paper, we introduced Text-to-SQL-friendly logical database
design, a novel optimization framework that shifts the reason-
ing burden from the language model’s prompt to the underlying
schema representation. By achieving this objective through three
transformations—Schema Abstraction (+A), Schema Partitioning
(+P), and Schema Renaming (+R)—we demonstrated that optimiz-
ing the model-facing schema yields pipeline-agnostic performance
gains. Our framework seamlessly integrates with existing Text-to-
SQL systems, delivering consistent accuracy improvements across
multiple LLM backbones in both zero-shot and few-shot settings.
Ultimately, as the primary consumer of the schema shifts from hu-
man developers to language models, Text-to-SQL-friendly logical
design will become just as fundamental an objective as classical
normalization and data integrity.
Moving forward, there are several promising avenues for extend-
ing this work. First, future frameworks could focus on dynamic,
cost-aware view materialization for massive-scale databases. Sec-
ond, subsequent research could explore context-aware schema re-
naming tailored to the user’s specific phrasing. Finally, developing
adaptive routing mechanisms will be critical to mitigate domain-
specific regressions.
12

<!-- page 13 -->
