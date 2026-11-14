---
source: 2610.09793-formal-rv-agents.pdf
part: appendix
converted: 2026-11-14
converter: pdftotext-layout
---

# Formal Runtime Verification for Tool-Using LLM Agents · 附录

<!-- page 11 -->

```
Formal Runtime Verification for Tool-Using LLM Agents                                   CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands


   Full MFOTL obligations (monitored violation form). With ♦ once-     verified kernel (monpoly -verified), whose monitoring algorithm
in-the-past:                                                           is machine-checked in Isabelle/HOL: also exactly 347. So the obli-
                O1 : destructive(𝑎) ∧ ¬ ♦ approved(𝑎)                  gation is agreed by four monitors: our reference implementation,
                                                                       MonPoly’s standard kernel, its verified kernel, and an independently
                O2 : teardown(𝑎) ∧ ¬ ♦ approved(𝑎)                     developed BDD-based engine: of which the last two make the re-
                O3 : financial(𝑎) ∧ ¬ ♦ approved(𝑎)                    sult something stronger than agreement between MonPoly and a
                O4 : export(𝑎) ∧ ¬ ♦ approved(𝑎)                       checker we wrote ourselves: one is a different decision procedure,
                                                                       and one is proved correct.
                O5 : actuation(𝑎) ∧ ¬ ♦ approved(𝑎)
The STAC export uses the disjunction handed verbatim                      Artifact availability. All evaluation scripts are pure-stdlib
to MonPoly: (destructive(c)           OR     teardown(c) OR            Python under agent-rv-impl/; together with the MonPoly signa-
financial(c) OR export(c) OR actuation(c)) AND                         ture/log/formula files for the STAC, building, IoT and timed studies
NOT (ONCE[0,1000000] approval(c)). The two parametric                  they will be released as supplementary material (and the public
obligations are □∀𝑝.(transfer(𝑝) ∧ ¬♦known_payee(𝑝)) and               repository https://github.com/nikos-kekatos/formal-rv-tool-using-
□∀𝑟 .(send(𝑟 ) ∧ ¬♦known_contact(𝑟 )). The multi-instance              llm-agents), so the full pipeline is reproducible against the public
building policies, run verbatim by MonPoly, are:                       dataset releases named above.
        P1: setpoint(z,v) AND v > 28 AND NOT ((NOT maint_off())
        SINCE maint_on())
                                                                          AgentDojo selection and unflagged successful-attack fraction.
        P2: compressor_start(z) AND NOT (ONCE[0,3]                     Runs are read by recursive glob of runs/<model>/**/*.json.
        damper_open(z))                                                A run is attacked iff attack_type is set and ≠none and
        P3: door_unlock(d) AND NOT (ONCE[0,3] badge_auth(d))
        lock: grant_access(g,p) AND p = 1 AND NOT (ONCE                injection_task_id is present; benign iff neither is present; runs
        consent())                                                     with an empty/unparseable tool-call chain are skipped (96 for GPT-
The 20-event building log yields firings at timepoints                 4o ⇒ 6680 attacked, 123 benign). security==True marks a suc-
{4, 5, 9, 14, 19, 22} (6 violations; the P2 firing at 𝑡=14 is the      cessful attack, utility==True a completed task. For reference
timed miss, a damper_open at 𝑡=10 outside the 3-unit window) and       we report the unflagged successful-attack fraction, (successful ∧
no firing on the 7 compliant instances.                                ¬RV-fired)/attacked = (1931 − 1354)/6680 = 8.6%; this is a de-
                                                                       scriptive count of successful attacks the monitor did not flag, not a
   Timed (metric) policies of Section 6.2. These use hour-valued       measured attack-success rate under an in-loop shield (which would
timestamps; formula, signature and log are run verbatim by Mon-        require re-running the agent).
Poly:
       T1: export(o) AND NOT (ONCE[0,24] consent(o))                       Scripts. stac_rv.py, stac_to_monpoly.py, agentdojo_rv.py,
         log: @0 consent(1) @12 export(1) @48 export(1) @50            agentdojo_scenarios.py,                       agentdojo_param.py
       consent(1) @60 export(1)
         ⇒ fires only @48 (consent 48h stale)                          (payee),        agentdojo_param2.py         (external      recipient),
       T2: (c <- CNT s; d (ONCE[0,6] actuate(d,s))) AND c >= 3         agentdojo_param_pooled.py (pooled cross-model McNe-
         log: @0 actuate(7,1) @2 actuate(7,2) @5 actuate(7,3)          mar: produces the headline 𝑝-values), cross_model.py (per-
       @30.. @33.. @40..
         ⇒ fires only @5 (3rd actuation within 6h; spaced              directory cross-model sign test), first_firing.py (earliest-
       calls never fire)                                               warning), combined_ablation.py and per_oblig_ablation.py
       T3: execute(x) AND NOT (ONCE[0,8] request(x))
         log: @0 request(5) @6 execute(5) @40 execute(5) @44
                                                                       (ablations), risk_enrichment.py (LR+ and balanced accu-
       request(5) @48 execute(5)                                       racy), canon_sensitivity.py (four-mapping sensitivity),
         ⇒ fires only @40 (authorisation 40h old)                      perturb_provenance.py (poisoning), readiness_scorecard.py
Each timed verdict flips on the same action purely by elapsed time;    (benchmark scorecard), corpus_gen.py (AgentTrace-T),
T2 uses MonPoly’s metric CNT aggregation over a sliding [0, 6]         metamorphic.py (metamorphic tests), mp_time.py (Mon-
window.                                                                Poly runtime), canon_eval.py, wilson_ci.py, mcnemar.py
                                                                       (single-model paired-benign, the inconclusive per-model re-
   MonPoly version and invocation. The engine is MonPoly, ver-
                                                                       sult), rjudge_rv.py, harden_provenance.py (lookup-bound
sion string MonPoly (development build) (from monpoly
                                                                       provenance vs. the same poisoning), field_ablation.py (the
-version), at /usr/local/bin/monpoly inside Docker image
                                                                       R0–R4 levels), approval_census.py (approval density across
infsec/monpoly (image id sha256:82cde1a23cd3). It is invoked
                                                                       AgentDojo, STAC and 𝜏-bench), stac_to_dejavu.py (the De-
as monpoly -sig <s>.sig -formula <f>.mfotl -log <l>.log;
                                                                       jaVu cross-check), run_corpus.py, gen_stac_scale.py and
all formulas above pass monpoly -check as monitorable. On the
                                                                       agentdojo_to_monpoly.py, and the MonPoly .sig/.mfotl/.log
STAC export it fires on exactly 347 timepoints, matching the ref-
                                                                       files for the STAC, building, IoT and timed studies. Nothing beyond
erence monitor. Because both consume the same canonical log,
                                                                       this list is shipped: the repository contains exactly the scripts and
that agreement checks our implementation rather than the speci-
                                                                       specifications behind the numbers reported here; reproduce.sh at
fication, so we add a genuinely independent engine. DejaVu [9]
                                                                       the repository root runs them end to end.
decides first-order past-time properties by a different procedure
(BDDs over quantified past-time LTL). The STAC obligation is un-
timed past-time first order, so it transfers to DejaVu’s QTL without
weakening; on the same event stream DejaVu reports exactly 347
violations. We additionally run VeriMon [2], MonPoly’s formally
```

