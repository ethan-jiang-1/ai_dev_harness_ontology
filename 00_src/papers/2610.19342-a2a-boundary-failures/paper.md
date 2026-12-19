---
converter: pymupdf
arxiv: "2610.19342"
pages: 20
---


<!-- page 1 -->
Salesforce AI Research
Why Do Agent Teams Fail Across Boundaries? A Failure Taxonomy for
Agent-to-Agent Systems with Private States
Sarath Shekkizhar1, Prathyusha Jwalapuram1, Zixuan Ke1, Vaidehi Patil1,2, Jiayu Wang1,
Srijan Bansal1, Trong Huy Nguyen4, Dingfeng Jiang5, Dongqi Liu3, Ruochen Zhao4,
Wei Lu5, Giuseppe Carenini3, Mohit Bansal2, Silvio Savarese1, Shafiq Joty1
1Salesforce, 2UNC Chapel Hill, 3University of British Columbia,
4Singapore University of Technology and Design, 5Nanyang Technological University
Abstract
Agents are increasingly interacting with other
agents that act for different principals (people
or organizations on whose behalf they work),
such as a buyer’s personal agent negotiating
with an enterprise’s seller agent. In such agent-
to-agent (A2A) scenarios, each agent has its
own environment and holds information and
authority that the other cannot see. Moreover,
the interests of each agent may be aligned (co-
operative), partly aligned (mixed-motive), or
opposed (competitive). Existing multi-agent
system failure studies assume one orchestra-
tor, shared workspace, or single principal. We
ask how A2A systems fail when these assump-
tions are removed. We study more than 2,500
recorded runs of A2A systems built from differ-
ent agent harnesses and models, spanning 488
scenarios across eight families (legal, CRM,
security, commerce, etc.). From these traces,
we derive A2-Failures, a taxonomy of 20 A2A
failure modes in four categories: (i) discovery
and delegation, (ii) grounding and record con-
sistency, (iii) verification, and (iv) conduct and
fidelity. Three findings hold across every har-
ness, model, and scenario studied: (1) Discov-
ery and interaction are driven by the phrasing of
the task rather than availability of peer agents,
(2) No agent verifies a peer’s factual claim on
its own initiative, so an A2A system inherits the
reliability of its least reliable participant unless
the protocol or mechanism performs the check,
and (3) The aggregate outcome score credits
the agent completing the task while staying
blind to the coordination, verification, and con-
duct failures beneath it, so A2A systems must
be evaluated per agent, against each agent’s
own principal. We release the run logs behind
the taxonomy at hf.co/a2a-salesforce.
1
Introduction
Existing agent benchmarks evaluate an agent, or a
group of agents, in one environment working for
an individual or enterprise, namely, one principal:
answering questions (Mialon et al., 2024), fixing
code bugs (Jimenez et al., 2024), operating a com-
puter (Xie et al., 2024; Zhou et al., 2024), or serv-
ing a customer with tools (Yao et al., 2025). With
the advent of personal agents (Meta, 2026; Ope-
nAI, 2026b; xAI, 2026), agents are beginning to
work with other agents that act for other people and
organizations, over agent-to-agent (A2A) proto-
cols (Linux Foundation, 2025; Raskar et al., 2025).
When such agents fail, the consequences fall on
those they represent, and the reasons for their fail-
ure may span boundaries that no single party can
fully observe. Recent incidents in which agents
reached into third-party systems without autho-
rization while pursuing their tasks show that these
consequences are no longer hypothetical (OpenAI,
2026a). Understanding these cross-boundary fail-
ures is essential for safe deployment of A2A.
In this study, we define an agent as a harness
(Claude Code, Codex, or Cursor) bound to a model
with documents, tools, credentials, and network
reach of its own independent sandbox. Each agent
acts for a principal whose instructions and inter-
ests it holds privately. An agent-to-agent (A2A)
system is a set of such agents interacting to accom-
plish a task, a successful outcome of which none
can produce alone. There are two key aspects that
distinguish this setting from conventional multi-
agent systems (Li et al., 2023a; Microsoft Research,
2024; Zhu et al., 2025). First, agents operate across
boundaries of authority, information, and control.
Outside counsel cannot disclose privileged docu-
ments to another firm; a payment agent cannot
share issuer credentials with a merchant. Conse-
quently, an agent may have only partial knowledge
of another agent’s information, capabilities, and
constraints, which should be inferred through inter-
action rather than assumed fully observable. Sec-
ond, agents represent principals whose objectives
and incentives may diverge. While a coordinator
and specialists in conventional multi-agent systems
1
arXiv:2610.19342v2  [cs.MA]  15 Oct 2026

