---
source: 2610.20959-same-context-data-agents.pdf
part: appendix
converted: 2026-11-14
converter: pdftotext-layout
---

# Same Context, Different Agents: Semantic Layers, Orchestration and Memory Compaction · 附录

<!-- page 12 -->

```
The appendices follow the order of the paper. Ap-           touched, the numbers of inspection actions, web
pendices A to C give the setup: the agent configu-          searches and executions, the error rate of executed
rations, the behavior measures and task demands,            actions, the number of identical repeated actions,
and reasoning effort. Appendices D to F show                the number of actions after the last new informa-
how baseline agents fail, which tasks and agents            tion, whether the run ended by giving up, and
each CET helps, and each CET’s full behavioral              whether it ended in another non-answer (budget,
fingerprint. Appendices G to J give further results         empty reply, refusal, abstention, plan). Counts are
for orchestration, the semantic layer, compaction           on a log scale.
and their combinations, and Appendices K to M
                                                            Clustering models and individual runs. We dis-
report cost, each benchmark’s own metrics, and
                                                            tinguish model-level behavior groups from run-
implementation and compute.
                                                            level behavior types. To identify model groups, we
A   Agent Configurations                                    average the twelve standardized features over each
                                                            model’s baseline runs. We apply Ward clustering
All eight configurations run in one harness with the        to these seven model feature vectors and partition
same tools and decoding settings, and a budget of           them into three groups. Complete linkage yields
up to 300 steps and 600 model calls per task. With          the same groups; average and single linkage merge
the semantic layer, the entries most relevant to the        GPT-5.4 with the investigators or isolate it.
question, together with the join paths that connect            To identify individual run types, we apply k-
them, are placed in the prompt up to a fixed size,          means to the baseline runs using the same twelve
and the agent can retrieve again by writing a new           features, standardized on baseline runs. We select
query. With orchestration, a finalizer writes the           the number of clusters by bootstrap stability mea-
answer once the verifier has accepted the special-          sured with the adjusted Rand index. We freeze this
ists’ results. With compaction, each rewrite of the         baseline fit and assign runs from every configura-
working memory is one extra model call, and the             tion to the nearest baseline centroid, making run
layer’s entries sit outside the memory, so a rewrite        types comparable across CETs.
never drops them. We use the FDABench report
and multiple-choice tasks that have reference an-           Behavioral indicators displayed in the radar
swers. Appendix M gives the software, hardware              charts. The radar charts use eight indicators to
and time per run.                                           describe and interpret the behavior groups. Clus-
                                                            tering uses the twelve trace features above; these
B   Behavior and Task Features                              indicators provide an interpretable summary of the
This section distinguishes the measurements used            resulting profiles. Acts: at least one executed action.
for clustering from those used to describe the re-          Answer grounded: the submitted value appears in a
sulting groups. Twelve trace features define the            tool output (KramaBench, DataClaw, HDR). Cov-
model groups and run types; eight behavioral indi-          ers sources: mean share of the needed source types
cators summarize their behavior in the radar charts.        touched. Persists: three or more executed actions.
We also describe the annotation of uncertainty and          Recovers: mean share of failed calls followed by a
stop reason and the 19 task-demand dimensions.              successful one. No repeats: no identical repeated
Figure 9 shows each model’s baseline behavioral             call. Flags uncertainty: an annotator labels the
indicators, and Figure 11 shows each benchmark’s            answer as hedged. No give-up: the run does not
task-demand profile.                                        stop with “no data found”.

Trace features used for clustering. We normal-              How the indicators distinguish models. In Fig-
ize every trace to model steps and executed actions.        ure 9, the investigators have high values on most
An executed action is a call whose action block             behavioral indicators; uncertainty flagging varies,
(Python, SQL, schema linking, web, vector or file           with Opus flagging uncertainty more often than
operation) has a saved tool observation. For or-            Astra. GPT-5.5 has low values for acting, answer
chestrated runs, we count planner decisions and             grounding, source coverage and persistence. GPT-
every specialist execution. We compute twelve               5.4 lies between GPT-5.5 and the investigators
features per run: whether the run acted, the share          on these indicators, consistent with its less stable
of steps with an executed action, the number of             group assignment. Gemini and GLM act about as
source families used, the number of distinct sources        often as the investigators but give up and repeat


                                                       12
```

<!-- page 13 -->

```
Claude Opus 5.5                                  GPT-6 Astra                               Claude Sonnet 5.5
                     Acts                                          Acts                                          Acts
            No                  Answer                   No                   Answer                   No                    Answer
       give-up                  grounded            give-up                   grounded            give-up                    grounded


      Flags                        Covers          Flags                         Covers          Flags                            Covers
uncertainty                        sources   uncertainty                         sources   uncertainty                            sources


           No                   Persists                No                    Persists                No                     Persists
       repeats                                      repeats                                       repeats
                   Recovers                                      Recovers                                      Recovers


                   GPT-5.5                                       GPT-5.4
                     Acts                                          Acts
            No                  Answer                   No                   Answer
       give-up                  grounded            give-up                   grounded
                                                                                                         Investigators
                                                                                                         Premature answerers
      Flags                        Covers          Flags                         Covers
uncertainty                        sources   uncertainty                         sources                 Early stoppers
                                                                                                         range of all seven models
           No                   Persists                No                    Persists
       repeats                                      repeats
                   Recovers                                      Recovers


              Gemini 2.5 Flash                                GLM-4.7-Flash
                     Acts                                          Acts
            No                  Answer                   No                   Answer
       give-up                  grounded            give-up                   grounded
                                                                                               Share of baseline runs (rings at
                                                                                               50 and 100%) showing each
      Flags                        Covers          Flags                         Covers        behaviour; axes as in the
uncertainty                        sources   uncertainty                         sources       main-text profile.


           No                   Persists                No                    Persists
       repeats                                      repeats
                   Recovers                                      Recovers

Figure 9: Baseline behavior profile of every model. Same axes as Figure 3, one radar per model, grouped by
behavior group.
    KramaBench                   DataClaw              FDABench report              FDABench choice                       HDR
       104 tasks                   492 tasks                   218 tasks                   320 tasks                     380 tasks
        Obfusc.                     Obfusc.                   Obfusc.                     Obfusc.                     Obfusc.
  2 lang      SQL             2 lang      SQL           2 lang      SQL             2 lang      SQL             2 lang      SQL
Layout          Docs        Layout          Docs      Layout          Docs        Layout          Docs        Layout          Docs
  Pool           Web      Pool           Web         Pool           Web       Pool           Web  Pool           Web
  Vague        DB+web     Vague        DB+web        Vague        DB+web      Vague        DB+web Vague        DB+web
       11+ steps               11+ steps                  11+ steps                11+ steps           11+ steps
                   Obfusc. = obfuscated schema · DB+web = DB-web bridge · Vague = underspecified
                                    Pool = large file pool · Layout = irregular layouts

Figure 10: Each benchmark demands something different. Share of each benchmark’s tasks that need each
capability, with the same labels for every benchmark.

actions more often, especially GLM.                                    than twice as high as its non-acting runs (.46
                                                                       against .19 on KramaBench, .22 against .09 on
LLM annotation of behavior. GPT-5.4 (temper-
                                                                       HDR). Across all seven models, baseline answers
ature 0, no reasoning, a fixed JSON schema) la-
                                                                       given without any tool are right in 6.7% of 1,247
bels expressed certainty and stop reason for about
                                                                       runs, against 43.5% of the runs that act. These runs
14,000 runs: all baseline runs, and 75 tasks per
                                                                       are self-selected, so we read this as consistent with
model in every configuration. It sees each run’s
                                                                       a habit rather than as proof of one; the orchestration
steps and final reply but not the gold answer or the
                                                                       results in Section 4.3 and the reasoning-effort runs
score. A second annotator, GPT-6 Astra, labeled
                                                                       in Appendix C are the stronger evidence.
387 of these runs; agreement is high for certainty
(κ = .85) and stop reason (κ = .83). Certainty and                     How many runs identify a group. Drawing n
stop reason are the only behavior labels used in the                   baseline tasks per model at random (1,000 draws,
main text.                                                             benchmarks in the model’s own proportions) and
                                                                       assigning the nearest group by the share of runs
Acting and accuracy. Within benchmarks where
                                                                       without a tool, the give-up rate and the share of
GPT-5.5 sometimes acts, its acting runs score more

                                                                  13
```

<!-- page 14 -->

```
Data- FDA FDA                                                       Data- FDA FDA
                                    Krama Claw report choice HDR                                        Krama Claw report choice HDR
Data modalities (multi-label)                                       Computation features (multi-label)
                     tabular files    92   100                                               filtering    88   100   95     93   100
                   SQL database                  100    100  100                        aggregation       77   31    88     81    69
                text documents        8    17     1      1    96                                  joins   40   71    71     62    39
              document corpus                    98     100                            ranking/top-k      38   24    56     48    77
                      web search            8    99     76   100                 window/percentile        7    15    16     18    61
           specialized formats        8                                    metric from a definition       1    15     3      3    92
           images/audio/video                                                        text extraction      27   19    12      9    7
SQL dialect                                                                               time series     23         13     17
                             none    100   100                                              statistics    16    3     6      1
                   standard SQL                  50     76   100                geospatial/physical       11          6      3
             warehouse dialect                   50     24                     prediction/modeling        4     1
Sources needed                                                      Dependent steps
                                  1   36   24                                                       1-3   1    23
                                  2   30   41     2      6    3                                     4-6   41   49     1      1
                                3-4   12   35    78     80    84                                  7-10    39   22    47     43    16
                                5+    22         20     14    12                                   11+    18    6    52     55    84
Finding the source                                                  Reasoning mode
                             given    5          36     34    13                                  none    86   41
                       small pool     20         36     44    84              comparison/decision         14   59
                   large file pool    75   100   28     22    3                   claim verification                        100
Cross-source step                                                     entity resolution from clues                               100
                             none     53   28                                   explanatory report                   100
                   relational join    18   57                       Outside knowledge (multi-label)
                entity matching       29    1                                                     none    78   87
    database-web/doc bridge                14    100    99   100                    domain method         22    7    81     14    98
Data scale                                                                         industry context                  100    100
                             small    92   39    65     76   100                          world facts           8    53      2   100
                         medium       5    61    23     15          Web evidence
                             large    3          12      8                               not needed      100   92     1     24
Messiness                                                                                stable facts           8    27     69   100
                             clean    8     2    58     61                            time-sensitive                 72      7
                              light   66   72    40     37    89    Verification need
              heavy (3+ types)        26   26     1      2    11                                    low   4     3
Messiness types (multi-label)                                                                medium       94   82
               irregular layouts      71    1    10     11    2                                    high   2    15    100    100  100
   missing/inconsistent values        48   29    17     16    7     Question clarity
           name normalization         17   85     8      5    15                       well specified     64   71    13     37    87
                  two languages            91                                       under-specified       34   23    77     62    13
           obfuscated schema          10          1      3    99                               flawed     2     5    10      2    1
         unit/scale conversion        30   10    10      8    37    Openness
        semi-structured fields        4     8     6      9    4                                closed    100   100          100  100
Computation depth                                                                          semi-open
                           lookup     1    48            2    1                         open-ended                   100
             filter + aggregate       11         10     18          Answer form
            grouped/composed          51   30    66     57    9                              number       58   25
         statistical/algorithmic      12    4    13     12    42                        entity name       16    9                 85
           multi-stage pipeline       25   17    11     11    48                               list/set   14   21
                                                                                 yes/no or two-way        12   45
Cells: % of the benchmark's tasks at each level                                        option letters                       100
(blank = 0). Single-label dimensions sum to                                                      table                            15
100 per benchmark; multi-label ones need not.                                                   report               100
                                                                    Scoring
                                                                                     numeric match        58
                                                                                        exact match       40
                                                                                           LLM judge      2    100                85
                                                                                   exact option set                         100
                                                                                  execution match                                 15
                                                                                        rubric judge                 100

Figure 11: Full demand profiles. Share of each benchmark’s tasks at each of the 88 levels of the 19 demand
dimensions.

grounded answers recovers the model’s group in                          pus, web search, specialized formats, media), the
73%, 82%, 87% and 92% of draws at n = 5, 10, 20                         SQL dialect, the number of sources needed, how
and 50. Astra, Opus and GPT-5.5 are recognized in                       the source must be found (given, small pool, large
91-99% of draws from ten runs, GLM in 95% from                          file pool), the cross-source step (none, relational
twenty and Gemini in 90% from fifty. GPT-5.4,                           join, entity matching, database-web or document
which lies between the premature answerers and                          bridge) and the data scale. Two describe messiness:
the others, is recognized in only 39-55%.                               its overall level, and its types (irregular layouts,
                                                                        missing or inconsistent values, name normalization,
Task demands. We describe every task on 19
                                                                        two languages, obfuscated schema, unit or scale
dimensions shared by all benchmarks. Two LLMs
                                                                        conversion, semi-structured fields). Five describe
labeled all tasks and a third broke ties (mean Co-
                                                                        the work: computation depth (lookup to multi-stage
hen’s κ = .86 between the two over the single-
                                                                        pipeline), computation features (for example joins,
label dimensions; 96% of 330 hand-checked labels
                                                                        ranking, window functions, metrics defined in the
agree). The benchmarks differ widely on these di-
                                                                        task), the number of dependent steps, the reasoning
mensions (Figure 10), so we compare tasks with
                                                                        mode, and the outside knowledge required. The
and without a demand within each benchmark. Six
                                                                        remaining six describe the question and its evalu-
describe the data: the modalities involved (tabular
                                                                        ation: whether web evidence is needed and how
files, SQL database, text documents, document cor-


                                                                   14
```

<!-- page 15 -->

