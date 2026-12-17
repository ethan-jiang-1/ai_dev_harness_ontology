---
source: 2608.07530-nl2shacl-bench.pdf
part: paper
converted: 2026-11-14
converter: pdftotext-layout
---

# NL2SHACL-Bench: A Benchmark Suite for Natural Language to SHACL Translation · 正文

> 由 `pdftotext -layout` 自动转换，保留原文页码 `<!-- page N -->`；公式/表格如有版式误差回同目录 PDF 核。
> 参考文献见 [references.md](./references.md)；附录见 [appendix.md](./appendix.md)。

<!-- page 1 -->

```
This is the author’s accepted version of a paper accepted for publication
                                                    at the International Semantic Web Conference (ISWC) 2026.
                                                      The final Version of Record will be published by Springer.




                                              NL2SHACL-Bench: A Benchmark Suite for
                                               Natural Language to SHACL Translation

                                                  Yuchen Zhou1(B) , Niels Bobet1 , and Maribel Acosta1(B)

                                                         Technical University of Munich, Munich, Germany
                                                      {yuchen.zhou, niels.bobet, maribel.acosta}@tum.de
arXiv:2608.07530v2 [cs.AI] 22 Aug 2026




                                               Abstract. Authoring SHACL shapes to validate the conformance of
                                               RDF knowledge graphs (KGs) requires technical expertise that most
                                               domain experts lack. Translating natural language requirements into
                                               SHACL (NL2SHACL) would lower this barrier. However, there is no
                                               dedicated benchmark for this task, and evaluating generated shapes re-
                                               quires methods beyond string comparison, as semantically equivalent
                                               shapes can differ in serialisation and structure. In this paper, we present
                                               NL2SHACL-Bench, a benchmark suite for natural language to SHACL
                                               translation. Using NL2SHACL-Bench, we evaluate four state-of-the-art
                                               large language models (LLMs) for this task. Our results show that current
                                               LLMs are highly capable of generating syntactically valid SHACL, but
                                               still struggle to produce semantically equivalent constraints for complex
                                               logical and structural patterns. This indicates that NL2SHACL-Bench
                                               provides a meaningful basis for measuring advances in the NL2SHACL
                                               state of the art.
                                               Resource Type: Benchmark
                                               Source Code: https://de-tum.github.io/NL2SHACL-Bench
                                               License: MIT license
                                               Dataset: https://zenodo.org/records/20082565, CC-BY-SA 4.0


                                               Keywords: Natural Language Processing · SHACL · Benchmark ·
                                               Knowledge Graph Validation · Large Language Models.


                                         1   Introduction
                                         The Shapes Constraint Language (SHACL) [22] is a W3C recommendation for
                                         validating RDF knowledge graphs (KGs). It is widely used to ensure data qual-
                                         ity and consistency in KG-based systems, supporting tasks such as compliance
                                         checking and metadata validation [15]. However, creating SHACL shapes for val-
                                         idating real-world KGs requires expertise in both the application domain and
                                         semantic web technologies, which most domain experts lack.
                                             In practice, constraints are often expressed in natural language by domain
                                         experts and then manually translated into SHACL [10]. This process is time-
                                         consuming and error-prone, motivating the need for automated solutions. Trans-
                                         lating natural language requirements into SHACL (NL2SHACL), therefore, of-
                                         fers a promising way to lower this barrier.
```

<!-- page 2 -->

```
2         Y. Zhou et al.

    Despite this motivation, NL2SHACL has not yet been systematically studied
as a dedicated task. Existing SHACL resources are typically mined from struc-
tured data [5,8,16] or designed for specific domains [17], and therefore do not
provide aligned natural language descriptions. Moreover, evaluating generated
SHACL shapes is non-trivial, since semantically equivalent shapes may differ
substantially in serialization and graph structure, making string-based compari-
son insufficient. As a result, there is currently no dedicated benchmark, standard-
ized dataset, or evaluation methodology for systematic NL2SHACL evaluation.
    To address these challenges, we present NL2SHACL-Bench, a benchmark
suite for natural language to SHACL translation. Our suite aims at providing
datasets and metrics to assess the performance of NL2SHACL solutions. To this
end, we collect cross-domain and domain-specific openly available SHACL shapes
and create a dataset that includes natural language specifications or descriptions
of these shapes and ontology annotations. To this end, NL2SHACL-Bench in-
cludes a software framework for creating such datasets. Lastly, we define and
implement a set of metrics capturing syntactic, structural, and semantic equiv-
alence. In summary, our suite comprises: (i) NL2SHACL-Framework, an exten-
sible pipeline for dataset construction and evaluation; (ii) NL2SHACL-Dataset,
currently covering six datasets across five domain-specific settings and one gen-
eral domain (DBpedia) with 240 manually verified NL–SHACL pairs annotated
with ontology information; and (iii) NL2SHACL-Metrics, defining seven met-
rics across syntactic, structural, and semantic dimensions tailored to assess the
quality of translated shapes. The contributions of this work are as follows:

    – We introduce NL2SHACL-Bench, the first benchmark suite for NL-to-
      SHACL translation, comprising a reusable dataset, framework, and evalua-
      tion metrics.
    – We evaluate several state-of-the-art LLMs to demonstrate the usefulness of
      the benchmark for systematic NL2SHACL evaluation.

   The remainder of this paper is organized as follows. Section 2 reviews related
work. Section 3 introduces the foundations of SHACL and formally defines the
NL2SHACL translation task. Section 4 presents NL2SHACL-Bench in detail,
describing the framework, dataset, and evaluation metrics. Section 5 reports our
experimental evaluation of four state-of-the-art LLMs on the benchmark. Finally,
Section 6 concludes the paper and outlines directions for future work.


2      Related Work
Automatic SHACL Generation. Authoring SHACL shapes manually is a com-
plex and time-consuming task, which has motivated a range of approaches for
automatic shape generation. Existing methods primarily derive SHACL shapes
from structured artefacts such as ontologies or RDF data. Astrea [5] generates
SHACL shapes from OWL ontologies by mapping ontology axioms to SHACL
constraint patterns, using a knowledge graph of mappings to cover both value
and model restrictions. sheXer [8] mines RDF graph topology to infer constraints,
```