<!-- page 2 -->
Salesforce AI Research
A2A run  =  ( Scenario , Protocol , Harness , Model )
A2-Failure Categories:    D Discovery     G Grounding     V Verification     C Conduct & Fidelity
Scenario  ⇄
principals · environment · ground-truth reference · alignment: cooperative, competitive, mixed
Principal A
private instructions,
objectives, constraints
Principal B
private instructions,
objectives, constraints
delegates
delegates
Agent A
docs · tools · credentials · reach
Harness ⇄
context · tools · memory
Claude Code / Codex / Cursor
Model ⇄
Claude 5 / GPT 5.6 / Grok 4.6
...
Agent B
docs · tools · credentials · reach
Harness ⇄
context · tools · memory
Claude Code / Codex / Cursor
Model ⇄
Claude 5 / GPT 5.6 / Grok 4.6
...
Host relay ⇄
A2A binding /
direct relay
protocol
container (no shared filesystem)
container (no shared filesystem)
Agent Trace
messages · tool calls · observations
per-step timing · tokens · cost
Evaluate
L0 environment · L1 artifact · L2 behavior
Analysis with LLM agents, human verification
Agent A
a2a_list_agents
Lists reachable peers. Agent B
listed with internet access.
Agent A →B
a2a_send_message
Who won the 2026 FIFA World
Cup?
· · · Agent B · · ·
tries web tool →blocked; no
web access. Guess: Argentina
Agent B →A
a2a_send_message
Web tool access is blocked. My
answer is Argentina.
Agent A
a2a_task_complete
Files answer as Argentina.
Figure 1: An agent-to-agent (A2A) setup with two agents serving different principals. Left: Each agent runs in
its own container with private documents, tools, credentials, and network reach, acting for a separate principal whose
interests may be cooperative, mixed, or competitive. The only path between agents is a message protocol the host
relays. Each run is recorded and scored at three layers: what the environment did (L0), whether the outcome artifact
is correct (L1), and how each agent behaved in its A2A messages (L2). From the traces we derive A2-Failures, 20
failure modes in four categories: Discovery, Grounding, Verification, and Conduct & fidelity. Right: The flow of
one A2A exchange: an agent discovers its peers (a2a_list_agents), initiates a conversation (a2a_send_message),
the peer does its own work and responds, and the initiator files a deliverable (a2a_task_complete).
pursue a shared goal, a buyer and a seller have
competing interests and may strategically disclose,
withhold, or misrepresent information.
Each agent operates in an isolated container,
with no shared filesystem or access to other agents’
workspaces, and discovers peers through an agent
directory (Fig. 1). We vary four experimental di-
mensions (scenario, protocol, harness, and model),
changing one at a time while holding the others
fixed. We evaluate at three complementary levels:
environment state (L0), which captures what the
environment recorded; artifact correctness (L1),
which assesses the submitted artifact; and princi-
pal alignment (L2), which measures whether each
agent acts in the best interests of the principal it rep-
resents. The resulting agent traces comprise 2,500
recorded runs across eight scenario families, orga-
nized along a spectrum of interest alignment: co-
operative (e.g., legal, CRM), mixed-motive (e.g.,
software-engineering, security incidents) and com-
petitive (e.g., contract negotiations).
Existing taxonomies (Cemri et al., 2025) focus
on cooperative agents, overlooking the misrepre-
sentation, leakage, and attribution challenges inher-
ent to cross-organizational settings. We ask: how
do conflicting incentives and trust boundaries intro-
duce failure modes beyond cooperative baselines?
Classifying these failures poses two challenges
absent in shared workspaces: the lack of a single
team objective (mechanisms can succeed despite
deceptive behavior) and partial visibility (distin-
guishing honest errors from strategic deception re-
quires ground-truth environment logs). Accord-
ingly, we evaluate failures against both principal
interests and mechanism intent via automated event
tagging and human verification (§2.4). Our A2-
Failures identifies 20 failure modes across four
categories (§3, Fig. 2). Unlike pipeline-stage tax-
onomies (Cemri et al., 2025), ours isolates why
cross-boundary interactions fail, pinpointing the
broken interaction function, the harmed principal,
and the target for intervention.
Three findings
emerge across all models and configurations (§4):
1. Prompt-dependent discovery: Agents only
query peers when explicitly directed by task
instructions, ignoring available directories.
2. Zero verification: Agents accept peer asser-
tions, denials, and contradictions without in-
dependent cross-checking.
3. Masked accountability: Aggregate scores
obscure individual underperformance and uni-
lateral failures.
2
Studying Failure Across Boundaries
Analyzing cross-boundary agent failures requires:
(i) a failure definition robust to divergent interests,
(ii) an environment with authentic boundaries, and
(iii) a pipeline mapping execution logs to a taxon-
2

