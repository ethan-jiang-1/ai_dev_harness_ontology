---
status: draft
source_type: paper
updated: 2026-11-14
---

# Ontology-Based Knowledge Graphs for Industrial Standards with Scope-Aware Logical Rule Structuring · 原文

> EMNLP 2026 Main (pp. 33282–33311, Oct 24–29 2026). 原文 PDF 见 [2026.emnlp-main.1456.pdf](./2026.emnlp-main.1456.pdf)，由 `pdftotext -layout` 转换。

<!-- page 1 -->

```
Ontology-Based Knowledge Graphs for Industrial Standards with
                     Scope-Aware Logical Rule Structuring

                  Jiin Park†1 Hyuna Jeon†1 Yoonseo Lee2 Misuk Kim∗1,2
        1
          Department of Artificial Intelligence, Hanyang University, Seoul, Republic of Korea
            2
              Department of Data Science, Hanyang University, Seoul, Republic of Korea
               {jiinpark, hyunajeon, yoonseolee, misukkim}@hanyang.ac.kr



                                                                              What is the maximum carbon equivalent for Grade 50
                                                                              steel when the plate thickness is 30mm?
                          Abstract                                                          Industrial Standard Document

    Industrial standard documents combine hier-                5. Chemical Requirements                       6. Mechanical Requirements

    archical section structures, table-based rules,            Table 2 — Carbon Equivalent Maximums           Table 3 — Tensile Requirements


    and complex conditional statements; as a re-                 Grade          Thickness      CE max         Property            Grade 50   Grade 60

                                                                               ≤ 40mm          0.39           Yield Strength      345–517    414-621
    sult, the same expression can refer to different             Grade 50
                                                                               40-90 mm        0.41           Tensile Strength    448        517
    rules depending on where it appears in a docu-               Grade 60      ≤ 40mm          0.42           Elongation          23         22
    ment. However, existing text-based approaches
    and conventional knowledge graph (KG) con-
                                                                 Existing Methods                              Ontology-based KG (ours)
    struction methods do not jointly preserve these             Triplet Extraction
    structures, making them brittle on complex                  (Grade 50 ,has_CE_max ,0.39)
                                                                                                                               5. Chemical Requirements


    rule-based queries. In this work, we propose                (Grade 50 ,has_CE_max ,0.41)
                                                                (Grade 60 ,has_CE_max ,0.42)
                                                                                                                                  Table2 – Carbon
                                                                                                                                  Equivalent Maximums

    an ontology-based KG construction method                    (Grade 50 ,has_yield_strength ,345-517)


    that formalizes section structure as an ontol-              (Grade 50 ,has_tensile_strength ,448)                            CE Max = 0.39
    ogy and integrates it with rule-aware triplets               Disconnected context, Information Missing!


    extracted from text and tables. To evaluate our                                                            According to Table 2(Section 5), for
                                                                 The maximum CE for Grade 50 is 345–
    approach, we construct IndusSpec-QA, a QA                    517 MPa
                                                                                                               Grade 50 steel with thickness ≤ 40mm,
                                                                                                               the maximum carbon equivalent is 0.39
    dataset based on three industrial standard doc-
    uments, and compare the proposed method                   Figure 1: Comparison of Conventional KG and
    against a range of baselines. Experimental re-            Ontology-based KG. The same term can denote different
    sults show that the proposed Ontology-based               rules depending on section and table context. Conven-
    KG-RAG outperforms existing methods, with                 tional KG loses this context, while our ontology-based
    particularly large gains on table-based rule              KG preserves section scope and condition–consequence
    questions and multi-condition reasoning. These            structure for accurate inference.
    results demonstrate the importance of knowl-
    edge representations that jointly preserve sec-
    tion and rule structures for QA over industrial           a single rule often requires jointly interpreting dis-
    standard documents. The code is publicly avail-           tributed conditions and tabular constraints. There-
    able at: https://github.com/Ontology-KG/
                                                              fore, the meaning of a rule is determined not at
    ontology_based_kg_paper.
                                                              the sentence level, but within the interplay between
1   Introduction                                              section-level conceptual structure and condition
                                                              compositions (Kabzhan et al., 2025).
Industrial standard documents are widely used in                 For example, Figure 1 shows how the same ma-
various domains such as shipbuilding, construction,           terial grade, Grade 50, can be interpreted differ-
and manufacturing as the basis for design review,             ently depending on context: under Chemical Re-
technical comparison, and contract specifications.            quirements, it is associated with rules for maximum
Unlike general-domain text, these documents are               carbon equivalent conditioned on plate thickness,
organized such that section titles define semantic            whereas under Mechanical Requirements, it defines
concepts, while subsections, conditions, tables, and          yield strength and tensile strength specifications.
footnotes progressively refine those concepts. As             This indicates that identical expressions can corre-
a result, identical terms may correspond to differ-           spond to different attributes and rules depending
ent rules depending on their section context, and             on their associated section and table context.
    †
        Equal contribution. ∗ Corresponding author.

                                                         33282
        Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, pages 33282–33311
                             October 24-29, 2026 ©2026 Association for Computational Linguistics
```

<!-- page 2 -->

```
Recently, large language models (LLMs) and              • We construct an industrial QA dataset
retrieval-augmented generation (RAG) have been                IndusSpec-QA and demonstrate the effec-
actively applied to automate question answering               tiveness of the proposed Ontology-based
and document understanding over industrial docu-              KG through comprehensive quantitative and
ments (Boecking et al., 2025). However, existing              qualitative evaluations.
LLM-based and text-based RAG approaches typi-
cally process documents as linear text chunks, fail-       2     Related Works
ing to explicitly model structural relationships such      2.1    Ontology
as section structure. Consequently, the contextual
                                                           Ontology is defined as a framework for structurally
role of section titles in defining rule scope and inter-
                                                           representing the core concepts of a specific domain
section dependencies is not sufficiently captured
                                                           and the relationships among them (Miller, 1995;
during retrieval and reasoning.
                                                           Ashburner et al., 2000). Based on this view, on-
    In addition, conventional triplet-based knowl-
                                                           tology learning has developed around concept dis-
edge graph (KG) construction methods extract
                                                           covery and relation extraction, with recent work ex-
subject-relation-object triples independently
                                                           ploring LLM-based schema-free ontology construc-
at the sentence level (Zhang and Soh, 2024), mak-
                                                           tion and ontology expansion (Funk et al., 2023; Lo
ing it difficult to preserve table row/column con-
                                                           et al., 2024). Document ontologies such as DoCO
straints and complex conditional rules as unified
                                                           and DITA-RDF provide vocabularies for represent-
rule units. These limitations often lead to critical er-
                                                           ing document components, DITA structures, and
rors in downstream tasks, significantly reducing the
                                                           metadata in RDF/OWL (Constantin et al., 2016;
reliability of RAG-based systems (Tufek, 2023).
                                                           Maudry). Our work differs from these approaches
    To address these challenges, we model section
                                                           not by introducing a new general-purpose docu-
titles as section concepts that define both semantic
                                                           ment vocabulary, but by using document structure
meaning and scope, and organize them into a scope
                                                           as an explicit semantic scope for rule applicability
path from the root section to the current section. We
                                                           and retrieval. Specifically, we represent section ti-
then propose an Ontology-based KG construction
                                                           tles as section concepts and their structural paths
framework that connects extracted rules from text
                                                           as scope paths, and connect rules extracted from
and tables to this structural representation.
                                                           text and tables to these scopes while preserving
    We apply the proposed method to three real-
                                                           condition–consequence and logical structures. Sim-
world industrial standards (ASTM A578/A578M,
                                                           ilarly, existing ontology learning studies mainly
API_2W, ASTM A6/A6M) to construct Ontology-
                                                           focus on discovering concepts and semantic rela-
based KGs. To evaluate its effectiveness, we
                                                           tions between entities, whereas our framework ex-
build a QA dataset IndusSpec-QA covering Rule,
                                                           plicitly links document-level section structure with
Multi-hop, and Table reasoning types. Further-
                                                           rule-level semantics.
more, we propose Ontology-based KG-RAG and
compare it against multiple RAG-based and LLM              2.2    Knowledge Graph
baselines. Experimental results demonstrate that
                                                           Knowledge graphs (KGs) represent entities and re-
performance gains stem not from longer con-
                                                           lations in the form of triplets, thereby supporting
text or generic graph construction, but from
                                                           structured knowledge storage and reasoning. Early
jointly preserving section structure and condition–
                                                           approaches mainly relied on rule-based and sta-
consequence relationships within the Ontology-
                                                           tistical methods (Etzioni et al., 2004; Yates et al.,
based KG.
                                                           2007), while later advances in neural relation ex-
    Our contributions are summarized as follows:
                                                           traction substantially improved extraction perfor-
 • We formalize the section structure of industrial        mance (Wei et al., 2020). Recently, LLM-based
   standard documents as an ontology that defines          triplet extraction and prompt-based KG construc-
   semantic concepts and scope, and propose an             tion have also been actively applied across vari-
   Ontology-based KG construction framework.               ous domains (Huguet Cabot and Navigli, 2021;
                                                           Zhang and Soh, 2024; Hu et al., 2024; Wang et al.,
 • We introduce a rule-aware triplet extraction
                                                           2025). Recent graph-based RAG methods, such
   method using case and logic_group nodes
                                                           as GraphRAG, LightRAG, and HippoRAG2, con-
   to consistently represent complex conditional
                                                           struct graph or memory structures from documents
   rules from text and tables.
                                                      33283
```

<!-- page 3 -->

```
to improve retrieval and reasoning (Edge et al.,            represented as a case node, and condition combi-
2025; Guo et al., 2024; Gutiérrez et al., 2025). How-       nations involving both AND and OR are preserved
ever, existing approaches mainly focus on relation          using a logic_group node. Let Ti denote the set
representations for simple sentences, making it dif-        of triplets extracted from each knowledge unit Ui ;
ficult to sufficiently represent complex rule struc-        the full triplet set of the document is defined as:
tures in which multiple conditions and logical de-
                                                                                        N
                                                                                        [
pendencies are combined in compound sentences.
                                                                              T (D) =         Ti             (3)
In contrast, our work jointly models ontology-
                                                                                        i=1
based structure and condition–consequence rela-
tions, enabling the structural representation of com-       In the following steps, each Ti is connected to its
plex rules in industrial standard documents.                corresponding pi to construct the final Ontology-
                                                            based KG.
3    Method
                                                            3.2   Section-grounded Ontology Modeling
This section describes the overall procedure for
converting industrial standard documents into an            In this stage, we construct the section concepts
Ontology-based KG (See Figure 2). The core idea             and scope paths defined in Section 3.1 from the
of the proposed method is to identify the concep-           document. We identify section concepts using the
tual scope defined by document section titles and           numbering system and title patterns in the docu-
connect rules extracted from text and tables to that        ment, and generate scope paths along parent–child
structure. We first define the necessary notation and       relations.
basic concepts in Section 3.1. We then describe the         Section-as-Concept Parsing Industrial standard
overall process in three stages: (i) section-grounded       documents are organized into multiple levels of
ontology modeling, (ii) rule-aware triplet extrac-          sections through explicit numbering systems and
tion, and (iii) ontology-based KG construction.             title structures. Just as a wiki document progres-
                                                            sively refines sub-concepts under a higher-level
3.1 Preliminaries
                                                            concept, industrial standard documents are also
Industrial standard documents are organized into            structured such that lower-level sections are con-
multiple levels of sections according to explicit           ceptually subordinate to higher-level sections. We
numbering systems and title structures. In this             model the concept defined by each section title as
study, we regard the concept defined by each sec-           a section concept, and regard lower-level sections
tion title as a section concept. We also define the         as sub-concepts that refine it.
path from the root section to the section containing            For example, in Figure 2(a), the structure in
the current content unit as the scope path pi :             which 7.4 Alternative Toughness Tests and 7.4.2
                                                            Different CVN Values are connected under 7 Notch
             pi = s1 → s2 → · · · → sk ,              (1)
                                                            Toughness Testing is interpreted not as a simple ta-
where s1 , . . . , sk are the section concepts sequen-      ble of contents, but as a semantic structure in which
tially connected from the root section to the section       a higher-level concept is progressively refined. We
containing the current content unit, and pi indicates       represent this path from the root section to the cur-
the section context in which the content should be          rent section as the scope path pi (Figure 2(b)).
interpreted. Each content unit of document D (text,             To this end, we parse the section structure in a
table, footnote) is represented as a knowledge unit         rule-based manner using the document numbering
Ui together with its corresponding scope path:              system and title patterns, and automatically identify
                                                            each section as a section concept in the ontology.
    D = {U1 , U2 , . . . , UN },   Ui = (pi , xi ),   (2)   This process is designed to extend in the same way
                                                            to deeper subsection structures.
where pi is the scope path of the i-th content
                                                            Scope-grounded Knowledge Unit Construction
unit, and xi denotes the actual content of that unit.
                                                            As defined in Section 3.1, each knowledge unit
This representation keeps document content and its
                                                            contains both a content unit and its corresponding
structural context from being separated.
                                                            scope path. In this stage, we combine the actual
   In addition, we represent rules in text and tables
                                                            content xi under each section (text, table, footnote)
as condition–consequence structures. Each rule is
                                                            with its scope path pi to construct a knowledge unit
                                                       33284
```

<!-- page 4 -->

