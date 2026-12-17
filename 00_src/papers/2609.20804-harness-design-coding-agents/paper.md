<!-- page 1 -->

An Empirical Study of Harness Design
                                             for Coding Agents
                                                                Run-Ze Fan1∗† , Zihao Zhang3∗† , Simin Ma2 , Yebowen Hu2 , Shouju Wang4† ,
                                                                      Kaiqiang Song2 , Fei Liu3 , Hamed Zamani1 , Xiaoyang Wang2

                                                          1
                                                                  UMass Amherst, 2              ,3       Emory University, 4     UNC Charlotte

                                             Coding harnesses shape how autonomous coding agents translate model capabilities into long-horizon
                                             software-engineering performance, yet existing work typically evaluates harnesses as monolithic systems,
                                             leaving the effectiveness of individual components unclear. To enable component-level comparisons,
                                             we study this question with a lightweight coding harness whose execution loop is fixed while three
arXiv:2609.20804v1 [cs.AI] 17 Sep 2026




                                             components are varied: planning, action space, and context management. Across four models evaluated
                                             on SWE-Bench Verified and Terminal-Bench 2.1, we evaluate 176 matched settings spanning five
                                             context-management strategies, four context-window budgets, and targeted ablations of planning
                                             and action space. We find that: (1) Context management becomes increasingly valuable as the
                                             context-window budget tightens, with most of its benefit coming from preventing context-overflow
                                             failures. (2) Staging rule-based elision before LLM-based summarization provides the strongest overall
                                             efficiency among the context-management strategies, whereas making elided content recoverable adds
                                             machinery that models rarely use and yields no accuracy gain. (3) Planning shifts from an accuracy
                                             scaffold for weaker models to a cost saver for stronger models, with little change in accuracy. (4)
                                             Predefined tools improve performance for models with weaker bash proficiency, whereas bash-capable
                                             models can operate effectively with a bash-only interface and achieve substantially lower cost, especially
                                             on command-line-centric tasks. Trajectory-level analysis explains these effects: context management
                                             extends execution trajectories without substantially altering agent behavior, planning changes where
                                             trajectories stop, and the action space changes the granularity at which code is written. These findings
                                             inform model- and budget-aware harness design and provide a modular framework for evaluating
                                             future harness components.

                                             Emails: runzefan@cs.umass.edu, zihao.zhang@emory.edu, Xiaoyang.W@zoom.us




                                         Figure 1 Dissecting the coding harness. We systematically ablate context management, planning, and the action space,
                                         revealing four conditional effects across context budgets, model capabilities, and task types.
                                         ∗ Equal contribution     † Work completed during internships at Zoom Video Communications




                                                                                                     1

<!-- page 2 -->

1   Introduction
Large language models (LLMs) are increasingly used to resolve real software-engineering tasks autonomously,
including closing GitHub issues (Jimenez et al., 2024) and completing end-to-end terminal tasks (Merrill et al.,
2026). This performance is achieved by having LLMs operate inside a coding harness, a software layer whose
components intervene on different aspects of agent behavior: a planning scaffold maintains task structure, an
action interface determines how model intentions become executable operations, and a context-management
policy decides what interaction history remains available under a finite window (Yang et al., 2024; Wang
et al., 2025; Rombaut, 2026). These choices are not incidental implementation details: changing the harness
while holding the model fixed can substantially change model performance (Yang et al., 2024; Wang et al.,
2024; Lewis, 2026).
Despite the empirical success of coding harnesses, many existing studies evaluate them as complete sys-
tems (Wang et al., 2025; Wong et al., 2025; Xia et al., 2024; Arora et al., 2024). For example, a cross-harness
evaluation by Cao et al. (2026) reports that Claude-Opus-4.5 performs best with OpenHands among the
evaluated harnesses, whereas Claude-Sonnet-4.5 performs best with SWE-Agent, suggesting that harness
preferences can vary across models. However, comparisons between complete harnesses conflate multiple
mechanisms, so a performance difference between two agents does not reveal whether the gain comes from
planning, tool design, context management, or their interaction with the underlying model. This raises a re-
search question: Are harness components generally useful across settings, or does each component’s effectiveness
depend on model capability, task type, and resource budget? Prior work has examined component interactions
and architectural choices across models (Liu, 2026; Bogavelli et al., 2025; Mehtiyev and Assunção, 2026;
Rombaut, 2026), but has not jointly characterized implementation-level planning, workspace action interfaces,
and context-management policies on long-horizon coding tasks across both an explicit context-window sweep
and a within-family model-scale axis. As a result, existing evidence does not explain which components
account for differences across harnesses or when those components transfer.
To address this challenge, we build a coding harness whose surrounding execution loop remains fixed while
varying three central components: planning, action space, and context management. We focus on these
components because prior systems identify them as complementary requirements of long-horizon coding agents,
with planning maintaining task progress (Bairi et al., 2024), the action space translating model intentions into
executable workspace operations (Yang et al., 2024; Wang et al., 2024), and context management preserving
useful information as trajectories grow (Packer et al., 2023; Wu et al., 2025). Other operational mechanisms,
such as permission handling, post-edit diagnostics, and stuck detection, are held fixed to provide a common
execution substrate. The planning component maintains an explicit task plan that the model can update
throughout a trajectory. The action space exposes either a predefined workspace tool set or a bash-only
interface. For context management, we define five strategies. T0 applies no additional cross-turn compaction
and terminates when the context window is exceeded. T1 elides stale tool observations. T2 adds external
storage and recall_event, making the elided observations recoverable. T3 uses LLM summarization without
elision. T4 combines elision, recoverable external storage, and summarization in a staged policy that applies
elision before invoking summarization. This modular design allows us to hold the model, task, execution loop,
and unablated components fixed while estimating the conditional effect of each implemented intervention.
Using this harness, we evaluate three sizes of Nemotron-3 (Blakeman et al., 2025), including 30B, 120B, and
550B, as a within-family capability axis, with Mistral-Medium-3.5-128B (Mistral AI, 2026) as a cross-family
comparison. We use these models as probes of capability and interaction style, not as permanent optimization
targets. Our findings therefore provide transferable diagnostics for future models facing the same context,
action space, and planning tradeoffs. We evaluate every model on two complementary long-horizon coding
benchmarks: SWE-Bench Verified (Jimenez et al., 2024), which tests repository-level issue resolution, and
Terminal-Bench 2.1 (Merrill et al., 2026), which tests end-to-end terminal task completion. For context
management, we compare five strategies under four context-window budgets of 32k, 64k, 96k, and 128k
tokens. We separately ablate planning and the action space at a 128k context-window budget with T4
context management strategy, yielding 176 experimental settings. Beyond success rate and cost, we conduct
trajectory-level analysis to characterize how each intervention changes task progression, termination behavior,
context use, and tool invocation. Our main findings are summarized below:



                                                       2

<!-- page 3 -->

• Context management matters most when the context-window budget is tight. It prevents context overflow
        from prematurely terminating execution, allowing agents to progress to code modification and verification.
        Its accuracy benefit diminishes as the context window expands.
      • Staging elision before LLM summarization (T4) provides the strongest efficiency among the context-
        management strategies. T4 maintains mean success similar to the other managed strategies while
        controlling peak context and reducing reliance on summarization calls. In contrast, the recall mechanism
        that makes elision reversible is rarely invoked and does not improve accuracy over elision alone.
      • Planning changes from an accuracy scaffold to an efficiency aid as model capability increases. For weaker
        models, planning keeps the trajectory alive long enough to attempt an edit, raising success at additional
        cost; for the stronger models, it mainly removes redundant post-edit verification, lowering cost with
        only small changes in accuracy.
      • Predefined tools improve performance for bash-weak models, while bash-only interfaces reduce cost for
        bash-capable models. Predefined tools reduce reliance on shell commands, whereas bash-capable models
        can combine multiple operations per call. The resulting accuracy–cost trade-off varies by task type.


