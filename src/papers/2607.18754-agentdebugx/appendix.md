---
source: 2607.18754-agentdebugx.pdf
part: appendix
converted: 2026-11-14
converter: pdftotext-layout
---

# AgentDebugX: Closed-Loop Agent Failure Attribution and Recovery · 附录

<!-- page 9 -->

```
A    System and Prompt Details                             DeepDebug Refine — System Prompt
                                                           You are AgentDebugX-DeepDebug writing the final,
                                                           human-readable diagnosis. The decisive ROOT-CAUSE
                                                           step has ALREADY been localized for you -- do NOT
                                                           second-guess or move it. Using the step and its
                                                           surrounding context, write: a one-or-two sentence
                                                           diagnosis of WHY that step caused the failure;
                                                           the concrete evidence (short quoted snippets from
                                                           the shown steps); and ONE concrete, actionable
                                                           fix.
                                                           Respond ONLY with JSON: {"summary": "<1-2
                                                           sentences>", "evidence": ["<short quoted
                                                           snippet>", ...], "suggestion": "<one fix>"}


Trace schema. Each run is an AgentTrajectory              Example diagnostic report. The abridged report
of AgentEvents (type, agent, module, step in-             below is DeepDebug’s actual output on a GAIA
dex, parent, timestamp, inputs/outputs, error, du-        validation task the vanilla agent failed (a statistics
ration, metadata, artifacts). Artifacts can hold          question over 1,002 papers with average p-value
text, images, audio, UI state, files, or environment      0.04); the agent had assumed p-values were uni-
snapshots, and the same events project to Open-           formly distributed to estimate the number of incor-
Telemetry GenAI spans (invoke_agent, chat,                rect papers. Fed verbatim as the retry directive, this
execute_tool, handoff). The diagnosis layers              diagnosis led the rerun to the correct answer (41),
are driven by compact, JSON-constrained prompts;          one of the 13/73 recoveries in Table 3.
we reproduce the most load-bearing ones below              DeepDebug report (GAIA task 04a04a9b,
(the full prompt library ships in the repository), fol-    abridged)
lowed by a complete diagnostic report produced
                                                           { "trace_id": "04a04a9b-...",
during the GAIA experiment.                                  "root_cause_agent": "print",
                                                             "root_cause_step_index": 9,
 LLM Judge — System Prompt (abridged)                        "findings": [{
                                                               "failure_mode": "attribution.root_cause",
 You are AgentDebugX-Judge. Given the goal, the                "step_index": 9, "confidence": 0.6,
 ALLOWED failure-mode codes, and one run's events,             "evidence": [
 label each failed step with ONE allowed code. Be                "# Assuming uniform distribution
 conservative; return an empty list if no failure.                  [0, 2*average_p_value]",
 Output ONLY JSON, no prose/fences; cap findings at              "proportion_incorrect = (2*average_p_value
 {max_findings}; evidence < 120 chars; never emit                   - threshold) / (2*average_p_value)"],
 newlines inside strings; close the JSON completely.           "suggestion": "Calculate the number of
 Schema: {"findings":[{"event_id","step_index",                  incorrect papers using ... the direct
 "agent_name","failure_mode_id","confidence",                    definition of the p-value as the Type I
 "evidence":[...]}], "summary":"..."}                            error rate under the null hypothesis:
                                                                 1002 * 0.04 = 40.08, rounding up to 41."
                                                             }],
 Whole-Trace Localizer — System Prompt                       "summary": "The model incorrectly assumed a
                                                               uniform distribution of p-values over
 (abridged)                                                    [0, 0.08] to calculate the proportion of
                                                               incorrect papers -- a mathematically
 You are an AI assistant tasked with analyzing                 arbitrary assumption not supported by the
 agent conversation history when solving a real                problem statement.",
 world problem.                                              "metadata": { "analyzer": "DeepDebugAnalyzer",
 Respond ONLY with a JSON object matching this                 "backend": "aao_moe", "memory_used": false }}
 schema (no prose, no markdown):
 { "span_id": "<event_id or null>",
   "step_index": <int or null>,                           B   Deployment Requirements
   "agent_name": "<agent_name or null>",
   "confidence": <float 0..1>,
   "rationale": "<one or two sentences>",                 The design follows five requirements from produc-
   "evidence": ["<short quoted evidence>", ...] }
 If the trajectory does not appear to have failed,
                                                          tion agent operations: low-friction capture (a con-
 return all fields as null.                               text manager, callbacks, or importers); a portable
                                                          representation with an OpenTelemetry GenAI ex-
 Cross-Examination (disagreement arbitra-                 port path (OpenTelemetry, 2026); typed diagnoses
 tion)                                                    (root cause, evidence, confidence, fix); local-first
 System: A run FAILED. Two candidate error steps          storage with explicit scrubbing before sharing; and
 are shown with their context. Which ONE is the
 decisive critical error step (the one whose              cost-aware analysis, where deterministic triage is
 correction would most likely have averted the
 failure)?                                                free and LLM depth is opt-in.
 Respond ONLY with JSON: {"step": <int, one of
 the two>}
                                                          C    Evaluation Protocol
 User: Goal: <task goal>
 Correct answer: <reference, when available>
 CANDIDATE A = step <i>: <+-1-step context>
                                                          Benchmarks. Who&When (Zhang et al., 2025) is
 CANDIDATE B = step <j>: <+-1-step context>               used in full (n=184: 126 algorithm-generated, 58
 Which is the critical error step, <i> or <j>?
                                                          hand-crafted), each trace annotated with the gold
```