```
(a) Section-grounded Ontology Modeling                             (b) Rule-aware Triplet Extraction                                             (c) Ontology-based KG Construction

                                       root section concept




                                                                                                                                                   Text, Context, Struct
                                                                                                                                                                                                              [HAS_CHILD]
                                                                    𝒑𝒊 : Notch Toughness Testing → Alternative Toughness Tests                                                                     Entity
     API 2W




                                                                                                                                                                    Embedding


                                                                                                                                                                                HDBSCAN
                                                                                                                                                                                                 Dictionary
                                                                         → Different CVN Values
                                                                                                                                                                                                                            [HAS_CHILD]
  7 Notch Toughness Testing                                   𝑼𝒊    𝒙𝒊 : Impact tests may be made at temperatures lower than those                                                                Relation
                                                                         specified in Table 4 and other than those specified in Table                                                            Dictionary

                                                                         C.1. The testing temperature shall be specified by the
  7.4 Alternative Toughness Tests                                        purchaser and agreed to by the material manufacturer.                                                                                              [HAS_CHILD]

                                                                                                                                                                                          ① Normalization
  7.4.2 Different CVN Values                                                               Large Language Models
                                                                                                                                                                                                                             [MENTION]


  Impact tests may be made at                                        'subj': 'Impact tests', 'obj': 'temperatures lower than those specified in
                                                                                                                                                  𝑻𝒅𝒖𝒑
  temperatures lower than those                                      Table 4', 'edge': 'has_condition_AND’,
  specified in Table 4 and other                                     'subj': 'Impact tests', 'obj': 'temperatures other than those specified in
                                       Document     Section          Table C.1', 'edge': 'has_condition_AND’,
  than those specified in Table C.1.
  The testing temperature shall be     Subsection   Subsubsection    'subj': 'testing temperature', 'obj': 'purchaser', 'edge': 'specified_by’,                                           𝑻𝒊𝒏𝒗
                                                                     'subj': 'testing temperature', 'obj': 'material manufacturer', 'edge':             𝑻𝒔𝒆𝒍𝒇
  …                                    Text/Table                                                                                                                                           ② Pruning
                                                                     'available_by_agreement’, …




Figure 2: Ontology-based KG Pipeline. (a) Section-grounded Ontology Modeling organizes the document into a
section-based ontology structure. (b) Rule-aware Triplet Extraction uses an LLM to extract condition–consequence-
based triplets from text and tables. (c) Ontology-based KG Construction integrates the extracted triplets with the
ontology structure and refines the resulting graph through synonym-dictionary-based normalization and pruning.


Ui . This preserves the content unit and its struc-                                                            Algorithm 1 Triplet Extraction from Conditional
tural context together, preventing them from being                                                             Rules
separated within the document representation. For                                                                 1: Input: Content xi from a knowledge unit Ui
                                                                                                                  2: Output: Triplet set T
example, in Figure 2 (a), a sentence under 7.4.2                                                                  3: Initialize an empty triplet set T
                                                                                                                  4: Create a case node c
Different CVN Values is stored as a knowledge                                                                     5: Parse xi into a condition structure C and a consequence structure R
unit together with its scope path. As a result, even                                                              6: T ← T ∪ M CT (c, has_condition, C)
                                                                                                                  7: T ← T ∪ M CT (c, has_consequence, R)
identical terms or numerical values are treated as                                                                8: ▷ M CT denotes ModelConditionalTriplets
                                                                                                                  9: return T
different rule units when they belong to different
scope paths, and this contextual scope is preserved                                                             10: Procedure M CT (p, rel, S)
                                                                                                                11: Initialize an empty triplet set TS
through the subsequent triplet extraction stage.                                                                12: if S contains only one condition or consequence then
                                                                                                                13:      TS ← TS ∪ ⟨p, rel, S⟩
                                                                                                                14: else if all items in S are combined using the same logical operator then
3.3 Rule-aware Triplet Extraction                                                                               15:      op ← shared operator of S
                                                                                                                16:      TS ← TS ∪ ⟨p, rel_op, S⟩
In this stage, we interpret the content xi of each                                                              17: else
                                                                                                                18:      Separate S into grouped parts and remaining parts
knowledge unit Ui = (pi , xi ) as a condition–                                                                  19:      op ← logical operator connecting these parts
consequence rule and convert it into rule-aware                                                                 20:      for each grouped part G do
                                                                                                                21:          ▷ Introduce a logic_group node for grouped substructures
triplets.                                                                                                       22:          Create a logic_group node g
                                                                                                                23:          TS ← TS ∪ ⟨p, rel_op, g⟩
                                                                                                                24:          TS ← TS ∪ M CT (g, rel, G)
Textual Condition–Consequence Modeling                                                                          25:      end for
Textual rules in industrial standard documents                                                                  26:      for each remaining part e do
                                                                                                                27:          TS ← TS ∪ ⟨p, rel_op, e⟩
typically describe requirements that apply when                                                                 28:      end for
                                                                                                                29: end if
specific conditions are satisfied. We represent                                                                 30: return TS
each such rule as a case node and connect the
corresponding conditions and consequences to
it. When a condition contains both AND and OR                                                                  LLM-based Triplet Extraction with Rule
structures, such as A ∧ (B ∨ C), we introduce                                                                  Schema We formulate the rule representation
a logic_group node to preserve the order of                                                                    defined above as a prompt P and provide it to
logical composition. In this sense, logic_group                                                                the LLM. The prompt includes the condition–
serves the structural role of parentheses in a logical                                                         consequence structure, rules for generating case
expression. Algorithm 1 shows how the content xi                                                               and logic_group nodes, relation naming rules,
of a knowledge unit is decomposed into a condition                                                             unit normalization rules, and few-shot examples.
structure C and a consequence structure R, and                                                                 Thus, the LLM interprets the text and tables in
recursively connected to a case node. Figure 3 il-                                                             industrial standard documents as rule units and ex-
lustrates how the condition–consequence structure                                                              tracts consistent triplets. The prompt used in this
extracted through this process is represented in the                                                           study is provided in Appendix J.
ontology around case and logic_group nodes.                                                                       For each knowledge unit Ui = (pi , xi ), we ex-
                                                                                                               tract a triplet set Ti = fext (P, Ui ) and obtain the
                                                                                                               full triplet set extracted from the document as in

                                                                                                   33285
```

<!-- page 5 -->

```
(a) Specification Table Example                (c) Constructed Knowledge Graph                                      nary, considering string similarity, contextual infor-
                 Permitted Variations Over
                 Specified Width (mm) for
                                                                                     case1
                                                                                                                     mation, graph structure, and the subject–object type
                Thickness (mm) or Equivalent          has_condition_
  Specified
   Width,
    mm
                     Weights (kg/m²)
                                                  200mm
                                                          AND
                                                                                              has_consequence
                                                                                 has_condition_
                                                                                     AND
                                                                                                      width_
                                                                                                                     distribution of relations. Pruning conservatively re-
                                                                        logic_                      permitted_
                To 5, excl

                To 70, excl
                               5 to 10, excl

                              70 to 100, excl
                                                  < width
                                                 < 500mm
                                                                        group1                      variation =
                                                                                                       3mm           moves only low-information structures, such as
                                                                                 has_condition_
  Over 200
   to 500
                    3               4
                                                  has_condition_
                                                       OR
                                                                                      OR
                                                                                                                     self-loops, duplicate triplets, and clearly redundant
                                                                               weights
                                                                                                                     reciprocal edges. This stage does not generate new
                                                            thickness
  500 to 800        5               6                         < 5mm          < 70kg/m²
                                                Condition      excl             excl              Consequence
 800 and over       7               8                                                             part
                                                                                                                     rules; rather, it is a post-processing step for improv-
                                                part


 (b) Triplet Extraction Result
 (case1, has_condition_AND, 200 mm < width < 500 mm)                                                                 ing the representational consistency and structural
 (case1, has_condition_AND, logic_group1)
 (logic_group1, has_condition_OR, thickness < 5 mm)                                                                  stability of the constructed Ontology-based KG.
 (logic_group1, has_condition_OR, weights < 70 kg/m2)
 (case1, has_consequence, width_permitted_variation = 3 mm)                                                          Detailed procedures are provided in Appendix E.

Figure 3: Table-to-rule transformation example. (a) In a                                                             4        Experiments
table from an industrial standard document, a cell is in-
terpreted as a rule that applies under the corresponding                                                             The goal of our experiments is to evaluate how
row and column conditions. (b) The selected cell is con-                                                             effectively the proposed Ontology-based KG cap-
verted into condition–consequence triplets using case                                                                tures the section structure and rule-based knowl-
and logic_group nodes. (c) The extracted triplets are                                                                edge of industrial standard documents. To this
organized into a graph that preserves both the condition                                                             end, we construct Ontology-based KGs and the
part and the consequence part.                                                                                       IndusSpec-QA dataset from three real-world indus-
                                                                                                                     trial standard documents, and evaluate Ontology-
Eq. 3.                                                                                                               based KG-RAG against various RAG and LLM
   This set is used in the next stage to construct                                                                   baselines.
the final Ontology-based KG by connecting each
                                                                                                                     4.1       Experimental Setup
triplet to its corresponding scope path.
                                                                                                                     Datasets To evaluate the effectiveness of the pro-
3.4 Ontology-based KG Construction                                                                                   posed method across different document structures
In this stage, we construct the final Ontology-based                                                                 and rule types, we use three industrial standard doc-
KG by connecting each knowledge unit’s scope                                                                         uments. Each document is a real-world standard
path pi with the triplet set Ti extracted from it.                                                                   used in industrial practice and has distinct char-
                                                                                                                     acteristics in terms of length, table structure, and
Graph Integration Schema The final graph con-                                                                        conditional complexity.
sists of three types of nodes: (i) section concepts,
which represent the section structure, (ii) case and                                                                  • ASTM A578/A578M1 is a short and rule-
logic_group nodes, which represent condition–                                                                           centric document, containing many sentence-
consequence structures, and (iii) entity/value nodes,                                                                   based rules, which makes it suitable for evaluat-
which represent domain knowledge such as mate-                                                                          ing basic rule QA.
rial names, test conditions, technical terms, and nu-                                                                 • API 2W2 contains many table-based rules, mak-
merical values. Hierarchical relations between sec-                                                                     ing it challenging for table reasoning.
tion concepts are connected by the [has_child]                                                                        • ASTM A6/A6M3 is the largest document and
relation, while each rule and entity/value node is                                                                      includes exception clauses, multi-hop condi-
connected to the last section in the scope path                                                                         tions, and large tables, making it suitable for
of its corresponding knowledge unit through the                                                                         evaluating complex reasoning.
[mention] relation. This allows identical terms or
numerical values to be distinguished as different                                                                    Based on these three documents, we apply the pro-
rules when they appear under different section con-                                                                  posed method to construct Ontology-based KGs
cepts.                                                                                                               as shown in Table 1. To validate the effective-
                                                                                                                     ness of the KG, we also construct a QA dataset,
KG Normalization and Pruning After graph                                                                             IndusSpec-QA (See Table 2). Each question is de-
construction, we perform normalization and prun-                                                                     signed based on the knowledge unit Ui = (pi , xi )
ing to reduce representational redundancy and im-                                                                         1
                                                                                                                          https://standards.globalspec.com/std/4055316/
prove structural consistency. Normalization inte-                                                                    astm-a578-a578m-17
grates semantically equivalent entities and relations                                                                   2
                                                                                                                          https://standards.globalspec.com/std/921032/
into canonical forms based on a synonym dictio-                                                                      api-spec-2w
                                                                                                                        3
                                                                                                                          https://store.astm.org/a0006_a0006m-14.html

                                                                                                                  33286
```

<!-- page 6 -->

```
Table 1: Statistics of the KG constructed from three       posed rule-aware triplet extraction. For this set-
industrial standards.                                      ting, we use MindMap (Wen et al., 2024) and
                A578/A578M     API_2W     A6/A6M           KG-Retriever (Chen et al., 2025). Finally, (6)
    Nodes           606         1320       10976           Ontology-based KG-RAG uses the Ontology-based
    Relations        52          121        216            KG proposed in this study, and is implemented by
    Triplets       1986         5128       53508
                                                           extending MindMap and KG-Retriever to fit the
Table 2: IndusSpec-QA dataset statistics. The dataset is   ontology structure. In the main comparison, we
constructed from three industrial standard documents       use GPT-5-mini4 for ontology construction, KG
and comprises three types of QA—rule-based, multi-         construction, and response generation, and report
hop, and table-based—derived from the original texts.      additional backbone results as supplementary com-
                                                           parisons. Detailed implementations of each base-
                A578/A578M      API_2W     A6/A6M
   Rule             414           179        200           line are summarized in Appendix C.
   Multi-hop        79            86         63
   Table             8            119        400           Evaluation Metrics To evaluate the quality of
   Total            501           384        663           model responses, we used F1, BERTScore, BLEU,
                                                           and ROUGE. F1 measures token-level overlap be-
defined in Section 3.1, and its evidence scope is          tween the predicted answer and the gold answer,
determined by jointly considering the scope path pi        BERTScore measures semantic similarity, while
and content xi . Question drafts are generated using       BLEU and ROUGE evaluate n-gram and phrase-
an LLM and then finalized through domain expert            level textual consistency. Detailed descriptions are
validation. Details of the data generation and val-        provided in Appendix B.
idation process are provided in Appendix A. The            4.2     Main Results
final dataset consists of three types: Rule refers to
                                                           Table 3 presents the results comparing the proposed
questions based on a single condition or sentence,
                                                           Ontology-based KG-RAG with various LLM and
Multi-hop refers to questions that require com-
                                                           RAG baselines on three industrial standard docu-
bining multiple sections or conditions, and Table
                                                           ments. The main observations from this experiment
refers to questions that require jointly interpreting
                                                           are as follows.
row/column conditions and cell values.
                                                           Ontology-based KG-RAG achieves the highest
Baselines The purpose of our baseline compari-
                                                           performance on all datasets. On A578/A578M,
son is not to compete with the latest RAG methods
                                                           Ontology-based KG-Retriever achieves the best
in terms of raw performance, but to verify whether
                                                           performance with an F1 score of 0.722, while on
the proposed Ontology-based KG is effective as a
                                                           API_2W and A6/A6M, Ontology-based MindMap
knowledge representation for industrial standard
                                                           achieves the highest performance with F1 scores
documents. To this end, we organize the baselines
                                                           of 0.564 and 0.543, respectively. This shows that
according to the form of knowledge they use.
                                                           the proposed method can be consistently applied
   (1) LLM-only generates an answer using only
                                                           not only to rule-centric documents, but also to doc-
the query, without using any external document
                                                           uments with many tables and exception clauses.
or retrieval result. (2) LLM w/full doc provides
the full document together with the query in the           LLM w/full doc shows limitations. The
LLM context, allowing the model to directly re-            GPT-5-mini-based LLM w/full doc achieves an
fer to the document content without retrieval. (3)         average F1 score of 0.340, which is substantially
Text-only RAG is a text chunk-based retrieval              lower than Ontology-based KG-RAG (0.557). This
method, for which we use BM25 (Robertson and               indicates that long-context input alone is insuffi-
Zaragoza, 2009) and Ada-002 (OpenAI, 2022). (4)            cient to reliably distinguish section-specific scopes
Document-to-Graph RAG refers to graph-based                and condition combinations. The performance
RAG methods that convert documents into graph              degradation is particularly noticeable on A6/A6M,
structures, for which we use GraphRAG (Edge                the longest document.
et al., 2025), LightRAG (Guo et al., 2024), and
HippoRAG2 (Gutiérrez et al., 2025). (5) KG-based           Document-to-Graph RAG shows that convert-
RAG uses a general KG constructed without on-              ing documents into graphs alone is insufficient.
tology, where the KG is built only with the pro-              4
                                                                  gpt-5-mini-2025-08-07.

                                                      33287
```

<!-- page 7 -->

