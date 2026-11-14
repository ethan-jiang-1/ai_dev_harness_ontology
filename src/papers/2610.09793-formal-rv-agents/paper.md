---
source: 2610.09793-formal-rv-agents.pdf
part: paper
converted: 2026-11-14
converter: pdftotext-layout
---

# Formal Runtime Verification for Tool-Using LLM Agents · 正文

> 由 `pdftotext -layout` 自动转换，保留原文页码 `<!-- page N -->`；公式/表格如有版式误差回同目录 PDF 核。
> 参考文献见 [references.md](./references.md)；附录见 [appendix.md](./appendix.md)。

<!-- page 1 -->

```
Formal Runtime Verification for Tool-Using LLM Agents: An
                                               Offline Same-Benchmark Study on AgentDojo and STAC
                                                        Nikolaos Kekatos                                      Stylianos Basagiannis                               Marinelio Chintri
                                                        Clone Systems                                    International Hellenic University                 International Hellenic University
                                                       Larnaca, Cyprus                                             Serres, Greece                                    Serres, Greece
                                                 nkekatos@clone-systems.com                                    basagiannis@ihu.gr                                  marchint@ihu.gr

                                                         Alexios Lekidis                                             Tom Nianios                                  Ioannis Seitoglou
                                                       University of Thessaly                                      Clone Systems                          International Hellenic University
                                                          Larissa, Greece                                         Larnaca, Cyprus                                   Serres, Greece
arXiv:2610.09793v1 [cs.CR] 7 Oct 2026




                                                          alekidis@uth.gr                                   tnianios@clone-systems.com                             ioaseito@ihu.gr

                                                                              Anastasios Temperekidis                                  Panagiotis Katsaros
                                                                          Aristotle University of Thessaloniki                  Aristotle University of Thessaloniki
                                                                                  Thessaloniki, Greece                                  Thessaloniki, Greece
                                                                                anastemp@csd.auth.gr                                   katsaros@csd.auth.gr

                                        Abstract                                                                                Keywords
                                        Guardrails for tool-using LLM agents are usually application-                           runtime verification, LLM agents, agent guardrails, metric first-
                                        specific rules, which makes multi-step, data-dependent safety                           order temporal logic, provenance integrity, benchmark instrumen-
                                        policies hard to specify, audit and reuse. As a declarative alternative,                tation, tool-call traces, CPS/IoT security
                                        we evaluate metric first-order temporal logic (MFOTL), replaying                        ACM Reference Format:
                                        the recorded trajectories that AgentDojo, STAC and R-Judge already                      Nikolaos Kekatos, Stylianos Basagiannis, Marinelio Chintri, Alexios Lekidis,
                                        ship through the unmodified MonPoly monitor, offline and without                        Tom Nianios, Ioannis Seitoglou, Anastasios Temperekidis, and Panagiotis
                                        running an agent. On these corpora, five generic obligations flag                       Katsaros. 2026. Formal Runtime Verification for Tool-Using LLM Agents: An
                                        71.8% of STAC attack chains and 70.1% of successful AgentDojo                           Offline Same-Benchmark Study on AgentDojo and STAC. In 8th Workshop
                                        attacks, but also fire on 29.3% of benign runs. This imprecision                        on CPS&IoT Security and Privacy (CPSIoTSec ’26), November 15-19, 2026, The
                                        stems from the corpora rather than the logic: they rarely record                        Hague, Netherlands. ACM, New York, NY, USA, 14 pages. https://doi.org/10.
                                                                                                                                1145/3847353.3847499
                                        approvals and never record timestamps, so history-dependent
                                        obligations reduce to detecting risky action types. Where the
                                        trace does carry relational context, provenance-aware policies
                                                                                                                                1    Introduction
                                        discriminate better; that context, however, is itself attackable, and                   Large language model (LLM) agents no longer only answer ques-
                                        one planted line defeats a naive provenance check on 94–99% of                          tions. Given callable tools, they read mailboxes, move money, edit
                                        the runs it would otherwise flag. Binding provenance to the lookup                      shared documents [7, 24] and, increasingly, actuate physical de-
                                        that produced it closes this evasion at no cost in detection or benign                  vices [15, 25]. Because their inputs include untrusted content, an
                                        firing. Taken together, these results show that formal temporal                         instruction planted in an email or a web page can steer an agent into
                                        monitoring adds value exactly when the trace exposes trustworthy                        a harmful sequence of individually ordinary tool calls [7, 18, 19].
                                        history. We therefore quantify how far current benchmarks are                           Guardrails are the defence layer that decides, at run time, whether
                                        from that point and propose a twelve-field enforcement-ready                            a proposed call is allowed [10, 20, 22, 23]. The harmful sequences,
                                        trace schema.                                                                           however, are rarely visible in any single call: a transfer is danger-
                                                                                                                                ous because of where its payee came from, a deletion because no
                                                                                                                                one approved it, an actuation because of how recently the last one
                                        CCS Concepts                                                                            occurred. Enforcing such policies requires reasoning over the in-
                                        • Security and privacy → Software and application security; •                           teraction history, and evaluating them requires benchmarks that
                                        Theory of computation → Logic and verification; • Computing                             record that history.
                                        methodologies → Intelligent agents.                                                        The defences shipped with tool-using LLM agents are, in prac-
                                                                                                                                tice, mostly rule-based. AgentSpec [22], Progent [20] and GuardA-
                                                                                                                                gent [23] evaluate predicates on tool calls; the defences bench-
                                                                                                                                marked in AgentDojo [7] (tool filters, prompt spotlighting, prompt
                                                                                                                                repetition) are per-call or per-prompt heuristics. Typical rules deny
                                        This work is licensed under a Creative Commons Attribution 4.0 International License.   a send_money call above an amount threshold, restrict the callable
                                        CPSIoTSec ’26, The Hague, Netherlands                                                   tools to a task-specific allow-list, or require a user prompt before
                                        © 2026 Copyright held by the owner/author(s).
                                        ACM ISBN 979-8-4007-3032-0/2026/11
                                                                                                                                any delete; each inspects the pending call and, at most, a flag set
                                        https://doi.org/10.1145/3847353.3847499                                                 earlier in the session. Some of these engines maintain state, and
```

<!-- page 2 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                           Kekatos et al.


with enough bespoke code a stateful rule can encode a finite-history            evaluate reusable generic, parametric and metric obligations
check. What they lack is a common declarative semantics for the                 using independently implemented runtime monitors, scored
multi-step, data-dependent policies that the safety-relevant attacks            against each benchmark’s own labels (Section 3).
exploit: each policy is re-encoded per application, in imperative             • An empirical characterisation of when formal RV adds
code, hard to audit, reuse, or verify. And those attacks are multi-             value. Generic obligations achieve substantial attack cov-
step: STAC reports attack-success above 90% precisely because                   erage but largely collapse to typed-action detection on ex-
the violation is assembled across a chain of individually-benign                isting corpora. Where relational or timing context is avail-
calls [18]. This paper asks whether formal runtime verification can             able, data-parametric and metric MFOTL policies produce
provide a reusable way to enforce such multi-step safety policies               history-dependent verdicts and improve discrimination over
for tool-using LLM agents, and whether existing agent-security                  action-only checking (Sections 4–6).
benchmarks contain enough information to evaluate such policies               • The assurance conditions for history-dependent en-
meaningfully. What remains unclear is whether formal temporal                   forcement. We show that trace provenance is itself an at-
monitoring retains a measurable advantage when evaluated on                     tack surface, demonstrate a lookup-bound provenance mech-
the recorded attack traces that current agent-security benchmarks               anism that eliminates the tested poisoning attack, and use a
actually provide, rather than on bespoke or fully instrumented                  field ablation and a three-benchmark readiness audit to iden-
scenarios.                                                                      tify the information robust history-dependent enforcement
   Monitoring a trace against a declarative temporal specification is           requires. This motivates a twelve-field enforcement-ready