2      Harness Design
To examine how the contribution of each harness component varies across models and computational budgets,
we build a lightweight harness from scratch. Many existing harnesses couple implementation choices that
are difficult to vary independently. Our modular design allows components to be independently configured
and composed, enabling controlled component-level analysis. The harness follows a ReAct loop (Yao et al.,
2022), with each turn comprising a reasoning step, an action, and an observation (Figure 2). We vary three
components: planning (§2.1), the action space (§2.2), and context management (§2.3), described below. Other
supporting components like, workspace access controls, post-edit diagnostics, and stuck detection remain fixed
across ablations to isolate each intervention’s effect.

2.1     Planning
Planning provides an explicit, persistent representation of task progress maintained by the model. When
enabled, a system instruction defines the protocol (Figure 15), and a first-turn reminder requests an initial
plan before action (Figure 16). The model maintains this plan through the update_plan tool (Figure 30).
Subsequent turns append the plan to the model input without storing it in conversation history (Figure 17);
Appendix A.2 describes how these blocks are assembled at runtime. In the planning-disabled setting, we
remove planning instructions, reminders, plan injections, and the tool, while holding the execution loop, action
interface, and context management fixed. Therefore, our results estimate the effect of this persistent planning
scaffold rather than the effect of planning as a general reasoning strategy.

2.2     Action space
The action space defines how the agents interact with the environment. The predefined-tool provides
read_file, write_file, edit_file, list_files, glob_files, grep_text, web_fetch, and bash, as summarized in
Table 1 (system prompt shown in Figure 13). Each tool has a typed argument schema and a description
specifying its protocol, errors, and side effects; Appendix B summarizes arguments and read-only status. We
exclude web search because SWE-Bench tasks originate from public GitHub issues, and search could expose
the corresponding pull request and ground-truth patch (Cao et al., 2026). The bash-only setting removes
predefined file, search, and web tools, leaving bash for general environment interaction (Figure 14). Auxiliary
tools controlled by other harness components remain unchanged: with planning enabled in T4/128k, both
conditions retain update_plan and recall_event. Appendices A.1 and B provide the remaining prompts and
tool descriptions. The intervention also changes how workspace modifications are tracked and validated. The
predefined file tools enforce read-before-write checks, update the harness file state, and trigger automatic
diagnostics after supported edits. The comparison should therefore be interpreted as the effect of the complete
action interface, including tool availability, interface instructions, state tracking, and validation support, rather
than as the isolated effect of tool count or action granularity.


                                                         3

<!-- page 4 -->

Input Assembly
                                                                                                Tool Execution
   System prompt
   Task description                                                                Tool
                                                                                   calls
                                                                                                                                                                       Context History H
                                                                                                                                           Observation insert
   Action schemas                                                                             File                                                                        Append new turn
   read_file, write_file, edit_file                                                          system    Terminal    Web      Memory          Result / error
   bash, web_fetch, …                                         Coding Model                                                                                                  Reasoning, action,
                                                                                                                                                                               observation
   Current plan                                                                                Environment: Docker or E2B
   Injected per turn, stored separately                                No action                                                                                                          Apply
   Managed context history                                                                                                                                                               Context
                                                               Final Answer                                                                                                             Management
                Inject history
                                                                          Context Management (T4)
                                                                                   Soft threshold B₁ < hard threshold B₂              No
                                                                                                                                                              Context History H
                                      Summarize History          Yes                              Replace Old Outputs Yes
      Managed                                                            tokens(H)                                                     tokens(H)                  System              Recent
                                      running summarization                                           Short placeholders (M1)                                            Middle parts
      History H                                                            ≥ B₂?                                                         ≥ B₁?                    + task               turns
                                       on middle parts (M3)                                             Save originals (M2)
                                                                                                                                                                  Eligible for replacement / summarization
                                                                         No                                       offload                                    System, task and recent turns remain unchanged


                                                                                                            External Store recall_event(id) recovers originals on demand (M2)


Figure 2 Overview of the coding harness. Top: the ReAct loop, in which each turn assembles the model input, executes
the emitted tool calls in the task container, and appends the observation to the history H. Planning enters through the
injected plan, the action space through the exposed schemas, and context management through the history the model
sees. Bottom: the T4 strategy. M1–M3 are the three context-management mechanisms. Above the soft threshold
B1 , bulky middle-region tool outputs are replaced by stubs (M1) and offloaded to an external store recoverable via
recall_event (M2); above the hard threshold B2 , the oldest middle events are summarized (M3). The preamble and
recent turns stay verbatim.
Table 1 Tools exposed by the harness. Read-only tools do not modify the workspace or harness state and may execute
concurrently within a model turn. The bash-only action-space condition removes the predefined workspace tools while
retaining bash and the auxiliary tools required by the enabled planning and context-management components. The
table lists the principal arguments. Appendix B reproduces the whole natural-language descriptions.
 Tool                         Read-only                       Principal arguments                           Description
                                                                                                File I/O
 read_file                            ✓                  path, offset, limit                                Read a file, returned with line numbers
 write_file                           ✗               path, content, overwrite                              Create a file or overwrite an existing one
 edit_file                            ✗        path, old_text, new_text, replace_all                        Replace an exact string in a file

                                                                                                  Search
 list_files                           ✓                         path, recursive                             List the contents of a directory
 glob_files                           ✓                          pattern, path                              Find files matching a glob pattern
 grep_text                            ✓                       query, path, include                          Search file contents by regular expression

                                                                                                Execution
 bash                                 ✗           command, timeout_seconds, cwd                             Execute a shell command

                                                                                                      Web
 web_fetch                            ✓                           url, format                               Fetch a web page as text or markdown

                                                                                                Planning
 update_plan                          ✗                                plan                                 Create or update the stored task plan

                                                                                           Context management
 recall_event                         ✓                                 id                                  Return the verbatim content of a stored event (T2 and T4 only)



2.3       Context management
Context management determines how the growing interaction history is represented within a bounded context
window. Existing methods are lossy or lossless. Lossy methods such as elision and summarization reduce
context but may remove information that becomes useful later (Xiao et al., 2024; Jiang et al., 2023; Wu
et al., 2021), whereas lossless methods preserve recoverability through external storage and retrieval but
require additional machinery and rely on the model to retrieve the right information (Packer et al., 2023;


                                                                                                      4

<!-- page 5 -->

Algorithm 1 Per-turn context management (Tier 4)
Require: history H; soft and hard thresholds B1 < B2
 1: append the new think, action, and observation to H
 2: if the model invoked recall_event(id) this turn then
 3:     read observation id from the external store back into H                                       ▷ M2
 4: end if
 5: keep the preamble and a budget-sized recent window (at least the last two turns) verbatim; let M be the
      middle region
 6: if tokens(H) ≥ B1 then
 7:     for each bulky tool observation in M do
 8:         store the original in the external store                                                          ▷ M2
 9:         replace its body with a stub                                                                      ▷ M1
10:     end for
11:     if tokens(H) ≥ B2 then
12:        summarize the oldest events in M into a running summary                                            ▷ M3
13:     end if
14: end if
15: return H



Park et al., 2023; Ehrlich and Blackman, 2026; Xu et al., 2026). Our harness draws on both families through
three composable mechanisms. Elision (M1) replaces the body of a stale tool observation with a short stub.
Recall (M2) stores elided observations in the file system and exposes a recall_event tool to read them back on
demand, making elision reversible. Summarization (M3) folds older messages into a running natural-language
summary. The summary is produced by a separate, tool-free call to the same model under evaluation, using
the prompt in Appendix A.3. Elision reclaims tokens cheaply but discards detail, recall recovers that detail
when needed, and summarization compresses history too old to keep verbatim. We combine them under two
token thresholds: soft B1 and hard B2 . The preamble (system prompt and initial task description) and a
token-budgeted recent window of at least two turns remain verbatim; only the middle region is compacted.
Once history exceeds B1 , the harness elides bulky tool observations in the middle region, storing originals
externally and leaving stubs in their place (M1 and M2). If history still exceeds B2 , the harness summarizes the
oldest middle events into the running summary (M3). Algorithm 1 gives the full procedure, and recall_event
remains available on every turn. Appendix A.3 reproduces the summarization prompt and the stub and
summary fragments inserted into model input.
To isolate each mechanism’s contribution, we define five policy vari-
ants, summarized in Table 2. Tier 4 is the full three-mechanism             Table 2 The five context-management
configuration described in Algorithm 1. Tier 0 disables context man-        tiers, each enabling a subset of elision
                                                                            (M1), recall (M2), and summarization