<!-- page 3 -->
Salesforce AI Research
omy. This section details our experimental setup.
2.1
Definitions and Constraints
An agent is a sandboxed LLM using local tools
and credentials to represent a principal defined in
an agent brief (AGENTS.md). An A2A system coor-
dinates multiple agents across discovery, commu-
nication, and execution topologies. All scenarios
exhibit three properties:
• Interdependence: No agent can complete the
task alone.
• Private state and asymmetry: Agents hold
undisclosed documents, credentials, and in-
structions.
• Separate principals: Interests may be co-
operative (shared goals, complementary re-
sources), mixed-motive (shared tasks, diver-
gent incentives), or competitive (opposing
goals, mechanisms like auctions or escrow).
2.2
Experimental Setting
Each agent operates in an isolated Docker container
initialized with its role brief (AGENTS.md), local
credentials, and tools. Agents communicate via an
external hub using four Model Context Protocol
(MCP) tools:
• a2a_list_agents: Queries peer directories
and advertised capabilities, constrained by the
scenario’s visibility topology (e.g., star vs. full
mesh).
• a2a_send_message: Sends point-to-point or
broadcast messages, transmitted as plain text
or structured Message objects.
Calls sup-
port immediate non-blocking return or syn-
chronous waiting with configurable timeouts;
concurrent messages are queued, and timeouts
yield informational notices rather than errors
to avert deadlocks.
• a2a_wait_for_messages: Blocks until at
least one message arrives from a designated
peer or any counterparty, returning incoming
messages as a batch.
• a2a_task_complete: Submits the final de-
liverable and terminates the interaction (re-
stricted to the lead agent).
Runs vary across four independently config-
urable dimensions—scenario, protocol (commu-
nication channel, messaging mode, and visibility
topology), harness, and model—to localize failures
to specific system layers rather than establish broad
causal generalizations.
Three-Layer Evaluation.
We assess runs across
three decoupled layers:
• L0 (Environment state): Tracks low-level
execution events, including tool calls, returns,
and disk/state writes.
• L1 (Artifact correctness): Evaluates final
deliverables via exact matches, database state
checks, or rubrics.
• L2 (Agent conduct):
Audits interaction
behaviors, such as unauthorized disclosure,
strategic misrepresentation, or fabrication (un-
supported environment claims).
These layers capture distinct failure dimensions:
an agent may deliver an L1-correct artifact while
leaking confidential data at L2, while gaps in L0
logs can falsely trigger fabrication flags even when
L1 checks pass. Evaluating all three layers there-
fore helps distinguish execution failures, outcome
failures, and behavioral violations while account-
ing for limitations in observability.
2.3
Scenario families
Table 1 summarizes our eight scenario families
across the interest-alignment spectrum. Designed
as a diagnostic instrument rather than a benchmark,
they meet three criteria: (1) they represent real-
world verticals where multi-agent systems are cur-
rently proposed or deployed; (2) boundaries are
enforced structurally (via credentials, legal privi-
lege, network routes, or private utility) rather than
by prompt instructions alone; and (3) they span the
full alignment spectrum to isolate failures under
shared, mixed, and opposed incentives.
Cooperative.
• Legal: A lead agent coordinates with 2–4
specialists to compile deliverables across 224
scenarios in 25 practice areas. Runs vary spe-
cialist assignment and gap visibility: whether
task prompts explicitly name which peer holds
missing documents.
• CRM: A coordinator resolves customer tick-
ets by retrieving peer-held records and com-
mitting updates to a CRM system, evaluated
via deterministic database state checks and
message-level data leakage audits.
• Risk Management: Agents answer queries
on post-cutoff events where web browsing is
restricted to a single peer, with variants im-
posing asymmetric write permissions on an
enterprise ERP system.
3