```
recent it must be, the need to verify, question clar-          terchangeable ways of spending more compute;
ity, openness, answer form and scoring. Figure 11              which one helps depends on why the agent does
gives the share of each benchmark’s tasks at every             not look.
level; it is the detailed version of Figure 10, and the
levels compared in Appendix E are taken from it.               D    How Baseline Agents Fail
                                                               This section describes how baseline runs end and
C    Reasoning Effort
                                                               why the wrong ones are wrong. We first give the
All main runs use provider defaults, under which               setup: how runs are sorted into behavior types and
every model reasons except GPT-5.4 (the Claude                 failure types, and how wrong values were annotated
models use adaptive thinking, which Claude Opus                with causes. We then give the results: the behavior
5.5 cannot turn off; Anthropic, 2026a,b). To see               types of each model (Figure 13), its failure rate and
whether answering before looking is a setting or               failure types, and the causes of wrong values by
a habit, we ran the baseline agent of both models              group (Figure 14), including how the CETs shift
on KramaBench (104 tasks) and HDR (380 tasks)                  them. We end with how far the annotators agree.
at other reasoning efforts: low and high for GPT-
                                                               Setup. Behavior types are the k-means types of
5.5, medium and high for GPT-5.4 (Figure 12).
                                                               Appendix B. Failure types come from the trace and
Everything else is unchanged. In the figure, the
                                                               the score: a run fails with a wrong value after look-
orange bars fall and the blue bars rise for GPT-
                                                               ing, by using only some of the needed sources, by
5.4 as effort grows, while both stay nearly flat for
                                                               answering without any tool, by giving up, or oth-
GPT-5.5.
                                                               erwise. For wrong values, three LLM annotators
   For GPT-5.4, reasoning removes the habit. Its
                                                               (GPT-5.5, GPT-6 Astra and GPT-5) assign each
share of tasks answered without a tool falls from
                                                               case one of twelve causes in six families from the
24% to 8% (medium) and 3% (high) on Kram-
                                                               run’s trace, using one codebook and prompt. We
aBench, and from 32% to 7% and 3% on HDR. Its
                                                               use the majority label; GPT-5.5 adjudicates the 123
accuracy rises by 35 points on KramaBench (.37 to
                                                               cases (8.5%) without a majority. A fourth rater
.72 and .70; +35.1 [+25.1, +44.6] at medium, 57
                                                               (Claude Opus 5.5) serves as a vendor-independent
tasks better and 8 worse) and by 35-36 points on
                                                               check. Cases are sampled within each behavior
HDR (.08 to .43 and .45; 157-162 tasks better, 16-
                                                               group over model-by-benchmark cells in propor-
17 worse). Both values exceed the best of its eight
                                                               tion to the failures in each cell, with at least two
configurations without reasoning (.63 and .23). The
                                                               per cell, and weighted by the number of failures
cost per task rises from $0.07 to $0.18-$0.21 on
                                                               each case represents. The sample has 790 baseline
KramaBench and from $0.10 to $0.53-$0.66 on
                                                               wrong values (200 investigators, 240 premature
HDR, about what orchestration costs it.
                                                               answerers, 350 early stoppers) and 220 each with
   For GPT-5.5, more reasoning moves the habit
                                                               orchestration, with the semantic layer and with
only a little. At high effort it still answers without
                                                               compaction (70, 90 and 60 per group).
a tool on 78% of KramaBench and 87% of HDR
tasks (89% and 94% at the default), and its accu-              Investigators spend almost all their runs in pro-
racy does not change clearly (+4.3 [−2.1, +11.3]               ductive types. The investigators spend almost all
and +0.2 [−2.4, +2.9] points). Low effort raises the           their runs in three productive types, quick lookups,
share without a tool to 96% and 98%. When it does              exploring then computing, and multi-source and
act at high effort, its accuracy is again more than            web investigations (Figure 13). GPT-5.5 answers
twice as high (.49 against .20 on KramaBench).                 without looking in 53% of its runs and GPT-5.4 in
Answering before looking therefore has two forms,              24%. The early stoppers spread over more types:
with two different remedies. In GPT-5.4 it comes               GLM spends 23% of its runs in trial and error and
with reasoning switched off, and switching rea-                14% in long repetitive runs, and both models search
soning on gives a larger gain than orchestration at            and then give up in 9-13%.
about the same cost. In GPT-5.5 it persists at ev-
ery effort: more thinking does not make the model              Early stoppers fail most, but not for lack of ef-
look, and only orchestration, which asks for evi-              fort or data. The same split shows in the failures.
dence from outside the model, does (Section 4.3).              The investigators fail in 28-38% of their baseline
Reasoning and orchestration are therefore not in-              runs, mostly with a wrong value after looking (18-
                                                               20 points) or by using only some sources (7-15).

                                                          15
```

<!-- page 16 -->

```
answers without any tool                                    accuracy

            GPT-5.5, KramaBench                   GPT-5.5, HDR                             GPT-5.4, KramaBench                            GPT-5.4, HDR
    100




     50
%




      0
                low   default        high              low    default     high                  none medium              high                      none medium                    high

Figure 12: Reasoning removes GPT-5.4’s habit of answering before looking, but not GPT-5.5’s. Share of
baseline runs that answer without any tool (orange) and accuracy (blue) at each reasoning effort, on KramaBench
and HDR. GPT-5.4 does not reason at its default; GPT-5.5 does.




                        quick lookup                   multi-source + web         searches, then gives up           long repetitive
                        explore, then compute          answers without looking    trial and error                   ends without answer


    Opus                                          53                                                                      37                                                 10

    Astra                  27                                             34                                                                  37

Sonnet                                      47                                                             35                                                   13


GPT-5.5          8                           33                                                                 53

GPT-5.4                         31                                        25                                        24                                     12                     8


Gemini                                 39                                             23                        9                        13                     10

    GLM                         32                                   17                           9                             23                                      14


            0                                25                                       50                                         75                                                       100
                                                                    % of the model's baseline runs

Figure 13: Behavior types by model. Share of each model’s baseline runs in eight behavior types. Investigators
spend almost all runs in three productive types; GPT-5.5 answers without looking in half of its runs; GLM spends a
third of its runs in trial and error and repetitive loops.




     reads the wrong data 40.5%                    wrong conclusion from                         answer not backed by working code
       wrong field or table 20.3                   web or documents 26.4%                        16.4%
       wrong filter 15.7                           wrong formula or number                         submitted without working code 9.4
       wrong entity or join 3.7                    9.1%                                            right result, wrong label 6.2
       data cleaning 0.7                              wrong formula 6.8                            partial answer 0.8
     misreads the question 2.4%                       unit or rounding 2.3                       gold or scorer problem 5.1%

                 All groups
                                            20                     16                                 26                             9              6           7                     5
            (n = 790 cases)

              Investigators
                                       11               15                                 34                        5          7                  8                4            9
            (n = 200 cases)
 Premature answerers
                                                 26                       16               5                24                           4             8        6                     5
      (n = 240 cases)
             Early stoppers
                                            20                     15                             24                                     23                                  7
            (n = 350 cases)

                             0                  20                   40                  60                 80                  100
                            % of the group's wrong-value failures, baseline agent (color = family, shade = cause; key: % of all 790)

Figure 14: Most wrong values after looking come from the wrong slice of data or from external evidence, not
from arithmetic. Share of each group’s wrong values in twelve causes grouped into six families (color: family;
shade: cause), from 790 annotated baseline wrong values weighted to the wrong values they represent.




                                                                                 16
```

<!-- page 17 -->

```
GPT-5.5 fails in 70%, two thirds of them because it          for the investigators, 72% for the premature answer-
answered with no tool (47 points); GPT-5.4 fails in          ers, 64% for the early stoppers) and computation
81%, spread over wrong values, missing sources,              for only 8-12%; the groups differ only in which
no tool and giving up. The early stoppers fail in 81-        of the two leads, and the CETs move the failures
87%, most often by using only some of the sources            to produce working code but not these two. Once
(37-42 points), and give up in 14-15%. Their give-           an agent looks, it goes wrong in the same ways,
ups are not for lack of effort or data: in 445 base-         whatever its habits and whichever CET it uses.
line give-up runs (427 of them on DataClaw) they
                                                             Agreement between annotators. Agreement on
had touched every kind of source the task needs in
                                                             the primary cause is moderate (Fleiss κ = .60 for
99% of runs, after a median of 16 executed actions
                                                             the three raters, .63 with the fourth; pairwise .54-
against 5 in an investigator’s run, and at least one
                                                             .68), and most disagreements cross families (wrong
investigator solves 80% of these tasks. Asked for a
                                                             field against wrong filter, misread question against
region’s R&D intensity, for example, Opus took a
                                                             wrong filter). Single raters differ by up to 14 points
stored average instead of computing it from totals,
                                                             on the share of wrong data slices (32-46%), so we
although its own alternative calculation had shown
                                                             report the majority vote and read single causes with
the right value.
                                                             care. A fourth rater from another vendor (Opus)
Most wrong values come from the wrong data                   changes no family share by more than 2 points.
slice or from external evidence. Most wrong
values after looking come from the wrong slice of            E Where and for Whom Each CET Helps
data or from external evidence, not from arithmetic          This section asks which tasks and which agents
(Figure 14). With this sample the four main fami-            each CET helps. It first breaks each CET’s effect
lies have 95% intervals of about ±3 points: wrong            down by task demand (Figure 15), then asks what
data slice 40.5% [37.2, 43.8], external evidence             predicts the size of an effect across models and
26.4% [24.1, 28.9], answer production 16.4% [13.9,           benchmarks.
19.0], computation 9.1% [7.1, 11.2]. Investigators
hold the right value in their own tool output in             The group sets the sign of an effect, and the
32% of their wrong values against 13% for prema-             demand changes its size. Figure 15 lists, for
ture answerers (+19.5 points [+11.9, +27.1]; ev-             each CET and group, the demands on which the
ery rater gives +16 to +24); a rule-based count              effect departs from the group’s effect on all tasks,
over all baseline wrong values gives 25% against             among the 19 demand levels that occur in at least
10%. Investigators select the wrong data less often          two benchmarks (Appendix B defines them). The
than premature answerers (−21.4 points [−29.1,               group sets the sign of the effect, and the demand
−13.5]), early stoppers fail in producing the answer         at most changes its size: orchestration lowers the
more often than the other two groups (+13.9 [+8.4,           investigators’ accuracy on 18 of the 19 levels and
+19.5]), and investigators draw wrong conclusions            raises the premature answerers’ on all 19. Four
from external evidence more often than premature             of the nine CET-group pairs have no standout de-
answerers (+10.3 [+4.3, +16.4]).                             mand. Orchestration has the clearest profile: for
                                                             the premature answerers it helps most when the
No CET removes the main causes of wrong                      source is given or the pool of candidate sources is
values. Against baseline runs, orchestration low-            small (+26 points) and least on joins (+17), name
ers the share of answer-production failures (−7.5            matching (+9) and medium-size data (+8); for the
[−11.8, −3.1]), mostly through code that never ran           investigators it costs most on under-specified ques-
(9.4% to 3.9%), and so does the semantic layer               tions, long tasks and when the source is given (−7
(−7.1 [−11.4, −2.4]; early stoppers −15.3 [−23.9,            to −8); for the early stoppers its small gain dis-
−6.4]); compaction leaves every family within                appears on unit conversion (−0.4). The layer’s
±2.4 points. Wrong filters do not rise with orches-          profile belongs to the early stoppers: it helps them
tration (15.7% to 18.6%, +2.9 [−2.5, +8.6]). The             most where names must be matched (+11.6) and
causes are therefore much the same across groups             on lightly messy data (+7.0), and only about one
and CETs. Although the three groups behave very              point when the source is given, the pool is small
differently, in every group choosing the wrong data          or the task is long, that is, where the difficulty is
or drawing the wrong conclusion from documents               reading the data rather than finding it. Compaction
or the web accounts for most wrong values (61%

                                                        17
```

<!-- page 18 -->