```
Table 3: Performance comparison across datasets on three industrial standard documents. Scores are weighted
averages over Rule, Table, and Multi-hop QA tasks, computed according to the data proportions. Best and
second-best results are shown in bold and underlined, respectively.
                                                   A578/A578M                    API_2W                      A6/A6M
 Type             Method
                                                      F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE
                  GPT-5-mini                         0.000 0.796   0.000 0.003 0.000 0.794 0.000 0.001 0.000 0.789 0.000 0.000
 LLM-only         gemini-2.0-flash                   0.000 0.802   0.000 0.004 0.000 0.797 0.000 0.002 0.003 0.790 0.002 0.003
                  DeepSeek-v3.1                      0.043 0.817   0.016 0.049 0.040 0.809 0.018 0.046 0.036 0.800 0.016 0.039
                  GPT-5-mini                         0.372 0.880   0.183 0.438 0.376 0.884 0.159 0.494 0.273 0.866 0.123 0.362
 LLM w/full doc   gemini-2.0-flash                   0.372 0.880   0.183 0.439 0.215 0.840 0.105 0.240 0.095 0.808 0.044 0.108
                  DeepSeek-v3.1                      0.310 0.870   0.161 0.376 0.314 0.867 0.131 0.384 0.149 0.824 0.082 0.178
                  BM25+Qwen1.5-14B                   0.306 0.876   0.129 0.381 0.306 0.881 0.124 0.431 0.154 0.837 0.054 0.208
                  BM25+Mistral-7B                    0.279 0.865   0.118 0.346 0.242 0.859 0.112 0.300 0.128 0.837 0.050 0.183
                  BM25+GPT-5-mini                    0.348 0.875   0.174 0.411 0.290 0.860 0.128 0.352 0.170 0.832 0.075 0.198
                  BM25+gemini-2.0-flash              0.340 0.876   0.184 0.405 0.291 0.859 0.137 0.350 0.159 0.825 0.076 0.184
 Text-only RAG
                  Dense+Qwen1.5-14B                  0.264 0.870   0.104 0.322 0.372 0.891 0.134 0.475 0.179 0.852 0.067 0.223
                  Dense+Mistral-7B                   0.255 0.859   0.100 0.318 0.277 0.864 0.112 0.348 0.152 0.840 0.059 0.223
                  Dense+GPT-5-mini                   0.316 0.869   0.154 0.376 0.365 0.878 0.155 0.459 0.161 0.829 0.074 0.200
                  Dense+gemini-2.0-flash             0.309 0.870   0.167 0.359 0.348 0.875 0.164 0.471 0.167 0.825 0.077 0.203
                  GraphRAG (Edge et al., 2025)       0.410 0.850   0.188 0.413 0.416 0.841 0.171 0.415 0.252 0.826 0.121 0.257
 Document-to-
                  LightRAG (Guo et al., 2024)        0.288 0.773   0.112 0.293 0.340 0.867 0.128 0.339 0.163 0.679 0.056 0.169
 Graph RAG
                  HippoRAG2 (Gutiérrez et al., 2025) 0.280 0.814   0.115 0.421 0.203 0.789 0.077 0.359 0.195 0.788 0.054 0.390
                  MindMap (Wen et al., 2024)         0.601 0.924   0.362 0.607 0.413 0.892 0.278 0.447 0.339 0.873 0.182 0.352
 KG-based RAG
                  KG-Retriever (Chen et al., 2025) 0.706   0.945   0.449 0.711 0.435 0.891 0.290 0.449 0.271 0.848 0.171 0.275
 Ontology-based   Ontology-based MindMap             0.719 0.951   0.460 0.725 0.564 0.923 0.345 0.602 0.543 0.911 0.370 0.575
 KG-RAG           Ontology-based KG-Retriever        0.722 0.948   0.464 0.730 0.472 0.905 0.325 0.512 0.322 0.860 0.205 0.330




GraphRAG, LightRAG, and HippoRAG2 take raw                       triplet structures are effective for representing rules
documents as input and construct their own graph                 in industrial standard documents.
or memory structures. In our experiments, this cate-
                                                                 Ontology provides additional performance
gory achieves an average F1 score of 0.283, which
                                                                 gains. Ontology-based KG-RAG uses an
is slightly higher than Text-only RAG (0.257),
                                                                 Ontology-based KG that integrates section struc-
but still lower than KG-based RAG (0.461) and
                                                                 ture into the rule-aware KG, and is implemented
Ontology-based KG-RAG (0.557). This is because
                                                                 by extending MindMap and KG-Retriever in an
simply converting documents into graph form can-
                                                                 ontology-aware manner. As a result, the average
not sufficiently preserve the section structure and
                                                                 F1 improves from 0.461 for KG-based RAG to
condition–consequence-based rule units that are
                                                                 0.557 for Ontology-based KG-RAG. This can be
important in industrial standard documents. In par-
                                                                 interpreted as the effect of the ontology-based KG
ticular, for table-based rules, the correspondence
                                                                 construction method, which connects rules and
between row/column conditions and cell values
                                                                 entities to their corresponding section concepts
must be maintained as a single rule unit, while
                                                                 through section structure and thereby better pre-
Multi-hop questions require distinguishing scopes
                                                                 serves the scope of rule application and condition
across different sections. However, Document-to-
                                                                 structure.
Graph RAG does not model these structures with
explicit rule nodes and scope paths; therefore, even             4.3    Ablation Study
when it partially captures relevant evidence, it has
                                                                 4.3.1 Consistent Gains Across QA Types
limitations in consistently maintaining the scope of
rule application and condition composition. This                 Figure 4 shows the F1 performance com-
suggests that a knowledge representation incorpo-                parison by QA type. Using representative
rating both section structure and rule-aware triplets            settings for each baseline category (LLM-
is more important than simple graph transforma-                  only/LLM w/full doc: GPT-5-mini, Text-only
tion.                                                            RAG: Dense+GPT-5-mini, Document-to-Graph
                                                                 RAG: GraphRAG, KG-based RAG: MindMap,
Rule-aware KG leads to performance improve-                      and Ontology-based KG-RAG: Ontology-based
ments. MindMap and KG-Retriever use a gen-                       MindMap), Ontology-based KG-RAG achieves the
eral KG constructed with the proposed rule-                      highest performance across all Rule, Multi-hop,
aware triplet extraction and achieve an average                  and Table types. In particular, compared with KG-
F1 score of 0.461. This is higher than Text-only                 based RAG, it improves by 11.1% on Rule (0.601
RAG, Document-to-Graph RAG, and LLM w/full                       → 0.668), 11.3% on Multi-hop (0.515 → 0.573),
doc, suggesting that condition–consequence-based                 and 120.2% on Table (0.287 → 0.632). These re-
                                                            33288
```

<!-- page 8 -->

```
Table 4: Case study on retrieval behavior for a scope-sensitive calibration-hole query. This example shows that even
when similar thickness conditions are retrieved, preserving the correct section and table scope is necessary to avoid
selecting a competing rule.
Question                                   What is the required hole diameter for ultrasonic examination of plates with a thickness greater than 225 mm
                                           and up to 300 mm?
Gold                                       22 mm (Table S8.1)

Approach                                                               Retrieved Evidence                                                                                                                                   Output

Text-only RAG                                                          Directly retrieved the matching Table S8.1 row for 225 mm < plate thickness ≤ 300 mm and its                                                         22 mm
                                                                       corresponding hole diameter.
                                                                                                                                                                                                                      200 to 250, excl; 250
Document-to-Graph RAG                                                  Retrieved only a summary-level normalized thickness range, without preserving the exact table row and                                              to 300, excl
                                                                       associated hole-diameter value.
KG-based RAG                                                           Retrieved the correct thickness condition, but mixed it with a competing ESR/VAR rule from Section S9.                                               10 mm
Ontology-based KG-RAG                                                  Resolved the query to the flat-bottom-hole calibration context in Section S8 and matched the target                                                  22 mm
                                                                       condition with its corresponding consequence.



                //0RQO\                                               //0ZIXOOGRF                 7H[WRQO\5$*                           In contrast, when using only + Ontology, the
                'RFXPHQWWR*UDSK5$*                     .*%DVHG5$*                       2QWRORJ\EDVHG.*5$*
                                                                                                                                                                                F1 score is 0.421, indicating that section structure
                                               
                                                                                                 
                                                                                                                                                                      alone cannot provide sufficient content knowledge.
                                                                                             
                                                                                                                                            However, + Ontology + KG achieves the highest
                                                         
                                                                                                                                                                                F1 score of 0.612, showing an additional improve-
)




                                                                                                                                               
       
                                                                                                                          
                                                                                                                                                                      ment over + KG (+3.6%). This demonstrates that
       
                                                                                                                                            section structure further improves performance by
                                5XOH                                0XOWLKRS                                          7DEOH
                                                                                                                                                                                complementing the rule-aware KG with the scope
Figure 4: F1 performance comparison by QA data                                                                                                                                  of rule application and structural context.
type. We compare the average F1 scores across Rule,
Multi-hop, and Table question types on three indus-
                                                                                                                                                                                4.4   Case Study
trial standard documents.                                                                                                                                                       Table 4 compares the retrieval results of differ-
                                                                                                                                                                                ent RAG settings for the same scope-sensitive
Table 5: Ablation study on API_2W rule data. + On-                                                                                                                              calibration-hole query. Text-only RAG searches
tology uses section structure only, + KG uses the rule-                                                                                                                         for relevant information over a relatively broad
aware KG without section structure, and + Ontology +
KG corresponds to the final Ontology-based KG.
                                                                                                                                                                                evidence space based on lexical similarity, with-
                                                                                                                                                                                out an explicit scope constraint. In this case, be-
                                                         F1                         BERTScore                                BLEU                        ROUGE                  cause the query has a strong surface-level match
   LLM w/full doc                                       0.447                         0.883                                  0.218                        0.510
   + Ontology                                           0.421                         0.879                                  0.206                        0.482                 with the target row in Table S8.1, it retrieves the
   + KG                                                 0.591                         0.926                                  0.403                        0.612                 correct evidence and returns the correct answer,
   + Ontology + KG                                      0.612                         0.933                                  0.434                        0.638
                                                                                                                                                                                “22 mm,” although the retrieval process itself is
                                                                                                                                                                                not constrained by the corresponding section or ta-
sults suggest that the Ontology-based KG, which                                                                                                                                 ble scope. Document-to-Graph RAG captures only
jointly preserves section structure and condition–                                                                                                                              summary-level representations of nearby thickness
consequence structure, is particularly effective for                                                                                                                            ranges and fails to recover the exact table row and
table-based condition interpretation and multi-hop                                                                                                                              its associated hole-diameter value. KG-based RAG
reasoning. Detailed results are provided in Ap-                                                                                                                                 retrieves the correct thickness condition, but also
pendix Tables 8, 9, and 10.                                                                                                                                                     brings in a competing rule from Section S9, causing
                                                                                                                                                                                scope mixing and leading to the incorrect answer,
4.3.2 Effect of Ontology and KG Integration                                                                                                                                     “10 mm.” In contrast, Ontology-based KG-RAG
Table 5 analyzes the effects of the section con-                                                                                                                                first grounds the query in the flat-bottom-hole cali-
cept-based ontology and the rule-aware KG on                                                                                                                                    bration context of Section S8, structurally narrow-
performance. The results show that + KG im-                                                                                                                                     ing the retrieval space, and then matches the tar-
proves F1 from 0.447 to 0.591 compared with LLM                                                                                                                                 get condition with its corresponding consequence
w/full doc (+32.2%). This suggests that condition–                                                                                                                              within that scope to return the correct answer, “22
consequence-based triplet structures are effective                                                                                                                              mm.” This case shows that lexical retrieval can
for representing rules in industrial standard docu-                                                                                                                             still succeed when there is a strong surface-level
ments.                                                                                                                                                                          match, whereas explicit scope-aware retrieval can
                                                                                                                                                                             33289
```

<!-- page 9 -->

```
structurally narrow the evidence search space and      Ethical statement
reduce confusion among similar rules appearing in
                                                       This study proposes an automated system for ques-
different document contexts.
                                                       tion answering over industrial standard documents.
5   Conclusion                                         To comply with research ethics, we considered the
                                                       following aspects. First, regarding data use and
This study proposes an Ontology-based KG con-          copyright, the industrial standard documents used
struction method that combines ontology construc-      in our experiments were utilized only for academic
tion from section structure with rule-aware triplet    research purposes, and we did not redistribute the
extraction to effectively represent industrial stan-   original data or make commercial use of it. Sec-
dard documents containing complex conditional          ond, we considered safety and potential misuse.
statements and table-based rules. The proposed         Although the proposed model shows high accuracy,
method jointly preserves the section scope in which    decision-making in industrial settings is directly
each rule should be interpreted and the condition–     related to safety; therefore, model outputs should
consequence structure within a single graph. Ex-       not be blindly trusted without expert review. Our
perimental results show that the proposed method       system is designed as a tool to assist engineers in
outperforms existing approaches overall, with par-     decision-making, and we explicitly acknowledge
ticularly large gains on table-based rule and multi-   that potential errors caused by hallucination cannot
hop questions. These results demonstrate that an       be completely ruled out.
Ontology-based KG that jointly preserves section
structure and condition–consequence structure is       Acknowledgments
an effective knowledge representation for industrial
                                                       We thank the researchers at The MiracleSoft for
standard document QA. This approach can serve
                                                       their support in data provision and preprocessing
as a foundation for future industrial-domain RAG
                                                       through our industry–academia collaboration. This
and decision-support systems.
                                                       work was supported by the Institute of Informa-
Limitations                                            tion & Communications Technology Planning &
                                                       Evaluation (IITP) grant funded by the Korea gov-
Our approach is designed to stabilize LLM-based        ernment (MSIT) (No. RS-2020-II201373, Artificial
reasoning over documents that contain explicit         Intelligence Graduate School Program (Hanyang
structural information, such as section structures,    University)), and by the Korea Institute of Energy
conditional statements, and tables. Therefore, its     Technology Evaluation and Planning (KETEP) and
direct extension to unstructured text environments     the Ministry of Climate, Energy & Environment
with limited structural cues may be limited. How-      (MCEE) of the Republic of Korea (No. RS-2026-
ever, the proposed framework is not restricted to      25530097).
industrial standard documents and can be applied to
various rule-centric documents with clear structural
units, such as technical manuals, legal and contrac-   References
tual documents, and policy documents. In addi-         M.M. Ashburner, C.A.C. Ball, Judith Blake, David
tion, the proposed Textual Condition–Consequence         Botstein, Heather Butler, J.M.J. Cherry, Allan Pe-
Modeling provides a general way to decompose             ter Davis, Kara Dolinski, Selina Dwight, Janan Ep-
                                                         pig, Midori Harris, D.P. Hill, Laurie Issel-Tarver,
nested conditions and multiple exception rules
                                                         A Kasarskis, Suzanna Lewis, John Matese, J.E.
into logical units, making it applicable to docu-        Richardson, M Ringwald, and G.M. Rubin. 2000.
ments from diverse domains that contain complex          Gene ontology: tool for the unification of biology.
rule structures. Meanwhile, our approach relies on       the gene ontology consortium. Nat Genet, 25:25–29.
LLM-based knowledge extraction and is therefore        Mikhail Belkin and Partha Niyogi. 2001. Laplacian
affected by model stability. In future work, we plan     eigenmaps and spectral techniques for embedding
to reduce dependence on external LLMs and im-            and clustering. In Proceedings of the 15th Interna-
prove reliability and reproducibility by training        tional Conference on Neural Information Process-
                                                         ing Systems: Natural and Synthetic, NIPS’01, page
domain-specific local models using the extracted         585–591, Cambridge, MA, USA. MIT Press.
ontology and rule patterns.
                                                       Nils Wakan Boecking, Parastou Azari Gargari, Sarah
                                                         Reichel, Sven Hoffmann, Tobias Richter, and Volker
                                                         Wulf. 2025. Chat with standards: An assistant for
                                                  33290
```

<!-- page 10 -->