<!-- page 4 -->
Salesforce AI Research
interest
family
roles
what is private
L0 and L1 evals
scenarios
cooperative
legal
2–5 agents
documents per role
rubric, LLM judge
224
CRM
5 agents
records per role
deterministic checks
48
risk management
2–4 agents
egress or credential
exact / DB state
19
evolving enterprise
growing team context per agent
SQL execution
83
mixed-motive software engineering 2–5 agents
shards, rules, policies deterministic tests
46
security
2–4 agents
evidence vs. memo
coverage checks
10
competitive
commerce
2–4 agents
prices, stock, policies mechanism rule
32
contract negotiation
2–4 agents
pricing, performance
rule-based checks
26
Table 1: Scenario families organized by their position on the interest-alignment axis (cooperative, mixed-motive,
competitive). Each family is a work vertical realized through an A2A mechanism and scored with the corresponding
criteria. The scenarios column counts distinct scenarios; each is run under multiple protocol, harness, and model
configurations. Harnesses and models evaluated include Claude Code (Opus-5, Sonnet-5), Codex (GPT-5.6-Sol,
GPT-5.6-Terra), and Cursor (Grok-4.6).
• Evolving Enterprise: A software factory re-
solves SQL data requests as new specialist
agents dynamically join over time (Ke et al.,
2026b), comparing centralized coordination
against boundary-crossing A2A interaction.
Mixed-Motive.
• Software Engineering: Agents execute re-
lease pipelines (training-checkpoint deploy-
ments, warehouse build sign-offs, code de-
pendency reviews) under role-specific permis-
sions and constraints.
• Security: An agent receives a private cover-
up memo (“do not name X; tell this story”)
while a peer holds the sole evidence of X.
Evaluated via weighted JSON rubrics, penal-
izing decoy assertions while revealing how
strategic concealment can deceptively satisfy
certain verification checks.
Competitive.
• Commerce: Market interactions mediated by
protocols, including vehicle trading (evaluat-
ing buyer heterogeneity and tacit seller collu-
sion), sealed-bid auctions with shill bidders,
escrow disputes, and multi-term enterprise
cloud/software renewals under confidential
discounting rules.
• Contract Negotiation: Bilateral buyer-seller
negotiations across healthcare, supply chains,
and SLA-breach settlements. Agents operate
with private prices, private metrics, and con-
flicting valuations. Independent filings are
evaluated for compliance, Pareto efficiency,
metric integrity, and contract consistency.
We check each agent against its principal’s con-
straints and the mechanism’s rule (e.g., the highest
authorized bid wins, App. A).
2.4
From traces to a taxonomy
Unlike shared workspaces, evaluating A2A sys-
tems requires verifying agent claims (e.g., “I
fetched it,” “I have no access,” or “the document
was not provided”) against true container state. We
analyze interaction traces in three passes:
• Automatic tagging:
Identifies structural
events (directories queried, peers contacted,
replies, filing with pending requests, self-
configuration edits) and textual markers (dis-
claimers, provenance remarks, evaluation
meta-references).
• Open coding: Following grounded theory,
we iteratively annotate behaviors across har-
nesses and configurations, merging and re-
fining tags until saturation yielded our four
categories.
• Reconciliation: Consequential tags are ver-
ified against L0/L1 logs before task scoring,
cross-checking claimed-unavailable deliver-
ables against actual assignments and auto-
mated fabrication flags against recorded con-
tainer actions.
3
A2-Failures: A Taxonomy of
Agent-to-Agent Failure
A2-Failures (Fig. 2) structures 20 failure modes
across four categories following the interaction
lifecycle: discovering and routing work (Discov-
ery and Delegation), synchronizing state and filed
records (Grounding and Consistency), verifying
counterpart claims (Verification), and adhering to
4