```
Investigators                               Premature answerers                                Early stoppers


                  all tasks −5.0                                   all tasks +22.8               top 6 of 10    all tasks +1.8
Orchestration




                 Medium-size data †                   −0.2         Small source pool                  +26.2       Unit conversion                    −0.4
                  Name matching †                     −1.3             Source given                   +26.2
                          11+ steps                   −7.2          Domain method                     +25.1
                    Under-specified                   −7.5                       Joins                +16.8
                      Source given                    −8.4         Name matching †                    +9.3
                                                              Medium-size data †                      +8.2



                  all tasks −0.4                                   all tasks +3.0                               all tasks +4.6                  top 5 of 16
Semantic layer




                  no demand stands out                             no demand stands out                         Name matching †                      +11.6
                                                                                                                  Light messiness                    +7.0
                                                                                                                       Source given                  +1.0
                                                                                                                Small source pool                    +1.0
                                                                                                                          11+ steps                  +0.9
Compaction




                  all tasks −2.0                                   all tasks +0.3                               all tasks −1.2

                  no demand stands out                             no demand stands out                        Medium-size data †                    −3.3
                                                                                                                Name matching †                      −4.6




                      helps more than on all tasks            helps less (or hurts more)            effect on all tasks            0 = baseline agent

Figure 15: Each CET changes size on a few demands, and only for some groups. For each CET (rows) and
behavior group (columns), the demands on which the effect against the baseline agent departs from the group’s
effect on all tasks (dashed line) by at least 2 points, with a 95% task-bootstrap interval that excludes it; at most the
three largest departures in each direction (“top k of n” when more qualify). Blue: helps more than on all tasks; red:
helps less or hurts more. Values are points of accuracy, groups are the mean of their models, and each cell has its
own scale. †: at least 74% of the level’s tasks come from DataClaw.


                 better            worse           little change       bold = 95% CI excludes 0
  Inv.             = investigators                   + orchestration                      + semantic layer                       + compaction
  PA               = premature answerers
  ES               = early stoppers                Inv.       PA           ES            Inv.       PA          ES          Inv.         PA         ES
  ACCURACY · change in points · demand rows: tasks with vs without the demand, net of benchmark
                                    All tasks      −5.0      +22.8        +1.8           −0.4      +3.0        +4.6         −2.0        +0.3       −1.2
                  Under-specified question         −3.6      −9.1         −3.1           −0.6      −1.0        −0.3         +0.1        −0.6        +1.6
                                           Joins   −0.5      −3.0         −3.5           +0.4      +0.1        −2.7         −0.1        +1.4       +1.8
                           Ranking or top-k        −2.5      −4.9         −0.3           +0.4      −0.4        −0.8         −1.2        +0.5        −1.1
                                   Small data      −1.3      +2.1         +1.1           −0.2      +2.6        +5.6         +0.6        +0.1        −1.9
                     Three or four sources         +2.0      −2.8         −1.7           +0.1      −2.4        −2.9          0.0        −0.5        +2.0
                  Long task (longest third)        −1.5      −7.3         −0.5           −0.5      −1.2        −6.3         −1.8        −1.1       +2.5
  MAIN PROCESS MEASURE OF EACH BENCHMARK · change in points
          KramaBench: pipeline design              +5.2      +27.7        −3.0           +0.8      +3.2        +7.0         +0.4        −1.2        0.0
                   DataClaw: goal progress         +7.5      +3.6         +4.0           −1.1      +2.4        +8.7         −2.7        +2.0       −4.7
                     FDABench: tool recall         +20.9     +65.0        +22.3          −0.7      +1.0        +1.9         +0.3        +0.7       +4.6
HDR: timeouts (fewer = better)                     −5.0      +5.9         +19.8          −0.7      +1.5        +8.4         +3.9        +1.7       +26.2
  COST · ratio with / without the CET (list price, cache-aware)
                          Dollars per task         1.69×     4.0×         2.3×           1.86×    1.35×        1.14×       1.22×        1.37×      1.77×

Figure 16: Every demand and every benchmark’s process measure. Same as Figure 5, with three more demands
and each benchmark’s process measure in place of their mean. HDR has no step score, so its row is the share of
runs that time out (fewer is better).



                                                                                    18
```

<!-- page 19 -->

```
stands out only for the early stoppers, who lose             seven models, those that give up more gain more
most where names must be matched (−4.6) and                  (+.79). Compaction’s effect falls with the length
on medium-size data (−3.3). Name matching and                of the baseline agent’s runs (−.48): it costs most
medium-size data come mostly from DataClaw, so               where the baseline agent already keeps a long, use-
these rows partly reflect that benchmark.                    ful history. Weakness describes what the CETs
                                                             do on average; the habit a CET targets tells which
Process scores rise across demands, even where
                                                             agent it is for.
accuracy falls. Figure 16 extends Figure 5 to six
task demands and to each benchmark’s own pro-                F   Behavioral Fingerprint
cess measure, including the share of HDR runs
that time out. On under-specified questions the              Figure 17 gives the full behavioral fingerprint be-
orchestrated agents do not look less; they reason            hind Figure 6: every measure, including loops, end-
differently: the investigators stop stating the as-          ing with an answer and the mix of failure causes,
sumptions an ambiguous question requires (from               with the main shifts outlined. Figure 18 repeats
23% of runs to 8%). The other demands follow the             it for every model. Most group shifts are carried
same pattern. The weaker groups gain less from or-           by every member, so the groups are not the ef-
chestration on tasks that need joins (−3.0 and −3.5          fect of one model. The exceptions are informative.
points) and the premature answerers on rankings              Orchestration breaks the investigators in opposite
(−4.9), where the early stoppers’ specialists fail           ways: Opus and Sonnet flag uncertainty far less
and loop more often. With the layer, the early stop-         with orchestration (−35 and −29 points), while As-
pers give up and repeat themselves less on small             tra does not, and instead its verifier rejects usable
data, and the weaker groups gain less when three             evidence until the planner abstains (Section 4.3);
or four sources must be combined (−2.4 and −2.9).            orchestration makes the Claude models overcon-
On the longest third of tasks (those on which other          fident and Astra overcautious. It also builds the
agents run longest), compaction cuts the early stop-         most investigation where there was least: GPT-5.5
pers’ give-ups by 6 points and raises their accuracy,        gains more than GPT-5.4 in acting, persisting and
while the investigators repeat themselves, loop and          covering sources (+51 to +55 against +22 to +45).
run out of budget more often. On the process rows,           With the layer, the drop in persistence comes from
the investigators already searched the web in 87%            Opus and Astra (−12 and −11), the models that
of runs and queried the database in 93%, so orches-          stop looking when the data is described. With com-
tration’s 21-point rise in their FDABench tool recall        paction, the largest rise in repeated actions is spread
does not reflect new kinds of source; DataClaw’s             across the groups (GPT-5.5 −16, Astra −12, GLM
goal progress and KramaBench’s pipeline score                −10 on no repeats), as expected if loops follow the
also rise for them (+7.5 and +5.2 points) while              task rather than the model’s habits (Appendix I).
their accuracy stays flat or falls.
                                                             G    Orchestration: Further Results
The habit a CET repairs predicts its effect better
                                                             This section backs the orchestration results of Sec-
than weakness. Across the 35 model-benchmark
                                                             tion 4.3. It shows that the gain is not a larger budget
pairs, all three CETs follow the same rule in sign:
                                                             (Figure 19), how orchestration changes the kind of
they help most where the baseline agent is weakest
                                                             run (Figure 20), where accuracy is lost and won,
(Spearman correlation with baseline accuracy −.65
                                                             and how the gain depends on the baseline agent’s
for orchestration, −.43 for the layer and −.16 for
                                                             accuracy (Figure 21).
compaction). The habit a CET repairs predicts its
effect better than weakness alone. Orchestration’s           Orchestration’s gain is not a larger budget. Or-
gain rises with the baseline agent’s share of an-            chestration spends more than the baseline agent:
swers without a tool (+.60): GPT-5.5 and Gemini              for GPT-5.5 it makes 4 to 16 times as many model
have about the same baseline accuracy (.21 and .25           calls per task. Its gain could therefore be a budget
on the five-benchmark mean), yet GPT-5.5 gains               effect, or simply the effect of making a model that
35 points from orchestration and Gemini less than            answers before looking take one look. We separate
one, because GPT-5.5 does not look and Gemini                the two with two single-agent arms for GPT-5.5, the
does. The layer’s gain does not rise with the give-          model with the largest orchestration gain, on Kram-
up rate across pairs (+.12), because give-ups are            aBench, HDR and FDABench multiple-choice. In
frequent only on some kinds of tasks; across the             arm A, the harness rejects any final answer given

                                                        19
```

<!-- page 20 -->

```
ENGAGEMENT                            RELIABILITY                           COMMITMENT                    FAILURE MIX‡




                                                                                                                ta
                                                             ts
                                                  p




                                                                                                                                           tic
                                        d


                                                 e-u
                      e




                                                                                                                da
                                                                                             †
                                                                                  rs
                                                            ea



                                                                       ps




                                                                                                                          c
                                     de




                                                                                                      †
                                                                                          ers
                  rag




                                                                                                                                 de


                                                                                                                                         me
                              s




                                                                                                  es




                                                                                                                       /do
                                                                                e
                                                        rep
                            ist




                                                                                                               g
                                             giv




                                                                   loo
                                       n




                                                                             ov




                                                                                                                               co
                                                                                        sw



                                                                                                 dg




                                                                                                            on
                 ve




                                    ou




                                                                                                                                      ith
                                                                                                                        b
           ts




                             rs




                                                                               c




                                                                                                                     We
                                                                                                 He
                                            No



                                                       No



                                                                  No




                                                                                                                              No
                                                                                                          Wr
                                                                                       An
                Co




                                                                            Re
        Ac




                                  Gr
                          Pe




                                                                                                                                      Ar
       orchestration

Inv.     -1     +4        +9      +2        -1         -2          0         -2         -5       -22       -2         -13     -5      +1

 PA     +36     +39       +50     +27       +2         -9         -1         +3         +5       +7        +1         +5      -6      +1

 ES      -4     +2        +8      +3         0         -22        -13        -9         -10      -15       +2         +12     -11     -5
       semantic layer

Inv.      0      0         -9      -3        0         +4         +2         0          +2       +2        +2         -2      -4       0

 PA     +3      +2         -7     +5        +1         +8         +5         +2         0        -1        +7         -2      -4      -1

 ES       0      0         -2     +11       +6         +5         +8         +3         +7       -2        +5         +5      -15     +3
       compaction

Inv.    +1      +2        +3       -2       -1         -7         -3         -4         -1        0        +6         -7      +1      -1

 PA      -2      -1       +3       -1        0         -9         -6         -3         -1       +3        -2         -1      -4      +4

 ES      -3     +1        +1        0        0         -8         -11        +2         -5       -2       -10         +2      +9       0

       Inv. investigators  PA premature answerers   ES early stoppers
       † from 75 annotated tasks per model  ‡ change in the share of wrong values by cause

Figure 17: Orchestration raises engagement, the layer raises reliability at the expense of engagement, and
compaction lowers reliability. Change in each behavior, in points of runs, from the agent without the CET to the
agent with it, for each behavior group; blue is more of the property, red less, and bold an interval that excludes no
change. Outlined cells are the main shifts; other cells are muted. The failure mix covers wrong data slice, wrong
conclusion from web or document evidence, code that never ran and arithmetic, with purple for the size of the shift.

before the agent has run an action. In arm B, it also                       Calls made available are not calls used: what or-
rejects any final answer until the agent has used as                        chestration adds is a planner that asks for specific
many model calls as the orchestrated agent used                             evidence and specialists that must return it, a struc-
on the same task. Everything else is the baseline                           ture that this model does not supply for itself even
agent’s setup, and a neutral notice explains each                           when the budget is paid for. A gate that forces
rejection. Both arms move only a short way from                             one look is a cheap partial repair where a single
the baseline agent toward the orchestrated agent                            lookup suffices, as on KramaBench, and almost
(Figure 19). On KramaBench, A and B raise ac-                               none where the answer needs several steps, as on
curacy from .22 to .40 and .38, against .73 for the                         FDABench multiple-choice.
orchestrated agent; on HDR from .08 to .22 and
                                                                            Orchestration builds an investigation only
.25, against .53; on FDABench multiple-choice
                                                                            where there was none. The flow in Figure 20
from .03 to .06, against .40. They close 31-37%
                                                                            shows the main moves: the premature answer-
of the gap on KramaBench and HDR and 7-8% on
                                                                            ers’ runs that answered without looking become
FDABench multiple-choice. B is not clearly better
                                                                            quick lookups (15% of runs) and web investigations
than A on any benchmark, although it used as many
                                                                            (14%); the investigators’ quick lookups turn into
calls as the orchestrated agent on every task.
                                                                            web investigations (15%) and explorations (6%);
Forced agents take one look, then repeat their                              and the early stoppers’ long repetitive runs double
answer. The transcripts show why: the agent runs                            (11% to 23%). For the investigators, orchestration
one action (1.0 to 1.2 per run on average), then re-                        changes little in how they work: the tool mix stays
peats an answer to every notice until the budget                            the same, they touch about two more files or tables
is spent, and in 50-86% of runs that answer is the                          and make 2.3 more calls per task, and the main
one it gave before looking. Forcing moves GPT-5.5                           change is that their replies hedge less. For the pre-
from answering without looking to a quick lookup,                           mature answerers, it builds an investigation where
never to the multi-step, multi-source work of or-                           there was none: runs that answer without a tool fall
chestrated runs; on HDR, 5% of forced runs use the                          by 42 points, and SQL, web search and document
web, against 98% of orchestrated runs. The forced                           search each enter about half of the runs (+51 to +62
arms cost 33-62% of the orchestrated agent’s dol-                           points) at 14 more calls per task. For the early stop-
lars per task, so they are cheaper but not a substitute.                    pers, it adds effort without adding reach: 39 more

                                                                       20
```

<!-- page 21 -->