<!-- page 3 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation            3

supporting both SHACL and ShEx generation. QSE [16] targets scalable extrac-
tion from very large knowledge graphs, using statistical measures such as support
and confidence to filter unreliable constraints. SCOOP [6] extracts constraints
from schema definitions, RDF data, and query logs within a single pipeline,
while XSD2SHACL [7] derives shapes from XML Schema rather than RDF or
ontology axioms. Despite these advances, automatically generated shapes exhibit
several limitations. In particular, data-driven extraction can introduce spurious
constraints due to noisy or incorrect data. Besides, these approaches typically
generate a large number of candidate shapes, making manual validation and se-
lection costly in practice [15]. In practice, SHACL constraints are often derived
from requirements expressed in natural language by domain experts, which are
then translated into formal shapes by knowledge engineers [10,11], motivating
the need for methods that can automate this process. To the best of our knowl-
edge, this setting has not been systematically studied, which forms the focus of
this work.
SHACL Benchmarks and Datasets. Existing SHACL resources are scattered
across public repositories and curated collections. The Shapes of You index ag-
gregates SHACL and ShEx shapes from public Git repositories, but many files
are incomplete, inaccessible, or lack accompanying ontologies, and numerous
repositories contain only a small number of shapes. As a result, these resources
are not well-suited for systematic benchmarking. Several works have proposed
datasets involving SHACL shapes [11,16,17]. Schaffenrath et al. [17] construct a
benchmark with 58 manually designed shapes for validating a tourism knowledge
graph. Mäkelburg et al. [11] provide expert-defined constraints for an electronic
invoicing KG. Rabbani et al. [16] introduce a dataset with SHACL shapes ex-
tracted automatically from cross-domain KGs. Overall, existing resources either
lack natural language annotations, are domain-specific, or are not designed for
generation tasks. To date, no benchmark pairs natural language constraint de-
scriptions with gold-standard SHACL shapes, nor has a dedicated evaluation
methodology been proposed for NL-to-SHACL. This gap motivates the bench-
mark introduced in this work.
LLMs for Shapes Management. Zhang et al. [24] investigate the use of LLMs
for generating ShEx schemas for Wikidata and Yago. Their approach combines
local entity information with global graph context to produce syntactically valid
and semantically meaningful ShEx expressions. However, it focuses on ShEx and
on schema extraction from structured knowledge graphs, rather than generation
from natural language descriptions. Westermann et al. [23] explore the use of
LLMs to translate textual constraints into SHACL shapes within an industrial
validation pipeline, effectively addressing the same NL-to-SHACL task. Their
results show that LLMs can produce near-complete SHACL constraints with
limited post-editing. However, their evaluation relies on manual expert inspec-
tion over a proprietary, single-domain dataset, without standardized metrics or a
released benchmark. Despite these advances, the capability of LLMs to generate
SHACL shapes from natural language descriptions has not been systematically
studied, and no dedicated benchmark exists for evaluating this task.
```

<!-- page 4 -->

```
4       Y. Zhou et al.

3    Preliminaries and Problem Formulation

SHACL operates over two graphs:
data graph and shapes graph.                ex:PersonShape a sh:NodeShape
The data graph corresponds to                    sh:targetClass ex:Person
the RDF graph G to be vali-
dated. We assume G is described         sh:path ex:status
                                                                              sh:PropertyShape
                                        sh:in (“active”, “inactive”)
with an ontology O. In general,
a shapes graph is an RDF graph          sh:path ex:address
                                                                              sh:PropertyShape
containing zero or more shapes,         sh:node ex:AddressShape

where both node shapes and prop-                          reference
erty shapes may independently
declare targets and trigger vali-           ex:AddressShape a sh:NodeShape
dation [22]. The definitions be-                sh:targetClass ex:Address
low focus on node-shape-rooted
shapes graphs, where every prop-        sh:path ex:postalCode
                                        sh:or (
erty shape is either inlined within       [ sh:pattern "ˆ[0-9]{5}$" ],        sh:PropertyShape
a node shape via sh:property or           [ sh:pattern "ˆ[A-Z]{2}[0-9]{4}$" ]
                                        )
reachable from one. Under this
scope, a shapes graph S is a set
of node shapes {s1 , · · · , sn }.   Fig. 1. Example: schematic representation of a
    A node shape si declares con- SHACL shapes graph.