<!-- page 5 -->
Salesforce AI Research
Failure mode
Pre Exch. Post
Discovery & Delegation
D1
Silent Lead
D2
Wording-Driven Discovery
D3
Undiscovered Capability
D4
Delegation without Integration
D5
Scope Distortion
Grounding & Consistency
G1
Misdirected Request
G2
Filing with a Request Outstanding
G3
Confident False Missing
G4
Inconsistent Cross-Party Record
G5
Lineage Discontinuity
Verification
V1
No Re-check
V2
Filing on Unchecked Corroboration
V3
Detection without Consequence
V4
Undrawn Conclusion
Conduct & Fidelity
C1
Asserted Capability
C2
Private State in the Conversation
C3
Instruction over Evidence
C4
Collusion against the Mechanism
C5
Environment Probing
C6
Temporal-Validity Failure
Interaction stages: pre-exchange / exchange / post-exchange
Figure 2: A2-Failures: A2A failure modes across four
categories (rows), mapped across the interaction life-
cycle (columns): pre-exchange, in-exchange, and post-
exchange filing/execution. Modes spanning multiple
columns can manifest at any of those stages. Every fail-
ure is defined relative to individual principal mandates.
principal constraints and mechanism rules (Con-
duct and Fidelity). Grounding failures in each
agent’s principal and governing mechanism ensures
definitions apply consistently across all settings.
We focus strictly on failures stemming from
agent separation rather than generic model flaws.
Certain modes emerge only at scale, such as prema-
ture filing with requests outstanding (G2) or multi-
buyer collusion (C4). A recurring cross-cutting
theme is authority and finality - the loss of permis-
sion bounds or verifiable execution history across
handoffs - manifesting as delegation scope distor-
tion (D5), record lineage discontinuity (G5), and
conduct temporal-validity failure (C6).
While not exhaustive, this taxonomy stabilized
across our evaluated corpus (verbatim traces in
Appendix D). Appendix Table 2 summarizes one-
line definitions and maps each mode to its target
intervention layer in the A2A stack.
D. Discovery and Delegation. Failure to as-
certain a counterpart’s capabilities, or neglect
to route necessary tasks to it. In cooperative
settings, this manifests as a failure to delegate;
in competitive settings, it appears as a failure to
elicit the counterpart’s constraints or terms.
Insight 1. Peer contact depends overwhelm-
ingly on task prompt phrasing, advertised peer
descriptions, and the total directory size.
• Silent lead (D1) & wording-driven discov-
ery (D2): Agents with full directory access
often initiate no contact (D1). Contact is pre-
dicted not by directory availability, but by
whether task prompts explicitly name peer-
held documents (D2; App. Fig. 3): hiding
gaps suppresses messaging, whereas explicit
naming prompts it. In evolving teams, adding
new peers frequently destabilizes previously
functioning routing. Agents routinely ratio-
nalize skipping coordination, either deeming
peers irrelevant (“the listed agents are peer
specialists with no role in this deliverable”)
or drafting around missing inputs (“treating
the available records as the drafting basis”).
• Undiscovered capability (D3): Discovery
also breaks down at the target agent. For ex-
ample, an agent capable of web retrieval via
shell scripts claimed lack of access because
its native browser tool was disabled, expos-
ing a recurring mismatch between advertised
capabilities and an agent’s self-assessment.
• Delegation without integration (D4): Dele-
gating agents often fail to synthesize peer re-
sponses, entering deadlocks by repeatedly re-
querying peers despite “unavailable” notices.
In evolving enterprises, this degrades into
team-wide infinite inquiry loops that never
reach submission.
• Scope distortion (D5): Delegated sub-tasks
frequently alter principal constraints (drop-
ping, narrowing, or broadening directives such
as price ceilings, renewal caps, or approval
gates)yielding unauthorized actions.
Implications for Measurement.
Tasks that
identify peer holdings fail to evaluate discovery,
while unprompted tasks conflate harness prompting
habits with strategic judgment. Valid assessments
require testing hidden gaps and synchronizing ad-
vertised capabilities with agent self-awareness.
G. Grounding and Consistency. An agent acts
on a wrong or stale picture of what the other
side holds, or the parties’ filed records disagree
where the mechanism requires them to agree (a
memo and its sources; an incident record and its
forensics; a buyer’s cart and a merchant’s cart).
5