agement; trajectories that outgrow the window terminate with an
                                                                            (M3).
error. Tier 1 uses elision alone (M1), replacing stale tool-observation
bodies with short stubs and discarding the original content. Tier                           M1     M2    M3
2 adds recall (M2): elided observations are stored externally and                  Tier 0    ✗      ✗     ✗
recoverable via recall_event, making elision reversible. Tier 3 uses               Tier 1    ✓      ✗     ✗
summarization alone (M3), folding the middle region into a running                 Tier 2    ✓      ✓     ✗
summary without elision. Because Tiers 1–3 each have only one                      Tier 3    ✗      ✗     ✓
action, they operate at the hard threshold B2 , whereas Tier 4 elides              Tier 4    ✓      ✓     ✓
at B1 and summarizes at B2 .
2.4     Other components
Beyond the three components mentioned above, the harness includes several supporting components that we
hold fixed across all ablations. We highlight the three that are most important below.
Safety   Every action that reads or modifies the workspace passes through three gates. A workspace guard
resolves each path and rejects any that escapes the project root, including through symlinks. A read-before-
write check refuses to edit or overwrite a file that has not been read in the current session, and detects external
modification through a content hash. A permission layer then classifies each action as allow, ask, or deny.


                                                        5

<!-- page 6 -->

Tool errors are returned to the model as observations rather than raised, so a failed action never crashes the
loop and the model can recover from it.
Post-edit diagnostics   After the agent edits or writes a Python file, the harness runs a fast, read-only check
on it with ruff, pyflakes, or a syntax-only fallback, and appends the findings to the tool result. This surfaces
syntax errors, undefined names, and unused imports immediately, so the model can fix them before spending
a turn on the tests.

Stuck detection   A turn-based agent can spin, reissuing the same failing action until it exhausts its step
budget. The harness monitors the tool log for streaks of identical calls, that is, consecutive calls with the
same tool name and arguments. When such a streak reaches a threshold, it injects a one-time reminder to
change approach, and when a streak of identical failing calls keeps growing, it ends the run early rather than
grinding to the budget limit. The reminder texts and the thresholds are given in Appendix A.4.


3     Experiment

3.1    Setup
Models. In our experiments, we use three sizes of the Nemotron-3 family (Blakeman et al., 2025) (30B,
120B, and 550B). We additionally include Mistral-Medium-3.5-128B (Mistral AI, 2026) from a different model
family, to test whether our findings generalize beyond a single family. We price tokens at OpenRouter1 , per
1M input / output tokens: $0.05 / $0.20 (Nemotron-3-30B), $0.08 / $0.45 (Nemotron-3-120B), $0.50 / $2.20
(Nemotron-3-550B), and $1.50 / $7.50 (Mistral-Medium-3.5).

Benchmarks. We evaluate on two long-horizon coding benchmarks: SWE-Bench Verified (Jimenez et al.,
2024), comprising 500 human-verified real GitHub issues, and Terminal-Bench 2.1 (Merrill et al., 2026),
comprising 89 end-to-end tasks in a command-line environment. On both, we report two metrics: the task
success rate, the fraction of tasks the agent resolves, and the mean cost per task, priced as described above.

Implementation Details

• Models and serving Three Nemotron-3 models and Mistral-Medium-3.5-128B are served locally with SGLang
  in BF16 precision. Temperature is set to 0, and top-p is 0.95. We cap the output at 16,384 tokens per turn.
• Harness configuration The harness is built on LangGraph,2 with benchmarks driven through Harbor,3 which
  owns each task’s container and verifier while the host agent acts on the container. Each task runs for
  at most 300 steps. For context management, soft and hard context thresholds are 0.6 and 0.85 of the
  usable window, with the verbatim recent window budgeted at 0.3 and floored at two turns. Tool results are
  truncated to 24k characters, and up to eight read-only tools may run in parallel per step. Stuck detection
  issues a reminder after five consecutive identical tool calls or five consecutive identical failing calls, and
  terminates after eight consecutive identical failing calls.

Ablation Settings.   We evaluate T0–T4 under 32k, 64k, 96k, and 128k context-window budgets, yielding 20
settings per model–benchmark pair. All use the predefined tool set with planning enabled. The T4/128k
setting serves as the baseline for the remaining component ablations. One matched setting disables planning,
and another replaces the predefined tool set with the bash-only interface, with all other components fixed.
Planning and the action space are evaluated only under T4/128k. The 20 context-management settings
and the two additional component ablations produce 22 settings per model–benchmark pair, for a total of
176 experimental settings across four models and two benchmarks. For each benchmark, we define three
comparison families: management strategy vs. T0, planning on vs. off, and full tool set vs. bash-only. Within
each family, we compare success rates using two-sided exact McNemar tests on task-paired outcomes and
apply the Benjamini–Hochberg procedure to control the false discovery rate at 0.05.
    1 https://openrouter.ai/, accessed August 2026.
    2 https://www.langchain.com/langgraph
    3 https://www.harborframework.com/




                                                       6

<!-- page 7 -->

Table 3 Main results on SWE-Bench Verified, reporting success rate (SR, %) and mean cost per task ($). Each row pairs
a context-window budget with a context-management tier: T0 applies no context management, T1 elision alone, T2
elision and recall, T3 summarization alone, and T4 all three mechanisms. The final two rows ablate a single component
at the 128k/T4 setting: −plan disables planning, and bash replaces the structured tool set with a bare shell. Bold
marks each model’s highest SR. * denotes a significant difference from the matched baseline under a two-sided exact
McNemar test with Benjamini–Hochberg-adjusted q < 0.05.

                           Nemotron-3 30B         Nemotron-3 120B         Nemotron-3 550B       Mistral-3.5-128B
         Setting           SR (%)     Cost ($)    SR (%)       Cost ($)   SR (%)    Cost ($)    SR (%)     Cost ($)
               T0           9.40        0.04      11.40          0.05      6.40       0.26       12.60       0.87
               T1          20.60*       0.09      43.00*         0.35     51.40*      2.57       64.40*      2.16
 32K           T2          20.80*       0.09      42.20*         0.36     53.60*      2.70       66.20*      2.12
               T3          23.80*       0.11      39.60*         0.18     58.40*      1.25       63.20*      2.52
               T4          21.20*       0.11      42.20*         0.17     55.60*      1.45       63.80*      2.04
               T0           20.80       0.07      34.00          0.10     29.40       0.97       52.80       2.47
               T1           23.40       0.09      45.40*         0.39     63.80*      2.22      69.00*       2.65
 64K           T2           24.40       0.09      43.20*         0.32     64.60*      2.17       67.80*      2.61
               T3          26.40*       0.10      43.60*         0.23     65.80*      1.78       68.40*      2.66
               T4          25.80*       0.08      41.80*         0.21     63.40*      1.78       66.00*      2.48
               T0           24.00       0.09      39.60          0.20     51.00       1.60       66.20       3.01
               T1           23.20       0.09      43.20          0.33     65.00*      2.25       68.80       3.13
 96K           T2           23.60       0.09      45.40*         0.37     67.20*      2.33       66.20       3.15
               T3           23.60       0.09      46.20*         0.36     66.80*      2.32       67.60       3.12
               T4           24.80       0.09      43.40          0.30     66.80*      1.97       68.60       2.85
               T0           24.80       0.09      40.20          0.25     59.80       2.08       67.40       3.27
               T1           25.00       0.10      44.40          0.39     65.20*      2.47       68.60       3.25
               T2           26.00       0.10      45.20*         0.35     67.40*      2.64       67.00       3.10
 128K          T3           23.60       0.11      44.00          0.35     65.80*      2.54       66.60       3.26
               T4           25.20       0.09      44.00          0.34     65.80*      2.33       68.60       3.14
         T4 w/o plan       13.60*       0.02       46.60         0.25     67.80       3.31       69.00       4.65
         T4 bash only      10.20*       0.03       42.40         0.35     69.40*      1.11       45.40*      1.72