```
the provision of normative knowledge for practical       Zarina Kabzhan, Alexandr Shakhnovich, Sergey Gor-
  use in welding. In Proceedings of the 2025 ACM             shkov, Yussuf Yemenov, Fedor Gorshkov, and Nazym
  Designing Interactive Systems Conference, DIS ’25,         Shogelova. 2025. Semantic and ontology-based anal-
  page 2171–2188, New York, NY, USA. Association             ysis of regulatory documents for construction indus-
  for Computing Machinery.                                   try digitalization. Frontiers in Built Environment,
                                                             11:1575913.
Weijie Chen, Ting Bai, Jinbo Su, Jian Luan, Wei Liu,
 and Chuan Shi. 2025. Kg-retriever: Efficient knowl-       Andy Lo, Albert Q. Jiang, Wenda Li, and Mateja Jam-
 edge indexing for retrieval-augmented large language        nik. 2024. End-to-end ontology learning with large
 models. Preprint, arXiv:2412.05547.                         language models. In Advances in Neural Information
                                                             Processing Systems, volume 37, pages 87184–87225.
Alexandru Constantin, Silvio Peroni, Steve Pettifer,         Curran Associates, Inc.
  David Shotton, and Fabio Vitali. 2016. The docu-
  ment components ontology (doco). Semantic Web,           Colin Maudry. The dita rdf project.         https://
  7(2):167–181.                                              colinmaudry.github.io/dita-rdf/.          Accessed:
                                                             2026-05-26.
Darren Edge, Ha Trinh, Newman Cheng, Joshua
  Bradley, Alex Chao, Apurva Mody, Steven Truitt,          Leland McInnes, John Healy, and Steve Astels. 2017.
  Dasha Metropolitansky, Robert Osazuwa Ness, and            hdbscan: Hierarchical density based clustering. Jour-
  Jonathan Larson. 2025. From local to global: A             nal of Open Source Software, 2(11):205.
  graph rag approach to query-focused summarization.
  Preprint, arXiv:2404.16130.                              George A. Miller. 1995. Wordnet: a lexical database for
                                                             english. Commun. ACM, 38(11):39–41.
Oren Etzioni, Michael Cafarella, Doug Downey, Stanley
                                                           OpenAI. 2022.     New and improved embed-
  Kok, Ana-Maria Popescu, Tal Shaked, Stephen Soder-
                                                             ding model.      https://openai.com/index/
  land, Daniel S. Weld, and Alexander Yates. 2004.
                                                             new-and-improved-embedding-model/.
  Web-scale information extraction in knowitall: (pre-
  liminary results). In Proceedings of the 13th Interna-   Nils Reimers and Iryna Gurevych. 2019. Sentence-bert:
  tional Conference on World Wide Web, WWW ’04,              Sentence embeddings using siamese bert-networks.
  page 100–110, New York, NY, USA. Association for           Preprint, arXiv:1908.10084.
  Computing Machinery.
                                                           Stephen Robertson and Hugo Zaragoza. 2009. The prob-
Maurice Funk, Simon Hosemann, Jean Christoph                  abilistic relevance framework: Bm25 and beyond.
 Jung, and Carsten Lutz. 2023. Towards ontol-                Foundations and Trends® in Information Retrieval,
 ogy construction with language models. Preprint,             3(4):333–389.
 arXiv:2309.09898.
                                                           Nilay Tufek. 2023. Semantic information extraction
Johannes Gasteiger, Aleksandar Bojchevski, and               from multi-modal technical document. In 2023 18th
  Stephan Günnemann. 2022. Predict then propagate:           Iberian Conference on Information Systems and Tech-
  Graph neural networks meet personalized pagerank.          nologies (CISTI), pages 1–4.
  Preprint, arXiv:1810.05997.
                                                           Qingwang Wang, Chaohui Li, Yi Liu, Qiubai Zhu, Jian
Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao          Song, and Tao Shen. 2025. An adaptive framework
   Huang. 2024. Lightrag: Simple and fast retrieval-         embedded with llm for knowledge graph construction.
   augmented generation.                                     IEEE Transactions on Multimedia, 27:2912–2923.
Bernal Jiménez Gutiérrez, Yiheng Shu, Weijian Qi,          Zhepei Wei, Jianlin Su, Yue Wang, Yuan Tian, and
  Sizhe Zhou, and Yu Su. 2025. From RAG to memory:           Yi Chang. 2020. A novel cascade binary tagging
  Non-parametric continual learning for large language       framework for relational triple extraction. In Pro-
  models. In Proceedings of the 42nd International           ceedings of the 58th Annual Meeting of the Associa-
  Conference on Machine Learning, volume 267 of              tion for Computational Linguistics, pages 1476–1488,
  Proceedings of Machine Learning Research, pages            Online. Association for Computational Linguistics.
  21497–21515. PMLR.
                                                           Yilin Wen, Zifeng Wang, and Jimeng Sun. 2024.
Yuelin Hu, Futai Zou, Jiajia Han, Xin Sun, and Yilei         MindMap: Knowledge graph prompting sparks graph
  Wang. 2024. Llm-tikg: Threat intelligence knowl-           of thoughts in large language models. In Proceedings
  edge graph construction utilizing large language           of the 62nd Annual Meeting of the Association for
  model. Computers & Security, 145:103999.                   Computational Linguistics (Volume 1: Long Papers),
                                                             pages 10370–10388, Bangkok, Thailand. Association
Pere-Lluís Huguet Cabot and Roberto Navigli. 2021.           for Computational Linguistics.
  REBEL: Relation extraction by end-to-end language
  generation. In Findings of the Association for Com-      Alexander Yates, Michele Banko, Matthew Broadhead,
  putational Linguistics: EMNLP 2021, pages 2370–            Michael Cafarella, Oren Etzioni, and Stephen Soder-
  2381, Punta Cana, Dominican Republic. Association          land. 2007. TextRunner: Open information extrac-
  for Computational Linguistics.                             tion on the web. In Proceedings of Human Lan-
                                                             guage Technologies: The Annual Conference of the
                                                      33291
```

<!-- page 11 -->

```
North American Chapter of the Association for Com-
  putational Linguistics (NAACL-HLT), pages 25–26,
  Rochester, New York, USA. Association for Compu-
  tational Linguistics.
Bowen Zhang and Harold Soh. 2024. Extract, define,
  canonicalize: An LLM-based framework for knowl-
  edge graph construction. In Proceedings of the 2024
  Conference on Empirical Methods in Natural Lan-
  guage Processing, pages 9820–9836, Miami, Florida,
  USA. Association for Computational Linguistics.




                                                   33292
```

<!-- page 12 -->

```
A    Dataset Details                                    ing the location of the evidence within the page,
                                                        and context_text containing the supporting text
This appendix describes the construction process,
                                                        span. These fields allow each QA instance to be
expert validation procedure, and provenance in-
                                                        traced back to the corresponding evidence span in
formation of IndusSpec-QA. IndusSpec-QA is
                                                        the original industrial standard document. Figure 5
constructed from three industrial standard docu-
                                                        shows an example dataset instance together with
ments (ASTM A578/A578M, API_2W, and ASTM
                                                        its provenance metadata.
A6/A6M) and consists of three question types,
Rule, Multi-hop, and Table, reflecting the sec-         A.2      Expert Validation
tion structure and rule characteristics of the source   The final dataset was confirmed through a valida-
documents. Representative examples of each ques-        tion process conducted by domain experts. A to-
tion type are shown in Table 6. In addition, each       tal of eight experts participated in the QA dataset
released QA instance includes provenance meta-          construction and validation, including one Ph.D.
data that allows the corresponding evidence to be       holder, one master’s degree holder, three master’s
traced back to the original document; an example        students, and three industry researchers working in
is provided in Figure 5.                                the relevant industrial domain. Some participants
A.1 IndusSpec-QA Construction                           also have more than ten years of practical experi-
                                                        ence in the relevant industrial field.
IndusSpec-QA is constructed based on the knowl-
                                                           Expert validation was conducted according to
edge unit Ui = (pi , xi ) defined in Section 3.1.
                                                        the following criteria. (i) We checked whether each
Each question is designed by jointly considering
                                                        question was grounded in the actual document con-
the scope path pi and content xi of a specific knowl-
                                                        tent. (ii) We examined whether the answer was
edge unit, thereby ensuring that the target rule un-
                                                        determined by a single scope path or by a clear
der a particular section concept is clearly main-
                                                        combination of rules. (iii) We verified whether nu-
tained. The question generation procedure differs
                                                        merical values, units, and technical terms exactly
by question type. The Rule type refers to questions
                                                        matched the expressions in the source document.
that can be answered based on a single sentence
                                                        (iv) When a question was ambiguous or allowed
or a single condition, and is mainly constructed
                                                        more than one possible answer, the corresponding
so that the answer can be directly found within
                                                        example was revised or removed.
one knowledge unit. The Multi-hop type refers to
                                                           In particular, for the Multi-hop and Table
questions that require step-by-step combination of
                                                        types, we carefully checked whether answering the
multiple sections or multiple conditions, reflecting
                                                        question required considering both section struc-
cases where rules distributed across the document
                                                        ture and condition composition, rather than relying
must be connected. The Table type refers to ques-
                                                        on simple keyword matching alone. For the final-
tions that require jointly interpreting row/column
                                                        ized instances, the released dataset also provides
conditions and cell values, and is constructed to ex-
                                                        provenance metadata that allows the supporting
plicitly evaluate table-based rules. Question drafts
                                                        evidence to be traced back to the original source
are generated using an LLM, with different genera-
                                                        document, as illustrated in Figure 5. The dataset is
tion strategies depending on the question type. For
                                                        publicly available on Hugging Face5 .
simple Rule questions, drafts are generated using a
prompt template based on section-level content. In      B       Evaluation Details
contrast, more challenging types, such as multi-hop
questions or structural cases where the same term       In this study, we use F1 as the primary evalua-
has different meanings depending on the section,        tion metric and additionally report BERTScore,
are manually designed by domain experts.                BLEU, and ROUGE as complementary metrics.
   For each finalized QA instance, we additionally      Industrial standard document QA often depends on
retain provenance metadata that enables the corre-      the exact preservation of numerical values, units,
sponding answer to be traced back to its support-       inequality boundaries, technical terms, and appli-
ing evidence in the source document. Specifically,      cability conditions; therefore, semantically similar
the released dataset provides gold_doc_ids iden-        responses may still be incorrect when these critical
tifying the source document, page_no indicating             5
                                                            https://huggingface.co/datasets/zzin/
the page containing the evidence, bbox specify-         IndusSpec-QA

                                                   33293
```

<!-- page 13 -->

```
{
    "question": "What type of welding is associated with A5.23/A5.23M?",
    "answers": ["submerged arc welding"],
    "type": "multi-hop",
    "gold_doc_ids": ["A6A6M_14"],
    "page_no": 2,
    "bbox": "[310.314, 560.671, 552.310, 580.802]",
    "context_text": "A5.23/A5.23M Low Alloy Steel Electrodes and Fluxes for Submerged Arc Welding"
    }

Figure 5: Example of an IndusSpec-QA instance with provenance metadata. Each released instance includes the
question and answer, QA type, source document identifier, page number, bounding box, and supporting context
span. These fields allow each answer to be traced back to its supporting evidence in the original industrial standard
document.

Table 6: Representative Question Examples from IndusSpec-QA. This table shows representative question examples
extracted from the IndusSpec-QA dataset. Each type (Rule, Multi-hop, Table) reflects the structural characteristics
and query patterns of industrial standard documents.

  Type          Question                                                                       Answer
  Rule          What does CE stand for in the context of heat analysis?                        carbon equivalent
                What processes did TMCP evolve from, as discussed in the bibliographical
  Multi-hop                                                                                    controlled rolling processes
                reference regarding fine-grained steel?
                What is the hole diameter required for ultrasonic examination of plates with
  Table                                                                                        hole_diameter = 29 mm
                a thickness greater than 300 mm and up to 500 mm?


elements differ. We use token-level F1 as the pri-              LLM w/full doc LLM w/full doc is a setting
mary metric because it directly reflects overlap in             in which the entire document is provided as in-
such answer-critical tokens between the predicted               put together with the query. This setting is used as
and gold answers, while BERTScore, BLEU, and                    a comparative reference to evaluate performance
ROUGE provide complementary measures of se-                     when document information is directly provided
mantic similarity and textual consistency. F1 is                without retrieval. In the main comparison, we used
computed after lowercasing, whitespace normaliza-               GPT-5-mini by directly inputting the full docu-
tion, and whitespace-based tokenization. Accord-                ment, and in the additional backbone comparison,
ingly, we interpret performance using these metrics             we used gemini-2.0-flash and DeepSeek-v3.1.
jointly rather than relying on semantic similarity
                                                                Text-only RAG Text-only RAG is a standard
alone.
                                                                RAG setting in which the document is retrieved
C    Baselines & Implementation Details                         at the text chunk level, and the retrieved context is
                                                                then provided to the LLM. In this study, we used
This appendix provides a more detailed description              both lexical retrieval and dense retrieval. For lexical
of the implementation of the baselines summarized               retrieval, we used LangChain’s BM25Retriever,
in Section 4.1.                                                 and the document was split into section-level text
LLM-only LLM-only is a setting in which the                     blocks based on section headers, which were used
model generates an answer using only the query                  as retrieval units. For dense retrieval, we used
as input, without using external knowledge, re-                 text-embedding-ada-002 (OpenAI, 2022) em-
trieval results, or document context. This setting              beddings, and the section-level documents were fur-
is used as a reference to examine whether an                    ther split with chunk_size=500 and overlap=50
LLM can answer questions in specialized domains,                to compute semantic similarity. For each query, the
such as industrial specification documents, rely-               top k = 5 sections or chunks were selected and
ing solely on its internal knowledge. In the main               inserted into the LLM input context to generate
comparison, we used GPT-5-mini, and in the addi-                the answer. In the additional backbone compari-
tional backbone comparison, we also report results              son, we also used Qwen1.5-14B, Mistral-7B, and
with gemini-2.0-flash and DeepSeek-v3.1. All                    gemini-2.0-flash.
queries were provided using the same prompt.

                                                          33294
```

<!-- page 14 -->

