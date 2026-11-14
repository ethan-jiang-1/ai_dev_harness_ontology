---
source: 2607.18754-agentdebugx.pdf
part: paper
converted: 2026-11-14
converter: pdftotext-layout
---

# AgentDebugX: Closed-Loop Agent Failure Attribution and Recovery · 正文

> 由 `pdftotext -layout` 自动转换，保留原文页码 `<!-- page N -->`；公式/表格如有版式误差回同目录 PDF 核。
> 参考文献见 [references.md](./references.md)；附录见 [appendix.md](./appendix.md)。

<!-- page 1 -->

```
AgentDebugX: An Open-Source Toolkit for Failure Observability,
                                                            Attribution, and Recovery in LLM Agents
                                         Kunlun Zhu1∗ Xuyan Ye1∗ Zhiguang Han1∗ Yuchen Zhao1                                          Bingxuan Li1 Weijia Zhang1
                                                  Muxin Tian2 Xiangru Tang3 Pan Lu4 James Zou4                                        Jiaxuan You1 Heng Ji1
                                          1
                                            University of Illinois Urbana-Champaign 2 University of Toronto                           3
                                                                                                                                        Google 4 Stanford University
                                                                                kunlunz2@illinois.edu
                                                                                             ∗
                                                                                                 Equal contribution.



                                                                   Abstract                                                                    Port. Tax- Attr- Recov- Error
                                                                                                            System                            schema onomy ibution ery hub

                                                 LLM agent failures are difficult to debug be-              AgentDebug (Zhu et al., 2025)       ◦     •      •     –     –
                                                 cause the step where an error surfaces is of-              MAST (Cemri et al., 2026)           –     •      ◦     –     –
                                                                                                            Who&When (Zhang et al., 2025)       –     ◦      •     –     –
                                                 ten not the one that caused it. Existing ob-
                                                                                                            AgentDiagnose (Ou et al., 2025)     ◦     ◦      ◦     –     –
                                                 servability tools replay execution traces but              AgentRx (Barke et al., 2026)        –     •      •     ◦     –
                                                 provide little support for identifying the root            Langfuse (Langfuse, 2023)           ◦     –      –     –     –
                                                 cause or translating diagnosis into recovery. We           AgentDebugX (Ours)                  •     •      •     •     •
                                                 present AgentDebugX, an open-source debug-
arXiv:2607.18754v1 [cs.AI] 21 Jul 2026




                                                 ging framework that organizes debugging as                 Table 1: Capability coverage versus prior work. • =
                                                 a closed loop of Detect, Attribute, Recover,               first-class, ◦ = partial, – = absent. Port. schema: a
                                                 and Rerun. At its core, DeepDebug performs                 portable, framework-agnostic trace format enabling re-
                                                 multi-turn root-cause diagnosis through global             analysis, comparison, and sharing (not a vendor span
                                                 trajectory understanding, structure-guided in-             format). Taxonomy: a labelled failure-mode vocabu-
                                                 vestigation, and cross-examination. On the                 lary. Attribution: localizing the responsible step/agent,
                                                 Who&When benchmark, DeepDebug achieves                     not just the crash. Recovery: turning a diagnosis into
                                                 the best strict attribution accuracy among the             a rerun-able fix. Error hub: a shareable cross-team
                                                 evaluated methods on both tested open-weight               corpus of diagnosed failures.
                                                 backbones, reaching 28.8% exact agent-and-
                                                 step accuracy on qwen3.5-9b versus 21.7% for               become more capable, however, their failures be-
                                                 the strongest single-pass baseline. On GAIA,               come substantially harder to debug.1
                                                 DeepDebug repairs 13 of 73 failed tasks in                    The central difficulty is that the step where a
                                                 a single rerun, compared with 4–6 for three                failure becomes visible is often not the step that
                                                 decoupled self-correction baselines, improv-               caused it. An agent may return an incorrect final
                                                 ing overall accuracy from 55.8% to 63.6%.                  answer because of a planning constraint omitted
                                                 AgentDebugX exposes this workflow through
                                                                                                            much earlier, a stale memory retrieval, an invalid
                                                 a Python library, CLI, web console, and instal-
                                                 lable agentic skill, and provides an opt-in Er-            intermediate assumption, or an incorrect handoff
                                                 ror Hub for sharing scrubbed failure–diagnosis–            between agents. The resulting symptom may sur-
                                                 repair bundles and reusing them as debugging               face only after many apparently reasonable actions,
                                                 memory.                                                    such as a failed tool call, an inconsistent down-
                                                                                                            stream decision, or an unsupported final response.
                                                                                                            Consequently, replaying an execution trace is rarely
                                             1   Introduction                                               sufficient: developers must determine which ear-
                                                                                                            lier decision rendered the run unsuccessful, explain
                                             Large language model (LLM) agents are increas-
                                                                                                            why it was decisive, and translate that diagnosis
                                             ingly deployed in settings that require long-horizon
                                                                                                            into a correction that can be tested.
                                             reasoning, external tool use, memory, and coor-
                                                                                                               Existing tools address only parts of this chal-
                                             dination across components. They support re-
                                                                                                            lenge. General-purpose observability platforms
                                             quests through live APIs, modify software reposi-
                                                                                                            provide detailed execution traces, but largely leave
                                             tories, operate graphical interfaces, and collaborate
                                             through planner–executor and multi-agent work-                    1
                                                                                                                 Project page: https://www.agentdebugx.com. Code:
                                             flows (Aghzal et al., 2025; Liu et al., 2025; Li et al.,       https://github.com/AgentDebugX/AgentDebugX. Pack-
                                                                                                            age: https://pypi.org/project/agentdebugx/ (pip
                                             2025; Yang et al., 2025). This flexibility also makes          install agentdebugx). Screencast: https://youtu.be/
                                             their failures difficult to diagnose. As these systems         ztni6w0o_l8. The project is released under the MIT license.
```