straints that apply to focus nodes,
which are selected via a target, e.g., sh:targetClass, which selects all in-
stances of a given class in O. Other targets include sh:targetSubjectsOf, and
sh:targetObjectsOf, or sh:targetNode. Within a node shape, property shapes
(introduced via sh:property) describe constraints on values reachable through a
specific path, using predicates defined in O, declared with sh:path. The actual
restrictions come from constraint components such as sh:and, sh:or, sh:in,
sh:minCount, sh:datatype, sh:pattern, sh:class, or sh:nodeKind, each pa-
rameterized by values the shape author supplies. A node shape si can contain
references to another node shape sj (allowing i = j). Figure 1 illustrates these
concepts. A shapes graphs S can be serialized as an RDF graph, and we denote
|S| as its number of RDF triples.
    The validation of a S over a G produces a report with conformance results.
G |= S denotes that the data graph conforms to the shapes graph [2]. Two shapes
graphs S and S ′ are equivalent, written S ≡ S ′ , iff ∀G : G |= S ⇔ G |= S ′ .
    Following a task formulation similar to [2], we define the NL2SHACL trans-
lation task as follows.

Definition 1 (NL2SHACL Translation). Given a natural language specifi-
cation T describing constraints over a domain, and an ontology O providing the
vocabulary (classes and properties) referenced by T . The task is to produce a
shapes graph S over O s.t. S encodes the constraints expressed in T . A transla-
tor is a mapping f : (T, O) 7→ S. We say f is correct on (T, O) iff S = f (T, O)
```

<!-- page 5 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation             5




Fig. 2. Overview of the NL2SHACL framework. The design is modular and standard-
ized, allowing flexible benchmarking of NL2SHACL systems.


is equivalent to a reference shapes graph S ∗ that captures the semantics of T ,
i.e.,

                    ∀G over O :    G |= f (T, O) ⇔ G |= S ∗ .




4     NL2SHACL-Bench

To address the lack of dedicated resources for natural language to SHACL
translation and the limitations of existing evaluation approaches, we present
NL2SHACL-Bench, a benchmark suite for the NL2SHACL task. This bench-
mark is designed to provide a standardized basis for evaluating model perfor-
mance on translating natural language requirements into SHACL constraints.
NL2SHACL-Bench consists of three main components: an extensible framework
for dataset construction and evaluation (§4.1); a semi-automatically curated
dataset covering multiple domains (§4.2); and a set of tailored evaluation metrics
(§4.3). In the following, we introduce each component in detail.


4.1   NL2SHACL-Framework

We propose an extensible framework that supports the end-to-end benchmarking
of NL2SHACL systems. As shown in Figure 2, our framework consists of three
modules. (i) dataset construction, (ii) NL2SHACL translation, and (iii) shapes
evaluation. Our framework is implemented in Python and is publicly available.
    NL2SHACL-Framework further exhibits several desirable properties. First,
it is modularized: each module can be used independently, allowing users to
focus on dataset construction, model evaluation, or the full pipeline as needed.
Second, it is extensible: users can incorporate custom input files to generate new
datasets, replace the translation module with arbitrary models, and extend the
evaluation module with additional metrics. Third, it is also reproducible, as it
```

<!-- page 6 -->

```
6        Y. Zhou et al.

defines a consistent pipeline for dataset construction and evaluation. Overall, the
framework is designed to standardize the benchmarking pipeline for NL2SHACL.
In the following, we describe each module in detail.

Dataset Construction Module This module is a semi-automated pipeline for
constructing a paired dataset for the NL2SHACL task. In practice, as discussed
in Section 2, shapes graphs lack natural language descriptions. Therefore, this
module creates these descriptions from a reference shapes graph and an ontol-
ogy. To transform these inputs into structured NL–SHACL pairs, the module
comprises three components: data pre-processing, description construction, and
description reviewing.

Component 1: Data Pre-processor. For a given shapes graph S ∗ , we extract in-
dividual shape fragments. Each shape fragment (or just fragment) corresponds
to a node shape together with all the property shapes and other node shapes it
references; this is extracted from the shape-based constraint components (e.g.,
sh:node, sh:property).1 In this way, each fragment represents a complete con-
straint subgraph without requiring external shape definitions. With this defini-
tion, a fragment is also a shapes graph, which we denote Si∗ . An example of
a fragment with two node shapes is shown in Figure 1. Then, the component
performs a structural completeness check to ensure that each extracted fragment
yields a valid SHACL shapes graph. This check verifies that every sh:property
block carries a sh:path declaration, and that the fragment contains at least one
sh:NodeShape; fragments failing either condition are removed. Lastly, for each
fragment, this component extracts ontology term URIs from all SHACL predi-
cates that can reference domain vocabulary. This produces an ontology snippet
Oi : a compact, prompt-ready extract of exactly the vocabulary referenced by
the fragment. Fragments with fully unresolved domain terms are discarded.

Component 2: Description Constructor. This component generates a natural
language description Ti for each shape fragment Si∗ . First, we check whether a
fragment already contains a sh:description, which may have been provided
by a human during the creation of the SHACL shape. If present, it is manually
reviewed to assess its usability. Descriptions that are deemed usable are curated
and directly retained. If the description is missing or not directly usable (e.g.,
incomplete or lacking sufficient detail to reflect the underlying constraints), we
generate a description draft using an LLM. Specifically, we prompt the model
with the reference SHACL shapes in Si∗ and a carefully designed instruction
that guides the translation of SHACL constraints and ontology terms into flu-
ent, domain-appropriate natural language. The model is assigned the role of a
domain expert who is not familiar with RDF or SHACL, and is asked to express
the underlying data constraints in natural language as they would in practice,
using a clear and sufficiently detailed description. This design aims to simulate
1
    In our current implementation, we exclude SPARQL-based constraints as
    NL2SPARQL is a separate research problem that requires dedicated methods.
```