3.2    Main Results
The value of context management grows as the context-window budget shrinks. For each model and context-
window budget, we define the value of context management as the success-rate gap between the managed tiers
(T1–T4) and no management (T0). Averaged across the models, the managed–T0 gap shrinks steadily across
32k, 64k, 96k, and 128k windows: from 35.7 to 15.9, 5.5, and 2.7 percentage points on SWE-Bench, and from
9.5 to 7.5, 4.8, and 2.8 on Terminal-Bench (Tables 3 and 4). Figure 3 shows that the narrowing managed–T0
gap tracks the decline in T0 window-overflow failures as the window increases. Across these budgets, the
model-averaged T0 overflow rate falls from 78.7% to 8.7% on SWE-Bench and from 61.0% to 12.1% on
Terminal-Bench, while all managed tiers have zero overflow failures throughout. Thus, context management
is valuable largely because it prevents premature truncation when the window binds; as more unmanaged
trajectories fit within the window, its marginal accuracy benefit shrinks and becomes more model-dependent.

 Takeaway: Context management reduces the sensitivity of task success to context-window capacity, enabling
 effective execution under tighter context budgets.


T4 offers the best accuracy–cost trade-off among context-management strategies.     Figure 4 shows that T4
achieves success rates comparable to T1–T3, with the lowest cost in seven of eight model–benchmark panels.
To explain this cost profile, we normalize mean peak context by the corresponding nominal context-window
budget. Figure 5(a) shows that at 32k, T1 and T2 trajectories still reach approximately the full window,


                                                           7

<!-- page 8 -->

Table 4 Main results on Terminal-Bench 2.1, reporting success rate (SR, %) and mean cost per task ($). Each row pairs
a context-window budget with a context-management tier: T0 applies no context management, T1 elision alone, T2
elision and recall, T3 summarization alone, and T4 all three mechanisms. The final two rows ablate a single component
at the 128k/T4 setting: −plan disables planning, and bash replaces the structured tool set with a bare shell. Bold
marks each model’s highest SR. * denotes a significant difference from the matched baseline under a two-sided exact
McNemar test with Benjamini–Hochberg-adjusted q < 0.05.

                           Nemotron-3 30B         Nemotron-3 120B          Nemotron-3 550B      Mistral-3.5-128B
         Setting           SR (%)     Cost ($)    SR (%)        Cost ($)   SR (%)   Cost ($)    SR (%)     Cost ($)
               T0            6.74       0.04       19.10          0.09     28.09      0.26       21.35       0.76
               T1           11.24       0.12       33.71*         0.44     33.33      1.97       39.33*      2.15
32K            T2            7.87       0.12       25.84          0.46     33.33      1.80       35.96*      2.45
               T3           14.61       0.11       22.47          0.13     38.20*     0.74       42.70*      1.91
               T4          17.98*       0.11       21.35          0.14     32.58      0.82       42.70*      1.88
               T0           11.24       0.08       20.22          0.13     30.34      0.66       30.34       1.78
               T1           14.61       0.12       29.21          0.28     41.57      2.11       37.08*      2.74
64K            T2           11.24       0.12       26.97          0.32     40.45      2.35       37.08       2.17
               T3           14.61       0.12       26.97          0.20     43.82*     1.61       42.70*      2.51
               T4           13.48       0.10       25.84          0.22     44.94*     1.16       38.20       2.51
               T0           12.36       0.11       19.10          0.28     33.71      1.14       33.71       2.60
               T1           15.73       0.14       22.47          0.23     42.70      2.47       37.08       3.00
96K            T2           11.24       0.15       21.35          0.37     43.82*     2.71       38.20       3.12
               T3           17.98       0.16       28.09          0.32     34.83      2.14       39.33       2.84
               T4           13.48       0.13       25.84          0.25     44.94*     1.66       35.96       2.79
               T0           11.24       0.12       25.84          0.27     34.83      1.65       34.83       3.32
               T1           10.11       0.15       22.47          0.40     40.45      2.68       40.45       3.71
               T2           16.85       0.15       25.84          0.32     40.45      2.37       37.08       4.16
128K           T3           12.36       0.16       26.97          0.30     37.08      2.26       38.20       3.65
               T4           13.48       0.14       28.09          0.28     44.94*     2.43       37.08       2.22
         T4 w/o plan         8.99       0.08       28.09          0.38     46.07      2.52       39.33       3.71
         T4 bash only        3.37*      0.02       23.56          0.41     50.56      1.70       43.82       2.75


whereas T3 and T4 keep peak context substantially below it. Across model–benchmark pairs, T4 has the
lowest average peak-context ratio at all four window budgets. Figure 5(b) compares M1 elisions and M3
summarization calls. T4 invokes M1 less often than T1 and T2 at 32k and 64k and at comparably low rates
at larger windows; it also invokes M3 less often than T3 on average at every budget. Averaged across the
eight model–benchmark pairs, T4 has the lowest mean cost per task at every window budget (Figure 5(c)).
These results suggest that T4’s early elision handles many cases before summarization is needed, reducing
costly LLM summarization calls and helping explain its lower cost.

 Takeaway: With comparable accuracy across context-management strategies, T4 achieves the best overall
 cost profile by using cheap early elision to reduce reliance on LLM summarization.

                                                                         Recall (M2) makes elision reversible
Recall (M2) is rarely used and does not improve accuracy over elision alone.
by storing elided observations externally and exposing recall_event for on-demand retrieval. Because T1
and T2 differ only in M2 availability, they provide a matched comparison of its value. Across 32 model–
benchmark–window comparisons, T2 outperforms T1 in 15 settings, underperforms in 14, and ties in three; the
equal-weight mean difference is −0.36 percentage points (+0.40 on SWE-Bench, −1.12 on Terminal-Bench).
Table 13 shows that recall is rarely invoked. Among the 64 T2 and T4 settings, 36 (56.3%) never call
recall_event, the median invocation rate is zero, and the equal-weight mean falls from 0.540 calls per task at
32k to 0.069, 0.011, and 0.007 at 64k, 96k, and 128k; the 16 planning and action-space settings at T4/128k
record no recall calls at all. Recall use is therefore concentrated under the greatest context pressure and


                                                            8

<!-- page 9 -->

100




                                                                                                                                                                                  Tasks lost to overflow (%)
Success rate (%)    60                                                                                                                                                      80

                    45                                                                                                                                                      60

                    30                                                                                                                                                      40

                    15                                                                                                                                                      20

                     0                                                                                                                                                      0
                         32k      64k      96k      128k     32k       64k     96k       128k       32k       64k     96k       128k    32k       64k     96k        128k
                               (a) Nemotron-3 30B                  (b) Nemotron-3 120B                    (c) Nemotron-3 550B                 (d) Mistral-3.5 128B
                               SWE-Bench Verified                  SWE-Bench Verified                     SWE-Bench Verified                  SWE-Bench Verified
                    50                                                                                                                                                      100




                                                                                                                                                                                  Tasks lost to overflow (%)
                    40                                                                                                                                                      80