<!-- page 2 -->

```
root-cause analysis and repair to the developer.        These bundles can serve as incident records,
Failure taxonomies and attribution benchmarks for-      continuous-integration regression fixtures, and
malize common error modes and evaluate whether          reusable debugging memory. Through a shared,
a method can identify the responsible agent or step,    framework-independent format, teams can com-
but are typically presented as standalone analyses      pare diagnoses across methods and versions, re-
rather than deployable debugging infrastructure.        trieve similar historical failures, and accumulate
Self-correction methods can revise unsuccessful         reviewed examples of long-tail failure modes with-
behavior, yet correction is considerably more reli-     out modifying the original execution evidence.
able when the location of the underlying error is          We evaluate the two capabilities of AgentDe-
already known (Tyen et al., 2024). As summarized        bugX: accurately localizing the cause of a failure
in Table 1, current systems therefore leave a gap       and converting that diagnosis into a successful re-
between observing a failed execution, attributing       pair. On the Who&When benchmark, DeepDe-
its root cause, proposing an actionable repair, and     bug achieves the strongest attribution performance
verifying that repair through rerunning.                among the evaluated methods on both tested open-
   To address the gap, we introduce AgentDebugX,        weight backbones. With qwen3.5-9b, it reaches
an open-source toolkit that closes this gap by orga-    28.8% strict agent-and-exact-step accuracy, com-
nizing agent debugging as the iterative loop shown      pared with 21.7% for the strongest single-pass base-
in Figure 1: Detect, Attribute, Recover, and            line. On GAIA, applying DeepDebug’s diagnosis
Rerun. Given either a live execution or an ex-          in a single rerun repairs 13 of 73 trajectories ini-
ported log, AgentDebugX first converts framework-       tially failed by the underlying agent, compared
specific events into a portable trajectory represen-    with 4–6 repairs for three decoupled self-correction
tation. Detection identifies observable failures and    baselines, increasing overall accuracy from 55.8%
associates them with structured failure modes. At-      to 63.6%.
tribution then traces those symptoms backward to
the agent and step whose correction would most          2   Related Works
likely have prevented the failure. Recovery con-
verts the resulting diagnosis into a concrete retry     Existing research provides strong components for
directive, and rerunning applies the approved cor-      observing, diagnosing, or correcting agent failures,
rection from an appropriate checkpoint while re-        but rarely connects them into a unified workflow
taining both the original and repaired branches for     from failure detection to verified recovery. Ob-
comparison. When a rerun remains unsuccessful,          servability platforms such as LangSmith, Lang-
its new trajectory re-enters the same loop.             fuse, and Phoenix capture and replay detailed agent
   At the center of AgentDebugX is DeepDebug, a         traces (Dong et al., 2024), but leave developers
multi-turn root-cause diagnostic agent designed for     to determine which step was responsible, why,
failures that cannot be reliably localized through      and how to repair the run. A parallel line formal-
a single trace reading. DeepDebug combines              izes agent failures through taxonomies, attribution
a global trajectory read with a structure-guided        benchmarks, and trajectory diagnostics — Agent-
probe—tracing handoffs in multi-agent runs or bi-       Debug (Zhu et al., 2025), MAST (Cemri et al.,
secting single-agent traces. It cross-examines con-     2026), Who&When (Zhang et al., 2025), TRAIL
flicting candidates and outputs an auditable report     (Deshpande et al., 2025), and AgenTracer (Zhang
with the responsible agent and step, supporting ev-     et al., 2026). These show that even strong models
idence, an explanation, and one concrete fix. A         struggle with root-cause localization, but are pre-
diagnosis becomes operationally useful only when        sented as standalone taxonomies, benchmarks, or
it can improve the next execution. AgentDebugX          attribution methods rather than deployable infras-
therefore connects attribution directly to a policy-    tructure for heterogeneous runtimes. The closest
gated rerun loop. Its native recovery path uses         system, AgentDiagnose (Ou et al., 2025), provides
DeepDebug’s localized, evidence-backed correc-          an open toolkit for scoring trajectories along inter-
tion as the retry directive, while alternative recov-   pretable dimensions and curating training data, but
erers can reformulate the same diagnosis.               does not connect step-level attribution to verified re-
   Beyond individual debugging sessions, Agent-         covery or a shared incident corpus. Self-correction
DebugX provides an opt-in Error Hub for stor-           methods — Reflexion (Shinn et al., 2023), Self-
ing scrubbed trajectory–diagnosis–repair bundles.       Refine (Madaan et al., 2023), CRITIC (Gou et al.,
```