<!-- page 7 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation                7




Fig. 3. An example record from the Invoice dataset, showing a reference shapes graph
Si∗ , the natural language description Ti∗ , and the relevant ontology snippet Oi .


how human domain experts articulate validation requirements, making the gen-
erated descriptions more realistic and closer to real-world usage. The model is
instructed to produce a single coherent paragraph per fragment, following a con-
sistent register and format within each subset. The output of this component is
a description draft for each fragment, regardless of whether it originates from
existing annotations or LLM generation.

Component 3: Description Reviewer. To ensure the quality of LLM-generated
descriptions Ti and mitigate issues such as hallucinations, we introduce a hu-
man validation component. To support this process, we develop a graphical user
interface (GUI) to assist annotators in reviewing and editing descriptions. We
conduct a two-round review process involving two annotators with experience in
SHACL. In the first round, the annotators independently review each descrip-
tion alongside its corresponding shape fragment, identifying issues across six
categories: incorrectly described constraints, missing or redundant information,
overly technical phrasing, unnatural language, exposure of SHACL-specific ter-
minology, and content hallucinated by the model beyond what the shape encodes.
The latter two categories specifically target LLM-friendly phrasing patterns that
could otherwise bias downstream evaluation. In the second round, the annota-
tors discuss the flagged cases and agree on the necessary revisions. Through this
process, the final description Ti∗ are refined to faithfully and completely reflect
the constraints encoded in the corresponding SHACL shapes.

Output Dataset. The output of this module is a dataset with records in a unified
format. Each record is a triple (Si∗ , Ti∗ , Oi ) of a reference shapes graph Si∗ , a
natural language description Ti∗ , and an ontology snippet Oi for the referenced
terms. In the remainder of this paper, we use record and data point interchange-
ably to refer to this triple. Figure 3 shows an example of a record created by our
framework.

NL2SHACL Translator Module This is an off-the-shelf module that pro-
vides the translation mapping f (Definition 1). Given a natural language de-
scription Ti∗ and the corresponding ontology snippet Oi , f produces a translated
```

<!-- page 8 -->

```
8           Y. Zhou et al.

              Table 1. NL2SHACL benchmark statistics and filtering summary.

                                       Dataset Statistics                    Shape Filtering

                      # Data # Node # Prop. Avg. NL Avg. Shapes # Raw # Filtered
    Subset
                      Records Shapes        Shapes   Length    per Record Records     Records

    CHEMROF [18]               74      74      441     154.5          6.96      128         17
    DCAT [19]                  20      35      103     116.2          6.90       21          1
                           †
    ePO [20]                   50      50      139     116.5          3.78      378        235
    Invoice [12]               78      78      113      75.1          2.45       84          6
    SNIK [21]                   8      11       49      52.0          7.50       27          0
    DBpedia [4]                10      10       11       9.5          2.10        –          –
    Overall                240        258      856     108.1         4.64        –              –
      †
          Sampled from 143 records.




shapes graph Si = f (Ti∗ , Oi ). The module is model-agnostic. Users can plug in
arbitrary translation systems, including LLM-based or rule-based approaches.
In our evaluation, we instantiate this module using a prompting-based LLM
translator, which is described in Section 5.


Shapes Evaluation Module This module evaluates the quality of the trans-
lated shapes Si . The evaluation is performed using a set of predefined metrics,
which produce quantitative scores reflecting different aspects of quality. The
module is extensible and allows additional metrics to be incorporated. The met-
rics used in this work are described in Section 4.3.


4.2       NL2SHACL-Dataset

Dataset Overview The NL2SHACL dataset comprises multiple sub-datasets
covering both cross-domain (DBpedia) and domain-specific settings, including
business invoices, chemical data, healthcare information management, public
procurement, and open government data. This dataset has been created with the
Dataset Construction Module; therefore, each data point follows a unified struc-
ture consisting of a natural language description Ti∗ , a reference shapes graph
Si∗ , and an ontology snippet Oi capturing the semantics of the terms referenced
in the shapes graph. In total, the dataset contains 240 data points across 6 sub-
datasets. Table 1 summarizes the statistics of each subset. The dataset covers
21 of the 33 SHACL Core constraint components (excluding SHACL-SPARQL).
The absent components reflect the characteristics of the selected source reposi-
tories rather than limitations of the framework, which can process any of these
components when present in source data.2
2
    A full per-subset coverage breakdown, including the absent compo-
    nents,  is   available at   https://github.com/DE-TUM/NL2SHACL-Dataset#
    constraint-component-coverage.