```
ENGAGEMENT                          RELIABILITY                              COMMITMENT




                                                                                                                                                     †
                                                                                                                             †
                                                                         ed




                                                                                                                                                  er
                                                                                                                          ty




                                                                                                                                                sw
                                                                                                                           n
                                                           es



                                                                     nd




                                                                                                                        ai
                                                                                                        s
                                                        rc




                                                                                                                                             an
                                                                                                      op
                                                                    ou




                                                                                                                      t
                                                                                                                   er
                                                       u




                                                                                         s




                                                                                                                               up
                                                                  gr




                                                                                                   lo
                                                                                          t
                                                    so




                                                                                                                                          ith
                                                                                                                    c
                                                                            rs


                                                                                       ea




                                                                                                                 un


                                                                                                                               e-
                                                                                                 ng
                                          s




                                                                er


                                                                            e




                                                                                                                                         w
                                                   rs




                                                                                     p
                                        st




                                                                                                                            v
                                                                         ov


                                                                                  re
                                                             sw




                                                                                                             s


                                                                                                                         gi
                                                                                               lo
                                               ve




                                                                                                                                     ds
                                       si
                                s




                                                                                                            ag
                                                                        c
                                 t


                                        r




                                                                                No


                                                                                          No




                                                                                                                    No
                                                           An
                                              Co




                                                                     Re




                                                                                                                                    En
                              Ac


                                     Pe




                                                                                                           Fl
                     Opus      0     +18      +8           +10        -2         -4           0            -35           0          -2
                                                                                                                                                  Model names are
                               -2    +1        0           -11        -3         +2           +2            -2          -4          -10           coloured by group:
                     Astra
+ orchestration




                   Sonnet      -1    +7       +3            +7        -1         -4           -2           -29          +1          -4            Investigators
                                                                                                                                                  (Opus, Sonnet, Astra)
                   GPT-5.5 +51       +55      +51          +43        -4         -6           0             +7          +1          +11           Premature answerers
                                                                                                                                                  (GPT-5.5, GPT-5.4)
                   GPT-5.4 +22       +45      +27          +11       +9          -12          -2            +7          +2          -2            Early stoppers
                                                                                                                                                  (Gemini, GLM)
                   Gemini      -3    +14      +5            -9       +1          -16        -13            -10          -3          -11

                                                                                                                                                  Colour: blue = more of
                     GLM       -5    +2       -2           +16       -20         -29        -13            -19          +4          -9            the property, red = less.
                                                                                                                                                  Bold = 95% interval
                                                                                                                                                  excludes 0.
                     Opus      0     -12      -3            -6       +3          +3           0             +5           0          +3
                                                                                                                                                  † LLM-annotated
                                                                                                                                                  sample, 75 tasks per
                     Astra     +1    -11      +1            +2        -3         +1           +1            +1           0          +2            model (certainty
+ semantic layer




                                                                                                                                                  κ = .85, stop reason
                                                                                                                                                  κ = .83).
                   Sonnet      +1     -5       0            -6       +1          +7           +6            +1          +1          +1
                                                                                                                                                  Failure-mix block: per-
                               +3     -9      +1            +5       +3          +13        +10             -1          -1          -2            model samples too small
                   GPT-5.5                                                                                                                        (group level only).

                   GPT-5.4     +4     -5      +3            +6        0          +3           +1            -1          +3          +2

                   Gemini      0      -1      +1           +13       +7          +4           +6            -2          +8          +7

                     GLM       +1     -3      -1            +9        -1         +6         +10             -1          +4          +7


                     Opus      +2    +4       +3            +3        0          -1           0             +1           0          +2

                     Astra     -1    +2       +1            -5        -5         -12          -4            -1          -1          -7
+ compaction




                   Sonnet      +1    +3       +1            -3        -7         -9           -5            0           -1          +2

                   GPT-5.5     -1     0       -2            -3        -3         -16        -11             +2          -1          +1

                   GPT-5.4     -2    +7       +1            +1        -2         -2           -1            +3          +1          -2

                   Gemini      -1    +1        0            -5       +5          -6           -5            +1           0          -4

                     GLM       -4     +1      +1            +5        -2         -10        -18             -5          +1          -5


                             Figure 18: Behavioral fingerprint by model. Same as Figure 17, one row per model.

calls, about 4,700 more characters per FDABench                                               reached (4.1 points) and dropped or swapped op-
report and more repeated actions, but no additional                                           tions on multiple-choice claim checks (3.4), where
kinds of source.                                                                              recall of the correct options falls from .88 to .76 for
                                                                                              Opus and from .87 to .72 for Astra. The loss is con-
Orchestration is three different interventions.
                                                                                              fined to tasks that chain a database with documents
Splitting each group’s change in accuracy into
                                                                                              and web search; on tasks that stay inside files or
points lost (baseline right, orchestrated wrong) and
                                                                                              a single database, the investigators lose nothing.
won (the reverse), by cause, shows what these
                                                                                              The early stoppers lose and win across all causes in
moves do. The premature answerers win 27.5
                                                                                              similar amounts (9.5 against 11.2). Orchestration
points, 15.3 of them on tasks their baseline agent
                                                                                              is thus three different interventions: a change of
answered without any tool. The investigators lose
                                                                                              tone for the investigators, a new way of working
11.4 points and win back 6.4; their largest losses
                                                                                              for the premature answerers, and more of the same
are wrong values although every needed source was
                                                                                              for the early stoppers.


                                                                                       21
```

<!-- page 22 -->

```
baseline agent          A: forced to act            B: forced to spend the orchestrator's calls            orchestration

                                               KramaBench (104 tasks)                             HDR (190 tasks)                   FDABench choice (160 tasks)
                                80                                                                  share of the gap closed                   share of the gap closed
                                                                                                             A 31% B 37%                                 A 8% B 8%
accuracy (%)




                                60

                                40

                                20
                                                      share of the gap closed
                                                               A 36% B 31%
                                  0
                                                    $0.1       $0.3             $1         $0.3            $1           $3      $0.03        $0.1    $0.3         $1
                                                                                           dollars per task (log scale)

Figure 19: Forcing a single GPT-5.5 agent to act, or to spend the orchestrated agent’s calls, closes only 7-37%
of orchestration’s gain. Accuracy against dollars per task for GPT-5.5: the baseline agent, the single agent forced
to act before answering (A), the single agent forced to spend the orchestrated agent’s number of calls on each task
(B) and the orchestrated agent; 95% intervals over tasks.
           + orchestration                                          same task without and with the CET; colored ribbons = main one-way moves (% of runs)

                                quick lookup                                    explore then compute                         web investigation
                                answers without looking                         long repetitive loop                         stuck: trial and error, gives up, no answer
                                          Investigators                              Premature answerers                            Early stoppers
                                      Opus, Sonnet, Astra                                  GPT-5.5, GPT-5.4                             Gemini, GLM
                                without                   with                  without                         with         without                       with

                                                                                22%                                                                           19%
                                                                      29%                                         30%        34%
                     47%
                                               6%                                                                                                             18%
                                                                                                                                              9%
                                                                                26%
                                                                                                  15%
                                                                      30%                                         29%        20%
                                                                                                                                                              19%
                                                    15%
                                                                                                        9%                                          4%
                     27%                                                                                                     11%
                                                                                37%
                                                                                                                  30%                                         23%
                                                                      35%                  14%                               11%
                     20%
                                                                                3%
                                                                                                                  4%         24%        7%                    20%
                                                                                12%                               7%
                                3%                                    4%

Figure 20: Orchestration moves premature answerers’ runs into looking. Behavior types of runs on the same
tasks without (left) and with orchestration (right), for each behavior group; bold ribbons are the main moves.

                                +60                                                                       Orchestration pays where the baseline agent
                                                                         Spearman −.65
                                                  GPT-5.5            95% CI [−.76, −.46]                  does not investigate. Whether orchestration
orchestration effect (points)




                                                               35 model×benchmark pairs
                                +40
                                                                                                          helps depends on how well the baseline agent al-
                                                                                                          ready does. In Figure 21, each point is one model
                                                           GPT-5.4
                                                                                                          on one benchmark: the lower the baseline agent’s
                                +20                                     Investigators                     accuracy, the larger orchestration’s gain (Spearman
                                                                        Premature answerers               −.65, 95% CI [−.76, −.46], 35 model-benchmark
                                                                        Early stoppers
                                      0                                                                   pairs). Orchestration lowers accuracy in 13 of the
                                                                                                          17 pairs where the baseline agent scores above .45
                                                                                                          (mean −4.7 points) and raises it in 17 of the 18
                                −20
                                                                                                          pairs at or below .45 (mean +14.0), the threshold at
                                          0          20        40          60         80      100         which Kim et al. (2025) also find that adding agents
                                               baseline accuracy on the benchmark (%)
                                                                                                          stops paying. Behavior predicts the gain almost as
Figure 21: Orchestration helps most where the base-                                                       well as accuracy does: it correlates at +.60 with the
line agent is weakest. Accuracy change of orchestration                                                   share of tasks the baseline agent answers without
against the baseline agent’s accuracy on the benchmark,
                                                                                                          any tool. The four largest gains (+37 to +47 points)
one point per model and benchmark (Spearman −.65;
against the baseline share of answers without a tool,                                                     are GPT-5.5’s, three of them on benchmarks where
+.60).                                                                                                    its baseline agent answers 89-99% of tasks without


                                                                                                     22
```

<!-- page 23 -->

```
a tool; the investigators’ 15 pairs all lie at the right,        Each part does its job, and the ontology decides
12 of them below zero and none above +1.5 points.                the most answers. Each part does its job (Fig-
Before adding orchestration, it is therefore worth               ure 23). With the ontology, agents start from the
measuring how the baseline agent does and how of-                right place more often: the first file they open is the
ten it answers without looking; orchestration pays               one the layer lists first in 27-42% of runs, against
where the baseline agent does not investigate, not               4-13% without it. With the data profile, fewer runs
where it investigates well.                                      fail to read a file: on KramaBench the share falls
                                                                 from 28% to 12% for the investigators, from 28%
H    Semantic Layer: Further Results                             to 8% for the premature answerers and from 59%
This section backs the layer results of Section 4.4:             to 43% for the early stoppers. With the contextual-
how the layer changes the kind of run (Figure 22),               ization, agents use join keys where a join is needed
what each of its three parts does (Figure 23), what              (14-27% of runs) and almost never elsewhere (1-
the layer covers and what still fails, and how much              5%). Of the three, the ontology decides the most
its author matters and whether it makes the models               answers: per 1,000 runs, 47 fixes and 17 breaks,
alike (Figure 24).                                               against 6 and 2 for the data profile and at most 5
                                                                 and 2 for the contextualization. It helps most the
The layer moves every group toward quick                         agents that search least: it brings the early stoppers
lookups, for different reasons. The layer moves                  to a source they had missed in 619 runs and away
every group toward a quick lookup, for different                 from one in 427, while for the investigators, who
reasons (Figure 22). For the early stoppers it re-               had usually found the source themselves, the bal-
places failure: their long repetitive runs fall from             ance is 77 against 448. Where a run applies a unit
21% to 13% of runs and their stuck runs from 24%                 or format the layer states, wrong answers become
to 20%. For the investigators it replaces work: 14%              right four times as often as the reverse; Opus, for
of their runs move from exploring then computing                 example, divides an HDR success rate by 100 be-
to a quick lookup, and quick lookups rise from 31%               cause the layer says it is a percentage, and answers
to 45% of their runs. Whether the layer makes an                 right. Runs that use a join key from the layer score
agent stop or start looking depends on the model                 20 points higher than runs that do not. Because the
rather than its group: Opus stops looking in 73 runs             layer’s entries ride in every prompt, input tokens
and starts in 11, and Gemini in 68 against 26, while             rise 1.7 to 2.4 times.
Sonnet, GPT-5.4 and GPT-5.5 start more often than
they stop. The same layer that makes GPT-5.4 look                Agents use the layer as a guide, not as an answer.
makes Opus stop.                                                 The layer is built to prevent the baseline agent’s
                                                                 failures (Section 4.1). It names several candidate
How we check each part. Entries are retrieved                    files, and the right one is among them in 92-96%
through two channels, a lexical one that matches                 of cases; it says what each column means, with
exact identifiers, codes and units and a dense one               units and example values; it says how to read each
that matches the meaning of the information need,                file and how files join; and it tells the agent to
and the agent can retrieve again by writing a new                check everything with its tools. Agents use it as
query for each channel. The layer has three parts                a guide, not as an answer. When the first file it
(Section 2): the ontology helps the agent find the               names is the wrong one, they open that file first
right source, the data profile helps it read values              about as often as without the layer (9-23% of runs,
correctly, and the contextualization helps it com-               against 5-31%), most go to other files instead, and
bine sources. We check each part where it is meant               only 0-3% answer from it alone. What it gives
to help, comparing runs with and without the layer               them is hard to find on their own: for 80 of the 107
on the same task rather than adding the parts one by             answers the ontology fixed, the judge found that the
one, and count a part as used only when its content              deciding fact would have taken further searching
shows up in the agent’s code, SQL or tool calls.                 without the layer. Sometimes one line is enough:
To see which part decided a changed answer, an                   on a KramaBench legal task, GPT-5.4 skips the
LLM judge (GPT-5.4) read 600 such run pairs with                 two header rows the data profile mentions and gets
the layer split into its three parts; a second judge             5,435, the right answer, where without it it reads
(GPT-5.5) agrees moderately (κ = .41).                           6,438.



                                                            23
```

<!-- page 24 -->

```
+ semantic layer                                      same task without and with the CET; coloured ribbons = main one-way moves (% of runs)

                              quick lookup                            explore then compute                       web investigation
                              answers without looking                 long repetitive loop                       stuck: trial and error, gives up, no answer

                                     Investigators                        Premature answerers                            Early stoppers
                                    Opus, Sonnet, Astra                         GPT-5.5, GPT-5.4                            Gemini, GLM
                              without                   with          without                      with          without                       with

                                                                     20%                                         23%
                   31%                                                                                32%                                        29%
                                                          45%                         10%

                                                                                                                 16%
                                             14%                     28%
                                                                                                                                                 21%
                                                                                                      26%
                   34%                                                                                           15%
                                                          23%                                                                    6%
                                                                     15%                                                                         15%
                                                                                                      16%
                                                                                                                 21%
                                                                     20%                                                                         13%
                   28%
                                                          27%                    4%                                         6%
                                                                                                      17%
                                                                      6%
                                                                                                                 24%                             20%
                              3%                                     10%
                              4%                          3%                                          9%

Figure 22: The layer moves every group toward quick lookups: it replaces failure for early stoppers and work
for investigators. Behavior types of runs without and with the layer, by group.


                                                   Ontology: find the source          Data profile: read values         Contextualization: combine

                                    Investigators                    9→42%                         28→12%                                  1 vs 22%


   Premature answerers                                            4→35%                            28→8%                             3 vs 14%


                                   Early stoppers               13→27%                                       59→43%                         5 vs 27%


                                                   0%     25%       50%      75%      0%        30%        60%             0%        20%       40%
                                                      first action opens the               runs with a failed read            runs using a join key
                                                    packet's top-ranked source                                              (open: no join; filled: join)

Figure 23: Each part’s content reaches the agent’s actions where it is meant to. Without (open) and with
(filled) the layer: runs whose first action opens the source the layer lists first (KramaBench and DataClaw, both
architectures); runs with a failed read (KramaBench, single agent); runs that use a join key from the layer on
KramaBench tasks that need no join (open) or need one (filled). An element counts as used only when it appears in
an executed action.
gain over no layer (points)




                              20
                                                                                                          Gives up                                    6.2→3.2

                                                                                                       Long loops                                     9.7→6.4
                              10
                                                                                               Answer grounded                                        13→8

                                                                                             Opens a gold source                                      17→14

                               0                                                                          Accuracy                                    20→18

                                    3B       8B       14B        24B     GPT-5.5                                   0     5     10   15    20
                                     model that wrote the layer, small to large                            spread across the seven models (SD, points)
Figure 24: A small author suffices, and the layer makes models alike in how they work more than in accuracy.
Left: accuracy gain of a GPT-5.4 single agent over its no-layer run for layers written by models of increasing size on
DataClaw (28% accuracy without a layer), with 95% intervals paired by task. Right: spread across the seven models
(standard deviation, points) of each measure without (open) and with (filled) the layer; reaching a gold source is
measured on single-agent KramaBench and DataClaw runs, the other measures over all runs.



                                                                                        24
```

