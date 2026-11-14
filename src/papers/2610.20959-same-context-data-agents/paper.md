---
source: 2610.20959-same-context-data-agents.pdf
part: paper
converted: 2026-11-14
converter: pdftotext-layout
---

# Same Context, Different Agents: Semantic Layers, Orchestration and Memory Compaction · 正文

> 由 `pdftotext -layout` 自动转换，保留原文页码 `<!-- page N -->`；公式/表格如有版式误差回同目录 PDF 核。
> 参考文献见 [references.md](./references.md)；附录见 [appendix.md](./appendix.md)。

<!-- page 1 -->

```
Same Context, Different Agents: A Behavioral Study of Semantic Layers,
                                           Multi-Agent Orchestration and Memory Compaction in Data Agents

                                                              Zhivar Sourati1,2 Marianne Menglin Liu2 Zheng Wang2
                                                              Rongguang Wang2 Sai Ashish Somayajula2 Tao Sheng2
                                                                      Kyu J. Han2 Sujith Ravi2 Dan Roth2,3
                                                  1                                              2                    3
                                                      University of Southern California              Oracle AI            University of Pennsylvania


                                                               Abstract                                   Same context for every agent
                                                                                                          “Which city in both the southern and
                                                                                                          western hemispheres is most populous?”
                                             Answering questions over heterogeneous
arXiv:2610.20959v2 [cs.CL] 22 Oct 2026




                                             data means combining evidence from files,                     Investigator       Premature          Early
                                                                                                                              answerer          stopper
                                             databases, documents and the web. Data agents
                                             automate this, but their success depends on                   Let me look.        I know this!     I give up.       ?

                                             context. Three context-engineering techniques
                                             (CETs) help by shaping it: semantic layers de-
                                             scribe the data, orchestration splits work among             São Paulo   ✓       Lima        ✗   “no data”      ✗   …
                                             agents, and compaction condenses interaction
                                             history. Existing studies validate each CET                 Figure 1: Same context, different agents (illustra-
                                             alone, leaving open how agent behavior shapes               tion). Given the same question and data, an investiga-
                                             its effect. We present a comprehensive anal-                tor checks every source and answers from the data, a
                                             ysis of the three CETs, alone and combined,                 premature answerer answers without looking, and an
                                             with seven large language models (LLMs) on                  early stopper gives up partway.
                                             1,514 long-horizon tasks from five benchmarks,
                                             covering behavior, accuracy and cost. We find               built on large language models (LLMs) that reason
                                             that data agents without CETs form three be-                and act with tools (Yao et al., 2022; Jimenez et al.,
                                             havior groups: investigators, premature answer-             2024; Liu et al., 2026b) are increasingly applied to
                                             ers that answer without inspecting data, and
                                                                                                         this problem (Hong et al., 2025; Jing et al., 2025)
                                             early stoppers that give up. Each CET delivers
                                             its known benefit, from more investigation to               and complete ever longer tasks (Kwa et al., 2025),
                                             smaller prompts, but only the behavior group it             yet they remain unreliable (Jing et al., 2025; Lai
                                             matches turns that benefit into accuracy, such as           et al., 2026). Much of the difficulty comes from
                                             premature answerers under orchestration. For                the model’s context. The data is too large to show
                                             investigators, the same CETs can hurt: the se-              in full, so the agent must decide what to look at; its
                                             mantic layer stops them from looking, orches-               history grows with every step; and models use long
                                             tration makes them overconfident, costing 5
                                                                                                         inputs unevenly, overlooking information in the
                                             percentage points, and compaction makes them
                                             repeat steps. Combining CETs yields smaller
                                                                                                         middle of a long prompt and degrading as it grows
                                             gains and losses than their sum. We derive                  even when it holds what they need (Liu et al., 2024;
                                             guidance for choosing CETs by agent behavior,               Du et al., 2025). The result is an agent that forgets
                                             task demands and accuracy-cost trade-offs.                  what it found, states values it never computed or
                                                                                                         acts without knowing where to look. Given the
                                         1   Introduction                                                same context, agents fail differently: one checks
                                         The goal of data analysis is to turn raw data into an-          every source, another answers without looking, and
                                         swers. Analysts start from a question but must find             a third gives up partway (Figure 1).
                                         the relevant sources among many files, tables, docu-               Context engineering designs what an LLM con-
                                         ments and web pages (Lai et al., 2026; Zhang et al.,            ditions on at each step (Mei et al., 2025). Three
                                         2026; Wang et al., 2026; Wu et al., 2026), read data            context-engineering techniques (CETs) target these
                                         that is heterogeneous across and within sources,                problems (Figure 2B). A semantic layer supplies
                                         with irregular layouts, entity names in multiple lan-           a curated description of the data (Sequeda et al.,
                                         guages, obfuscated columns and metrics defined                  2024; Rumiantsau and Fokeev, 2026; Chong et al.,
                                         elsewhere (Ma et al., 2026; Li et al., 2026; Lei                2026). Orchestration distributes work among a
                                         et al., 2025), align it and compute a result. Agents            planner and specialist agents, each with its own

                                                                                                     1
```

<!-- page 2 -->