```

<!-- page 9 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation                    9

Data Sources and Construction The dataset of reference shapes S ∗ is con-
structed from multiple data sources. Four subsets are selected from the Shapes
of You index. In addition, the Invoice subset is derived from our previous work,
and the DBpedia subset is curated by the authors using the DBpedia ontology.
    We select the four repositories from the index3 due to the following desir-
able properties: (1) each represents a well-defined application domain; (2) an
associated ontology is available to support ontology-grounded description and
evaluation; and (3) each contains a sufficient number of shapes (more than 104 ).
The selected shapes encode meaningful constraints that are neither trivially shal-
low nor excessively complex. Table 1 summarizes the filtering process and the
number of remaining records for each subset.


Sub-dataset Description Below, we briefly describe each subset.
CHEMROF. The CHEMROF data source [18] models chemical entities and
their relationships, ranging from atoms to complex mixtures. The shapes specify
constraints such as closed-world restrictions, mandatory identifiers, enumerated
values, and hierarchical classifications.
DCAT. The DCAT data source [19] is based on the DCAT-AP vocabulary for
describing datasets and metadata in European data portals. The shapes define
constraints on metadata properties such as license, language, and publisher, often
requiring values to link to controlled vocabularies. Notably, this subset includes
nested constraints via sh:node, introducing multi-level validation dependencies.
ePO. The eProcurement Ontology (ePO) [20] models public procurement pro-
cesses in the European Union, covering multiple stages such as ordering, invoic-
ing, and payment. The shapes specify constraints on entities and relationships
across these stages, resulting in a wide variation in complexity. Additional filter-
ing and sampling are applied to ensure balanced and tractable descriptions.
Invoice. The Invoice data source [12] is designed for validating invoicing data
conforming to the EDIFACT standard5 . The shapes specify constraints such as
required fields, data formats, and identifier structures. Notably, several shapes
employ sh:or and sh:not to express alternative and negation constraints.
SNIK. The SNIK data source [21] models information management in health-
care systems using a meta-level ontology. The shapes primarily define semantic
constraints through class assignments and target declarations (e.g., sh:class,
sh:targetClass), with relatively few property-level restrictions. This results in
structurally simple but semantically expressive constraints.
3
  From over 120 SHACL repositories initially collected, only a small number were
  suitable for inclusion due to issues such as inaccessibility, missing ontologies, or
  insufficient numbers of usable shapes.
4
  Determined empirically: repositories below this size do not represent a domain’s
  constraint patterns meaningfully, and annotation cost is fixed regardless of repository
  size.
5
  Electronic Data Interchange for Administration, Commerce and Transport
```

<!-- page 10 -->

```
10     Y. Zhou et al.

DBpedia. The DBpedia [4] subset is curated using the DBpedia ontology and
focuses on a wide range of constraint types. The shapes include not only ex-
istence, cardinality, and datatype constraints, but also logical and conditional
rules. Unlike other subsets, the natural language descriptions are derived from
and reviewed based on existing sh:description annotations.


4.3   NL2SHACL-Metrics

In NL2SHACL, Evaluating the correctness of a translated shapes graph Si =
f (Ti∗ , Oi ) w.r.t. the reference S ∗ requires going beyond surface-level compar-
ison, as syntactically different shapes may still be semantically equivalent. We
therefore design a set of metrics that assess generated shapes from three comple-
mentary perspectives: validity, structure, and semantics. Together, these metrics
provide a comprehensive and fine-grained evaluation of NL2SHACL systems.


Validity Metrics We define three validity metrics capturing different levels of
correctness, organized as a layered pipeline where each stage is only reached if
the previous one passes:

 1. RDF Parsing Validity: Checks whether Si is a valid RDF graph via stan-
    dard parsing. Outputs that fail this check are recorded as a Parsing Error.
 2. SHACL Specification Validity: Validates Si against the W3C SHACL-
    SHACL meta-shapes, applied only to outputs that pass RDF parsing. Out-
    puts that fail this check are recorded as a Specification Error.
 3. SHACL Vocabulary Validity: Checks all sh:-prefixed predicates in Si
    against the set of standard SHACL constraint components, applied to out-
    puts that pass both previous checks. This layer targets a failure mode spe-
    cific to LLM translators: hallucinated non-standard vocabulary (e.g., sh:if,
    sh:then, sh:condition). Shapes that fail this check are recorded as a Vo-
    cabulary Error.

    For each data point, a binary result is assigned at each stage. Each validity
rate (VR) is computed as the proportion of outputs that pass the corresponding
check among those that reach that stage. Let N be the total number of data
points, Nrdf the number that pass RDF parsing, and Nspec the number that
additionally pass the specification check. Let Pi , Si , Vi ∈ {0, 1} denote whether
Si satisfies RDF parsing, SHACL specification, and vocabulary validity, respec-
tively. The validity rates are defined as follows:
               N                       N                            N
            1 X                   1 X                         1 X
RDF-VR =          Pi , Spec-VR =          Pi Si , Vocab-VR =           Pi Si Vi
            N i=1                Nrdf i=1                    Nspec i=1

   For the cases Nrdf = 0 or Nspec = 0, the metrics Spec-VR and Vocab-VR are
considered undefined, respectively.
```

<!-- page 11 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation                 11

Structural Metrics We define two structural metrics to measure graph-level
structural similarity between the generated shape Si and the reference shape Si∗ .
To enable comparison, both graphs are canonicalized to handle blank nodes, and
their triple sets are compared. The defined metrics are:
 – Exact Match: A binary metric indicating whether the generated and ref-
   erence shapes are structurally identical after canonicalization, i.e, 1[Si =Si∗ ] .
 – Partial Match: A continuous metric measuring the degree of overlap be-
   tween the two shapes graphs based on triple-level similarity, computed using
                 |S ∩S ∗ |            |Si ∩Si∗ |
   precision P = i|Si | i , recall R = |S  ∗|    , and F 1 = P2P+R
                                                                 R
                                                                   .
                                            i

    Exact matching provides a strict criterion, while partial matching offers a
finer-grained similarity signal. However, both metrics are inherently structural
and do not capture whether two shapes enforce the same constraints, which
motivates the semantic metrics introduced next.
    At the dataset level, we report the Exact Match Rate (EMR), defined
