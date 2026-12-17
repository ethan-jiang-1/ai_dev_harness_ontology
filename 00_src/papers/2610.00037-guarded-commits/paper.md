
<!-- page 1 -->
Guarded Commits: Transactional Human Approvals
                                                     for LLM Workflows


                                            Laurent Bindschaedler            Ferdi Kossmann           Chunwei Liu           Jason Mohoney
                                                 MPI-SWS                       MIT CSAIL            Purdue University         MIT CSAIL
arXiv:2610.00037v1 [cs.DB] 2 Sep 2026




                                                                                        Abstract
                                                    LLM workflows often require human approval before an irreversible external action.
                                                    Most systems keep that approval outside the workflow, as an interface click or an
                                                    audit entry. The workflow therefore lacks a commit-time check that every risky
                                                    path reached an approval gate. Its logs may not preserve the reviewed evidence
                                                    or the conditions for reusing an earlier decision. We present a guarded-commit
                                                    design that makes human approval part of workflow state. Before the external
                                                    action runs, a decision source appends a resolution record and its referenced
                                                    evidence to a ledger. A credential-confined commit adapter then checks that record
                                                    against the artifact, policy version, and executed path. Our evidence is limited to
                                                    trace reconstruction. A validator test on synthetic acyclic workflow plans accepts
                                                    unfaulted plans and rejects plans with each injected fault: a missing gate, the wrong
                                                    gate type, or incomplete path coverage. Across three public workloads totaling
                                                    271,035 traces, replay reproduces recorded artifact hashes when present. Avoided
                                                    reviews and disagreement with recorded decisions vary by workload. The resulting
                                                    record supports audit and replay under the policy in force when the resolution was
                                                    recorded.


                                        1    Introduction
                                        Consider an agent-authored pull request. A reviewer inspects the diff, checks logs, and approves the
                                        merge. The same pattern appears when a translator publishes a machine-translated article or a writing
                                        assistant submits a final draft. Each approval sits directly before an irreversible action. If the approval
                                        is bypassed, stale, or impossible to reconstruct, the system cannot explain why the action committed.
                                        When approval is stored outside workflow state, the evidence a reviewer sees is not bound to
                                        the process that later commits the action. Orchestrators dispatch work while external UIs collect
                                        approvals, and logs retain the outcomes. The reviewed evidence rarely becomes a fixed workflow
                                        object, so later steps can combine previously retrieved material with new human input. Command
                                        approvals, allowlists, and audit logs remain useful operational controls Betts et al. [2026], Anthropic
                                        [n.d.], but do not necessarily leave a record that the final commit check can validate.
                                        Agent runtimes also separate approval from the authority to act. In pre-agent workflows, the person
                                        who approved a GitHub merge typically held the session token that authorized it, so the credential
                                        bound approval and execution. In an agent runtime, the agent process may hold the merge credential
                                        while the human reviews the diff elsewhere. The merge can then proceed without the human approval.
                                        Logs are not commit predicates. Logs describe past events; they do not authorize the next action.
                                        Before executing an action, the adapter must check an approval predicate. A log saying “Alice
                                        approved” does not identify the artifact, execution path, or policy version covered by her approval.
                                        We therefore store each approval as a typed record in an append-only ledger. At commit, the adapter
                                        checks the ledger record against the pending action. Audit logs still support historical review, but the
                                        commit path relies on the typed record.
                                        Guarded-commit design. We make each approval a workflow transaction over tracked state. The
                                        design combines an append-only approval ledger, executed-path validation, and a credential-confined
                                        Preprint.

<!-- page 2 -->
commit adapter. Its contract binds each human, reused, or automated decision to the relevant evidence,
policy, and execution path. Here, “transaction” means a commit discipline for irreversible side effects,
not classical ACID execution of the agent loop. Under credential confinement (§2), only the adapter
holds the credential for the external action. It refuses the action unless the record contains a valid
resolution for the executed path under the governing policy.