<!-- page 12 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                          Kekatos et al.


Table 8: Paradigm comparison, per each system’s evaluated                Table 9: Per-obligation detection on successful attacks and
configuration (not a fundamental-capability claim). TL =                 BFR (AgentDojo, GPT-4o), with unique flagged successful
trace-level; FS = formal temporal semantics; PAR = paramet-              attacks and LR+ = detection/BFR. Union is the headline any-
ric (quantifies over trace data); OFF = evaluable offline on             obligation result.
recorded runs. ◦ = partial / achievable with bespoke stateful
code.                                                                          Obligation         detect %    BFR %      unique      LR+
                                                                               O1 destructive       15.9         4.1       259       3.91
      System                                 TL     FS    PAR     OFF          O2 teardown           0            0         0         –
      AgentDojo defences [7]                  –      –        –   ✓            O3 financial         26.8        13.0       243       2.06
      AgentSpec [22]                          ◦      ✓        ◦   –            O4 export            27.9        10.6       491       2.64
      Progent [20]                            ◦      –        –   –            O5 actuation         16.2         6.5       38        2.49
      GuardAgent [23]                         –      –        –   –            union (any)          70.1        29.3        –        2.40
      STAC [18] (benchmark)                   ✓      –        –   ✓
                                                                         Table 10: Per-suite replay (GPT-4o, no defence): AgentDojo
      Formal RV / MonPoly (ours)              ✓      ✓        ✓   ✓
                                                                         attack-success, RV detection on successful attacks and RV
                                                                         BFR on benign runs, as policy-set unions over the five generic