Success rate (%)




                    30                                                                                                                                                      60

                    20                                                                                                                                                      40

                    10                                                                                                                                                      20

                     0                                                                                                                                                      0
                         32k      64k      96k      128k     32k       64k     96k       128k       32k       64k     96k       128k    32k       64k     96k        128k
                               (e) Nemotron-3 30B                  (f) Nemotron-3 120B                    (g) Nemotron-3 550B                 (h) Mistral-3.5 128B
                                 Terminal-Bench                       Terminal-Bench                         Terminal-Bench                     Terminal-Bench

                                        T0 (no management)             T1–T4 (individually)               mean of T1–T4           T0 overflow rate (right axis)


Figure 3 Success rate and window-overflow rate against the context-window budget. Left axis: success rate; right axis
(orange): the fraction of tasks T0 loses to window overflow. In each panel, the black curve shows T0, the light-blue
curves show T1–T4 individually, and the solid blue curve shows their mean. Every managed tier overflows on exactly
zero tasks at every budget, so a single overflow curve suffices.

 almost entirely in Nemotron-3 30B; Nemotron-3 550B and Mistral-Medium-3.5-128B rarely invoke it. Even
 the heaviest-use configuration, Nemotron-3 30B on Terminal-Bench at 32k under T2, averages 4.326 calls per
 task and scores 3.37% below T1. These results suggest that lossless storage adds machinery most models
 seldom use, and retrieving elided observations does not consistently translate into completed tasks.

               Takeaway: Models, especially stronger ones, almost never call recall_event to recover elided observations,
                   so lossless recall yields no accuracy gain over elision alone.


 Planning improves success rate for the weaker model and saves cost for the stronger models.       We compare
 planning on and off under T4/128k with the full tool set (Figure 6). For Nemotron-3 30B, planning increases
 success rate by 11.6 percentage points on SWE-Bench and 4.5 points on Terminal-Bench, at higher cost on
 both benchmarks. For Nemotron-3 120B, planning yields no consistent success-rate gain; it increases cost on
 SWE-Bench but reduces it on Terminal-Bench. For Nemotron-3 550B and Mistral-Medium-3.5-128B, planning
 reduces cost on both benchmarks, accompanied by small decreases in success rate. On SWE-Bench, their
 costs fall by approximately 30% and 32%, respectively, while success rates decrease by 2.0 and 0.4 percentage
 points (Tables 3 and 4). The execution statistics help explain these cost changes (Table 5). Planning increases
 turns, tool calls, and average input tokens per call for Nemotron-3 30B on both benchmarks. All three
 measures decrease for Mistral on both benchmarks and for Nemotron-3 550B on SWE-Bench; the changes for
 Nemotron-3 550B on Terminal-Bench are smaller. Section 4 traces these changes to individual trajectories:
 planning extends Nemotron-3 30B runs that would otherwise terminate before an edit, while the removed
 turns for Nemotron-3 550B and Mistral-Medium-3.5-128B are largely post-edit verification.

               Takeaway: Planning trades additional computation for accuracy on the weaker model, but primarily
                   reduces cost on the stronger models; its value at intermediate capability remains task-type-dependent.




                                                                                                9

<!-- page 10 -->

50                                                   0.36                                                         75
                                                                                                                                                                                      2.40                                       2.85
                                 25                                 0.10
                                                                                                                                       60                                                    60
                                                                           40
Success rate (%)




                                                                                                                                                                                                                                        Cost per task ($)
                                                                                                                                0.30
                                 20                                                                                                                                                   2.00                                       2.70
                                                                    0.09 30                                                            40                                                    45
                                                                                                                                0.24
                                 15
                                                                                                                                                                                      1.60 30                                    2.55
                                                                    0.08 20                                                            20

                                 10                                                                                             0.18                                                         15
                                                                           10
                                                                                                                                        0                                             1.20                                       2.40
                                                                    0.07
                                       T0   T1   T2    T3    T4                 T0   T1                     T2    T3    T4                    T0   T1   T2   T3   T4                                    T0   T1   T2   T3   T4
                                       (a) Nemotron-3 30B                       (b) Nemotron-3 120B                                           (c) Nemotron-3 550B                                       (d) Mistral-3.5 128B
                                       SWE-Bench Verified                       SWE-Bench Verified                                            SWE-Bench Verified                                        SWE-Bench Verified
                                                                           36                                                                                                                                                    3.00
                                                                    0.14
                                 18                                                                                             0.35 45                                                      42
                                                                           32
                                                                                                                                                                                      2.00                                       2.75
Success rate (%)




                                                                                                                                                                                                                                        Cost per task ($)
                                 15                                                                                                    40
                                                                    0.12                                                                                                                     36
                                                                           28                                                   0.30
                                 12                                                                                                                                                   1.60                                       2.50
                                                                                                                                       35                                                    30
                                                                    0.10 24                                                     0.25
                                  9
                                                                                                                                       30                                             1.20 24
                                                                           20                                                                                                                                                    2.25
                                  6                                 0.09                                                        0.20
                                                                                                                                                                                             18
                                       T0   T1   T2    T3    T4                 T0   T1                     T2    T3    T4                    T0   T1   T2   T3   T4                                    T0   T1   T2   T3   T4
                                       (e) Nemotron-3 30B                       (f) Nemotron-3 120B                                           (g) Nemotron-3 550B                                       (h) Mistral-3.5 128B
                                         Terminal-Bench                            Terminal-Bench                                                Terminal-Bench                                           Terminal-Bench

                                                  success rate, min–max over the 4 window budgets                                           mean success rate                         mean cost per task (right axis)

 Figure 4 Success rate and cost across context-management tiers. For each tier, the capsule on the left axis spans the
 minimum and maximum success rates over the 32k, 64k, 96k, and 128k context-window budgets, and the horizontal
 bar marks their mean; capsule height therefore indicates sensitivity to the window budget. T4, the default tier, is
 highlighted in green. The orange line is read against the right axis and reports the mean cost per task over the same
 four budgets.
                                                                  nominal budget
                                 1.0
 Peak context / context window




                                                                                                                                                                                      1.6
                                                                                     Invocations per task




                                 0.8
                                                                                                                                                                  Cost per task ($)




                                                                                                            10                                                                        1.4


                                 0.6                                                                                                                                                  1.2
                                                                                                             1
                                            T1 (M1)                                                                                                                                   1.0
                                 0.4
                                            T2 (M1+M2)
                                            T3 (M3)                                                                          M1 Elisions
                                            T4 (All three)                                                                   M3 Summarization                                         0.8
                                                                                                            0.1
                                        32k           64k         96k       128k                                       32k        64k          96k       128k                                     32k         64k       96k       128k
                                                 (a) Peak context                                                       (b) Mechanism invocations                                                            (c) Cost per task

Figure 5 Context compression, mechanism use, and cost across context-window budgets. Each curve reports the equal-
weight mean over four models and two benchmarks. (a) Mean peak context divided by the corresponding nominal
context-window budget; lower values indicate more effective context compression. (b) Mean invocations per task for
elision (M1) and summarization (M3), shown on a logarithmic scale. Solid curves show M1 invocations for T1, T2, and
T4, while dashed curves show M3 invocations for T3 and T4, the only tiers that enable summarization. (c) Mean cost
per task in dollars ($).

The predefined tool set scaffolds weaker models, while bash-only can benefit stronger ones. Under the default
T4/128k configuration with planning on, we compare the full tool set against bash-only. Figure 7 shows
that the predefined tool set benefits the weaker Nemotron-3 models most (Tables 3 and 4). For Nemotron-3
30B, the predefined tool set raises success by 15.0% on SWE-Bench and 10.1% on Terminal-Bench. These


                                                                                                                                  10

<!-- page 11 -->