Contributions.
• A guarded-commit design and contract. Current agent stacks separate command-time controls
  (permission prompts, allowlists, and CI checks) from target-state controls (branch protection and
  workflow approvals). Neither produces a workflow-state record for the commit adapter to validate.
  Our design records the human’s decision and enforces it at the commit boundary. The contract binds
  that decision to the reviewed evidence, policy version, and execution path. Reusing a past decision
  appends a fresh record for the current context. We formalize the contract as a four-condition
  predicate.
• Trace-backed evidence. We reconstruct the contract’s records from public code-review, translation,
  and writing-assistance workloads. In the translation workload, the ledger identifies one bypass rule
  as the source of added disagreement. Because we do not compare against a deployed approval
  pipeline, these experiments establish feasibility rather than deployment superiority.

2   Problem Setting and Running Example
Running example: agent-authored merge. A coding agent proposes a pull request that touches
source files, tests, and deployment configuration. Before merge, a reviewer examines the diff, CI
output, static-analysis results, and repository policies. Merging into the protected branch is the
irreversible action. Publication and submission workflows follow the same pattern: a person reviews
assembled evidence before the workflow performs an action that local rollback cannot cleanly undo.
The merge workflow must confine its credential to a commit-validating adapter; otherwise the agent
can call the merge API and bypass the approval gate. Appendix C sketches deployment patterns.
We use ACT for the workflow step that invokes the irreversible API. We call the blocking approval
step a barrier and write it as HUMAN. The adapter checks a recorded execution path, called an
executed-path witness, to confirm that the barrier covered the pending ACT.

Approval outside workflow state. An LLM workflow forms a DAG connecting context retrieval
and decision steps to verification and an external action. In many production deployments, an external
system mediates human approval outside the orchestrator’s control. The orchestrator therefore cannot
require a resolved approval on every path to the action. Its log may preserve the outcome without
preserving the evidence the human reviewed. Reusing a decision also requires an explicit test that the
current evidence matches the evidence covered by the earlier decision. Figure 1 contrasts an external
approval flow with approval recorded inside the workflow transaction.

Related work. Several research areas address parts of the approval problem. Human-in-the-loop
data systems integrate human judgments into query and data processing Franklin et al. [2011], Marcus
et al. [2011a,b], Park et al. [2012], Park and Widom [2013], Wang et al. [2012]. Weak-supervision
systems optimize human effort in model and data loops Xin et al. [2018], Krishnan et al. [2016],
Rekatsinas et al. [2017], Bach et al. [2019], while selective classification and learning-to-defer address
risk-controlled deferral Geifman and El-Yaniv [2017, 2019], Madras et al. [2018], Mozannar and
Sontag [2020], Lykouris and Weng [2024]. LLM moderation research studies disagreement among
human raters Thomas et al. [2025], Kumar et al. [2024]. Software-engineering agents such as SWE-
agent operate upstream of authorization: they edit repositories and run tests to solve programming
tasks Yang et al. [2024]. Workflow research and business-process management (BPM) have long
studied approval patterns Hollingsworth [1995], van der Aalst et al. [2003], van der Aalst [2013],
Garcia-Molina and Salem [1987]. Our comparison asks which commit-time clauses these mechanisms
supply.
Existing agent and workflow stacks implement subsets of the contract’s clauses. GitHub branch
protection and Copilot cloud-agent gates bind approval to diff state, but not to a frozen evidence
snapshot, policy version, or execution path. Command-time permission systems in Claude Code,
Cursor, and ChatGPT Workspace gate tool calls before they fire but produce no approval record for a


                                                    2

<!-- page 3 -->
Separate approval                                   Guarded commit


                                                            RETRIEVE/
        Orchestrator
                                                             VERIFY



         External                                           HUMAN                    Append-only
        approval UI                                          barrier                   ledger

               no guarantee                                       executed-path
                                                                  witness

            ACT                                                ACT


Figure 1: Approval outside workflow state (left) and a guarded commit (right). The ledger records
HUMAN decisions, and ACT commits only after the adapter confirms that the executed path contains
the required approval.