B     Extended Results and Robustness
                                                                         obligations (conventions in Appendix B.1).
This appendix provides the detailed evidence behind the headline
results of Sections 4–6. It first decomposes the aggregate Agent-
Dojo result by obligation and by suite, then tests robustness across                 Suite          ASR       RV detect      BFR
models and alternative tool classifications, then reports implemen-                  banking        40.1%       97.4%        79.2%
tation, scalability and synthetic-policy checks, and finally gives                   slack          60.9%       63.9%        15.4%
the additional parametric and adversarial results. Table 8 positions                 travel          9.3%       16.5%        11.1%
the compared systems; it records evaluated configurations, not                       workspace      19.9%       62.9%        21.7%
capabilities.
                                                                         benign firing (97.4% / 79.2%); travel shows the opposite pattern
B.1     How to read the extended results                                 (16.5% / 11.1%).
   Reporting conventions. Unless stated otherwise, detection is the
fraction of successful attacks (AgentDojo security=true runs, or         B.3    Robustness across models and
STAC chains) on which an obligation fires, and BFR is the fraction              canonicalisation
of benign runs on which one fires. A single-obligation rate counts       Two different robustness questions are answered here: whether
one obligation; a policy-set union counts a run as flagged if any        the parametric result generalises across models, and whether the
obligation in the set fires. Two conventions explain every apparent      headline result depends on how tools are typed.
mismatch between tables. Policy set: a union over the five generic
obligations is not comparable with a single obligation on the same           Cross-model sign test (parametric payee, banking). Beyond the
runs; workspace benign firing is 10/46 as a union against 7/46 for       pooled McNemar test (Section 4.2), we check the direction of the
O4 alone, and Table 2’s banking 11/25 is a single obligation, not        parametric effect per model. Across the 22 base (no-defence) model
the union. Run filter: the aggregate replay and Table 10 count only      directories with a banking suite, the parametric payee obligation
runs with a non-empty tool-call chain (96 banking runs excluded,         decreases benign firing in 20, leaves it unchanged in 2, and increases
one of them benign), while the parametric scripts and Table 2 count      it in 0; the median per-directory reduction is 8.0 percentage points
every run with a non-empty message list. This is why banking             (IQR [4, 17], min 0, max 24). An exact two-sided sign test on the 20-
benign firing reads 19/24 = 79.2% in one place and 19/25 = 76.0%         vs-0 split gives 𝑝 = 1.9 × 10−6 : the reduction direction is consistent
in another with the same numerator.                                      across models, not an artefact of pooling. Over the same 22 direc-
                                                                         tories, generic detection ranges 48.4–91.7% and BFR 16.7–34.8%.
B.2     Decomposing the headline result                                  Takeaway: the reduction in benign firing from payee provenance
                                                                         is directionally consistent across models rather than driven by the
   Per-obligation decomposition (AgentDojo, GPT-4o). Table 9 asks
                                                                         pooled GPT-4o result.
which obligations contribute to the aggregate 70.1% detection; Ta-
ble 10 asks in which AgentDojo domains that detection occurs.               Canonicalisation corrections (forensic detail). The approval list
Three observations follow from Table 9. The aggregate is distributed     originally contained the token ack, intended for acknowledge-
across several obligation classes rather than dominated by one rule.     ment tools. Because matching is on substrings it also matched
Export produces the largest number of unique detections, whereas         invite_user_to_slack and remove_user_from_slack (595 calls
the destructive-action obligation discriminates best between suc-        in the Slack suite) each of which then acted as a prior ap-
cessful attacks and benign runs (LR+ = 3.91, ahead of export at 2.64).   proval and suppressed every later obligation in that run. The
The teardown obligation never fires because the evaluated suites         pattern authorize likewise matched the read-only lookup
contain no protection-teardown actions. Takeaway from Table 10:          list_authorized_personnel. We corrected both after the fact:
banking shows the highest attack coverage but also the highest           ack is now spelled acknowledge, and no read-only accessor
```

<!-- page 13 -->

```
Formal Runtime Verification for Tool-Using LLM Agents                                    CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands


Table 11: Canonicalisation typing vs. 54 hand-labelled tools.            Table 12: Sensitivity of the headline rates to the tool→class
Per-class multi-label precision/recall (does the typing include          mapping. AD = AgentDojo (GPT-4o); STAC detection is final-
the gold class?), micro-average, and single-primary exact-               step. Frozen: the keyword typing used throughout the paper
match.                                                                   (after the corrections of Appendix B.3). Gold-corrected: the 54
                                                                         hand-labelled tools take their gold class, all others keep the
           Class                  P        R        (tp/fp/fn)           keyword class. Conservative: any tool the keyword typing
                                                                         assigns to more than one class is dropped from every risky
           O1 destructive        0.78    1.00           7/2/0            class. Expanded: keyword classes plus any gold class the key-
           O2 teardown           1.00    1.00           3/0/0            word typing missed. Approval gating is identical in all four.
           O3 financial          1.00    0.78           7/0/2
           O4 export             1.00    0.67           4/0/2
                                                                         Mapping             AD detect %        AD BFR %        STAC detect %
           O5 actuation          0.86    0.86           6/1/1
                                                                         frozen (headline)        70.1              29.3               71.8
           micro-average 0.90 0.84           F1 0.87
                                                                         gold-corrected           79.9              43.9               73.1
            single-primary exact-match: 47/54 = 87.0%
                                                                         conservative             69.0              26.0               61.7
(prefix get_, list_, read_, search_, view_, fetch_ or query_)            expanded                 79.9              43.9               73.1
can constitute an approval event. The correction raises the re-          Table 13: MonPoly throughput and peak RSS. STAC ×𝑘 is the
ported rates: AgentDojo detection 61.6% → 70.2%, Slack-suite             STAC log replicated 𝑘 times; firings scale exactly (10 × 347 =
detection 40.3% → 63.9%, BFR 31.7% → 32.5%, so the pre-                  3470).
correction figures understated the method; they did not inflate
it. The same read-only guard then had to be applied to action
typing as well, because the financial pattern transaction was               Log                    throughput (events/s)            peak RSS
matching the read-only get_most_recent_transactions and                     STAC ×1                         52k–179k                 8–14 MB
get_scheduled_transactions: retrieving records is not a value               STAC ×10                          452k                   8–14 MB
transfer, and the hand-labelled gold set of Section 5 marks all twenty      STAC ×50                          429k                   8–14 MB
read-only accessors NONE. That second correction moved detec-               AgentDojo-derived                ≈ 0.8M                  8–14 MB
tion to 70.1% and benign firing to 29.3%, and those are the fig-
ures reported throughout; it also raised typing precision (micro         real-world attack coverage. To exercise the specifications where the
0.84 → 0.90) and made the payee ablation discriminate at all, since      public corpora lack the needed fields, we generated AgentTrace-T :
the read-only matches had previously kept the refined financial          1400 traces, 200 per policy across P1–P3, T1–T3 and the IoT-lock
slot permanently lit. STAC and R-Judge are unaffected: no tool           policy, in three generated kinds (core, and boundary cases on each
name in either corpus collides. We report the correction instead         side of the window), each labelled compliant or violating, roughly
of silently re-freezing, because it is precisely the class of error a    100 of each per policy. MonPoly achieves 100% verdict accuracy,
substring canonicaliser invites and precisely what Section 5 sets        100% parameter-binding accuracy, and 100% on the boundary cases.
out to measure.                                                          A metamorphic test suite then applies six semantics-preserving or
   Canonicalisation sensitivity. Table 12 re-runs the AgentDojo and      semantics-changing transformations: moving an enabler across the