<!-- page 25 -->

```
Breaks come from skipped checks more than                     and answering without grounding) without costing
from the layer. When an answer still breaks, the              the strong ones much, but it does not close the gap
layer is rarely the cause: in a sample of 300 broken          in finding and using the right data, which is where
answers, it misled the agent in 24 and played no              accuracy is decided.
part in 198. In the remaining 78, the agent stopped
checking because the layer looked complete, chose             I   Compaction: Further Results
a similar file over the right one, or opened the right        This section backs the compaction results of Sec-
file and read the wrong sheet or column. These                tion 4.5: how it changes the kind of run, where its
breaks were easy to avoid: in 39 of the 64 that               gains come from, why some agents loop, and what
the ontology decided, the right information was               it does to long runs.
one obvious step away. The investigators are not
fooled by the layer so much as tempted to skip the            Compaction pushes the weaker groups into
check: the investigators were misled in 2 of 100              loops. Compaction changes little for the inves-
sampled breaks and stopped checking in 25, while              tigators: no move between behavior types reaches
the early stoppers were misled in 13. In most of              2.5% of their runs (Figure 25). For the weaker
the investigators’ stop-checking breaks the layer             groups it pushes runs into loops: 5% of the pre-
was correct and described the common case: it                 mature answerers’ runs and 6% of the early stop-
named one file, column, key or grain, and the agent           pers’ move from exploring then computing into
took that as the whole picture, where its baseline            long repetitive runs, so that the early stoppers’ long
run had inspected the data and found the second               repetitive runs rise from 11% to 23%.
column, key or source. On KramaBench’s beach                  Where compaction helps, it helps for differ-
water-quality tasks, for example, the layer correctly         ent reasons. Its two clearest gains have different
says each datasheet holds one Enterococcus value              sources. GPT-5.4 gains on DataClaw (+6.4 points,
per row; with it, Opus and Sonnet read only that              +14.7 for the baseline agent) at every task length,
column, where without it they had inspected the               and fewer “no relevant data” replies explain only a
headers and also used the per-site columns. The               small part of it (+1.5). GLM gains on HDR mostly
layer can say what each column is, but not which              where its full transcript had overflowed its context
one a given question needs; that choice, and the              window (+7.1 points there against +0.9 elsewhere,
choice to check, stay with the agent. Its fixes show          although the difference is not significant), which
the same: most come from saying what a column                 is the problem compaction is built for. Agents
means (48 of 107).                                            also use what the memory keeps: on DataClaw,
A small author suffices, and the layer makes                  when the right value had appeared in a tool out-
models alike in how they work. Writing a layer                put, the premature answerers submit it more often
costs one pass of a model over every source, so               with compaction (wrong answers in those runs fall
it matters whether a small model can write it. On             by 4 points). The cost comes from the rewrites:
DataClaw, a layer written by a 3B model gives a               runs make 1.7 to 3.1 times the calls, and rewritten
GPT-5.4 single agent nearly the same gain as one              prompts no longer reuse the provider’s cache.
written by GPT-5.5 (+12.7 against +14.7 points;               Loops follow the task, not the agent’s habits.
Figure 24, left), and every author’s gain excludes            The loops have two causes. The premature an-
zero. Because the layer helps the weaker models               swerers repeat to re-check a result that is still in
most, one may also expect it to make the models               their memory (81% of their repeated actions); the
alike. It does so in how they work far more than in           early stoppers repeat to fetch again what a rewrite
what they score (Figure 24, right). Across the seven          dropped (only 14% of their repeats re-check a kept
models, the spread in giving up halves (standard              result). Loops grow with the length of the work
deviation 6.2 to 3.2 points), and the spread in long          (for GPT-5.5, 22% of runs on tasks of one to three
loops and in grounded answers falls by about a                steps against 70% on tasks of eleven or more), and
third (9.7 to 6.4 and 12.9 to 8.1); the spread in             whether a run loops is predicted by how long the
reaching a gold source falls only from 17 to 14               baseline run on the same task was and how much
points, and in accuracy from 20 to 18. The layer              computation the task needs (AUC .79 and .76), not
removes the failure modes that separate the weaker            by the baseline agent’s habits (.50). A task that
models from the strong ones (giving up, looping


                                                         25
```

<!-- page 26 -->

```
+ compaction                         same task without and with the CET; coloured ribbons = main one-way moves (% of runs)

     quick lookup                           explore then compute                                                                   web investigation
     answers without looking                long repetitive loop                                                                   stuck: trial and error, gives up, no answer

            Investigators                      Premature answerers                                                                            Early stoppers
          Opus, Sonnet, Astra                         GPT-5.5, GPT-5.4                                                                             Gemini, GLM
    without                   with          without                                                          with                  without                                 with


                                                                                                                  24%                                                           22%
                                           28%                                                                                     31%
    39%                         36%
                                                                                                                                                  6%
                                                                                                                                                                                17%
                                                                                                                  25%
                                           29%                                                                                     21%
            no one-way move     28%                                                                                                                                             17%
    29%      ≥ 2.5% of runs
                                                                                                                  16%                                    6%
                                                                                                                                   13%
                                           15%
                                                            5%                                                                                                                  23%
                                28%                                                                               19%              11%
    27%                                    18%                                                                                                                   6%
                                                                                                                  6%
                                                                                                                                   23%                                          21%
                                4%
                                            9%                                                                    10%
    3%                          4%

Figure 25: Compaction changes little for investigators and pushes the weaker groups into long repetitive runs.
Behavior types of runs without and with compaction, by group.

makes the model hold many intermediate values is                                                        80              single agent                with orchestration
                                                                   accuracy, mean of 5 benchmarks (%)




what starts the loop.                                                                                                                                                                Opus
                                                                                                                                                                                     Astra
On very long runs, compaction trades accuracy                                                           60                                                                           GPT-5.5
                                                                                                                                                                                     Sonnet
for tokens. On runs with very large prompts,
                                                                                                                               GPT-5.5 +37
compaction trades accuracy for tokens: where the
                                                                                                        40                                                                           GPT-5.4
full-transcript prompt exceeds 60k tokens per call,
it halves the tokens but lowers accuracy by 3.3                                                                                                                                      Gemini
                                                                                                                                                                                     GLM
points [−5.0, −1.6], mostly for Astra, GLM, GPT-                                                        20
5.5 and Gemini. This agrees with studies that
                                                                                                                                                     best (baseline unless
find LLM summaries no more accurate than sim-                                                                                                        another is ≥ 1 point better)
                                                                                                         0
ply dropping old observations (Lindenbauer et al.,                                                                e       p.            r     p.         e    p.         r      p.
                                                                                                             el
                                                                                                               in        m         ye       m          on om          ye      m
2025; Zeng et al., 2026).                                                                                  s          co       +
                                                                                                                                 la       co      . al      c    +
                                                                                                                                                                   la       co
                                                                                                        ba          +                  r+      ch         +              r+
                                                                                                                                    ye       or                       ye
                                                                                                                                 la                                la
                                                                                                                               +                                 +
J     Combinations and Task Difficulty
                                                                   Figure 26: The best configuration depends on the
This section backs Section 4.6. It shows the accu-                 model. Accuracy of the eight configurations (mean
racy of every configuration for every model (Fig-                  of five benchmarks), one line per model; rings mark
ure 26), whether the CETs add up when combined                     each model’s best configuration (a gain under one point
                                                                   counts as the baseline agent).
(Figure 27), and which tasks the CETs change (Fig-
ure 28).                                                           CETs add up only when they repair different
The best configuration depends on the model.                       habits. Figure 27 draws each CET as a vector
Figure 26 draws Table 2 as one line per model: the                 from the baseline agent (accuracy change, dollar
investigators’ lines fall from the baseline agent to               ratio), chains the vectors of a combination’s parts
the right, the premature answerers’ lines jump at or-              head to tail, and compares their sum with the mea-
chestration, and the early stoppers’ lines rise most               sured combination. Two CETs add up only when
where the layer is on. The best configurations are                 they repair different habits. For the premature an-
orchestration alone for GPT-5.5 (21 to 58), orches-                swerers, orchestration and the layer repair the same
tration with the layer for GPT-5.4 (21 to 40) and                  one, so every combination gains less than its parts
Gemini (25 to 29), and all three for GLM (15 to                    (orchestration and layer +27.7 points against a sum
23).                                                               of +31.7; all three +26.6 against +34.3): once or-
                                                                   chestration makes them look, the layer adds little.
                                                                   The cost behaves differently: all three together cost


                                                              26
```

<!-- page 27 -->

```
orchestration            layer        compaction         measured combination              sum of the parts        interaction

                                                                                                                           orchestration
                                    orchestration              orchestration                      layer                       + layer
                                       + layer                 + compaction                   + compaction                 + compaction
 $ per task (×, log)




                           2×
   Investigators




                       1.5×

                           1×
                            −6.7 pts, 2.1×                −6.9 pts, 1.2×                −2.3 pts, 1.8×                −8.1 pts, 2.0×
                       0.7× sum −6.7, 1.5×                sum −9.5, 1.3×                sum −5.0, 1.9×                sum −10.6, 1.9×
                                −10      −5         0       −10      −5         0         −10      −5          0        −10     −5         0
   Premature answerers




                          64×
    $ per task (×, log)




                              +27.7 pts, 8.7×             +24.8 pts, 10.1×              +6.4 pts, 3.5×                +26.6 pts, 10.3×
                          32× sum +31.7, 12.9×            sum +29.1, 22.2×              sum +7.9, 9.7×                sum +34.3, 52.9×
                          16×
                           8×
                           4×
                           2×
                           1×
                                0         20               0          20                  0         20                 0         20


                           4×
 $ per task (×, log)




                           3×
   Early stoppers




                         2×
                       1.5×
                         1×
                       0.7×
                            +5.9 pts, 1.6×                +0.2 pts, 2.2×                +3.3 pts, 1.3×                +5.6 pts, 3.3×
                       0.5×
                            sum +6.8, 1.2×                sum +1.0, 2.3×                sum +3.5, 0.7×                sum +5.7, 1.4×
                                     0         5                0          5                   0         5                  0          5
                                               accuracy change from the baseline agent, points (mean of five benchmarks)

Figure 27: CETs that repair the same habit add up to less than their parts. Each CET as a vector from the
baseline agent (square): accuracy change in points (mean of five benchmarks) and dollars per task as a multiple of
the baseline agent’s (log scale). For each combination (columns) and group (rows), the parts are chained head to tail
in color, their sum is the open circle, and the black arrow is the measured combination; the dotted segment is the
interaction. Groups are the mean of their models (geometric mean for dollars).

10.3 times the baseline agent’s dollars, far below                                  move either way.
the 52.9 the parts would multiply to, partly because
                                                                                    The layer makes compaction safer, and orches-
with the layer GPT-5.5 stops the re-verification
                                                                                    tration and compaction combine worst. Mea-
loops it falls into under compaction. Stacking can
                                                                                    suring each CET’s effect within every setting of the
therefore be cheaper than its parts suggest, even
                                                                                    other two, averaged over the seven models, shows
when it is not more accurate. For the early stop-
                                                                                    where combining helps. Accuracy gains shrink
pers the opposite holds: accuracy nearly adds up
                                                                                    when another CET is on: orchestration adds 5.6
(orchestration and layer +5.9 against +6.8; all three
                                                                                    points without the layer and 4.2 with it, and the
+5.6 against +5.7), but all three cost 3.3 times the
                                                                                    layer adds 2.7 without orchestration and 1.3 with
baseline agent’s dollars against 1.4 for the prod-
                                                                                    it; for GPT-5.4 the two shrink from +12.8 and +6.2
uct of the parts, so most of the combined gain is
                                                                                    alone to +9.5 and +2.9 together. The layer reduces
already bought by the cheap layer alone. For the
                                                                                    compaction’s side effects: compaction raises the
investigators, combinations lose less than the sum
                                                                                    share of runs with 100 or more calls by 9.4 points
of their losses (all three −8.1 against −10.6): the
                                                                                    without the layer and 6.2 with it (10.7 against 1.6
CETs damage the same habit, so adding a second
                                                                                    for GPT-5.5, 34.6 against 25.4 for GLM), and mul-
one does not double the harm. In practice, the
                                                                                    tiplies calls by 4.1 without the layer and 3.0 with it
parts’ effects are a poor guide to a combination:
                                                                                    (9.4 against 1.8 for GPT-5.5). Under orchestration,
start from the CET that repairs the agent’s main
                                                                                    compaction lowers the share of grounded answers
habit, add a second only if it repairs a different one,
                                                                                    by 6.0 points without the layer and 0.5 with it, in
and measure the combination, since its cost can
                                                                                    five of the seven models (GPT-5.5 −12.6 against


                                                                               27
```

