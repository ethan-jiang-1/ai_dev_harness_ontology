
<!-- page 1 -->
Where Search Agents Go Off the Rails: Graph-Grounded Step-Level Verification
                                                                                 Hyeseo Jeon∗1 , Seonho Yoo∗2 , Jay-Yoon Lee†1
                                                                                                  1
                                                                                                Seoul National University
                                                                                                   2
                                                                                                     Korea University
                                                                               {doupari,lee.jayyoon}@snu.ac.kr, leoyoo2004@korea.ac.kr




                                                                      Abstract                                   Question: Who is the spouse of the actress who plays the Queen of Hearts
arXiv:2611.06662v1 [cs.AI] 4 Nov 2026




                                                                                                                 in Alice in Wonderland?
                                          Search-augmented reasoning systems suffer from unsupported
                                                                                                                   Step 1
                                          intermediate claims and evidence-use failures, even when                I need to find the spouse of the actress who plays the Queen of Hearts in Alice
                                          yielding correct final answers. Reliable step-level auditing                                             in Wonderland.
                                          requires evaluating three distinct axes: whether the evidence            Retrieve 1:     Document Supported
                                                                                                                  Queen of Hearts (Alice's Adventures in Wonderland): The Queen of Hearts is
                                          D covers the question Q (Q ↔ D), whether the reasoning T                fictional character from the book "Alice's Adventures in Wonderland" by the
                                          addresses the question (Q ↔ T ), and whether the reasoning is           writer Lewis Carroll. Queen of Hearts played by Helena Bonham Carter …
                                          factually grounded in the evidence (D ↔ T ). However, Exist-              Step 2:    Grounded Reasoning
                                          ing methods typically assess either the intrinsic validity of rea-         I found out that the actress who plays the Queen of Hearts in Alice in
                                          soning steps or their support against a given evidence context,           Wonderland is Helena Bonham Carter. Now I need to find her spouse.
                                          without jointly diagnosing question requirements, temporally            Retrieve 2: Document Unsupported
                                                                                                                  (Helena Bonham Carter): Helena is descended on her father's side from John
                                          available evidence, and reasoning claims over an evolving               Bonham Carter, Member of Parliament. Helena's paternal great- grandfather
                                          search trajectory. Although these verifiers often achieve high           was H. H. Asquith, 1st Earl of Oxford and Asquith and Prime Minister …
                                          precision when predicting an error, they exhibit substantially            Step 3: Ungrounded Reasoning
                                          lower recall and thus leave many erroneous trajectories unde-            I found out that the spouse of the actress who plays the Queen of Hearts in
                                          tected. This is particularly problematic for step-level auditing,             Alice in Wonderland is Tim Burton. Now I can provide answer.
                                          where a missed error can propagate to subsequent retrieval               Predicted answer
                                                                                                                                            Tim Burton correct, yet unsupported
                                          and reasoning.
                                          We introduce GraphRail, a generative-judge-free frame-
                                          work that decomposes each question into structured require-          Figure 1: An unsupported intermediate claim can influence
                                          ment triples and represents retrieved evidence and reason-           subsequent retrieval and reasoning. Final-answer evaluation
                                          ing claims in the same claim form across the Q–D–T rela-             alone does not reveal when the trajectory loses evidence.
                                          tions. GraphRail diagnoses missing or unused evidence, un-
                                          resolved requirements, and grounded, unsupported, or con-
                                          flicting claims without using a gold answer or asking another
                                          LLM to generate a verification judgment. Across three multi-         reasoning over multiple turns. At any turn, the trajectory
                                          hop QA benchmarks and three search-augmented reasoning               may be in one of following states: the required evidence may
                                          frameworks, GraphRail achieves the strongest Recall, F1 , F6         not yet have been retrieved, the evidence may be available
                                          scores in all evaluated offline settings, substantially outper-      but unused in reasoning, or the model may have asserted an
                                          forming the generative verifier baselines in recall. Beyond          unsupported claim. These states call for different interven-
                                          offline auditing, the same diagnoses can be converted into           tions—additional retrieval, reconsideration of the available
                                          structural feedback that improves online reasoning in several        evidence, or revision of the unsupported claim—yet cur-
                                          settings. These results demonstrate that restricting LLMs to         rent systems rarely distinguish among them. Evaluation of
                                          structured extraction and verifying with explicit cross-graph        these states is obscured by final-answer metrics such as Ex-
                                          comparisons provides an effective and traceable alternative to
                                          open-ended generative judgment.
                                                                                                               act Match and F1. Such metrics indicate whether an answer
                                                                                                               matches a reference, but not whether the evolving reasoning
                                                                                                               remains relevant to the question and supported by the re-
                                                                  Introduction                                 trieved context. Furthermore, a correct final answer may still
                                        Search-augmented reasoning systems repeatedly alternate                be reached through an ungrounded shortcut such as Figure 1.
                                        between reasoning and retrieval before producing a final an-           Since an early unsupported claim can influence subsequent
                                        swer. Frameworks such as Search-R1 (2025) and ReSearch                 searches and conclusions, step-level verification is therefore
                                        (2026) allow large language models (LLMs) to generate                  important for auditing whether a trajectory remains aligned
                                        search queries, inspect retrieved documents, and continue              with the question requirements and grounded in the evidence
                                                                                                               available at each step.
                                           ∗
                                               These authors contributed equally.                                 Thus, reliable step-level verification requires jointly con-
                                           †
                                               Corresponding author.                                           sidering three components: the question, the retrieved docu-

<!-- page 2 -->
Question: Who is the spouse of the actress who plays the Queen of Hearts in Alice in Wonderland?

               Reasoning Model (T1)                                                          Reasoning Model (T2)                                                     Reasoning Model (T3)
    I need to find the spouse of the actress who                  Doc               I found out that the actress is Helena                 Doc             I found out that the spouse of the actress
       plays the Queen of Hearts in Alice in                                                  Bonham Carter.                                               who plays the Queen of Hearts is Helena
                                                                  (D1)                                                                    (D2)
           Wonderland. I’ll search for it.                                             Now I need to find her spouse.                                      Bonham Carter is Tim Burton.


                                                                                                                                                                                      G{i}X : i-th triple in GX
                                                                                  Graph Extractor (Q, Tt , D≤ t → G{i}{Q, D,                                                 Entity from Question
              GQ extracted once at the start                       GD extracted each turn and accumulates )                       GT extracted each turn                     Entity from Reasoning
                                                                                                              T}
               Question Graph (requirements)                                GD ≤ t ← D1 ∪ D2∪ … ∪ Dt                        Reasoning graph of current turn only
                                                                                                                                                                             Entity from Document


            Question Graph                                    Q          T Coverage                                   Q        D Support                         D       T Value Consistency
                (requirements)                 (Does the current claim address the requirement?)        (Is the requirement supported by evidence?)                 (Do the recovered values agree?)

  G{1}Q : (Queen of Hearts, played by, ENT1)                  G{1}Q                                                G{1}Q                                            G{1}T3                       G{2}T3
                                                                                 G{2}Q                                                 G{2}Q                         plays Queen                      Tim
                                                   Queen                                                 Queen
           Queen     Played    ENT 1                of
                                                             Played       ENT 1 spouse ENT 2
                                                                                                          of
                                                                                                                   Played     ENT 1 spouse ENT 2           Helena           of         Helena spouse Burton
            of                                                 by                                                    by                                                    Hearts
           Hearts      by     (actress)            Hearts                (actress)     (answer)          Hearts              (actress)     (answer)


     G{2}Q : (ENT1, spouse, ENT2[answer])                G{1}T3                     G{2}T3
                                                          plays Queen                                                          plays   Queen                                        plays   Queen
                                                                                            Tim
           ENT 1 spouse ENT 2                   Helena           of          Helena spouse Burton         G{n}D ≤ 2
                                                                                                                      Helena            of
                                                                                                                                                               G{n}D ≤ 2 Helena              of
                                                                Hearts                                                                 Hearts                                               Hearts
          (actress)     (answer)

                                                            Both requirements addressed                       Spouse evidence not yet retrieved             Actress value agrees; spouse value not compared



      ENT1, ENT2 are unknown entity slots and are                                        Q      T                  Per-requirement Diagnosis
                                                                                                                                                             Q       T
         excluded from all alignment scoring                                             Q      D                                                            Q       D              UNSUPPORTED
                                                                             G{1}Q :                          GROUNDED
                                                                                                                                                 G{2}Q :
                (Answer-agnostic)                                                        D      T                                                            D       T



Figure 2: Overview of GraphRail. Question requirements, retrieved evidence, and reasoning claims are compared through the
three complementary Q–D–T graph relations, enabling answer-agnostic diagnosis of evidence support, reasoning coverage,
and value consistency without relying on an LLM-as-a-judge.


ments, and the model’s reasoning. We represent these compo-                                                  Conflict with retrieved evidence. This alignment proce-
nents as Q, D, and T respectively, and verify three relations:                                               dure is answer-independent: unknown answer slots are ex-
Q ↔ D, Q ↔ T , and T ↔ D. The Q ↔ D relation checks                                                          cluded from alignment, and no reference answer is used to
whether the retrieved documents contain the evidence re-                                                     select or verify a candidate. The same diagnosis supports
quired by the question. The Q ↔ T relation checks whether                                                    both offline and online use. Offline auditing localizes where
the reasoning addresses that requirement. The T ↔ D re-                                                      completed trajectories lose evidentiary support, while online
lation checks whether the claims made in the reasoning are                                                   verification provides structural feedback before the agent’s
supported by the retrieved evidence.                                                                         next reasoning step.
                                                                                                                Most importantly, GraphRail does not use LLM as a judge.
   To the best of our knowledge, existing methods verify                                                     The role of the LLM in GraphRail is restricted to con-
only part of this structure by focusing on step-level reason-                                                strained graph extraction. It is not asked to decide whether
ing, evidence grounding, or collapsing the three components                                                  another model is correct or to generate an open-ended verifi-
into a single generative judgment. To address these limita-                                                  cation judgment. This design confines model uncertainty to
tions, we introduce GraphRail, a requirement-centered and                                                    a bounded information-extraction stage and makes the sub-
temporally grounded auditing graph framework for step-level                                                  sequent diagnosis traceable to explicit cross-graph compar-
verification. GraphRail converts the question, retrieved docu-                                               isons. As a result, GraphRail provides verification diagnosis
ments, and reasoning statements into structured triple graphs.                                               without introducing a second generative reasoning loop or
The question graph encodes the information required by the                                                   relying on the verifier’s parametric knowledge.
query, leaving answer entities as unknown entities; the doc-                                                    Our main contributions are as follows:
ument graph extracts facts in the retrieved evidence; and the
reasoning graph extracts claims by the model. GraphRail                                                           • We formulate verification of evolving search trajecto-
then applies an explicit coarse-to-fine alignment procedure                                                         ries as a requirement-centered diagnosis over question
across the three Q–D–T relations. For each question re-                                                             requirements, temporally available evidence, and current
quirement, GraphRail combines the three pairwise signals                                                            reasoning claims, separating missing or unused evidence
into an actionable diagnosis: evidence may be Missing or                                                            from grounded, unsupported, and conflicting claims.
Unused, an unresolved requirement may remain Open, and                                                            • We propose GraphRail, a gold-answer-free verification
a concrete claim may be Grounded, Unsupported, or in                                                                framework that confines the LLM for structured graph

<!-- page 3 -->
extraction and performs diagnosis through explicit cross-                                       Hotpot 2Wiki Musique
   graph alignment. It can verify existing search-augmented
   reasoning models without modifying their parameters or          No Error                          45.2    17.4       6.2
   architecture.                                                                          Error Cases
 • We present a failure-mode analysis across three multi-hop       Incorrect Reasoning
   question-answering benchmarks and evaluate GraphRail              Given gold document             6.8      7.0       9.4
   as both an offline trajectory auditor and an online source        Given irrelevant document       14.8    38.4      33.8
   of targeted structural feedback.                                  Given no evidence               13.0    14.8      21.6
                                                                   Search Query Failure              3.0     12.6      10.6
                     Related Works                                 Hop Decomposition Failure         5.0     1.8       10.0
Process and Evidence Verification. Process verification            Decoding Failure                  3.0     2.4        1.8
evaluates intermediate reasoning rather than only final out-       Others                            9.2     5.6        6.6
puts. Foundational process reward models, developed and            Accuracy (EM)                     56.2    38.8      11.2
evaluated largely on mathematical reasoning, assign correct-       Average Model Steps               2.57    3.53      3.58
ness scores to individual solution steps for verification or
training (Lightman et al. 2024; Wang et al. 2024). Process-       Table 1: Reasoning analysis for all samples. Most step-level
reward-guided search uses such signals to select promis-          errors arise from document hallucinations and become more
ing reasoning trajectories (Zhang et al. 2024), while graph-      frequent as average model steps increase.
based verifiers model dependencies among steps or alterna-
tive reasoning paths (Cao 2024; Fang et al. 2026). Socratic-                                       Hotpot 2Wiki Musique
PRMBench (2025) further evaluates whether process veri-
fiers detect errors across systematic reasoning patterns. Com-     No Error                          80.4    44.9      56.3
plementary work examines whether a final prediction actu-                                 Error Cases
ally depends on the stated reasoning chain (Paul et al. 2024).
                                                                   Incorrect Reasoning
These approaches primarily evaluate the internal correctness,
                                                                     Given gold document             2.5      3.6      0.0
structure, or causal use of reasoning, rather than whether a
                                                                     Given irrelevant document       4.3     29.9      9.1
search agent’s verbal claims are supported by the evidence
                                                                     Given no evidence               11.3    21.6      31.0
available when they are produced.
                                                                   Search Query Failure              0.4     0.0       0.0
   Evidence-grounding methods instead connect generated
                                                                   Hop Decomposition Failure         0.7     0.0       3.6
content to external sources. Prior work evaluates citation
                                                                   Decoding Failure                  0.4     0.0       0.0
support at the answer level (Gao et al. 2023), introduces self-
reflection over retrieved evidence at the generation-segment
level (Asai et al. 2024), or penalizes unsupported reasoning      Table 2: Step-level reasoning analysis among samples with
steps against a provided evidence set (Gui et al. 2026). Graph-   correct final answers. EM does not imply grounded reasoning
based approaches also verify complex claims through multi-
hop evidence (Jeon and Lee 2025) or interleave knowledge-
graph retrieval with stepwise verification and plan revision      search queries (Wen, Dong, and Dou 2026), or provide hop-
(Zhao et al. 2026). While these works establish increasingly      aware benchmarks for diagnosing retrieval–reasoning fail-
fine-grained grounding, they generally verify a step, seg-        ures (You, Yu, and Zhang 2026). These approaches primarily
ment, or claim against a given evidence context. GraphRail        target correction, policy control, or benchmark-specific anal-
instead audits an evolving search trajectory by jointly com-      ysis. GraphRail instead converts explicit Q–D–T diagnoses
paring question requirements, temporally available retrieved      into predefined feedback templates, enabling online inter-
evidence, and current reasoning claims. Its Q–D–T diag-           vention without retraining the underlying agent or asking
nosis distinguishes missing or unused evidence from open,         another LLM to generate an open-ended critique.
grounded, unsupported, and conflicting reasoning rather than
reducing verification to a single correctness or support judg-                    Failure Mode Analysis
ment.
                                                                  We analyze step-level reasoning failures across HotpotQA
Search-Process Control and External Feedback. Prior               (2018), 2WikiMultihopQA (2020), and MuSiQue (2022)
studies show that intrinsic self-correction can be unreli-        using Search-R1 (2025) with a BM25 retriever. With hu-
able or even degrade reasoning performance (Valmeekam,            man evaluation of 500 samples per dataset guided by LLM-
Marquez, and Kambhampati 2023; Stechly, Marquez, and              generated pseudo-labels, we group trajectories into six high-
Kambhampati 2023; Huang et al. 2024). External-feedback           level categories. No Error denotes valid, evidence-grounded
methods therefore use verbal reflection, iterative refinement,    reasoning. Incorrect Reasoning is subdivided by the evidence
tool-assisted critique, or process rewards to revise model        source: given gold document covers insufficient reasoning
outputs and reasoning paths (Shinn et al. 2023; Madaan            while containing gold document; given retrieved document
et al. 2023; Gou et al. 2024; Zhang et al. 2024). Search-         captures misattribution from the retrieved document; and
specific methods further learn when to stop retrieval (Park,      given no evidence covers unsupported answers from fabri-
Cho, and Lee 2025), supervise and refine intermediate             cated claims (hallucination). Search Query Failure denotes

<!-- page 4 -->
HotpotQA                      2WikiMultihopQA               MuSiQue
                                              P       R      F1     F6         P       R    F1     F6      P      R      F1     F6
                                0.5B         56.0 90.1      69.1    88.6     86.3 90.1     88.2   90.0    94.4 97.2     95.8   97.1
                   Ours         4B           58.1 96.0      72.4    94.3     87.4 90.8     89.1   90.7    94.3 98.5     96.4   98.4
                                7B           57.7 95.3      71.9    93.7     87.1 90.1     88.6   90.0    94.6 96.8     95.7   96.7
     Search-R1
                   Self-RAG     7B           66.5 60.9      63.6    61.0     87.4 78.9     82.9   79.1    95.6 87       91.1   87.2
                   IBM-Granite 8B            73.9 63.1      68.1    63.4     92.3 86.7     89.4   86.8    97.1 79.7     87.5   80.1
                   GPT-4.1-mini –            82.8 56.2      67.0    56.7     97.0 62.2     75.8   62.8    98.0 61.2     75.3   61.8
                                0.5B         48.4 85.4      61.8    83.7     80.8 87.4     84.0   87.2    87.1 93.3     90.1   93.1
                   Ours         4B           48.9 87.1      62.7    85.3     80.5 86.8     83.6   86.6    87.6 95.6     91.4   95.4
                                7B           49.4 88.0      63.3    86.2     82.1 88.7     85.3   88.5    87.8 94.7     91.1   94.5
     ReSearch
                   Self-RAG     7B           53.2 74.7      61.7    73.9     78.0 84.7     81.2   84.5     89 89.4      89.2   89.4
                   IBM-Granite 8B            61.9 57.9      59.8    58.0     88.1 77.7     82.6   77.9    89.7 76.5     82.6   76.8
                   GPT-4.1-mini –            80.4 31.8      45.6    32.3     92.0 46.2     61.5   46.8    95.6 44.9     61.1   45.6
                                0.5B         63.6 87.7      73.7    86.8     81.1 85.6     83.3   85.5    96.4 94.8     95.6   94.8
                   Ours         4B           65.0 93.4      76.6    92.3     81.9 89.1     85.3   88.9    96.4 94.6     95.5   94.6
                                7B           65.6 92.8      76.8    91.8     81.6 86.6     84.0   86.5    96.5 96.7     96.6   96.7
     ReAct
                   Self-RAG     7B           62.8 47.8      54.3    48.1     77.2 65.1     70.6   65.4    96.3 69.6     80.8   70.1
                   IBM-Granite 8B            65.6 46.2      54.2    46.6     80.8 63.0     70.8   63.4    97.7 60.5     74.7   61.1
                   GPT-4.1-mini –            85.2 38.1      52.6    38.7     91.3 45.1     60.3   45.7    99.6 47.0     63.8   47.7

Table 3: Offline GraphRail verification performance across search-augmented reasoning frameworks. P, R, F1 , and F6 denote
precision, recall, Fβ (β = 1, 6) where higher beta considers Recall with higher weight. respectively; GraphRail uses different
model sizes of graph extractors: Qwen2.5-0.5B-Instruct, Qwen3-4B-Instruct-2507, and Qwen2.5-7B-Instruct, denoted as 0.5B,
4B, and 7B. We compare against generative evaluators conditioned on the evidence available before reasoning step t (Q, D<t , Tt ).


repeated failed queries. Hop Decomposition Failure includes                GraphRail
wrong multihop question decomposition errors. Decoding                     Graph Representation. GraphRail represents the ques-
Failure captures degenerate outputs. Others covers trajecto-               tion, retrieved evidence, and current reasoning step as triple
ries that are close to correct but fail during answer extraction.          graphs GQ , GD , and GTt . We use GD<t and GD≤t to de-
   Tables 1 and 2 show that process-level errors arise from                note the evidence available before and after retrieval at turn
multiple sources. As reasoning requires more steps, error-                 t. Each graph consists of triples τ = (h, r, o), where h, r,
free trajectories become rarer, while incorrect reasoning and              and o denote the head entity, relation, and object entity re-
query failures become more frequent. Even correct final an-                spectively, separated by [SEP] token in sentence. Unknown
swers can contain flawed intermediate reasoning, indicating                answer entities in the question are represented by placehold-
that final-answer evaluation alone is insufficient.                        ers ENTk , so alignment is performed only over the known
                                                                           fields of each question requirement. The question graph is
   This motivates verifying each reasoning step with respect
                                                                           constructed once, the document graph accumulates evidence
to three relations: question, retrieved evidence, and model’s
                                                                           across turns, and the reasoning graph is constructed at each
reasoning. The question–document relation checks evidence
                                                                           step.
coverage, the question–reasoning relation checks whether
the reasoning follows the intended requirements, and the                   Verification Framework. GraphRail performs require-
reasoning–document relation checks whether the reasoning                   ment centered verification across the question, document,
is grounded in evidence. Since each relation diagnoses dif-                and reasoning graphs. For each question requirement qi ∈
ferent failures, reliable step-level verification must consider            GQ , the question–document (Q–D) relation checks whether
three pairwise relations.                                                  relevant evidence has been retrieved, while the question–
                                                                           reasoning (Q–T ) relation checks whether the current rea-
                                                                           soning addresses the requirement. When the aligned docu-
                           Method                                          ment and reasoning triples provide concrete values for the
                                                                           same unknown slot, the reasoning–document (D–T ) rela-
                                                                           tion checks whether those values agree. GraphRail combines
We first introduce the graph representation used to encode the
                                                                           these signals into one of six diagnostic states: Conflict,
question, evidence, and reasoning. We then describe the three
                                                                           Unsupported, Grounded, Unused, Open, and Missing, as
components of the verification framework: (1) cross-graph
                                                                           summarized in Table 4.
alignment, (2) joint requirement diagnosis, and (3) auxiliary
claim grounding. Finally, we explain how this framework is                 Cross-Graph Alignment. GraphRail uses a shared align-
applied to offline and online verification.                                ment operator for the Q–D and Q–T relations to robustly

<!-- page 5 -->
State             Q–D Q–T             D–T         Additional Condition                         Interpretation
 Conflict           Yes    Yes Disagree Both aligned triples provide different concrete The reasoning contradicts the avail-
                                         values for the same unknown slot.                  able evidence.
 Unsupported         No    Yes    –      The reasoning provides a concrete value, but The reasoning introduces an unsup-
                                         no supporting document value is available.         ported claim.
 Grounded           Yes    Yes Agree / – No value conflict is detected; fully specified re- The requirement is covered by both ev-
                                         quirements do not require unknown-slot com- idence and reasoning.
                                         parison.
 Unused             Yes    No     –      Supporting evidence is available, but the rea- Relevant evidence has been retrieved
                                         soning does not address the requirement.           but remains unused.
 Open                No    Yes    –      The reasoning addresses the requirement with- The requirement remains unresolved.
                                         out asserting a concrete unsupported value.
 Missing             No    No     –      Neither supporting evidence nor aligned rea- The requirement is not covered by the
                                         soning is available.                               current trajectory.

Table 4: Top-down requirement-level diagnosis based on Q–D support, Q–T coverage, and D–T value consistency. Q–D and
Q–T indicate whether a question requirement is aligned with a supporting document triple and a reasoning claim, respectively,
while D–T compares the concrete values recovered for the same unknown slot. “–” indicates that D–T comparison is not
applicable. Because some conditions overlap, the states are evaluated from top to bottom, and the first applicable state is
selected.


match evidence and reasoning. Given a question require-                   known in their alignment. Thus, only uninstantiated place-
ment qi ∈ GQ and a candidate graph GC ∈ {GD , GTt }, the                  holders are excluded, and a value recovered by the current
operator identifies the candidate triple that best matches the            match does not affect its alignment score. This separates
known fields of qi . Unknown fields in qi are excluded from               requirement matching from answer-value comparison.
alignment.
   GraphRail first linearizes each triple and retrieves the top-          Joint Requirement Diagnosis GraphRail combines Q–D
K candidates with the highest semantic similarity to the                  support, Q–T coverage, and D–T value consistency to di-
question requirement. The shortlisted candidates are then                 agnose each question requirement. For a requirement with
compared at the field level. Let qi = (hi , ri , oi ) and c =             an unknown slot, usable document support must provide a
(hc , rc , oc ). To consider reversed subject–object orientations         concrete value for that slot.
introduced during graph extraction, each known entity field                  The six states in Table 4 are evaluated in top-down priority
is compared with both entity positions in c, while relations              order. As some conditions overlap, the first applicable state
are compared directly:                                                    is selected. A D–T value mismatch is labeled Conflict,
                                                                          while a concrete value recovered through Q–T without cor-
         sh (qi , c) = max{sim(hi , hc ), sim(hi , oc )}                  responding Q–D support is labeled Unsupported. If neither
         so (qi , c) = max{sim(oi , oc ), sim(oi , hc )}         (1)      condition applies, the remaining states distinguish whether
                                                                          the requirement is covered by the document graph, the rea-
         sr (qi , c) = sim(ri , rc )                                      soning graph, both, or neither.
   Entity fields are compared across both positions to handle                The D–T comparison applies only when the requirement
reversed head–object order, while relation fields are com-                contains an unknown answer slot and both aligned triples
pared directly to preserve predicate consistency. Let F(qi , c)           provide concrete values for that slot. Fully specified require-
denote the fields that are known in qi and available for com-             ments are diagnosed using Q–D support and Q–T coverage.
parison with c. GraphRail scores a candidate by its weakest               Auxiliary Claim Grounding In addition to requirement-
evaluated field. Among the top-K candidates, it selects the               centered diagnosis, GraphRail applies an auxiliary ground-
highest-scoring candidate:                                                ing check to additional concrete claims introduced during
                                                                          reasoning. Each eligible claim is compared with the available
                A(qi , c) =      min         sf (qi , c)                  document graph using the same semantic retrieval and field-
                              f ∈F (qi ,c)
                                                                 (2)      level matching components as cross-graph alignment. For
                c∗i = arg max A(qi , c)                                   conflict detection, structural compatibility and value agree-
                      c∈CK (qi ;GC )
                                                                          ment are evaluated separately: candidate document triples
   The alignment is accepted when A(qi , c∗i ) ≥ θ. Using the             are first matched using the shared entity and relation fields,
minimum field score requires every known field to match                   after which their concrete values are compared. The claim
sufficiently well, preventing one strong field from masking               is checked against the evidence available at the correspond-
a mismatch in another. When an accepted candidate fills an                ing auditing stage: GD<t offline and GD≤t online. Eligi-
uninstantiated placeholder, the recovered value is propagated             ble claims must be fully instantiated and explicitly asserted;
to other requirements sharing that placeholder and treated as             triples containing unknown fields or merely restating the

<!-- page 6 -->
question are excluded. A claim is labeled Unsupported                                          Hotpot     2Wiki     MuSiQue
when no compatible document evidence supports the as-
serted value, and Conflict when structurally compatible                                       EM F1 EM F1 EM F1
evidence provides a different concrete value. This auxiliary                 Vanilla –    56.6 63.0 38.8 42.3 11.2 17.4
check extends grounding verification to additional interme-                          0.5B 57.4 63.5 46.2 49.3 13.4 20.0
                                                                   Search-R1
diate assertions.                                                            Ours 4B 57.4 63.9 45.8 48.8 14.6 20.5
                                                                                     7B 57.8 63.8 46.4 49.4 13.6 19.7
Offline GraphRail Verification GraphRail audits a com-
pleted trajectory using only the evidence available at the                  Vanilla –    56.4 64.0 49.4 52.0 19.4 28.0
time each reasoning step was generated. At turn t, claims in                        0.5B 58.0 64.8 53.6 55.7 19.6 28.0
                                                                   ReSearch
GTt are grounded against GD<t , which contains only evi-                    Ours 4B 59.6 66.8 53.6 55.8 17.6 26.2
dence retrieved before that reasoning step. Newly retrieved                         7B 55.6 63.9 53.0 55.4 19.4 27.7
document triples are added for subsequent turns, but later                     Vanilla –    42.0 47.9 42.8 45.2 7.6 13.0
evidence cannot retrospectively support an earlier claim.                              0.5B 40.2 46.1 41.4 44.1 9.2 14.2
   The offline audit consists of two stages. First, a per-turn     ReAct
                                                                               Ours 4B 39.0 46.0 39.8 43.1 10.0 14.3
grounding audit detects Unsupported and Conflict claims                                7B 40.4 46.5 41.0 43.6 11.0 14.8
as the trajectory unfolds. Second, after the final turn, a
requirement-level coverage audit identifies Unused require-       Table 5: Online GraphRail results across search-augmented
ments, for which supporting evidence was retrieved but not        reasoning frameworks. Without directly overriding in the
used in reasoning, and Missing requirements, for which the        model’s reasoning process, structural feedback can improve
required evidence was never retrieved. A trajectory is marked     EM/F1.
as erroneous if any turn contains an Unsupported or Con-
flict claim, or if the final coverage audit contains a Missing
requirement. Unused is retained as a diagnostic state but is
not treated as a case-level error because the relevant evidence   build 4,500 instances from HotpotQA (1,000), 2WikiMulti-
is already available.                                             hopQA (1,500), and MuSiQue (2,000). We then fine-tune
                                                                  the extractors for three epochs with LoRA (r = 16, α = 32,
Online GraphRail Verification In the online setting,              dropout = 0.1), using a learning rate of 10−4 on a single
GraphRail evaluates each reasoning step against the evidence      NVIDIA RTX PRO 6000 GPU.
accumulated through the current turn, GD≤t , and returns the
resulting diagnosis before the agent takes its next action.       Verification. GraphRail embeds triples with BGE-large-
Unlike offline auditing, this setting uses newly retrieved evi-   en-v1.5, retains the top K = 3 candidates, and accepts align-
dence immediately to guide subsequent reasoning.                  ments with a field-level score of at least θ = 0.60.
   Each diagnostic state is mapped to a predefined feedback       Evaluation Data. We audit Search-R1, ReSearch, and Re-
template: Missing and Open indicate that additional evi-          Act on HotpotQA, 2WikiMultihopQA, and MuSiQue using
dence is needed, Unused indicates that retrieved evidence         500 vanilla trajectories per framework–dataset pair. All sys-
should be incorporated into the reasoning, and Unsupported        tems use BM25 retrieval over the Wikipedia-2018 dump.
and Conflict indicate that a concrete claim should be re-         Since these benchmarks do not provide trajectory-level er-
considered. Grounded requires no corrective feedback. The         ror labels, we manually annotate the evaluated trajectories
selected template is appended to the input containing the next    to construct human reference labels for offline verification.
retrieved document, providing verification steering guidance      Search-R1 trajectories are additionally categorized by failure
without directly generating or overriding the model’s subse-      type for the failure-mode analysis.
quent search and reasoning actions.
                                                                  Results
                      Experiments
                                                                  Offline GraphRail Verification Table 3 evaluates trajec-
Experimental Setup                                                tory level error detection against human reference labels.
Graph Extractor. We fine-tune separate question, doc-             Recall is particularly important for offline verification be-
ument, and reasoning extractors as LoRA adapters over             cause a missed error allows an unsupported, conflicting, or
a shared base model. We evaluate Qwen2.5-0.5B-Instruct,           incomplete trajectory to remain undetected. Following (Song
Qwen3-4B-Instruct-2507, and Qwen2.5-7B-Instruct. The              and Lee 2026), we note that multi-hop QA is particularly sen-
document extractor outputs factual triples from retrieved pas-    sitive to missing required evidence and that recall-weighted
sages, the question extractor produces requirement triples        Fβ better reflects answerability than precision alone. Be-
with ENTk placeholders, and the reasoning extractor ex-           cause missed trajectory errors can remain undetected and
tracts claims asserted in each reasoning step.                    affect subsequent reasoning, we report F6 to place greater
   To construct supervision, we first collect Search-R1 tra-      emphasis on recall while still penalizing false positives.
jectories and prompt Qwen2.5-7B-Instruct separately for the          GraphRail achieves the highest F6 across all framework–
question, document, and reasoning extraction tasks. The re-       dataset pairs, driven by consistently strong recall. The im-
sulting task-specific graphs are used as supervision for train-   provement is especially pronounced on MuSiQue, where
ing the corresponding extractors. For each extraction task, we    GraphRail maintains recall above 93 across all evaluated

<!-- page 7 -->
Decode                rates an undelimited Observation: from a constrained
 Method               Hotpot 2Wiki MuSiQue Tokens                Action: search[...] slot, causing feedback to blend
 Ours (0.5B)           1.18s      1.28s   1.19s      1,503       with retrieved evidence and requiring its translation into the
 Ours (4B)             3.11s      3.43s   3.17s      1,531       action format. This interface overhead limits the benefit of
 Ours (7B)             4.13s      4.59s   4.18s      1,532       feedback when there is less room for correction.
 Self-RAG (7B)         0.26s      0.35s   0.33s       163
 IBM-Granite (8B)      0.17s      0.20s   0.21s        3         Offline Latency Table 6 reports warmed-up end-to-end
 GPT-4.1-mini          2.28s      2.83s   3.14s        53        latency per trajectory. For all methods, latency is averaged per
                                                                 sample with a single active client per server. For GraphRail,
Table 6: Average sample offline latency and decode tokens.       question, document, and reasoning graph extraction calls are
                                                                 issued concurrently through the same vLLM server, and the
Method                Precision       Recall      F6 -Score      reported latency includes the subsequent verification stage.
                     Temperature = 1.0                              The higher latency relative to the local verifier baselines
                                                                 mainly reflects the decoding workload. GraphRail generates
Ours (0.5B)      79.1 (± 0.3) 93.4 (± 0.8) 92.8 (± 0.8)          approximately 1,500 structured output tokens per trajectory,
Ours (4B)        79.1 (± 0.2) 94.0 (± 0.4) 93.4 (± 0.4)          whereas Self-RAG, IBM-Granite, and GPT-4.1-mini gener-
Ours (7B)        79.8 (± 0.3) 93.9 (± 0.4) 93.3 (± 0.4)          ate 163, 3, and 53 tokens, respectively. Thus, GraphRail con-
Self-RAG (7B)    83.9 (± 1.4) 71.3 (± 8.1) 71.6 (± 7.9)          structs explicit question, document, and reasoning graphs
IBM-Granite (8B) 88.4 (± 1.1) 75.7 (± 3.3) 75.4 (± 3.6)          rather than producing only a short verification output. Nev-
                     Temperature = 0.5                           ertheless, the 0.5B variant requires only about 1.2 seconds
                                                                 per sample and already outperforms all evaluated baselines
Ours (0.5B)      79.1 (± 0.4) 92.7 (± 0.5) 92.2 (± 0.5)          in offline F6 , providing a performance–latency balance.
Ours (4B)        79.4 (± 0.1) 94.4 (± 0.2) 93.8 (± 0.2)
Ours (7B)        80.0 (± 0.2) 93.7 (± 0.4) 93.1 (± 0.4)
                                                                 Offline Uncertainty Robustness Table 7 evaluates the sta-
Self-RAG (7B)    83.7 (± 0.7) 73.4 (± 3.9) 73.7 (± 3.8)
                                                                 bility of offline verification under stochastic decoding at tem-
IBM-Granite (8B) 87.6 (± 1.9) 76.2 (± 1.6) 76.4 (± 1.5)
                                                                 peratures 0.5 and 1.0 over five random seeds. Across all ex-
                                                                 tractor sizes, GraphRail exhibits consistently low variance in
Table 7: Uncertainty robustness of offline GraphRail verifi-     precision, recall, and F2 . In particular, its F2 standard devi-
cation in Search-R1, averaged over three datasets. Each entry    ation remains at or below 0.6, while the generative verifier
reports mean ± standard deviation over five seeds. By using      baselines show larger fluctuations, especially in recall.
LLMs only as graph extractors, GraphRail consistently ex-
hibits the lowest variance, indicating robustness.                  GraphRail also maintains similar mean performance
                                                                 across the two temperatures. For example, the 4B extractor
                                                                 achieves an F2 of 89.8±0.3 at temperature 1.0 and 90.2±0.1
                                                                 at temperature 0.5. This suggests that stochastic variation in
frameworks and extractor sizes. Notably, even the 0.5B ex-
                                                                 the extracted triples has limited impact on the final trajectory-
tractor outperforms the larger generative verifier baselines
                                                                 level diagnosis. Since the LLM is used to produce structured
in F6 across all settings. This result supports GraphRail’s
                                                                 graphs rather than an open-ended verification judgment, the
design of restricting the learned model to structured graph
                                                                 subsequent deterministic alignment and diagnosis stages can
extraction and performing verification through explicit align-
                                                                 yield stable decisions across decoding settings.
ment and diagnosis rules. Increasing the extractor size to 4B
generally provides the strongest overall results, while the 7B
extractor yields no consistent additional improvement. No-                               Conclusion
tably, even the 0.5B extractor exceeds all generative verifier
baselines in F6 across the nine evaluation settings, showing     We presented GraphRail, a graph-grounded framework that
that strong verification does not require a large generative     verifies search-augmented reasoning through explicit align-
judge.                                                           ment among question requirements, retrieved evidence, and
Online GraphRail Feedback Table 5 shows that                     reasoning claims. By combining the Q–D, Q–T , and D–T
GraphRail feedback consistently improves Search-R1 and           relations, GraphRail distinguishes missing or unused evi-
benefits ReSearch on HotpotQA and 2WikiMultihopQA. For           dence from grounded, unsupported, and conflicting reason-
Search-R1 on 2WikiMultihopQA, EM increases from 38.8             ing without using a generative judge or gold answer.
to 46.4 and F1 from 42.3 to 49.4. ReAct, in contrast, im-           GraphRail achieves strong recall and F6 for offline tra-
proves only on MuSiQue and declines on HotpotQA and              jectory auditing, remains stable under stochastic graph ex-
2WikiMultihopQA. This difference can be explained by how         traction, and provides useful online feedback for reasoning
each framework exposes and updates its intermediate state.       frameworks that expose explicit intermediate claims and
Search-R1 and ReSearch generate factual assertions and sub-      plans. These findings suggest that confining the LLM to
sequent plans within a continuous <think> span followed          graph extraction and performing verification through de-
by a free-form <search> query, allowing feedback to re-          terministic cross-graph comparisons offers a traceable and
vise both within a single generation. ReAct instead sepa-        effective alternative to open-ended generative verification.

<!-- page 8 -->
References                                Madaan, A.; Tandon, N.; Gupta, P.; Hallinan, S.; Gao, L.;
Asai, A.; Wu, Z.; Wang, Y.; Sil, A.; and Hajishirzi, H. 2024.     Wiegreffe, S.; Alon, U.; Dziri, N.; Prabhumoye, S.; Yang,
Self-rag: Learning to retrieve, generate, and critique through    Y.; et al. 2023. Self-refine: Iterative refinement with self-
self-reflection. In International conference on learning rep-     feedback. Advances in neural information processing sys-
resentations, volume 2024, 9112–9141.                             tems, 36: 46534–46594.
                                                                  Park, J.; Cho, S.; and Lee, J.-Y. 2025. Stop-RAG: Value-
Cao, L. 2024. Graphreason: Enhancing reasoning capabil-
                                                                  Based Retrieval Control for Iterative RAG. arXiv preprint
ities of large language models through a graph-based veri-
                                                                  arXiv:2510.14337.
fication approach. In Proceedings of the 2nd Workshop on
Natural Language Reasoning and Structured Explanations            Paul, D.; West, R.; Bosselut, A.; and Faltings, B. 2024. Mak-
(@ ACL 2024), 1–12.                                               ing reasoning matter: Measuring and improving faithfulness
                                                                  of chain-of-thought reasoning. In Findings of the Association
Chen, M.; Sun, L.; Li, T.; Sun, H.; Zhu, C.; Wang, H.; Pan, J.;   for Computational Linguistics: EMNLP 2024, 15012–15032.
Zhang, W.; Chen, H.; Yang, F.; et al. 2026. Learning to reason
with search for llms via reinforcement learning. Advances in      Shinn, N.; Cassano, F.; Gopinath, A.; Narasimhan, K.; and
Neural Information Processing Systems, 38: 85287–85307.           Yao, S. 2023. Reflexion: Language agents with verbal re-
                                                                  inforcement learning. Advances in neural information pro-
Fang, J.; Zhang, B.; Wang, C.; Wan, J.; and Xu, Z. 2026.          cessing systems, 36: 8634–8652.
Graph of verification: Structured verification of llm reason-
ing with directed acyclic graphs. In Proceedings of the AAAI      Song, M.; and Lee, J.-Y. 2026. Retrieving a Set, Not In-
Conference on Artificial Intelligence, volume 40, 30665–          dependent Passages: Set-Level Compatibility Learning for
30672.                                                            Efficient Set Exploration. arXiv preprint arXiv:2607.05712.
                                                                  Stechly, K.; Marquez, M.; and Kambhampati, S. 2023. Gpt-4
Gao, T.; Yen, H.; Yu, J.; and Chen, D. 2023. Enabling large
                                                                  doesn’t know it’s wrong: An analysis of iterative prompting
language models to generate text with citations. In Proceed-
                                                                  for reasoning problems. arXiv preprint arXiv:2310.12397.
ings of the 2023 Conference on Empirical Methods in Natural
Language Processing, 6465–6488.                                   Trivedi, H.; Balasubramanian, N.; Khot, T.; and Sabharwal,
                                                                  A. 2022. MuSiQue: Multihop Questions via Single-hop
Gou, Z.; Shao, Z.; Gong, Y.; Yang, Y.; Duan, N.; Chen, W.;        Question Composition. Transactions of the Association for
et al. 2024. Critic: Large language models can self-correct       Computational Linguistics, 10: 539–554.
with tool-interactive critiquing. In International Conference
on Learning Representations, volume 2024, 57734–57811.            Valmeekam, K.; Marquez, M.; and Kambhampati, S. 2023.
                                                                  Can large language models really improve by self-critiquing
Gui, R.; Li, Y.; Qu, X.; Liu, Z.; Cheng, Y.; and Cheng, Y.        their own plans? arXiv preprint arXiv:2310.08118.
2026. Faithrl: Learning to reason faithfully through step-level
                                                                  Wang, P.; Li, L.; Shao, Z.; Xu, R.; Dai, D.; Li, Y.; Chen,
faithfulness maximization. ArXiv e-prints, arXiv–2602.
                                                                  D.; Wu, Y.; and Sui, Z. 2024. Math-shepherd: Verify and
Ho, X.; Nguyen, A.-K. D.; Sugawara, S.; and Aizawa, A.            reinforce llms step-by-step without human annotations. In
2020. Constructing a multi-hop qa dataset for comprehen-          Proceedings of the 62nd Annual Meeting of the Associa-
sive evaluation of reasoning steps. In Proceedings of the         tion for Computational Linguistics (Volume 1: Long Papers),
28th International Conference on Computational Linguis-           9426–9439.
tics, 6609–6625.                                                  Wen, T.; Dong, G.; and Dou, Z. 2026. SmartSearch: Process
Huang, J.; Chen, X.; Mishra, S.; Zheng, H. S.; Yu, A.; Song,      Reward-Guided Query Refinement for Search Agents. arXiv
X.; and Zhou, D. 2024. Large language models cannot self-         preprint arXiv:2601.04888.
correct reasoning yet. In International conference on learn-      Yang, Z.; Qi, P.; Zhang, S.; Bengio, Y.; Cohen, W.; Salakhut-
ing representations, volume 2024, 32808–32824.                    dinov, R.; and Manning, C. D. 2018. HotpotQA: A dataset
Jeon, H.; and Lee, J.-Y. 2025. GraphCheck: Multipath Fact-        for diverse, explainable multi-hop question answering. In
Checking with Entity-Relationship Graphs. arXiv preprint          Proceedings of the 2018 conference on empirical methods in
arXiv:2502.20785.                                                 natural language processing, 2369–2380.
Jin, B.; Zeng, H.; Yue, Z.; Yoon, J.; Arik, S.; Wang, D.;         You, Q.; Yu, W.; and Zhang, W. 2026. AgenticRAG-
Zamani, H.; and Han, J. 2025. Search-r1: Training llms            Tracer: A Hop-Aware Benchmark for Diagnosing Multi-
to reason and leverage search engines with reinforcement          Step Retrieval Reasoning in Agentic RAG. arXiv preprint
learning. arXiv preprint arXiv:2503.09516.                        arXiv:2602.19127.
Li, X.; Yu, H.; Zhang, X.; Huang, Z.; He, S.; Liu, K.; Zhao,      Zhang, D.; Zhoubian, S.; Hu, Z.; Yue, Y.; Dong, Y.; and
J.; Huang, F.; and Li, Y. 2025. Socratic-prmbench: Bench-         Tang, J. 2024. Rest-mcts*: Llm self-training via process
marking process reward models with systematic reasoning           reward guided tree search. Advances in Neural Information
patterns. arXiv preprint arXiv:2505.23474.                        Processing Systems, 37: 64735–64772.
Lightman, H.; Kosaraju, V.; Burda, Y.; Edwards, H.; Baker,        Zhao, W.; Wang, J.; Zhang, Y.; Li, S.; Deng, C.; Wang,
B.; Lee, T.; Leike, J.; Schulman, J.; Sutskever, I.; and Cobbe,   J.; and Chen, L. 2026. VoG: Enhancing LLM Reasoning
K. 2024. Let’s verify step by step. In International Con-         through Stepwise Verification on Knowledge Graphs. In The
ference on Learning Representations, volume 2024, 39578–          Fourteenth International Conference on Learning Represen-
39601.                                                            tations.