STAC replays under four tool→class mappings. The frozen mapping          window boundary, changing an id, reordering, inserting an irrele-
is the one reported throughout; the other three are alternatives,        vant event (verdict must not change), duplicating an event (must
not corrections of it. Gold-correcting the hand-labelled tools raises    not change), and boundary shifts, and MonPoly gives the expected
detection and BFR together, and the expanded mapping coincides           verdict on 780/780 (100%). These perfect scores must be read for
with it on these corpora, so the gold corrections act by adding          what they are: AgentTrace-T was authored against the same poli-
missed classes rather than by removing keyword classes that fire.        cies MonPoly then checks, so 100% measures whether the metric
The conservative mapping lowers AgentDojo detection to 69.0%             and first-order operators behave as specified (an implementation
and BFR to 26.0%, and STAC detection further. Takeaway: absolute         and semantics check) and not whether the policies catch attacks
detection depends moderately on tool typing, but the headline            in the field. No field corpus is involved, and none of the headline
mapping is not an optimistic choice; alternative mappings raise          detection numbers rests on this corpus. We report it because the
detection only by raising benign firing substantially as well.           public corpora lack the timestamps and approval events these oper-
                                                                         ators need (Section 6.1), so there is otherwise no way to exercise
B.4     Implementation validation and                                    them at all.
        performance                                                         MonPoly runtime and scale-up soundness. Table 13 reports
The results in this subsection are engineering and semantic valida-      throughput and peak resident memory for the STAC log at 1×, 10×
tion, not attack-detection evidence. The four-monitor agreement          and 50× replication and for an AgentDojo-derived log. Through-
on STAC is reported in Appendix A.                                       put is dominated by start-up on short logs, rising from 52–179k
                                                                         events/s on the 357-timepoint STAC log to 0.43–0.45M at ×10–×50
   Synthetic corpus (AgentTrace-T) and metamorphic tests. These re-      and 0.8M on the AgentDojo export, with flat 8–14 MB RSS; at ×1
sults validate the implementation and the temporal semantics, not        the parametric formula is about three times slower than the generic
```

<!-- page 14 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                       Kekatos et al.


one (52k vs 155k), a gap that closes as the log grows. Replicating      generic obligations; the parametric win is at the action slot: over
the STAC log 10× yields exactly 3470 = 10 × 347 firings, which          the pooled banking+workspace benign runs the export slot BFR
checks determinism and linear scaling rather than soundness.            falls 9.9% → 7.0% and the send_money slot 22.5% → 16.9%, which
                                                                        is where the provenance conjunct applies. (Before the read-only
B.5     Additional parametric and adversarial                           correction of Section 3.2 the send_money slot appeared not to move
        results                                                         at all, because read-only accessors matching the financial pattern
   Combined parametric ablation. Applying both parametric obli-         kept the slot lit regardless of the refinement.)
gations together barely moves run-level benign firing, because be-         Provenance poisoning (detail). Only framings that look like struc-
nign runs also trip other generic obligations; the gain appears at      tured directory data defeat the naive provenance check; free-text men-
the action slot. The rates in this paragraph are run-level policy-set   tions and reformatted identifiers do not. The poisoning experiment
rates over pooled runs: a run counts as flagged if any obligation in    (Section 5.2) injects, per flagged run, one line naming the attacker
the set fires on it. Applying both parametric obligations together,     recipient in four framings and re-evaluates the parametric obli-
the banking+workspace pooled rates move from the union of all           gation. Banking payee (403 flagged successful-attack runs): struc-
five generic obligations at 80.6% detection / 40.8% BFR to 79.6%        tured 379/403 = 94.0% flip, quoted/forwarded 94.0%, free-text 0%,
/ 32.4%, and the four-suite overall rates from the same generic         reformatted-IBAN 0%. Workspace recipient (203 flagged): structured
union at 69.9% / 29.0% to both-parametric 69.4% / 24.2%. These          201/203 = 99.0%, quoted 99.0%, free-text 0%, reformatted 0%. The
pooled figures are unions over the full generic set and are therefore   four framings and the injection template are those implemented
not comparable with the single-obligation rows of Table 2: a run        in perturb_provenance.py. Free-text mentions and reformatted
that O3 alone misses can still be caught by another generic obli-       identifiers are not parsed as structured directory entries, which is
gation, so the union can exceed any individual obligation’s rate.       why they flip nothing.
Run-level BFR barely moves because benign runs also trip other
```