```
Table 7: Retrieval hyperparameters and implementation settings for all compared methods.

 Method                  LLM / Embedding            Retrieval Unit / Mode       Main Hyperparameters and Settings
 Non-Retrieval Baselines
 LLM-only                gpt-5-mini                 –                           No retrieval
 LLM w/ full doc         gpt-5-mini                 Full document               Direct full-document input
 Standard RAG
 BM25 RAG                gpt-5-mini                 Section-level text blocks   Top-k = 5
                         gpt-5-mini
 Dense RAG                                          Chunked text                chunk_size=500, overlap=50, Top-k = 5
                         + text-embedding-ada-002
 Document-to-Graph RAG
                                                                                max_workers=8; domain-adapted prompt settings
                                                    chunk_size=1200,
                                                                                for graph extraction and QA; preserve technical
 GraphRAG              gpt-5-mini                   overlap=100,
                                                                                terms, numeric values, and units; concise answer
                                                    local search
                                                                                formatting
                                                                                Hybrid retrieval using graph signal and vector sim-
                       gpt-5-mini
 LightRAG                                           Raw text, mix retrieval     ilarity; no custom KG injection in the baseline
                       + text-embedding-3-small
                                                                                setting
                       gpt-5-mini                   Memory-oriented             retrieval_top_k=200,           linking_top_k=5,
 HippoRAG2
                       + facebook/contriever        retrieval                   qa_top_k=5, max_qa_steps=3, temperature = 0
 KG-based RAG
                                                                                Entity Top-k = 5, similarity threshold = 0.70,
                       gpt-5-mini
 MindMap                                            KG entity + triplet graph   max 3-hop, up to 3 shortest paths, up to 30 neigh-
                       + all-MiniLM-L6-v2
                                                                                bor triplets
                      gpt-5-mini                                                Similarity threshold = 0.30, max 30 triplets, 1-
 KG-Retriever                                       KG triplets
                     + all-MiniLM-L6-v2                                         hop retrieval
 Ontology-based KG-RAG
 Ontology-based       gpt-5-mini                    Section concept paths       Top-3 section paths, max 3-hop, final evidence up
 MindMap             + all-MiniLM-L6-v2             + Ontology KG               to 30 triplets, MMR λ = 0.7
                                                                                Ontology KG-Level: 35 candidate triplets; Global
 Ontology-based KG- gpt-5-mini                      Ontology-level              KG-Level: 30 candidate triplets, including candi-
 Retriever          + all-MiniLM-L6-v2              + global KG retrieval       dates prioritized by Guided Search; final evidence
                                                                                up to 30 triplets; max 2-hop; MMR λ = 0.7



Document-to-Graph RAG Document-to-Graph                              using the official implementation by directly in-
RAG baselines were implemented while preserv-                        dexing raw text. For text embeddings, we used
ing the original framework of each method, with                      text-embedding-3-small with 1536 dimen-
only minimal domain adaptation applied to more                       sions, and the retrieval mode was set to mix,
reliably handle technical terms, numerical values,                   which jointly considers graph signals and vector
and units appearing in industrial specification docu-                similarity. In addition, to reduce context misses
ments. These adjustments were made without mod-                      caused by domain-specific technical terms in
ifying the core graph construction and retrieval                     industrial specification documents, we conser-
mechanisms of each method.                                           vatively adjusted the entity matching threshold
                                                                     while preserving the original retrieval mecha-
 • GraphRAG (Edge et al., 2025) was implemented                      nism.
   using the Microsoft GraphRAG framework. To
   more reliably preserve the technical context and                • HippoRAG2 (Gutiérrez et al., 2025) was imple-
   numerical constraints of industrial specification                 mented as a memory-oriented graph retrieval
   documents, each document was split with a                         method. We used facebook/contriever
   chunk_size=1200 tokens and an overlap=100                         for dense retrieval and Personalized
   tokens. We used the local search setting to fo-                   PageRank initialization, and gpt-5-mini
   cus retrieval on specific clauses and numeri-                     for OpenIE and answer generation. The
   cal conditions, rather than on document-level                     main retrieval hyperparameters were set to
   summaries. In addition, to reflect the charac-                    retrieval_top_k=200, linking_top_k=5,
   teristics of industrial specification documents,                  qa_top_k=5, and max_qa_steps=3. To ensure
   the graph extraction and question-answering                       output stability, the generation temperature was
   prompts were adjusted to prevent technical                        fixed to 0.
   terms, numerical values, and units from being                  KG-based RAG KG-based RAG retrieves evi-
   omitted.                                                       dence from a general KG constructed using the
 • LightRAG (Guo et al., 2024) was implemented                    rule-aware triplet extraction process of this study.
                                                         33295
```

<!-- page 15 -->

```
Ontology-based MindMap                                                             Ontology-based KG-Retriever
      Input Query
                              Entities Extraction                                   KG Entities                         Ontology KG-Level
                                                                            any indication ≥ 100 % DAC,               Hierarchical Ontology
                                                 Entity                                                                                                      𝐜𝐨𝐬(𝒒, 𝒅𝒊 )
                                               Embedding                             100 % DAC,
                                                                                                                     A578/A578M    SUPPLEMENTARY                0.89
                                                                                                                                                   ACCEPTANCE
                                                                        Distance Amplitude Corrections                             REQUIREMENTS

 What does the line used      Evidence Graph Mining                                                                                                             0.72
 for 100 % DAC                                                                                                               0.3                Ultrasonic
                                                                                                                                  Scanning
 represent in terms of     any indication
                                            MENTION            HAS_CHILD                 HAS_CHILD                                             Examination
                                                                        SUPPLEMENTARY
 amplitude correction?      ≥ 100 % DAC
                                                      ACCEPTANCE
                                                                        REQUIREMENTS           A578/A578M
                                                                                                                         Global KG-Level
                                                Case1               HAS_CHILD

                                                                            Ultrasonic                                                                                                  Top-k Re-ranking
                                                                           Examination
                                         distance            100%                                                                                                      Triplet   Sim
                                        amplitude            DAC
                                     correction curve                                          Neighbor Evidence                                                                 0.74
                                                                                                    Search

                                                                                              Path Evidence Search
                                                                                                                                                                                 0.63
                              Evidence Graph Aggregation                                                                                                                         0.88
                                                         The distance amplitude correction curve stands                                                                          0.52
                                                         for 100% DAC, which is mentioned in the context                                                                   …      …
                                                                                                                                                                                        “distance amplitude
                                                         of Ultrasonic Examination.                                                                                                      correction curve”



Figure 6: Ontology-based KG-RAG framework. (Left) The Ontology-based MindMap selects evidence by reflecting
the hierarchical ontology structure of the document. (Right) The Ontology-based KG-Retriever combines ontology-
guided traversal with global KG search. Finally, triplets are extracted through re-ranking and inserted into the
prompt.


Specifically, text and tables are converted into                                                                      D           Ontology-based KG-RAG Details
condition–consequence-based triplets to construct
                                                                                                                      This appendix describes the detailed procedures
the KG, and retrieval is then performed over this
                                                                                                                      of the two implementations of Ontology-based
KG. In this study, we used MindMap (Wen et al.,
                                                                                                                      KG-RAG used in the main paper: Ontology-based
2024) and KG-Retriever (Chen et al., 2025).
                                                                                                                      MindMap and Ontology-based KG-Retriever. Al-
   • MindMap first matches entities extracted from                                                                    though both methods use the same Ontology-based
     the query with KG entities, and then con-                                                                        KG, they differ in how they collect and integrate
     structs an evidence graph through neighbor                                                                       evidence relevant to a given query.
     search and shortest-path search. Entities were
     extracted from the query using an LLM, and                                                                       D.1          Ontology-based MindMap
     the top 5 entities were matched based on co-                                                                     Ontology-based MindMap extends the existing
     sine similarity with the pre-built KG entity                                                                     MindMap pipeline by integrating it with the
     embeddings. Graph traversal was then per-                                                                        Ontology-based KG, so that the entire process of
     formed up to 3 hops, and up to 3 shortest paths                                                                  evidence retrieval and reasoning is constrained by
     were collected for each entity pair. In neigh-                                                                   the hierarchical structure and rule-aware seman-
     bor exploration, up to 30 candidate triplets                                                                     tic context of the document (see Figure 6). The
     were allowed. The final evidence graph was                                                                       method consists of four stages: Entity Extraction,
     inserted into the LLM context and used for                                                                       Ontology-Constrained Evidence Graph Min-
     answer generation.                                                                                               ing, Evidence Graph Aggregation, and LLM-
                                                                                                                      integrated Reasoning.
   • KG-Retriever directly retrieves KG triplets
                                                                                                                         In the Entity Extraction stage, candidate key
     that are semantically similar to the query. In
                                                                                                                      domain entities are identified from the query using
     our experiments, the query and each triplet
                                                                                                                      an LLM-based extractor. The extracted entities are
     were embedded into the same Sentence-BERT
                                                                                                                      not used directly; instead, they are mapped to ac-
     (all-MiniLM-L6-v2) space, and triplets were
                                                                                                                      tual KG entities through cosine similarity matching
     ranked based on cosine similarity. Among
                                                                                                                      with pre-built entity embeddings of the ontology-
     triplets with a similarity score of at least 0.30,
                                                                                                                      based KG. This entity set is then used as the starting
     up to the top 30 triplets were selected. Since
                                                                                                                      point, or anchor, for subsequent graph traversal.
     multi-hop expansion over the general KG may
                                                                                                                         In the Ontology-Constrained Evidence Graph
     introduce unnecessary noise, we allowed only
                                                                                                                      Mining stage, the evidence graph is explored
     1-hop retrieval.
                                                                                                                      around the matched entities, while constraining
The experiments were conducted on a server                                                                            all traversal processes to remain within the hierar-
equipped with a single NVIDIA A100 GPU. Ta-                                                                           chical ontology structure of the document. Specif-
ble 7 summarizes the main hyperparameters used                                                                        ically, by using [has_child] and [mention]
for each retrieval method.
                                                                                                               33296
```

<!-- page 16 -->

```
Table 8: Performance comparison on A578/A578M across different question types. The results compare the
performance of various QA models on table, rule, and multi-hop questions.
                                                      table                       rule                      multi-hop
 Type             Method
                                                      F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE
                  GPT-5-mini                         0.000 0.780   0.000 0.000 0.000 0.797 0.000 0.004 0.000 0.798 0.000 0.000
 LLM-only         gemini-2.0-flash                   0.000 0.773   0.000 0.000 0.000 0.802 0.000 0.005 0.000 0.806 0.000 0.000
                  DeepSeek-v3.1                      0.000 0.773   0.000 0.000 0.048 0.819 0.018 0.055 0.021 0.814 0.005 0.025
                  GPT-5-mini                         0.000 0.836   0.000 0.322 0.375 0.881 0.189 0.432 0.396 0.882 0.172 0.485
 LLM w/full doc   gemini-2.0-flash                   0.000 0.773   0.000 0.000 0.255 0.855 0.151 0.283 0.328 0.872 0.162 0.391
                  DeepSeek-v3.1                      0.000 0.783   0.000 0.134 0.307 0.869 0.164 0.365 0.358 0.883 0.161 0.455
                  BM25+Qwen1.5-14B                   0.000 0.821   0.000 0.219 0.312 0.876 0.137  0.38 0.307 0.880 0.103 0.402
                  BM25+Mistral-7B                    0.000 0.776   0.000 0.179 0.276 0.865 0.121 0.331 0.320 0.874 0.114 0.441
                  BM25+GPT-5-mini                    0.000 0.829   0.000 0.303 0.349 0.875 0.178 0.402 0.380 0.879 0.168 0.469
                  BM25+gemini-2.0-flash              0.000 0.800   0.000 0.250 0.332 0.875 0.184 0.391 0.416 0.887 0.201 0.493
 Text-only RAG
                  Dense+Qwen1.5-14B                  0.000 0.828   0.000 0.324 0.262 0.869 0.106 0.310 0.302 0.882 0.104 0.386
                  Dense+Mistral-7B                   0.011 0.775   0.001 0.185 0.251 0.859 0.101 0.305 0.299 0.867 0.105 0.399
                  Dense+GPT-5-mini                   0.000 0.827   0.000 0.303 0.315 0.869 0.156 0.364 0.356 0.875 0.161 0.444
                  Dense+gemini-2.0-flash             0.000 0.803   0.000 0.281 0.296 0.868 0.161 0.337 0.407 0.887 0.216 0.480
                  GraphRAG (Edge et al., 2025)       0.313 0.812   0.058 0.313 0.402 0.851 0.189 0.403 0.462 0.848 0.195 0.472
 Document-to-
                  LightRAG (Guo et al., 2024)        0.248 0.691   0.039 0.248 0.278 0.771 0.116 0.280 0.345 0.795 0.100 0.367
 Graph RAG
                  HippoRAG2 (Gutiérrez et al., 2025) 0.068 0.746   0.000 0.249 0.286 0.814 0.122 0.413 0.269 0.821 0.089 0.481
                  MindMap (Wen et al., 2024)         0.544 0.899   0.399 0.594 0.593 0.922 0.371 0.599 0.647 0.939 0.310 0.653
 KG-based RAG
                  KG-Retriever (Chen et al., 2025) 0.077   0.841   0.011 0.188 0.724 0.948 0.476 0.727 0.674 0.937 0.355 0.679
 Ontology-based   Ontology-based MindMap             0.928 0.985   0.896 0.931 0.722 0.951 0.470 0.727 0.679 0.946 0.365 0.691
 KG-RAG           Ontology-based KG-Retriever        0.385 0.888   0.176 0.500 0.725 0.949 0.478 0.730 0.742 0.950 0.420 0.752


Table 9: API_2W Performance Comparison across different question types. The results compare the performance of
various QA models on table, rule, and multi-hop questions.
                                                      table                       rule                      multi-hop
 Type             Method
                                                      F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE
                  GPT-5-mini                         0.000 0.800   0.000 0.000 0.000 0.790 0.000 0.001 0.000 0.795 0.000 0.003
 LLM-only         gemini-2.0-flash                   0.000 0.800   0.000 0.000 0.000 0.795 0.000 0.001 0.000 0.799 0.000 0.006
                  DeepSeek-v3.1                      0.005 0.803   0.001 0.005 0.005 0.809 0.003 0.058 0.069 0.818 0.017 0.079
                  GPT-5-mini                         0.294 0.890   0.082 0.531 0.454 0.884 0.218 0.514 0.330 0.876 0.146 0.402
 LLM w/full doc   gemini-2.0-flash                   0.048 0.811   0.010 0.079 0.322 0.858 0.164 0.342 0.224 0.842 0.113 0.250
                  DeepSeek-v3.1                      0.282 0.865   0.059 0.365 0.367 0.870 0.189 0.421 0.247 0.864 0.111 0.335
                  BM25+Qwen1.5-14B                   0.098 0.882   0.017 0.388 0.411 0.879 0.185 0.464 0.375 0.886 0.147 0.424
                  BM25+Mistral-7B                    0.053 0.836   0.015 0.125 0.352 0.870 0.174 0.402 0.273 0.866 0.119 0.330
                  BM25+GPT-5-mini                    0.084 0.833   0.018 0.179 0.409 0.874 0.192 0.451 0.328 0.870 0.147 0.385
                  BM25+gemini-2.0-flash              0.110 0.830   0.026 0.218 0.396 0.873 0.191 0.428 0.322 0.870 0.178 0.369
 Text-only RAG
                  Dense+Qwen1.5-14B                  0.334 0.906   0.061 0.531 0.392 0.883 0.171 0.458 0.383 0.889 0.159 0.434
                  Dense+Mistral-7B                   0.141 0.854   0.024 0.249 0.359 0.869 0.163 0.406 0.294 0.869 0.127 0.364
                  Dense+GPT-5-mini                   0.275 0.877   0.064 0.443 0.419 0.879 0.207 0.479 0.378 0.880 0.176 0.439
                  Dense+gemini-2.0-flash             0.222 0.863   0.045 0.496 0.449 0.884 0.234 0.491 0.313 0.872 0.185 0.393
                  GraphRAG (Edge et al., 2025)       0.446 0.846   0.151 0.445 0.401 0.840 0.180 0.403 0.407 0.838 0.178 0.399
 Document-to-
                  LightRAG (Guo et al., 2024)        0.417 0.886   0.169 0.417 0.323 0.856 0.120 0.322 0.268 0.864 0.086 0.266
 Graph RAG
                  HippoRAG2 (Gutiérrez et al., 2025) 0.019 0.721   0.007 0.175 0.304 0.828 0.113 0.471 0.249 0.803 0.099 0.381
                  MindMap (Wen et al., 2024)         0.142 0.853   0.083 0.199 0.583 0.917 0.412 0.607 0.435 0.894 0.268 0.457
 KG-based RAG
                  KG-Retriever (Chen et al., 2025) 0.042   0.812   0.026 0.056 0.704 0.943 0.475 0.716 0.420 0.892 0.272 0.437
 Ontology-based   Ontology-based MindMap             0.470 0.910   0.185 0.536 0.632 0.935 0.452 0.657 0.552 0.916 0.345 0.581
 KG-RAG           Ontology-based KG-Retriever        0.108 0.847   0.058 0.201 0.715 0.946 0.508 0.728 0.472 0.902 0.313 0.492




relations, evidence candidates are restricted to                    In the Evidence Graph Aggregation stage, the
document sections relevant to the query, effec-                  retrieved triplets are integrated into a single reason-
tively suppressing structural noise that may arise               ing graph through deduplication and structural nor-
from global KG traversal. Then, local rule and                   malization. Rather than simply listing triplets, evi-
entity relations are collected through Neighbor                  dence is aggregated at the condition–consequence
Search, and Path Search is performed to iden-                    unit, or case level, to prevent the logical meaning
tify shortest paths between entity pairs. In this                of each rule from being fragmented. The resulting
process, ontology relations representing the docu-               reasoning graph provides evidence that jointly re-
ment structure are excluded from reasoning paths,                flects the structural context of the document and its
so that only substantive rule and semantic re-                   rule structure.
lations are used as reasoning evidence. In par-                     In the LLM-integrated Reasoning stage, the
ticular, rules extracted from tables and condi-                  final reasoning graph is inserted into the LLM
tional statements are preferentially collected in a              prompt to perform question answering. The LLM
form that preserves condition–consequence struc-                 conducts reasoning along ontology-refined evi-
tures through has_condition[_AND/_OR] and                        dence paths, suppressing inferences that are irrele-
has_consequence[_AND/_OR] relations.                             vant to the document structure and generating con-
                                                              33297
```