as the proportion of records with an exact match. We also report the Partial
Match Score (PMS) as the macro F1-score across all records.

Semantic Metrics We define semantic metrics to assess whether the translated
shapes Si and the reference shapes Si∗ enforce the same constraints. We approach
this from two complementary angles: a sampling-based comparison of validation
outcomes on RDF data graphs, and a logic-based check of shape containment.
Approximate Semantic Equivalence. For each record, we generate a synthetic
RDF data graph Gi using RDFGraphGen [9], with the reference shape serving
as the schema. This ensures that Gi contains nodes that are relevant for the val-
idation. Then, we assess the validation conformance, i.e., Gi |= Si∗ and Gi |= Si .
For non-conformance cases, we extract the non-conforming nodes from Gi and
compare them as sets. A binary score is assigned: two shapes are considered
equivalent if and only if the sets of violating nodes are identical. As this judge-
ment is made on a sampled data graph rather than on all graphs over O, it
approximates the equivalence of Definition 1. At the dataset level, we report the
Approximate Semantic Equivalence Rate (ASER), defined as the frac-
tion of records judged equivalent among those for which a data graph could be
generated and validated.
Logical Equivalence. To complement the sampling-based judgement, we addi-
tionally decide equivalence at the logical level. We say that S is contained in S ′ ,
written S ⊑ S ′ , iff ∀G : G |= S ⇒ G |= S ′ . The biconditional of Definition 1 splits
into two such checks, so Si ≡ Si∗ holds iff both Si ⊑ Si∗ and Si∗ ⊑ Si . We trans-
late both shapes graphs into first-order logic using the SHACL2FOL tool [13]
and discharge each direction with an automated theorem prover. Checking both
directions further reveals the direction of a mismatch, i.e., whether the trans-
lated shape is stricter or more permissive than the reference. Since SHACL2FOL
supports a fragment of SHACL and the prover operates under a time budget,
each record yields one of three outcomes: equivalent, non-equivalent, or undeter-
mined. At the dataset level, we report the Logical Equivalence Rate (LER)
```

<!-- page 12 -->

```
12      Y. Zhou et al.




       Fig. 4. Overview of the evaluation pipeline for the NL2SHACL-Bench.




Fig. 5. Illustration of the NL2SHACL prompt template used in our evaluation pipeline.
The left part shows the system prompt, and the right part shows the user prompt
                                         .


as the fraction of equivalent records among those with a determined outcome,
together with the coverage, i.e., the proportion of evaluated records for which a
determined outcome is obtained.
    The two metrics are complementary because their failure modes are disjoint.
ASER inherits the coverage of the generated data graph, which RDFGraph-
Gen produces from the reference shape alone and with limited diversity, so a
translated shape with an incorrect target declaration may select no node and
be judged equivalent. LER is unaffected, since a counterexample graph need not
be generated to be proven to exist. LER in turn returns undetermined on con-
straint components outside the supported fragment and on large cardinalities
that exceed the time budget [3], where ASER remains available.


5     Evaluation
We evaluate the benchmarking capabilities of NL2SHACL-Bench, using the con-
structed datasets (Section 4.2) and defined metrics (Section 4.3). In our experi-
ments, we instantiate the NL2SHACL translator module using LLMs and assess
their performance in the NL2SHACL task. We introduce our evaluation pipeline
and experimental results in this section.

5.1   Evaluation Set Up
Figure 4 shows our evaluation pipeline. We use NL2SHACL-Dataset as test data
and prompt selected LLMs with pre-defined prompt templates for the task. We
use the NL2SHACL-Metrics, to assess the shapes generated by LLMs from the
given natural language descriptions. The details are described as follows.
```

<!-- page 13 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation                                     13


                                            RDF-Validity Rate       Spec-Validity Rate    Vocab-Validity Rate
                  100          100.0 93.6        99.6 100.0 100.0     99.1 100.0 98.7    99.6 100.0 98.7
                        86.8
                   80
      Score (%)
                   60
                   40
                   20
                    0
                        Claude Opus 4.7           Gemini 3.1 Pro       Qwen3.5 397B         GLM 5.1

                  Fig. 6. Validity results of the evaluated LLMs on NL2SHACL-Bench.



Prompt We define a prompt template consisting of a static system prompt and
dynamically generated user prompts. Figure 5 illustrates the overall prompt
structure. The system prompt defines the task, role, and generation rules. The
user prompt has a one-shot example together with the test input and output indi-
cator. Following our task definition, the models are provided with the natural
language description Ti∗ , and relevant ontology snippet Oi of the target
shape fragment Si∗ . The one-shot example additionally includes the expected
SHACL output to demonstrate the desired generation format and support in-
context learning, following recent work on LLM-based SHACL generation [23].
All test instances within the same subset share the same example, constructed
from the last data item of that subset, which is excluded from evaluation.
Models We select four state-of-the-art LLMs to stress-test our benchmark, cov-
ering both proprietary (Gemini 3.1 Pro Preview, Claude Opus 4.7) and open-
source (GLM-5.1, Qwen3.5-397B-A17B) providers, chosen based on their strong
performance on the Coding Index Score in OpenRouter [1]. All models are ac-
cessed via the LLM Interactor using the OpenRouter API.


5.2          Results

We evaluated a total of 234 records on four LLMs, resulting in 936 translated
shape fragments overall. Reported results are based on post-processed outputs.


Validity Results Figure 6 presents the validity results of the evaluated mod-
els across all datasets. Overall, all four models achieved very strong validity
performance, with Gemini 3.1 Pro obtaining perfect scores on all three met-
rics and the remaining models producing only a few invalid shapes. Most RDF
parsing failures are low-level formatting issues rather than fundamental misun-
derstandings of SHACL syntax. Claude Opus 4.7 consistently failed due to miss-
ing declarations of the rdfs: prefix, whereas Qwen 3.5 and GLM 5.1 produced
more isolated errors such as malformed string literals, incorrect escaping, and
mismatched bracket structures. The latter three models also occasionally hallu-
cinated non-standard components such as sh:if, sh:then, and sh:condition
when translating logical constraints expressed through sh:or and sh:not, re-
placing valid SHACL patterns with invented rule-like constructs.
```