commit adapter to validate. CI-time policy-as-code tools such as CommitGuard and Open Policy
Agent (OPA) check diffs against static rules but do not pin approval to a fixed ledger state or record
a derived approval on reuse. BPM and durable-workflow engines provide process structure but not
content-addressed evidence snapshots or canonical-equivalence reuse. Our contract combines an
executed-path witness, a content-addressed evidence snapshot, pinning of the policy and visible
ledger state, and a fresh derived record for each reuse. Appendix A compares these clauses directly.

Scope and threat model. The design applies to workflows with irreversible external side effects.
Other agent interactions need not undergo human review. Learned uncertainty estimation remains
complementary. For an irreversible action, the system stores the approval in workflow state and
checks the record against the policy under which the decision was made. We consider one decision
source, or resolver, per gate. Multi-party approvals, continuous streaming actions, and a compromised
trusted base are out of scope.
The trusted base is the transaction manager, plan validator, ACT adapter, and ledger append service, all
assumed honest. The agent process and ordinary orchestration logic are not trusted to authorize com-
mits. The design presupposes credential confinement: the credential that authorizes the irreversible
action must be held by the ACT adapter rather than by the agent process. Whether a given agent
runtime enforces this boundary is a deployment question (Appendix C) we do not solve. IDE-based
agent stacks such as Claude Code and Cursor Anthropic [n.d.], Betts et al. [2026] sandbox filesystem
and network access, but typically run the bash or terminal tool with the user’s shell credentials
reachable, so an agent that wants to bypass the commit adapter has the credential to do so. An attacker
who controls the agent process or the orchestrator can prevent commits but cannot forge an approval
record or bypass the adapter if credentials are confined. Control of any trusted-base component
defeats the guarantee.

3   Guarded-Commit Design
The guarded-commit design makes human approval enforceable at commit. An append-only ledger
stores the evidence snapshot and decision, while a plan validator establishes which barriers each
execution path requires. Before running the irreversible action, the ACT adapter checks the record
against the artifact, policy, and executed path. A failed check blocks the action and routes the decision
to human review.
A resolver supplies the decision as a human judgment, a validity-checked reuse of a past decision
(§3.1), or a policy-authorized automation rule (§3.2). The decision source changes the frequency
of human review but not the commit check. Each source must append a decision record and its



                                                   3

<!-- page 4 -->
referenced evidence before the adapter invokes the external API. Every decision record must match
the transaction’s pinned state.

Transaction scope. For one guarded action, a workflow transaction fixes its inputs at defined
points. The ledger prefix is the ledger state visible when the transaction begins. The transaction
adds a commit check before external ACTs but provides no atomic rollback, two-phase locking, or
snapshot isolation for arbitrary tool state. A separate transaction manager assigns the transaction id
and pins the governance-policy version and ledger prefix at the start. It fixes the plan fragment before
validation and the approved artifact when the resolution record is appended. Only the transaction
manager can advance the run to a new transaction state. The orchestrator and ACT adapters can read
the fixed values but cannot change them. The fixed plan and policy provide the reference for plan
validation; the full set provides the reference for the commit check.

Plan and HUMAN barrier. A plan states where approval is required. The plan is a DAG of typed
steps (RETRIEVE, VERIFY, HUMAN, ACT); an ACT has an external side effect that local rollback
cannot undo. A HUMAN barrier’s type specifies the protected action, required reviewer capability,
permitted decisions (APPROVE, EDIT with delta ∆, or REJECT), and evidence schema. The reviewer
sees a context snapshot, the deterministic evidence bundle required by that schema. The barrier
records the snapshot, reviewer identity and credentials, policy version, and timestamps. The barrier
type and snapshot define the approval record expected at commit.
The ACT adapter checks barrier placement against the executed path. A barrier-coverage certificate
names the barriers that the validator requires for the action. An executed-path witness lists the
validated plan nodes and edges traversed from the start to ACT. The transaction-managed runtime
emits the witness; alternatively, the validator reconstructs the path from signed step events. The LLM
never supplies the path. The validator rejects a witness that omits a step declared by the validated
DAG. The review UI must render logged, content-addressed artifacts and record the renderer and
schema versions so the context can be replayed (Appendix B). Ledger offsets increase monotonically:
the manager reads at the pinned offset and appends the decision after that offset, and the adapter may
consume the decision only once per transaction. The certificate and witness therefore show that the
executed path crossed an eligible barrier.