<!-- page 17 -->

```
Table 10: A6/A6M Performance Comparison across different question types. The results compare the performance
of various QA models on table, rule, and multi-hop questions.
                                                      table                       rule                      multi-hop
 Type             Method
                                                      F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE F1 BERTScore BLEU ROUGE
                  GPT-5-mini                         0.000 0.787   0.000 0.000 0.000 0.794 0.000 0.000 0.000 0.796 0.000 0.000
 LLM-only         gemini-2.0-flash                   0.004 0.784   0.003 0.004 0.000 0.799 0.000 0.000 0.003 0.804 0.001 0.003
                  DeepSeek-v3.1                      0.007 0.786   0.003 0.008 0.091 0.824 0.044 0.098 0.047 0.817 0.011 0.053
                  GPT-5-mini                         0.161 0.852   0.048 0.268 0.473 0.892 0.262 0.531 0.351 0.876 0.165 0.429
 LLM w/full doc   gemini-2.0-flash                   0.012 0.785   0.003 0.018 0.233 0.844 0.111 0.256 0.179 0.839 0.092 0.211
                  DeepSeek-v3.1                      0.026 0.792   0.008 0.039 0.370 0.879 0.213 0.423 0.229 0.853 0.136 0.282
                  BM25+Qwen1.5-14B                   0.053 0.817   0.009 0.112 0.311 0.867 0.121 0.356 0.295 0.869 0.124 0.344
                  BM25+Mistral-7B                    0.036 0.819   0.007 0.085 0.266 0.862 0.107 0.321 0.274 0.871 0.138  0.37
                  BM25+GPT-5-mini                    0.046 0.805   0.012 0.060 0.366 0.871 0.177 0.407 0.333 0.872 0.150 0.411
                  BM25+gemini-2.0-flash              0.016 0.788   0.003 0.030 0.387 0.882 0.195 0.423 0.348 0.876 0.165 0.401
 Text-only RAG
                  Dense+Qwen1.5-14B                  0.078 0.836   0.013 0.116 0.339 0.876 0.152 0.387 0.314 0.876 0.141 0.378
                  Dense+Mistral-7B                   0.064 0.827   0.012 0.145 0.292 0.858 0.131 0.336 0.264 0.864 0.127 0.362
                  Dense+GPT-5-mini                   0.047 0.804   0.012 0.079 0.334 0.864 0.172 0.372 0.338 0.874 0.161 0.422
                  Dense+gemini-2.0-flash             0.044 0.792   0.006 0.075 0.364 0.876 0.192 0.399 0.324 0.874 0.162 0.390
                  GraphRAG (Edge et al., 2025)       0.156 0.812   0.061 0.155 0.403 0.849 0.219 0.418 0.381 0.841 0.191 0.389
 Document-to-
                  LightRAG (Guo et al., 2024)        0.086 0.622   0.018 0.085 0.266 0.763 0.115 0.285 0.327 0.776 0.114 0.339
 Graph RAG
                  HippoRAG2 (Gutiérrez et al., 2025) 0.088 0.754   0.000 0.311 0.388 0.848 0.148 0.529 0.263 0.816 0.099 0.455
                  MindMap (Wen et al., 2024)         0.176 0.840   0.050 0.190 0.627 0.931 0.419 0.631 0.464 0.903 0.264 0.497
 KG-based RAG
                  KG-Retriever (Chen et al., 2025) 0.030   0.792   0.006 0.026 0.697 0.943 0.476 0.709 0.451 0.906 0.251 0.479
 Ontology-based   Ontology-based MindMap             0.499 0.895   0.334 0.547 0.649 0.938 0.471 0.651 0.487 0.922 0.280 0.511
 KG-RAG           Ontology-based KG-Retriever        0.067 0.803   0.024 0.071 0.768 0.955 0.540 0.776 0.521 0.924 0.290 0.558




sistent answers. Through this process, Ontology-                 2 hops to collect additional evidence. Specifically,
based MindMap implements a collaborative reason-                 20, 10, and 5 triplets are collected from the selected
ing pipeline that combines the structural strengths              sections according to their importance, forming a
of the KG with the linguistic reasoning capability               total of 35 fine-grained triplets. This allows the
of the LLM.                                                      retriever to reflect both the local context closely
                                                                 related to the query and the hierarchical structure
D.2 Ontology-based KG-Retriever                                  of the document.
The method consists of two evidence extraction                      In the Global KG-Level, global traversal is per-
stages, namely the Ontology KG-Level and the                     formed over the entire knowledge graph without
Global KG-Level, followed by a final stage that                  section-level constraints. Using the query embed-
integrates the extracted evidence and inserts it into            ding q, both 1-hop and 2-hop neighbor traversal are
the LLM prompt.                                                  conducted to collect global structural clues beyond
   In the Ontology KG-Level, each knowledge unit                 local constraints. In addition, a Guided Search
Ui = (pi , xi ) in the document is used as the basic             module is applied within this global retrieval stage
retrieval unit. Here, pi denotes the scope path from             to compute the direct cosine similarity between the
the root section to the section containing the cur-              query embedding and the embeddings of the textual
rent content unit, and xi denotes the content unit               representations of triplets, including table-based
under the corresponding section concept, such as                 representations. Based on this similarity, semanti-
text, table, or footnote. First, xi is encoded using             cally relevant triplets are prioritized and selected as
Sentence-BERT (all-MiniLM-L6-v2) (Reimers                        part of the global candidate set. As a result, a total
and Gurevych, 2019), a sentence embedding func-                  of 30 triplets are collected at the Global KG-Level.
tion, to obtain the knowledge unit embedding di .                Guided Search operates as an independent module
The query q is also transformed into a query embed-              that complements global structure-based traversal
ding q in the same embedding space, and the cosine               from the perspective of semantic similarity.
similarity cos(q, di ) between the two embeddings                   Finally, the evidence collected from the Ontol-
is computed to measure the semantic relevance of                 ogy KG-Level and the Global KG-Level is inte-
each knowledge unit.                                             grated to construct a candidate set of 65 triplets.
   Based on this similarity-based ranking, the top               The candidate triplets are then re-ranked based on
three sections are selected and used to form a                   their semantic similarity to the query, and the fi-
coarse-grained candidate set. Then, 1-hop traversal              nal 30 triplets are selected and inserted into the
is first performed over the KG triplets contained in             prompt of the LLM (GPT-5-mini) for response
each section, and if sufficient evidence is not ob-              generation. Through this multi-stage evidence ex-
tained, the traversal is sequentially expanded up to             traction and re-ranking process, Ontology-based

                                                              33298
```

<!-- page 18 -->

```
KG-Retriever jointly reflects the semantic context        E KG Normalization and Pruning Details
of the query and the structural information of the
                                                          This appendix supplements the KG normalization
KG, thereby supporting more accurate question an-
                                                          and pruning procedures briefly described in Sec-
swering. Table 7 summarizes the main retrieval set-
                                                          tion 3.4. The purpose of this stage is not to generate
tings of Ontology-based MindMap and Ontology-
                                                          new rules, but to improve the representational con-
based KG-Retriever.
                                                          sistency of the Ontology-based KG by reducing
D.3 Performance under Different k-Hop                     notational variations of the same concept and struc-
    Neighborhoods                                         tural redundancy.
Figure 7 presents the experimental results accord-        E.1   Synonym Dictionary Construction
ing to the number of hops for the two proposed
                                                          To mitigate the issue where identical or similar
methods that incorporate the ontology structure.
                                                          concepts are redundantly represented with different
Ontology-based MindMap achieved the best per-
                                                          surface forms in the constructed KG, and to ensure
formance at 3-hop, whereas Ontology-based KG-
                                                          overall representational consistency, we construct
Retriever achieved the best performance at 2-hop.
                                                          synonym dictionaries for entities and relations.
This result appears to be attributable to the different
                                                             First, to construct the entity dictionary, we define
structural characteristics of the retrieval strategies
                                                          the final embedding for each entity a by integrating
used by the two methods. Specifically, Ontology-
                                                          textual semantics, local context, and global struc-
based KG-Retriever explores related nodes in a
                                                          tural information, as shown in Eq. 4.
multi-dimensional manner at both the ontology and
KG levels, whereas Ontology-based MindMap fol-                                                          
                                                             efinal (a) = etext (a) ; ectx (a) ; epos (a) , (4)
lows a relatively linear traversal strategy. These
structural differences can explain why the optimal        where the textual semantic embedding etext (a) re-
number of hops differs between the two methods.           flects the semantic similarity between entities using
Therefore, in our experiments, we applied the opti-       Sentence-BERT (all-MiniLM-L6-v2). To capture
mal hop setting for each method.                          how each entity is actually used in the KG, we
                                                          compute the local context embedding ectx (a) us-
D.4 Component Attribution under Fixed
                                                          ing Personalized PageRank (PPR) (Gasteiger et al.,
    Traversal
                                                          2022), which reflects the contextual relevance and
To isolate the contributions of the ontology repre-       importance between a given entity and its neigh-
sentation and the ontology-aware traversal mech-          boring nodes. In addition, we derive the global
anism, we conduct a fixed-traversal graph-swap            structural embedding epos (a) using Spectral Em-
ablation. In the Graph Swap setting, the original         bedding (Belkin and Niyogi, 2001) based on the
MindMap traversal, query encoder, hop limit, ev-          eigenvectors of the graph Laplacian, thereby cap-
idence budget, and answer generator are kept un-          turing the overall structural position and role of the
changed, while only the Rule-aware KG is replaced         entity. Combining these two methods enables the
with the Ontology-based KG. Figure 8 reports the          embedding representation to jointly consider both
incremental F1 gains obtained from each compo-            local context and global structure.
nent. Introducing the ontology representation alone          The integrated entity embeddings efinal (a) are
improves performance across all QA types, yield-          then clustered using HDBSCAN (McInnes et al.,
ing gains of 0.168, 0.027, and 0.065 F1 on Table,         2017) to automatically form synonym sets of se-
Rule, and Multi-hop questions, respectively, and          mantically and structurally similar entities. Entity
a weighted F1 gain of 0.079. Applying ontology-           and relation expressions in the KG exhibit uneven
aware traversal on top of the same Ontology-based         domain-specific frequencies and distributions, and
KG provides further gains across all QA types, in-        the sizes of synonym sets are difficult to assume
cluding an additional 0.072 in weighted F1. These         in advance. We adopt HDBSCAN because it can au-
results show that the performance improvement is          tomatically identify semantically dense groups of
not solely attributable to the modified traversal pro-    representations without explicitly specifying the
cedure: the ontology representation itself provides       number of clusters, while also separating noisy ex-
a measurable benefit under fixed traversal, while         pressions from the clusters.
ontology-aware traversal contributes an additional           For the relation dictionary, we explicitly incor-
complementary gain.                                       porate the functional characteristics of relations
                                                     33299
```

<!-- page 19 -->

```
2QWRORJ\EDVHG0LQG0DS                                  2QWRORJ\EDVHG.*5HWULHYHU
                0.7                                                                                                                                       
                                                                                                                                 
                0.6                                                                                                                                                 
                0.5                                                           
                                                        
                0.4                                                                                                              
                                                                                                                                                                    
                0.3                                                           
                                              
                0.2
                      KRS                       KRS                      KRS KRS                              KRS                         KRS

                                                                             )                    %/(8                      5RXJH

Figure 7: Performance across different k-hop settings using API_2W rule data. Ontology-based MindMap achieved the highest
performance at 3-hop across all evaluation metrics, while Ontology-based KG-Retriever achieved the highest performance at
2-hop.

  Table 11: Ablation study on contextual and graph-structural information for synonym dictionary construction.

                      Setting                     Method                                                  F1            BERTScore                   BLEU          ROUGE
                      Text-only                   Ontology-based MindMap                              0.408                  0.891                      0.242        0.468
                                                  Ontology-based KG-Retriever                         0.626                  0.931                      0.438        0.646
                      Graph-only                  Ontology-based MindMap                              0.396                  0.894                      0.234        0.459
                                                  Ontology-based KG-Retriever                         0.604                  0.925                      0.424        0.623
                      Text + Graph                Ontology-based MindMap                              0.529                  0.917                      0.323        0.605
                      (Ours)                      Ontology-based KG-Retriever                         0.646                  0.933                      0.419        0.679



              + Ontology representation                 + Ontology-aware traversal                   Table 12: Statistics of pruned triplets across documents.
     0.20
                                                                                                                     Document                     Pruned           Total               Ratio
            0.168 0.160
     0.15                                                                                                            API_2W                              8         5,128            0.156%
                                                                                                                     A578/A578M                          5         1,986            0.252%
                                                                                                                     A6/A6M                             386       53,508            0.721%
F1




     0.10
                                                                         0.079 0.072
                                                      0.065
                                                              0.052
     0.05
                                    0.027 0.022                                                      where eprefer (r) is designed to capture not only
     0.00                                                                                            semantic similarity but also functional similarity
              Table                   Rule           Multi-hop           Weighted                    of relations by modeling the type distribution of
                                                                                                     entity pairs (u, v) in which relation r frequently
Figure 8: Incremental F1 gains from ontology represen-
tation and ontology-aware traversal. Both components                                                 appears as a probability distribution p(t | u, v). Fi-
improve performance across all QA types, showing com-                                                nally, the relation embeddings are also clustered
plementary contributions.                                                                            using HDBSCAN, and within each cluster, the relation
                                                                                                     closest to the cluster center is selected as the canon-
                                                                                                     ical predicate to standardize relation expressions.
in addition to an embedding configuration simi-                                                      The resulting entity–relation synonym dictionary
lar to that used for entities. Specifically, for each                                                is then used in the subsequent KG normalization
relation r, in addition to textual semantics, con-                                                   and refinement process, contributing to reducing
textual information, and structural information, we                                                  redundant expressions and improving the structural
further introduce a Selectional Preference embed-                                                    consistency of the graph.
ding eprefer (r), which reflects the distribution of
subject–object entity types that the relation primar-                                                 E.2           KG Refinement and Pruning
ily connects:                                                                                         Ontology-based KG may include semantically
                                                                                                     equivalent expressions, repeatedly extracted
         efinal (r) = etext (r) ; ectx (r) ;
                                                  (5)                                                triplets, and low-information structures while pre-
                       epos (r) ; eprefer (r) .
                                                                                           33300
```

<!-- page 20 -->