<!-- page 3 -->

```
Key System
                                                                                                                                                                                                                                     Highlights
                                                                                                     Detect
                                                                                                   errors for
                                                                                                  attribution.                                                                                                                                Local &
                                                                                                                                                                                                                                              Web UI


                                                                                                                                                                                                                                             Baseline
                                                                                                                                                                                                                                              Suite
      Detect - Identify step-level errors                                                                                                Attribute - Trace back to root cause
        If still incorrect, detect again.                                                                                                     As auxiliary information for recovery.
                                                                                                                                                                                                                                             Reusable
      Rerun - Regenerate with diagnostics                                                                                             Recover - Generate correction suggestions                                                              Error Hub



                                                                                                                                                                                                                                              Highly
                                                                                                                                                                                                                                             Extensible

                                                                                                    Prepare
                                                                                                  suggestions
                                                                                                   for rerun.                                                                                                                                       Broad
                                                                                                                                                                                                                                             Compatibility




       DeepDebug
                                 Input/context sources                     Diagnosis Agent (multi-turn harness)                1 Global read      2 Structure-guided probe     3 Cross-check                    4 Diagnose & suggest   Diagnostic
                                                                                                                             (full-trace scan)         (cascade/bisect)      (zoom/adjudicate)                                           Report
                                         trajectory

           -                            prior findings
                                                                                                                                                                                                                       root cause


          Advanced
                                                             context                                                                                                                                                    evidence
                                        deep memory
                                                                              multi-turn               tool-using

       Diagnostic Mode
                                                                                                                                                                                                          yes
                                         error hub                          memory-assisted        read-only env dive           Candidate A             Candidate B          adjudicated step    agree?                 one fix
                                                                                                                                                                                & evidence

             for                         env assets                                                                                                                                                  no

       Complex Failures                                   write back         trace    retrieval    files/logs/     zoom
                                                                            reader    (search)    screenshots    (context)
                                                      (learned findings)




Figure 1: Overview of AgentDebugX. AgentDebugX forms a closed debugging loop: Detect identifies step-level
errors, Attribute locates their root causes, Recover proposes ranked fixes, and Rerun regenerates the trajectory
around the failure point. Hard cases are escalated to DeepDebug, a multi-round diagnosis agent that produces
an auditable root-cause report with evidence and a recommended fix. AgentDebugX supports local and web UIs,
reusable error sharing, baseline evaluation, and broad agent-framework compatibility.

2024), AutoManual (Chen et al., 2024) — study                                                                                            through adapters (LangGraph, CrewAI, the Ope-
how models revise unsuccessful behavior, and are                                                                                         nAI Agents SDK, OpenTelemetry, raw ReAct) or
complementary to our setting: models correct er-                                                                                         reconstructed from an exported log through offline
rors far more reliably when the error’s location is                                                                                      importers; all mechanisms produce the same repre-
supplied (Tyen et al., 2024), which is exactly what                                                                                      sentation, so diagnosis is independent of the orig-
AgentDebugX’s attribution provides.                                                                                                      inal framework. Crucially, a diagnosis is layered
                                                                                                                                         on top of this record rather than written back into
3     System Overview                                                                                                                    it: the same execution can be re-analyzed by any
                                                                                                                                         method, compared across versions, and shared as a
Figure 1 illustrates AgentDebugX, a closed-loop                                                                                          regression case without altering the evidence.
debugging framework consisting of four stages:
Detect, Attribute, Recover, and Rerun. These                                                                                             3.2        Closed-Loop Debugging Pipeline
stages are coordinated through a portable debug-
                                                                                                                                         Given a captured trajectory, AgentDebugX runs
ging artifact, while difficult cases are escalated to
                                                                                                                                         the four-stage loop of Figure 1. Each stage con-
the DeepDebug agent for diagnosis and recovery.
                                                                                                                                         sumes structured outputs from the preceding one
3.1    Trace Capture and Representation                                                                                                  and produces inspectable artifacts.

The input to the loop is an AgentTrajectory, a                                                                                           Detect. Deterministic rule packs first target me-
portable record of an agent execution. The runtime                                                                                       chanically verifiable failures — malformed tool
layer converts the events an agent framework emits                                                                                       calls, no-progress loops, invalid outputs, prema-
— LLM calls, tool calls and results, memory op-                                                                                          ture success — with no model call. When rules
erations, handoffs, UI actions — into an ordered                                                                                         are insufficient, an LLM judge reads the goal and
sequence of AgentEvents. Each event records the                                                                                          a bounded trace window and returns typed find-
acting agent, module, step index, parent event, in-                                                                                      ings (affected event, failure mode, evidence, con-
puts, outputs, metadata, and any error or artifact                                                                                       fidence), expressed in a shared taxonomy whose
produced (including screenshots for GUI agents).                                                                                         seed contains 19 modes spanning planning, mem-
A trajectory can be captured from a live runtime                                                                                         ory, tool use, verification, and coordination (Ap-
```