Policy roles. Two policies separate what approval is required from how the workflow obtains
approval. The governance policy maps actions and cohorts to barrier types, reviewer capabilities,
evidence schemas, verifier versions, credential-freshness rules, and permitted automation. The
governance policy also fixes the version of the canonicalizer used to produce normalized comparison
keys. The resolution policy (§3.2) chooses, for each barrier, between human review, decision reuse, an
automation rule, and escalation. Implementations may replace the resolution policy without changing
the commit predicate. At transaction start, the manager pins the governance-policy version and ledger
prefix. Coverage, credential, and reuse checks use those pinned values and cannot cross a policy or
ledger change within the transaction.

Safety invariant. Barrier coverage is the central safety property. Coverage takes two forms: graph-
theoretic dominance when one barrier suffices, and a branch-specific barrier cut when different
branches need different barrier types. The commit predicate combines coverage with checks on the
pinned state, artifact, and source of the decision.




                                                   4

<!-- page 5 -->
Guarded-commit contract. At commit, the adapter evaluates the current transaction’s barrier-
 resolution record under the governance-policy version and ledger prefix fixed at transaction start.
 It invokes ACT only if all four conditions hold.
   1. Barrier coverage with path obligations. Every validated path from the plan start to the ACT
      carries a path obligation (path predicate, required barrier type, eligible barrier identities). The
      executed-path witness must be a path in the validated DAG, must match exactly one declared
      obligation, and must contain a resolved barrier whose identity and type are eligible for that
      obligation. A barrier resolved on a different path does not satisfy coverage for this one.
   2. Policy and knowledge pinning. The resolver produced the resolution under the same
      (governance-policy version, ledger prefix) the transaction pinned.
   3. Artifact identity (with EDIT triple). The artifact consumed by ACT matches the artifact hash
      bound into the resolution. For EDIT, deterministic application of ∆ to Hpre produces Hpost
      before the record is appended. The resolution binds the triple (Hpre , H∆ , Hpost ), and ACT
      consumes Hpost . Any mutation after the record is appended invalidates it.
   4. Safe reuse / automation. For decision-cache reuse: canonical contexts equivalent under the
      current canonicalizer; prior reviewer’s credentials satisfy the current barrier under the policy-
      declared freshness test; the reuse record resolves transitively to a non-derived HUMAN or
      policy-declared automation root in the pinned prefix; the workflow appended a fresh derived
      resolution record (§3.1). For an automation rule: the rule’s declared verifier checks pass
      (§3.2).
 If any condition fails, the adapter blocks the action. A plan or path failure returns to validation; an
 absent or invalid resolution returns to the resolution policy, which may request fresh HUMAN
 review.

Condition 1 checks the validated plan and the executed path. Conditions 2–4 run at commit against
the append-only ledger, pinned policy and ledger state, and the fresh record created for any reuse.

Failure semantics. The adapter blocks an ACT that lacks a matching record, but a valid record does
not guarantee delivery to the external system. If the API fails after a ledger append, the adapter retries
with an idempotency key derived from the resolution-record hash. If the API succeeds without an
append, the next reader sees no commit, so the workflow blocks further ACTs on the same target or
requests fresh review. Exactly-once external effects depend on the adapter’s idempotency contract.

Trace replay. Each HUMAN event stores a content-addressed snapshot and the renderer/schema
version used to present the snapshot. Artifact-level replay checks the recorded blobs and presentation
contract, but cannot recover evidence shown outside the snapshot. Appendix B defines four replay
modes. Freezing the recorded decision context also permits local counterfactual evaluation of different
resolution policies.

3.1   Decision Reuse

A decision cache is a validity-checked index over the ledger, keyed by canonical context. The cache
avoids redundant human review only when the current context is equivalent to one already adjudicated
in the pinned ledger prefix, under a three-part test:

1. Policy match: the governance-policy version must be the same.
2. Context equivalence: a workload-specific canonicalizer maps raw contexts to canonical forms,
   and reuse requires that the canonical forms match.
3. Capability sufficiency with credential freshness: the prior reviewer’s credentials must satisfy
   the current barrier requirement under a policy-declared freshness test. Acceptable forms are a
   currently valid capability proof, a time-bounded credential assertion whose validity interval covers
   the reuse transaction, or a revocation check performed at reuse time for the relevant credential
   interval. The reuse record logs the proof source, check time, TTL if applicable, and revocation
   result.

If any condition fails, the system invokes HUMAN again.



                                                    5

<!-- page 6 -->
Each workload defines a conservative canonical key (§4). W-PR uses repository + governance-policy
version + verifier-output digest + normalized diff; W-Tran uses source segment + language pair +
policy version; W-Sugg uses prior-text window + prompt template + policy version. The resulting
keys require exact matches over normalized representations rather than semantic nearest-neighbor
searches. Appendix B gives the normalization rules and verifier-output digest.
  Reuse writes a new record. A cache hit creates a new authorization event rather than redirecting
  the action to an old event. The fresh record binds the current context-snapshot hash, artifact hash,
  governance-policy version, and ledger prefix. The record also contains the prior decision’s ledger
  offset, the canonicalizer version that established equivalence, and the credential-freshness result.
  Its pointer must resolve, transitively, to a non-derived HUMAN or policy-declared automation
  root within the pinned prefix; a derived record cannot source another derived record. The ACT
  adapter validates this new record as if a human had just resolved the barrier. The equivalence
  proof links the new record to the prior decision.

These exact keys are purposefully conservative. A cache hit is safe only when the key contains every
decision-relevant input or a verifier covers any omitted input. Within the reuse path, a cache miss
returns the decision to human review; it never authorizes the action. At a 0% exact-match rate, reuse
saves no labor, while the commit check, audit record, and replay guarantees remain unchanged.

3.2   Optional Automation

The optional automation layer records why the workflow invoked human review, including failed
checks, applicable rules, and the resulting decision. A separate difference log records changes
between system proposals and human approvals or edits. The resolution policy may use the log to
reduce human review and measure disagreement with recorded decisions. Neither record is required
by the commit predicate. Disagreement is a proxy for review outcome, not a measure of correctness.

Failure attribution. These records make three failure modes easier to trace. Over-broad canoni-
calization maps different contexts to the same key and can apply an earlier decision where it does
not belong. A misplaced barrier leaves a runtime path outside the validated plan, so the supplied
DAG appears covered while execution is not. Over-broad automation applies a rule beyond the cases
checked by its verifier. The ledger records the key, path, and rule used for each resolution, which
helps isolate the mechanism behind a disagreement. The W-Tran result in §5.3 illustrates the third
case.

Automation rules. An avoidance rule is a versioned fast path, so the policy must still define its
safe scope. The rule may suppress a future invocation only when the policy declares its cohort,
verifier coverage, unchecked failure modes, and rollback or reversion procedure. A “docs-only
auto-merge” rule, for instance, might bypass HUMAN only when the modified files belong to a
predefined allowlist and all secondary validation checks pass. Changes touching authentication,
cryptography, dependency manifests, or privileged deployment scripts remain ineligible. A parallel
rule for W-Tran bypasses review only when the segment is shorter than a length cap, glossary and
structural checks pass, and the source domain belongs to a predeclared low-risk cohort. Declared
coverage, not observed agreement, makes the rule auditable.

Learning from reviewer corrections. The difference log pairs system proposals with human
approvals or edits. Recurring fixes, such as terminology corrections in translation or formatting
changes in pull-request review, can become automated VERIFY checks. A new automation rule must
still declare its scope and verifier coverage; observed agreement alone does not authorize it.