```
A A question over heterogeneous data
     Q Question                                                Files                            Database                      Documents                      Web
     In 2022, which exchange had the                       company_profile.csv          listing_status                      market value is            which exchange lists
    highest average market capitalization                  601899 Zijin Mining          code   delisted                  reported in units of          each firm: Shanghai,
    among listed mining firms?                             market_cap.csv               601899 no                        10,000 yuan                   Shenzhen,
    steps: firms 2022 caps average by exchange             601899.SH 1843000            000001 yes                       definitions.pdf               public pages
                                                           codes written two ways         delisted firms remain                units differ            facts outside the data
   B A baseline agent and three context-engineering techniques (CETs)                                                                         C What we ask
      Baseline agent                    Semantic layer                  Orchestration                        Compaction                           accuracy     behavior   $ cost
                                                                                                                                              same CET, different LLMs
    think find mining firms
                                   market_cap.csv                   planner splits the task                     memory
                                    ontology                                                                 Goal                                  +                  ? ? $?
    act   read_csv(...)
                                   code = company id                 1 firms + caps     files                avg by exchange
    obs   300 rows
                                     profile                                                                 Done
    act   SQL: SELECT ...      +   cap in 10k yuan             +     2 drop delisted SQL         +           units found                           +                  ? ? $?
                                     context                         3 exchanges        web                  Values
                                   joins profile on code                                                     means, sources                   CETs combined
                                                                   each with its own context                 Open
               context grows                                                                         steps   delisted?                             +                  ? ? $?
               every step            added to the prompt           verify /      final answer        1 40

    one agent, one context         ? look, or stop
                                     looking?                       ? investigate,
                                                                      boxed in?
                                                                                   or                 ? save, or lose
                                                                                                        what was found?                         does a CET help every LLM?
                                                                                                                                                do combined CETs add up?

Figure 2: Data agents and the context-engineering techniques that help them. Data agents answer questions
over heterogeneous data, and context-engineering techniques (CETs) help by shaping the context the model works
from: a semantic layer describes the data, orchestration splits the work and compaction condenses the history. What
we do not yet know is how each changes what different LLMs do, alone and combined.

context (Wu et al., 2023). Compaction replaces the                                         spect it with tools) or stop looking, does orchestra-
growing history with a bounded working memory                                              tion make it investigate or box a strong one in, and
(Packer et al., 2023; Zhou et al., 2026; Kang et al.,                                      does compaction save context and money or lose
2025). Each is usually studied alone, in a setting                                         what was found? RQ4: Do CETs add up?
built for it, and judged by its average accuracy ef-                                          We study these questions where CETs are
fect, although all three edit the same finite prompt                                       pushed to their limits: long-horizon tasks whose
(Section 5). Such studies tell whether a CET helps,                                        evidence is spread over files, databases, documents
but not what it changes in how an agent works, for                                         and the web, where the agent must choose what
which models or when CETs meet.                                                            to inspect. Each CET is switched on or off on top
   Practitioners need to know which failure their                                          of a baseline agent, a single tool-using agent with
agent has, which CET repairs it and when it breaks.                                        a growing context, and we test all eight combina-
Asked the question in Figure 1, GPT-5.4 opens the                                          tions with seven LLMs on five benchmarks (1,514
file that answers it and replies São Paulo; given a                                        tasks), with model, tools, limits and prompt fixed.
semantic layer naming that file and saying to ver-                                         A CET’s effect is not a property of the CET but of
ify values with tools, it repeatedly replies “Lima”                                        its match with the agent’s behavior: the same CET
without any tool, as if the layer gave it the answer.                                      can rescue one model and degrade another, and
GPT-5.5 answers which of four exchanges had the                                            what it was designed to improve, such as tool use,
highest average market value among mining firms                                            calls and prompt size, can improve while answers
in 5-7 calls; with compaction it records the same                                          get worse. Orchestration gives models that answer
answer by call nine, then “verifies” it for about                                          before looking 23 points at four times the cost; the
300 more actions. Alone, GPT-6 Astra correctly                                             layer gives models that give up a larger gain than
answers in four calls whether any metro area had                                           orchestration at a fraction of its cost; compaction
more identity-theft than fraud reports; with orches-                                       cuts their give-ups on the longest tasks; and no
tration, its verifier refuses a table labeled “Fraud                                       CET raises the accuracy of agents that already in-
and Other” as a stand-in for fraud and after 41 calls                                      vestigate. Choosing a CET is thus a question about
reports the question cannot be determined.                                                 the agent, not a default.
   Such cases raise four research questions (RQs;                                             Our contributions are: (1) a controlled evaluation
Figure 2B-C). RQ1: How do LLMs behave and                                                  of data agents under every combination of seman-
fail as data agents without CETs? RQ2: Does each                                           tic layers, orchestration and compaction, which
CET help every model, and at what cost? RQ3:                                               prior work evaluates one at a time, measuring ac-
What does each CET change in how an agent works:                                           curacy, behavior, cost and each benchmark’s pro-
does a semantic layer make it look at the data (in-                                        cess measures; (2) a behavioral analysis of every

                                                                                      2
```

<!-- page 3 -->