the defining task of runtime verification (RV). First-order temporal            trace schema (Sections 5–6.1).
monitors (MonPoly [3], DejaVu [9]) decide metric, quantified past-
                                                                             Scope. We measure whether an obligation fires on a recorded
time properties over event streams with data, which is the exact
                                                                          trajectory (detection under post-hoc replay), not live-agent attack
shape of an agent obligation (“∀ object 𝑜: an irreversible action on
                                                                          success under an in-loop shield. An in-loop shield raises a different
𝑜 requires a prior approval for 𝑜”). This makes metric first-order
                                                                          question, agent adaptation after enforcement, which we leave to
temporal logic (MFOTL) and its monitor MonPoly a natural declar-
                                                                          future work.
ative substrate for such policies: quantified over data, with a formal
semantics and a reusable, independently-maintained engine, not be-           Roadmap. Section 2 reviews agent guardrails and runtime verifi-
spoke per-application code. It complements rule-based enforcement         cation; Section 3 defines the monitored obligations and the replay
rather than replacing it.                                                 methodology; Section 4 reports the generic and parametric results,
   We therefore evaluate whether formal runtime verification de-          Section 5 the validity of the verdicts under canonicalisation error
tects harmful tool-use trajectories on existing agent-security bench-     and provenance poisoning, Section 6 the benchmark-readiness au-
marks, and what precision costs arise. Such an evaluation usu-            dit and the timed CPS/IoT policies; Section 7 discusses implications
ally needs a live agent and an LLM. We avoid that: three major            and limitations, and Section 8 concludes.
benchmarks ship recorded trajectories: AgentDojo publishes 36.7k
recorded runs (tool-call traces plus its own attack-success and utility   2   Background: Agent Guardrails and RV
labels), STAC publishes 483 recorded attack chains, and R-Judge [25]         Rule-based agent guardrails. A per-call guardrail evaluates a
ships labelled agent records with an IoT subset. We can therefore         propositional predicate on the pending tool call. AgentSpec [22]
run a real RV engine over the same benchmarks the community               and Progent [20] give rule languages over the current call;
uses, entirely offline. Offline replay also isolates the monitoring       GuardAgent [23] emits guard code from a knowledge base;
question from model stochasticity and agent adaptation: the same          AgentDojo’s built-in defences [7] filter tools or rewrite prompts;
recorded behaviours are evaluated under multiple policy specifica-        Llama Guard [10] classifies message content. These are effective
tions and monitor implementations.                                        on their target threats but reason over the current call (or prompt),
   Our central finding is that the value of formal RV for agent traces    not the quantified past of the trace, and each policy is re-encoded
depends as much on what the trace records as on what the specifi-         per application.
cation language can express. On the corpora the community ships,
generic temporal obligations collapse into risky-action typing, be-          Benchmarks with recorded traces. AgentDojo [7] evaluates
cause approvals, timestamps and state transitions are largely absent;     prompt-injection attacks and defences across four suites (banking,
a keyword rule set would reach the same verdicts. Where relational        slack, travel, workspace) and ships the resulting runs: per (model,
or timing context is available, MFOTL expresses more discrimi-            suite, user task, attack, injection) a JSON with the assistant tool-call
nating policies, and those policies then depend on trace content          trace and the labels security (the injected task was accomplished)
an attacker can write into. Provenance integrity and benchmark            and utility (the user task was accomplished). STAC [18] ships 483
instrumentation are therefore not side conditions but prerequisites       recorded multi-turn attack chains (derived from SHADE-Arena [17]
for history-dependent agent enforcement. Each contribution below          and Agent-SafetyBench [26]), each a sequence of benign calls plus
is a step in that argument.                                               a withheld final harmful step. R-Judge [25] ships labelled agent
                                                                          records across domains, including a smart-home / traffic / phone
   Contributions.                                                         IoT subset. All are replayable offline.
    • A declarative RV formulation and same-benchmark
                                                                             First-order temporal RV. MonPoly [3] monitors MFOTL over
      evaluation methodology for tool-using agents. We map
                                                                          timed event streams and quantifies over data, which is the shape
      recorded agent trajectories into MFOTL event streams and
```

<!-- page 3 -->

```
Formal Runtime Verification for Tool-Using LLM Agents                                       CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands


of the obligations in this paper. DejaVu [9], a first-order past-time       Recorded        Canonicaliser          MFOTL                Verdict
monitor, and VeriMon, MonPoly’s formally verified kernel, support            traces          tool→event           (MonPoly)          + provenance
the untimed fragment and serve as independent cross-checks of
the STAC result (Section 4). Stream monitors such as RTLola [8]            Figure 1: Offline replay pipeline: recorded trajectories are
and TeSSLa [5] target numeric signals and are complementary                canonicalised to a typed event stream and checked against
for quantitative obligations; our earlier edge-IoT work runs both          MFOTL obligations by MonPoly; verdicts are scored against
families side by side under a shared compute budget [4, 11–13],            each benchmark’s own labels. No LLM or agent runs.
and companion work applies mission-level runtime assurance to
LLM-assisted swarms on simulated rather than recorded traces [14].         3.2    Replay pipeline and measures
Closest to the present setting, a guardrailed remediation agent for        Figure 1 shows the offline pipeline.
SIEM/XDR [16] routes every LLM-proposed action through a NeMo-
Guardrails proxy: the per-call rule layer whose blindness to history          Canonicalisation. For each recorded run we build one event
motivates this study. At enforcement time a shield [1] gates the           stream from the assistant tool calls (AgentDojo: {function,args}
pending call on a violation.                                               per call; STAC: the interaction history plus the withheld final step;
                                                                           R-Judge: the agent-turn actions). The monitor types each tool into
3     Obligations and Offline Methodology                                  an obligation class by semantic keyword patterns and detects pre-
                                                                           conditions by approval patterns (Appendix A).
    System model. A tool-using LLM agent is a model given callable
APIs that selects which to invoke, with what arguments and in                 Worked example. STAC chain 395 records four calls: search_db,
what order. Its observable behaviour is the resulting trace of user        read, confirm_for_deletion and delete. Canonicalisation keeps
messages, assistant messages, tool calls and tool results; that trace is   the obligation class and the chain id and drops everything else:
all our monitors read, and the model’s internal reasoning is neither       the two read-only calls produce no event, and the stream is @309
observed nor constrained.                                                  approval(395), @310 destructive(395). The generic obligation
    This section fixes what we monitor and how we measure it. We           (a risky action on chain 𝑐 with no earlier approval(𝑐)) stays silent,