<!-- page 28 -->

```
Investigators
          Premature answerers     + layer (S)                    + orchestration (M)                      + compaction (C)
          Early stoppers
    A   How many of the 7 baseline agents solve the task (all benchmarks)

          solved by none

            by one agent                                                         +10

            investigators                                                                     +28
                     only

                  middle                                                           +16
                                          +9

           by 6-7 agents
                                                +15                                               -20

    B   Share of the OTHER groups' baseline agents that solve it (own group excluded)

                    none

            few (<=1/3)                                                          +10

              about half                                                                 +23

                    most                                                                      +27
                                          +10

                      all                                                                +19
                                                      +23                                               -13

    C   Gold dependent steps, tercile within each benchmark

            fewest steps                                                           +16
                                            +13

                  middle                                                                +21


              most steps                                                               +19


    D   Benchmark's own difficulty label (DataClaw, FDABench, KramaBench)

                    easy                                                               +17
                                                +16

                medium                                                           +13


                    hard                                                                +21


    E   Run length (model calls) of the OTHER groups' baseline agents, tercile within benchmark

           shortest third                                                                +23


             middle third                                                              +20


            longest third                                                         +14


    F   Output tokens (incl. reasoning) of the OTHER groups' baseline agents, tercile within benchmark

           fewest tokens                                                                 +24


             middle third                                                              +19


            most tokens                                                          +13

                              0      10        20     30     −10     0      10    20         30         −20   −10      0

                            change in accuracy from adding the CET, points (marker: filled = 95% task-bootstrap CI excludes 0)

Figure 28: The CETs change accuracy where some agent already succeeds, not where the gold says a task is
long. Effect of each CET (averaged over the settings of the other two) by task difficulty, for each group: (A) how
many of the seven baseline agents solve the task; (B) the share of the other groups’ baseline agents that solve it,
which excludes the group’s own runs; (C) terciles of the gold number of dependent steps within each benchmark;
(D) the benchmarks’ own easy, medium and hard labels; (E) terciles of the other groups’ baseline run length in
model calls and (F) in output tokens, within each benchmark. Filled markers have a 95% task-bootstrap interval that
excludes 0.



                                                                28
```

<!-- page 29 -->

```
+0.1, Gemini −10.9 against −2.0); Astra is the ex-            (Figure 29). Cost is dollars per task at each
ception (−9.7 against −8.8). Orchestration and                provider’s list price, accessed on 6 October 2026;
compaction combine worst: compaction raises the               prices range from $0.06 to $10 per million input
share of runs with 100 or more calls by 10.0 points           tokens and from $0.40 to $50 per million output
under orchestration and 5.6 without it (more in six           tokens, and are printed beside each model in Fig-
of the seven models), and orchestration raises the            ure 29. By group, orchestration multiplies dollars
share of grounded answers by 12.3 points without              per task by 1.7, 4.0 and 2.3 for investigators, pre-
compaction and 4.3 with it. With orchestration,               mature answerers and early stoppers, the seman-
the layer cuts calls to 0.85 of their level but raises        tic layer by 1.9, 1.4 and 1.1, and compaction by
prompt tokens 1.9 times. The layer’s own effects              1.2, 1.4 and 1.8; the baseline agent costs $1.97,
grow with compaction: it cuts repeated actions by             $0.18 and $0.15 per task. Input and output tokens
1.9 points alone and 9.6 with orchestration and com-          are billed at the model’s own rates, and reasoning
paction, and calls to 0.85 and 0.67 of their level            tokens as output. Where the provider recorded
without it.                                                   prompt-cache use (GPT-5.4, GPT-5.5 and GPT-
                                                              6 Astra), cached tokens are billed at the cache
CETs help where some agent already succeeds.
                                                              price, using cache shares measured in a strati-
Figure 28 sorts tasks by six measures of difficulty:
                                                              fied sample of 2,800 runs; Claude recorded no
how many baseline agents solve a task (A, B), how
                                                              cache use, and the usage records of Gemini and
long the gold solution is (C), the benchmark’s own
                                                              GLM have no cache field, so their cost is an upper
label (D), and how long other agents’ runs on it
                                                              bound. Group ratios and baseline costs are geo-
are (E, F). Three trends hold across them. First,
                                                              metric means over a group’s models, and prices
the CETs change accuracy only where some agent
                                                              are public list prices. GLM-4.7-Flash, which we
already succeeds: on tasks no baseline agent solves,
                                                              served locally and which is free on its provider’s
none adds more than 3 points in any group. Sec-
                                                              API, is priced at the cheapest paid host. Billing all
ond, where they act depends on the group. Or-
                                                              input at list price, or every repeated prompt prefix
chestration acts on the tasks only the investigators
                                                              at the cache price, changes no group’s direction
solve as baseline agents (at least two of the three
                                                              except the layer for early stoppers, which becomes
investigators and at most one other model; 52%
                                                              cheaper (0.93 times) under the second bound.
of all tasks): these carry 76% of its gain for the
                                                                 Figure 29 shows how far the models are apart:
premature answerers and 94% of its loss for the
                                                              a baseline Astra run costs $8.46 per task and a
investigators, and it closes 68% of the gap between
                                                              baseline GLM run $0.055. Within a model, a
the two groups there, against 12% for the layer and
                                                              CET can change the cost several-fold: compaction
14% for compaction. The layer and compaction
                                                              raises GPT-5.5 from $0.34 to $2.67 through its
act for the early stoppers on the tasks most agents
                                                              re-verification loops, and orchestration with com-
solve, in opposite directions: on tasks six or seven
                                                              paction to $5.27, while the layer halves Gemini’s
baseline agents solve, the layer adds 15 points and
                                                              baseline cost ($0.39 to $0.19).
compaction costs 20. Third, length matters much
less than solvability: by gold steps or benchmark             L   Benchmark Metrics
labels, orchestration’s gain for the premature an-
swerers stays at +13 to +21 points at every level,            This section reports the system-level metrics of
and by the length of other agents’ runs the gains             each benchmark’s paper, computed on our runs.
of orchestration and the layer shrink on the longest          Tables 3 to 7 give, for every model, the baseline
tasks but stay positive. On the most common re-               agent’s value of each metric and the change each
maining failure, a wrong value after looking, the             CET makes, averaged over the settings of the other
CETs repair 8-24% of cases, about as many as run-             two, as in the main text. Metrics are scoped as
ning the same baseline agent again (9-20%). A                 their papers scope them: DataClaw’s execution ef-
CET helps with what some agent can already do;                ficiency on correct tasks only, its goal progress and
none makes a task solvable that no agent solves.              temporal progress efficiency on incorrect tasks only.
                                                              Where a benchmark releases its evaluator we use
K    Cost                                                     it (FDABench’s DAG evaluator for the tool orches-
                                                              tration score); where the paper’s metric needs an
This section explains how cost is computed and
                                                              LLM judge (KramaBench pipeline design, Data-
gives the cost of every model and configuration

                                                         29
```

<!-- page 30 -->

```
single agent                                    orchestrator

                       baseline        +S          +C        +S+C           +M       +M+S        +M+C      +M+S+C       list $ / M tokens
                                                                                                                        in · cached · out
  Claude Opus 5.5        $0.60       $1.02       $0.74       $1.18         $1.27     $2.37       $1.30       $2.58      4 · 0.2 · 20

        GPT-6 Astra      $8.46       $11.30      $16.75      $22.08        $4.76     $10.95      $7.69       $10.51     10 · 1 · 50

 Claude Sonnet 5.5       $1.49       $1.99       $1.43       $1.74         $1.31     $2.54       $1.23       $2.28      2 · 0.2 · 10

            GPT-5.5      $0.34       $0.79       $2.67       $0.99         $1.57     $2.48       $5.27       $2.88      5 · 0.5 · 30

            GPT-5.4      $0.095      $0.23       $0.20       $0.39         $0.60     $0.99       $0.62       $1.18      2.5 · 0.25 · 15

  Gemini 2.5 Flash       $0.39       $0.19       $0.20       $0.27         $0.88     $0.65       $0.52       $0.85      0.3 · 0.03 · 2.5

     GLM-4.7-Flash       $0.055      $0.040      $0.15       $0.14         $0.10     $0.088      $0.20       $0.28      0.06 · 0.01 · 0.4*

Mean dollars per task over each model's tasks (5 benchmarks pooled), list prices accessed 2026-10-06, cache-aware where the
provider recorded cache use (GPT models); Gemini output includes its thinking tokens. *GLM-4.7-Flash is free on Z.ai's API; priced here at the
cheapest paid host (OpenRouter). S = semantic layer, C = compaction, M = orchestration.

Figure 29: Dollars per task by model and configuration. Pooled over the five benchmarks at list prices (right
column: input, cached input and output dollars per million tokens); darker cells cost more.

Claw goal progress and progress efficiency), GPT-                          the one that checks correctness, SQL accuracy, in
5.4 judges with the benchmark’s prompt.                                    six of seven models (+1.5), and lowers external
                                                                           integration in all seven (−3.1): with a description
KramaBench (Table 3). The layer raises the
                                                                           of the database, reports draw more on the database
score by 4.3 points on average over the seven mod-
                                                                           and less on outside evidence. The tool measures
els, and most in two domains, legal (+10.1) and
                                                                           show the gap between process and accuracy most
wildfire (+7.3), in six of seven models each; for the
                                                                           sharply: with orchestration, the tool orchestration
early stoppers it adds 22.7 points on biomedical
                                                                           score rises by 54 points, tool recall by 30 and tool
tasks. The benchmark’s process measure, pipeline
                                                                           F1 by 24, in all seven models, including the inves-
design, rises with the layer in six of seven models
                                                                           tigators (+53.5 on the orchestration score) whose
(+3.2) and with orchestration by 27.7 points for
                                                                           rubric score falls. ROUGE barely moves, except
the premature answerers, whose baseline agents
                                                                           for the premature answerers’ longer orchestrated
implement few of the expected steps (13%). The
                                                                           reports (+11.7 ROUGE-1).
layer also cuts the early stoppers’ calls by 26 per
task.                                                                      FDABench multiple choice (Table 6). Orches-
                                                                           tration raises exact match by 21.9 points for the
DataClaw (Table 4). The benchmark’s process
                                                                           premature answerers and lowers it by 11.2 for the
measures show the layer’s efficiency more clearly
                                                                           investigators, with the same sign at every difficulty.
than accuracy does. With the layer, correct runs
                                                                           The option measures show how: under orchestra-
take fewer steps relative to the gold solution in all
                                                                           tion the investigators choose fewer options, losing
seven models (execution efficiency +25 points, +27
                                                                           6.9 points of recall and 6.7 of precision, while the
even for the investigators, whose accuracy it does
                                                                           other two groups choose more of the right ones
not raise), and failed runs reach their milestones
                                                                           (recall +14.3 and +12.8). The tool orchestration
earlier (temporal progress efficiency +15, seven of
                                                                           score rises in all seven models (+30).
seven); every group makes fewer calls on both cor-
rect and wrong tasks. Orchestration lets even failed                       HDR (Table 7). Orchestration’s gain for the pre-
runs get further: goal progress on incorrect tasks                         mature answerers is largest on parallel tasks (+36.6
rises in all seven models (+6.5 points; investiga-                         points), against +21.6 when SQL comes first and
tors +9.6). The early stoppers’ layer gain sits on                         +13.7 when search comes first. With the layer, more
easy tasks (+26.7 points) and vanishes on hard ones                        of the early stoppers’ attempted tool calls succeed
(−1.0). Compaction lowers execution efficiency in                          (+6.6 points). Under the benchmark’s own limits,
all seven models (−8.6), partly because the metric                         compaction raises the share of runs that time out
counts each memory rewrite as a step.                                      in all seven models (+9.7 points; early stoppers
                                                                           +26.2), from 2.2% for the baseline agent.
FDABench reports (Table 5). Orchestration
raises the rubric score by 33.3 points for the prema-
ture answerers and lowers it by 5.1 for the inves-
tigators. Of the four rubric keys, the layer raises


                                                                      30
```

<!-- page 31 -->