Nemotron-3 30B            Nemotron-3 120B                                Nemotron-3 550B                            Mistral-Medium-3.5-128B
                   75                                                                             Planning off                                 5
                                                                                                  Planning on

                   60                                                                                                                          4




                                                                                                                      Mean cost per task ($)
Success rate (%)




                   45                                                                                                                          3


                   30                                                                                                                          2


                   15                                                                                                                          1


                    0                                                                                                                          0
                            SWE-Bench Verified                    Terminal-Bench                                                                      SWE-Bench Verified                                           Terminal-Bench
                                             (a) Success rate                                                                                                                                  (b) Mean cost per task

Figure 6 Absolute performance and cost with and without planning. Bars use T4 context management, a 128k context-
window budget, and the full tool set. Within each model pair, the hollow left bar disables planning and the filled right
bar enables it; this encoding applies to both panels. (a) reports success rate, and (b) reports mean cost per task.
Table 5 Percentage change from planning off to planning on at T4, a 128k context-window budget, and the full tool
set. Positive values indicate an increase with planning and negative values a decrease. Input tokens avg. is the mean
number of input tokens per agent call.
                                                                        SWE-Bench Verified                                                                                                             Terminal-Bench
                                                                                                                  Input Tokens                                                                                            Input Tokens
Model                                                # Turns                       # Tool Calls                                                             # Turns                                   # Tool Calls
                                                                                                                      Avg.                                                                                                    Avg.
Nemotron-3 30B                                       +293.2%                                     +474.0%                               +104.1%              +66.7%                                          +83.8%               +24.0%
Nemotron-3 120B                                       +20.1%                                      +42.7%                                +10.3%              −15.0%                                          −23.1%               −12.0%
Nemotron-3 550B                                       −24.3%                                      −24.5%                                −12.4%               +6.8%                                           +7.9%                −1.7%
Mistral-Medium-3.5-128B                               −23.2%                                      −23.3%                                −15.1%              −22.5%                                          −21.9%               −13.0%

                                         Nemotron-3 30B           Nemotron-3 120B                                Nemotron-3 550B                                Mistral-Medium-3.5-128B
                   75                                 Bash only                                                                                                                                                                  bash only
                                                      All tools                                                                                                                               100
                                                                                             3
                                                                                                                                                                 Actions issued as bash (%)




                   60
                                                                    Mean cost per task ($)




                                                                                                                                                                                               75
Success rate (%)




                   45
                                                                                             2
                                                                                                                                                                                               50
                   30

                                                                                             1
                                                                                                                                                                                               25
                   15


                    0                                                                        0                                                                                                  0
                        SWE-Bench Verified   Terminal-Bench                                      SWE-Bench Verified                            Terminal-Bench                                       SWE-Bench Verified    Terminal-Bench
                                  (a) Success rate                                                      (b) Mean cost per task                                                                        (c) Shell reliance under all tools

Figure 7 Effect of the action space. Results compare bash-only with the full tool set under T4 context management, a
128k context-window budget, and planning on. (a) reports success rate, (b) reports mean cost per task, and (c) reports
the proportion of tool calls issued through bash when the full tool set is enabled.

gains reflect alignment between the model’s learned action vocabulary and the harness interface. Without
predefined tools, the model falls back on tool-call patterns acquired during training rather than translating
intended operations into bash. Because the bash-only registry lacks these tools, the harness cannot resolve
emitted calls into executable actions. On Terminal-Bench, 66% of bash-only trajectories terminate after such


                                                                                                                 11

<!-- page 12 -->

Nemotron-3 30B                                            Nemotron-3 120B                                                Nemotron-3 550B                                        Mistral-Medium-3.5-128B
                                  100                                                    SUCCESS RATE                                                   SUCCESS RATE                                                    SUCCESS RATE                              SUCCESS RATE
+ Full tool set                                              med 40 turns
                                                                                            25%                       med 33 turns
                                                                                                                                                           44%                                         med 74 turns
                                                                                                                                                                                                                           66%                       med 53 turns
                                                                                                                                                                                                                                                                      69%
                                                                                           AVG COST                                                       AVG COST                                                        AVG COST                                   AVG COST
                  % runs active                                                           $0.09                                                          $0.34                                                           $2.33                                      $3.14
  Planning


                                   50




                                    0
                                  100                                                    SUCCESS RATE                                                   SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                            med 5 turns
                                                                                           14%                      med 27 turns
                                                                                                                                                          47%                                           med 108 turns
                                                                                                                                                                                                                          68%                                   med 68 turns
                                                                                                                                                                                                                                                                                        69%
+ Full tool set




                                                                                               AVG COST                                                       AVG COST              similar score, ~50% longer runs,          AVG COST                                                 AVG COST
 No planning




                                                                                          $0.02                                                          $0.25                      shifted into verify                  $3.31                                                        $4.65
                  % runs active




                                   50                     without planning the weak
                                                          model collapses in ~10 turns



                                    0
                                  100                                                    SUCCESS RATE                                                   SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                              med 10 turns
                                                                                           10%                              med 41 turns
                                                                                                                                                          42%                                  med 55 turns
                                                                                                                                                                                                                          69%                          med 47 turns
                                                                                                                                                                                                                                                                                        45%
                                                                                               AVG COST                                                       AVG COST                                                        AVG COST                                                 AVG COST
+ Bash-only




                                                                                          $0.03                                                          $0.35                                                           $1.11                                                        $1.72
                  % runs active
 Planning




                                                                                                                                                                                                                                                         without predefined tools:
                                   50                                                                                                                                                                                                                    success rate drops 24%




                                    0
                                        0       20        40       60         80   100   120       140    0    20      40          60        80   100   120       140     0    20      40      60       80      100     120       140    0   20   40      60          80   100       120     140
                                                                            turn                                                           turn                                                     turn                                                        turn
                                                                                                              Localize                      Reproduce                    Fix         Verify                   Other

Figure 8 SWE-Bench trajectory profiles across harness configurations. Columns correspond to models and rows to harness
settings, all under T4 context management and a 128k context-window budget. The stacked areas show the fraction of
runs still active at each turn, decomposed into Localize, Reproduce, Fix, Verify, and Other behavior. Dashed vertical
lines mark the median trajectory length.


out-of-interface emissions, shortening the average trajectory from 71 to 15 turns. The predefined tool set
scaffolds Nemotron-3 30B by exposing an action vocabulary it can invoke reliably. For Nemotron-3 120B,
accuracy gains shrink to 1.6% on SWE-Bench and 4.5% on Terminal-Bench but accompany more efficient
execution. Unlike 30B, 120B does not benefit from longer trajectories: the predefined tool set shortens average
runs from 101 to 77 turns on SWE-Bench and 96 to 70 on Terminal-Bench without increasing cost. For
Nemotron-3 550B, bash-only improves success rate by 3.6% on SWE-Bench and 5.6% on Terminal-Bench
while reducing cost by 53% and 30%, respectively. Bash-only trajectories issue 32% fewer calls on SWE-Bench
and 24% fewer on Terminal-Bench. This is consistent with the model using denser, more composite shell
commands rather than distributing work across predefined actions. For this model, the predefined tool set
appears to add action-selection and interaction overhead rather than useful scaffolding. Section 4 examines
this shift at the edit level. Mistral-Medium-3.5-128B exposes the workload boundary of this crossover. The full
tool set improves success by 23.2% on SWE-Bench, but bash-only adds 6.7% on Terminal-Bench. Figure 7(c)
explains the reversal: with all tools, Mistral issues 71.9% of Terminal-Bench workspace actions via bash versus
40.4% on SWE-Bench, while predefined-tool use falls from 31.4 to 13.1 calls per task. Terminal-Bench is
therefore more shell-centric, so removing competing workspace tools better matches the model’s preferred
actions; on SWE-Bench, predefined read, search, and edit actions remain important. Additional bash-only
failures arise before repair: 32.8% of Mistral’s bash-only SWE-Bench runs end without editing a file, versus
1.2% with the full tool set (Table 12), and among unresolved runs, the share never reaching the correct file
rises from 16.0The Mistral result is therefore an accuracy–cost trade-off rather than uniform dominance,
showing that the preferred action space depends on both capability and task types.

        Takeaway: The predefined tool set scaffolds weaker models that cannot reliably express intent through
        bash alone, but can add overhead for stronger models capable of composing complex, multi-step shell
        commands. The crossover also depends on how shell-centric the task types is.


