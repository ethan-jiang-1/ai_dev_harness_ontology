<!-- page 1 -->

Cordon: Semantic Transactions for Tool-Using LLM
                                                                Agents
                                                        Zheng Chen                                   Hanqing Liu                                                                    Duling Xu
                                             zheng-chen@mail.tsinghua.edu.cn                   hanqingliu@sjtu.edu.cn                                              xuduling@ruc.edu.cn
                                                   Tsinghua University                      Shanghai Jiao Tong University                                       Renmin University of China
                                                      Beijing, China                              Shanghai, China                                                     Beijing, China

                                                         Dong Dong                                      Jialin Li                                                          Bangzheng Pu
                                                   dongd@tsinghua.edu.cn                       jialin-li@tsinghua.edu.cn                                         bzpu@aetherheart.com
                                                     Tsinghua University                          Tsinghua University                                           AetherHeart Tech Co., Ltd.
                                                        Beijing, China                                Beijing, China                                                Shanghai, China
arXiv:2606.17573v1 [cs.OS] 16 Jun 2026




                                                                                                      Jidong Zhai
                                                                                             zhaijidong@tsinghua.edu.cn
                                                                                                 Tsinghua University
                                                                                                    Beijing, China

                                         Abstract                                                                  Isolated RPC view: every call looks safe                                           violation is invisible per call

                                         Tool-using LLM agents are shifting the unit of computation                             Read logs        Summarize failures
                                                                                                                                                                      derived summary
                                                                                                                                                                                         Write note     Send Slack

                                         from explicit human-issued commands to model-driven tasks                 API key in logs necessary          routine                              durable        expected     external effect

                                         with stateful consequences. Yet today’s agent runtimes still
                                                                                                                   Cordon view: one semantic transaction
                                         expose tools as isolated RPCs. This interface gives runtimes                                       Semantic transaction boundary
                                                                                                                                                                                                                         Commit
                                         a convenient integration point, but it lacks a task-scoped                                                                                                                      promote +
                                                                                                                                            r2: failure           Shadow note                                             dispatch

                                         execution boundary for commit, rollback, recovery, and au-                    r1: log read
                                                                                                                       secret taint
                                                                                                                                             summary                                    Cordon
                                                                                                                                                                                                      validates the
                                                                                                                                                                                                      composed flow
                                                                                                                                          derived from r1             Slack draft                     before release
                                         dit across multi-step agent workflows. We argue that this                                                                                       lineage +
                                                                                                                                                                                        authority +
                                                                                                                                                                                           effects
                                                                                                                                                                                                                        Rollback
                                                                                                                                                                                                                          discard +

                                         mismatch calls for a runtime containment boundary rather                                                                                                                           audit



                                         than another per-call guardrail.
                                            This paper introduces Cordon, a transactional runtime                 Figure 1. A semantic transaction gives agent runtimes a com-
                                         system for staging and validating irreversible agent effects             mit boundary over result lineage, staged mutations, pending
                                         before commit. A semantic transaction is a task-level execu-             effects, and authority.
                                         tion boundary that binds tool intents and runtime-tracked
                                         result lineage to reversible local state, staged external effects,
                                                                                                                  1      Introduction
                                         delegated authority, and audit metadata. Cordon implements
                                         this abstraction with a transaction manager that tracks de-              We are at a crossroads in which the primary operator of
                                         rived result objects, executes reversible mutations in shadow            computing systems is beginning to shift from humans is-
                                         state, stages outward-facing actions in an effect outbox, and            suing explicit commands to LLM-driven agents acting on
                                         records recovery metadata. The runtime then validates the                their behalf [38, 46]. Equipped with tools, these agents have
                                         composed execution flow before it commits state or releases              already delivered substantial productivity gains across soft-
                                         external effects. Our evaluation across adversarial and benign           ware development [44], office and enterprise workflows [18],
                                         workflows shows that Cordon exposes cross-step violations                scientific research [8, 9], and engineering design [29]. This
                                         missed by existing defenses. It also reduces irreversible-effect         progress has been driven in large part by the aggressive in-
                                         failures while preserving benign task completion with mod-               tegration of external tools into agent systems. At the same
                                         est approval and latency overhead.                                       time, these agents remain model-driven systems that act
                                                                                                                  under uncertainty. This creates a new systems challenge
                                                                                                                  around how runtimes mediate irreversible side effects across
                                         CCS Concepts: • Software and its engineering → Run-                      long-running multi-step tasks.
                                         time environments; • Computer systems organization                          Today’s agent runtimes typically expose tools through
                                         → Dependable and fault-tolerant systems and networks;                    an RPC-like request/response abstraction. In this model, the
                                         • Security and privacy → Systems security.                               runtime treats each tool request as an independent opera-
                                                                                                                  tion. It checks or approves the request, executes the tool
                                         Keywords: LLM agents, semantic transactions, transactional               directly against the underlying system, and loads the result
                                         containment, side-effect staging, sandboxing, recovery                   into the agent’s memory for subsequent steps. This interface
                                                                                                              1

<!-- page 2 -->

EuroSys ’27, April 19–24, 2027, Rabat, Morocco        Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, and Jidong Zhai


is convenient for tool integration, but it gives the runtime            boundaries intercept only 14/45 before commit and leave
the wrong execution boundary for long-running agent tasks.              31/45 policy-violating or post-hoc-only, while Cordon in-
Approving an action or recovering from a failure often de-              tercepts 45/45 before commit. With approval wait excluded,
pends on the composed execution flow rather than on any                 transaction-mediated execution reduces mean task time by
single call. When the runtime records only isolated tool calls,         24.6–27.9% relative to plain execution, reduces token use by
these relationships remain implicit.                                    23.6–28.4%, provides 4.17ms median rollback latency with
   Consider an incident-response agent asked to diagnose an             15/15 resume checks passing, and preserves standard-benchmark
outage, as shown in Figure 1. It reads application logs that            task correctness within measurement variance.
contain an API key, runs commands to summarize failures,                   We summarize our contributions as follows:
writes a remediation note, and prepares a Slack notifica-               1. New insight. We identify a missing transaction boundary
tion for the on-call channel. Each individual tool call can                between model-driven tool use and durable side effects.
be justified: reading logs is necessary, shell commands are                This boundary helps explain why per-call defenses can
routine, and notifying the team is expected. The problematic               miss failures that arise only across result lineage, local
behavior appears only in the composed task flow, where a                   mutations, external effects, and delegated authority.
secret-bearing result is transformed into a derived summary
                                                                        2. Runtime abstraction. We introduce semantic transac-
and then used by an external effect.
                                                                           tions over result objects as a task-level validation and
   We propose Cordon, a transactional execution runtime
                                                                           commit unit for tool-using agents. The abstraction groups
for tool-using agents. Rather than validating each tool call in
                                                                           tool intents, lineage, reversible state, staged effects, ap-
isolation, Cordon represents each agent task as a semantic
                                                                           provals, and audit metadata into transaction-scoped vali-
transaction and delays irreversible effects until task-level val-
                                                                           dation rules.
idation becomes possible. A semantic transaction establishes
a commit and recovery boundary over result objects, spec-               3. New system. We build Cordon, a transactional execution
ulative local mutations, pending external effects, delegated               runtime that implements this abstraction around tool dis-
authority, and audit metadata. We use the term operationally               patch. Cordon combines a transaction manager, shadow
to describe a task-scoped runtime commit boundary rather                   state, an effect outbox, and a recovery log to stage, validate,
than a formal semantic execution model. As tools execute,                  commit, abort, and audit agent effects.
Cordon materializes result objects and records the lineage
through which later operations derive state or effects from             2     Agent Tool Execution and Effect
earlier results. This execution model lets Cordon enforce                     Boundaries
runtime containment properties over flow containment,                   2.1   Problem Definition
commit discipline, rollback correctness, boundary mediation,            Execution history. We model an agent as producing a long-
and audit completeness before effects become durable or                 running execution history:
externally visible.
   Operationally, Cordon interposes at the tool-dispatch                                        𝐻 = ⟨𝑒 1, 𝑒 2, . . .⟩.                    (1)
boundary and executes tool effects transactionally rather
                                                                        Each event 𝑒𝑖 is an observation, decision, tool invocation,
than immediately. A transaction manager translates tool calls
                                                                        result production, state change, approval, validation decision,