```
Score Arch.   Astro. Biomed.    Env. Legal Wildf. Pipeline   Calls   In (k) Out (k) Time (s)
                 baseline   82.4   50.0   75.0     83.3    83.3   90.0   93.1     35.8    3.8  47.8       1.9      104
                 +S         −0.9   +0.0   −2.1     −3.0    −8.8   +1.7   +3.8     +3.7   −1.1 +73.1      −0.5      −19
Opus 5.5
                 +M         +0.5   +0.0   +6.2     +8.1    −1.2   −1.7   −1.2     +5.7   +2.0 +39.1      +4.7      +42
                 +C         +0.4   +0.0   +2.1     −5.4    +1.2   +0.0   +2.0     +2.1   +1.2 −13.3      +1.5      +31
                 baseline   81.0   50.0  75.0      88.9    88.3   80.0  93.1      45.7    3.5  35.4       1.5        49
                 +S         −1.4   +0.0 −6.2       −2.2    −4.1   −0.8  +2.8      +0.1   −1.5 +57.4      −0.6        +9
GPT-6 Astra
                 +M         −6.0   +0.0 −16.7      −8.9    +2.6   −2.5 −15.5      +0.8   +2.9 +67.3      +2.1       +63
                 +C         −2.2   +0.0 −4.2       −3.3    −1.7   −0.8 −4.3       +0.9   +1.3 −27.1      +1.6       +34
                 baseline   78.5   50.0  75.0      81.5    88.3   76.7   88.9    36.2     5.5  87.3       3.5      213
                 +S         +0.9   −6.2 −1.0       −4.6    −1.8   +6.7   +2.6    −1.3    −1.2 +116       −0.6      −43
Sonnet 5.5
                 +M         −2.4   −2.1 −11.5      −2.8    −5.8   +0.0   +2.3    +9.0    −0.5 −3.3       +1.4      −53
                 +C         −1.9   −6.2 −5.2       −2.8    −0.8   +0.0   −1.1    −1.8    +1.6 −24.4      +2.6      +48
                 baseline 22.2    4.2      41.7      3.7    12.5 20.4     40.9     2.1    1.7  12.5       1.2      147
                 +S        +4.8 +4.2       +2.6    −7.7    −1.7 +12.3     +7.4    +2.0   −0.3 +53.9      −0.3     −343
GPT-5.5
                 +M       +45.4 +31.2     +29.7    +57.2   +55.5 +51.4   +39.0   +43.1   +4.2 +71.1      +5.2     +290
                 +C        +0.1 +0.0      −2.6     −4.3     +5.4 −0.4    −0.9     +0.6   +0.2 −24.0      +0.9      −8
                 baseline 36.5 25.0        25.0    24.6    45.8 29.8      55.5    24.9    2.6  20.2       1.4      131
                 +S        +7.0 −1.0      +10.9    −5.2    −4.0 +14.8    +13.9    +4.3   −1.7 +38.2      −1.7     −625
GPT-5.4
                 +M       +15.3 +11.5     +24.5    +6.7    +5.0 +27.5     +8.2   +12.3   +4.3 +72.2      +4.5     +593
                 +C        +0.8 −3.1       +3.6    +3.3    +2.2 +1.4     −1.9    −3.1    +1.3 −13.6      +1.6     +130
                 baseline   49.9   41.7   41.7      22.2  62.4 39.1      74.9    32.2      7.1   180      13.7      180
                 +S         +3.8   −2.1   −8.3     +23.6 −10.3 +17.5     −0.5    +3.9    −4.9 +247       −7.0      −47
Gemini 2.5 Fl.
                 +M         −6.2   −2.1   −8.3      +1.4 −19.7 −3.3      −1.9    −3.9    +12.4 +585      +16.0     +131
                 +C         −0.4   −2.1   −2.1     −6.9 −3.2 +4.2        +0.7    +1.1     +7.4 −94.7     +11.4     +118
                 baseline 21.0 25.0    27.3        33.3     17.0 17.1     19.6    18.7   7.4  136         16.6  7027
                 +S       +15.7 −6.2 +12.5        +21.9    +17.8 +18.5   +21.5   +10.0 −47.8 +227       −99.7 −10894
GLM-4.7-Fl.
                 +M        +3.3 +14.6 −14.8       −11.5     +4.1 +2.1    +13.6   −2.1 +20.5 +595        −10.0 −4842
                 +C       −0.4 +2.1    +1.1        −5.2    −6.8 −2.9      +9.2   −1.0 +89.2 +1019        +204 +16830

Table 3: KramaBench in its own metrics. End-to-end score overall and in each of the six domains, pipeline design
(share of the human-annotated key functionalities an LLM judge finds in the executed code, judged by GPT-5.4
with the benchmark’s prompt), LLM calls, input and output tokens (thousands) and runtime per task. Each model’s
first row is the baseline agent; the next three rows give the change made by the layer (+S), orchestration (+M) and
compaction (+C), each averaged over the settings of the other two. Rates are in points.




                                                            31
```

<!-- page 32 -->

```
Acc    Easy    Med.   Hard     EE    GPR     TPE Calls (C) Calls (W)     In (k) Out (k)
                  baseline   70.8    91.6   67.8 46.0  57.9 40.9         88.7      6.8         8.0    68.3      3.1
                  +S         −2.3    +0.2   −2.1 −7.1 +29.7 −5.5         +9.5     −5.3       −6.2    +381     −4.3
 Opus 5.5
                  +M         +1.5    +0.6   +1.8 +2.0 −16.0 +12.1        −7.7     +7.9       +11.2   +321     +12.7
                  +C         −0.3    +0.2   −0.8 +0.5 −3.8 −0.2          +0.0     +6.6        +8.5   +44.9    +12.1
                  baseline   71.9   90.8    68.5 52.0  65.7       44.3  93.7        5.8       7.2      79.2     1.6
                  +S         −1.2   −0.2    −0.6 −5.5 +27.0       +0.1  +7.0      −9.5      −35.2     +222    −35.2
 GPT-6 Astra
                  +M         −2.0   −2.5    −0.8 −5.3 −10.4       +7.7 −9.1       +11.1     +44.7     +416    +44.7
                  +C         −0.1   −2.1    +1.3 −2.1 −13.1       +1.7 −12.1      +15.5     +56.1     +300    +67.9
                  baseline   65.7   92.2    61.0 37.2      28.1   40.5    39.3    28.4       38.6     436      23.4
                  +S         −1.3   −2.5    −0.2 −3.4     +25.4   +1.6   +35.7   −25.3      −33.0    +907     −29.9
 Sonnet 5.5
                  +M         +1.3   +0.2    +1.8 +1.7     −2.1    +9.0   −3.0    +10.3      +20.5    +651     +20.6
                  +C         −2.3   −1.4    −2.9 −1.9     −3.2    −6.4    +1.7   +17.2      +21.1    −123     +35.8
                  baseline   62.9   90.9    56.3 39.1  58.1       42.3  89.5       6.6        8.0      109      4.1
                  +S         +0.9   −1.0    +1.2 +3.0 +44.8       +0.5 +15.7     −60.3     −108.5     −6.3    −91.5
 GPT-5.5
                  +M         +0.4   +0.0    +1.1 −1.4  +4.0       +0.1 −1.5      +15.0      +31.0     +233    +30.6
                  +C         −2.7   −2.1    −1.8 −7.5 −23.9       −0.7 −15.0     +65.2     +121.8     +354     +113
                  baseline   28.2    52.4   22.4  7.9      59.2   14.3  96.0       5.8         5.8    50.4      2.1
                  +S         +6.7   +10.8   +6.1 +1.9     +22.7   +5.6  +5.0      −2.7       −1.7    +295     −0.2
 GPT-5.4
                  +M         +6.7   +10.9   +6.6 −0.4     −1.1    +7.5 −13.2      +6.2       +14.7   +277     +11.7
                  +C         +6.4    +7.0   +7.2 +2.0     −1.7    +3.5 −1.6       +5.3       +11.3   +85.2    +14.2
                  baseline 22.2      42.9 17.8   3.0  37.7         7.9  64.4      11.6       14.7  2986        12.2
                  +S       +13.4    +24.5 +11.7 +0.6 +12.3        +8.5 +16.7     −21.5      −27.7 −514        −30.6
 Gemini 2.5 Fl.
                  +M        +2.7     +3.2 +2.3 +3.2 −16.7         +7.4 −19.3     +43.8      +58.5 +1817       +61.0
                  +C       −5.3     −9.7 −4.0 −2.2 −6.8           −3.4 −9.2      +41.2      +58.4 −1629       +64.7
                  baseline 15.1   30.6      10.1  6.8      20.5 15.8   38.7       37.2        49.4    1947     45.8
                  +S       +10.6 +28.8      +5.6 −2.6     +16.1 +10.1 +14.1      −68.9      −76.5     +799    −121
 GLM-4.7-Fl.
                  +M        +4.2  +4.9      +5.0 −0.2     −0.8 +1.6 −6.1         +31.8       +37.6   +1257    +91.6
                  +C       −5.8 −13.4       −3.3 −2.4     −7.6 −6.1 −13.6        +99.7      +156.7    +450    +367

Table 4: DataClaw in its own metrics. Judged accuracy overall and by difficulty; execution efficiency (EE, gold
steps over agent steps, correct tasks only); goal progress rate (GPR, share of gold milestones reached) and temporal
progress efficiency (TPE, γ = 0.9), both on incorrect tasks only, judged by GPT-5.4; LLM calls on correct (C) and
wrong (W) tasks; input and output tokens (thousands) per task. Each model’s first row is the baseline agent; the next
three rows give the change made by the layer (+S), orchestration (+M) and compaction (+C), each averaged over the
settings of the other two. Rates are in points.




                                                          32
```

<!-- page 33 -->

```
RS    SQL     Ext. Logic Compl.      R-1    R-L   TR   TF1   TOS     SR    Calls   In (k) Out (k) Time (s)
                 baseline   59.8   32.7   76.3    85.7   45.6    36.5 14.2 57.3 70.6 35.5        97.9     4.7  102        4.0      133
                 +S         −1.3   −0.1   −6.4    −1.6   −0.2    +0.3 +0.1 −4.6 −3.7 −2.5        +0.4   −2.8 +90.8      −3.9       +44
Opus 5.5
                 +M         −8.1   −4.9   −8.0    −4.7   −7.9    −1.4 −0.7 +25.6 +19.7 +55.3     −1.2   +13.9 +210      +28.6     +364
                 +C         +1.5   −2.5   −0.2    +0.3   +1.6    −0.4 −0.2 +0.1 +0.2 +0.3        −1.4    +4.9 −53.5      +9.6     +135
                 baseline   59.4   25.2  83.7     86.7   42.0    33.4 12.6 72.0     82.6 36.4    96.2   9.7      241     7.7       545
                 +S         +0.8   +3.6 −2.4      +0.5   +1.7    +0.4 +0.1 +2.0     +1.4 +1.5    −1.0  +2.3     +425    +3.0     +1605
GPT-6 Astra
                 +M         −3.9   −2.4 −8.2      −3.6   −1.4    +0.1 −0.1 +12.1    +7.5 +52.8   −1.6 −17.0     −153   −64.4      +172
                 +C         −8.1   −0.6 −15.4     −9.5   −6.9    −0.2 +0.2 +1.0     +0.6 −1.1    −0.9 +44.6     +253   +97.2     +3945
                 baseline   46.3   25.2   54.6    74.1   31.2    34.8 13.9 58.5 72.2 36.0        97.1     5.5  126        4.8      184
                 +S         −0.7   +0.6   −3.4    +0.8   +1.0    +0.1 +0.0 −0.9 −0.8 −0.3        −0.4   −1.6 +195       −1.1       +17
Sonnet 5.5
                 +M         −3.3   −1.9   +2.3    −6.7   −3.3    −0.8 −0.3 +20.3 +14.6 +52.2     −0.1   +10.7 +222      +24.2     +317
                 +C         +0.9   +0.5   −3.3    +2.7   +1.4    −0.3 −0.2 −0.4 +0.1 +0.7        −1.8    +5.6 −51.2     +12.6     +158
                 baseline   9.9 12.4        1.7 21.4       3.9 17.4   7.6 26.3 37.6 24.5 59.5            11.2   150       4.9     1716
                 +S        +0.4 +0.0      −0.5 +0.7       +1.4 −0.3 −0.1 −2.3 −2.1 −0.9 −2.1             +1.4 +172       +1.6     +377
GPT-5.5
                 +M       +46.6 +13.4     +71.9 +63.0    +38.2 +20.8 +7.2 +57.4 +53.5 +65.5 +24.0        +3.4 +89.8     +19.7     +444
                 +C       −0.7 −0.9       −1.7 +0.2      −0.3 −0.8 −0.3 −0.7 −0.6 −0.7 −2.0              +8.8 −58.7     +14.2     +110
                 baseline 27.9     10.1    25.7 59.6      16.3   33.6 12.9 27.4 39.3 22.8 59.8            2.6  31.7       2.0    2145
                 +S        +2.4    +5.1   −0.5 +1.8       +3.4   +0.4 +0.2 +3.8 +5.6 +5.0 −2.6           +0.3 +93.8      +0.3    +708
GPT-5.4
                 +M       +19.9    +8.5   +33.9 +18.1    +19.2   +2.7 +0.8 +50.4 +44.1 +61.5 +20.8      +18.1 +225      +19.9   −1169
                 +C        +0.4    +2.8   −3.9 +2.4       +0.3   +0.0 −0.1 +0.8 +0.9 +0.1 +2.7           +4.9 −65.5      +4.8     +72
                 baseline   24.5   10.1    28.4   48.8   15.4    36.8 15.4 51.0 65.9 38.5 67.3           10.9   454     12.5       218
                 +S         +0.3   +1.1   −2.1    −0.3   +0.9    −0.0 +0.1 +8.0 +7.3 +6.9 +1.0          −6.0 +330      −15.7     +1736
Gemini 2.5 Fl.
                 +M         +5.4   −4.1   +19.3   +5.9   +5.4    +3.3 +1.0 +20.3 +14.1 +42.4 +16.7      +60.2 +1504    +64.6     +2712
                 +C         −0.4   −0.6    +0.5   −1.5   −3.0    −0.1 −0.1 +0.5 +0.4 −0.1 +0.2          +33.9 −925     +18.8     +1061
                 baseline   29.2    5.0   49.8    46.1    15.8   33.1 13.0 43.7 58.6 32.7        46.0     6.1    113     13.3    5199
                 +S         −2.0   +0.1   −6.2    +1.3   −1.4    +0.2 +0.1 −0.1 +0.5 +1.2        −4.7    +1.9   +486    +14.7   −2025
GLM-4.7-Fl.
                 +M         +4.0   +6.8   −2.7    +4.0   +10.1   −5.4 −2.6 +20.6 +15.5 +46.3     +9.7   +64.4   +617    +122    +1341
                 +C         +0.8   +1.8   +0.6    +0.5    +1.2   −0.3 −0.1 +10.5 +8.5 +4.0       +1.5   +70.8   +504    +146    +8472

Table 5: FDABench reports in their own metrics. Rubric score (RS) and its four keys (SQL accuracy, external
integration, logical reasoning, completeness), ROUGE-1 and ROUGE-L, tool recall (TR) and tool F1 (TF1) at the
level of tool names, tool orchestration score (TOS, the released DAG evaluator), tool success rate (SR, runs that
attempted a tool), external LLM calls, input and output tokens (thousands) and latency per task; 218 gold-labelled
report tasks. Each model’s first row is the baseline agent; the next three rows give the change made by the layer
(+S), orchestration (+M) and compaction (+C), each averaged over the settings of the other two. Rates are in points.




                                                                    33
```