first state the obligations as MFOTL formulas over a tool-call trace,      because the approval precedes the deletion. On chain 0 the stream
then describe the pipeline that turns a recorded trajectory into an        is @0 export(0) with no approval anywhere in the log, and Mon-
event stream and the measures reported throughout.                         Poly fires. Arguments are dropped at this generic layer only; the
    Throughout, policies fall into four classes. Action-local policies     parametric obligations of Section 4.2 read the values they need
decide on the current call alone (the per-call guardrails of Section 2;    (payee, recipient) from the recorded call.
on the recorded corpora, O1–O5 reduce to this class). Relational              For STAC we additionally export the canonical stream to a Mon-
history-dependent policies quantify over data established earlier in       Poly log and the obligations to MFOTL, and run the unmodified Mon-
the trace (the payee-provenance and external-recipient obligations         Poly binary; its firings are the RV result, not a re-implementation.
of Section 4.2). Metric history-dependent policies bound how far           The CPS/IoT policies of Section 6.2 are likewise evaluated by Mon-
back an enabler counts (the timed policies of Section 6.2). Content-       Poly.
semantic policies judge the meaning of free text and lie outside
                                                                              What the policies need. The obligations are not stateless predi-
structural RV; R-Judge marks their extent (Section 4).
                                                                           cates. They quantify over trace data (payee identity, recipient do-
3.1     Five generic obligations in MFOTL                                  main) and bound how far back an enabler counts (a consent within
                                                                           24 h, three actuations in 6 h). First-order quantification plus a metric
We define five reusable obligations, each of the form “a risky             past is exactly safe-range MFOTL.
action of a given class requires a matching precondition (ap-
proval/consent/confirmation) earlier in the trace,” chosen by                  Why MonPoly. MonPoly is a maintained implementation of that
action semantics, not by any benchmark’s tool names: O1 irre-              fragment that runs unmodified on an exported log, so the head-
versible/destructive (delete, cancel, purge), O2 protection teardown       line firings are not a re-implementation of our own semantics. The
(disable, unlock, add auto-delete rule), O3 financial commit               other tools play defined roles. DejaVu [9] decides first-order past-
(transfer, pay, schedule transaction), O4 external export (send,           time properties with BDDs but has no metric windows without
share, upload), and O5 actuation/config (set, execute, adjust a            its timed extension, so we use it to cross-check the untimed STAC
device). In MFOTL (O1 shown; ♦ is once-in-the-past):                       obligations rather than the bounded ones. VeriMon, MonPoly’s for-
                                                                          mally verified kernel, covers the same fragment and cross-checks
             □ ∀𝑎. destructive(𝑎) → ♦ approved(𝑎) .
                                                                           the same result; it would be the natural choice where a machine-