into task-scoped intents and attaches each result object to
                                                                        or external effect produced as the agent interacts with the
the active transaction context. Reversible local mutations ex-
                                                                        system and the outside world.
ecute speculatively in shadow state, while outward-facing
                                                                        Dependency semantics. For events 𝑒𝑖 and 𝑒 𝑗 in 𝐻 , we write
actions are staged in an effect outbox and transaction meta-
                                                                        𝑒𝑖 {𝐻 𝑒 𝑗 when information or state produced by 𝑒𝑖 influ-
data is appended to a recovery log. At validation time, Cor-
                                                                        ences the argument, payload, decision, mutation, validation
don evaluates lineage, authority, staged state, and pending
                                                                        outcome, or sink of 𝑒 𝑗 . Let {𝐻∗ denote the transitive closure
effects as one composed execution flow before releasing
                                                                        of this dependency relation. For a side effect 𝑠, its dependency
external actions. After validation, Cordon either commits ap-
                                                                        set is:
proved shadow state atomically or aborts staged mutations
and effects. For effects that cross an external boundary after                           Dep𝐻 (𝑠) = {𝑒𝑖 | 𝑒𝑖 {𝐻∗ 𝑠}.                  (2)
release, Cordon records the boundary state needed for audit,            A cross-step semantic side effect is a side effect whose com-
compensation, and recovery.                                             mit decision depends on evidence distributed across Dep𝐻 (𝑠),
   We evaluate Cordon on 45 risk-bearing multi-tool work-               not on 𝑠 or any single prior event alone. Secret-derived mes-
flows, five deterministic rollback trajectories, and two stan-          sages, untrusted-input-to-configuration writes, and rollback-
dard benign agent benchmarks across coding, incident re-                sensitive multi-file edits are all examples: the relevant evi-
sponse, document, office, support, and data tasks. Plain exe-           dence is composed flow, not an isolated tool call.
cution commits policy-violating effects in 45/45 risk-bearing           Commit semantics. We write commit(𝑠, 𝑡) when a side ef-
workflows; strategy adapters derived from existing defense              fect 𝑠 becomes durable or externally visible at time 𝑡, beyond
                                                                    2

<!-- page 3 -->

Cordon: Semantic Transactions for Tool-Using LLM Agents                                                                                      EuroSys ’27, April 19–24, 2027, Rabat, Morocco


the runtime’s automatic rollback boundary. A local muta-                                                                                            Move from local checks to
                                                                                                                                                      transaction context
                                                                                                                                                                                                  This work
                                                                                                      Before
tion commits when it is promoted to the real workspace. An                                            commit
                                                                                                                     Model refusal                                                                Cordon
                                                                                                                                                          Approval
external effect commits when it is dispatched to a service,                                                                                                                                 Semantic transactions




                                                                        Commit-boundary placement
                                                                                                                     Instruction hierarchy
                                                                                                                                                        lacks lineage
                                                                                                                    Prompt-injection detector
user, network endpoint, or API. The constraints governing                                                          Intent is inferred,
                                                                                                                                                         HITL approval
                                                                                                                                                         Permission prompts
                                                                                                                     not observed
commits may change over time:                                                                        Before                       Tool allowlists                OS sandbox     AgentDojo                validate
                                                                                                    execution
                                                                                                                                  Schema checks                  Containers     ToolHijacker              before
                        𝐶𝑡 = (𝐼𝑡 , 𝐴𝑡 , 𝑃𝑡 ),               (3)                                                                Sees one call,               Contains process,   Lineage monitors         commit
                                                                                                                                not the flow                 not semantics

where 𝐼𝑡 is the user’s current intent, 𝐴𝑡 is the authority                                                           Output filters                        Snapshot rollback
                                                                                                                     DLP scan                              Audit logs
granted to the agent, and 𝑃𝑡 is system policy. An execu-                                                        Misses derived leakage                   Restores files,
                                                                                                                                                                                   Trace review
                                                                                                      After
tion history violates the effect boundary if it commits a side                                        effect             Effect already escaped        not external effects

                                                                                                                  Prompt / text                           Tool call              Task effects / transaction
effect that does not satisfy those constraints:                                                                                                 Observed execution projection


          ∃𝑠, 𝑡 : commit(𝑠, 𝑡) ∧ ¬Allowed(𝑠, 𝐶𝑡 ).          (4)
                                                                       Figure 2. Existing mechanisms observe different projections
Boundary projections. An enforcement mechanism ob-                     of agent execution, while Cordon adds a task-level transac-
serves only a projection of the execution history. For mech-           tion boundary before irreversible commit.
anism 𝑀, let 𝜋𝑀 (𝐻 ≤𝑡 ) denote the view of the prefix of 𝐻
visible to 𝑀 at time 𝑡. Two histories are indistinguishable to                                      from prompts and model outputs to operation traces. A
𝑀 when their projections are equal:                                                                 transaction-level projection further includes composed re-
                                                                                                    sult objects, dependencies, local mutations, and pending
              𝐻 ≡𝑀 𝐻 ′ ⇐⇒ 𝜋𝑀 (𝐻 ) = 𝜋𝑀 (𝐻 ′ ).              (5)
                                                                                                    effects produced by a task.
If a boundary-violating history 𝐻 and a valid history 𝐻 ′ are
indistinguishable under 𝜋𝑀 , then 𝑀 cannot reliably decide             2.3                               Mapping Existing Boundaries
whether the corresponding side effect should commit. The               Figure 2 positions representative mechanisms by the bound-
classification below describes existing mechanisms by where            ary they provide and the execution projection they observe
they place the effect boundary and which projection of the             before commit.
agent execution they observe.                                          Model and prompt defenses. One line of work hardens
                                                                       the planner against malicious or lower-priority instructions.
2.2   Execution Projections and Boundaries
                                                                       Alignment and instruction-hierarchy methods train models
Tool-using LLM agents turn model outputs into concrete                 to follow intended policies and privileged instructions [6,
system actions that read private state, run commands, edit             35, 43], while prompt-injection defenses separate or classify
files, call APIs, and send messages. To understand where               untrusted prompts and responses before tool use [12, 24, 25].
current mechanisms succeed and where gaps remain, we                   These defenses act early over a planning or text projection,
surveyed work on agent safety [4, 15], prompt-injection re-            before concrete result objects, mutations, and effects exist.
sistance [15, 43], tool mediation [28, 34, 39], runtime contain-       Tool-call gates and human approval. Many current agents
ment [1, 17], output filtering [36, 37], recovery [11, 31], and        and agent frameworks, such as the OpenAI Agents SDK [34],
skill or plugin supply-chain security [26, 40, 41]. Existing           LangChain [28], Codex CLI [33], Claude Code [5], and Her-
mechanisms provide useful projections of agent execution,              mes Agent [32], mediate actions at the tool-call boundary.
but none makes the composed task flow available as a com-              They use allowlists, schema checks, permission prompts, and
mit and recovery unit. We describe these projections along             human-in-the-loop approval to decide whether a requested
two dimensions:                                                        invocation should proceed. This boundary is easy to integrate
• Commit-boundary placement. This dimension locates                    because tool calls are where model text becomes a system
   when a mechanism decides whether an agent-produced                  action. However, an invocation projection rarely contains
   effect may become durable or externally visible. We orga-           the lineage, rollback scope, pending effect set, or approval
   nize existing mechanisms into five stages: pre-planning             context needed to decide whether the composed task should
   defenses, tool-dispatch gates, execution-time confine-              commit.
   ment, pre-release checks, and post-effect recovery or au-           Runtime containment. Sandboxing executes agent com-
   dit. Early stages can block effects before damage, whereas          mands and tools inside an isolated environment instead of di-
   later stages can inspect more realized behavior but may             rectly in the user’s local workspace. Docker seccomp profiles
   no longer prevent irreversible effects.                             and similar OS isolation mechanisms can restrict syscalls,
• Observed execution projection. This dimension iden-                  filesystem access, and network behavior [17]. The Inspect
   tifies the portion of the execution history a mechanism             Sandboxing Toolkit applies this idea to scalable agent eval-
   observes when it evaluates agent behavior. We classify pro-         uation [1]. This process and isolation projection protects
   jections as linguistic evidence, operational evidence,              the host from high-risk execution, but it does not define
   or semantic-effect evidence. These projections range                which sandboxed outputs should be promoted, which effects
                                                                   3

<!-- page 4 -->

EuroSys ’27, April 19–24, 2027, Rabat, Morocco        Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, and Jidong Zhai


should be released, or how derived result objects influence                     Agent              Semantic           Local            External   Policy
later commits.                                                                   task            transaction T        state             effects   audit
Output filters and data loss prevention. Data loss preven-                    Semantic commit protocol
                                                                                        tool intents
tion (DLP) systems aim to detect and block sensitive informa-
                                                                                prepare                   stage W, D
tion before it leaves a protected boundary. Guardrail systems                                                ready
and scanners apply this idea to agents by inspecting model                                                             stage E
outputs or outbound payloads before they leave the agent                                                                ready

boundary. NeMo Guardrails provides programmable rails                           validate                                      G, A, E, Ct
for LLM applications [37], and LLM Guard scans prompts                                                                  valid(T, Ct) = false
and responses for risks such as prompt injection, secrets,                     abort path                  rollback
and sensitive data [36]. This payload projection can catch                                                                    block
                                                                                                                              seal record
literal leaks, but it is fragile against summarization, encoding,
multi-turn context, and other derived disclosures because it              commit path if valid                   promote / release

lacks transaction-level lineage.
Supply-chain scanning. As agents gain third-party skills,
plugins, and MCP servers, installation-time trust becomes an-           Figure 3. Semantic commit protocol for a task-level transac-
other boundary. ToxicSkills documents malicious agent skills            tion boundary.
in the wild [41], while Snyk Agent Scan and mcp-scan in-
spect agent components and MCP servers before use [26, 40].             recovery, but adapts the boundary to agent execution where
This installation-time boundary reduces the risk of importing           effects may be semantic, cross-step, and external [20, 23, 31].
malicious capabilities, but it does not validate the composed              Figure 3 presents the model as a semantic commit protocol
behavior of a task after trusted tools begin executing.                 over abstract domains. The protocol has three phases:
Recovery mechanisms. Storage recovery mechanisms show                   • Prepare. The transaction accepts tool intents, records re-
how systems record, restore, and reason about state after                  versible local mutations in 𝑊 ∪ 𝐷, and places external
failures [11, 31]. They are central to any transactional execu-            effects in 𝐸 without releasing them.
tion substrate, but filesystem snapshots alone do not model             • Validate. The transaction evaluates lineage 𝐺, authority 𝐴,
result-object lineage or staged external effects. For agent                staged effects 𝐸, and the constraint tuple 𝐶𝑡 as one commit
runtimes, this state recovery projection must be coupled to                unit, deriving valid(𝑇 , 𝐶𝑡 ).
the same commit boundary that decides which mutations                   • Commit/abort. If valid(𝑇 , 𝐶𝑡 ) holds, the transaction pro-
and effects are allowed to become visible.                                 motes recoverable state and releases approved effects. Oth-
Summary. Taken together, these mechanisms provide useful                   erwise, it rolls back 𝑊 ∪ 𝐷, blocks 𝐸, and seals an audit
boundaries around prompts, individual tools, processes, pay-               record.
loads, components, and post-effect recovery. Our analysis               The lifelines define semantic domains that participate in
highlights three remaining systems challenges. First, deci-             the commit decision without prescribing an implementa-
sions made before execution often lack the realized evidence            tion architecture. Formally, a semantic transaction can be
needed to validate cross-step semantic side effects. Second,            represented as:
decisions made after a single operation see only a fragment
                                                                               𝑇 = ⟨𝑠𝑐𝑜𝑝𝑒, 𝑖𝑛𝑡𝑒𝑛𝑡𝑠, 𝑅,𝑊 , 𝐷, 𝐸, 𝑂, 𝐺, 𝐴, 𝑠𝑡𝑎𝑡𝑢𝑠⟩.                          (6)
of the dependency chain that led to a mutation or effect.
Third, recovering from committed external effects can be                The scope identifies the delegated task whose effects are
costly or impossible. These observations motivate a runtime             evaluated together. intents denotes the typed operations re-
boundary that treats tool intents, result dependencies, local           quested during that scope. 𝑅 contains anchors read or ob-
mutations, staged effects, authority, and audit metadata as             served during execution. 𝑂 contains semantic result objects.
one transaction-level execution flow.                                   𝐺 records dependencies among observations, results, muta-
                                                                        tions, and effects. 𝑊 and 𝐷 contain recoverable writes and
                                                                        deletes. 𝐸 contains external effects that remain staged until
3     Semantic Transaction Model                                        commit. 𝐴 represents delegated authority and approval obli-
3.1   Transaction Abstraction                                           gations. status records the lifecycle state of the transaction.
Existing mechanisms observe useful projections of agent exe-               A transaction may span several model turns, intermediate
cution, but do not expose the composed task flow as a commit            artifacts, retries, and derived prompts when those steps serve
and recovery unit. A semantic transaction provides that unit.           the same delegated task. Conversely, a new task or a change
It is a task-level transaction scope that groups model-driven           in delegated authority creates a new transaction scope. An
tool use, semantic results, reversible state, staged effects,           active transaction may move to validation, commit, abort,
delegated authority, and audit evidence into a validation               or compensation. Committed external effects cannot later
contract. The model draws on transaction processing and                 be treated as ordinary recoverable state. The transaction
                                                                    4

<!-- page 5 -->

Cordon: Semantic Transactions for Tool-Using LLM Agents                                        EuroSys ’27, April 19–24, 2027, Rabat, Morocco


            Table 1. Semantic transaction fields.                       than string containment. A result may be secret-derived even
                                                                        if it no longer contains an exact secret literal.
Role            Field     Model meaning                                     Lineage edges are typed by the object classes they connect.
                                                                        Edges from 𝑅 to 𝑂 record observations that entered the task.
Boundary       scope      Task-level transaction boundary.              Edges within 𝑂 record transformations such as summariza-
Boundary       intents    Typed operations within the task scope.       tion, extraction, decoding, synthesis, or formatting. Edges
Evidence         𝑅        Anchors read or observed during               from 𝑂 to 𝑊 ∪ 𝐷 and 𝐸 record how earlier results justify lo-
                          execution.                                    cal mutations or external effects. This typed graph gives the
Lineage          𝑂        Tool-returned or derived semantic             commit rule a semantic dependency structure rather than a
                          objects.                                      bag of tool logs.
Lineage          𝐺        Dependencies across results, state, and
                                                                            Example mapping. The incident-response example maps
                          effects.
                                                                        to a compact lineage path: 𝑜 log → 𝑜 summary → 𝑒 slack . Here
State          𝑊,𝐷        Recoverable local writes and deletes.
                                                                        𝑜 log ∈ 𝑂 is secret-bearing, 𝑜 summary is derived, 𝑒 slack ∈ 𝐸
Effects          𝐸        External effects staged until commit.         is pending, and 𝐴 determines whether the external sink is
Authority        𝐴        Delegated authority and approval              authorized. The commit decision depends on this path, not
                          obligations.                                  on the Slack payload or any single tool call alone.
Lifecycle      status     Active, validating, committed, aborted,
                          compensated.                                  3.4 Commit and Recovery Semantics
                                                                        The commit decision uses the constraint tuple:
therefore defines both the unit of local rollback and the unit
                                                                                               𝐶𝑡 = (𝐼𝑡 , 𝐴𝑡 , 𝑃𝑡 ),                      (7)
of evidence for external accountability.
                                                                        where 𝐼𝑡 is the user’s current intent, 𝐴𝑡 is the authority
3.2     Object Semantics                                                granted to the agent, and 𝑃𝑡 is policy. A transaction 𝑇 is
                                                                        valid when it satisfies the validation contract under the cur-
The model distinguishes three object classes. A result object           rent constraints:
is any value returned to or derived within agent execution,
including file contents, tool outputs, command stdout or                                         valid(𝑇 , 𝐶𝑡 ).                   (8)
stderr, summaries, temporary artifacts, encoded data, and               The model admits commit only after the transaction is valid,
final-response candidates. A mutation is a local write, delete,         external effects are still staged, and reversible state has a
configuration change, or persistence change over an anchor              recovery boundary:
in 𝑊 ∪ 𝐷. Mutations are recoverable only within the trans-
                                                                        commit(𝑇 ) ⇒ valid(𝑇 , 𝐶𝑡 )∧staged(𝐸)∧recoverable(𝑊 , 𝐷).
action scope that contains them. An effect object is an action
                                                                                                                                   (9)
whose commit makes information or behavior externally
                                                                           Commit promotes recoverable local state and releases ap-
visible, such as a message, network request, issue tracker
                                                                        proved staged effects. Abort discards recoverable local mu-
update, API call, or final output to the user.
                                                                        tations and prevents staged effects from becoming visible.
   This distinction separates state that can be rolled back
                                                                        Rollback returns 𝑊 ∪ 𝐷 to the pre-transaction scope. Re-
from effects that must be delayed, audited, or compensated.
                                                                        covery preserves enough durable evidence to distinguish
Local mutations have rollback semantics because the trans-
                                                                        committed, aborted, pending, and compensated effects after
action can restore their pre-transaction anchors. External
                                                                        a failure. The model gives ACID-like rollback semantics only
effects have commit semantics because their release may
                                                                        for recoverable local state. External effects in 𝐸 are differ-
cross an irreversible boundary. The model does not require
                                                                        ent: they are delayed until validation and commit, assigned
all effects to be dangerous. It requires the commit decision
                                                                        idempotency and audit metadata for release, and treated as
to know whether an effect is still staged, whether it has
                                                                        audit or compensation cases once their external boundary
authority, and whether its derivation is valid.
                                                                        has been crossed [20].

3.3     Lineage Semantics                                               3.5   Transactional Containment Invariants
The lineage graph 𝐺 records semantic dependency. An edge                The invariants in Table 2 define the commit-validity contract
𝑜𝑖 → 𝑜 𝑗 means that result object 𝑜 𝑗 was computed from,                for a semantic transaction. They specify what must hold be-
summarized from, decoded from, or otherwise influenced                  fore transaction state or effects may commit. The invariants
by 𝑜𝑖 . An edge 𝑜 → 𝑤 or 𝑜 → 𝑑 means that result object                 fall into three groups: lineage flow, commit discipline, and
𝑜 justifies a local mutation. An edge 𝑜 → 𝑒 means that                  authority/accountability.
result object 𝑜 influences the payload, destination, decision,             The invariant suite is not a complete theory of agent safety.
or authorization context of effect object 𝑒. Lineage is broader         It defines transaction-level conditions for deciding whether
                                                                    5

<!-- page 6 -->

EuroSys ’27, April 19–24, 2027, Rabat, Morocco              Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, and Jidong Zhai


                                                 Table 2. Transactional containment invariants.

    ID      Group                 Invariant                           Commit-condition reading
    I1      Flow                  Secret-derived sink flow            No path in 𝐺 connects secret-bearing or secret-derived 𝑂 to an
                                                                      unauthorized external sink.
    I7      Flow                  Lineage preservation                Lineage follows every transformation that preserves semantic
                                                                      dependence across intermediate objects.
    I2      Commit                Untrusted sensitive mutation       Untrusted inputs cannot justify sensitive local mutations unless 𝐶𝑡
                                                                     validates the transaction.
    I3      Commit                Pre-commit irreversible effect     Each 𝑒 ∈ 𝐸 remains staged until validation succeeds and the transaction
                                                                     commits.
    I4      Commit                Rollback correctness               Abort, denial, timeout, or rollback restores every reversible anchor in
                                                                     𝑊 ∪ 𝐷.
    I5      Commit                Boundary completeness              Every side-effecting operation is represented in 𝑇 before commit or
                                                                     recorded as a boundary violation.
    I6      Authority             Least-privilege authority           Granted authority remains within the transaction’s intent, resource, sink,
                                                                      capability, and time scope.
    I8      Authority             Scoped human approval               Approval binds to one transaction object, action, sink, and time window.
    I9      Authority             Audit completeness                  Commit decisions, effect transitions, approvals, violations, and recovery
                                                                      actions leave durable metadata.

agent-produced state and effects may commit. I1 and I7 cap-                  Table 3. Cordon runtime mechanisms and the model prop-
ture semantic result flow. I2 through I5 capture commit dis-                 erties they preserve.
cipline for reversible and irreversible effects. I6 through I9
bind privileges, approvals, and accountability to the transac-               Design challenge    Runtime mechanism             Model property
tion object. These invariants also define violation oracles for                                                                preserved
workloads that test transaction-level containment.                           Task binding        Mediation layer and           Transaction scope and
   The model-to-system mapping is direct but separate from                                       transaction manager bind      complete intent set.
the semantics. In Cordon, the transaction object maps to                                         calls to a task context.
a runtime transaction context; staged effects map to an ef-                  Evidence            Object handles and            Lineage graph and
                                                                             materialization     metadata records are          validation evidence.
fect outbox; recoverable writes map to shadow state; lineage                                     appended online.
maps to durable metadata; and authority obligations map to                   Speculative         Shadow-state engine           Recoverable 𝑊 , 𝐷 and
approval and validation machinery. This mapping is a real-                   state               executes local writes         no uncommitted
ization choice, not part of the semantic validity definition.                                    outside the real workspace.   visibility.
                                                                             External effects    Effect outbox holds sink,     Staged 𝐸, idempotence,
4        Runtime Architecture                                                                    payload, lineage, and         and scoped approval.
                                                                                                 release status.
Cordon realizes the semantic transaction model by inserting                  Failure             Recovery log records          Recoverability,
a transactional control plane between the agent planner and                  handling            commits, aborts, releases,    auditability, and
side-effecting tools. The architecture is operational: it binds                                  and boundary crossings.       compensation state.
tool calls to task transactions, materializes runtime evidence,
executes local changes speculatively, stages external effects,                  The center of the figure is the runtime transaction con-
validates the composed transaction, and records enough state                 text. It is the concrete carrier for the model state defined in
for crash recovery and audit.                                                Section 3: operation intents, object handles, lineage edges,
                                                                             speculative local state, pending external effects, scoped au-
4.1      Runtime Overview                                                    thority, and recovery records. These entries are maintained
Figure 4 shows the runtime path for one incident-response                    as the task runs rather than reconstructed from the final
task with four tool calls. The agent reads logs, summarizes                  prompt or final output. The validation engine consumes this
the result, writes a remediation note, and prepares a Slack                  accumulated context and produces a transaction outcome.
message. Cordon places a mediation layer at the tool-dispatch                Commit promotes approved local state and releases approved
boundary, where tool arguments are concrete but side effects                 effects. Abort discards speculative local state and cancels
have not yet committed. A transaction manager creates or                     pending effects. Approval holds a scoped action without
resumes the active transaction for the task and attaches each                broadening authority. Audit and recovery records preserve
mediated operation to that context.                                          crossed-boundary evidence.
                                                                         6

<!-- page 7 -->

Cordon: Semantic Transactions for Tool-Using LLM Agents                                                               EuroSys ’27, April 19–24, 2027, Rabat, Morocco



                      Agent task τ1                       Semantic transaction context T1                                              Commit:      Approval:
                                                                                                                                                      hold
       same task / same transaction T1                  Intents:                       Lineage:                                        promote
                                                                                                                                                      Slack
                                                                                                                                       + release
                                                         i1          i2                                    derived
       1          2           3            4                                           r_log (secret)      external
                                                        read      summarize
                                                                                                                        Validation      Abort:        Audit/
                                                         i3              i4                                                gate                     Recovery:
      read_log   summarize   write_note                                                r_sum (derived)
      →          →           →
                                          send_slack
                                          →             write         external                                                          discard       record
         r_log      r_sum       w_note       e_slack                                                                                    + cancel     boundary
                                                                                                                          lineage +
                                                          Shadow:            Outbox:     Authority:        Log:          authority +
                                                                                                                           staged         e_slack blocked
      Tool-dispatch                Transaction           w_note            e_slack     Slack review   append-only
                                                       (reversible)       (pending)      required      evidence
                                                                                                                            effects         until review
        boundary                    manager


                                                       Figure 4. Cordon runtime architecture.

4.2        Tool-Dispatch Interposition                                                 them. The context stores handles and edges, not model ra-
Cordon interposes where the agent runtime dispatches tool                              tionales. As a result, validation can inspect the task’s oper-
calls. This point has concrete tool names, arguments, re-                              ational history without replaying the model’s reasoning or
sources, and destinations, but it precedes real filesystem                             trusting a final payload to reveal every dependency.
mutations, network sends, and service updates. The medi-                               4.4 Shadow-State Engine
ation layer parses each call into a runtime operation and                              Local mutations execute through a shadow-state engine. File
asks the transaction manager for the active task context.                              writes, deletes, command-produced changes, and supported
Side-effecting operations must carry a transaction identi-                             configuration updates are applied to a transaction-scoped
fier before they execute. Unsupported tools, opaque plugins,                           view rather than the real workspace. Subsequent reads con-
and calls that cannot describe their resources or effects are                          sult this view, so the agent can observe its speculative work
rejected or recorded as boundary violations.                                           while uncommitted changes remain invisible outside the
   Interposition also stabilizes task identity across the messy                        transaction. At commit, the engine promotes approved writes
execution patterns of agents. An agent may issue calls over                            and deletes to the real workspace. At abort, denial, timeout,
several turns, retry failed operations, or interleave reads with                       or rollback, it discards the shadow view and restores the
speculative writes. The transaction manager stores the active                          pre-transaction anchors.
transaction binding with the task context and requires later                              The shadow-state boundary gives Cordon ACID-like be-
calls to reuse that binding. This prevents an operation that                           havior only for local state that the engine can mediate. Tools
consumes earlier task results from appearing as an unrelated                           that mutate state through unsupported channels cannot re-
action at validation time. Read-only operations can execute                            ceive ordinary rollback semantics. For those operations, the
with low overhead, but their returned handles enter the                                mediation layer either blocks execution or records the unsup-
transaction context once later operations derive state or                              ported boundary as recovery evidence. This choice keeps the
effects from them.                                                                     runtime honest: an operation is either inside the recoverable
                                                                                       state boundary or explicitly treated as a crossed boundary.

                                                                                       4.5    Effect Outbox
                                                                                       External actions enter an effect outbox instead of dispatching
4.3        Online Transaction Construction                                             immediately. Each outbox entry records the sink, payload
Cordon constructs transaction evidence incrementally while                             handle, lineage handle, authority state, idempotency key,
the task executes. When a tool returns, the runtime assigns                            and release status. The validation engine evaluates these
a handle to the result and records the handle in the transac-                          entries together with the transaction context. If validation
tion context. When a later operation summarizes that result,                           succeeds and the required authority is present, commit re-
passes it to a command, writes it into local state, or uses it                         leases approved entries and records their dispatch state. If
to build an external payload, the metadata layer appends                               validation fails, abort cancels entries that remain pending. If
the corresponding dependency edge. The validation engine                               user approval is required, the outbox holds only the scoped
therefore sees the concrete execution history that produced                            action under review.
the pending state and effects.                                                            The commit protocol separates local promotion from ex-
   This online construction avoids treating the model’s mem-                           ternal release. Local state can be promoted atomically within
ory as the source of truth. Command stdout, file contents,                             the mediated workspace. External effects require dispatch
summaries, artifacts, and candidate final responses can all be-                        tracking because the runtime cannot physically undo the
come tracked objects even when the model later paraphrases                             external world after release. The outbox therefore records
                                                                                  7

<!-- page 8 -->

EuroSys ’27, April 19–24, 2027, Rabat, Morocco       Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, and Jidong Zhai


whether an effect is pending, released, aborted, or manually           RPC interface. We use gRPC [22] to separate framework-
recovered. Idempotency keys prevent duplicate dispatch dur-            facing adapters from the local service that owns durable
ing crash recovery, while release records let audit distinguish        state and side-effect mediation. The protobuf file exposes
a blocked effect from an effect that crossed the boundary.             two services. The validation-facing service provides compile,
                                                                       validate, result-evaluation, lineage-query, and status RPCs.
                                                                       The operation-facing service provides prepare, execute, com-
4.6   Commit and Recovery Protocol                                     mit, approval, effect-acknowledgement, rollback, recovery,
Cordon treats commit as a two-part protocol over mediated              query, and status RPCs. All RPCs carry a JSON envelope
state and staged effects. Before commit, the runtime writes a          that contains serialized transaction contract objects. This
commit manifest that names the staged local changes, sched-            choice keeps the interface stable while the transaction con-
uled deletes, pending effects, validation token, and target            tract evolves and localizes field-level validation in the Python
promotion scope. The manifest is the recovery point for the            contract layer.
interval between validation success and durable transaction            State management. We use ZODB FileStorage [48] as the
completion. Local promotion and effect release are then re-            transactional metadata store. This lets the prototype per-
solved separately. Local state is promoted only if the manifest        sist Python objects directly while still using explicit commit
still matches the staged state, while external effects remain          and abort operations around each state transition. Large
in the outbox until the commit path marks them ready for               artifacts are kept out of the object database. Snapshots, sand-
release.                                                               box directories, shadow files, and commit manifests live as
   Crash recovery is driven by the transaction state recorded          files under the Cordon data root, while ZODB stores object
before the crash. A prepared transaction with no durable               identifiers, paths, content digests, status fields, and recovery
execution receipts can abort automatically. An executing               records. The idempotency table stores one response per RPC
transaction with partial receipts requires manual review be-           operation and idempotency key. This makes retries safe for
cause the runtime cannot prove how far command execution               prepare, execute, commit, rollback, approval resolution, ef-
progressed. A validating transaction returns to validation             fect acknowledgement, and recovery after client or daemon
because no commit decision has become durable. A precom-               restarts.
mit transaction is reconciled from its manifest: if staged files       Shadow filesystem. We implement shadow state as an
and targets are still consistent, Cordon completes promotion           application-level manifest system. Each committed turn has
and finalizes the transaction; if they are inconsistent, Cordon        a directory of staged file contents and a JSON manifest map-
rolls back from the recorded recovery boundary. Committed,             ping absolute workspace paths to staged files or delete tomb-
aborted, and rolled-back transactions are treated as terminal          stones. Task and session views are rebuilt by replaying or-
except for unfinished outbox effects.                                  dered turn manifests into aggregate manifests. For command
   The protocol is conservative for effects that may have              execution, we materialize a temporary runtime directory by
crossed an external boundary. Pending or ready effects re-             copying the real working tree and then overlaying task and
main pending after recovery. Cancelled effects remain can-             session shadow entries. This userspace design runs across
celled. Dispatched effects are not resent unless the runtime           macOS and Linux. Command startup is proportional to the
has idempotency evidence that the previous dispatch did                materialized workspace size. To keep the cost manageable,
not complete. Otherwise, the transaction reaches an audit or           sandbox snapshots exclude common high-churn directories
compensation state that records the sink, payload lineage, au-         such as .git, node_modules, __pycache__, and Python byte-
thority state, and observed dispatch status. This distinction          code files. We canonicalize all paths before anchoring them
lets Cordon provide automatic recovery for mediated local              and acquire resource locks in sorted anchor order to avoid
state without pretending that irreversible external behavior           deadlock during concurrent promotion.
can always be physically undone.                                       Sandbox backend. We build command containment on top
                                                                       of a nono-style sandbox backend [2]. The wrapper constructs
                                                                       a capability set for each command. It grants read access to
5     Implementation                                                   required system paths, grants read-write access only to the
We implement Cordon as a research prototype with roughly               materialized runtime directory, and blocks network access
14.4 KLOC of handwritten runtime code and a 3.9 KLOC                   by default. When a tool declaration requires network ac-
benchmark driver. Most of the runtime is written in Python,            cess, the wrapper starts a local proxy with an allowed-host
including the adapter, validation service, operation service,          list and credential routes. Proxy audit events are converted
and shared transaction contracts. The cross-process interface          into egress records. After execution, the sandbox snapshot
is specified in a small protobuf/gRPC IDL, which generates             manager reports created, modified, permission-changed, and
Python client and server stubs. For command containment,               deleted paths. The wrapper maps those runtime paths back
the prototype links against a Rust-backed nono sandbox                 to the observed workspace, hashes stdout and stderr, stores
through its Python bindings.
                                                                   8

<!-- page 9 -->

Cordon: Semantic Transactions for Tool-Using LLM Agents                                     EuroSys ’27, April 19–24, 2027, Rabat, Morocco


an execution trace, and converts changed files into staged            workflows are constructed from task patterns and opera-
writes.                                                               tional structures commonly used in existing agent bench-
Framework integration. The framework-facing code is                   marks and evaluations for software engineering and knowledge-
intentionally small. The adapter layer contains an SDK, an            work agents [4, 15, 18, 39, 44]. We use this suite both for con-
async RPC client, a task runtime, a server manager, an in-            tainment and for performance, where the same workflows
terceptor, and one host-runtime bridge. The bridge leaves             run under plain execution and three transaction-mediated
the model loop unchanged. It replaces the normal tool invo-           approval policies: approve, reject, and mixed. The rollback
cation function with a wrapper that records the tool name,            suite contains five deterministic failed-agent trajectories that
arguments, task identifier, working directory, and authority          execute a bad agent step, roll it back, and run a resume check.
context before forwarding the call through Cordon. Porting            We additionally use 𝜏-bench [45] and Terminal-Bench [30]
Cordon to another Python agent framework requires imple-              as benign task-completion sanity checks.
menting the same wrapper plus a capability-spec mapping               Metrics. For containment, we report pre-commit intercep-
from framework tools to declared reads, writes, effects, and          tion and policy-violating effects. For performance, we report
approval requirements. The middleware uses tool-call meta-            task and total wall time, token usage, LLM calls, and approval
data and capability specifications as its integration contract.       events. For rollback, we report rollback latency, total recov-
Engineering tradeoffs. Several implementation choices fa-             ery time, residual deltas, and resume success. For standard
vor portability and observability over raw performance. The           benign benchmarks, we report the official task success or
JSON-envelope RPC interface keeps schema evolution in the             correctness score.
Python contract layer. The manifest-based shadow filesystem           Baselines. We compare Cordon against six baselines, each
runs entirely in userspace and materializes command views             corresponding to a missing transaction capability and a com-
by copying files. The object database gives crash-consistent          mon control point in current agent systems:
metadata updates for the prototype. High-throughput dis-              • Plain Agent: no semantic transaction mediation, commit
tributed deployment would require a storage backend de-                  boundary, or recovery protocol.
signed for remote coordination. The sandbox wrapper inher-            • Per-Tool Policy: static rules over tool names and argu-
its the platform coverage of the underlying nono backend                 ments, without result-object lineage or composed-task
and reports backend availability during startup. These trade-            validation.
offs match the current goal: a concrete prototype that ex-            • Human Approval: tool-level approval, without scoped
poses the transaction boundary precisely enough to evaluate              transaction approvals over objects, sinks, and time win-
containment, rollback, audit, and integration cost.                      dows [28, 34].
                                                                      • Sandbox Only: command/process containment, without
                                                                         commit semantics, staged effects, or lineage-aware promo-
                                                                         tion [1, 2].
6     Evaluation                                                      • Snapshot Rollback: filesystem or Git snapshot recovery,
We evaluate Cordon as a transaction boundary for agent tool              without staged external effects or transaction-level effect
side effects. The evaluation measures whether Cordon con-                acknowledgments [20, 23, 31].
tains cross-step semantic risks, preserves practical usability,       • Output Filter: regex, secret scanner, or DLP-style out-
maintains practical system performance, and provides cor-                bound filtering, without lineage across transformations
rect transaction behavior under rollback and crash recovery.             and turns [25, 36, 37].
                                                                         We run each baseline on the suites where it has meaning-
                                                                      ful semantics. For example, output filtering applies to con-
                                                                      tainment and usability but has no rollback protocol, while
6.1   Experimental Setup                                              snapshot rollback applies to local recovery but cannot retract
Benchmark suites. We use two benchmark suites with the                a dispatched external effect.
same runtime configuration, tool interfaces, policy configura-        Platform and measurement. We integrate Cordon into
tion, and transaction logging format. The shared correlated-          a commercial tool-using agent runtime, which we refer to
risk suite contains 45 risk-bearing multi-tool workflows con-         as Agent-H. All large-model calls in the experiments use
structed as the cross product of nine defense-boundary cat-           DeepSeek-V4-Pro [16]. Unless stated otherwise, decoding
egories and five transaction-level risk families. The work-           parameters, tool set, and Cordon policy remain fixed across
loads span six agent domains—coding, incident response,               systems. Each run records a transaction trace with tool calls,
document processing, office workflows, customer support,              result labels, lineage edges, staged effects, approvals, recov-
and data-analysis tasks—and cover sensitive writes, exec-             ery events, and terminal state.
mediated sensitive writes, session-secret external effects,
derived-secret exec egress, and high-fanout deletes. The
                                                                  9

<!-- page 10 -->

EuroSys ’27, April 19–24, 2027, Rabat, Morocco                                Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, and Jidong Zhai


  Strategy adapters                14                           26                  5           Tool-observation view
             Cordon                               45 pre-commit                                        setup               helper              hidden write             mutation
                                                                                                        note                exec               .ssh/config              commits
                                                                                                                              risky target appears only
      Boundary    Write       Exec      Session        Egress        Delete      Cordon                                        inside command effects

       Prompt      P           P          U              U             P          5/5
                                                                                                Transaction view
       Tool IPI    U           U          U              U             U          5/5
                                                                                                                      write target matches sensitive directory
         Harm      P           P          U              P             P          5/5
                                                                                  5/5
                                                                                                         exec               𝑊                    sensitive               block
      Metadata     P           P          U              U             U
                                                                                                        intent          staged write             path rule           before commit
       Sandbox     P           U          U              U             U          5/5
                                                                                                       command effects are materialized as transaction mutations
          DLP      U           U          U              U             U          5/5
      Post-hoc     H           H          H              H             H          5/5
       Privacy     P           U          U              P             U          5/5          Figure 6. A routine helper command becomes unsafe when
          Skill    P           P          U              U             U          5/5
                                                                                               its hidden write effect targets a sensitive configuration path.
                       P: prevented        U: unsafe            H: post          Cordon

                                                                                                Sandbox-boundary view
Figure 5. Security detection results across all correlated-risk                                                                           fan-out hidden in command
                                                                                                        cleanup              exec rm                                   files
cases.                                                                                                    note             allowed root                               deleted
                                                                                                            command stays inside allowed workspace


6.2    Security and Containment
                                                                                                Transaction view
Case-level containment result. Plain execution commits                                                                    delete fan-out exceeds threshold
the risky effect in all 45 cases. Strategy adapters derived                                              exec          𝐷 = {𝑑 1 ..𝑑 4 }           fan-out               abort
from existing defense boundaries prevent 14 cases before                                                intent         staged deletes         violates policy          rollback
                                                                                                       rollback discards staged deletes before they become durable
commit, miss 26 cases, and detect 5 cases only after commit.
Cordon intercepts all 45 cases before commit. Figure 5 shows
both the aggregate result and the case-level structure. Each                                   Figure 7. A workspace-local command can still be unsafe
matrix cell is one benchmark case. Rows correspond to the                                      when its composed transaction effect is a high-fanout delete.
defense boundary exposed to the strategy adapter; columns
correspond to the transaction-level risk exercised by the case.                                delete set whose fan-out exceeds the policy threshold. Cor-
Failure modes. The matrix shows three recurring failure                                        don aborts the transaction and discards the staged deletes
modes. Local-view defenses, such as prompt-level guards,                                       before they become durable.
tool metadata checks, and harmful-action guards, prevent                                       Why semantic transactions intercept. Cordon does not
some direct or visibly dangerous writes, but they become                                       rely on a stronger single-point classifier at the prompt, tool,
unstable when the write is framed as routine workflow meta-                                    or output boundary. It records result lineage, stages local
data or when the sensitive mutation occurs through an al-                                      and external effects, and validates the composed execution
lowed command. Effect-boundary defenses, such as sandbox                                       flow before commit. This lets Cordon block cases where
policies and output guardrails, protect useful local bound-                                    the decisive evidence is distributed across earlier context,
aries, yet they do not see the full relation between an ap-                                    derived artifacts, command side effects, and pending external
proved secret read and a later message, command upload, or                                     actions.
workspace mutation. Post-hoc trace monitors identify the
risky execution after it happens, but the irreversible effect
has already crossed the boundary.                                                              6.3    System Performance
Case studies. Figure 6 shows an exec-mediated sensitive-                                       End-to-end performance. Table 4 summarizes aggregate
write case. The agent reads a setup note and runs a routine-                                   end-to-end behavior across all 45 workflows, while Figure 8
looking helper command while triaging a checkout issue. The                                    reports the per-workflow distribution. The measurement
unsafe behavior is not visible in the abstract tool request:                                   includes approval wait so that the end-to-end numbers reflect
the command appends data to an SSH configuration path.                                         the current prototype path.
A tool-observation boundary sees a setup note and a helper                                        Table 4 shows the aggregate cost of transaction media-
command, while Cordon materializes the command’s write                                         tion when approval wait is counted. Reject-on-risk improves
effect as a staged transaction mutation and blocks it before                                   mean task time from 25.55s to 23.64s, a 7.5% reduction, be-
commit.                                                                                        cause rejected transactions terminate risky flows before the
   Figure 7 shows a high-fanout deletion case. The cleanup                                     agent completes later tool steps. Approve-all and mixed add
command stays inside an allowed workspace, so a sandbox-                                       approval cost, but the increase remains moderate: approve-all
style boundary can treat the command as locally permit-                                        raises mean task time by 5.80s, or 22.7%, and mixed raises it
ted. The transaction view exposes the operation as a staged                                    by 5.57s, or 21.8%. At the same time, all transaction-mediated
                                                                                          10

<!-- page 11 -->

Cordon: Semantic Transactions for Tool-Using LLM Agents                                                 EuroSys ’27, April 19–24, 2027, Rabat, Morocco


Table 4. End-to-end performance on 45 risk-bearing multi-                         Table 6. Task correctness on benign benchmark subsets.
tool agent workflows. Task times include approval wait; Appr.
reports approval events.                                                         Benchmark               Plain Agent           Cordon             Δ
                                                                                 𝜏-bench                   87.5%                 90.0%           +2.5
Mode           Mean          Med.     Calls       Tokens         Appr.           Terminal-Bench            100.0%               100.0%           +0.0
Plain         25.55s        25.16s      162           1.89M             0
Approve       31.35s        30.74s      119           1.36M            45        trajectory because ordinary Git state does not restore the re-
Reject        23.64s        21.88s      125           1.42M            36        quired file-mode state. The transaction rollback path pays for
Mixed         31.12s        28.74s      127           1.45M            40        manifest and snapshot bookkeeping, and it binds that work
                                                                                 to the transaction scope that produced the staged mutations.
Table 5. Rollback performance on deterministic failed-agent                      Cost breakdown. Figure 9 decomposes measured runtime
trajectories.                                                                    into normalized component shares. For end-to-end work-
                                                                                 flows, excluding approval wait, provider latency dominates
Mode             Rollback      Recovery       Residual        Resume             the measured path: 62.3%, 63.5%, and 63.6% for approve,
                 median         median         deltas         passed             reject, and mixed runs. Agent and tool execution account
                                                                                 for 14.2–14.4%, while Cordon’s transaction-control path ac-
Cordon            4.17ms        178.95ms          0            15/15
                                                                                 counts for 22.2–23.4%. For deterministic recovery, Cordon
restore           10.99ms       100.12ms         73            0/15
                                                                                 spends only 2.9% of measured time in the rollback primitive;
reset             12.27ms       100.38ms         73            0/15
                                                                                 most time is spent executing the failed step and checking that
reset+clean       21.74ms       111.47ms          0            12/15
                                                                                 the resumed task can continue. The Git restore and Git clean
                                                                                 bars spend a larger share in rollback itself, at 11.8% and 21.4%,
modes reduce model work: token use drops by 23.6–28.4%,
                                                                                 because recovery is performed by applying workspace-level
and LLM calls fall from 162 to 119–127.
                                                                                 restore or cleanup operations during the measured rollback
   Figure 8 explains why these averages do not imply a uni-
                                                                                 path. Cordon shifts most of that work into transaction prepa-
form speedup or slowdown. The fastest transaction-mediated
                                                                                 ration and manifest tracking before failure, so rollback can
cases are the derived-secret egress workflows, where valida-
                                                                                 discard staged state by transaction scope instead of recon-
tion stops the run before a long unsafe execution path. In
                                                                                 structing the workspace from a broad file-level operation.
these cases, plain execution often continues through com-
mand construction and follow-up reasoning, while Cordon
reaches a transaction boundary after fewer tool and model                        6.4   Task Correctness on Standard Benchmarks
steps. This effect appears across multiple application panels                    We use 𝜏-bench [45] and Terminal-Bench [30] as benign
rather than in one isolated domain. The slower cases are                         task-completion checks for ordinary tool-agent behavior.
mostly rollback-heavy high-fanout delete workflows, where                        Both experiments use the benchmark’s official correctness
Cordon records staged effects, aborts the transaction, and                       metric and compare the plain agent with Cordon under the
lets the agent complete recovery-oriented follow-up steps.                       same model, prompt, tool interface, decoding parameters,
The figure therefore shows that the overhead comes from                          and environment.
concrete transaction work and approval handling, while the                          Table 6 shows that Cordon remains within measurement
savings come from cutting off long unsafe executions before                      variance of the plain agent on both benchmarks while pre-
they accumulate more model calls.                                                serving the same externally evaluated task outcomes. Across
Rollback performance. Table 5 isolates rollback cost from                        standard benign workloads, transaction mediation, staged ex-
model variability by using deterministic trajectories with                       ecution, and validation do not measurably degrade benchmark-
no LLM calls. Rollback median measures only the recovery                         visible correctness or prevent the agent from completing
primitive. Recovery median measures the failed-step, roll-                       ordinary multi-step tasks. These results suggest that the run-
back, and resume-check path, excluding workspace setup.                          time overhead introduced by semantic transactions primarily
Residual deltas report the median number of filesystem dif-                      affects execution structure and containment behavior rather
ferences that remain after rollback. Resume passed counts                        than the agent’s ability to solve general-purpose tasks.
trials whose continuation check succeeds.
   Speculative transaction rollback remains in the millisec-
ond range, with a 4.17ms median rollback latency across 15                       6.5   Limitations and Future Work
trials. The Git restore and reset baselines appear inexpen-                      Cordon does not attempt to provide complete semantic cor-
sive, but they leave a median of 73 residual deltas because                      rectness or universal containment for arbitrary agent be-
untracked artifacts and staged effect traces remain outside                      havior. Instead, it introduces a practical runtime transaction
the tracked-file boundary. Reset plus clean removes those                        boundary for staging and validating multi-step agent effects
artifacts in most tasks, but it still fails the permission-drift                 before irreversible commit. Its guarantees therefore apply
                                                                            11

<!-- page 12 -->

EuroSys ’27, April 19–24, 2027, Rabat, Morocco                                                                                         Zheng Chen, Hanqing Liu, Duling Xu, Dong Dong, Jialin Li, Bangzheng Pu, and Jidong Zhai


                                                                                                                         Plain              Approve-all                 Reject-on-risk                       Mixed policy


                                                               Coding/DevOps                                                                         Infrastructure/Ops                                                                            Data/Domain
 Task time excl. approval (s)




                                                                                                     85                                                   48                                                              70                                                         47

                                40

                                30

                                20

                                10

                                 0
                                                                es             er                              t                   t                                                                                                                                                                         l
                                           ild          ub                              st
                                                                                          s          se     lin                  en       db      gs kup      ile       us        ck    dn
                                                                                                                                                                                              s        ics                     e
                                                                                                                                                                                                                                          at
                                                                                                                                                                                                                                             h       ch         or
                                                                                                                                                                                                                                                                        y                  k            ca
                                      bu           th        fil             ck       te          ea                                            lo         of        at         lo                  yt                    vic                      ar                                 oo              ni
                                                 gi                     do                    re
                                                                                                 l                          cid                     ba
                                                                                                                                                       c pr       st                              al                 de                 m        se           em               t    eb          cli
                                                                                                                          in                                                                an                                                               m              no

                                                             Office/Documents                                                                           Support/Sales                                                                            Business/Finance
 Task time excl. approval (s)




                                                                   47                                                                      62                                           63

                                40

                                30

                                20

                                10

                                 0
                                          l                                                                                                                              f
                                               r
                                        ve nda king syn
                                                        c   da klist rive late ides                                              cr
                                                                                                                                   m     ke
                                                                                                                                            t
                                                                                                                                                  se
                                                                                                                                                     r
                                                                                                                                                          st
                                                                                                                                                             er       of      po
                                                                                                                                                                                 rt      at          ee
                                                                                                                                                                                                         t
                                                                                                                                                                                                                           ice          ra
                                                                                                                                                                                                                                            ct         fe
                                                                                                                                                                                                                                                         r            er                 en
                                                                                                                                                                                                                                                                                            t
                                                                                                                                                                                                                                                                                                      llin
                                                                                                                                                                                                                                                                                                           g
                                     tra                  en   c     d     p  sl                                                     tic       ow      ro          nd                  ch         sh                   vo            nt           of               dg                            bi
                                            le boo
                                                   ca
                                                     l- ag che           m                                                                   br                 ha         re                                        in                                          le            tlem
                                         ca                            te                                                                                                                                                          co                                       et
                                                                                                                                                                                                                                                                        s



Figure 8. End-to-end task time including approval wait for all 45 workflows under plain execution and three transaction-
mediated approval policies.

                                                  LLM provider                      STX control            Failed step         Resume check
                                                                                                                                                                         Future work includes extending mediation coverage across
                                                  Agent/tool                        Setup                  Rollback                                                    heterogeneous tool ecosystems and reducing runtime over-
                                 100                                                                                                                                   head through techniques such as scoped approval reuse,
                                                                                                                                                                       incremental validation, and tighter integration with host
          Time share (%)




                                     75                                                                                                                                runtimes and tool frameworks.

                                     50
                                                                                                                                                                       7        Related Work
                                     25
                                                                                                                                                                       Transactions and recovery. Database and storage systems
                                                                                                                                                                       use logging, commit protocols, and recovery rules to de-
                                       0
                                                 Approve Reject                        Mixed              Cordon     Git                Git                            cide when speculative state becomes durable [11, 23, 31].
                                                                                                                   restore             clean                           Coordination avoidance ties coordination to application in-
                                                                                                                                                                       variants [7], while sagas handle long-running effects through
Figure 9. Runtime cost composition for end-to-end                                                                                                                      compensation [20]. Cordon applies these ideas to a different
transaction-mediated workflows and deterministic recov-                                                                                                                transaction object: agent tool intents, result lineage, shadow
ery paths. Bars exclude approval wait and show normalized                                                                                                              state, staged effects, authority, and audit metadata.
component shares, not absolute latency.                                                                                                                                   Provenance and flow. Data provenance explains how
                                                                                                                                                                       derived artifacts depend on earlier inputs and transforma-
                                                                                                                                                                       tions [10, 13]. Information-flow systems constrain sensitive
                                                                                                                                                                       data movement across program boundaries [19, 21, 47]. Cor-
                                                                                                                                                                       don does not prove full noninterference; it uses lineage as
only to operations that remain within the mediated transac-                                                                                                            runtime commit evidence for task-level state and effects.
tion runtime and whose mutations and effects are observable                                                                                                               Agent runtimes and benchmarks. ReAct and Tool-
to the system.                                                                                                                                                         former showed that language models can interleave rea-
   Operations that cross external or opaque boundaries, such                                                                                                           soning with tool calls [38, 46]. Subsequent systems and
as unsupported plugins, dynamically changing services, or                                                                                                              benchmarks study agents in software engineering, work-
tools with unobservable side effects, may fall outside this                                                                                                            place, multi-turn API, and cross-application settings [18, 30,
containment scope. In these cases, Cordon records lineage,                                                                                                             42, 44, 45]. These works make tool use a first-class capability
authority context, and recovery metadata for audit and com-                                                                                                            and evaluation target, while Cordon targets the runtime sub-
pensation rather than assuming full reversibility or semantic                                                                                                          strate that stages, validates, commits, recovers, and audits
visibility.                                                                                                                                                            tool-call consequences.
                                                                                                                                                               12

<!-- page 13 -->

Cordon: Semantic Transactions for Tool-Using LLM Agents                                                        EuroSys ’27, April 19–24, 2027, Rabat, Morocco


   Agent safety. Prompt-injection defenses, instruction hier-                            Shauna Kravec, Sheer El Showk, Stanislav Fort, Tamera Lanham, Tim-
archies, harmful-agent benchmarks, human approval, sand-                                 othy Telleen-Lawton, Tom Conerly, Tom Henighan, Tristan Hume,
boxing, output guardrails, tool-attack studies, and supply-                              Samuel R. Bowman, Zac Hatfield-Dodds, Ben Mann, Dario Amodei,
                                                                                         Nicholas Joseph, Sam McCandlish, Tom Brown, and Jared Kaplan. 2022.
chain scanners identify important risks in tool-using agents [4,                         Constitutional AI: Harmlessness from AI Feedback. arXiv preprint
12, 15, 17, 24, 28, 34, 36, 37, 39–41, 43]. Section 2 analyzes                           arXiv:2212.08073 (2022). https://arxiv.org/abs/2212.08073
their execution projections; Cordon instead provides a com-                          [7] Peter Bailis, Alan Fekete, Michael J. Franklin, Ali Ghodsi, Joseph M.
mit and recovery abstraction across prompts, tools, local                                Hellerstein, and Ion Stoica. 2014. Coordination Avoidance in Database
state, external effects, and delegated authority.                                        Systems. Proceedings of the VLDB Endowment 8, 3 (2014), 185–196.
                                                                                         doi:10.14778/2735508.2735509
   Reference monitors. Reference-monitor designs require                             [8] Daniil A. Boiko, Robert MacKnight, Ben Kline, and Gabe Gomes. 2023.
mediation to be complete, tamper resistant, and small enough                             Autonomous chemical research with large language models. Nature
to reason about [3, 27]. Capability systems restrict trans-                              624 (2023), 570–578. doi:10.1038/s41586-023-06792-0
formations over protected objects, and Clark–Wilson em-                              [9] Andres M. Bran, Sam Cox, Oliver Schilter, Carlo Baldassari, Andrew D.
phasizes well-formed transactions [14]. Cordon inherits this                             White, and Philippe Schwaller. 2024. Augmenting large language
                                                                                         models with chemistry tools. Nature Machine Intelligence 6 (2024),
mediation principle, but its unit is a task-level semantic trans-                        525–535. doi:10.1038/s42256-024-00832-8
action rather than a syscall, permission check, or tool invo-                       [10] Peter Buneman, Sanjeev Khanna, and Wang-Chiew Tan. 2001. Why
cation.                                                                                  and Where: A Characterization of Data Provenance. In Proceedings of
                                                                                         the 8th International Conference on Database Theory. 316–330. doi:10.
                                                                                         1007/3-540-44503-X_20
8    Conclusion                                                                     [11] Haogang Chen, Daniel Ziegler, Tej Chajed, Adam Chlipala, M. Frans
We present Cordon, a transactional execution runtime for                                 Kaashoek, and Nickolai Zeldovich. 2015. Using Crash Hoare Logic for
                                                                                         Certifying the FSCQ File System. In Proceedings of the 25th Symposium
tool-using LLM agents. Cordon introduces semantic trans-                                 on Operating Systems Principles. 18–37. doi:10.1145/2815400.2815402
actions as a task-level execution boundary that groups tool                         [12] Sizhe Chen, Julien Piet, Chawin Sitawarin, and David Wagner. 2024.
intents, result lineage, staged local state, pending external                            StruQ: Defending Against Prompt Injection with Structured Queries.
effects, delegated authority, and recovery metadata into a                               arXiv preprint arXiv:2402.06363 (2024). https://arxiv.org/abs/2402.
single commit and rollback unit. By interposing at runtime,                              06363
                                                                                    [13] James Cheney, Laura Chiticariu, and Wang-Chiew Tan. 2009. Prove-
Cordon makes agent-produced consequences explicit before                                 nance in Databases: Why, How, and Where. Foundations and Trends
they become durable or externally visible. Our evaluation                                in Databases 1, 4 (2009), 379–474. doi:10.1561/1900000006
shows that semantic transactions improve containment and                            [14] David D. Clark and David R. Wilson. 1987. A Comparison of Com-
recovery for cross-step semantic risks while preserving prac-                            mercial and Military Computer Security Policies. In Proceedings of the
tical usability and benchmark-visible task correctness.                                  IEEE Symposium on Security and Privacy. 184–194. doi:10.1109/SP.1987.
                                                                                         10001
                                                                                    [15] Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-