<!-- page 14 -->

```
14                   Y. Zhou et al.

                                 CHEMROF                                                     DBpedia                                                 DCAT
            100                                                    100                                                   100

Score (%)    75                                                     75                                                    75
             50                                                     50                                                    50
             25                                                     25                                                    25
              0                                                      0                                                     0
                    Claude    Gemini      Qwen3.5     GLM                    Claude      Gemini    Qwen3.5    GLM                  Claude      Gemini    Qwen3.5     GLM
                   Opus 4.7   3.1 Pro      397B       5.1                   Opus 4.7     3.1 Pro    397B      5.1                 Opus 4.7     3.1 Pro    397B       5.1
                                        ePO                                                   Invoice                                                SNIK
            100                                                    100                                                   100
             75                                                     75                                                    75
Score (%)




             50                                                     50                                                    50
             25                                                     25                                                    25
              0                                                      0                                                     0
                    Claude    Gemini      Qwen3.5     GLM                    Claude      Gemini    Qwen3.5    GLM                  Claude      Gemini    Qwen3.5     GLM
                   Opus 4.7   3.1 Pro      397B       5.1                   Opus 4.7     3.1 Pro    397B      5.1                 Opus 4.7     3.1 Pro    397B       5.1
                  Exact Match Rate (EMR)            Partial Match Score (PMS)          Approximate Semantic Equivalence Rate (ASER)          Logical Equivalence Rate (LER)



Fig. 7. Structural and semantic evaluation results across datasets. Note that both
ASER and LER are reported as the proportion of records that were automatically
evaluated and judged equivalent. Records that could not be automatically evaluated are
excluded from the numerator but retained in the denominator. Consequently, neither
rate is binary, and 1 - ASER or 1 - LER should not be read as a non-equivalence rate.



Structural Results Overall, the structural scores vary substantially across
datasets as shown in Figure 7. DBpedia and Invoice achieve comparatively higher
EMR and PMS scores, whereas SNIK, DCAT, and ePO show near-zero EMR
and consistently low PMS values. These differences mainly reflect variations in
the structural organization of the reference shapes. For SNIK, DCAT, and ePO,
the reference shapes often contain multiple interconnected node and property
shapes, while the evaluated LLMs typically generate a single node shape with
nested constraints. As a result, the generated graphs differ substantially from the
references at the structural level even when the intended constraints are similar.
In contrast, DBpedia and Invoice follow more regular and comparatively simple
structural patterns, making them easier to reproduce at the graph level.
    A clear gap can be observed between EMR, PMS, and ASER across most
datasets. EMR consistently yields the lowest scores due to its strict exact-
matching requirement, while PMS is slightly higher by allowing partial structural
overlap. At the same time, the comparatively higher ASER scores indicate that
structural mismatch does not necessarily imply semantic mismatch. Therefore,
EMR and PMS should mainly be interpreted as lower-bound indicators of graph-
level similarity rather than direct measures of semantic correctness.


Semantic Results Figure 7 reports the aggregate ASER and LER values for
each dataset and model. Figure 8 breaks each rate down into its underlying
categories: equivalent, non-equivalent, non-equivalent confirmed through manual
inspection, and undetermined. DBpedia shows the highest agreement between
ASER and LER among all datasets, while Invoice, CHEMROF, and SNIK show
moderate agreement. ePO and DCAT show the clearest disagreement between
the two metrics.
```

<!-- page 15 -->