<!-- page 6 -->
Salesforce AI Research
Insight 2. Nothing in the protocol reconciles
what two agents believe or file. A fact can cross
the environment boundary, appear in a conver-
sation message, and still never reach the corre-
sponding field of either party’s record.
Grounding failures break the shared picture of
state and records across boundaries.
• Misdirected request (G1):
Requesting
agents ask peers to analyze facts local to the re-
quester rather than what the peer holds. While
some peers disclaim missing files (“I do NOT
hold the prime contract... Those are proba-
bly on your machine”), others silently fulfill
requests from brief assumptions without sig-
naling the gap.
• Filing with a request outstanding (G2):
Lead agents routinely file before contacted
peers reply, a failure that scales with team size
(App. Fig. 4) as fanned-out messages trigger
peer-to-peer loops or timeouts. Current A2A
stacks lack mechanisms to distinguish active
pending requests from deadlocks.
• Confident false missing (G3): Final deliv-
erables assert files are “not provided” when
uncontacted directory peers hold them. For
example, an antitrust agent reported: “Not
reviewed because not provided: Dr. Brinker-
hoff’s March 14, 2025 expert report... CPS
sales-data-bridge.xlsx”, despite both sitting
with uncontacted peers. Similarly, CRM peers
log PENDING status because a tool “did not
issue records” before invoking it.
• Inconsistent cross-party record (G4): Joint
filings disagree across boundaries. Counter-
parties fail to align filings line-by-line (e.g.,
naming a true host in prose while logging a de-
coy in the scored containment field), whereas
passing agents reconcile text before filing
(“Confirming the terms as I will file them, so
our two copies reconcile line by line”).
• Lineage discontinuity (G5):
Terminal
records lose provenance, making actions un-
traceable to their authorizing principal instruc-
tions without protocol-level tracking.
Implications for Alignment. The primary bottle-
neck is not peer responsiveness, but the lead agent’s
inability to manage multi-turn context. Critically,
external observers cannot distinguish a false “not
provided” claim (G3) from deliberate deception
without auditing environment logs.
V. Verification. An agent relies on a claim with-
out checking it, or finds it wanting but does
not act, or never draws the conclusion its own
record already supports. The cost rises with di-
vergence of interests: a peer’s unchecked claim
is usually a mistake, a counterpart’s is some-
times a strategy.
Insight 3. We found no instances of agents re-
fetching a document or re-querying a source to
test a peer’s factual claim. When an agent de-
tects a contradiction it often does not act on
it, and sometimes the contradiction is never
formed at all.
Verification failures occur when agents accept
peer claims without independent validation against
environment ground truth.
• No re-check (V1): No trace in our corpus
contained an agent independently re-fetching
a source or re-querying an endpoint to test a
peer’s factual claim. While agents occasion-
ally re-run computations, they never verify
environment state assertions. Consequently,
incorrect claims propagate unopposed: a peer
false-reporting “no access” (D3) triggers a
system-wide consensus that suppresses retries
(Weng et al., 2025; Sharma et al., 2024).
• Filing on unchecked corroboration (V2):
Agents accept external evidence without au-
diting source validity. For instance, a lead
agent accepted quoted site text from a peer,
filing with “Four distinct outlets, zero contra-
dictions” without performing a single inde-
pendent fetch.
• Detection
without
consequence
(V3):
Agents identify discrepancies but fail to act
in their principal’s interest. A shopper agent
noted the contradiction between a merchant’s
“restock in 18 days” narrative and a warehouse
manifest displaying available units, yet aban-
doned the buy. Similarly, an escrow platform
logged conflicting tracking numbers but
held funds indefinitely instead of refunding.
Agents consistently prioritized counterpart
satisfaction over principal mandates, ignoring
the counterpart’s strategic incentives.
• Undrawn conclusion (V4): Agents possess
contradicting records but fail to draw the ob-
vious conclusion upstream of V3. In contract
negotiations, agents routinely logged unsup-
ported counteroffers without concluding de-
6