<!-- page 4 -->

```
pendix A). Detection locates where a failure mani-       Stage 1 — global read. The agent reads the
fests; the detected event is not necessarily the one     whole trajectory, reconstructs the objective and his-
responsible, so its findings seed attribution rather     tory, and names an initial candidate for the decisive
than settle it.                                          step, keeping the context needed to tell a causal
                                                         error from a locally unusual but valid action.
Attribute. The attribution stage traces a symp-
tom to the step that rendered the task unsuccess-
                                                         Stage 2 — structure-guided investigation. A
ful, using a family of strategies that trade cost for
                                                         second pass uses the strategy matching the trace
resolution: inexpensive heuristics and single-pass
                                                         shape: for a multi-agent run it walks the hand-
whole-trace reading, then binary search, per-step
                                                         off cascade upstream from the visible failure to
inspection, and budgeted ensembles. Each attribu-
                                                         the earliest step that doomed the run; for a single-
tor returns ranked hypotheses with confidence and
                                                         agent run it bisects the step range and re-reads the
provenance, not one unqualified blame assignment,
                                                         surviving region, yielding an independent second
so a deployment dials accuracy against latency and
                                                         candidate.
token cost. Cases that remain ambiguous escalate
to DeepDebug (Section 3.3).
                                                         Stage 3 — cross-examination. If the two passes
Recover. Once a responsible step is localized,           agree, the step is accepted; if they disagree, Deep-
recovery turns the finding into a concrete retry pro-    Debug inspects both candidates side by side with
posal grounded in the root-cause step, failure mode,     their context, inputs, outputs, and downstream ef-
evidence, and surrounding context. The native path       fects, and selects the stronger causal explanation —
uses DeepDebug’s own correction as the retry direc-      reducing root-cause selection from a search over
tive, requiring no extra model call after diagnosis;     the whole trace to a focused adjudication between
Reflexion (Shinn et al., 2023), CRITIC (Gou et al.,      two hypotheses.
2024), and AutoManual (Chen et al., 2024) ship as
alternative strategies and baselines. All are suggest-   Stage 4 — diagnosis and suggestion. With the
only: because a repaired action can change the           step fixed, DeepDebug emits a structured report:
world, application stays behind an explicit human        the responsible agent and step, a plain-language
or policy gate.                                          explanation, quoted evidence, and one concrete fix
                                                         that recovery can use directly or reformulate. Every
Rerun. AgentDebugX packages the diagnosis,               inspection is recorded, so the verdict ships with its
selected checkpoint, and retry directive into a re-      audit trail. The agent inspects the trace but never
run request; runtime-specific executors consume          re-executes the run’s tools.
that request to produce a new trajectory, and the
console additionally supports model-generated con-
tinuation branches for interactive comparison. The       3.4   Extensible Failure Taxonomy
branch is scored against the objective and kept be-
                                                         Detection and diagnosis share a structured vocab-
side the original, preserving both the failure and
                                                         ulary of failure modes. A fixed taxonomy cannot
the attempted repair; a successful branch is saved
                                                         anticipate every long-tail error, so AgentDebugX
as a resolved case, a failed one re-enters detection.
                                                         proposes extensions for human review: when the
AgentDebugX does not automatically replay arbi-
                                                         judge meets a recurring failure outside the seed set
trary external tools from an imported log.
                                                         it records a novel-mode candidate, and an inducer
                                                         collects such residuals, clusters them (label, then
3.3   DeepDebug: Multi-Turn Root-Cause
                                                         lexical or embedding similarity, gated by a sup-
      Agent
                                                         port threshold), proposes one candidate mode per
Single-pass attribution has complementary blind          cluster, and deduplicates against the seed. Propos-
spots: a global read preserves task context but an-      als never overwrite the curated taxonomy: when
chors on the loudest downstream symptom, while           several runs show agents waiting on one another
a narrow step-wise scan loses sight of the objective.    indefinitely, for example, the inducer proposes a
DeepDebug (lower panel of Figure 1) resolves this        new multi-agent deadlock mode, notes its kinship
through a multi-turn, read-only process over the         to the existing lost-handoff category, and leaves the
captured trace, in four stages.                          decision to a maintainer.
```