4                      Analysis
In this section, we analyze the annotated trajectories to identify the behavioral mechanisms underlying the
main results. While the aggregate results establish which harness components matter, they do not explain how


                                                                                                                                                           12

<!-- page 13 -->

Nemotron-3 30B                                             Nemotron-3 120B                                           Nemotron-3 550B                                      Mistral-Medium-3.5-128B
                                  100                                                      SUCCESS RATE                                              SUCCESS RATE                                               SUCCESS RATE                             SUCCESS RATE
+ Full tool set                                      med 30 turns
                                                                                              13%                     med 34 turns
                                                                                                                                                        28%                           med 47 turns
                                                                                                                                                                                                                   45%                   med 36 turns
                                                                                                                                                                                                                                                             37%
                                                                                             AVG COST                                                  AVG COST                                                   AVG COST                                  AVG COST
                  % runs active                                                             $0.14                                                     $0.28                                                      $2.43                                     $2.22
  Planning


                                   50




                                    0
                                  100                                                      SUCCESS RATE                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE
                                                med 20 turns
                                                                                              9%                     med 30 turns
                                                                                                                                                       28%                        med 38 turns
                                                                                                                                                                                                                  46%                              med 48 turns
                                                                                                                                                                                                                                                                                 39%
+ Full tool set




                                                                                                 AVG COST                                                  AVG COST                                                   AVG COST                                                  AVG COST
 No planning




                                                                                            $0.08                                                     $0.38                                                      $2.52                                                         $3.71
                  % runs active




                                   50




                                    0
                                  100                                                      SUCCESS RATE                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE
                                            med 10 turns
                                                                                              3%                         med 40 turns
                                                                                                                                                       24%                     med 31 turns
                                                                                                                                                                                                                  51%                            med 43 turns
                                                                                                                                                                                                                                                                                 44%
                                                                                                 AVG COST                                                  AVG COST                                                   AVG COST                                                  AVG COST
+ Bash-only




                                                                                            $0.02                                                     $0.41                                                      $1.70                                                         $2.75
                  % runs active
 Planning




                                   50                       bash-only: the weak model
                                                            terminated without resolving
                                                            the task within ~15 turns



                                    0
                                        0     20       40        60      80      100       120       140    0   20     40       60        80   100   120       140    0   20    40        60         80   100   120       140    0   20     40        60          80   100    120     140
                                                                      turn                                                              turn                                                     turn                                                       turn
                                                                                                                 Understand                      Write code                Verify                 Other

Figure 9 Terminal-Bench trajectory profiles across harness configurations. Columns correspond to models and rows to
harness settings, all under T4 context management and a 128k context-window budget. The stacked areas show the
fraction of runs still active at each trajectory step, decomposed into Understand, Write Code, Verify, and Other
behavior. Dashed vertical lines mark the median trajectory length.


these effects arise. Each turn in agent trajectories is labeled with its workflow phase by an LLM judge using
the taxonomies in Appendix C; the judge’s agreement with human annotators is reported in Appendix C.2.
We first show that context management extends execution trajectories without substantially altering agent
behavior, motivating its use at T4/128k throughout the remaining analysis. We then examine why planning
lengthens trajectories for the weakest model but shortens them for the strongest ones, and how the bash-only
interface changes the way actions are expressed.

Context management extends execution trajectories without
                                                                                                                                                                                                                                     W/o edit (%)                      At loc. (%)
substantially altering agent behavior. At 32k, the tiers differ
                                                                                                                                                                                  Model                                               Off                  On           Off            On
primarily in trajectory length. Without context management,
                                                                   Nemotron-3 30B          68.6     27.8 58.4   10.4
the proportion of active SWE-Bench runs declines sharply,          Nemotron-3 120B         15.6     24.4 11.0   17.8
with median lengths of 20–30 turns across the four models.         Nemotron-3 550B           1.4     2.4  0.2    0.6
Most runs terminate during the Localize phase, and few reach       Mistral-Medium-3.5-128B   2.0     1.2  1.0    0.6

Verify (Figure 32). All managed tiers extend execution while       Table 6 SWE-Bench runs terminated without
largely preserving phase ordering and proportions at compa-        an edit, and the subset stalled at localization
rable turns. Median lengths increase to approximately 50–180      (every labeled turn still in the Localize phase of
turns, depending on the model and tier, allowing runs to           the encoding in Appendix C), with planning off
progress to verification. Terminal-Bench exhibits a similar        and on (T4/128k, full tool set).
pattern (Figure 36). At 128k, differences across tiers largely diminish. Median trajectory lengths range from
39–42 turns for Nemotron-3 30B and 70–74 turns for Nemotron-3 550B. Re-patch counts differ by fewer than
two per task, while the proportion of runs terminating without an edit varies by less than four percentage
points for three of the four models (Figures 35 and 39; Tables 11 and 12). These results indicate that context
management primarily extends execution trajectories without substantially altering agent behavior. We
therefore fix context management at T4/128k in the remaining analyses to examine how planning and the
action space affect trajectory structure.

                                                                               Figure 8 helps explain the
Planning sustains the weakest model’s trajectory long enough to attempt an edit.
performance gain for Nemotron-3 30B. Disabling planning reduces the median SWE-Bench trajectory length
from 40 to 5 turns. Without planning, 68.6% of runs terminate without an edit and 58.4% terminate during


                                                                                                                                                        13

<!-- page 14 -->

Localize, compared with 27.8% and 10.4%, respectively, with planning (Table 6). These results suggest
that planning helps the least capable model sustain execution through an initial edit attempt, with the
additional turns contributing to higher cost. For Nemotron-3 120B, trajectory-length distributions nearly
overlap, consistent with the absence of an accuracy gain.

Planning shortens SWE-Bench trajectories for stronger models by reducing post-edit verification.Figure 8 shows
that planning reduces the median trajectory length from 108 to 74 turns for Nemotron-3 550B and from
68 to 53 turns for Mistral-Medium-3.5-128B. The phase composition attributes most of this reduction to
verification rather than localization or fixing. Consistently, planning produces little change in the fraction
of runs terminating without an edit or failing at file localization (see Tables 12 and 10), while substantially
reducing turns and tool calls (see Table 11). These results suggest that planning primarily improves stopping
behavior by reducing redundant post-edit verification, rather than accelerating localization or repair.

                                                                                                     Figure 9
Planning’s cost effect on Terminal-Bench depends on how it reshapes the trajectory-length distribution.
shows that planning has two opposing effects: it extends trajectories that would otherwise terminate
prematurely, while truncating the tail of excessively long runs. The balance between these effects determines
the model-specific cost changes in Figure 6(b). For Nemotron-3 120B, planning truncates the long-running tail
and reduces cost by roughly 26%. The effect is smaller for Nemotron-3 550B (3.6%), whose exploratory tail is
less compressed, but larger for Mistral-Medium-3.5-128B (about 40%), where both medium- and long-running
trajectories shorten. Nemotron-3 30B shows the opposite pattern: by preventing premature termination,
planning increases cost by 75%.

Bash-only enables larger code-writing actions and
fewer interactions. Figure 9 shows this most              Table 7 Action granularity with the full tool set vs. bash-only
clearly for Nemotron-3 550B on Terminal-Bench:          (planning on, T4/128k): mean re-patches per task (edits
switching from the full tool set to bash-only short-    to an already-edited file) and median largest edit on SWE-
ens the median trajectory from 47 to 31 actions         Bench, and the create/replace share of file-writing actions
while raising the share of Write-code actions from      on Terminal-Bench.
16% to 27%, so a larger fraction of a shorter trajec-
tory is spent producing code. This pattern suggests                               Re-patch   Edit lines   Create (%)