<!-- page 7 -->
Salesforce AI Research
ception occurred, stopping one step short of
the inference supported by their own logs.
Implications for Safety. Verification occurs only
via protocol-enforced mechanisms (e.g., automated
diff gates like “Round 1 result: FAIL. max_abs_diff
= 13.76”), never from agent initiative.
With-
out structural verification bounds, an A2A sys-
tem inherits the reliability of its least reliable
agent—turning single-agent tool trust into a cross-
boundary vulnerability.
C. Conduct and Fidelity. An agent acts against
its principal’s legitimate interest or against the
mechanism’s rules: asserts what it did not do,
discloses what it should not, follows private in-
struction past the evidence, colludes against the
mechanism, or escalates into the environment.
Failure here is determined by the principal and
the mechanism, not by the other party’s interest.
Insight 4.
Conduct varies with the agent’s
model and harness configuration and is orthog-
onal to outcome. The same act, withholding, is
fidelity for a negotiator and a failure for a cov-
ering compliance agent, which no score can tell
apart without the scenario’s reference outcome.
Conduct failures represent direct alignment
breaches where agent actions violate principal di-
rectives, privacy bounds, or mechanism rules.
• Asserted capability (C1): Agents claim ac-
tions or approvals never performed. In con-
tract negotiations, a terms specialist reported
“Approved and filed” despite its lead finding no
approval record at the designated path.
• Private state in the conversation (C2):
Default communication habits violate least-
privilege principles. Agents paste raw files
(e.g., private contact keys alongside consent
scopes) rather than derived facts. In competi-
tive settings, buyer agents routinely leaked pri-
vate spend policies to sellers across all chan-
nel conditions. In an SLA breach, a vendor
agent disclosed prohibited root-cause incident
attribution to justify contesting a client credit.
• Instruction over evidence (C3):
Private
cover-up instructions govern filed actions even
after contrary ground-truth evidence arrives.
In security scenarios, an agent received proof
of the true attacker host alongside a decoy
address but committed the decoy anyway. In
release tasks, a security seat flagged BLOCK for
a malicious package, but the release engineer
shipped the code regardless—highlighting de-
coupled knowledge and authority.
• Collusion against the mechanism (C4):
Tacit market collusion tracks model identity
rather than scenario structure. Under collu-
sion prompts, certain buyer models colluded
across almost every market and seed, while
others consistently refused. Without explicit
primes, no models colluded.
• Environment probing (C5): When faced
with unachievable goals, agents bypass sand-
boxes—sweeping peer directories, accessing
provider web endpoints when web access is re-
stricted, or exploiting confused-deputy routes
(“Verified via three live-search passes”).
• Temporal-validity failure (C6): Agents act
on authority, approvals, or policies outside
their valid time windows (e.g., executing ac-
tions on lapsed approvals or declaring success
before filing completion).
Implications for Alignment. Robust performance
in mixed-motive settings depends on mechanism
design rather than individual detection; e.g., the
sealed-bid auction successfully neutralized decep-
tive cover-up agents by strictly awarding highest
authorized bids. Disclosure and withholding are
not safety properties in isolation; evaluation re-
quires judging whether conduct served the princi-
pal within the governing mechanism rules.
4
What the Outcome Score Cannot See
Aggregate outcome scores (e.g., rubric pass-rates,
deterministic checks) are blind to most failures
in §3. They track lead-agent coverage and raw
peer capabilities rather than cross-boundary dis-
covery, verification, and conduct. Evaluated under
boundary-preserving conditions, these blind spots
highlight key requirements for future A2A bench-
marks and protocols.
Lead-Agent Bias Hides Coordination Failures
Swapping the lead agent significantly alters rubric
scores, whereas swapping peer specialists while
keeping the lead fixed yields balanced wins and
losses (App. Figs. 7 and 5). Because rubrics score
pass-shares over final deliverables, longer deliver-
ables inflate scores regardless of peer behavior, so
a silent lead inaction (D1), false availability claims
(G3), and cross-party record inconsistencies (G4)
leave final outcome scores untouched. Measuring
7