```
0.669        0.679
                                                                 0.646                                      0.667
                                                     0.626   0.624                                     0.659
                                                         0.615                             0.605
                                             0.529
                                                                                   0.475
                                                                               0.449    0.469
                                         0.414
                                     0.412
                                 0.395




Figure 9: Effect of the synonym dictionary and pruning modules on QA performance (F1 and ROUGE) on API_2W
rule data. Ontology-based MindMap shows progressive gains as the refinement modules are sequentially applied,
whereas Ontology-based KG-Retriever performs best when synonym dictionary and pruning are applied together.


serving document structure and rule information.                         same document, only one instance is retained:
Therefore, a refinement and pruning process is                                    Tdup = {(u, r, v)1 , . . . , (u, r, v)k |
required to improve the consistency of the graph                                                                                (7)
                                                                                                      (u, r, v)i ∈ T, k > 1}.
and the efficiency of retrieval. To this end, we
first perform conceptual normalization using the                         Afterward, isolated nodes are removed, yielding
constructed synonym dictionary, which merges                             the final triplet set in Eq. 8:
entities and relations into their canonical forms.
                                                                                  Tfinal = T \ (Tself ∪ Tinv ∪ Tdup ).          (8)
This reduces conceptual redundancy and prevents
nodes with the same meaning from being dispersed                         The resulting Tfinal is then used to construct the
across the graph. Next, to improve structural                            KG.
efficiency, we apply a multi-stage structural
                                                                         E.3    Text and Graph Signal Ablation
pruning procedure that removes low-information
or redundant elements. Here, nodes are represented                       Section E.1 constructs a synonym dictionary to
as a set V containing subject and object concepts,                       integrate synonymous entity and relation expres-
and relations representing semantic connections                          sions and ensure conceptual consistency. In this pro-
between nodes are represented as a set R. Each                           cess, we jointly use string-based and context-based
knowledge triplet is expressed as (u, r, v), where                       similarities between expressions, as well as graph-
u ∈ V is the subject node, r ∈ R is the relation,                        structural information. To examine the contribu-
and v ∈ V is the object node. The pruning process                        tion of each input component, we conduct an addi-
consists of the following three steps:                                   tional ablation study. We divide the input configu-
(i)    Self-loop Pruning: Self-loop rela-                                ration into Text-only, Graph-only, and Text+Graph,
tions that point to themselves, defined as                               and compare the performance of Ontology-based
Tself = {(u, r, v) ∈ T | u = v}, are removed be-                         MindMap and Ontology-based KG-Retriever under
cause they do not provide meaningful information.                        each setting.
(ii) Reciprocal Edge Pruning: When reciprocal                               As shown in Table 11, both the Text-only and
edges coexist, the edge with the lower occurrence                        Graph-only settings achieve a certain level of per-
frequency is removed, as shown in Eq. 6.                                 formance, indicating that textual semantics and
                                                                         graph structure each provide useful information
           
  Tinv =         arg min w(t) | (u, v), (v, u) ∈ T . (6)                 independently. However, the Text+Graph setting
               t∈{(u,v),(v,u)}
                                                                         achieves the best overall performance. In particu-
If the weights w are identical, both reciprocal edges                    lar, Ontology-based KG-Retriever records the high-
are retained because there is no basis for determin-                     est scores in F1, BERTScore, and ROUGE, show-
ing a preferred direction, thereby preventing arbi-                      ing that context-based semantic information and
trary information loss.                                                  graph-based structural information complement
(iii) Duplicate Triplet Pruning: If completely iden-                     each other. In other words, using both text and
tical triplets are extracted multiple times from the                     graph signals is the most stable setting for con-
                                                                         structing the synonym dictionary.
                                                                    33301
```

<!-- page 21 -->

```
E.4    Pruning for Structural Consistency               F.1   Table-to-Rule Transformation Example
In this study, we applied a pruning step to en-         Figure 3 in the main text illustrates how a selected
sure the structural stability and consistency of the    cell in a table from an industrial specification doc-
extracted triplet set. This step serves as a post-      ument is converted into a rule with a condition–
processing procedure to maintain a more refined         consequence structure. In this example, the se-
graph structure by mitigating structural redundancy,    lected cell is interpreted as a rule that applies only
cyclic relations, and semantically redundant con-       when both the row condition and the column condi-
nections that may occur within the triplet graph. In    tion are satisfied. Specifically, the row condition is
particular, as the document structure becomes more      200 mm < width < 500 mm, and the column con-
complex, this refinement process can play a mean-       dition is thickness < 5 mm or weight < 70 kg/m2 .
ingful role in inspecting the integrity of the graph    The consequence is permitted variation = 3 mm.
and reducing potential noise. Table 12 presents the     Therefore, this cell is represented as the following
document-level pruning statistics, showing the ac-      rule instance:
tual scale of pruning applied to each document.
   The number of triplets removed through pruning                     C1 ∧ (C2 ∨ C3 ) → C4 .              (9)
ranges from 5 to 386 across documents, correspond-
ing to 0.16%–0.72% of the total triplets. Although      In this study, such a rule is represented as a single
the removal ratio is relatively small, this indicates   case node, and when different logical operators
that the pruning step is designed to refine struc-      appear together, a logic_group node is used to
tural redundancy and potential noise only within        preserve the compositional structure. Accordingly,
the necessary scope, without excessive information      this example is converted into the following set of
removal.                                                triplets:
   Figure 9 shows the performance changes when            • (case1, has_condition_AND, 200 mm <
the synonym dictionary and pruning are ap-                  width < 500 mm)
plied individually or jointly. For Ontology-based        • (case1,                    has_condition_AND,
MindMap, F1 and ROUGE gradually improve as                 logic_group1)
the two modules are applied step by step. In con-
                                                         • (logic_group1,              has_condition_OR,
trast, for Ontology-based KG-Retriever, some met-
                                                           thickness < 5 mm)
rics slightly decrease when either the synonym dic-
tionary or pruning is applied alone, whereas the         • (logic_group1,              has_condition_OR,
best performance is achieved when both modules             weight < 70 kg/m2 )
are applied together. This suggests that each re-        • (case1, has_consequence, permitted
finement step does not always provide an indepen-           variation = 3 mm)
dent gain, but the representational consistency and
                                                        This example shows that a single table cell is trans-
structural stability of the graph are best ensured
                                                        formed not merely into a simple value, but into
when synonym normalization and pruning oper-
                                                        a rule unit that jointly includes conditions and a
ate together. Therefore, pruning can be interpreted
                                                        consequence. In other words, the proposed table-
not as a standalone module, but as a conservative
                                                        to-rule transformation uses row/column headers
post-processing step that is most effective when
                                                        together with the cell value, enabling table-based
combined with the synonym dictionary.
                                                        rules to be represented within the same rule schema
F     Rule-aware Triplet Extraction Details             as textual conditional statements.

This appendix supplements the details of rule-          F.2   Prompt Template
aware triplet extraction introduced in Section 3.3.     In this study, we used two types of prompts
In particular, we illustrate how table-based rules,     to extract both text and tables into condition–
which represent one of the most complex forms in        consequence structures. The first is a table-specific
industrial specification documents, are converted       triplet extraction prompt, which is designed to con-
into condition–consequence structures.                  vert each non-empty cell into a case node, extract
                                                        row and column headers as conditions, and extract
                                                        the cell value as the consequence. The second is
                                                        a text-specific triplet extraction prompt, which is
                                                   33302
```

<!-- page 22 -->

```
designed to extract only semantically meaningful           H       Qualitative Applicability Beyond the
relations from general sentences, equations, and                   Benchmark Documents
conditional statements. The prompt templates actu-
                                                           This section presents supplementary cases to show
ally used in this study are provided in Appendix J.
                                                           that the proposed ontology construction method is
G    Visualization Examples                                not tailored only to the three benchmark documents.
                                                           Specifically, we qualitatively examine whether (i)
G.1 Synonym Dictionary Visualization                       the same section parser can recognize different
Figure 10 visualizes a portion of the relation syn-        hierarchy depths across documents, and (ii) the
onym dictionary as a chart. Each inner-ring pred-          same structuring principle can be applied to doc-
icate denotes a canonical relation form, and the           uments from other organizations and domains be-
outer-ring expressions represent its semantically          yond ASTM and API.
similar variants. This shows how heterogeneous
relation expressions are normalized into relation          H.1      Generalization to Different Hierarchy
clusters through the synonym dictionary.                            Depths
                                                           The proposed method does not assume a fixed num-
                                                           ber of hierarchy levels. Instead, it identifies section
                                                           concepts based on the numbering system and title
                                                           patterns explicitly expressed in the document, and
                                                           constructs the section structure by connecting them
                                                           through parent–child relations. Therefore, the re-
                                                           sulting hierarchy depth is not predetermined, but
                                                           varies according to the actual structure of the input
                                                           document. In the three benchmark documents used
                                                           in our experiments, we mainly observed structures
                                                           with approximately three levels, which reflects the
                                                           actual organization of those documents. When the
                                                           same parser was applied to ISO 10993-16 and DIN
                                                           EN 10027-17 , it identified section structures with
                                                           four and two levels, respectively. This shows that
                                                           the proposed ontology schema is not dependent on
                                                           a specific hierarchy depth, but is a general struc-
Figure 10: Visualization of the relation synonym dictio-
                                                           tural model that can flexibly adapt to the structural
nary.
                                                           cues explicitly provided in the document.

                                                           H.2      Cross-domain Applicability
G.2 Ontology-based KG Visualization
                                                           We present cross-domain case studies showing that
Figure 11 visualizes a portion of the Ontology-
                                                           the proposed rule-aware triplet extraction method
based KG constructed in Neo4j. Node colors distin-
                                                           does not depend on the standard document format
guish the document section structure from content-
                                                           of a specific organization. Table 14 shows the struc-
based entities. The red node represents the doc-
                                                           tured results obtained by applying the proposed
ument, orange nodes represent sections, yellow
                                                           method to one representative rule example from
nodes represent subsections, green nodes represent
                                                           ISO 10993-1 in the medical device domain and
lower-level section concepts, and blue nodes rep-
                                                           DIN EN 10027-1 in the steel domain. Although
resent entities extracted from the document. The
                                                           neither case is expressed as an explicit if–then state-
has_child and mention relations further show
                                                           ment, the conditions and consequences implied in
that the document section structure and content-
                                                           the sentence can be decomposed and consistently
based knowledge are integrated within a single
                                                           represented using section concepts, case nodes,
graph.
                                                           and has_condition/has_consequence relations.
                                                               6
                                                                https://mdcpp.com/doc/standard/
                                                           ISO10993-1-2018(E).pdf
                                                              7
                                                                https://sanyosteel.com/files/EN/EN%2010027-1.
                                                           pdf

                                                      33303
```

<!-- page 23 -->

```
Figure 11: Visualization of an Ontology-based KG using Neo4j.

Table 13: Cross-domain document characteristics used to illustrate the generalizability of the proposed framework.

             Document           Organization    Domain           Hierarchy depth   Conditional Rule
             A578/A578M         ASTM            Steel                   3                Yes
             API 2W             API             Steel                   3                Yes
             A6/A6M             ASTM            Steel                   3                Yes
             ISO 10993-1        ISO             Medical device          4                Yes
             DIN EN 10027-1     DIN             Steel                   2                Yes


These qualitative cases provide initial evidence that      scope is most effective when combined with the
the proposed representation can be applied beyond          condition–consequence structures preserved by the
the three benchmark documents to technical stan-           rule-aware KG.
dards with different organizational structures and
section structures. A broader quantitative evalua-         I.2   Scope Collision Case Study
tion across additional domains and document types          In Figure 12, Table S8.1 and Table S9.1 in ASTM
will be investigated in future work.                       A578/A578M both define the calibration hole di-
                                                           ameter according to plate thickness, and their table
I     Additional Analyses                                  structures and key terms are highly similar. How-
This section provides qualitative examples that            ever, because the two tables are located under dif-
demonstrate the importance of preserving scope             ferent supplementary requirements, even the same
paths based on section concepts for industrial stan-       thickness expression may correspond to different
dard document QA, as well as the importance of             rules. Thus, the key issue in this case is not simple
preserving logical structures in complex tables.           lexical matching, but correctly identifying which
                                                           section scope and table scope the query refers to.
I.1    Extended Component Ablation                            For example, Table S8.1 defines the calibration
Section 4.3.2 reports a representative subset of the       hole diameter for Ultrasonic Examination Using
component ablation results, while Table 15 presents        Flat Bottom Hole Calibration, whereas Table S9.1
the complete evaluation across all three benchmark         defines a separate calibration criterion for Elec-
documents. As shown in the table, the + Ontol-             troslag Remelted (ESR) and Vacuum-Arc Remelted
ogy + KG setting consistently achieves the best            (VAR) Plates. Therefore, even when superficially
overall performance across datasets. In contrast,          similar thickness ranges appear, the correct answer
ontology alone does not consistently improve over          may differ depending on which supplementary re-
the document-only setting, indicating that section         quirement the rule belongs to.

                                                     33304
```

<!-- page 24 -->

```
Table 14: Cross-domain case studies demonstrating the applicability of the proposed ontology construction method-
ology

  Document     Example Content                               Constructed Triplets
                                                             (Categorization_of_medical_devices, has_child,
               pi (scope path):                              General)
               Categorization of medical devices →           (General, mention, case1)
               General                                       (case1, has_condition_AND,
                                                             medical_devices_include_implanted_component)
  ISO
               xi :                                          (case1, has_condition_AND,
  10993-1
               Medical devices including both an             medical_devices_include_delivery_system)
               implanted component and a delivery            (case1, has_condition_AND,
               system used only during surgery should        delivery_system_used_during_surgical_procedure)
               be assessed separately.                       (case1, has_consequence,
                                                             implant_assessed_separately_from_delivery_system)
                                                             (Principles, has_child,
                                                             Allocation_of_steel_names)
                                                             (Allocation_of_steel_names, mention, case1)
               pi (scope path):
                                                             (case1, has_condition_OR,
               Principles → Allocation of steel names
                                                             steels_specified_in_European_Standards_EN)
  DIN EN                                                     (case1, has_condition_OR,
               xi :
  10027-1                                                    steels_specified_in_Technical_Specifications_TS)
               Steel names for steels specified in EN, TS,
                                                             (case1, has_condition_OR,
               and TR shall be allocated by the ECISS
                                                             steels_specified_in_Technical_Reports_TR)
               Technical Committee concerned.
                                                             (case1, has_consequence,
                                                             steel_names_allocated_by_the_ECISS_Technical
                                                             _Committee_concerned)




       Figure 12: Calibration hole diameter rules from ASTM A578/A578M that differ by section scope.


   Consider the following question: “What is the                 namely 200 mm < plate thickness ≤ 300 mm →
required hole diameter for ultrasonic examination                10 mm, leading to an incorrect answer. In contrast,
of plates with a thickness greater than 225 mm and               Ontology-based KG-RAG first identifies the flat-
up to 300 mm?” Because this question does not                    bottom-hole calibration context of Section S8 and
specify ESR/VAR plates, it should be interpreted                 then connects the condition 225 mm < plate thick-
according to the rule in Table S8.1, which covers                ness ≤ 300 mm with the result hole diameter = 22
flat-bottom-hole calibration, rather than Section S9.            mm within the corresponding table scope, thereby
Therefore, the correct answer is 22 mm.                          deriving the correct answer more reliably.
   Table 16 shows how the retrieval results differ                  This case shows that scope collision does not al-
across retrieval methods for this question. In this              ways appear as a failure of lexical retrieval. When
case, Text-only RAG directly retrieved the relevant              the query expression strongly matches a specific
row from Table S8.1 and returned the correct an-                 row, Text-only RAG can also retrieve the correct
swer, 22 mm. This is because the A578/A578M                      answer. However, without explicitly preserving sec-
document is relatively short, and the surface ex-                tion scope and table scope, the model can easily
pression of the query strongly matches the thick-                confuse the target rule with rules from other sup-
ness interval in the corresponding row. By con-                  plementary requirements that have similar table
trast, Document-to-Graph RAG returned only a                     structures. Therefore, the key issue is to preserve
summarized range expression for the relevant in-                 not only the value itself, but also the section scope
terval, failing to recover the exact hole diameter               under which the value is valid.
value. KG-based RAG retrieved evidence related
to 225 mm < plate thickness ≤ 300 mm; however,
because the section/table scope was not sufficiently
separated, it also retrieved a similar rule from S9,
                                                             33305
```