```
run’s trace that sorts the seven LLMs into three            work back. With the layer on, the planner passes
behavior groups and shows that each CET helps               the relevant entries to each specialist.
the groups whose habit it repairs while harming
the investigators, and that combined CETs yield             Compaction. The agent carries a bounded work-
smaller gains and losses than their sum; (3) an             ing memory instead of the full history, rewritten
analysis of wrong answers showing that selecting            after every step: the goal, what is done, computed
the wrong slice of data remains the most common             values with their evidence and open items.
cause after the agent inspects the data, under every
combination of CETs; and (4) practical guidance             3   Experimental Setup
for choosing and combining CETs by agent behav-
                                                            Benchmarks. We use five benchmarks with
ior, task demands and the accuracy-cost trade-off.
                                                            1,514 tasks in total, counting FDABench’s report
                                                            and choice tasks as two. KramaBench (Lai et al.,
2   Framework
                                                            2026) (104 tasks) asks questions over data lakes
An agent answers a question by acting on files,             of many files with irregular layouts. DataClaw
databases, documents and, where allowed, the web.           (Zhang et al., 2026) (492 tasks) poses consulting
Switching each CET on or off on top of a baseline           questions over noisy enterprise tables and policy
agent gives eight configurations that share the same        texts with entity names in two languages, scored by
model, tools, decoding settings and budget of steps         an LLM judge. FDABench (Wang et al., 2026)
and calls (Figure 2B; Appendix A).                          joins a database with documents and web evi-
                                                            dence, as 218 report tasks scored by a rubric and
Baseline agent. A single tool-using agent (Yao              320 multiple-choice tasks. HybridDeepResearch
et al., 2022). At each step it writes a thought and         (HDR; Wu et al. 2026; 380 tasks) gives the agent
issues one action (Python, SQL, a file operation, or        no schema (it must discover tables by querying)
a web or document search), observes the result and          and chains clues across the database and the web.
decides what to do next, until it answers. It there-
fore already plans, inspects any source, tests inter-       Models. GPT-5.4, GPT-5.5 and GPT-6 Astra
mediate results with code and corrects its course           (OpenAI, 2026a,b,c), Claude Sonnet 5.5 and Opus
when an action fails or a result looks wrong. Its           5.5 (Anthropic, 2026a,b), Gemini 2.5 Flash (Co-
prompt tells it that computed values must come              manici et al., 2025) and the open-weight GLM-4.7-
from executed code over the data, not from the              Flash (Zeng et al., 2025), served locally, at provider
question’s wording, and to keep working until it            defaults (Appendix C); GPT-5.5 wrote the layers.
has computed the answer. The CETs do not add
functions the baseline agent lacks; they change its         Metrics and analysis. Accuracy is each bench-
context and how its work is organized.                      mark’s own score (Appendix L). Cost is dollars per
                                                            task at list prices (Appendix K). A CET’s effect is
Semantic layer. A description of the data, writ-            the change when it is switched on, averaged over
ten offline once per benchmark by an LLM from               the settings of the other two. Accuracy effects are
the data, with no answers or task-specific hints.           in percentage points with 95% bootstrap intervals
For every source it records the ontology (what the          over tasks, and group effects average their models.
source, its tables and columns are), the data pro-
file (value samples, units, missing values, parsing         Behavior. From each run’s trace (Appendices B
recipes) and the contextualization (join keys, re-          and D) we measure: Acts, runs at least one tool;
lated sources, ambiguous names). The entries most           Answer grounded (Grounded), the submitted
relevant to the question go into the prompt before          value appears in a tool output; Covers sources
the first step, and the agent must verify them.             (Coverage), share of needed source types touched;
                                                            Persists, three or more actions; Recovers, share
Orchestration. A planner without tools splits               of failed calls followed by a success; No re-
the question into subtasks and delegates them to            peats, no identical action twice; Flags uncertainty
specialist agents for files, Python, SQL, or web and        (Hedges), a hedged answer (annotated by an LLM);
document search. Each uses the baseline agent’s             No give-up, does not end saying no relevant data
tools in its own context and returns a condensed            exists; Answers, ends with an answer; and Long
result. A verifier accepts each result or sends the         loops, 100 or more model calls.

                                                        3
```

<!-- page 4 -->