Resolution policy. Given a barrier and the pinned governance policy, the resolution policy chooses
human review, decision-cache reuse, a policy-authorized automation rule, or escalation. The ledger
records the choice, the policy inputs, and the policy version. Our evaluation sweeps three configura-
tions: Fresh review, Cache only, and Cache + rules. Learning-to-defer methods can replace the
resolution policy without changing the commit predicate if they choose from the same actions.




                                                  6

<!-- page 7 -->
Table 1: Public trace workloads used in the evaluation. A = approve, R = reject, E = edit; ✓ = present,
– = absent. None includes native credential proofs.
                                 Traces    Decisions    Time    ∆    Credential proofs
                    W-PR         33,056      A/R         ✓      –            –
                    W-Tran      236,532      A/E         –      ✓            –
                    W-Sugg        1,447     A/E/R        ✓      ✓            –

4     Workloads
The workloads apply the same contract to different review decisions. Table 1 summarizes public
traces for code review, translation, and writing assistance. W-PR (AIDev-pop Li et al. [2026])
captures agent-authored GitHub PRs reviewed before merge to a protected branch. Its canonical
key is the tuple in §3.1, and an automation rule enables a docs-only bypass. W-Tran (Wikimedia
ContentTranslation Laxström et al. [2015]) records MT drafts post-edited section-by-section before
publication. Semantic adequacy is broader than exact diff equivalence, which makes it the hardest
workload for conservative reuse. W-Sugg (CoAuthor Lee et al. [2022]) records keystroke-level
accept/reject/edit on writing suggestions before submission. Its stakes are lower, but its replay signal
is finer-grained. The workloads therefore span distinct review contexts while sharing one commit
predicate.

5     Evaluation on Trace-Backed Workloads
We measure avoidance and disagreement under conservative reuse and rule-based bypass, with
separate validator and replay-hash checks. Because the public traces lack native reviewer credential
proofs, cache-only avoidance measures context-recurrence reuse potential under conservative canoni-
calization, not validated reuse under the full credential-checked contract. Each counterfactual uses a
frozen decision context so that only the resolution-policy configuration changes.

5.1   Methodology

We evaluate the three workloads from §4: W-PR (33,056 traces), W-Tran (236,532), and W-Sugg
(1,447). The conversion pipeline assigns an explicit governance-policy version to every converted
trace. We restrict counterfactual conclusions to fixed recorded contexts. The conversion is mechanical:
W-PR uses normalized PR diffs and verifier-output digests, W-Tran uses the source segment and
language pair, and W-Sugg uses the prior-text window and prompt template. The active automation
rules are the docs-only PR rule and low-risk translation rule sketched in §3.2; W-Sugg has no active
rule. The workload mappings supply the fixed inputs for the policy sweep.

Baselines and metrics. The policy sweep compares Fresh review, Cache only, and Cache + rules
(§3.2). We process records chronologically for W-PR and W-Sugg, where timestamps exist, and use
dump order as a chronology proxy for W-Tran. Only past decisions populate the cache; we permit no
look-ahead reuse. This ordering keeps each reuse decision within the evidence available at that point
in the trace.
Fresh review is the operational baseline for the sweep. We do not compare against a live deployed
pipeline, such as GitHub branch protection plus agent gates, or against a learned deferral base-
line Madras et al. [2018], Mozannar and Sontag [2020], Lykouris and Weng [2024]. The experiments
therefore test internal failure-mode attribution and auditability, not performance against deployed
pipelines. Headline metrics are validator accuracy (correct acceptance of unfaulted synthetic plans
and rejection of faulted ones), artifact coverage (the fraction of traces with recorded artifacts), replay-
hash equality among traces with artifacts (§5.4), avoidance rate (the fraction of reviews skipped),
and disagreement rate (the fraction of resolution-policy decisions that differ from recorded human
decisions). We report disagreement over all traces and among avoided cases. Capability-check
numbers remain synthetic predicate sanity checks rather than measurements of real authorization
failures.




                                                    7

