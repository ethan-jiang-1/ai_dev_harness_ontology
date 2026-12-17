
Appendix

A    Baseline Coverage of the Four Commit-Time Clauses
Table 3 compares existing systems against four commit-time clauses: executed-path coverage, policy
and ledger pinning, artifact identity, and a derived reuse record. None of the agent stacks, policy-as-
code tools, or workflow engines we surveyed combines all four clauses out of the box. Configuring
BPM or Temporal engines may close individual gaps. The guarded-commit layer enforces all four
clauses over one ledger.

Table 3: Representative baseline support for the four commit-time clauses. C1 : executed-path witness;
C2 : policy/ledger pinning; C3 : artifact binding; C4 : derived reuse record. ✓ means supported by
design, ◦ means partial or configurable, and – means not provided.
        System                                                               C1   C2    C3    C4
        GitHub branch-protection + Copilot agent                             ◦     –     ◦     –
        Claude Code / Cursor permission systems Betts et al. [2026], An-     –     –     –     –
        thropic [n.d.]
        CommitGuard / OPA-style policy-as-code                               ◦     –     ◦     –
        BPM / Temporal-style durable workflow Hollingsworth [1995],          ◦     ◦     –     –
        van der Aalst et al. [2003], van der Aalst [2013]
        SWE-agent software-engineering agent Yang et al. [2024]              –     –     –    –
        ChatGPT Workspace Agent action controls                              –     –     –    –
        Guarded-commit layer                                                 ✓     ✓     ✓    ✓


B    Guarded-Commit Implementation Details
Replay modes. We define four replay modes that progressively relax determinism: Playback
renders the stored trace as-is with no re-execution; Tool-Stub re-runs workflow steps but uses recorded
outputs for external calls; Retrieval-Stub re-executes retrieval live and stubs remaining external
calls; Live Re-run re-executes everything against live endpoints. We evaluate Playback. Tool-
Stub and Retrieval-Stub match Playback in trace-backed mode because they consume immutable
content-addressed blobs. Live Re-run requires live endpoints and is outside this paper’s evaluated
scope.

Canonicalizer construction. For W-PR, the canonical key is (repository, governance-policy ver-
sion, verifier-output digest, normalized diff). The normalized diff is a canonical patch representation:
stable file ordering, normalized line endings and metadata, deterministic hunk identifiers, and policy-
declared treatment of whitespace (preserved unless the workload’s governance policy declares it
decision-irrelevant for the file type). The verifier-output digest hashes the CI summary and static-
analysis results that the reviewer is expected to inspect, so reuse fires only when verifier evidence is
also bytewise equivalent. For W-Tran, the key is (source segment, language pair, governance-policy
version). For W-Sugg, the key is (prior-text window, prompt template, governance-policy version).
The keys are sound only when the workload’s governance policy declares all decision-relevant evi-
dence either included in the canonical key or covered as a verifier precondition. The decision cache
also stores the full prior record so the barrier UI can display the original review context when a match
is found.

Capability-gated reuse synthesis. Public traces lack native credential proofs, so we synthesize
a per-trace credential state by hashing the trace identifier into one of four buckets: valid (75%),
missing (10%), wrong-role (10%), expired (5%). The synthesis is uniform across workloads. The
capability-sufficiency predicate (§3.1) treats anything other than valid as insufficient and blocks reuse.
Block rates (30.0% / 28.9% / 16.7% for W-PR / W-Tran / W-Sugg) differ from the underlying 25%
miscredential rate because reuse candidates are not uniformly distributed across credential states once
the cache fills with the first-seen credential per canonical key. The synthetic rates test whether the
predicate rejects invalid credentials. They do not estimate authorization-failure rates in the underlying
datasets. A workload-aware credential schema (CODEOWNERS-style roles for W-PR, language-pair
authorization for W-Tran) is left to deployment.


                                                   12

<!-- page 13 -->
C    Deployment Patterns and Open Problems
Credential confinement deployment patterns. Credential confinement makes the commit predi-
cate enforceable by keeping the irreversible-action credential in the ACT adapter rather than the agent
process. The credential may be a GitHub merge token, a CMS publish key, or a submission API
secret. Deployment can enforce this boundary with capability-scoped tokens, network-layer egress
restrictions, or OS sandboxing. With capability-scoped tokens, the transaction manager mints a
short-lived token bound to the (workflow-transaction id, protected ACT node, artifact pre-hash) tuple,
and only the adapter holds it. With network-layer restriction, agent processes cannot reach merge,
publish, or submit endpoints directly; a commit-validating proxy forwards calls only after validating
a barrier-resolution record. With OS sandboxing, agent tools have no filesystem or network access to
the credential and expose a single RPC for requesting ACT. A compliant deployment leaves no path
to the irreversible API outside the adapter, and a production system may combine these mechanisms.

Open problems. Evidence selection for human reviewers remains an open causal problem. Context
selection, ordering, and density could be learned from the ledger, but the ledger records only what
reviewers saw and decided, not what they would have decided under a different presentation.
Cost-aware deferral requires a richer action space than the present rule sweep. A policy could choose
among automate, reuse, route, and escalate while accounting for failure costs, queueing dynamics,
and SLA bounds Madras et al. [2018], Mozannar and Sontag [2020], Lykouris and Weng [2024]. A
direct comparison would test the rule-based selector against learned deferral under the same commit
predicate.
Safe non-exact matching could increase reuse beyond exact hashing. Candidate methods include AST
normalization, bounded delta allowlists, and compound model-based verifiers. Any such method
must preserve the artifact and context guarantees in the commit predicate.
Sound canonicalization and replay remain separate technical problems. For canonicalization, the
target is the smallest semantic equivalence that improves W-Tran or W-Sugg reuse without raising dis-
agreement. For replay, the corresponding problem is live-endpoint execution under nondeterministic
tools.
Quorum approvals require a broader barrier model. A single-resolver barrier can extend to k-of-n
approvals or role-disjoint cuts (code-owner ∧ security-reviewer ∧ legal) over multiple typed barrier
nodes. The four-condition predicate generalizes, but the resolution policy must address reviewer
independence, conflicts of interest, cascading escalation, and multi-resolver canonicalization.
Comparative measurement requires a deployed baseline. A direct test would compare a guarded-
commit deployment with a separate approval pipeline, such as GitHub branch protection plus Copilot
cloud-agent gates, on the same workload. The comparison should measure attribution recall on
rule-bypass disagreements, time to attribute post-publish reverts, and credential-validated reuse rate.




                                                 13