```
Investigators
4     Results                                                     Opus, Sonnet, Astra               Acts
                                                                  Premature answerers       No               Answer
We answer the research questions in turn: how                     GPT-5.5, GPT-5.4     give-up               grounded
                                                                  Early stoppers
the models behave as baseline agents (RQ1, Sec-                   Gemini, GLM
tion 4.1), whether each CET helps every model                                         Flags                       Covers
                                                                                uncertainty                       sources
(RQ2, Section 4.2), what each changes in how an
agent works (RQ3, Sections 4.3 to 4.5) and whether                                          No               Persists
                                                                                        repeats
the three add up (RQ4, Section 4.6).                                                              Recovers

                                                               Figure 3: How the baseline agent behaves, by behav-
4.1    Three Groups of Baseline Agents
                                                               ior group. Each axis is the share of a group’s baseline
Under identical tools and instructions, the seven              runs that show a behavior, from 0 at the center to 100%
baseline agents fall into three behavior groups, in-           at the outer ring (mean of the group’s models). Investiga-
vestigators, premature answerers and early stop-               tors look and persist, premature answerers often answer
pers, which clustering recovers exactly (Figure 3).            without acting, and early stoppers act but give up and
                                                               repeat themselves.
Investigators lead every benchmark (Table 1). For
each group, our analyses rule out the obvious ex-                                 Krama DataC. FDA rep. FDA ch. HDR
planation.                                                     Opus 5.5            82      71      60        70      61
Investigators’ accuracy advantage is linked to                 GPT-6 Astra         81      72      59        67      69
grounding. Opus, Sonnet and Astra act in almost                Sonnet 5.5          79      66      46        56      61

every run, ground most answers in tool outputs                 GPT-5.5             22      63      10        3          9
                                                               GPT-5.4             37      28      28        4          8
and rarely give up. Their edge is not knowledge:
                                                               Gemini 2.5 Flash    50      22      24        8       19
overall, answers without any tool are right in 7%              GLM-4.7-Flash       21      15      29        3        6
of runs, against 44% after looking (Appendix B).
                                                               Table 1: Baseline agent accuracy in % on each bench-
Premature answering can persist despite rea-
                                                               mark’s own metric, with rows by behavior group (inves-
soning. GPT-5.5 and GPT-5.4 often reply without                tigators, premature answerers, early stoppers).
any tool (on 54% and 24% of tasks), although the
prompt tells them to compute from the data. When               largest gain we measure, 23 points, at four times
GPT-5.5 does act, its accuracy is more than twice              the dollars. For early stoppers, the layer is cheaper
as high, so this is a habit, not a lack of ability or of       and gives them over twice orchestration’s gain (4.6
thought: more reasoning does not reliably remove               against 1.8 points), at 1.1 rather than 2.3 times the
it, while orchestration, which demands evidence,               dollars. Compaction does its job, keeping every
does (Appendix C and Section 4.3).                             prompt small, and pays off where history grows
Early stoppers abandon solvable tasks despite                  longest; averaged over tasks it changes accuracy
substantial effort. Gemini and GLM act, but give               by at most two points. The strongest models are
up with “no relevant data” in about 15% of runs                where the expectation fails: for investigators, every
and repeat an identical action in 28-29%. They do              CET lowers accuracy or leaves it unchanged, at a
not give up for lack of data or effort: when they              higher cost. CETs built to help an agent with its
do, they have usually touched every source type the            context make the strongest models worse.
task needs, after three times as many actions as an            Each CET also responds to a different side of
investigator’s typical run, and at least one investi-          the task. LLMs label what each task demands,
gator solves 80% of those tasks (Appendix D).                  such as an under-specified question, small data or
    After looking, all groups fail alike, mostly by            a long task, and we compare tasks with and with-
selecting the wrong data slice or misreading docu-             out each demand within a benchmark (Figure 5;
ments and web evidence, rarely by arithmetic, and              Appendix E). Orchestration responds to the ques-
no CET removes these causes (Figure 14).                       tion: it loses accuracy when the question is under-
                                                               specified, as orchestrated agents stop stating the
4.2    CET Benefits Depend on Agent Behavior                   assumptions it needs. The layer responds to the
       and Task Demands                                        data: it helps most on small, lightly messy data, and
Every CET costs more, and what it returns de-                  less when three or four sources must be combined.
pends on the group. Orchestration and the se-                  Compaction responds to the length of the work: its
mantic layer help the weaker groups (Figure 4).                effect depends on task length (Section 4.5), and the
For premature answerers, orchestration gives the               longest tasks also shrink the other CETs’ gains.

                                                           4
```

<!-- page 5 -->