<!-- page 8 -->
30       W-PR
 Group          Metric                          W-PR W-Tran            W-Sugg                                   W-Tran
                                                                                                       25       W-Sugg
 Plan validator (synthetic DAGs)




                                                                                   Disagreement (\%)
                 Validator accuracy†             1.000 (999/999 synthetic DAGs)                        20
 Artifact-hash round-trip                                                                              15
                 Artifact coverage                100% 92.1%               100%
                 Replay match                     1.000    1.000           1.000                       10
 Resolution-policy sweep
 Cache only      Avoidance                        0.9% 16.8%              72.0%                         5                                                No-Reuse
                 Disagreement                    0.04%      5.3%          27.6%                                                                          ADB-only
                                                                                                        0                                                ADB+XDB
 Cache + rules Avoidance                          8.5% 25.0%              72.0%
                 Disagreement                      0.1% 10.6%             27.6%                             0     10     20    30    40        50   60      70
 Dataset audit                                                                                                                Avoidance (\%)
                 Gov.-policy version assigned     100%     100%            100%
                 Native credential proof present     0%
                                                             Figure 2: Avoidance–disagreement
                                                              0%             0%
                                                             curve for Fresh review, Cache only,
Table 2: Main trace-backed results. † Validator accuracy and Cache + rules. Connected points
is the accept/reject rate on synthetic faulted and unfaulted are sweep configurations, not opti-
DAGs, not a per-workload bypass rate. Replay match is hash mized Pareto points.
equality among traces with recorded artifacts; public traces
contain no native credential proofs.

5.2    Avoidance–Disagreement Curve

Table 2 reports the validator, artifact-hash round-trip, sweep, and dataset-audit results. Figure 2
plots the avoidance–disagreement curve. Cache-only avoidance ranges from 0.9% (W-PR) to 72.0%
(W-Sugg), with overall disagreement ranging from 0.04% to 27.6%. Recurrence and avoidance
match to within rounding, which separates canonicalizer limits from workload repetition.
Adding rules raises avoidance to 8.5% / 25.0% / 72.0%. W-PR gains at ∼0.1% overall disagreement,
W-Sugg gains nothing, and W-Tran doubles overall disagreement to 10.6%. Conditional disagree-
ment among avoided reviews is ∼1% for W-PR with cache and rules, ∼42% for W-Tran with cache
and rules, and ∼38% for W-Sugg with cache alone. The W-Tran and W-Sugg configurations are
diagnostic stress points rather than deployable bypass policies. Here, disagreement means divergence
from the recorded review outcome. Severity differs by workload: W-PR and W-Sugg decisions are
largely reversible, while W-Tran publishes externally visible content. Disagreement does not bound
severity-weighted loss in either direction; severity-weighted analysis belongs at deployment.

5.3    Attributing the W-Tran Disagreement Spike

We use the W-Tran Cache + rules configuration to attribute disagreement to one bypass rule. Cache
only contributes 16.79% avoidance at 5.35% overall disagreement. The rule adds 8.21 percentage
points of avoidance and 5.20 percentage points of overall disagreement. The bypassed cohort
therefore has roughly 63% conditional disagreement (5.20 / 8.21). The combined configuration has
roughly 42% conditional disagreement among all avoided reviews. In isolation, the rule is an unsafe
class-level bypass. Ledger entries identify the rule as the source of the added disagreements.
A keyword-pattern audit examines the 25,004 disagreements among cases avoided by the cache-
and-rules configuration. The set includes all avoided-case disagreements, not only the ∼12,300
attributable to the rule. The audit labels 3,444 cases (13.8%) with three failure modes that the rule’s
declared verifier coverage (glossary adherence, segment length, and structural consistency) does
not detect: disfluency (1,768 cases where humans smoothed MT output that passed the verifier),
reordering (1,531 cases where humans moved phrases), and terminology (145 cases of domain-
specific word choice). The remaining 86.2% are unclassified. Because we did not run a manual
precision/recall audit, these labels are illustrative examples rather than a taxonomy.

Interpretation. The W-Tran rule applies beyond the safe scope declared in §3.2. The ledger
supports internal attribution, but the experiment does not show that a deployed pipeline would miss
the same failures.

5.4    Contract Checks