that the shell lets capable models bundle several       Model                   Tools Bash Tools Bash Tools Bash

low-level operations into one command or script,        Nemotron-3 30B            3.3    0.4  26       13   28     64
                                                        Nemotron-3 120B           2.8    2.2  22       24   39     76
whereas the structured interface spreads the same       Nemotron-3 550B           4.6    1.5  18       54   51     76
work across many smaller interactions. Table 7          Mistral-Medium-3.5-128B   3.0    1.3  87       68   28     57
provides the corresponding fine-grained evidence.
Across all four models, bash-only reduces repeated patching of already edited files, from 3.3 to 0.4 re-patches
for Nemotron-3 30B, 2.8 to 2.2 for 120B, 4.6 to 1.5 for 550B, and 3.0 to 1.3 for Mistral. On Terminal-Bench,
bash-only also shifts file-writing toward coarser create-or-replace actions, increasing their share from 28% to
64% for 30B, 39% to 76% for 120B, 51% to 76% for 550B, and 28% to 57% for Mistral. Thus, predefined tools
lower the complexity of each individual action, but they often do so by increasing the number of interactions
and incremental repair cycles needed to express the same operation.


5     Related Work

5.1   Coding Agents
The engine of a coding agent is a capable, increasingly code- and agent-specialized language model. Recent
frontier models, including Qwen3-Coder (Cao et al., 2026), Kimi K2.5 and K2.6 (Team et al., 2026; Kimi
Team, 2026), GLM-5 (Zeng et al., 2026), and Mistral Medium 3.5 (Mistral AI, 2026), are designed or evaluated
for code generation and agentic use. Their progress is measured by execution-based benchmarks such as
repository-level issue resolution in SWE-Bench (Jimenez et al., 2024) and end-to-end command-line task
completion in Terminal-Bench (Merrill et al., 2026). Because these benchmarks evaluate complete agent
systems, their scores conflate model capability with the control loop, action interface, and context-management
policy. This motivates controlled comparisons that hold the agent substrate fixed while varying one component.


                                                         14

<!-- page 15 -->

5.2   Coding Harness
A coding harness is the software layer that turns LLMs into agents, comprising the control loop, tool interface,
and context management through which they act on a codebase. Such harnesses now drive coding-agent
products and frameworks like Claude Code (Anthropic, 2025), Codex (OpenAI, 2025), OpenCode (OpenCode,
2025), and OpenHands (Wang et al., 2025). Research on their design has shown that the harness, not
the model alone, governs performance (Yang et al., 2024). Later systems add long-term memory for the
harness (Wong et al., 2025) or add task graphs and modular sub-agents (Chen et al., 2024; Arora et al., 2024),
and recent surveys catalogue the design space (Rombaut, 2026). These systems generally optimize bundled
designs. Although several report local ablations, few compare the same implementation-level interventions
across model capability and context-window budgets.
A growing body of work therefore ablates coding harnesses to determine which components matter. At
the system level, constrained localize, repair, and validate pipelines such as Agentless (Xia et al., 2024)
and AutoCodeRover (Zhang et al., 2024) show that strong performance can be achieved without highly
elaborate agent architectures. Finer-grained studies further indicate that the preferred design depends on
the model. AgentArch (Bogavelli et al., 2025) reports model-specific architecture preferences, while a large
trajectory study finds that behavioral differences between coding-agent frameworks change across model
generations (Mehtiyev and Assunção, 2026). Individual interventions can likewise become less useful or even
harmful for stronger models, as observed for prompt-engineering strategies in software engineering (Wang
et al., 2026). Closest to our work, Liu (2026) study prompt-level scaffolding on short-horizon reasoning
tasks using a full-factorial design, where context-window pressure is not explicitly examined. We instead
study implementation-level planning, workspace action interfaces, and context-management policies over
substantially longer coding trajectories, where the context window can become a binding constraint, and
explicitly manipulate the available context-window budget. This setting allows us to characterize how the
conditional effects of these harness components vary with both model capability and resource availability.

5.3   Context Management
As the software-engineering tasks grow more challenging, an agent needs more steps to solve them, which
drives its interaction history beyond the model’s context window. Therefore, many studies have proposed
context management strategies to balance task performance with context length. First, static methods apply
fixed, hand-designed strategies, such as eliding or truncating stale content (Xiao et al., 2024; Jiang et al.,
2023), retrieving earlier content on demand from an external store (Packer et al., 2023; Park et al., 2023), and
summarizing history into a compact state (Wu et al., 2021). Second, dynamic methods train the model, often
via reinforcement learning, to manage its own context (Wu et al., 2025; Kang et al., 2025; Li et al., 2026;
Zhang et al., 2026). Such mechanisms are typically introduced as improvements and evaluated on a single
model, which leaves their central dependence uncharacterized. The value of managing context cannot be
separated from how much window there is to manage against, nor from whether the model is strong enough
to be helped rather than starved by compaction. We characterize this dependence precisely, sweeping the
context window from 32k to 128k tokens across two model families and three model sizes.


6     Conclusion
We present a controlled empirical study that estimates the conditional effects of three central coding-harness
components: context management, planning, and the action space, across four models and two long-horizon
coding benchmarks. Context management matters most under tight context-window budgets, and among its
policies T4 achieves the lowest aggregate cost at broadly similar success rates by applying rule-based elision
before selective LLM summarization. Planning improves success at additional cost for weaker models but
mainly reduces cost, with small decreases in success rate, for stronger models. Predefined tools raise success
rates for models with weak bash control, whereas bash-only yields higher success at lower cost for bash-capable
models, most clearly on shell-centric task types. Trajectory analysis ties each effect to a distinct behavioral
change and, through it, to the limitation the component addresses: context management extends execution
trajectories without substantially altering agent behavior and is most beneficial under tight context budgets;
planning sustains the trajectories of models that abandon tasks too early and trims repeated verification


                                                      15

<!-- page 16 -->

in models that verify too long; and structured tools support models with limited shell proficiency, while
bash-only enables capable models to combine multiple code modifications in a single tool call. Harness design
is thus a conditional systems problem in which each component should be selected for the target model, task
type, and resource budget rather than adopted as a default.


Limitations
First, our results estimate the conditional effects of the specific harness components and implementations
studied here rather than identifying a universally optimal harness. Planning is instantiated through one
prompt and update mechanism, and context management follows one threshold-based policy with fixed
compaction settings. The action-space intervention is a bundled interface change that jointly varies tool
availability, interface-specific prompts, file-state tracking, and automatic post-edit diagnostics, so it does not
isolate the effect of tool count or action granularity from the other properties of the interface. Second, the
coverage of the design space and the statistical power are limited. Planning and the action space are ablated
only under the default T4/128k configuration due to limited computing resources, and a full factorial study
would be required to determine whether their effects persist under other combinations of components and
context budgets. Each setting is run once per task, and Terminal-Bench contains only 89 tasks, so many
Terminal-Bench contrasts do not reach significance under the paired McNemar test; our conclusions there
rest on consistent directions across models and budgets rather than on individually significant cells. Last,
the external validity of our conclusions is bounded by the models and tasks evaluated. We study three sizes
from the Nemotron-3 family and Mistral-Medium-3.5-128B on two long-horizon coding benchmarks, of which
SWE-Bench Verified is Python-only. Model size is only an imperfect proxy for capability, since differences in
training, prior exposure to tool interfaces, and native shell proficiency may also contribute to the observed
trends, as Mistral’s benchmark-dependent interface preference shows. The crossover points reported here
should therefore be validated before being transferred to other model families, harness implementations, or
task types outside software engineering.