<!-- page 34 -->

```
EX    Easy    Med.    Hard    Prec.    Rec.   TF1   TOS     SR    Calls   In (k) Out (k) Time (s)
               baseline  70.0     65.2    66.7  73.8      93.3     88.3 75.7 32.2     99.7     6.3   129        2.6      150
               +S        +0.0     +1.1    −0.2 −0.2       −0.2     +0.5 −0.5 −1.1     +0.1    −0.4 +100        +0.2     +164
Opus 5.5
               +M       −10.5     −9.8    −9.9 −11.1      −2.5     −6.5 +15.6 +22.4   −0.4    +8.0 +47.4      +11.7     +216
               +C        −3.1     +4.3    −5.0 −3.9       −1.4     −1.6 +0.5 +0.1     −0.4    +3.2 −41.9       +6.3      +90
               baseline  66.6  69.6  64.0  67.5           90.0     86.7 78.9 33.5     98.7   9.9       280     2.7       601
               +S        +2.3 −0.5   +3.7  +2.0           −0.2     +1.3 +0.1 −1.5     +0.1  +4.3      +290    +5.7     +1762
GPT-6 Astra
               +M       −17.3 −12.5 −16.4 −19.2           +0.2     −8.8 +13.6 +18.8   −0.4 −19.9      −331   −45.9      +179
               +C        −4.3 −2.7 −4.6 −4.5              −0.4     −3.2 −0.1 +0.2     +0.1 +39.3      +236   +65.8     +3526
               baseline   55.6    43.5    54.4    60.0  90.5       83.0 76.4 32.6     99.0      7.5   158       5.2      247
               +S         +0.8    +4.3    +0.9    −0.3 −1.3        −0.3 −0.3 −0.2     +0.0     +0.6 +149       +0.9     +118
Sonnet 5.5
               +M         −5.9    −5.4    −7.0    −5.3 −17.7       −5.5 +13.8 +21.5   −0.2     +5.0 −15.0      +6.2     +174
               +C         −5.0    +1.1    −7.0    −5.3 −2.0        −2.1 +0.6 +0.2     −0.3     +5.1 −41.5      +8.0     +166
               baseline     3.0     3.3     1.8     3.8    63.7 40.9    0.3   0.1 100.0         1.0   6.6       0.3      590
               +S         −0.3    −0.8     +1.8   −1.6     +0.7 +0.3 +0.1 −0.4 −13.5           +0.8 +64.3      +1.6     +990
GPT-5.5
               +M         +37.4   +34.5   +32.0   +42.0   +17.1 +26.7 +90.6 +53.7  +8.9       +18.1 +179      +18.8    +2756
               +C          +0.0   −1.4     +0.9   −0.2     +1.0 +1.1 +0.2 −0.0 −1.0            +2.8 −44.9      +2.6     +321
               baseline    4.4      2.2    3.5     5.6     63.6    51.8 25.1    8.8    66.4     1.7  11.0       0.2      356
               +S         +2.2     +3.0   +1.8    +2.3     +2.0    +1.9 +3.0 +3.0      +1.5    +0.6 +56.3      +0.7    +1416
GPT-5.4
               +M         +6.4    +10.6   +3.9    +7.0    +12.8    +1.8 +59.7 +40.3   +18.5   +13.4 +114       +9.5     +646
               +C         −0.5     +0.3   −1.3    −0.2     +0.2    −0.5 +1.4 +1.0      +3.2    +2.8 −15.2      +1.8     −74
               baseline    7.5     4.3      5.3   10.0    64.2     54.7 64.7 26.6     85.7      6.9    189      4.4      186
               +S         +0.1    +3.3     +0.4   −1.1    +2.3     −1.8 +1.5 +3.6     +2.3     +5.0   +196     +4.4    +2338
Gemini 2.5 Fl.
               +M         +4.8    +5.4     +4.8   +4.5    +1.2     +3.7 +20.8 +30.4   +5.0    +18.6   +114     +9.0    +2538
               +C         −1.8    −3.3     +0.0   −2.7    −3.3     −1.8 −0.1 −0.8     −2.1    +10.2   −121     +7.5     +834
               baseline    3.4     6.7     3.5      2.5  58.5 41.2 57.5 22.6          54.3      5.9    100     14.9     6126
               +S         −0.2    −2.2    −0.2     +0.3  +0.2 −0.1 +1.0 +4.3          −0.2     +2.8   +161     +9.1    +1172
GLM-4.7-Fl.
               +M         +1.0    +2.2    +0.2     +1.2 −10.9 +21.8 +14.3 +24.2       +9.1    +41.1   +230    +80.0    +2305
               +C         +0.1    −1.1    −1.1     +1.2  +0.1 +2.1 +6.3 +3.7          +2.5    +43.3   +176    +94.2    +1387

Table 6: FDABench multiple choice in its own metrics. Exact match of the option set (EX) overall and by
difficulty, precision and recall of the chosen options, tool F1, tool orchestration score (the released evaluator’s
fallback, as choice tasks have no released DAG), tool success rate (runs that attempted a tool), LLM calls, input and
output tokens (thousands) and latency per task; 320 multiple-choice tasks. Each model’s first row is the baseline
agent; the next three rows give the change made by the layer (+S), orchestration (+M) and compaction (+C), each
averaged over the settings of the other two. Rates are in points.




                                                              34
```

<!-- page 35 -->

```
Succ. S2SQL SQL2S           Par. LLM calls Tool calls Tool SR       In (k) Out (k) Timeout
                baseline   61.1     50.0     54.7     77.3         7.0        5.8     99.4      264       4.9       0.0
                +S         −0.8     −0.4     −2.1     +1.3       −1.6        −1.6     +0.4     +197     −1.0       +0.2
 Opus 5.5
                +M         −1.1     +5.6     −2.6     −1.7       +15.1       +9.4     −0.5    +94.6     +18.1      +0.2
                +C         +0.9     +3.9     +0.1     +0.8        +6.5       +0.2     −0.8    −22.6      +6.5      +0.3
                baseline  68.9      63.8     61.1  84.9          32.7       32.6      99.7  2127         13.1      4.0
                +S        +0.1      −1.3     −0.6  +1.9          −1.8       −0.5      −0.0  +767        −3.4      −0.2
 GPT-6 Astra
                +M       −14.7     −11.6    −14.4 −16.6         −37.1      −28.4      −0.0 −1743       −87.1     −13.6
                +C        −7.2      −3.0     −9.0 −6.1          +47.2      +16.1      −0.1 −219         +108     +10.7
                baseline   60.5     53.4     54.2     74.8       21.9        14.8     99.9     1738     48.1       4.2
                +S         −1.4     +0.4     −1.1     −2.9      −12.5       −7.4      −0.0     +385    −20.2      −2.0
 Sonnet 5.5
                +M         −3.0     −3.0     −3.3     −2.5       +6.6       +11.1     +0.0     −720    −20.8      −1.6
                +C         +1.3     −1.3     +2.8     −0.0      +13.6        +1.6     −0.3     −526    +25.3      +0.9
                baseline     9.3     27.0      2.3    12.6         5.3        0.1      83.3     90.4      1.5       0.1
                +S          +1.2     +1.2     +0.3    +2.9       −0.2       −0.4       +3.9    +331     −1.5       +3.5
 GPT-5.5
                +M         +42.8    +20.2    +40.1   +58.3       +32.7      +22.7      +5.6    +397     +38.8      +8.7
                +C         −2.1     −4.8     −1.6    −1.6         +9.2       +2.9      +1.7   −61.9      +8.9      +3.2
                baseline     8.1     9.2       5.3    12.3         2.4        1.4     86.6      37.1      0.4      0.4
                +S          +4.5    +2.6      +1.0   +11.4       −0.5       −0.0      −0.6     +122     −0.6      −0.4
 GPT-5.4
                +M          +7.4    +7.2      +3.0   +14.9       +17.8      +10.0     +5.9     +162     +12.8     +3.0
                +C          +0.9    −2.0      +0.9    +2.5        +5.3       +2.7     −1.4     +7.0      +4.7     +0.3
                baseline   18.7       6.9     9.9  39.5            9.1        7.3      80.3     241       3.8       0.0
                +S         +4.2      +0.9    +1.5 +10.5           +5.0       +1.6     +10.3    +611      +3.8     +10.7
 Gemini 2.5 Fl.
                +M         −3.4      +2.6    +0.5 −13.0          +35.3      +18.6     −7.3     +395      +7.0     +11.1
                +C         −2.9      +0.0    −2.0 −5.9           +28.9      +10.6     −2.1     +178     +15.7      +7.2
                baseline     5.5     3.4       2.0    12.7         8.0       11.4      51.7     236      27.1       6.6
                +S          +0.1    −0.9      +1.1    −1.1       −9.8       −6.5       +3.0    +491    −19.9       +6.1
 GLM-4.7-Fl.
                +M          +2.0    −2.6      +1.6    +4.9       +42.6      +24.6     +16.5    +202    +74.4      +28.6
                +C          +3.8    −0.9      +1.8    +9.5       +73.2      +43.5      +1.9    +727     +205      +45.1

Table 7: HDR in its own metrics. Success rate overall and by task type (search then SQL, SQL then search,
parallel), LLM calls, tool calls and their success rate (runs that attempted a tool), input and output tokens (thousands)
per task, and the share of runs that exceed the benchmark’s limits of 300 tool-calling turns or 3,600 seconds. Each
model’s first row is the baseline agent; the next three rows give the change made by the layer (+S), orchestration
(+M) and compaction (+C), each averaged over the settings of the other two. Rates are in points.




                                                          35
```

<!-- page 36 -->

```
M       Implementation and Compute                            Opus 5.5, Gemini 2.5 Flash and text-embedding-3-
                                                              small), so these agents run on CPU nodes (48 cores
Software. The harness is written in Python 3.10
                                                              and 256 GB of memory per job), each job running
and calls every API model through an OpenAI-
                                                              many tasks in parallel. GLM-4.7-Flash (30B pa-
compatible chat-completion interface. Tool code
                                                              rameters, 3B active) is served with vLLM in BF16
runs in a separate Python process with a time
                                                              on NVIDIA A100 80GB GPUs, with tensor paral-
limit, SQL runs on read-only copies of the bench-
                                                              lelism of 2 or 4 and a context of 131,072 tokens.
mark databases (SQLite, and BigQuery for the
                                                              The open-weight layer authors of Figure 24, Minis-
FDABench tasks hosted there), and web search
                                                              tral 3B, 8B and 14B (Liu et al., 2026a) and Mistral
uses Perplexity Sonar1 . The semantic layer’s dense
                                                              Small 3.2 24B3 , are served the same way on two
channel embeds entries with text-embedding-3-
                                                              A100 GPUs.
small2 , and its lexical channel scores the term over-
lap of identifiers, codes and units. The main li-             Artifacts. We use the benchmarks as their cre-
braries are vLLM 0.22.1, PyTorch 2.11, pandas 2.3             ators intend, for evaluation only. DataClawBench
and NumPy 2.2.                                                and FDABench are released under the MIT license
                                                              and HybridDeepResearch under Apache-2.0; the
Hardware. All models except GLM-4.7-Flash
                                                              BIRD (Li et al., 2023) and Spider (Yu et al., 2018)
are accessed through their providers’ APIs, which
                                                              databases that FDABench draws on are under CC
do not disclose their parameter counts (GPT-5.4,
                                                              BY-SA 4.0, and KramaBench’s dataset card lists
GPT-5.5, GPT-6 Astra, Claude Sonnet 5.5, Claude
                                                              a Creative Commons license. The tasks are in
    1
    https://openrouter.ai/perplexity/sonar                    English; DataClaw’s data, which its creators de-
    2
    https://developers.openai.com/api/docs/                   identified, includes entity names in Chinese. We
models/text-embedding-3-small
                                                              collect no data about people, and the hand checks
                                                              of task-demand labels were done by the authors.
                                                              The semantic layers, run traces and labels we derive
                                                              are intended for research use.
                                                              Time per task. Pooled over the tasks of all five
                                                              benchmarks and all eight configurations, solving
                                                              one task with an API model takes a median of 6.6
                                                              minutes and 12 model calls: 4.5 minutes and 7 calls
                                                              for a single agent, and 9 minutes and 17 calls with
                                                              orchestration. By benchmark, the median ranges
                                                              from 2.1 minutes and 5 calls on KramaBench to
                                                              9.1 minutes and 15 calls on FDABench reports.
                                                              Solving one task with GLM-4.7-Flash takes a me-
                                                              dian of 25 model calls, from 15 on FDABench
                                                              multiple-choice to 47 on DataClaw. A semantic
                                                              layer is written once per benchmark, in one pass of
                                                              the author over every source: the DataClaw layer
                                                              took about 1,800 calls and 17 minutes with GPT-
                                                              5.5, and 31 to 58 minutes with the smaller authors;
                                                              the KramaBench and FDABench layers, with about
                                                              47,000 and 350,000 entries, took several hours each.
                                                              Appendix K gives the cost per task in dollars.




                                                                 3
                                                                  https://huggingface.co/mistralai/
                                                              Mistral-Small-3.2-24B-Instruct-2506


                                                         36
```