Coverage-validator unit test. We ran the coverage validator on 999 author-generated synthetic
acyclic plan DAGs across 333 branching topologies, with three injected fault classes: missing barrier,


                                                                   8

<!-- page 9 -->
wrong-kind barrier, and partial-coverage barrier. The validator produced 0 false accepts and 0
false rejects. The measurement is a coverage-algorithm unit test under the injected fault model.
Cyclic plans (retry loops and alternate-reviewer loops) must be unrolled into finite DAGs for each
transaction. The test does not measure real-world bypass resistance, credential confinement, or
ACT-adapter security.

Replay-hash fidelity. For traces with recorded artifacts, Playback replay reproduced the recorded
content hash in 252,386/252,386 cases (artifact coverage 100% / 92.1% / 100%, where the 7.9%
W-Tran gap is null source-dump targets). The replay-hash result verifies content-addressed artifact
reconstruction only; it does not test live-endpoint replay or reviewer-UI fidelity.

Synthetic capability-predicate sanity check. We hash trace ids into a 75/10/10/5
valid/missing/wrong-role/expired distribution and verify that the capability-sufficiency predicate
blocks every state except valid. Block rates (30.0% / 28.9% / 16.7%) are artifacts of the synthetic
assignment. The predicate blocked every synthesized invalid state; these rates do not represent
real-world authorization failures (Appendix B).

6   Discussion
Command-time controls. Command-time controls do not replace commit-time approval. Cursor
and Claude Code already use permission prompts, allowlists, and audit logs to gate side effects
when commands run Betts et al. [2026], Anthropic [n.d.], and the guarded-commit design retains
those controls. They do not, however, store approval as workflow state, so their logs alone cannot
reconstruct what the approver saw or which policy version was in force. A barrier also becomes
unenforceable when the agent process holds a credential broad enough to act directly. Commit-time
coverage therefore depends on routing the action through a credential-confined ACT adapter (§2).

Relation to BPM and durable workflows. BPM research has long studied approvals, routing,
and process structure Hollingsworth [1995], van der Aalst et al. [2003], van der Aalst [2013].
The guarded-commit contract covers human decisions over dynamically assembled LLM context,
including retrieval results, model outputs, tool traces, and intermediate artifacts. The ledger preserves
those decisions for replay, and the adapter guards only irreversible actions. An ordinary workflow
engine can host these checks without providing ACID execution for the agent loop (§3).

Relation to uncertainty gating and learning-to-defer. Deferral methods Geifman and El-Yaniv
[2017, 2019], Madras et al. [2018], Mozannar and Sontag [2020], Lykouris and Weng [2024] may
match or improve the avoidance–disagreement curves reported here. They choose when to defer; they
do not by themselves record what the reviewer saw or the policy version used at commit. A deferral
method can therefore serve as the resolution policy while the commit check retains barrier coverage,
ledger-prefix pinning, and capability-checked reuse (§3.2).

Limitations and open empirical questions. The contract establishes that an action is covered
by a policy-valid resolution over recorded evidence; it does not establish that the reviewer, policy,
or automation rule made the correct decision. The guarantee also depends on complete evidence
schemas and an adapter that cannot be bypassed. The contract adds little when an existing pipeline
already provides equivalent evidence snapshots, policy and ledger pinning, derived-approval reuse,
and attribution for bypass-rule disagreements. Coverage rules that exclude safe automation need
revision. A deferral method that supplies replayable approval state and commit validation without
explicit coverage semantics would weaken the case for this design.

7   Conclusion
Guarded commit makes human approval enforceable workflow state. Before an irreversible action,
the adapter checks path coverage, policy and ledger-prefix pinning, artifact identity, and the validity of
any reused or automated decision (§3). Public traces contain enough recorded contexts and artifacts to
reconstruct the workload-side records when those artifacts are present; plan validation and capability
checks remain synthetic. We have not yet compared deployment performance or severity-weighted


                                                    9

<!-- page 10 -->
outcomes (Appendix C). Within that scope, the design specifies the state and checks required before
an irreversible action commits.