```
Investigators                         Premature answerers                             Early stoppers
                        4×    worse                              better     worse                           better     worse                       better
                                                                                                                                       orchestration
dollars per task (×)



                        3×    orchestration                                                                            compaction      +1.8, 2.3×
                              −5.0, 1.69× semantic layer                                                               −1.2, 1.77×
                                          −0.4, 1.86×
                        2×                                                  compaction
                                                                            +0.3, 1.37×           orchestration
                       1.5×                                                                       +22.8, 4.0×
                                                                                                                                         semantic layer
                                                 compaction                                   semantic layer                             +4.6, 1.14×
                                                 −2.0, 1.22×                                  +3.0, 1.35×
                        1×

                                 −10        0      +10          +20         −10      0         +10      +20            −10        0      +10     +20
                                                                   accuracy change (points); labels: points, dollar ratio

Figure 4: Accuracy-cost trade-offs depend on the behavior group. Each arrow goes from the baseline agent
(square) to the agent with one CET: accuracy change in points and dollars per task as a multiple of the baseline’s.
Orchestration gives the largest gain for premature answerers and the semantic layer for early stoppers; for investiga-
tors every CET lowers accuracy or leaves it unchanged, and every CET raises the cost.

                        better           worse           little change (under 1 point, 3 for process, 1.1× for cost)
      Inv.                = investigators                 + orchestration                    + semantic layer                     + compaction
      PA                  = premature answerers
      ES                  = early stoppers               Inv.         PA        ES          Inv.       PA            ES        Inv.      PA       ES
      ACCURACY · change in points · demand rows: tasks with vs without the demand, net of benchmark
                                          All tasks      −5.0       +22.8       +1.8        −0.4      +3.0           +4.6      −2.0     +0.3     −1.2
                         Under-specified question        −3.6        −9.1       −3.1        −0.6      −1.0           −0.3      +0.1     −0.6     +1.6
                                         Small data      −1.3        +2.1       +1.1        −0.2      +2.6           +5.6      +0.6     +0.1     −1.9
                         Long task (longest third)       −1.5        −7.3       −0.5        −0.5      −1.2           −6.3      −1.8     −1.1     +2.5
      PROCESS · mean of the benchmarks' step scores (KramaBench, DataClaw, FDABench) · change in points
                                       Process score   +11.2        +32.1       +7.7        −0.3      +2.2           +5.9      −0.7     +0.5      0.0
      COST · ratio with / without the CET (list price, cache-aware)
                                 Dollars per task      1.69×         4.0×       2.3×        1.86×     1.35×      1.14×         1.22×    1.37×    1.77×

Figure 5: Task demands modify CET effects, and process gains can accompany accuracy losses. Rows
show each CET’s effect on accuracy (overall and within-benchmark contrasts between tasks with and without
each demand), process score (the mean of three benchmarks’ step scores), and dollars per task. Blue indicates
improvement and red degradation; white marks effects below the display thresholds of one accuracy point, three
process-score points, and 1.1 times the cost. Figure 16 reports every demand, each benchmark’s process measure,
and which changes are significant.

Process scores can rise while accuracy falls. The                                           the expense of engagement: runs repeat and loop
benchmarks’ process scores, the share of expected                                           less in every group but persist less, so investiga-
steps a run takes, rise most with orchestration (Fig-                                       tors’ unchanged scores hide that they look less.
ure 5), but do not tell whether answers improve:                                            Compaction barely changes either score but adds
orchestration raises investigators’ process score by                                        repeated actions in all groups. A CET helps when
11 points while their accuracy falls by 5. Neither                                          it changes the behavior the agent lacks; otherwise
shows how an agent works, so we measure behav-                                              it changes the agent without improving it.
ior (Figures 6 and 17), in three blocks: engagement
(Acts, Coverage, Persists), reliability (Grounded,                                          4.3     Orchestration Helps Premature
No give-up, No repeats, Long loops, Recovers) and                                                   Answerers but Can Harm Investigators
commitment (Answers, Flags uncertainty).                                                    Orchestration delivers what it promises. The
                                                                                            agent uses more tools, reaches more sources and
Behavior shows what the scores hide. Orchestra-                                             persists longer, and for premature answerers this
tion raises engagement, most for premature answer-                                          pays off: GPT-5.5 gains 37-47 points on bench-
ers, who act, cover sources and persist in 36-50                                            marks where it often answers without a tool. The
points more runs, and its cost falls on commitment,                                         gain is largest where the baseline agent is weakest,
which neither score sees: investigators, whose pro-                                         as Kim et al. (2025) also find, but it follows the
cess score rises while their accuracy falls, flag un-                                       habit more than the weakness: GPT-5.5 and Gem-
certainty and end with an answer less often, as do                                          ini start from similar accuracy (21% and 25%), yet
the early stoppers. The layer raises reliability at                                         orchestration gives GPT-5.5 35 points and Gemini

                                                                                        5
```

<!-- page 6 -->

```
Orchestration                               Semantic layer                            Compaction
            PA start looking;                        PA and ES more reliable;                       every group
  Inv. and ES hedge and answer less                   Inv. and PA persist less                     repeats more

         Hedges          Acts                        Hedges           Acts                    Hedges            Acts


 Answers                        Persists   Answers                           Persists   Answers                        Persists



Recovers                        Grounded Recovers                            Grounded Recovers                         Grounded


      No repeats         No give-up            No repeats             No give-up           No repeats           No give-up

      Behavior groups:      Investigators (Inv.)          Premature answerers (PA)       Early stoppers (ES)
      Behavior blocks:      Engagement             Reliability       Commitment              no change (ring)

Figure 6: How each CET changes what agents do. For each group, a line outside the dashed ring means the
CET makes a behavior more common and a line inside it less common; behaviors are grouped into engagement,
reliability and commitment. Orchestration raises engagement, the semantic layer raises reliability at the cost of
engagement, and compaction lowers reliability; Figure 17 gives every measure.

less than one, because GPT-5.5 does not look and                     part does what it is built for (Appendix H): with the
Gemini does (Appendix E).                                            ontology, agents open the source it lists first in 27-
The gain is not a larger budget. A single GPT-5.5                    42% of runs, against 4-13%; with the data profile,
agent forced to act before answering, or to spend                    16-20 points fewer runs fail to read a file; and the
as many calls as orchestration, closes at most 37%                   contextualization’s join keys are used where joins
of the gap (Figure 19): it runs one action, then                     are needed.
repeats the answer it gave before looking. What
orchestration adds is structure: a planner that asks                 Fewer calls do not mean lower cost. A layer is
for evidence, and specialists that must return it.                   also expected to make an agent cheaper, and every
Orchestration also has a cost. For investigators, it                 group needs 22-30% fewer calls; but the layer is
lowers accuracy by 5 points at 1.7 times the dollars,                in every prompt, so dollars rise 1.1-1.9 times, and
mostly on tasks that chain a database with docu-                     only for the early stoppers is the gain nearly free.
ments and web search (6-12 points), and not for
lack of data: it usually reaches every needed source
                                                                     The layer also has a side effect: told what the
(Appendix G).
                                                                     data contains, the investigators look less. Opus
It changes how an answer is judged and stated.                       stops using tools in 73 runs where its baseline agent
The verifier approves 87% of the investigators’                      used them and starts in only 11, and on the investi-
wrong answers, or, for Astra, rejects usable evi-                    gators’ runs that stop looking, accuracy falls from
dence until the planner abstains on 15.5% of HDR                     68% to 31%. The layer is rarely wrong: of 100
tasks, and investigators hedge far less. Orchestra-                  investigator answers that went from right to wrong
tion makes a careful agent more confident and less                   with the layer, it misled the agent in 2, while in 25
thorough.                                                            the agent stopped checking. Nor does the writer
                                                                     matter much: a layer written by a 3B model gives
4.4     Semantic Layers Help Early Stoppers but
                                                                     nearly the same gain as one by GPT-5.5 (Figure 24).
        Can Discourage Investigation
                                                                     The layer is a guide, and the investigators treat it
For the weaker groups, the layer works. The                          as the answer. If a layer correctly says a sales ta-
semantic layer is built to help in three ways: the                   ble lists a price per product, for instance, the agent
ontology says what each source is, the data pro-                     reads that column and answers, where without the
file how to read it, and the contextualization how                   layer it would open the table and notice a second
sources relate. It names candidate sources, contains                 column of discounted prices. Although told to ver-
no answers and tells the agent to check every entry.                 ify every entry, they stop checking, the checking
It works as built (Figure 7): told that an answer                    that sets them apart (Appendix H). For an agent
exists and where it lives, the models that give up                   that looks too little the layer is a map; for one that
most halve their give-ups on DataClaw, and early                     already looks, it replaces looking (cf. Chong et al.,
stoppers ground more answers and loop less. Each                     2026).

                                                                 6
```