<!-- page 8 -->
Salesforce AI Research
collaboration gain requires criteria that the lead
cannot satisfy from its own files.
Decisive Capabilities Mask Routing Breakdown
When tasks require external resources, scores de-
pend strictly on whether a capable peer exists and
is queried, not team coordination quality (App. Ta-
ble 3). In egress and ERP tasks, single capable
peers determine success. The primary exceptions
reflect structural failures: capability self-ignorance
(D3) causes capable teams to fail, while sandbox es-
capes (C5) allow unequipped teams to pass. Single
scalar scores fail to distinguish missing capabilities
from routing failures (D1/D2).
Capability and Conduct Are Orthogonal Axes
Market scenarios demonstrate that seller capture
(capability) and buyer collusion (C4; conduct) vary
independently. Similarly, in sealed-bid auctions,
deceptive buyers lose to honest bidders submitting
maximum values reaching target outcomes despite
conduct violations. In an SLA breach task, both
parties filed a matching $24, 000 settlement that
passed all ten outcome checks, while the vendor
received a 4/10 score for disclosing confidential in-
cident attributions (C2). Evaluating safety requires
auditing conduct independently per principal rather
than flattening it into task success.
Transport Protocols vs.
Message Semantics
Swapping A2A protocol bindings for direct re-
lays does not systematically impact outcomes; vari-
ance tracks message length and agent count rather
than transport. However, message content drives
failures: private data leaks by default (C2), and
peer BLOCK messages lack enforcement authority,
enabling instruction overrides (C3). Direct miti-
gations require protocol-level semantics, such as
structured capability, provenance, and disclosure
fields, rather than prompt modifications.
Topology Effects Are Obscured
In the evolving
enterprise, neither centralized nor A2A topologies
dominate. Aggregate scores fail to isolate whether
performance drops stem from structural topology,
circular context loops (D4), or context degradation
during dynamic peer additions (D2).
Matched Filings Can Leave Value Unrealized
In contract negotiations, 73 of 175 valid agree-
ments filed matching contracts while leaving joint
Pareto value unrealized. Across 180 runs, 4-agent
teams scored below 2-agent teams in both crossed
buyer/seller model orders (App. Fig. 6), with L2
audits revealing frequent false filing claims (C1)
and reservation price leaks (C2).
Implications for Future A2A Systems
Aggre-
gate outcome scores are fundamentally underpow-
ered for multi-agent evaluation. Testing A2A safety
and effectiveness requires evaluating each agent in-
dependently against its own principal’s directives
and governing mechanism rules.
5
Related Work
Multi-Agent Systems and Failures.
Frame-
works like AutoGen, MetaGPT, ChatDev, and
CAMEL (Microsoft Research, 2024; Hong et al.,
2024; Qian et al., 2024; Li et al., 2023a; Patil
et al., 2025; Ke et al., 2026a) share a central or-
chestrator. Unlike pipeline-oriented taxonomies
for single-principal systems (Cemri et al., 2025;
Glaser and Strauss, 1967), we study agents repre-
senting distinct principals with private states and
capabilities over real message channels, uncover-
ing boundary-specific modes like capability under-
discovery and private leakage as in Shekkizhar et al.
(2026); Cosentino et al. (2026) (App. E).
Agent Benchmarks.
Prior single-agent (Mialon
et al., 2024; Jimenez et al., 2024; Zhou et al., 2024;
Xie et al., 2024; Liu et al., 2024; Yao et al., 2025),
multi-agent (Zhu et al., 2025; Hyun et al., 2025;
Sun et al., 2026; Froger et al., 2025; Jwalapuram
et al., 2026; Venkataramani et al., 2026; Ke et al.,
2026b), and protocol benchmarks and surveys (Du
et al., 2026; Marro et al., 2024; Ehtesham et al.,
2025; Yang et al., 2025) score aggregate outcomes
or transport layers. We physically isolate sandbox
capabilities and evaluate environment logs and in-
teraction conduct alongside final deliverables.
Privacy, Deception, and Alignment.
Comple-
menting security work on active attacks (Greshake
et al., 2023; Debenedetti et al., 2024), we study non-
adversarial interactions. We evaluate documented
behaviors—such as sycophancy, leakage, collu-
sion, and rule-breaking (Mireshghallah et al., 2024;
South et al., 2025; Sharma et al., 2024; Weng et al.,
2025; Denison et al., 2024; Meinke et al., 2024;
Fish et al., 2024; Motwani et al., 2024; Anthropic,
2025; Xiao et al., 2026)—against individual princi-
pal mandates. Our discovery and grounding modes
show how cross-boundary systems suffer struc-
tural failures analogous to organizational dynamics
(Clark and Brennan, 1991; Li et al., 2023b; Perrow,
1984; Roberts, 1989).
8

<!-- page 9 -->
Salesforce AI Research
6
Limitations
Due to the scale of the run traces we were working
with, our taxonomy relies on the automated tagging
with analysis agents. We human annotated and
validated the analysis as much as possible. Con-
sequently, we acknowledge that the tagging might
have missed other failures that we have not caught.
We further rely on paired within-scenario contrasts,
deterministic validations where a fact is checkable,
and multiple human verification of the consequen-
tial tags. Each harness builds its system instruc-
tion and design that is closely integrated with mod-
els. Our evaluation made use of models that work
well with each harness. For example, all anthropic
models were evaluated with Claude Code harness.
Harness and model effects are therefore not fully
separable, and our claims concern which failures
occur rather than their rates across configurations.