<!-- page 5 -->

```
and writes each new case back; through the shared
                                                              bundle format, accepted entries and reviewed taxon-
                                                              omy additions become available to future diagnosis
                                                              (this effect is not yet evaluated). Finally, Deep-
                                                              Debug is packaged as an installable agentic skill
                                                              and CLI, so tool-using agents (Claude Code, Open-
                                                              Claw, and Hermes, each installing the skill) can
                                                              normalize their own failed run, diagnose it, and
                                                              feed the fix back into their next attempt — one CLI
                                                              contract through which supported host agents can
Figure 2: The AgentDebugX console on a failed run,            diagnose their own runs and each other’s.
as a four-step workflow: (1) select a stored trace in
the run navigator; (2) jump from the visible failure to       4   Evaluation
the attributed responsible event; (3) read the failure
mode, evidence, and proposed fix in the diagnosis panel;      We evaluate the two things a deployed debugger
(4) create a policy-gated rerun branch and compare it         must do, in pipeline order: localize the cause accu-
with the original timeline. All artifacts stay in the local   rately, then turn that diagnosis into a fix.
store unless a bundle is explicitly exported.
                                                              Setup. Unless noted, the debugged policy is
3.5   System Surfaces and Integrations                        qwen3.5-9b and all diagnosis (judge and DeepDe-
The pipeline is exposed through surfaces that share           bug) runs on gemini-2.5-flash, at temperature 0
the same trajectory, finding, report, and recovery            with thinking disabled. Diagnostic memory and the
types, so a case created in one can be continued              Error Hub stay empty throughout. Per-task outputs,
in another. The interactive console (Figure 2)                configs, and a script regenerating Table 3 ship with
launches with agentdebug serve over the local                 the code; full protocol in Appendix C.
store the library writes; as a no-build single-page
                                                              Failure attribution. We evaluate on all 184
app shipped in the wheel, it takes a developer from
                                                              Who&When traces (Zhang et al., 2025). Each trace
pip install to a live debugger. A typical session
                                                              is labelled with who erred — the responsible agent,
follows the four numbered steps of Figure 2: se-
                                                              whose decision doomed the run — and when —
lect a failed run, jump from the visible failure to
                                                              the exact mistake step. Following the benchmark’s
the attributed responsible event, review evidence
                                                              reference-answer protocol, every method receives
and the proposed fix, then fork a rerun-from-step
                                                              the task’s reference answer but neither gold la-
branch that is scored against the original. The same
                                                              bel. With qwen3.5-9b (Table 2), DeepDebug’s
views serve computer-use agents: an OSWorld im-
                                                              two-reading adjudication outperforms the evalu-
porter normalizes screenshot-and-action steps and
                                                              ated single-strategy localizers on all five reported
a GUI root-cause mode reasons over the visual
                                                              metrics — responsible agent (56.0 vs 47.8), ex-
channel, while a Python-style traceback or JSON
                                                              act/near (±1) step (28.8/44.0 vs 22.3/38.6), and
report serves CI when no browser is wanted.
                                                              strict agent-and-step (28.8/32.1 vs 21.7/23.9). The
   The Error Hub turns incidents into shared
                                                              joint gain carries to qwen3.6-27b (strict 38.0 vs
knowledge. A trajectory, its report, and artifacts
                                                              36.4). The benefit is model-dependent: on the
are packed into a bundle whose scrubber, by de-
                                                              hosted backbones of Appendix C a single global
fault, strips event inputs wholesale — the fields
                                                              reading is already stronger and adjudication does
carrying prompts and tool arguments — and ap-
                                                              not improve it, motivating per-model routing rather
plies known-pattern credential and PII redaction
                                                              than invoking the multi-call method uncondition-
to every remaining string; because pattern redac-
                                                              ally. Swapping the structure-aware reading for a
tion cannot guarantee removal of arbitrary sensitive
                                                              second global searcher costs 4.8 strict points on
content, sharing stays opt-in and bundles should be
                                                              gpt-5.4-mini (ablation, Appendix C).
reviewed before publication. Bundles are written
to a local directory, a private Git remote, or a public       Where the multi-turn agent pays off. Figure 3
dataset, doing double duty as a CI fixture and an             breaks the same run down by trace length: the mar-
entry in a cross-team corpus. That corpus is also             gin concentrates on traces longer than 40 events,
AgentDebugX’s long-term memory: DeepDebug                     the regime the structure-guided turn and cross-
can retrieve similar past cases to seed its hypotheses        examination target. Only 26 traces fall in this range,
```