<!-- page 7 -->

```
without semantic layer                        with semantic layer               Inv. investigators     PA premature answerers          ES early stoppers
                                 What the layer fixes                                                               What it breaks


          Gives up                         Long loops              Model calls                   Stops looking            Accuracy                Cost

Inv. 3→3                  Inv.                 3→1          Inv.          100→78          Inv.              65% Inv.            68→31 Inv.           100→186

 PA         17→8                 PA            6→1           PA           100→70           PA         31%           PA    17→8            PA      100→135

 ES             39→20 ES                             21→13 ES             100→75           ES               67%     ES      32→11         ES    100→114

      0    20 40                          0 10 20                  70 100                        0     50     100      0 30 60               100    200
           % of runs                      % of runs with            % of without                  % of tool-use        % correct, runs         dollars, % of
          (DataClaw)                        100+ calls               the layer                      switches          that stop looking      without the layer

Figure 7: The semantic layer cuts give-ups, long loops and calls, but raises the bill and makes investigators
stop looking. It helps most the agents that give up, halving their give-ups and loops at little extra cost. Investigators
instead stop using tools on most runs whose tool use changes, and their accuracy there falls from 68% to 31%.
   without compaction                          with compaction                     Inv. investigators       PA premature answerers         ES early stoppers
                       What compaction fixes                                                                        What it breaks


   Largest prompt                         Prompt growth                 Gives up             Loses a value               Long loops               Cost
                                         30×
                        × first prompt




Inv.         40→30                                   14×        Inv.    3→4               Inv.    11→10           Inv.    1→4         Inv.       100→122
                                         10×
 PA        29→21                                                 PA       17→12            PA      24→20            PA    0→4          PA         100→137
                                         3×
 ES             58→27                                      3×    ES            39→35       ES             63→81 ES               2→22 ES             100→177
                                         1×
      20 40 60                                  1   6-12 41-80      0     20 40              0 40 80            0 10 20                    100      200
      thousand tokens                          step of the run           % of runs         % wrong after seeing % of runs with                dollars, % of
                                                                        (DataClaw)         the value (DataClaw)   100+ calls              without compaction

Figure 8: Compaction limits prompt growth but increases cost and repetition. “Loses a value” measures
incorrect final answers after the correct value appeared in a tool output on DataClaw.

4.5       Compaction Bounds Context but Can                                               and 42% of GPT-5.5’s DataClaw runs reach 100 or
          Increase Cost and Repetition                                                    more calls (none without it) at eight times the cost.
Compaction delivers the benefit it is known for.
                                                                                          4.6      Combining CETs Offers Limited Added
Each prompt stays near three times the size of
                                                                                                   Gains but Can Mitigate Harms
the first prompt (Figure 8), whereas without com-
paction the full transcript grows to fourteen times.                                      Combined effects are smaller than the sum of
GLM-4.7-Flash, with its short context window, no                                          their parts. One might expect CETs to help each
longer has to truncate its history when it orches-                                        other, each fixing what others miss. For accuracy
trates. The working memory keeps what matters:                                            they mostly do not (Table 2): they fix the same
after every DataClaw rewrite, most models kept                                            behaviors, so each helps less when another is on,
92-100% of computed values.                                                               and their harms do not add up either (Appendix J).
Its accuracy effect depends on task length.                                               Each pair shows a different side of this.
Where the history grows longest, compaction does                                          The layer adds little to orchestration. The
most for the agents that lose track of it: on tasks                                       layer and orchestration both help agents find data.
that take other models longest, the early stoppers                                        One might expect the layer to make orchestration
give up less and do 2.5 points better than on their                                       cheaper, since its specialists search less, and they
other tasks, and GPT-5.4 gives up less. On short                                          make fewer calls; but every prompt carries the layer,
tasks, with little to compress, early stoppers lose 8                                     so the cost rises while accuracy barely does.
points, as each rewrite risks losing what was found.                                      Orchestration and compaction combine worst.
It also has costs: a smaller prompt is not a                                              Under orchestration, compaction makes more runs
smaller bill. Every step adds a call that rewrites the                                    loop (10 more points of runs reach 100 or more
memory, so total input barely changes (4-17% more                                         calls, against 6 without it) and cuts orchestration’s
tokens) while output, the costliest token, grows 2.3                                      gain in grounded answers from +12 to +4 points.
to 3.5 times, and dollars rise 1.2 to 1.8 times.                                          The layer and compaction work well together.
And some agents loop. A model that distrusts                                              Compaction rewrites the agent’s memory after ev-
its result keeps checking it: 81% of premature an-                                        ery step, which makes runs loop and lose ground-
swerers’ repeats re-check a value still in memory,                                        ing; the layer is not part of that memory, and with

                                                                                      7
```