<!-- page 10 -->

```
responsible agent and mistake step. GAIA (Mialon          D    Implementation
et al., 2024) validation (165 tasks across three diffi-
                                                          AgentDebugX is a dependency-light, MIT-licensed
culty levels) is used for end-to-end recovery, scored
                                                          Python package: pip install agentdebugx, im-
by the official question scorer.
                                                          ported as agentdebug. The public API centers on
                                                          AgentDebug, TraceSession, AgentTrajectory,
Attribution        protocol. Following        the
                                                          FailureFinding, and DiagnosticReport; adop-
Who&When “with ground truth” setting, ev-
                                                          tion is one context manager:
ery method receives the task’s reference answer as
context; none sees the gold agent or step. Decod-              from agentdebug import AgentDebug, EventType
ing is at temperature 0 with model-side thinking               dbg = AgentDebug()
                                                               with dbg.trace(goal="Book flight",
disabled; completions are capped at 4,096 tokens                              framework="my-agent") as t:
(512 for arbitration). Agent names are normalized                  t.record(EventType.PLAN, agent_name=
before comparison, and step match is exact index                     "planner", output="Search fares")
                                                                   t.record(EventType.TOOL_RESULT,
equality. We report responsible-agent accuracy,                      agent_name="browser", step_index=3,
exact and ±1 step-localization accuracy, and the                     error="Checkout timeout")
                                                                   report = t.analyze()
joint agent-and-step (A+S) metrics. Backbones
span open-weight (qwen3.5-9b, qwen3.6-27b)                   Traces persist to append-only JSONL or SQLite.
and hosted (gpt-5.4-mini, gemini-3.5-flash)               Three capture surfaces emit the same schema: run-
models, all served through an OpenAI-compatible           time adapters (raw ReAct, LangChain/LangGraph,
endpoint.                                                 CrewAI, OpenAI Agents SDK, OpenTelemetry
                                                          GenAI), offline importers (message lists, conversa-
GAIA recovery protocol. A vanilla Open-Deep-              tions, event lists, WebShop pages, OpenAI Agents
Research agent (qwen3.5-9b policy, Gemini-2.5-            spans, CrewAI events, OpenClaw sessions), and
flash search) is run once over all 165 validation         host integrations (a Claude Code skill and a CLI
tasks, yielding a 73-task failure subset. Each failed     skill contract for tool-using agents), so detection,
trajectory is converted to an AgentTrajectory,            attribution, and recovery are source-independent.
diagnosed by the LLM judge and, for the native            The CLI exposes the workflow as ingest /
path, DeepDebug. Recovery then reruns only the            diagnose / inspect / act, with serve for the
73 failed tasks once, under one of four strategies:       console.
AgentDebugX’s native DeepDebug directive, or
the decoupled Reflexion / CRITIC / AutoManual             E   Limitations
baselines (which see a generic judge summary, not
DeepDebug’s localized diagnosis). To keep the             Our evaluation covers automatic attribution and
comparison clean, the diagnostic memory and Er-           recovery, not developer debugging time or con-
ror Hub are empty during evaluation; both are opt-        sole usability. Who&When uses the benchmark’s
in for real deployments. Reruns use temperature 0,        reference-answer protocol, and DeepDebug’s gains
a fixed step budget, and the same search and tool         vary by model, so its extra calls are not uniformly
stack as the baseline. “Rec.” counts repaired tasks       beneficial. The GAIA experiment evaluates one
over the 73; “All” projects corrected tasks over the      policy model on a fixed failed subset and compares
full 165.                                                 complete retry recipes; it neither isolates attribu-
                                                          tion’s effect alone nor is a blind single-shot score.
Localizer design ablation. DeepDebug’s turn               Error Hub retrieval and taxonomy induction are
design was chosen by measurement on a strati-             implemented but not yet evaluated, and induction
fied 42-trace Who&When sample: replacing the              requires human acceptance. The scrubber strips
structure-guided turn with a second global search         event inputs and redacts known credential/PII pat-
drops strict accuracy from 0.310 to 0.262 on              terns but not arbitrary content; recovery execution
gpt-5.4-mini, while the shipped pairing lifts             stays gated on human approval.
agent accuracy to 0.524 vs 0.429 for one reading;
on gemini-3.5-flash a single reading is already
strongest — adjudication pays on the evaluated
open-weight backbones but not on the hosted ones
— a model-dependent effect.
```