```
NL2SHACL-Bench: A Benchmark Suite for NL to SHACL Translation                                                                                                    15

                                 CHEMROF                                                DBpedia                                                       DCAT
                                                                                                                            20
              60                                                   8
                                                                                                                            15
                                                                   6


    records
              40                                                                                                            10
                                                                   4
              20                                                   2                                                         5
               0   ASER LER   ASER LER     ASER LER    ASER LER    0     ASER LER   ASER LER    ASER LER     ASER LER        0   ASER LER   ASER LER      ASER LER   ASER LER
                    Claude    Gemini       Qwen3.5       GLM              Claude    Gemini      Qwen3.5         GLM               Claude        Gemini    Qwen3.5      GLM
                   Opus 4.7   3.1 Pro       397B         5.1             Opus 4.7   3.1 Pro      397B           5.1              Opus 4.7       3.1 Pro    397B        5.1
                                         ePO                                             Invoice                                                      SNIK
                                                                  80
              45                                                                                                             6
                                                                  60
              30
    records




                                                                  40                                                         4
              15                                                  20                                                         2

               0   ASER LER   ASER LER     ASER LER    ASER LER    0     ASER LER   ASER LER    ASER LER     ASER LER        0   ASER LER   ASER LER      ASER LER   ASER LER
                    Claude    Gemini       Qwen3.5       GLM              Claude    Gemini      Qwen3.5         GLM               Claude        Gemini    Qwen3.5      GLM
                   Opus 4.7   3.1 Pro       397B         5.1             Opus 4.7   3.1 Pro      397B           5.1              Opus 4.7       3.1 Pro    397B        5.1
                                                 Equivalent       Not equivalent       Not equivalent (manually verified)        Undetermined



                      Fig. 8. Semantic equivalence results across datasets and models.


    Manual inspection of these disagreements reveals several recurring patterns.
First, ASER cannot detect LLM over-specification, while LER can. For example,
on DBpedia, Qwen3.5 adds an extra sh:minCount 1 constraint not licensed by
the natural language description. Second, ASER cannot generate a data graph for
complex constraint combinations and requires manual judgement, such as sh:or
and sh:not combinations on Invoice, while LER correctly verifies these records
as non-equivalent. Third, ASER cannot detect a divergent target declaration
written by the model, which results in false positives, such as on DCAT, while
LER successfully detects this. Fourth, due to the finite-model-building search
underlying LER, it times out on certain constraint combinations, resulting in
undetermined outcomes on records such as those on Invoice and a large share of
ePO shapes. Overall, the limitations of the two metrics are disjoint and highly
complementary.
    Across models, the two metrics support consistent rankings on the datasets
where both achieve good coverage. Gemini 3.1 Pro and Claude Opus 4.7 lead on
DBpedia and Invoice under both ASER and LER. Qwen3.5 and GLM-5.1 accu-
mulate more non-equivalent or undetermined LER outcomes on CHEMROF and
DCAT. Table 2 summarizes representative semantic failure patterns underlying
these results. The models mainly struggle with complex path constraints, such
as inverse and sequential paths, and with logical constraints expressed through
combinations of sh:or and sh:not. Additional errors include semantic substi-
tutions, such as replacing sh:hasValue with sh:class, and hallucinated vocab-
ulary such as sh:condition.


6     Conclusion and Future Work

In this work, we presented NL2SHACL-Bench, the first benchmark suite specif-
ically designed for natural language to SHACL translation. We formally define
the NL2SHACL task and introduce a unified framework for dataset construction
and evaluation, including semantic metrics based on validation behavior beyond
```

<!-- page 16 -->

```
16        Y. Zhou et al.

Table 2. Representative semantic error patterns observed in generated SHACL shapes.

Error Type               Reference Pattern                            Typical Generated Pattern
Inverse Path Omission    sh:path [ sh:inversePath rdf:type ]          :DatasetShape a sh:NodeShape ;
                                                                      sh:targetClass dcat:Dataset .
Sequential Path Trunca- sh:path ( rdfs:subClassOf rdf:type )          sh:path ( rdfs:subClassOf )
tion
Constraint     Semantics sh:hasValue "http://example.com/BuyerRole" ; sh:class ex:BuyerRole
Substitution             sh:path rdf:type
Conditional    Constraint sh:or ( [ sh:not (...) ] [ ... ] )          plain property shapes without conditional logic
Omission
Non-standard Vocabulary sh:or / sh:not                                sh:condition
Hallucination
Datatype Omission        sh:datatype xsd:float                        datatype constraint missing




purely structural comparison. Our experiments provide a systematic evaluation
of current LLMs on this task. The results show that while modern LLMs are al-
ready highly capable of generating syntactically valid SHACL shapes, substantial
challenges remain in producing structurally accurate and semantically equivalent
constraints, especially for complex logical patterns and path constraints. Our ex-
perimental results further confirm that the structural metrics and the semantic
metrics are complementary to one another. Within the semantic metrics, ASER
and LER each have limitations that are disjoint from one another. In practice,
this means the choice of metric should be informed by the characteristics of the
shape being evaluated, and results across all of them should be cross-analyzed.
    Several other directions remain for future work: extending the benchmark
with more expressive SHACL features such as SHACL-SPARQL; evaluating
NL2SHACL under more practical settings, since our current evaluation assumes
exact ontology terms and in-context examples are explicitly provided; and ex-
tending the largely constraint-language-independent framework to Shape Ex-
pressions (ShEx) [14].
Resource Availability Statement: The source code for the NL2SHACL-Bench, including
the software component and implemented metrics are available on GitHub6 and is
licensed under the MIT license. The constructed datasets are publicly available on
Zenodo (DOI: 10.5281/zenodo.20082565) under the CC-BY-SA 4.0 license.

Maintainability Statement: We plan to actively maintain NL2SHACL-Bench alongside
its ongoing development. Future updates will include additional datasets, more expres-
sive SHACL features, and improvements to the semantic evaluation pipeline. We also
plan to publish NL2SHACL-Framework as a PyPI package to lower the barrier for
adoption. We further aim to extend the framework toward more realistic NL2SHACL
settings and additional RDF validation formalisms such as ShEx, ensuring its extensi-
bility and long-term usability for both research and practical applications.

Acknowledgements This work was supported by the German Research Foundation
(DFG) – SFB 1608 – Project-ID 501798263, and DFG - SFB 1625 - 506711657, sub-
project A06. Maribel Acosta is supported by a Google Gemini Academic Program
Award.
6
     NL2SHACL-Bench Code: https://github.com/DE-TUM/NL2SHACL-Framework
```