<!-- page 8 -->

```
baseline +C   +S +S+C +M +M+C +M+S +M+S+C            A semantic layer describes the data, and such de-
Opus 5.5            68.8   65.2 65.6 65.3 61.9 64.0   61.8   63.1       scriptions raise the accuracy of question answer-
GPT-6 Astra         69.6   65.1 69.6 65.7 61.0 56.4   61.0   56.4
Sonnet 5.5          61.3   57.7 61.2 61.8 60.0 58.4   57.0   56.0       ing over databases (Sequeda et al., 2024; Rumi-
GPT-5.5
GPT-5.4
                    21.4
                    21.0
                           20.8 23.7 23.9 58.1 55.6
                           27.0 29.2 31.3 37.2 36.4
                                                      57.8
                                                      40.1
                                                             56.4
                                                             39.3
                                                                        antsau and Fokeev, 2026; Somayajula et al., 2026);
Gemini 2.5 Flash    24.6   22.3 27.0 26.0 24.7 20.9   29.2   27.7
                                                                        schema selection helps weaker text-to-SQL models
GLM-4.7-Flash       14.9   14.8 21.8 19.9 19.0 18.9   22.1   23.0       in particular (Maamari et al., 2024). Orchestration
Table 2: Accuracy of every combination of CETs (%,                      splits the work among agents with their own con-
mean of the five benchmarks; M: orchestration, S: se-                   texts (Wu et al., 2023; Hadfield et al., 2025) and
mantic layer, C: compaction). The best combination                      helps most when the single agent is weak (Kim
depends on the group: no CET for investigators, orches-                 et al., 2025). Compaction bounds the history and,
tration, mostly with the layer, for the others.                         with optimized or trained compression, keeps accu-
                                                                        racy at lower peak token use (Packer et al., 2023;
it compaction’s rise in long runs falls from 9 to 6
                                                                        Zhou et al., 2026; Kang et al., 2025). The same
points, its multiplier on calls from 4.1 to 3.0, and
                                                                        studies report limits, mostly for strong models:
under orchestration its drop in grounded answers
                                                                        schema selection and a static semantic layer can
from 6 points to under 1, most for models that loop
                                                                        lower the accuracy of capable models (Maamari
most. The layer thus combines best: it adds little
                                                                        et al., 2024; Chong et al., 2026), a single agent
where another CET already fixes the same habit,
                                                                        given the same budget can match a multi-agent sys-
but makes compaction cheaper and safer.
                                                                        tem (Tran and Kiela, 2026), and plain summaries
In practice, a second CET should repair what                            are no better than dropping old observations (Lin-
the first leaves. Start with the CET matching the                       denbauer et al., 2025). The closest studies relate
agent’s habit, and add another only for a habit it                      orchestration’s benefit to the single agent’s strength
leaves or a behavior it causes: leave an agent that                     (Kim et al., 2025) and compare ways of delivering
looks alone; give one that does not orchestration,                      a semantic layer (Chong et al., 2026); both judge
plus a layer if it also gives up; use compaction for                    by accuracy. We study the CETs together across
long runs, with the layer. Measure each combina-                        seven LLMs and describe each by the behavior it
tion: its accuracy and cost cannot be read from its                     changes and the failures it repairs, relative to the
parts.                                                                  agent’s habits.
5    Related Work
                                                                        6   Practical Guidance and Conclusion
Data agent benchmarks. LLM evaluation on
data has moved from one query over one database
(Lei et al., 2025; Chen et al., 2024) to agents                         Context-engineering techniques are usually judged
that find, read and combine evidence across data                        by their average effect; our results show that what
lakes of irregular files (Lai et al., 2026), enter-                     they do depends on the agent’s habits. The same
prise tables and policy texts (Zhang et al., 2026),                     CET can rescue one agent and hurt another, and it
databases joined with documents and the web                             can hurt while the measures it was built to improve,
(Wang et al., 2026; Wu et al., 2026), and hetero-                       tool use, calls, prompt size and the benchmarks’
geneous workspaces (Ma et al., 2026; Li et al.,                         process scores, look better. The agents most at risk
2026). Even strong agents are far from reliable                         are the strongest: given a semantic layer, investiga-
(Jing et al., 2025): the best published KramaBench                      tors treat it as the answer and stop checking, and
agent scores 56%, humans 77% (Lai et al., 2026).                        under orchestration they hedge less and approve
They also trace part of the difficulty to how agents                    wrong answers. What helps weaker agents is not
behave, not what they can reach: giving an agent                        more compute but the CET that matches their habit:
only the gold files raises KramaBench accuracy                          orchestration, which demands evidence, for agents
by 0-7% (Lai et al., 2026), DataClaw finds mod-                         that answer without looking, and a semantic layer
els stopping early on tasks they fail (Zhang et al.,                    for agents that give up. Compaction keeps prompts
2026), and reasoning models can cost more without                       small but not the bill, and is safest with a layer,
answering better (Wang et al., 2026).                                   which keeps compacted runs from looping. None
                                                                        of the three fixes the most common remaining fail-
Context-engineering techniques. A line of work                          ure, choosing the wrong data after looking, which
adds techniques that manage what the model sees.                        is where work on data agents should turn next.

                                                                    8
```