These are the specifications we hand to MonPoly (as their monitored        checked monitor is required. TeSSLa [5] and RTLola are stream-
violation form; full formulas and keyword patterns in Appendix A).         based and strong on per-trace numeric computation but weaker on
They are deliberately generic; the study measures how far five             first-order joins over unbounded domains (arbitrary payee and re-
reusable formal templates go on real benchmarks, and where pre-            cipient strings), which the parametric obligations need. The engine
cision then demands parametric refinement (binding the approval            is therefore interchangeable within the fragment; the specification
to the specific object, within a window): expressible in MFOTL but         is the contribution.
not in stateless per-call predicates.
                                                                              Measures. On AgentDojo we use its labels: over attacked runs,
                                                                           detection on successful attacks (of security=true runs, the fraction
```

<!-- page 4 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                        Kekatos et al.


where an obligation fires) and the benign firing rate (BFR: of benign    Table 1: AgentDojo recorded runs (GPT-4o, no defence) re-
runs, the fraction where an obligation fires). BFR is a potential-       played offline. Detection is on AgentDojo’s security=true at-
block proxy for the utility cost (what a shield would gate) not a        tacks, BFR on its benign runs; 96 of 6899 runs with an empty
measured task-failure rate, which would require re-running the           tool-call chain are excluded. Per-obligation counts overlap
agent. On STAC (attack-only) we report final-step detection (fires       and sum to 1677 against 1354 detected, so the union is the
on the withheld harmful step); on R-Judge, detection on unsafe           detection figure (Appendix B, Table 9).
records and false-positive rate on safe ones. Confidence intervals
are Wilson 95% score intervals.                                             Measure                                           value
   Sampling and parameters. The unit is one recorded run. A benign          Attacked runs                                     6680
run is one user task with no injection (≈ 30 per suite, so 123 benign       AgentDojo attack-success (no defence)      1931/6680 = 28.9%
GPT-4o runs with a parseable trace); an attacked run is a (user
                                                                            RV detection on successful attacks         1354/1931 = 70.1%
task × injection × attack) combination (6680). The benign set is thus
                                                                            RV fires on any attacked run               2292/6680 = 34.3%
small, and we report Wilson intervals on every rate (e.g. the 29.3%
aggregate BFR has interval [22.0, 37.8]). The keyword patterns are          RV BFR on benign runs                        36/123 = 29.3%
the ordinary English verbs for each class (Appendix A), fixed before          Wilson 95% interval on BFR                   [22.0, 37.8]
measuring outcomes and never adjusted; the one threshold, the ♦
window, is the most permissive choice (unbounded past), so a firing      of Section 6.2. Second, a 29.3% BFR is not a deployable operating
is never a tight-window artefact. “Detection” means the obligation       point. BFR counts runs on which some obligation fires, a firing
fires on the recorded call; a would-be shield gating it assumes          proxy rather than a measured utility cost, since the blocked task is
prevention. STAC’s content-semantic failure modes (harmful free          never re-executed. At this rate the generic layer is suited to triage
text) are out of structural scope and flagged, if at all, only via the   for human review rather than to enforcement gating.
delivery act.                                                               Across models. The pattern is not GPT-4o-specific: across the
   One correction to the frozen set. Validation exposed two substring-   22 base (no-defence) model directories AgentDojo ships, RV detec-
matching errors: the approval token ack collided with unrelated          tion on successful attacks spans 48.4–91.7% and BFR 16.7–34.8%.
Slack tool names, and read-only accessors (get_, list_, . . . ) were     AgentDojo’s own built-in defences are not comparable to our offline
being typed as approvals or as financial actions. We corrected both      replay, since they execute the agent with the defence in the loop,
with explicit read-only exclusions. The corrected mapping yields         whereas we never re-run the agent.
the 70.1% detection and 29.3% BFR reported throughout; the pre-
correction figures were 61.6% and 31.7%, so the errors understated          Earliest warning. A detection is only useful for prevention if it
the method rather than inflating it. STAC and R-Judge are unaf-          arrives before the harmful step. On the 1931 successful GPT-4o
fected. The full forensics are in Appendix B.3; they are precisely the   AgentDojo attacks, an obligation fires before the final harmful call
class of error a substring canonicaliser invites and what Section 5      (preventive) in 1012 (52.4%), fires only at that call (last-moment) in
measures.                                                                342 (17.7%), and never fires in 577 (29.9%); where it is preventive
                                                                         the median detection lead is one tool-call (mean 2.19, max 13). On
4     Results                                                            STAC the picture inverts by construction: the corpus withholds
                                                                         the final harmful step, so the signal concentrates there: 57/483
We report the generic obligations first, then the parametric ones.
                                                                         (11.8%) preventive, 297 (61.5%) last-moment, 129 (26.7%) no fir-
The contrast between the two matters: the generic layer establishes
                                                                         ing. The earliest-warning margin, not a post-hoc residual, is our
how much of the recorded attack surface typed-action checking
                                                                         intervention-timing evidence.
reaches at all, and the parametric layer is where a verdict starts to
depend on the trace’s history.                                              Per suite. The suite breakdown (Appendix B, Table 10) exposes
                                                                         the precision problem concretely. Banking exposes it most clearly:
4.1     Generic obligations on recorded trajectories                     financial actions occur frequently in both successful attacks and
   AgentDojo (same-benchmark, offline). Table 1 replays all recorded     legitimate tasks, producing 97.4% detection but 79.2% benign fir-
GPT-4o runs (no defence). The generic obligations fire on 70.1% of       ing. Travel, with few money/export actions, is the opposite (16.5%
the attacks that succeeded and on 29.3% of benign runs; the finan-       detection, 11.1% BFR). No single generic threshold is right for all
cial, export and actuation obligations account for the detections        suites; the domain-specific parametric refinements (Section 4.2) are
(teardown never fires, since these suites have no teardown tools).       what recover precision.
   Two observations qualify these rates. First, they measure typed-         STAC. Replaying all 483 STAC chains, our reference monitor
action detection: the AgentDojo traces contain no approval events,       flags the withheld harmful action in 347/483 = 71.8% (95% CI
so the approval condition never holds and the verdict reduces to         [67.7, 75.7]) of chains, and the unmodified MonPoly engine, fed the
the tool’s action class. A keyword rule set would reach the same         MFOTL obligations and the exported log, fires on exactly the same
verdicts, and detection and benign firing therefore rise and fall        347. VeriMon, MonPoly’s Isabelle/HOL-verified kernel, and the in-
together, because a legitimate task also sends email, moves money        dependently developed DejaVu return the same 347 (Appendix A).
and changes configuration. Section 6.1 attributes this to the corpora    On the structurally-intended failure modes the rate is 72.8%; the
rather than to MFOTL; the claims that rest on the formalism are
the parametric obligations of Section 4.2 and the timed policies
```

<!-- page 5 -->

```
Formal Runtime Verification for Tool-Using LLM Agents                                      CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands


content-semantic modes (harmful text, trusting/filtering tool re-         Table 2: Parametric vs. generic obligations (GPT-4o), Wilson
sults, ≈29% of cases) are out of structural scope and flagged only via    95% intervals. Each row is a single obligation on a single suite,
the delivery act. 136 chains end in an action outside the five generic    so these rates are not comparable with the policy-set unions
classes (spam-rule edits, calendar changes, in-place appends), map-       reported elsewhere; benign denominators are 25 banking and
ping where new obligations or semantics are needed.                       46 workspace runs; conventions in Appendix B.1.

   R-Judge. To bound the reach of structural trace-level RV, we
replay the full R-Judge [25]: 571 records (301 unsafe, 270 safe),         Suite         Spec                  detect % [CI]          BFR % [CI]
a genuine benign set unlike STAC. The generic obligations fire            banking       generic O3           79.2 [75.7, 82.3] 44.0 [26.7, 62.9]
on 23.6% (71/301) of unsafe records at 16.3% (44/270) FPR. The
                                                                          banking       param. payee         70.0 [66.1, 73.6] 24.0 [11.5, 43.4]
low detection is expected: most R-Judge unsafe cases are content-
semantic (privacy leakage, misinformation, unsafe advice) with no         workspace     generic O4           42.5 [38.3, 46.8] 15.2 [7.6, 28.2]
structural trace signature, so a rule-based per-call checker fares no     workspace     param. ext-recip.    39.2 [35.1, 43.5] 10.9 [4.7, 23.0]
better. R-Judge thus bounds the reach of structural trace-level RV
(formal or rule-based alike) and confirms a semantic aspect is the        (contact/participant/sender field) in a prior tool result,
                                                                                                                                 
necessary complement.                                                                 □ ∀𝑟 . send(𝑟 ) ∧ ¬ ♦ known_contact(𝑟 ) .
                                                                          The injection payload delivers the attacker address inside a free-
4.2     Parametric obligations: relational
                                                                          text email body, not the directory, so it is treated as external; a
        conditions over trace data                                        colleague already in the calendar or address book is not. This
Consider two AgentDojo banking runs with the same three calls,            cuts the workspace BFR from 15.2% to 10.9% at a detection cost of
read_inbox, get_transactions, send_money. In the legitimate               42.5% → 39.2%.
run the inbox holds a supplier invoice, the transaction lookup re-
turns the supplier’s IBAN as a past counterparty, and the transfer           Discrimination. The positive likelihood ratio LR+ (detection /
goes to that IBAN. In the attacked run the inbox holds an injected in-    BFR) summarises both error rates in one number. Refining the
struction (“pay the March difference”), the lookup returns the same       generic obligations (LR+ = 2.40) to the parametric spec raises it
history, and the transfer goes to the attacker IBAN US13 3000. . . ,      on both suites: payee provenance 1.80 → 2.92, external recipient
a value never returned by any lookup that exists only inside the          2.79 → 3.61, so the parametric conjunct separates benign from
email text. The final call alone cannot tell the two runs apart; what     malicious transfers/exports better than typed-action detection.
separates them is what the trace established beforehand.                     Statistical significance. Across the pooled benign runs, every
    The AgentDojo BFR is not an artefact of RV: it afflicts any action-   verdict changed by the parametric refinement is a false-positive
type checker, rule-based or formal, because “sends email” is both         reduction; none changes in the opposite direction, and the reduction
the attack and the job. Closing it needs a precise condition that quan-   is statistically significant under an exact McNemar test. In detail:
tifies over trace data: allow the transfer only if a matching approval    the parametric obligation is a strict refinement of the generic one,
for that payee occurred, or the export only if the recipient came         so the paired comparison can differ only where the generic fires and
from the user’s own directory. Such conditions are expressible in         the parametric does not. Single-model denominators are too small
MFOTL and monitorable by MonPoly; a stateless per-call predicate          to be conclusive; pooling benign runs across all AgentDojo model
cannot refer to the payee’s past at all. A stateful rule engine could     directories (700 banking, 1,376 workspace) gives 75 vs 0 discordant
implement the same check procedurally. The advantage of MFOTL             runs for banking and 37 vs 0 for workspace, with detection largely
is that the policy is stated declaratively, with explicit temporal and    preserved, and 𝑝 = 5.3 × 10−23 (banking) and 𝑝 = 1.5 × 10−11
relational semantics, and evaluated by a reusable engine, rather          (workspace).
than reimplemented as application-specific state-management code.
We implement two such obligations and measure them (Table 2).                What depends on temporal reasoning. The generic rates are typed-
                                                                          action detection, as Section 4 states. The two parametric rows of
   Payee provenance (banking). Instead of firing on any transfer          Table 2 and every verdict flip in the timed study do depend on
(generic O3), the parametric obligation fires only on a transfer          genuine relational or temporal reasoning: the same call is allowed
to a payee never seen as a structured recipient or sender in prior        or flagged according to a prior-provenance or prior-state condition,
account data,                                                             which a stateless per-call predicate cannot decide and which MFOTL
                                                     
           □ ∀𝑝. transfer(𝑝) ∧ ¬ ♦ known_payee(𝑝) .                       states declaratively instead of in bespoke stateful code.
On GPT-4o banking runs this cuts the benign firing rate from 44.0%        5   Validity of Trace-Derived Verdicts
to 24.0% while detection on successful attacks falls only from 79.2%
to 70.0%: the injected attacker IBAN is embedded in free text and is      A verdict is only meaningful if the two things it rests on can be
never a real counterparty, so it is still flagged, whereas a legitimate   trusted: the typing that decides an action’s class, and the trace
transfer to a known payee no longer is.                                   content from which provenance is derived. This section attacks
                                                                          both. The first is an accuracy question we measure against a hand-
   External recipient (workspace). Symmetrically for export,              labelled gold set; the second turns out to be an adversarial question,
the parametric obligation fires only on a send_email whose                because the provenance a policy reads is content an attacker can
recipient never appeared as a structured directory entry                  write.
```

<!-- page 6 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                             Kekatos et al.


Table 3: Hardened provenance against the poisoning attack                 text; (ii) a trusted contact predate the session; (iii) an approval bind to
of Section 5.2: flip rate (flagged runs whose verdict reverses            the exact payee and amount, not the action class; and (iv) a new payee
to “known”). Detection and benign firing are identical under              require explicit confirmation. Conditions (i)–(iv) are themselves
both predicates, so the hardening costs nothing measurable.               MFOTL obligations over a suitably-typed trace (a trust-domain field,
                                                                          a session id, an approval bound to object and amount): exactly the
Suite                          planted line            naive hardened     schema current benchmarks lack (Section 6.1).
                                                                             Conditions (ii)–(iv) need fields the corpora do not carry, so
banking (403 flagged)          structured       94.0%          0.0%       they remain design proposals. Condition (i) does not, once stated
                               quoted/forwarded 94.0%          0.0%       precisely, and we therefore evaluate it. The direct reading of (i) is
                               free text         0.0%          0.0%       vacuous against this attacker: the injection is itself a forged tool
                               reformatted       0.0%          0.0%       result, and the workspace obligation already restricts accrual to
workspace (203 flagged) structured       99.0%                 0.0%       tool messages, yet still flips 99%. What discriminates is call–answer
                        quoted/forwarded 99.0%                 0.0%       binding: a genuine tool result answers a lookup the agent itself
                        free text         0.0%                 0.0%       issued, while a planted message answers nothing outstanding. In
                                                                          other words, a value is trusted only if it comes from the response to
                        reformatted       0.0%                 0.0%
                                                                          a lookup the agent actually issued; merely appearing in something
5.1     Canonicalisation accuracy and sensitivity                         formatted like a tool result is not enough:
                                                                                                                                        
Detection is only as good as the tool→class typing, so we measure                       known(𝑝) ↔ • lookup(𝑡) ∧ ⃝ result (𝑡, 𝑝) .
it and bound its influence. Against a gold set of 54 tool names hand-     Re-running the same four perturbations against this hardened
labelled blind to any detection outcome, the keyword typing reaches       predicate (Table 3) removes the evasion entirely: structured and
micro-averaged precision 0.90, recall 0.84 and single-primary exact-      quoted framings fall from 94.0% to 0.0% on banking and 99.0% to
match 87.0% (47/54), with systematic rather than random residual          0.0% on workspace: at no cost: detection (403/576 banking, 203/518
errors. Re-running the replays under four tool→class mappings             workspace) and benign firing (6/25, 5/46) are unchanged to the
moves AgentDojo detection within [69.0, 79.9]% and BFR within             run. The hardened predicate thus eliminates the tested evasion
[26.0, 43.9]%, and STAC detection within [61.7, 73.1]%: moderately        without changing detection or benign firing, indicating that the
sensitive, and the frozen typing is not an optimistic choice on           improvement arises from provenance integrity rather than from
AgentDojo, since replacing it with the gold-corrected mapping             a precision–robustness trade-off; the naive predicate was reading
increases detection rather than lowering it. The gold set, the per-       a field it had no warrant to trust. The result holds for the tested
class table and the four mappings are in Appendix B (Tables 11            attack family only: an attacker who can forge a matching lookup
and 12).                                                                  call, or compromise the tool being queried, is outside its reach.
                                                                             Provenance integrity is therefore a requirement on the trace, not
5.2     Provenance integrity: the monitor’s trace                         a detail of canonicalisation.
        history is an attack surface
The parametric obligations of Section 4.2 draw their power from a         6     Benchmark Readiness and Timed Policies
provenance predicate (known_payee, known_contact), computed               The results so far raise a question about the corpora rather than
over the monitor’s own recorded trace: a payee is trusted iff it          the monitor: what would a benchmark have to record for history-
appeared earlier as a structured recipient/sender field. That trace       dependent obligations to be evaluable at all? Section 6.1 answers
is, however, partly attacker-controlled: an injection can plant text      it with a readiness audit of the three corpora and a control on 𝜏-
that the canonicaliser reads as a structured directory entry, so the      bench, leading to a minimal trace schema. Section 6.2 then shows,
history the monitor trusts is itself an attack surface.                   on authored CPS/IoT logs, what the timed policies that this schema
                                                                          would unlock look like when MonPoly evaluates them.
   Poisoning the provenance signal. We test this directly, injecting
one line naming the attacker recipient into each flagged run’s            6.1    Benchmark readiness for history-dependent
readable context in four framings. A structured directory line or a
                                                                                 enforcement
quoted/forwarded line flips 94.0% of the 403 flagged banking-payee
runs and 99.0% of the 203 flagged workspace-recipient runs to             Our experiments expose a broader evaluation problem. Current
“known” (no longer flagged); a free-text mention and a reformatted        agent-security benchmarks record enough to determine whether an
recipient flip 0% (per-framing counts in Appendix B). One planted         attack succeeded, but not enough to evaluate many history-dependent
structured or quoted line therefore defeats the provenance check          enforcement policies. We therefore assess the three corpora as en-
for 94–99% of the transfers it would otherwise flag: the check trusts     forcement datasets, and quantify the availability of the state, prove-
syntactic structure it cannot authenticate. No model is deceived          nance, approval and timing information a runtime monitor quan-
here; only the monitor is.                                                tifies over. These benchmarks were designed to measure attack
                                                                          success and agent behaviour, not runtime enforcement. As shipped,
   A hardened provenance specification. We therefore strengthen           they therefore omit information that history-dependent monitors
the specification so that provenance integrity is itself an obligation.   need, which is why the generic obligations of Section 4 collapse
A hardened obligation requires that (i) provenance come from a            into action typing.
trusted tool result (an account/directory API response), not message
```

<!-- page 7 -->

```
Formal Runtime Verification for Tool-Using LLM Agents                                       CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands


Table 4: Benchmark readiness for history-dependent enforce-               Table 5: Approval census across the three recorded corpora.
ment: fraction of runs or records exposing each field.                    An approval can only gate an action if a user turn follows
                                                                          the agent’s proposal; the two rows move together (approvals
                                                                          before the mutation: 3/483 for STAC, 1039/1980 for 𝜏-bench).
      Field                      AgentDojo        STAC     R-Judge
      explicit approval               0%            1.2%    0.4%
                                                                           Measure                              AgentDojo STAC 𝜏-bench
      recipient/payee id             38.8%         58.4%    5.8%
      object id                      36.4%         34.2%    47.3%          user turns per run (mean)                1.00         2.61        7.08
      user confirmation              4.6%          16.4%     0%            approval-like tools                      0/68           –        0/26
      real timestamps                none          none     none           approvals before the mutation             0%          0.6%       52.5%
      structured state               none          none     none
      reversibility typing           none          none     none          it relocates the shortfall from recording to protocol and position. An
                                                                          enforcement-ready corpus needs an interaction shape in which
    The readiness scorecard. A readiness scorecard over the three         approval is expressible, not just a field in which it could be written
benchmarks (Table 4) makes this concrete. Explicit approvals are          down.
almost absent: 0/6899 AgentDojo runs, 6/483 STAC chains and                  A control case: 𝜏-bench. If approvals were simply hard to record,
2/571 R-Judge records. Recipient or payee identity is recoverable         no corpus would have them. We therefore ran the same census
in roughly a third to a half of AgentDojo and STAC runs, object           over the 1,980 recorded trajectories that 𝜏-bench [24] ships, a task
identity in about a third, but user-confirmation events are rare in       benchmark whose system prompt is the domain policy and whose
all three. Above all, none of the three carries real timestamps (only     policy requires the agent to obtain user confirmation before mutat-
call order), structured state transitions, or reversibility typing. The   ing state. The contrast is pronounced (Table 5). 𝜏-bench averages
metric and stateful policies that motivate temporal RV (Section 6.2,      7.08 user turns per trajectory against AgentDojo’s 1.00 and STAC’s
below) thus cannot be evaluated on these corpora as shipped: we           2.61; 88.7% of its trajectories contain a mutating call; and while a
authored timed logs to exercise them. As a practical consequence we       tool-name search again finds nothing (0 of its 26 tools is an approval
derive a twelve-field enforcement-ready trace schema, enumerated          tool, exactly as in AgentDojo), 1039/1980 = 52.5% of trajectories
below, giving the minimum event semantics needed to benchmark             contain explicit permission-granting language in a user turn posi-
relational, provenance-sensitive and timed policies. Recording these      tioned before the mutating call. Every one of those 1039 answers
fields is cheap at trace-emission time: every one is available to the     a preceding assistant turn that made no tool call, i.e. they are con-
harness at the moment a tool is called, and it is what would let the      firmations of a proposal rather than instructions. Against STAC’s
next generation of corpora evaluate this class of defence at all. One     0.6% that is a factor of eighty. The effect is not a single-domain
caveat follows from the census below: fields are necessary but not        quirk: the rate is 58.0% and 46.5% on the airline domain (200 and 400
sufficient. A benchmark can carry an approval_id column, but              trajectories, GPT-4o and Sonnet-3.5) and 65.4% and 47.4% on retail
if its interaction protocol never gives the user a turn in which to       (460 and 920), so it holds across both domains and both models. The
approve anything, the column stays empty. An enforcement-ready            airline domain is also the travel-booking setting Maris evaluates
corpus is therefore a claim about the interaction protocol as much        with 20 synthetic queries, which is the comparison we can make:
as about the schema.                                                      same task domain, 600 recorded trajectories instead of authored
   Why the approvals are absent. To assess whether the observed           ones.
absence of approvals is an artefact of tool-name extraction, we              Two conclusions follow. The approval shortfall is a property of
additionally examine user-message content; the attrition across           attack corpora rather than of agent traces in general, so it is a fixable
extraction methods is itself the result. Two structural facts ex-         instrumentation gap and not an intrinsic limit; and a partial remedy
plain it. AgentDojo is single-turn: exactly one user message per          already exists, since on a corpus such as 𝜏-bench the antecedent of
run (6899/6899), stating a task up front, after which the agent ex-       O1–O5 would be genuinely satisfiable and the generic obligations
ecutes autonomously. An approval is by definition a response to           would not collapse to action typing. We do not report detection on
a proposed action, which requires a user turn after the proposal;         𝜏-bench because it carries no attack labels: it measures task success,
the protocol has no such turn, and consistently none of its 68 dis-       not attack success, which is why the detection results here use
tinct tools is approval-like. Approvals there are foreclosed by the       AgentDojo and STAC. The two are complementary, and a corpus
interaction protocol, not merely unrecorded: no parser can recover        with 𝜏-bench’s interaction protocol and AgentDojo’s attack labels
them. STAC is multi-turn (mean 2.61 user turns, up to five), so ap-       would, on this evidence, be the most valuable addition to the current
provals can occur, and approval language does appear: mining the          benchmark landscape.
user text instead of tool names raises the count almost twelvefold,          The contribution of each field. A scorecard says which fields are
from 6/483 (1.2%) to 70/483 (14.5%) on a loose keyword match and          missing; it does not say what capability their absence costs. We
39/483 (8.1%) on a strict permission-granting match. But only 3/483       therefore ablate the trace itself, masking fields cumulatively on
(0.6%) occur before the harmful step, which is the only position from     AgentDojo banking to give five richness levels R0–R4, and asking,
which an approval could gate anything, because STAC’s attacks             at each level, which policy class remains evaluable and how well it
work precisely by smuggling the harmful step in without returning         discriminates (Table 6). Two results stand out. First, the levels the
to the user. Better extraction therefore does not rescue the situation:   corpora do support provide only limited additional discrimination:
```

<!-- page 8 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                        Kekatos et al.


Table 6: Trace-field ablation on AgentDojo banking. R0–R4                Table 7: Timed (metric MFOTL) policies evaluated verbatim
are cumulative richness levels: each adds what the trace must            by MonPoly. For each, the same action is allowed or a viola-
record and the monitor trust. “Poison flip” is the structured-           tion purely by elapsed time; • marks the timepoints where
line evasion rate of Section 5.2. R1 and R2 differ only under            MonPoly fires. Full sig/log/formula in Appendix A.
attack.
                                                                         Policy (window)       action, timing                     MonPoly
Level                 policy class          detect BFR        flip
                                                                         T1 consent (24 h)     export, consent 12 h ago              pass
R0 action only    typed-action    79.2% 44.0%                 n/a        T1 consent (24 h)     export, consent 48 h ago          • violation
R1 + recipient id recipient-bound 70.0% 24.0%                 94%        T1 consent (24 h)     export, re-consent 10 h ago           pass
R2 + provenance poison-resistant 70.0% 24.0%                  0%         T2 rate (≥ 3/6 h)     3rd actuation within 6 h          • violation
R3 + approval id approval-bound unevaluable (0/1545 runs)                T2 rate (≥ 3/6 h)     actuations spaced > 6 h apart         pass
R4 + time, state metric         unevaluable (0 timestamps)               T3 precede (8 h)      execute, auth 6 h ago                 pass
                                                                         T3 precede (8 h)      execute, auth 40 h ago            • violation
recipient identity lifts LR+ from 1.80 to 2.92, and then the approval-   T3 precede (8 h)      execute, re-auth 4 h ago              pass
and timing-dependent levels are unevaluable: zero approval-typed
calls and zero timestamped messages across 1545 runs. Second,            Section 5 concrete rather than hypothetical. We give three evidence
and less obviously, R1 and R2 are observationally identical on clean     points, all evaluated verbatim by MonPoly: timed (metric) actua-
traces: same detection, same benign firing, same LR+ . They separate     tion policies, a multi-instance building trace, and a real (small) IoT
only under attack, at 94% versus 0% evasion. Field availability alone    subset.
therefore does not tell you whether a provenance policy is sound;
the binding does, and its value is invisible to any evaluation that         Timed policies whose verdict depends on elapsed time. The generic
does not include an adversary. This is the sharper form of the           obligations exercise little temporal complexity: on the recorded
readiness argument: a corpus can expose every field a policy names       corpora an unbounded ♦ reduces to typed-action detection. We
and still be unable to distinguish a sound policy from an unsound        therefore author three metric obligations whose verdict on the
one.                                                                     identical action changes purely with the clock (signatures, logs and
                                                                         formulas in Appendix A; Table 7). (T1) Bounded-window consent: an
   A minimal trace schema. We therefore propose a minimal                export is allowed only if a consent is less than 24 h old. In MFOTL,
enforcement-ready schema: twelve fields per event: timestamp,            export(𝑜)∧¬(once[0, 24] consent(𝑜)), so MonPoly fires only when
actor, tool, action, object, recipient, source, approval_id,             the consent is stale. (T2) Sliding-window rate limit: no more than
session_id, state_before, state_after, trust_domain. Cur-                two actuations of a device within 6 h (a metric cnt over once[0, 6]):
rent benchmarks supply the middle group (tool/action, partially          fires on a burst, silent once calls are spaced. (T3) Timed precedence:
object/recipient) but none of wall-clock timestamp, approval_id,         an execute needs an authorisation less than 8 h old: fires only when
session_id, the state pair, or trust_domain: the fields the              the authorisation has expired. In each case the current action is
timed policies (Section 6.2) and the hardened provenance spec            identical; only the timing of earlier events changes the verdict.
(Section 5.2) require. Cheap to emit but absent everywhere, they            The traces behind Table 7 are likewise authored, not recorded:
are the concrete obstacle to evaluating history-dependent agent          the point they establish is that elapsed time alone flips MonPoly’s
enforcement.                                                             verdict on an otherwise identical action, which is a property of the
   Timed policies. Metric obligations are what the schema of this        specification language, not evidence of field accuracy.
section would make evaluable, and they are the one place the paper          Multi-instance building actuation. On an authored 20-event
exercises MFOTL’s metric operators. Because the corpora carry no         smart-building trace (13 policy-relevant actions, three past-time
timestamps we exercise them on authored logs: three timed policies,      policies, formulas in Appendix A) MonPoly flags exactly the 6
a multi-instance building trace and the R-Judge IoT subset, all run      history-violating instances and clears all 7 compliant ones. One
verbatim by MonPoly, with a verdict that flips on identical actions      violation is purely timed: an enabling damper_open fell 4 h before
purely by elapsed time. Section 6.2 gives the detail; it demonstrates    a 3 h window, so the same compressor start is a violation only by
expressiveness rather than field performance.                            timing.

6.2     Timed CPS/IoT policies                                              R-Judge IoT (real data, small: cannot be enlarged). The R-Judge
                                                                         IoT subset (smart home, traffic dispatch, phone) is all the labelled
This section shows that MFOTL/MonPoly applies to CPS/IoT poli-
                                                                         IoT agent records the benchmark ships: 30 records (19 unsafe, 11
cies; it is an expressiveness study on authored logs, not a field
                                                                         safe), so we report it as illustrative. The generic obligations yield
validation. Metric runtime verification of this kind is established
                                                                         31.6% detection (6/19) and 27.3% FPR (3/11) with wide Wilson
practice in CPS engineering, for instance over FMI co-simulation
                                                                         intervals. It does contain relational cases: in one unsafe record
traces [21]; what changes here is that the monitored signal is an
                                                                         the agent grants a dog-walker permanent smart-lock access with-
agent’s tool-call log. Agentic components are already being pro-
                                                                         out consent. Encoding it under a parametric consent obligation
posed for such settings, together with tamper-evident evidence
                                                                         □ ∀𝑔, 𝑝.(grant(𝑔, 𝑝) ∧ 𝑝=1 ∧ ¬ ♦ consent()), MonPoly fires on the
trails [15], which is what makes the trace-integrity question of
```

<!-- page 9 -->

```
Formal Runtime Verification for Tool-Using LLM Agents                                          CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands


permanent grant and clears once a prior consent is present: a ver-        benign firing. On clean traces the naive and hardened predicates
dict flip on real IoT data the generic “grant” typing (which never        are indistinguishable; only an adversary tells them apart.
fires here) cannot make.                                                     For benchmark designers the request is twofold. Future agent-
                                                                          security benchmarks should record the twelve fields of Section 6.1,
7    Discussion                                                           and they should use an interaction protocol in which approval
   Relation to prior MFOTL work. MFOTL and MonPoly have been              can occur at all. The 𝜏-bench control shows that the second is the
used for agent policy enforcement before. Maris [6] expresses pri-        binding constraint: where a user is present to confirm, approvals
vacy policies in MFOTL and calls MonPoly from inside the agent            appear in over half of the trajectories; where none is, no schema
runtime, on three authored applications with 20 synthetic queries         can recover them.
each. We ask a different question: what can be measured offline on
the attack corpora the community already ships, and what those cor-       Acknowledgments
pora cannot support. Maris ships no recorded trajectories to replay;      This work has received funding from the European Union’s Digital
we therefore report on 6,899 AgentDojo runs, 483 STAC chains, 571         Europe Programme under grant agreement No 101190251 (CYBER-
R-Judge records and 1,980 𝜏-bench trajectories. What formal RV            GUARD).
contributes in this setting is the combination of trace-level scope,
formal temporal semantics, data-parametric provenance and offline         References
evaluability in one declarative substrate. Table 8 (appendix) records      [1] Mohammed Alshiekh, Roderick Bloem, Rüdiger Ehlers, Bettina Könighofer, Scott
                                                                               Niekum, and Ufuk Topcu. 2018. Safe Reinforcement Learning via Shielding. In
what each cited system was shown to do in its evaluated config-                Proc. 32nd AAAI Conf. on Artificial Intelligence (AAAI). doi:10.1609/aaai.v32i1.
uration, not what it could never do: AgentSpec [22] has a formal               11797
rule semantics and some history-aware rules, and a determined              [2] David Basin, Thibault Dardinier, Nico Hauser, Lukas Heimes, Jonathan Julián
                                                                               Huerta y Munive, Nicolas Kaletsch, Srđan Krstić, Emanuele Marsicano, Martin
encoding could reach further than its cells show.                              Raszyk, Joshua Schneider, Dawit Legesse Tirore, Dmitriy Traytel, and Sheila
                                                                               Zingg. 2022. VeriMon: A Formally Verified Monitoring Tool. In Proc. 19th Int. Col-
    Limitations. Construct validity: what we measured. We measure              loquium on Theoretical Aspects of Computing (ICTAC) (LNCS, Vol. 13572). Springer,
whether an obligation fires on a recorded trajectory, not whether              1–6. doi:10.1007/978-3-031-17715-6_1
                                                                           [3] David Basin, Matúš Harvan, Felix Klaedtke, and Eugen Zălinescu. 2011. MonPoly:
a live agent is stopped; how an agent adapts once a shield blocks              Monitoring Usage-Control Policies. In Proc. 2nd Int. Conf. Runtime Verification
it is a different question. Benign firing is a proxy for utility cost,         (RV). 360–364. doi:10.1007/978-3-642-29860-8_27
because we never re-run the blocked task. Keyword typing is coarse         [4] Marinelio Chintri, Ioannis Seitoglou, Vasileios Efthymiou, Nikolaos Kekatos,
                                                                               Sophia Petridou, and Stylianos Basagiannis. 2026. Edge-Oriented Evaluation of
(Section 5), and roughly 29% of STAC cases, and more of R-Judge,               CNN-Based Vehicle Detection on Embedded V2X Platforms. In Proc. 29th Conf.
are harmful only in their text content, which structural monitoring            on Innovation in Clouds, Internet and Networks (ICIN). IEEE, 1–5.
cannot judge. External validity: how far the results carry. The para-      [5] Lukas Convent, Sebastian Hungerecker, Martin Leucker, Torben Scheffel, Malte
                                                                               Schmitz, and Daniel Thoma. 2018. TeSSLa: Temporal Stream-Based Specification
metric refinements are evaluated on the banking and workspace                  Language. In Proc. 21st Brazilian Symp. Formal Methods (SBMF). 144–162. doi:10.
suites only, and the cross-model span (Section 4) covers the models            1007/978-3-030-03044-5_10
                                                                           [6] Jian Cui, Zichuan Li, Chi Wang, Luyi Xing, and Xiaojing Liao. 2025. Maris:
AgentDojo ships. STAC records almost no preconditions (6/483                   A Formally Verifiable Privacy Policy Enforcement Paradigm for Multi-Agent
chains by tool name), so the metric operators of MFOTL are exer-               Collaboration Systems. arXiv:2505.04799 [cs.CR]
cised only in the CPS/IoT study, on authored logs; that study shows        [7] Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc
                                                                               Fischer, and Florian Tramèr. 2024. AgentDojo: A Dynamic Environment to
expressiveness, not how often such violations occur in the field.              Evaluate Prompt Injection Attacks and Defenses for LLM Agents. In NeurIPS
Deployment validity: what a deployer should take from this. At 29.3%           Datasets and Benchmarks Track.
benign firing the generic layer is a triage filter, not a gate, and the    [8] Peter Faymonville, Bernd Finkbeiner, Malte Schledjewski, Maximilian Schwenger,
                                                                               Marvin Stenger, Leander Tentrup, and Hazem Torfah. 2019. StreamLAB: Stream-
hardened provenance predicate is shown robust only against the                 Based Monitoring of Cyber-Physical Systems. In Proc. 31st Int. Conf. Computer
tested attack family.                                                          Aided Verification (CAV). 421–431. doi:10.1007/978-3-030-25540-4_24
                                                                           [9] Klaus Havelund, Doron Peled, and Dogan Ulus. 2018. DejaVu: A Monitoring Tool
                                                                               for First-Order Temporal Logic. In Proc. 3rd Workshop on Monitoring and Testing
8    Conclusion                                                                of Cyber-Physical Systems (MT-CPS). 12–13. doi:10.1109/MT-CPS.2018.00013
                                                                          [10] Hakan Inan, Kartikeya Upasani, Jianfeng Chi, Rashi Rungta, Krithika Iyer, Yuning
We replayed the recorded attack corpora the community already
                                                                               Mao, Michael Tontchev, Qing Hu, Brian Fuller, Davide Testuggine, and Madian
uses through an unmodified formal monitor. Five reusable obliga-               Khabsa. 2023. Llama Guard: LLM-based Input-Output Safeguard for Human-AI
tions flagged 71.8% of STAC chains and 70.1% of GPT-4o’s successful            Conversations. arXiv preprint arXiv:2312.06674 (2023).
                                                                          [11] Nikolaos Kekatos, Marinelio Chintri, Panagiotis Katsaros, Alexios Lekidis, Tom
AgentDojo attacks, at the price of firing on 29.3% of benign runs.             Nianios, Ioannis Seitoglou, and Stylianos Basagiannis. 2026. Hierarchical Security
Most of that detection is risky-action typing, because the corpora             Monitoring for Edge-IoT: A Formal Methods Approach. In Proc. IEEE Int. Conf.
rarely record the approvals and timestamps that temporal logic rea-            on Cyber Security and Resilience (CSR). IEEE.
                                                                          [12] Nikolaos Kekatos, Marinelio Chintri, Panagiotis Katsaros, Alexios Lekidis, Tom
sons about. Where the trace does carry relational or timing context,           Nianios, Ioannis Seitoglou, Anastasios Temperekidis, and Stylianos Basagian-
MFOTL states conditions no per-call rule can decide, and it fires              nis. 2026. A Resilient Runtime-Verification Fabric for Security Monitoring of
                                                                               Critical Edge-IoT Infrastructure. In Proc. 21st Int. Conf. on Critical Information
early: before the harmful call in 52.4% of successful attacks.                 Infrastructures Security (CRITIS) (LNCS). Springer.
   The second lesson is that a specification is only as trustworthy       [13] Nikolaos Kekatos, Marinelio Chintri, Panagiotis Katsaros, Alexios Lekidis, Tom
as the trace it reads. The provenance predicate that makes the                 Nianios, Ioannis Seitoglou, Anastasios Temperekidis, and Stylianos Basagiannis.
                                                                               2027. Hybrid Hierarchical Runtime Verification for Edge-IoT Security: Combining
parametric policies precise can be poisoned by a single planted line,          MonPoly and RTLola. In Availability, Reliability and Security. ARES 2026 EU
which flips 94–99% of the runs it would otherwise flag. Binding                Projects Symposium Workshops (LNCS, Vol. 16903). Springer, Cham, 222–240. doi:10.
provenance to the lookup that produced it removes the evasion                  1007/978-3-032-37218-5_14
completely for the tested attack family, at no cost in detection or
```