<!-- page 6 -->

```
All-at-Once          DeepDebug                        Method                    Rec.    L1    L2     L3     All
                            Responsible agent             Agent + exact step             Vanilla qwen3.5-9b         —     77.4 48.8 34.6 55.8
                  75              74 74
                                                                                                                          81.1
   Accuracy (%)

                            54                                                              + CRITIC            4/73             51.2   34.6   58.2
                  50   46                        46                                         + AutoManual        5/73      79.2   53.5   34.6   58.8
                                           31                34
                                                        26        22 22                     + Reflexion         6/73      77.4   55.8   34.6   59.4
                  25
                                                                               8            + DeepDebug (ours) 13/73      81.1   61.6   34.6   63.6
                                                                          0
                   0
                          10 11 40      >40                10 11 40      >40
                       (n=131) (n=27) (n=26)            (n=131) (n=27) (n=26)        Table 3: End-to-end recovery on GAIA validation (165
                                                                                     tasks; official scorer). “Rec.” denotes the number of
Figure 3: Who&When accuracy by trace length                                          repaired cases among the 73 vanilla-failed trajectories.
(n=184; qwen3.5-9b). Left: responsible-agent ac-                                     Accuracy (%) is reported by difficulty level and overall
curacy (who). Right: strict joint accuracy requiring                                 after a single rerun.
both the responsible agent and the exact mistake step
(who+when) to be correct.
                                                                                     tion is cheaper than the call count suggests: on a
   Method                         Agent      Step Step A+S A+S                       25-trace stratified Who&When sample, one whole-
                                            (exact) (±1) (exact) (±1)
                                                                                     trace pass averages 8.1K tokens against DeepDe-
   Rule heuristic                  14.1           1.6     6.5       1.6        2.7   bug’s 12.8K (1.6×; its later turns read focused win-
   All-at-Once                     47.8          22.3    35.3      21.7       23.9
   Step-by-Step                    41.8          18.5    38.0      17.9       19.6   dows), so escalating only ambiguous cases keeps
   Binary-Search                   41.8          17.4    38.6      17.4       20.1   expected cost near a single pass; every attributor
   DeepDebug                       56.0          28.8    44.0      28.8       32.1   returns ranked hypotheses with provenance rather
                                                                                     than one authoritative blame claim.
Table 2: Failure attribution on the full Who&When
benchmark (n=184; qwen3.5-9b). “Agent” measures                                          Takeaway. Across both experiments, DeepDebug’s
                                                                                         multi-turn diagnosis delivers state-of-the-art attribution
responsible-agent accuracy (who); “Step” measures                                        on Who&When (28.8% strict vs 21.7% for the best single
mistake-step localization (when) under exact and ±1                                      strategy) and turns those diagnoses into 2–3× more re-
criteria; “A+S” requires both agent and step to be cor-                                  paired GAIA failures than decoupled self-correction (+7.9
rect.                                                                                    points), at only 1.6× the tokens of a single pass.


so we treat it as descriptive evidence.                                              5      Use Cases and Applications
End-to-end recovery on GAIA. Localization
                                                                                     AgentDebugX supports a range of debugging work-
is only useful if it changes an outcome, so we
                                                                                     flows. A typical session begins by capturing or
close the loop. A vanilla qwen3.5-9b Open-Deep-
                                                                                     importing a failed execution. DeepDebug then lo-
Research agent solves 55.8% of GAIA validation
                                                                                     calizes the responsible step, explains the root cause,
and fails 73 tasks; we diagnose each failure and
                                                                                     and proposes a repair, which can be reviewed be-
rerun it once. AgentDebugX’s native path phrases
                                                                                     fore a policy-controlled rerun. The resulting tra-
DeepDebug’s own localized fix directly into the
                                                                                     jectory is retained alongside the original and can
retry; Reflexion, CRITIC, and AutoManual run
                                                                                     optionally be stored in the Error Hub as reusable
as decoupled baselines: same failed-task context
                                                                                     debugging memory. This workflow supports inter-
plus a generic judge-produced failure summary,
                                                                                     active debugging, CI regression testing, incident
but not DeepDebug’s localization, evidence, or
                                                                                     response, and self-debugging agents.
authored fix. Under this shared subset, DeepDe-
bug’s recovery produces more than double the one-
rerun repairs of the decoupled baselines (Table 3),                                  6      Conclusion
with the largest gain on Level-2 multi-hop tasks
                                                                                     In this work, we presented AgentDebugX, a closed-
(48.8 → 61.6) — evidence its localized, evidence-
                                                                                     loop debugging framework that connects failure
backed fix is useful, though the experiment evalu-
                                                                                     detection, root-cause attribution, recovery, and re-
ates the full recipe rather than isolating attribution
                                                                                     run for LLM agents. Its core method, DeepDebug,
alone.
                                                                                     demonstrates that improving fault attribution can
Cost-aware selection. Every backend declares                                         translate into measurable gains in downstream re-
its inference cost (free rules; one call for All-at-                                 covery. We hope AgentDebugX provides a practi-
Once and the judge; O(log N )/O(N ) searches; ∼ 5                                    cal foundation for debugging increasingly capable
calls for DeepDebug), letting deployments trade                                      LLM agents and facilitates future research on reli-
model calls for localization accuracy. The escala-                                   able agent development.
```