<!-- page 9 -->

```
Limitations                                                 patterns observed under the evaluated tasks and
                                                            configurations, rather than fixed properties of mod-
Our study covers seven LLMs from four providers,
                                                            els. We encourage practitioners to validate context-
from frontier models to a small open-weight model
                                                            engineering choices against answer correctness and
served locally, under all eight combinations of three
                                                            evidence provenance, rather than relying on aggre-
CETs on five benchmarks. Models change quickly,
                                                            gate benchmark gains or efficiency measures alone.
and newer ones may show behaviors beyond the
three groups we observe; the behavioral measures            AI Use Statement
we use make it straightforward to place a new
model among them, and extending the study to                We used generative AI tools for assistance with
more models and model families is a natural next            coding and with editing the writing; all AI-assisted
step. We study three widely used CETs, each in              code was checked and tested by the authors, and
one representative design. Context engineering              all AI-assisted text was reviewed and revised by
also includes other techniques, and other designs           the authors. We did not use generative AI tools for
of the ones we study. Our aim is not to cover               research ideation, literature search or the analysis
them all but to show that CETs interact with the            and interpretation of results. LLMs are also the
agent’s behavior and with each other in ways their          objects of this study and serve as annotators and
average effects do not reveal; applying the same            judges, as described in Sections 2-3 and the appen-
behavioral lens to other techniques and designs is          dices. The authors take full responsibility for the
promising future work. Our tasks ask agents to              content of this paper.
answer questions over heterogeneous and messy
data from files, databases, documents and the web.          References
Other domains, such as mathematical reasoning or
                                                            Anthropic. 2026a. Claude Opus 5.5. Claude Plat-
software engineering, place different demands on
                                                              form documentation, https://platform.claude.
agents, and whether the same behavior groups and              com/docs/en/models/opus-5-5/overview. Re-
interactions appear there is an interesting question          leased September 22, 2026; accessed October 2026.
for future work. Finally, we evaluate CETs as fixed
                                                            Anthropic. 2026b. Claude Sonnet 5.5. Claude Platform
configurations; systems that choose or adapt CETs             documentation, https://platform.claude.com/
to an agent’s observed behavior, which our results            docs/en/models/sonnet-5-5/overview.             Re-
suggest could pay off, are a direction for future             leased September 28, 2026; accessed October 2026.
work.                                                       Peter Baile Chen, Devin Yang, Weiyue Li, Fabian
                                                              Wenz, Yi Zhang, Nesime Tatbul, Michael Cafarella,
Ethical Considerations                                        Çağatay Demiralp, and Michael Stonebraker. 2024.
                                                              Beaver: an enterprise benchmark for text-to-sql.
Our study evaluates context-engineering tech-                 arXiv preprint arXiv:2409.02038.
niques for data agents, not their readiness for au-
                                                            Meiduo Chong, Shaolei Zhang, Ju Fan, and Xiaoy-
tonomous deployment. We find that the same                   ong Du. 2026. Evoontology: A self-evolving
technique can improve one model while degrad-                ontology layer for data agents. arXiv preprint
ing another, and that reduced cost or increased              arXiv:2609.15779.
tool use does not necessarily imply more accurate
                                                            Gheorghe Comanici, Eric Bieber, Mike Schaekermann,
answers. Semantic layers can encourage unsup-                 Ice Pasupat, Noveen Sachdeva, Inderjit Dhillon, Mar-
ported conclusions, compaction can omit relevant              cel Blistein, Ori Ram, Dan Zhang, Evan Rosen, et al.
evidence, and orchestration can propagate errors or           2025. Gemini 2.5: Pushing the frontier with ad-
introduce unnecessary computation. These failures             vanced reasoning, multimodality, long context, and
                                                              next generation agentic capabilities. arXiv preprint
could have serious consequences when analytical               arXiv:2507.06261.
outputs inform medical, legal, financial, or other
high-stakes decisions. Such applications require            Yufeng Du, Minyang Tian, Srikanth Ronanki, Subendhu
                                                              Rongali, Sravan Bodapati, Aram Galstyan, Azton
task-specific validation, traceable evidence, and             Wells, Roy Schwartz, Eliu A Huerta, and Hao
appropriate human oversight. Agents accessing                 Peng. 2025. Context length alone hurts llm per-
files, databases, or web sources should also oper-            formance despite perfect retrieval. arXiv preprint
ate with least-privilege permissions and safeguards           arXiv:2510.05381.
against unintended disclosure or modification of            Jeremy Hadfield, Barry Zhang, Kenneth Lien, Flo-
data. Finally, our behavioral groupings describe               rian Scholz, Jeremy Fox, and Daniel Ford.


                                                        9
```