<!-- page 25 -->

```
Table 15: Complete component ablation results across all three benchmark datasets, averaged over three runs. The
best-performing setting for each dataset is shown in bold.

                 Dataset         Setting                 F1      BERTScore     BLEU     ROUGE
                                 Document            0.372          0.881       0.182     0.446
                                 + KG                0.601          0.924       0.362     0.607
                 A578/A578M
                                 + Ontology          0.315          0.869       0.156     0.379
                                 + Ontology + KG     0.719          0.951       0.460     0.725
                                 Document            0.377          0.884       0.159     0.495
                                 + KG                0.410          0.891       0.272     0.451
                 API 2W
                                 + Ontology          0.369          0.879       0.157     0.462
                                 + Ontology + KG     0.561          0.922       0.341     0.599
                                 Document            0.272          0.866       0.121     0.364
                                 + KG                0.325          0.863       0.160     0.354
                 A6/A6M
                                 + Ontology          0.166          0.830       0.078     0.208
                                 + Ontology + KG     0.546          0.907       0.509     0.578



I.3   Row-level Ambiguity Within a Large                      adjacent similar rows. This case demonstrates that,
      Table                                                   for QA over industrial specification documents, a
The case in Table 17 is based on a table on page              section-grounded ontology alone is not sufficient;
45 of the A6/A6M document. This case illustrates              it is also necessary to preserve the internal condi-
row-level ambiguity within a single large table,              tional structure of tables.
rather than a section scope issue. The query asks for
the area value corresponding to the specific metric
designation W920×588. However, the same table
contains many highly similar designations, such as
W920×586, W920×652, and W920×970, making
it essential to identify the correct row identity.
   In this case, Text-only RAG retrieves the overall
table context but fails to isolate the exact row cor-
responding to the target designation, and therefore
cannot generate the correct answer. Document-to-
Graph RAG also fails to preserve the row-level des-
ignation accurately due to summary-based retrieval,
incorrectly determining that the corresponding en-
try does not exist. In contrast, KG-based RAG
retrieves evidence containing designation_metric
= W920×588 and the corresponding row, case68,
thereby deriving the correct answer, 75,000 mm2 .
However, during this process, neighboring des-
ignations such as W920×586, W920×652, and
W920×970 are also retrieved, indicating that entity-
centric traversal can be vulnerable to row-level
noise.
   By contrast, Ontology-based KG-RAG first
grounds the query to the table section A2. Dimen-
sions of Standard Shape Profiles, and then links the
exact designation W920×588 to the corresponding
row-level result, area = 75,000 mm2 . That is, in this
setting, not only the section structure but also the
row identity and attribute–value relations within
the table are preserved, reducing confusion with

                                                    33306
```

<!-- page 26 -->

```
Table 16: Case study with condensed retrieval traces. The query requires resolving the correct table scope between
Table S8.1 and Table S9.1 in ASTM A578/A578M.

 Query: What is the required hole diameter for ultrasonic examination of plates with a thickness greater than 225 mm and up to
 300 mm?
 Gold: 22 mm (Table S8.1)
 Approach               Condensed Retrieval Trace                                                          Prediction
 Text-only RAG          Query Type: Table Lookup                                                           22 mm
 (gpt-5-mini            Retrieved clue: matched the table entry for Plate Thickness, in. [mm] > 9–12
 ada-002)               [> 225–300] and Hole Diameter, in. [mm] 7/8 [22].
                        Reasoning: directly retrieved the relevant calibration-hole table and returned the
                        corresponding metric hole diameter.
 Document-to-Graph Related Query Type: Graph-derived Summary Retrieval                                     200 to 250,
 RAG (GraphRAG)         Retrieved clue: returned a normalized interval expression, 200 to 250, excl, 250 excl, 250 to
                        to 300, excl.                                                                      300, excl
                        Reasoning: captured nearby thickness ranges through summary-level graph
                        retrieval, but failed to recover the exact table interval and its associated hole-
                        diameter value.
 KG-based RAG           Query Type: Entity-centered Graph Search                                           10 mm
 (MindMap)              Matched entities: case3, 225 mm < plate_thickness ≤ 300 mm, and related
                        calibration-hole entities.
                        Key evidence: retrieved the relevant condition 225 mm < plate_thickness ≤ 300
                        mm, but also retrieved competing cases from the ESR/VAR table, such as 200
                        mm < Plate Thickness ≤ 300 mm → Hole Diameter = 10 mm.
                        Reasoning: although the correct condition appeared in the retrieved triples, the
                        graph search did not sufficiently preserve the section/table scope, and the model
                        followed the S9 rule instead.
 Ontology-based
                        Query Type: Section-aware Rule Matching                                            22 mm
 KG-RAG (Ours)
                        Matched entities: Hole Diameter = 22 mm, 225 mm < plate_thickness ≤ 300
                        mm, and Ultrasonic Examination Using Flat Bottom Hole Calibration.
                        Key evidence: first resolved the query to the flat-bottom-hole calibration context
                        in Section S8, then matched the condition 225 mm < plate_thickness ≤ 300 mm
                        with the consequence hole_diameter = 22 mm.
                        Reasoning: preserved the table scope and condition–consequence structure,
                        avoiding confusion with the ESR/VAR-specific rule in Section S9.




                                                          33307
```

<!-- page 27 -->

```
Table 17: Case study with condensed retrieval traces. The query requires resolving the correct row identity within
the large Dimensions of Standard Shape Profiles table in ASTM A6/A6M.

 Query: What is the area in mm2 for the designation metric W920×588 in the dimensions of standard shape profiles?
 Gold: 75,000 mm2
 Approach               Condensed Retrieval Trace                                                           Prediction
 Text-only RAG          Query Type: Table Lookup                                                            I don’t know
 (gpt-5-mini            Retrieved clue: matched general phrases such as area in mm2 , designation
 ada-002)               metric, and dimensions of standard shape profiles.
                        Reasoning: retrieved the broad table context but failed to isolate the exact
                        row for W920×588, likely because visually and lexically similar rows such as
                        W920×586, W920×652, and W920×970 appeared nearby.
 Document-to-Graph Related Query Type: Graph-derived Summary Retrieval                                      I don’t know
 RAG (GraphRAG)         Retrieved clue: reported that no W920×588 entry was found in the provided
                        table summary.
                        Reasoning: the graph-level summary failed to retain the exact row-level desig-
                        nation, causing the model to treat the answer as unavailable despite the entry
                        existing in the table.
 KG-based RAG           Query Type: Entity-centered Graph Search                                            75,000 mm2
 (MindMap)              Matched entities: designation_metric = W920×588, A2. Dimensions of Stan-
                        dard Shape Profiles, case68, and nearby entities such as W920×586, W920×652,
                        and W920×970.
                        Key evidence: retrieved the correct row entity case68 and the neighbor fact
                        designation_metric = W920×588 → area = 75 000 mm2 .
                        Reasoning: despite retrieving several visually similar designations, the graph
                        search preserved the target designation entity and selected the associated area
                        value from the correct row.
 Ontology-based
                        Query Type: Row-aware Table Rule Matching                                           75,000 mm2
 KG-RAG (Ours)
                        Matched entities: A2. Dimensions of Standard Shape Profiles, designa-
                        tion_metric = W920×588, case68, and area = 75 000 mm2 .
                        Key evidence: first resolved the query to the standard-shape-profile table, then
                        matched the exact metric designation W920×588 to its row-level consequence
                        area = 75 000 mm2 .
                        Reasoning: preserved the table section, row identity, and attribute–value relation,
                        avoiding confusion with nearby designations such as W920×586, W920×652,
                        and W920×970.




                                                           33308
```

<!-- page 28 -->

```
J     Prompt Templates for Conditional-based triplet Extraction
    Table-Based Triplet Extraction Prompt
    Instruction
    You are an expert in constructing knowledge graphs. Your task is to extract knowledge triplets (subject–relation–object)
    from the given tabular content. The input content may include:

        • Tabular content (structured tables with conditions and permitted variations)
        • Table titles
        • Table captions appearing outside the table
    Output Format
       • Use the following structure for each triplet:
         <triplet> {subject} <subj> {object} <obj> {relation_name}
       • <subj> and <obj> are explicit boundary markers indicating the end of the subject and object spans, respectively.
         They are not natural language tokens but structural delimiters.
    Guidelines (Excerpt)
    1. Extract only semantically meaningful and domain-relevant relations.
    2. For enumerations or numerical constraints:
       • Capture requirement constraints (e.g., thickness < 3 mm).
       • Normalize all numerical values into SI units (e.g., millimeters, Celsius), even if the input uses mixed units.
    3. For tabular data with conditions:
       • If the input starts with the | character, treat it strictly as table data: do not apply any plain text rules, and only use
         table-specific rules.
       • When processing tables, the ONLY allowed relations are:
            – If there is only one condition → has_condition
            – If there are multiple conditions → has_condition_AND, has_condition_OR
            – If there is only one consequence → has_consequence
            – If there are multiple consequences → has_consequence_AND, has_consequence_OR
            – Do not use any other relation names.
       • Each cell in a table must be represented as a rule node (caseX).
            – For every non-empty cell, create a new case node (case1, case2, . . . ).
            – Each case node must include:
                  * all row labels as conditions,
                  * all column labels as conditions,
                  * and the cell value as the consequence.
       • When logical expressions contain both AND and OR, you must introduce a logic_groupX node.
            – Inside a logic_groupX, you must use ONLY one type of edge: either has_condition_AND, has_condition_OR,
               has_consequence_AND, or has_consequence_OR.
            – The logic_groupX itself must then connect to the case node (caseX) using the appropriate relation among the
               same four types.
            – Always preserve operator precedence by grouping first.
               Example: (A OR B) AND C → A and B are both connected to a logic_groupX with has_condition_OR; then
               this logic_groupX and C are connected to caseX with has_condition_AND.
            – Always include the column/row name together with the cell value when forming a condition or consequence.
    4. Always include the corresponding row or column name when forming a condition or consequence.
    5. Do not directly connect conditions to consequences; always connect them through a caseX or logic_groupX.
    6. Keep relation names consistent and in snake_case.
    7. Do not generate vague or trivial relations.
    Examples (Excerpt)
    • Example 1 - Unit Conversion
      Title: Dimensions -> Thickness
      Input: The plates shall have a minimum thickness of 3/8 in. [10 mm].
      Output: <triplet> plates <subj> 10 mm <obj> has_minimum_thickness

    • Example 2 - Table (Simple Condition)
      Title: Table -> Permitted Variation
      Input (excerpt):| Thickness Range | Thickness Difference | Minimum Number of Tension Tests |
                       | Under 10 mm | <= 2 mm | Two tests per heat |
      Output: <triplet> case1 <subj> thickness < 10 mm <obj> has_condition_AND
              <triplet> case1 <subj> thickness_difference <= 2 mm <obj> has_condition_AND
              <triplet> case1 <subj> two_tests_per_heat <obj> has_consequence


                                                               33309
```

<!-- page 29 -->

```
Now extract triplets from the following section:
Title: {title}
Input: {text}
Output:


Text-Based Triplet Extraction Prompt
Instruction
You are an expert in constructing knowledge graphs. Your task is to extract knowledge triplets (subject–relation–object)
from the given document section. The input content may include:
   • Plain text (technical specifications, requirements, descriptions)
   • Mathematical expressions (formulas, equations, definitions)
   • Enumerated content (lists, measurement conversions)
   • Tabular content (structured tables with conditions and permitted variations)
Output Format
   • Use the following structure for each triplet:
     <triplet> {subject} <subj> {object} <obj> {relation_name}
   • <subj> and <obj> are explicit boundary markers indicating the end of the subject and object spans, respectively.
     They are not natural language tokens but structural delimiters.
Guidelines (Excerpt)
1. Extract only semantically meaningful and domain-relevant relations.
2. For plain text:
   • Coverage or scope → (covers, applies_to)
   • Process or production → (produced_by, used_for)
   • Definitions → (stands_for, defined_as)
   • Specifications → (has_condition_AND, has_condition_OR, has_condition, has_consequence, has_consequence_OR,
     has_consequence_AND)
3. For mathematical formulas:
   • Variable definitions → (X <subj> Y <obj> stands_for)
   • Formula representation → (X <subj> formula <obj> calculated_by)
   • Component terms → (X <subj> Y <obj> includes_component)
   • Operations → (X <subj> Y <obj> divided_by / multiplied_by / added_to / subtracted_by)
4. For enumerations or units:
   • Capture requirement constraints (e.g., thickness ≥ 3 mm)
   • Always normalize numerical values into SI units (millimeters, Celsius, etc.) in the output triplets, even if the input
     uses mixed units.
5. When text starts with a numbering pattern (e.g., "1.", "2.1", "3.2.4"), do not extract that numeric label as a triplet. Only
   process the semantic content that follows.
6. Keep relation naming consistent (snake_case).
7. Use technical terms exactly as written in the input text.
8. Do not generate vague or trivial relations.
9. Do NOT output placeholder tokens such as "<relation>" or generic words like "relation". Always replace with an actual
   relation name (e.g., covers, produced_by, equivalent_to).
Examples (Excerpt)
• Example 1 – Unit Conversion
  Title: Dimensions -> Thickness
  Input: The plates shall have a minimum thickness of 3/8 in. [10 mm].
  Output: <triplet> plates <subj> 10 mm <obj> has_minimum_thickness
• Example 2 – Formula
  Title: Supplementary Requirements -> Maximum Carbon Equivalent for Weldability
  Input: CE = C + Mn/6 + (Cr + Mo + V) /5 + (Ni + Cu) /15
  Output: <triplet> CE <subj> carbon equivalent <obj> stands_for
           <triplet> CE <subj> C + Mn/6 + (Cr + Mo + V) /5 + (Ni + Cu) /15 <obj> calculated_by
           <triplet> carbon equivalent <subj> C <obj> includes_component
           <triplet> carbon equivalent <subj> Mn <obj> includes_component
• Example 3 – Conditional Requirement
  Title: Heat Treatment
  Input: If the plate thickness exceeds 2 in. [50 mm], heat treatment shall be required.
  Output: <triplet> case1 <subj> plate thickness > 50 mm <obj> has_condition


                                                           33310
```

<!-- page 30 -->

```
<triplet> case1 <subj> heat treatment <obj> has_consequence

Now extract triplets from the following section:
Title: {title}
Input: {text}
Output:




                                                     33311
```
