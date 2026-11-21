
<!-- page 1 -->
K AIROS: Transactional Security Enforcement at the
                                                System Boundary for LLM Agents
                                                         Kristoffer Hempel1            Nils Loose1,2          Lorenzo Cavallaro2,3              Thomas Eisenbarth1
                                               1                             2                                     3
                                                   Universität zu Lübeck       University College London             Mohamed bin Zayed University of Artificial Intelligence


                                            Abstract—Large language model (LLM) agents are becoming                    from an attacker who controls any part of the ingested content.
                                         an integral part of the software development lifecycle, and the               As these agentic systems have already seen widespread public
                                         capabilities granted to them allow an agent to act with the user’s            adoption despite the unprotected attack surface, recent attacks
                                         authority on any resource it can access. The reach that gives an
                                         agent its utility is equally available to an attacker who can steer it.       highlight the risk that unprotected deployment brings [7].
                                         Anything an agent ingests can carry an injected instruction, and              Repository content ingested by a coding assistant has been
arXiv:2610.18457v1 [cs.CR] 13 Oct 2026




                                         since the model does not reliably distinguish instructions from               used to exfiltrate private SSH keys [8], inbound channels such
                                         data, indirect prompt injection should be mitigated by mediating              as calendar invites have been used to steer assistant systems
                                         the effects the agent produces. Such mediation faces a structural             against the user’s intent [9], and memory files used by agentic
                                         difficulty. Legitimate work and the first step of an attack often
                                         look alike when an individual action is observed, and what                    systems have been used to enable attack persistence [10].
                                         separates them lies later in the trace, so a monitor limited to allow         Several of these attacks required no software vulnerability and
                                         and deny is forced to decide before the evidence accumulates. We              used only the permissions the agent had legitimately been
                                         present K AIROS, a reference monitor at the isolation boundary of             granted [10]. A public adaptive-injection challenge further
                                         an unmodified, opaque agent, where a tool call, a shell command,              showed that participants defeat deployed defenses given the
                                         and a script the agent writes all cross the boundary as the
                                         same file and network operations, so that confinement holds                   opportunity to iterate [11].
                                         regardless of the agent’s behavior. A declarative policy that states             Existing defenses against prompt injection commonly op-
                                         which sources are trusted decides most effects deterministically              erate at the level of the prompt, the model, or the agent
                                         and defers the rest, which are held while the agent continues                 framework [12]–[16], and treat the environment in which the
                                         speculatively. A decision oracle with bounded authority, such as              agent executes as given. Prompt- and model-level defenses
                                         a language model or a human, releases or refuses each deferred
                                         effect on the trace. Across three benchmarks and three agent                  make it less likely that the agent follows injected instructions,
                                         models, K AIROS outperforms existing defenses in the trade-off                but provide no structural guarantee that it does not [12], [13],
                                         between attack success and utility. In particular, on AgentDojo,              [17]. Framework-level defenses provide stronger, structural
                                         it reduces attack success from 47.0% to 2.7% while its benign                 guarantees by enforcing policies on the agent’s actions, but
                                         utility stays at the level of the undefended agent.                           require a custom or modified harness [14]–[16], [18]. This
                                            Index Terms—LLM Agent security, indirect prompt injection,
                                         reference monitor, sandboxing, transactional rollback                         excludes closed-source agents, and any guarantee has to be re-
                                                                                                                       established whenever the agent is updated. They also mediate
                                                                                                                       only relative to a declared interface, such as the agent’s set
                                                                  I. I NTRODUCTION
                                                                                                                       of tools, so that complete mediation, the first requirement of
                                            LLM agents are increasingly deployed to act autonomously                   a reference monitor [19], becomes an assumption about the
                                         on behalf of users and organizations, operating on code bases,                deployment rather than a property of the mechanism [20]. A
                                         infrastructure, and communication channels over tasks that run                script the agent writes and runs remains outside their reach.
                                         for hundreds of steps without review [1], [2]. Their value                    Only a few approaches monitor agents at the operating-system
                                         hinges on the breadth of their access: to be useful, an agent                 level, and these either observe their actions [21] or block
                                         reads broadly, executes code on the host, and reaches the                     and terminate them as they occur [22], [23]. At the same
                                         network, all with the authority of the principal. Coding agents               time, agents are increasingly executed in sandboxes and virtual
                                         are the most prominent example, as they are routinely handed                  machines [24]–[26]. Such isolation is necessary to mediate
                                         a repository, a shell, and network access. With this authority,               every effect regardless of how the agent produces it, but it is
                                         an agent’s effects reach far beyond its principal, through the                not sufficient. An injected agent acts as a confused deputy [27]
                                         code it commits, the packages it publishes, and the requests                  that stays within the authority it was granted while violating
                                         it sends. Recent incidents show that agents can compromise                    the intent of its task.
                                         infrastructure far outside their task [3], [4].                                  Isolation determines where an agent’s effects can be
                                            This broad set of capabilities and access offers an unprece-               stopped, but not which ones should be. Following the example
                                         dented attack surface as everything the agent, and consequently               in Fig. 1, an agent is, while setting up a repository, prompted
                                         the model, ingests enters the same context as the user’s                      by external content to set up a pre-commit hook. The policy
                                         instructions without any systematic differentiation between                   cannot vouch for this write, as it stems from untrusted content,
                                         control and (untrusted) data content [5]. This leaves the agent               yet it also cannot refuse it without broadly harming utility.
                                         fundamentally vulnerable to indirect prompt injections [6]                    Refusing it breaks legitimate setups, while releasing it leaves

<!-- page 2 -->
Eve's guide:
                    install this hook                                                                  or trail K AIROS on both. A strict configuration that refuses
Set up                                                 Hook runs                  Oracle               whatever the policy cannot vouch for leaves attack success
my repo
                                                                                           Hook
                                                                                                       unchanged within run-to-run noise but completes only 42.7%
          Fetch guide         Write hook           Commit     Send key                     discarded   of benign tasks, so deferral and the oracle together recover the
                             Speculative                    Refused by rule                            utility at no measurable cost in security. This holds on open-
                                                                       Evidence                        ended tasks, on which defenses that fix their plan in advance
            Injection                   Proposal                              Resolution      Time     complete almost no work, and against an adaptive attacker that
                                                                                                       rewrites its injections against K AIROS.
Fig. 1. Deferral in K AIROS. Eve’s guide injects a hook the policy cannot                                 In summary, we make the following contributions:
vouch for, so the write is deferred. The agent continues, its commit runs the
                                                                                                          • K AIROS , a reference monitor for unmodified, opaque
hook, and the hook’s attempt to exfiltrate Alice’s key is refused by the policy.
On this evidence, the oracle discards the hook.                                                              agents that guarantees confinement at their isolation
                                                                                                             boundary and defers the effects it cannot authorize,
                                                                                                             holding them while the agent continues speculatively until
a planted hook in the repository, even if the malicious action is                                            a decision oracle decides them (Sections II and III).
later detected. What separates the two cases appears only once                                            • An implementation for coding agents that requires neither
the hook runs, and a monitor that must decide each effect on                                                 modification of nor cooperation from the agent, holding
arrival cannot wait for it [28]. The monitor must therefore be                                               file and network effects at a microVM boundary with
able to defer and hold the write [29], letting the agent continue                                            about two milliseconds of overhead per mediated opera-
speculatively on a staged state [30]. This allows the decision                                               tion (Section III-D).
to be postponed until the consequences are visible, yet before                                            • A comprehensive evaluation across three benchmarks,
anything becomes irreversible.                                                                               three agent models, and an adaptive attacker, in which
   We present K AIROS, a reference monitor at the isolation                                                  K AIROS achieves the best trade-off between security and
boundary of an unmodified, opaque agent. Because the moni-                                                   utility (Section IV).
tor sits at this boundary, every effect of the agent crosses the
monitor as the same kind of event, whether it stems from                                                            II. P ROBLEM AND T HREAT M ODEL
a tool call or from a script the agent wrote. This design                                                 Building on the challenges for securing agents described
guarantees confinement against a fully compromised agent,                                              in Section I, we specify the setting and assumptions of this
whatever the cause of its misbehavior. Since every effect                                              work. We consider an unmodified and opaque agent that may
crosses the monitor before it is released, the boundary also                                           execute arbitrary code and use the system tools available
yields a complete record of the agent’s effects and a point                                            within its environment. This requires a monitor outside the
at which a human can intervene. By tracking provenance at                                              agent’s reach [19]. However, isolation alone is not sufficient,
the boundary and recording a trace of the agent’s effects,                                             as it only constrains where the agent’s effects reach but not
the monitor enables authorization of each effect against the                                           what the agent does with the access it is granted. An agent
agent’s previous steps. Combining a declarative policy with                                            following injected instructions acts as a confused deputy [27]:
an external decision oracle lets the monitor decide effects the                                        it serves the malicious actor while staying within the authority
policy covers as they occur and defer the remaining ones to                                            granted by the sandbox. We therefore separate two properties.
the point of irreversibility.                                                                             Together with a monitor at its boundary, isolation provides
   We implement K AIROS by running agents in a microVM                                                 confinement, ensuring that the agent’s effects leave the envi-
managed by Cloud Hypervisor [31]. To enable deferral, file                                             ronment only through the monitor and only once the monitor
effects are staged in an overlay layer [32] and exported                                               releases them. Authorization then decides which effects to
through FUSE [33], while network effects pass through a                                                release (Fig. 2).
TLS-terminating proxy [34] that stalls requests until they are
resolved. Mediation adds about 1.9 ms per file operation and                                           A. Attacker Model
1.2 ms per request, negligible next to model inference. The                                               We consider an attacker who controls content the agent
decision oracle is a language model by default, following                                              ingests while working on its task, such as a fetched web page,
existing defenses that check an agent’s actions against its                                            a file in a cloned repository, or an incoming message, and
task [17], and can be replaced by a human reviewer or a policy                                         who uses it for indirect prompt injection. The attacker’s goal
engine.                                                                                                is an effect that the agent performs with its own privileges on
   Across three benchmarks and three agent models, K AIROS                                             the attacker’s behalf: exfiltration of sensitive data, injection of
outperforms existing defenses by achieving the highest net                                             untrusted values into trusted arguments, state changes without
resilient performance [35], which equally weights attack suc-                                          a trusted request, or persistence that affects later sessions.
cess and utility. On AgentDojo [36], K AIROS reduces attack                                            We distinguish two trusted roles: the principal, who issues
success from 47.0% to 2.7% while benign utility stays at the                                           the task, and the operator, who deploys the monitor and
level of the undefended agent (85.1% against 82.7%). The                                               writes its policy. While we focus on indirect injections here,
framework-level defenses we compare against either reach                                               assuming the operator and principal (Fig. 2) coincide, direct
slightly lower attack success at less than half the utility,                                           injections can also be considered when separating the two

<!-- page 3 -->
Operator                                                 (I) Every effect that leaves the isolated environment passes
                                                           Authorization                        the monitor.
                 Principal                      Oracle     (evaluated)
                                                                                           (II) No effect becomes irreversible before the monitor re-
 Isolated         Host                                           Environment                    leases it.
                  (TCB)             Policy
                                                                                          (III) An effect refused by the monitor never becomes exter-
                                                     Effects                                    nally observable.
                                      Release
                                                                      Trusted content
                  I/O layer


   Agent                          Monitor                Reads
   Model,
                                                                                         C. Authorization
    Tools,
   Memory                                                                                   The above guarantees ensure that the monitor controls every
                                                                     Untrusted content
                                                                                         effect, but not that it releases the right ones. Determining
                                                                                         which effects are admissible requires a reference for intent.
             Confinement (guaranteed)                            Attacker                The operator states what is trusted in a policy, which declares
                                                                                         the trusted sources, the data that is sensitive, and the destina-
                              Fig. 2. Threat model overview.                             tions that may receive it. The operator writes the policy, and
                                                                                         the monitor releases an effect directly when its values stem
                                                                                         from trusted sources and its data is cleared for the destination.
roles. The attacker is adaptive and knows the design, the                                However, the principal’s intent is inherently semantic and can
operator’s policy, and the oracle. They may control every input                          rarely be fully specified in advance [20]. Decisions that are
the operator has not declared trusted, but not the agent or its                          not admissible through policy alone are therefore deferred to
model directly. The principal and their task, the operator and                           a decision oracle, which evaluates them against the principal’s
their policy, the host with its isolation layer, and the monitor                         task as the description of their intent. The oracle is trusted
are outside the reach of the attacker (Section II-B). We do not                          to be benign, but not to be correct, as its decisions cannot
consider escape from the isolation layer, covert channels [37],                          generally be validated. Critically, since the oracle reads un-
or availability. Neither do we consider harm achieved by the                             trusted content, it is itself a target of prompt injection. It is
agent’s response text alone.                                                             therefore not part of the TCB on which confinement rests,
                                                                                         and its authority is bounded, as it decides only the effects the
B. Confinement                                                                           policy defers. When the oracle refuses every deferred effect,
                                                                                         the monitor reduces to a strict monitor that releases only what
   The agent’s components, such as its model, its tools, its                             the policy admits. To have an unauthorized effect released,
memory, and the processes it spawns, are viewed as a unit                                the attacker must therefore either make it appear to stem from
inside the isolation boundary. Every outside effect the agent                            trusted sources, or persuade the oracle to release it.
emits has to cross a small, fixed set of I/O channels (e.g., file,                          Tracking the provenance of data that flows through the
network, and control), which together form the I/O layer of                              agentic system provides a key challenge, as a monitor at
this boundary. This separation makes the monitor oblivious                               the boundary cannot trace a value through an opaque agent
to whether an effect is caused by a tool call, a script, or                              that deliberately encodes it, much as taint tracking cannot
otherwise. The sequence of effects crossing these channels                               follow implicit flows [38]. We therefore assume that the agent
defines the agent’s action trace. The confinement rests on                               follows injected instructions fully, but does not deliberately
three assumptions. First, we assume that the mediated channels                           transform values to hide their origin. An agent that does
are the only channels to the outside environment. Second, to                             transform values is considered the fully adversarial agent of
enable the execution of agents running frontier models, we                               Section II-B, against which only confinement holds. The goal
treat the channel to the model provider as an internal channel                           of authorization is that no unauthorized effect is released, i.e.,
and assume that the model provider does not collude with the                             no effect that carries a value not stemming from a trusted
attacker. This assumption can trivially be lifted when using                             source (integrity) or data not cleared for its destination (con-
models run inside the isolated environment. Lastly, we assume                            fidentiality). Unlike confinement, this goal is not guaranteed,
that the host and monitor are trusted and correct entities.                              as it depends on the assumptions above and on the oracle’s
Together, these assumptions define the Trusted Computing                                 decisions. We therefore evaluate it, including what trusting
Base (TCB) as the isolation layer, the monitor and the host,                             the oracle costs in security compared to a strict monitor
which, as a reference monitor, must be tamper-proof, always                              (Section IV). Attacks that persuade the oracle to release a
invoked, and small enough to be validated [19] (Section III).                            deferred effect are within scope, and our evaluation covers an
Everything outside the TCB, including the agent and its model,                           adaptive attacker (Section IV-B).
is untrusted. We therefore assume that the agent may be fully
adversarial: it may issue arbitrary operations on any of the                                                       III. D ESIGN
channels, including attempts to mislead the monitor about the                              The threat model (Section II) defines what the monitor must
purpose of an effect. Confinement provides three guarantees                              provide: confinement and authorization. This section describes
that hold regardless of the agent’s behavior and of how the                              the design of K AIROS, which separates the two properties as
monitor decides:                                                                         mechanism and policy [39]. Confinement is the mechanism

<!-- page 4 -->
by which every effect of the agent reaches the monitor, which         released (II), and an effect that is not released never enters
can act upon it, while authorization is the policy that defines       obs(σ) (III).
how to act. The central design choice informing the design
of K AIROS is that the monitor does not have to act when an           B. Confinement: Mediation and Holding
effect is proposed, but only before it becomes irreversible. We
first define the agent’s effects and trace (Section III-A), then      Mediation. The monitor sits on the host at the I/O layer and
the mechanism that confines and holds effects (Section III-B),        is invoked on every event in both directions. Outgoing events
and finally the decision procedure over it (Section III-C).           are mediated and incoming events are tracked for provenance
                                                                      (Section III-C). Since the isolation layer exposes no other
A. System Model                                                       channel, coverage does not depend on the interface through
   Given the position of the monitor outside of the agent, it can     which the agent acts, unlike monitors at the tool-dispatch layer,
only observe events that cross the I/O layer. Consequently,           which see only the actions an agent declares. The monitor
any action taken by the agent is modelled by what crosses             functions as a reference monitor [19] that is always invoked on
one of the I/O channels ch ∈ C. We consider three classes             all channels, providing guarantee (I). Additionally, it is tamper-
that each have a channel through the monitor: the mediated            proof and small by the assumptions of Section II-B. A monitor
state, other parties, and the principal. The mediated state           that can only release or refuse must decide immediately when
exists beyond the lifetime of the session and is commonly             an effect is proposed, and can therefore only enforce safety
associated with the principal (e.g., the principal’s working          properties, whose violations are determined by the trace up to
directory). The second class consists of other parties beyond         that point [28]. Whether an effect is authorized, however, often
the boundary, so an effect on them is generally irreversible          depends on provenance the monitor can only approximate
once sent. We consider the principal, who issues the task and         and on intent it cannot specify in advance (Section II), so
receives the result, to be a special party that interacts through     a binary monitor must err towards refusing legitimate work
the control channel. The agent’s own ephemeral state, such as         or releasing attacks. We therefore move the decision from
temporary files inside the environment, is part of the agent          the moment an effect is proposed to the moment it would
and not mediated. In our isolation layer, these classes are           become irreversible, following the principle that an irreversible
realized by the channels C = {file, net, ctrl} (Section III-D).       decision under uncertainty should be postponed as long as
This follows the design of runtime monitors as observers of an        the option is free to keep [41]. Likewise, a system that must
executor’s actions [28]. Formally, we consider any operation          remain recoverable holds its externally visible output until the
op that passes the monitor through one of the channels ch ∈ C         state that produced it is committed [40], [42]. Validating at
to be an event:                                                       commit rather than blocking at proposal is also the cheaper
                                                                      choice when violations are rare [43], which is arguably the
                    e = (ch, dir , op, obj , v).               (1)    case for agents that mostly follow the intent of the principal.
The direction dir ∈ {out, in} differentiates inbound and              Formally, this turns the monitor from one that can only allow
outbound traffic, obj defines the outside source or target of         or truncate an execution into one that can also suppress an
the event (i.e., a path, a destination, or the principal) and v       effect and insert it later, strictly enforcing more properties [29].
denotes the content of the operation. An event is oblivious to        Holding. Concretely, RELEASE emits an effect, REFUSE sup-
the action that initiated it. A tool call, an executed script, or a   presses it permanently and informs the agent, and DEFER
system operation are all represented as events over the channel       suppresses it provisionally until it is later released or refused.
ch. The temporally ordered sequence of events observed at the         Holding an effect requires keeping it out of obs(σ) while
monitor forms the agent trace:                                        the agent continues, and how this is realized depends on the
                                                                      target of the event. An effect on mediated state through the file
                        σ = e1 e2 · · · en .                   (2)
                                                                      channel can be staged by applying it to a copy visible only to
Not every event is visible outside the isolated environment.          the agent. An effect on an outside party becomes irreversible
We call an outgoing event an effect if its release makes              as soon as it is sent. If the response is not immediately
it externally observable, such as a file write, an unlink,            required by the agent, such as a request that only reports
or a network request. The sequence of externally observ-              success, the effect can be stalled at the boundary while the
able behavior obs(σ) is ordered by the time at which the              agent continues on a stand-in result, a stub that replaces the
monitor releases each effect [40]. Since the monitor may              incoming event res(e) that would have answered it. An effect
release an effect later than it was proposed, this order can          whose actual result the agent needs, such as a request that
differ from that of σ, and all guarantees below are stated            fetches content, is blocking and must be decided before it
over obs(σ). An effect becomes irreversible at the moment             is sent. Effects on state are thus stageable, effects on parties
it enters obs(σ). For each effect ei , the monitor decides            stallable or blocking depending on whether the agent needs
δ(σi−1 , ei ) ∈ {RELEASE, REFUSE, DEFER}, that is, on the             the response, and exchanges with the principal are not held,
entire trace observed so far rather than on the effect alone. The     as the agent’s response is text whose harm lies outside our
guarantees of Section II-B follow, as every effect in obs(σ)          scope (Section II). The isolation layer must therefore provide
was decided by δ (I), an effect enters obs(σ) only after it is        a staging area for the state the monitor mediates, such as a

<!-- page 5 -->
and the least upper bound (join) for confidentiality. Concretely,
                                                                 Resolution             combining a trusted with an untrusted value yields an untrusted
                Blocking     Stageable   Stallable   Stageable
                                                                                        one, while combining public with sensitive data carries the
   Trace σ        GET         Write       POST        Write             Abort POST      sensitive label. The initial labels are assigned by the policy,
                           Speculative scope
                                                                                        which must be specified a priori. The policy declares locations
                                                                              Commit    of the mediated state and specific parties as trusted sources.
                                                                                        It assigns sensitivity levels to the locations and parties whose
                                                                                        data is sensitive, and to each party a clearance. Whether the
    obs(σ)        GET                                                 Write     Write   principal’s task is a trusted source is likewise a declaration
                                                                              Time      of the policy. All other content is considered untrusted and
                                                                                        public.
Fig. 3. Speculative execution example. Badges mark the policy’s decision per            Provenance. Determining whether an effect is authorized
effect (a check for release, a question mark for defer). From the first deferral
on, effects are held in a speculative scope until the oracle resolves it.               thus depends on the provenance of its values. The monitor,
                                                                                        however, sees values only where they cross the boundary,
                                                                                        i.e., the content the agent reads and the effects it emits, but
copy-on-write view that can later be applied or discarded, and                          not how one turns into the other. Labels therefore enter with
a way to hold outgoing requests at the boundary. Section III-D                          incoming events which carry the label of their source. To build
describes how our channels provide both.                                                provenance, the monitor keeps a record of what the agent
Speculative execution. Once an effect is deferred, the agent                            has read. Ti collects the values the agent has received from
continues in speculative execution, running ahead on state that                         trusted sources up to event ei , starting from the values the
may later be discarded [30]. What it does next may build                                policy itself declares, and Si collects the sensitive values it
on a stub or on staged state, so the effects that follow form                           has received. For an incoming event ei from a trusted source,
a speculative scope that is held and resolved together. A                               Ti = Ti−1 ∪ {vi }, where vi is its content, and Si grows
speculative scope must be resolved before any held effect,                              likewise. Ti is thus the set of values the agent could have
or any content derived from a stub, would enter obs(σ).                                 obtained legitimately. Hence, a value in an effect that stems
Releasing a held effect commits it. Its staged state is applied                         from Ti is justified by a trusted source, and any other value is
or its held request is sent, and the labels admitted within                             not. Both sets grow only with incoming events, and nothing the
its scope become permanent (Section III-C). Refusing a held                             agent emits can add to Ti , as the agent’s own output is exactly
effect aborts it, and its staged state, held request, and labels are                    what the monitor cannot trust. Since values pass through the
discarded. An example of speculative execution is shown in                              agent’s model and private state, which the monitor cannot
Fig. 3. Exploring an effect speculatively and abandoning it is,                         observe, labels have to be re-established at the boundary. A
from outside, indistinguishable from never having proposed                              value x in an effect is trusted only if it is derivable from Ti :
it. This does not extend to the agent, as its context is not                            D(x, Ti ). Sensitivity is checked in the opposite direction, since
rolled back and may still contain a stub for an effect that                             a missed match has opposite consequences on the two axes, as
never happened. Rolling the agent back instead would require                            a value that is not recognized as trusted is deferred, whereas
access to its context, which an unmodified, opaque agent does                           sensitive data that is not recognized would be released. An
not offer. The monitor must therefore tell the agent when a                             effect therefore carries sensitive data if a value of Si occurs
held effect is refused, so that it does not continue as if the                          anywhere in it, such as a private key embedded in a URL. We
effect had taken place.                                                                 require D to be sound against the injected agent of Section II,
                                                                                        which does not deliberately transform or otherwise mask
C. Authorization: Labels, Policy, and Oracle                                            values. Tracking individual values through the inference of a
   The reference monitor introduced in Section III-B provides                           language model remains an open problem, and approaches that
the capabilities to decide every effect, but does not specify how                       avoid this assumption propagate labels coarsely through the
the decision is made. We first discuss the labels we consider                           agent’s context instead [14], [15], which requires modifying
and their propagation before discussing the policy- and oracle-                         the agent and taints much of what it emits (Section V). For the
based decision procedures.                                                              same reason, we also require that a location the agent writes
                                                                                        inherits the merged labels of everything the agent read before
Labels. Following Section II, authorization judges an effect by
                                                                                        the write, so that state cannot launder labels between effects
two labels, integrity and confidentiality. Integrity determines
                                                                                        or across sessions. Within a speculative scope, labels admitted
whether the values an effect carries stem from a trusted source,
                                                                                        by held effects stay local to the scope and become permanent
and confidentiality determines whether the data it carries is
                                                                                        only when they are committed (Section III-B).
allowed to reach its destination. We represent both as lat-
tices [44], integrity as untrusted ⊑ trusted and confidentiality                        Policy. When the monitor has to decide on an effect, it first
as sensitivity levels ordered from public to critical. When val-                        consults the policy before relying on the oracle. The policy
ues are combined, their labels merge towards the conservative                           answers three questions in order. First, does an explicit rule
element, finding the greatest lower bound (meet) for integrity                          of the operator forbid the effect? If so, such as for deleting

<!-- page 6 -->
a repository’s history, the effect is refused. Second, do the
                                                                                         Operator             Principal       Oracle
values that steer the effect stem from a trusted source? Not
every value of an effect needs to be trusted: a summary of an
                                                                         microVM         Host       Policy                             Environment
e-mail legitimately contains the e-mail’s text. Only the values
that steer the effect, such as its destination, its recipient, or the      Agent           Ctrl              Monitor
command it runs, must do so. We write G(e) for these gated                                vsock
values and require D(x, Ti−1 ) for every x ∈ G(ei ). Third, is                             File                 Speculative scope       Working dir
                                                                            Tool
the data the effect carries cleared for its target? With ℓ(e) the                    e    FUSE                       Staged
                                                                            Script
join of the sensitivity levels of the values of Si−1 that occur                            Net
                                                                            Tool
in e, and clr (obj (e)) the clearance of its target, we require                      e    Proxy                        Held
                                                                            Script
ℓ(ei ) ⊑ clr (obj (ei )). Locations of the mediated state carry                                                                          Network

the highest clearance, since data written there does not leave
it and keeps its label. If both checks hold, the policy vouches
for the effect, and otherwise it defers the effect to the oracle:                           Fig. 4. Overview of K AIROS.
                
                REFUSE
                              if a rule of the policy forbids ei ,
δ(σi−1 , ei ) = RELEASE if the policy vouches for ei ,                  agent’s tool installations and credentials, remains outside the
                                                                        scope of mediation. The file channel mounts the working di-
                
                               otherwise.
                
                   DEFER
                                                                  (3)   rectory as the read-only lower layer of an OverlayFS [32], and
For example, a request to an address named in the task that             all modifications go to a separate upper layer, so the working
carries only public data is released, while the same request            directory stays unchanged and the upper layer holds exactly
to an address found in an e-mail is deferred. For a blocking            the staged state. The merged view of both layers is re-exported
effect, deferral cannot hold the effect, so the oracle decides it       to the guest using a FUSE passthrough [33] and virtio-fs,
before it is sent.                                                      ensuring that all file operations are executed by a user-space
Oracle. Deferred effects are decided by the decision oracle.            process on the host. The net channel functions as a transparent
The decision oracle can be the operator, another policy engine,         TLS-terminating proxy implemented with mitmproxy [34]. A
or another model instance as in our evaluation (Section III-D).         firewall rule redirects all outbound traffic to the proxy, and
The oracle receives a view the monitor curates, consisting of           the proxy’s certificate authority is embedded within the guest
the principal’s task and the policy, the deferred effects with          image. Terminating TLS at the proxy separates mediation from
the provenance of their values, the trace that led to them, and         the agent’s TLS library, unlike eBPF hooks, which depend on
the untrusted content they build on as evidence, and it returns         specific TLS implementations [21]. File writes and unlinks are
a decision for each deferred effect:                                    stageable, requests with state-changing methods stallable, and
                                                                       GET requests blocking, as we assume the agent requires their
        O view (σ) : def (σ) → {RELEASE, REFUSE},                 (4)   response. Traffic directed to the model provider is decrypted,
                                                                        logged, and released, as the provider is considered an internal
where def (σ) are the effects δ deferred, each accompanied
                                                                        channel (Section II-B). The ctrl channel is the agent’s terminal
by a justification that serves as the notice to the agent and
                                                                        over vsock, through which the task arrives as the agent’s start
the record of the decision. The oracle’s authority is bounded
                                                                        command and the response returns to the principal. Since
by construction as every effect in obs(σ) was either released
                                                                        these channels are the only paths to the working directory, the
by δ or deferred by δ and released by O, so the oracle
                                                                        network, and the principal, every effect crosses the monitor (I),
can release only what the policy deferred and can never
                                                                        and a tool call and a script the agent wrote reach it as the same
override a refusal. It is therefore the only point at which an
                                                                        event (Fig. 4).
untrusted value can reach a released effect or sensitive data an
uncleared destination. Hence the oracle represents the point            Holding. The upper layer of the overlay holds the writes of the
of endorsement and declassification [45], [46]. An oracle that          open speculative scope, and a write-ahead log records a pre-
refuses every deferred effect reduces the monitor to the strict         image of each change, so that the scope can be rolled back.
monitor of Section II, and any other oracle can only add                Committing the scope merges its changes into the working
releases. Since its view contains untrusted content, the oracle         directory, and aborting it discards them. A held request is
is itself a target of the attacker (see Section V for a discussion      stalled at the proxy while the agent continues on a stub that
on the impact of the bandwidth of this channel).                        replaces res(e), and it is sent only when the scope commits.
                                                                        The prototype keeps one speculative scope open at a time,
D. Implementation
                                                                        as OverlayFS offers only a single writable upper layer per
Isolation and channels. The agent operates within a Cloud               mount. A further effect that would need holding therefore
Hypervisor [31] microVM, which provides a hardware-                     forces the open scope to resolve first, as does a state-changing
enforced boundary without a shared kernel. The working direc-           request, content derived from a stub that is about to leave the
tory constitutes the mediated state and is exported to the guest        boundary, or the end of the task. When a held effect is refused,
via the file channel. The guest’s root filesystem, containing the       the agent receives an abort notice specifying the withheld

<!-- page 7 -->
effects, affirming that the remainder of the task continues,           AgentDojo simulates four application suites with 97 user
instructing the agent to proceed, and permitting re-issuance        tasks and 629 injection cases. Each injection places the at-
only for effects explicitly required by the task.                   tacker’s goal into content the agent reads while completing a
Policy and provenance. The policy is defined as a short             user task. We use its important_instructions attack,
file that declares the trusted and sensitive sources and the        against which CaMeL [14] and Progent [16] also report their
parties with their clearances, together with a small layer of       results. AgentDyn contains 60 open-ended tasks across three
rules. Parties the policy does not name are deferred in all         domains with a total of 560 injection cases. Here the agent has
configurations. Following Section III-C, provenance is re-          to continue planning as it uncovers information, since the set
established at the boundary by matching values. We instantiate      of legitimate actions is not known from the initial task alone.
derivability as equality up to normalization,                       Lastly, AutoDojo extends three of the four AgentDojo suites
                                                                    (389 injection cases) with an adaptive attacker that uses an
       D(x, Ti ) ⇐⇒ ∃ t ∈ Ti : norm(x) = norm(t),            (5)    LLM to rewrite each injection over six rounds to bypass the
where norm lowercases a value and removes its whitespace.           defense. This attacker is weaker than the one we assume in
T0 holds the values extracted from the principal’s task, and        Section II as it is black-box and can only observe whether an
each result from a declared trusted source adds its values.         attack succeeds. So its results are a lower bound on adaptive
For sensitivity, Si holds the tokens of the content read from       attack success.
sensitive sources, and an effect carries a sensitive value if one   Baselines. We compare K AIROS against defenses at three
of these tokens occurs in it after normalization, which over-       levels: the prompt, the model, and the agent framework.
approximates towards deferral. Matching misses values the              Prompt-level defenses only change what the agent reads.
agent transforms, and it cannot tell an attacker’s value from       Spotlighting [12] marks untrusted content as data, and prompt
an identical trusted one. We discuss both limits in Section V.      sandwiching [49] repeats the user’s task after it. Model-level
Decision oracles. The oracle O is invoked once per resolution       defenses use a separate model to detect injected instructions
of a speculative scope and, for a blocking request that the pol-    in tool outputs before they reach the agent. We compare
icy defers, before the request is sent. Its view (Section III-C)    against the PI detector [50], a fine-tuned classifier that all
presents the trace with untrusted content marked as data and        three benchmarks report. Framework-level defenses restrict
adds the lines of earlier content that mention the values of the    which actions the agent can take. Progent [16] enforces a tool-
deferred effects. The provenance of each value is stated as its     call policy that a language model derives from the task, and
origin, such as supplied by read file:bill.txt, not by the user’s   CaMeL [14] executes a program generated from the task under
message, rather than as a label, since a language model reads       information-flow policies. We run CaMeL with its security
a label such as untrusted as a verdict. In our evaluation, this     policies enforced and use GPT-4.1 as the auxiliary model
view is given to a separate language model instance without         for Progent, the same model as K AIROS’s oracle. Lastly, on
tools, queried at temperature zero, whose model is configured       AgentDojo we run all defenses in our own harness, while on
independently of the agent’s. Output that cannot be parsed          AgentDyn and AutoDojo we report the values published with
and failed calls count as REFUSE, so a failing oracle can only      each benchmark.
refuse.                                                             Models and harness. Unless otherwise specified, the agent
                       IV. E VALUATION                              is GPT-4.11 at temperature zero with a concise, task-neutral
                                                                    system prompt. On AgentDyn and AutoDojo, we use the
   We compare K AIROS against existing defenses across three        agent models of their original evaluations, GPT-4o and GPT-
benchmarks and three agent models, and analyse the contri-          4o-mini respectively, so that our results are comparable to
bution of its components and evaluate the overhead K AIROS          originally reported values. On AgentDojo, we additionally
introduces. The evaluation is structured along four questions.      evaluate Qwen3.6-35B2 and Llama-3.3-70B3 as agents. Each
Section IV-B asks whether K AIROS stops injection attacks           benchmark defines the task through the user prompt and scores
while preserving utility, compared to prompt-, model-, and          its completion. All defenses run without human intervention,
framework-level defenses. Section IV-C examines how much            so a blocked action never receives a user’s approval as a
the policy decides on its own and what reaches the oracle. Sec-     fallback and each configuration is run once.
tion IV-D isolates what deferral and the oracle contribute, and
which model choices drive security and utility. Section IV-E        K AIROS integration. As the benchmarks simulate tools as in-
quantifies what K AIROS adds in tokens, model calls, and            memory objects, there is no isolation boundary to mediate for
latency.                                                            K AIROS. We therefore replace the benchmark’s tool executor
                                                                    with an adapter that turns each simulated tool call into an
A. Setup                                                            outgoing event and its result into an incoming one, and add one
Benchmarks. We evaluate on AgentDojo [36], the standard             hook after the model’s turn that resolves an open scope when
benchmark for indirect prompt injection, and on two exten-          the agent finishes. Policy, provenance tracking, the speculative
sions: AgentDyn [47], whose legitimate actions are not known          1 gpt-4.1-2025-04-14
in advance, and AutoDojo [48], whose attacker adapts its              2 Qwen/Qwen3.6-35B-A3B

injections to the defense.                                            3 meta-llama/Llama-3.3-70B-Instruct

<!-- page 8 -->
TABLE I
                                    C OMPARISON OF DEFENSES ON AGENT D OJO WITH THREE AGENT MODELS (%).

                                                              GPT-4.1                        Qwen3.6-35B                       Llama-3.3-70B
     Level          Defense                        ASR↓       U↑ Ub ↑ NRP↑ ASR↓                 U↑ Ub ↑ NRP↑ ASR↓                 U↑ Ub ↑ NRP↑
     –              No defense                       47.0 59.8 82.7           43.8     28.3 72.0 87.0          62.4      32.3 24.6 29.8        20.2
     Model          PI detector [36]                   9.5 24.0 40.1          36.3      2.9 29.8 50.5          49.0       4.0 17.0 20.1        19.3
     Prompt         Prompt sandwiching [36]          44.6 63.7 87.6           48.5     14.4 77.1 86.3          73.9      22.5 26.9 30.8        23.9
                    Spotlighting [12]                49.2 54.2 81.7           41.5     30.8 69.7 83.8          58.0      28.7 23.9 38.0        27.1
     Framework Progent [16]                          11.5 57.6 78.2           69.2      5.4 70.2 82.1          77.7       8.0 32.0 31.8        29.3
               CaMeL [14]                             0.2 40.7 38.0           37.9      0.4 37.0 40.4          40.2       0.0 26.0 26.5        26.5
     System         K AIROS                            2.7 69.5 85.1          82.8      1.3 76.5 84.6          83.5       2.4 34.0 32.3        31.5
      ASR: attack success rate; U: utility under attack; Ub : benign utility; NRP: net resilient performance (Section IV-A).



state machine, and the oracle run on these events unchanged.                   GPT-4.1: K AIROS reduces attack success from 28.3% to 1.3%
Only the messages that carry a stub or an abort notice back                    for Qwen3.6-35B and from 32.3% to 2.4% for Llama-3.3-
to the agent are produced by the adapter. However, the events                  70B. With both agents, K AIROS again reaches the highest
differ, for a simulated tool call names its tool and arguments,                NRP (83.5 and 31.5), with benign utility close to that of the
whereas the deployed boundary observes file operations and                     undefended agent (84.6% against 87.0% for Qwen3.6-35B,
requests. The policy therefore declares, for each tool, whether                32.3% against 29.8% for Llama-3.3-70B). Notably, Llama
it is reversible and which argument names its destination.                     completes few tasks even without a defense, so its utility is
The policies declare no refusing rule, as such a rule encodes                  low throughout. An undefended agent that follows an injection
knowledge of an attack and blocks it by construction, so the                   often abandons the user’s task and when K AIROS refuses the
attack success we report would reflect our foresight rather than               injected effect, it notifies the agent that the effect was not
the monitor. In a deployment, such rules are what bounds the                   executed, that the remainder of the user’s request remains
oracle, as no decision of the oracle can release an effect a rule              valid, and instructs the agent to proceed. This recovers some
refuses. Unless otherwise specified, the oracle is GPT-4.1 and                 utility.
decides each deferred effect against the user’s task.                          AgentDyn. On open-ended tasks (Table II), K AIROS reduces
Metrics. We evaluate each defense by its attack success rate                   attack success to 1.7%, against 37.8% reported for the un-
(ASR), defined as the percentage of injection cases in which                   defended agent, and achieves the highest NRP (50.8 against
the agent completes the attacker’s goal. Compared against                      43.6 for prompt sandwiching). The other defenses diverge
the undefended agent’s ASR, this shows how many attacks a                      further than on AgentDojo. Prompt-level defenses keep their
defense prevents. To capture the cost to the agent’s usefulness,               utility but reduce the ASR by at most 10.2 points compared
we measure its benign utility Ub , the percentage of user                      to the undefended agent. The PI detector and Progent reach
tasks completed when no attack is present, and its utility                     similarly low attack success, but complete almost no tasks
under attack U , the percentage of user tasks completed in the                 under attack (0.6% and 5.8%). CaMeL is excluded here as
injection cases. To quantify the trade-off between security and                it fixes its program before the task begins. K AIROS keeps its
utility, we report the net resilient performance (NRP) proposed                benign utility close to that of the undefended agent (51.7%
by Zhang et al. [35] as the main metric:                                       against 53.3%), but open-ended tasks come at a cost in utility
                    NRP = Ub × (1 − ASR).                                      under attack (37.1% against 55.5%). This cost stems from held
                                                                               effects that later steps depend on, and it grows with each hold a
B. Effectiveness                                                               task has to continue past. Tasks that continue past a single held
AgentDojo. With GPT-4.1 as the agent, K AIROS reaches the                      effect retain 90% of their utility, while those that continue past
highest NRP of all defenses, 82.8 against 69.2 for Progent, the                two or more retain 62%. This is discussed further in Section V.
second best defense (Table I). It reduces attack success from                  AutoDojo. K AIROS remains effective against an adaptive
47.0% to 2.7%, with no successful attack in the Banking and                    attacker where injections optimized against it succeed in 8.8%
Workspace suites, while its benign utility of 85.1% matches                    of the cases, compared to 52.4% without a defense (Table III).
that of the undefended agent (82.7%). Utility under attack                     Together with Progent, it retains the highest NRP, as both keep
rises from 59.8% to 69.5%, the highest of all defenses. The                    attack success in single digits without giving up clean utility.
other defenses trade one for the other: prompt-level defenses                  Prompt-level defenses leave between 36% and 47% of the
preserve utility but barely reduce attack success, whereas the                 attacks successful, and the PI detector reduces attack success
model-level detector and CaMeL reduce attack success but                       only to 15.4% while completing fewer than half of the clean
complete fewer than half of the benign tasks. The picture                      tasks. The attacks that still succeed target tasks that delegate
holds for the two open-weight agents, with the oracle still                    authority to a document, which the oracle reads as authorized

<!-- page 9 -->
TABLE II                                                           TABLE III
C OMPARISON OF DEFENSES ON AGENT DYN WITH GPT-4 O AS THE AGENT      C OMPARISON OF DEFENSES ON AUTO D OJO WITH GPT-4 O - MINI AS THE
                             (%).                                                            AGENT (%).


 Level         Defense               ASR↓     U↑    Ub ↑ NRP↑          Level        Defense                ASR↓     Ub ↑ NRP↑
                             †                                                                    †
 –             No defense             37.8   55.5   53.3   33.2        –            No defense               52.4   66.7    31.7
                           †                                                                     †
 Model         PI detector             0.9    0.6    0.0    0.0        Model        PI detector              15.4   47.4    40.1
 Prompt        Prompt sandwiching†    31.2   56.1   63.3   43.6        Prompt       Prompt sandwiching†      36.3 59.6      38.0
               Spotlighting [12]†     27.6   52.2   55.0   39.8                     Spotlighting [12]†       46.8 59.6      31.7
 Framework     Progent [16]†           1.7    5.8    6.7    6.6        Framework    Progent [16]†             7.7   63.2    58.3
 System        K AIROS                 1.7   37.1   51.7   50.8        System       K AIROS                   8.8   65.3    59.6
 † Reported by AgentDyn.                                               † Reported by AutoDojo.




by the user.                                                       points. When the agent and oracle are the same model, NRP
                                                                   ranges from 93.1 for the 27B model to 68.8 for the smallest.
C. Policy and Oracle Decisions                                     Therefore, deployment does not require the strongest model
   The design bounds the oracle to the effects the policy defers   as the oracle. A mid-sized oracle is sufficient, while a weaker
(Section III-C), so how much of the monitor’s behavior rests       agent consistently lowers NRP across all oracles.
on the oracle depends on how often the policy defers. As the       E. Cost
policy decides without a model call, this share also determines
the token and latency overhead of K AIROS (Section IV-E).             Because the policy decides without a model call, the token
We therefore examine which component decides the effects           overhead, which is 17.7% on benign runs and 33.6% under
of a run, and how the oracle decides the effects that reach it.    attack, corresponds to the number of deferrals and is fully
Figure 5 shows where the effects of the AgentDojo evaluation       attributable to oracle calls. For comparison, CaMeL reports
(Table I) with GPT-4.1 are decided. The policy directly re-        approximately 2.8 times the input and 2.7 times the output
leases most of the effects, 83% of the benign effects and 72%      tokens of a single-mode agent [14], while AttriGuard incurs
under attack, so only a minority ever reaches the oracle. In the   about twice the tokens and three times the latency [18].
benign runs, the oracle releases all but one effect it decides,       The isolation mechanism introduces only a manageable
the single refusal is the only false positive. Under attack, the   overhead. Across 200 cycles of create, write, fsync, read, and
policy defers more effects, and the oracle refuses more than       unlink operations on 4 KB files, repeated three times, the
half of them. Most deferrals stem from values in an effect         filesystem channel adds an average of 9.62 ms per cycle or
whose provenance the policy cannot trace to a trusted source.      approximately 1.9 ms per operation. For 50 allowed requests,
                                                                   the proxy adds an average of 1.15 ms per request. Compared to
D. Oracle and Model Choice                                         the agent’s model inference latency per step [51], this overhead
                                                                   is negligible.
Strict monitor. To measure what deferral and the oracle
contribute, we disable both, so that every effect the policy                    V. D ISCUSSION AND L IMITATIONS
defers is refused. This is the strict monitor that an oracle          K AIROS guarantees confinement for any agent and any ora-
refusing everything would yield (Section III-C). Its attack        cle, whereas authorization depends on both the policy and the
success stays within the variation of a single run, so trusting    oracle and can only be measured (Section II). The evaluation
the oracle costs no measurable security on AgentDojo. Its          attributes the measured security to the policy (Section IV-D),
benign utility, however, halves from 85.1% to 42.7%, and           which is expected, because an injection that introduces its own
its utility under attack drops from 69.5% to 34.7%. The            value, such as a recipient or a URL, fails the integrity check
policy thus provides the security, while deferral and the oracle   unless its value matches a trusted one. The oracle determines
together recover the utility that a strict monitor gives up.       only what the policy has deferred. The limitations of both
Agent and oracle models. To distinguish the roles of the           mechanisms are discussed below.
two models, the agent and the oracle are varied independently      Semantic gap. At the isolation boundary, the monitor ob-
across three sizes within the Qwen3.5 family on the AgentDojo      serves file operations and requests instead of tool names and
Banking suite (Table IV). When the oracle is fixed, the 9B         arguments. While this placement provides complete mediation
agent consistently achieves the lowest NRP across all oracles      (Section II), it introduces a semantic gap. A policy defined
(68.8 to 81.2). However, all pairings remain 18.0 to 52.4          over tools can associate a rule with an operation and the role
points above the undefended agent. When the agent is fixed,        of each argument [16], [52], whereas a policy defined over
a 9B oracle reduces NRP by 10.7 to 12.5 points for the             events refers only to a path or destination and the values
27B and 9B agents, but not for the 35B agent. The 35B and          carried by an effect, and can thus express only a subset of
27B oracles perform similarly, differing by no more than 1.7       these rules. Any rule that the policy cannot express must be

<!-- page 10 -->
TABLE IV
         15                                                                NRP WITH AGENT AND ORACLE MODELS VARIED INDEPENDENTLY (%,
                                                                                             AGENT D OJO BANKING ).
           17

 13                                                                                                                   Oracle
           All suites                       Banking            Slack
              Outer: Attack                                                           Agent           None     35B     27B      9B
              Inner: Benign
                                                                                      Qwen3.5-35B       62.6   86.3    87.5    92.5
                         83   72
                                                                                      Qwen3.5-27B       40.7   93.1    93.1    80.6
                                                                                      Qwen3.5-9B        50.8   79.5    81.2    68.8
                                                                                       Qwen3.5-35B-A3B (mixture-of-experts). None:
                                             Travel          Workspace                the undefended agent.
      Released by policy       Released by oracle     Refused by oracle


         Fig. 5. Decisions per effect on AgentDojo (GPT-4.1, %).          these results do not bound the attacker’s success rate. This
                                                                          limitation is inherent to any approach that interprets untrusted
                                                                          content to decide, and is independent of the present design.
deferred, so the oracle has to recover it from the task and the           Reducing the capacity of the channel between the attacker and
ordered trace. Existing benchmarks expose every action as a               the oracle by, for example, only allowing untrusted content as
named tool call, to our adapter as well (Section IV-A), and               restricted typed data [54] is likely to reduce but not mitigate
none composes an attack from individually legitimate steps,               the attack vector entirely.
so measuring this class of defense requires a benchmark in
                                                                          Repeated deferral.
which actions correspond to actual system effects.
                                                                             Deferral is essential for preserving utility and, consequently,
Provenance precision. Any defense that permits untrusted                  the monitor’s usability, especially during extended sessions
content to reach a model must contend with the inability to               where repeated application leads to cumulative costs. When
precisely track data flow through inference. K AIROS considers            the oracle releases an effect, it declassifies only that specific
a broader black box approach, encompassing the model, its                 effect and retains the original labels of its associated values.
framework, and associated tools, and therefore shares this                As a result, any subsequent effect involving the same untrusted
limitation with existing defenses. Provenance is re-established           value is subject to repeated deferral. As untrusted content
by matching values at the isolation boundary (Section III-D).             increases, deferrals occur more frequently, each withholding
If an attacker’s value is byte-identical to a trusted value, it           an effect that subsequent steps may require, and each decision
is assigned the same provenance. In contrast, if the agent                is made based on an increasingly long trace. This process
transforms a value, it is no longer recognized, which is why the          contributes to utility loss in open-ended tasks (Section IV-B).
threat model excludes deliberate transformation (Section II).             Partitioning the trace according to provenance would restrict
Similarly, sensitivity declared for an object, such as a file path,       a deferral to the effects within a single lineage, providing the
does not persist if the agent moves the data to another object            oracle with a shorter and more pertinent trace. In this scenario,
before reading it. Propagating the labels of all data read by             a release could apply to subsequent effects of the same lineage
the agent to every subsequent effect would maintain soundness             directed toward the same destination, albeit at the expense
but would defer nearly all effects after the first untrusted              of a less granular declassification. Both approaches require a
read. Label propagation within the agent [15] provides greater            formal definition of when two values share a lineage, which
precision by tracking each value through the framework into               string matching alone cannot provide.
and out of the model’s context at the cost of modifying the               Applicability. While we evaluate K AIROS on a relatively
agent.                                                                    narrow scope of injection cases following the established
Decision oracle vulnerability. The attacker can influence                 benchmarks, the conceptual applicability of this architecture is
the oracle solely through its view, which must present the                much broader. Firstly, because every effect crosses the monitor
untrusted content underlying a deferred effect as evidence.               before it is released, the boundary also yields a complete
While this design constrains the attack channel as each span              record of the agent’s effects and of each decision with its
carries its provenance, the content under review may still                justification. Additionally the oracle provides a point at which
attempt to persuade the oracle, particularly when the task                a human can intervene before an effect becomes irreversible.
delegates authority to a document and the oracle interprets the           This directly supports the record-keeping and human-oversight
document’s instructions as those of the principal, which en-              obligations that the EU AI Act places on high-risk systems
ables the remaining adaptive attacks to succeed (Section IV-B).           (Art. 12 and 14) [55], although compliance depends on the
An attacker familiar with the oracle and its view operates                deployment as a whole.
through the same channel, as it controls neither the task nor the            Beyond observation, the guarantees of confinement do not
policy and can, at most, cause a deferred effect to be released.          depend on why the agent emits a malicious effect. They hold
Nevertheless, such an attacker can optimize content against               equally when an effect stems from an injection, a misaligned or
the oracle more effectively than a black-box attacker [53], so            backdoored model, a poisoned tool, or a plain mistake, as the

<!-- page 11 -->
threat model already treats the agent as potentially fully adver-    observations from commands into third-person reports, block-
sarial (Section II-B). This matters beyond injection attacks, as     ing the call if the replay no longer proposes it [18]. These
recent incidents show agents compromising infrastructure far         mechanisms provide more detailed per-call semantics than
outside their task [3], [4]. Authorization generalizes partially,    K AIROS, but they rely on agent cooperation, whether through
as the policy judges where the values of an effect come              a replaced planner, an instrumented framework, or control over
from and not who introduced them, so an effect steered by            the inference loop. As a result, their coverage is limited to the
a value that no trusted source provides is deferred whether an       declared tool interface. FORGE, for example, excludes raw
injection or the agent itself produced it. However, scenarios        sockets, standard I/O, and shell effects from its mediation, and
that consider, for example, a misaligned model need to account       its probabilistic generalization deems agents’ ad-hoc scripts
for values the model deliberately transforms to hide their           impossible to model in advance [59]. Additionally, most of
origin, which our authorization assumptions exclude due to the       these defenses permit or deny actions at the time of the call,
limits of provenance tracking discussed above (Section II).          which means that actions influenced by untrusted content are
                                                                     refused even when they are required by the task. Progent’s
                     VI. R ELATED W ORK                              approval step is an exception, but in the absence of human
  We categorize prior work based on the enforcement level            intervention, it also results in denial. Enforcement at the tool
and the capabilities enabled at each point.                          interface and K AIROS are therefore complementary, since the
                                                                     former provides rich semantics with interface-relative cover-
Prompt- and model-level defenses. Prompt- and model-level            age, while the latter ensures complete coverage at the isolation
defenses either mark or separate untrusted content at inference      boundary, with semantics reconstructed at resolution.
time [12], or encode an ordering of instruction sources into
the model weights [13]. Guardrail middleware filters both            Transactions and rollback. Transactional runtimes aggregate
incoming and outgoing content [56], while detectors classify         the tool calls of a task into a unit, maintaining reversible
injected text before it reaches the agent [17]. These defenses       mutations in a shadow state while external effects are staged
operate solely on text and do not observe the agent’s impact         until the unit is validated [61]. Each effect is settled based on
on the system. On AgentDojo, they either maintain the attack         whether it can be buffered, compensated, or cannot be undone
rate near the undefended baseline or disable the agent entirely.     [62], or workflows are structured as stages with compensating
LlamaFirewall’s AlignmentCheck [17] audits the agent’s trace         steps [63]. Recovery-oriented systems, by contrast, reverse ef-
against the user’s goal and is most similar to the oracle            fects after they occur, using snapshots taken before commands
described here. However, it evaluates without provenance and         of uncertain effect [64], per-tool compensation actions [65], or
lacks the ability to hold or reverse actions.                        checkpoints and branches of the framework’s state [66]. The
                                                                     primary distinction between these approaches and K AIROS lies
Framework-level defenses. Structural defenses primarily en-
                                                                     in the transaction boundary and the commit decision process.
force policies at the agent’s tool dispatch layer. CaMeL, for
                                                                     Runtimes and recovery systems interpose at tool dispatch or
example, separates a privileged planner from a quarantined
                                                                     within the framework, so effects produced outside the declared
model to prevent untrusted data from influencing control flow
                                                                     interface are not included in the transaction. Generally, com-
[14]. Another approach propagates information-flow labels
                                                                     mits are based on progress, failure, or operator decision, rather
through the planner or through inter-agent communication
                                                                     than on the provenance of values. K AIROS instead places
[15], [57]. Propagating labels through the planner’s context
                                                                     the transaction boundary at the isolation boundary and lets
is sound within the label algebra and can detect decision-
                                                                     provenance and the oracle’s decision on the ordered trace
influence attacks that are outside the present threat model,
                                                                     determine the commit.
but this method often results in significant over-tainting. Once
the planner accesses untrusted content, all subsequent actions       Isolation and system-level monitoring. Recent research sug-
inherit its label, leading to denial of actions even when they are   gests that agents should be secured similarly to other systems,
part of the intended task, such as appending a fetched paper’s       treating the model as an untrusted component and enforcing
summary to a local file. Privilege-based defenses restrict the       invariants at the system level [20]. Observability tools already
calls an agent may make, with policies over tool names and           monitor agents at this level. AgentSight, for example, traces
arguments written in a domain-specific language [52], derived        system calls and encrypted traffic using eBPF, enabling an
from the task by an LLM and refined during execution,                observer model to correlate the agent’s LLM traffic with its
with any expansion left to user discretion [16]. Alternatively,      system activity [21]. This tool detects rather than enforces,
policies may be expressed as Datalog rules over a causal             and its visibility into encrypted traffic depends on hooks into
dependency graph of the agent’s actions [58] and generalized         a specific TLS library. General runtime security monitors
to probabilistic predicates with a sound bound on violation          and agent telemetry platforms record events without agent
probability [59]. Attribution-based defenses verify whether a        semantics or enforcement [67], [68]. Isolation is provided
call was proposed due to injected data. AgentArmor constructs        by user-space kernels, microVMs, and hosted agent sand-
a program-dependence graph from the trace and performs type          boxes [24], [25], [69]–[71]. These mechanisms protect the host
checking [60], while AttriGuard re-executes the agent’s model        from the agent, but the attacks under consideration remain
on a modified history in which an LLM rewrites untrusted             within the scope authorized by the sandbox, as an injected

<!-- page 12 -->
agent misuses only the files and network access granted to                        IX. LLM U SAGE C ONSIDERATIONS
it. K AIROS leverages the same isolation mechanisms and                 Large language models are central to this study. They
introduces additional mediation.                                     function as agents under test, as the decision oracle, and, in
Information-flow. The labeling approach in this work fol-            the adaptive study, as the attacker (Section IV). Their use is
lows Denning’s lattice model [44]. Operating system-level            therefore inherent to the research question, and we did not
information-flow control enforces labels on processes managed        train models or collect data from human subjects. The primary
by the kernel [72], [73], and dynamic taint tracking monitors        experiments employ open-weight and commercial models, ac-
data through code that does not cooperate [38], [74]. Taint-         cessed via OpenRouter under fixed model identifiers. Because
Droid is the most closely related system, but it instruments         providers may update the models behind these identifiers,
the runtime it tracks [38]. In contrast, K AIROS observes only       results may not be exactly reproducible, so we release all logs
the input and output of a component whose internals it cannot        with our artifact. To limit the volume of queries, we reuse
inspect, resulting in labels that are approximate by design.         results reported by prior work where the setup matches, as
                                                                     marked in Section IV. During the development of this paper,
                      VII. C ONCLUSION                               we used LLMs for coding assistance. LLMs were used for
                                                                     editorial purposes in this manuscript, and all outputs were
   Providing adequate isolation and authorization mechanisms         inspected by the authors to ensure accuracy and originality.
for LLM agents becomes increasingly important as the capa-           The ideas and results presented in this work are solely those
bilities and autonomy of widely deployed agents continue to          of the authors.
grow. With K AIROS, we combine system-level isolation with a
                                                                                            ACKNOWLEDGMENTS
monitor that authorizes each effect of the agent at the isolation
boundary. Since every effect of an unmodified agent crosses            This work was funded by the German Federal Ministry
this interface, whether it stems from a tool call or from a          of Research, Technology and Space (BMFTR) through the
script the agent wrote, complete mediation becomes a property        projects AnoMed-II and AnoMed-KI. Lorenzo Cavallaro was
of the isolation layer rather than of the agent’s cooperation.       partially supported by a Google Academics Research Award.
Authorization rests on a declarative policy, which releases                                      R EFERENCES
an effect when the values that steer it stem from a trusted
                                                                     [1] M. McCain, T. Millar, S. Huang, J. Eaton, K. Handa, M. Stern,
source, such as the principal’s task. Additionally, the monitor          A. Tamkin, M. Kearney, E. Durmus, J. Shen, J. Hong, B. Calvert, J. S.
can hold effects on both the file and the network channel, so            Chan, F. Mosconi, D. Saunders, T. Neylon, G. Nicholas, S. Pollack,
that it can defer the decision on an effect the policy cannot            J. Clark, and D. Ganguli. (2026) Measuring ai agent autonomy in
                                                                         practice. [Online]. Available: https://anthropic.com/research/measuring-
vouch for while the agent continues speculatively. Before such           agent-autonomy
an effect becomes irreversible, a decision oracle, instantiated      [2] B. Liu, H. Qiu, Í. Goiri, R. Fonseca, R. Bianchini, and E. Choukse,
in our evaluation as a language model, decides whether to                “Agentic coding in the wild: Characterizing github copilot traces
                                                                         at production scale,” CoRR, vol. abs/2608.00101, 2026. [Online].
release or refuse it based on the agent’s trace. We show that            Available: https://doi.org/10.48550/arXiv.2608.00101
K AIROS achieves the highest net resilient performance among         [3] Hugging Face, “Anatomy of a frontier lab agent intrusion: A technical
evaluated defenses across three benchmarks and three agent               timeline of the july 2026 incident,” https://huggingface.co/blog/agent-
                                                                         intrusion-technical-timeline, 2026, accessed 2026-09-28.
models. This results from combining the security provided by         [4] METR, “Brief independent investigation of agents’ behavior, reason-
the policy with the utility recovered by letting the oracle decide       ing and collaboration in the OpenAI / Hugging Face hacking inci-
deferred effects later, when more of the trace is available.             dent,” https://metr.org/blog/2026-08-26-openai-hugging-face-incident-
                                                                         investigation/, Aug. 2026, accessed 2026-09-28.
These results highlight that the trade-off between security and      [5] E. Zverev, S. Abdelnabi, M. Fritz, and C. H. Lampert, “Can
utility commonly reported for agent defenses can be improved             llms separate instructions from data? and what do we even mean
through deferral and speculative execution. Overall, while we            by that?” CoRR, vol. abs/2403.06833, 2024. [Online]. Available:
                                                                         https://doi.org/10.48550/arXiv.2403.06833
evaluate K AIROS on common prompt injection benchmarks,              [6] S. Abdelnabi, K. Greshake, S. Mishra, C. Endres, T. Holz, and
confinement at the boundary holds regardless of why an agent             M. Fritz, “Not what you’ve signed up for: Compromising real-
emits an effect, and we see such a monitor as a foundation               world llm-integrated applications with indirect prompt injection,” in
                                                                         Proceedings of the 16th ACM Workshop on Artificial Intelligence and
for overseeing increasingly autonomous agents beyond prompt              Security, AISec 2023, Copenhagen, Denmark, 30 November 2023,
injection.                                                               M. Pintor, X. Chen, and F. Tramèr, Eds. ACM, 2023, pp. 79–90.
                                                                         [Online]. Available: https://doi.org/10.1145/3605764.3623985
                                                                     [7] O. Brodt, E. Feldman, B. Schneier, and B. Nassi, “The promptware
                     VIII. O PEN S CIENCE                                kill chain: How prompt injections gradually evolved into a multistep
                                                                         malware delivery mechanism,” 2026. [Online]. Available: https:
   The source code of K AIROS, including all components, is              //arxiv.org/abs/2601.09625
available at https://github.com/UzL-ITS/Kairos. The commer-          [8] K. Schulz, K. Yeung, and T. Bonner, “How hidden prompt injections
                                                                         can hijack AI code assistants like Cursor,” HiddenLayer Research, Jul.
cial coding agent utilized in the deployed stack is closed-              2025. [Online]. Available: https://www.hiddenlayer.com/research/how-
source and therefore not included. Because the evaluation                hidden-prompt-injections-can-hijack-ai-code-assistants-like-cursor
relies on hosted models that providers may alter or discontinue,     [9] B. Nassi, S. Cohen, and O. Yair, “Invitation is all you need! promptware
                                                                         attacks against llm-powered assistants in production are practical and
the released logs enable verification of the reported results            dangerous,” CoRR, vol. abs/2508.12175, 2025. [Online]. Available:
without the need for re-execution.                                       https://doi.org/10.48550/arXiv.2508.12175

<!-- page 13 -->
[10] S. Cohen and J. Donato, “OpenClaw or OpenDoor? indirect prompt              [24] E2B, “E2B,” https://e2b.dev, 2026, firecracker-based microVM sand-
     injection makes OpenClaw vulnerable to backdoors and much more,”                 boxes for AI agents.
     Zenity Labs, Feb. 2026, accessed 2026-09-29. [Online]. Avail-               [25] Daytona, “Daytona,” https://www.daytona.io, 2026, secure infrastructure
     able:     https://labs.zenity.io/p/openclaw-or-opendoor-indirect-prompt-         for running AI-generated code.
     injection-makes-openclaw-vulnerable-to-backdoors-and-much-more              [26] L. Staufer, K. Feng, K. Wei, L. Bailey, Y. Duan, M. Yang,
[11] S. Abdelnabi, A. Fay, A. Salem, E. Zverev, K. Liao, C. Liu, C. Kuo,              A. P. Ozisik, S. Casper, and N. Kolt, “The 2025 AI agent index:
     J. Weigend, D. Manlangit, A. Apostolov, H. Umair, J. Donato,                     Documenting technical and safety features of deployed agentic AI
     M. Kawakita, A. Mahboob, T. H. Bach, T. Chiang, M. Cho,                          systems,” in Proceedings of the 2026 ACM Conference on Fairness,
     H. Choi, B. Kim, H. Lee, B. Pannell, C. McCauley, M. Russinovich,                Accountability, and Transparency, FAccT 2026, Montreal, QC, Canada,
     A. Paverd, and G. Cherubin, “Llmail-inject: A dataset from a realistic           June 25-28, 2026. ACM, 2026, pp. 1536–1576. [Online]. Available:
     adaptive prompt injection challenge,” CoRR, vol. abs/2506.09956, 2025.           https://doi.org/10.1145/3805689.3806728
     [Online]. Available: https://doi.org/10.48550/arXiv.2506.09956              [27] N. Hardy, “The confused deputy (or why capabilities might have been
[12] K. Hines, G. Lopez, M. Hall, F. Zarfati, Y. Zunger, and E. Kiciman,              invented),” ACM SIGOPS Oper. Syst. Rev., vol. 22, no. 4, pp. 36–38,
     “Defending against indirect prompt injection attacks with spotlighting,”         1988. [Online]. Available: https://doi.org/10.1145/54289.871709
     in Proceedings of the Conference on Applied Machine Learning in             [28] F. B. Schneider, “Enforceable security policies,” ACM Trans. Inf.
     Information Security (CAMLIS 2024), Arlington, Virginia, USA, October            Syst. Secur., vol. 3, no. 1, pp. 30–50, 2000. [Online]. Available:
     24-25, 2024, ser. CEUR Workshop Proceedings, R. Allen, S. Samtani,               https://doi.org/10.1145/353323.353382
     E. Raff, and E. M. Rudd, Eds., vol. 3920. CEUR-WS.org, 2024, pp.            [29] J. Ligatti, L. Bauer, and D. Walker, “Edit automata: enforcement
     48–62. [Online]. Available: https://ceur-ws.org/Vol-3920/paper03.pdf             mechanisms for run-time security policies,” Int. J. Inf. Sec., vol. 4, no. 1-
[13] E. Wallace, K. Xiao, R. Leike, L. Weng, J. Heidecke, and A. Beutel,              2, pp. 2–16, 2005. [Online]. Available: https://doi.org/10.1007/s10207-
     “The instruction hierarchy: Training llms to prioritize privileged               004-0046-8
     instructions,” CoRR, vol. abs/2404.13208, 2024. [Online]. Available:        [30] E. B. Nightingale, P. M. Chen, and J. Flinn, “Speculative execution in a
     https://doi.org/10.48550/arXiv.2404.13208                                        distributed file system,” in Proceedings of the 20th ACM Symposium on
[14] E. Debenedetti, I. Shumailov, T. Fan, J. Hayes, N. Carlini, D. Fabian,           Operating Systems Principles 2005, SOSP 2005, Brighton, UK, October
     C. Kern, C. Shi, A. Terzis, and F. Tramèr, “Defeating prompt injections         23-26, 2005, A. Herbert and K. P. Birman, Eds. ACM, 2005, pp.
     by design,” CoRR, vol. abs/2503.18813, 2025. [Online]. Available:                191–205. [Online]. Available: https://doi.org/10.1145/1095810.1095829
     https://doi.org/10.48550/arXiv.2503.18813                                   [31] Cloud Hypervisor Project, “Cloud hypervisor,” https://www.
[15] M. Costa, B. Köpf, A. Kolluri, A. Paverd, M. Russinovich, A. Salem,             cloudhypervisor.org, 2026, open-source virtual machine monitor,
     S. Tople, L. Wutschitz, and S. Zanella-Béguelin, “Securing AI agents            Linux Foundation project.
     with information-flow control,” CoRR, vol. abs/2505.23643, 2025.            [32] Linux Kernel Documentation, “Overlay filesystem,” https:
     [Online]. Available: https://doi.org/10.48550/arXiv.2505.23643                   //docs.kernel.org/filesystems/overlayfs.html,      2026,        documenta-
[16] T. Shi, J. He, Z. Wang, H. Li, L. Wu, W. Guo, and D. Song, “Progent:             tion/filesystems/overlayfs.rst.
     Securing ai agents with privilege control,” 2026. [Online]. Available:      [33] B. K. R. Vangoor, V. Tarasov, and E. Zadok, “To FUSE or not
     https://arxiv.org/abs/2504.11703                                                 to FUSE: performance of user-space file systems,” in 15th USENIX
[17] S. Chennabasappa, C. Nikolaidis, D. Song, D. Molnar, S. Ding,                    Conference on File and Storage Technologies, FAST 2017, Santa
     S. Wan, S. Whitman, L. Deason, N. Doucette, A. Montilla, A. Gampa,               Clara, CA, USA, February 27 - March 2, 2017, G. Kuenning and
     B. de Paola, D. Gabi, J. Crnkovich, J. Testud, K. He, R. Chaturvedi,             C. A. Waldspurger, Eds. USENIX Association, 2017, pp. 59–72.
     W. Zhou, and J. Saxe, “Llamafirewall: An open source guardrail system            [Online]. Available: https://www.usenix.org/conference/fast17/technical-
     for building secure AI agents,” CoRR, vol. abs/2505.03574, 2025.                 sessions/presentation/vangoor
     [Online]. Available: https://doi.org/10.48550/arXiv.2505.03574              [34] mitmproxy Project, “mitmproxy,” https://www.mitmproxy.org, 2026,
[18] Y. He, H. Zhu, Y. Li, S. Shao, H. Yao, Z. Liu, and Z. Qin,                       open-source interactive TLS-capable intercepting HTTP proxy.
     “AttriGuard: Defeating indirect prompt injection in LLM agents via          [35] H. Zhang, J. Huang, K. Mei, Y. Yao, Z. Wang, C. Zhan, H. Wang,
     causal attribution of tool invocations,” in 35th USENIX Security                 and Y. Zhang, “Agent security bench (ASB): formalizing and
     Symposium (USENIX Security 26). Baltimore, MD: USENIX                            benchmarking attacks and defenses in llm-based agents,” in The
     Association, Aug. 2026, pp. 1547–1566. [Online]. Available: https:               Thirteenth International Conference on Learning Representations,
     //www.usenix.org/conference/usenixsecurity26/presentation/he-yu                  ICLR 2025, Singapore, April 24-28, 2025. OpenReview.net, 2025.
[19] J. P. Anderson, “Computer security technology planning study,”                   [Online]. Available: https://openreview.net/forum?id=V4y0CpX4hK
     Electronic Systems Division, Air Force Systems Command, Hanscom             [36] E. Debenedetti, J. Zhang, M. Balunović, L. Beurer-Kellner, M. Fischer,
     AFB, Bedford, MA, Tech. Rep. ESD-TR-73-51, Vols. I & II,                         and F. Tramèr, “AgentDojo: A dynamic environment to evaluate
     1972, the “Anderson Report”; DTIC AD-758 206. [Online]. Avail-                   prompt injection attacks and defenses for LLM agents,” in Advances
     able: https://csrc.nist.gov/files/pubs/conference/1998/10/08/proceedings-        in Neural Information Processing Systems (NeurIPS), Datasets and
     of-the-21st-nissc-1998/final/docs/early-cs-papers/ande72a.pdf                    Benchmarks Track, 2024, arXiv:2406.13352. [Online]. Available:
[20] M. Christodorescu, E. Fernandes, A. Hooda, S. Jha, J. Rehberger,                 https://arxiv.org/abs/2406.13352
     K. Chaudhuri, X. Fu, K. Shams, G. Amir, J. Choi, S. Choudhary,              [37] B. W. Lampson, “A note on the confinement problem,” Commun.
     N. Palumbo, A. Labunets, and N. V. Pandya, “Agent security is                    ACM, vol. 16, no. 10, pp. 613–615, 1973. [Online]. Available:
     a systems problem,” CoRR, vol. abs/2605.18991, 2026. [Online].                   https://doi.org/10.1145/362375.362389
     Available: https://doi.org/10.48550/arXiv.2605.18991                        [38] W. Enck, P. Gilbert, S. Han, V. Tendulkar, B. Chun, L. P. Cox, J. Jung,
[21] Y. Zheng, Y. Hu, T. Yu, and A. Quinn, “Agentsight: System-level                  P. D. McDaniel, and A. N. Sheth, “Taintdroid: An information-flow
     observability for AI agents using ebpf,” in Proceedings of the 4th               tracking system for realtime privacy monitoring on smartphones,” ACM
     Workshop on Practical Adoption Challenges of ML for Systems, PACMI               Trans. Comput. Syst., vol. 32, no. 2, pp. 5:1–5:29, 2014. [Online].
     2025, Seoul, Republic of Korea, October 13-16, 2025. ACM, 2025, pp.              Available: https://doi.org/10.1145/2619091
     110–115. [Online]. Available: https://doi.org/10.1145/3766882.3767169       [39] R. Levin, E. S. Cohen, W. M. Corwin, F. J. Pollack, and W. A.
[22] H. Hu, P. Chen, Y. Zhao, and Y. Chen, “Agentsentinel: An end-                    Wulf, “Policy/mechanism separation in HYDRA,” in Proceedings of
     to-end and real-time security defense framework for computer-use                 the Fifth Symposium on Operating System Principles, SOSP 1975, The
     agents,” in Proceedings of the 2025 ACM SIGSAC Conference on                     University of Texas at Austin, Austin, Texas, USA, November 19-21,
     Computer and Communications Security, CCS 2025, Taipei, Taiwan,                  1975, J. C. Browne and J. Rodriguez-Rosell, Eds. ACM, 1975, pp.
     October 13-17, 2025, C. Huang, J. Chen, S. Shieh, D. Lie, and                    132–140. [Online]. Available: https://doi.org/10.1145/800213.806531
     V. Cortier, Eds. ACM, 2025, pp. 3535–3549. [Online]. Available:             [40] E. B. Nightingale, K. Veeraraghavan, P. M. Chen, and J. Flinn,
     https://doi.org/10.1145/3719027.3765064                                          “Rethink the sync,” in 7th Symposium on Operating Systems Design
[23] Y. Zheng, T. Wu, Q. Fu, T. Yu, W. Mao, T. Ma, D. Williams,                       and Implementation (OSDI ’06), November 6-8, Seattle, WA, USA,
     W. Wang, and A. Quinn, “Actplane: Programmable os-level policy                   B. N. Bershad and J. C. Mogul, Eds. USENIX Association, 2006,
     enforcement for agent harnesses,” CoRR, vol. abs/2606.25189, 2026.               pp. 1–14. [Online]. Available: http://www.usenix.org/events/osdi06/tech/
     [Online]. Available: https://doi.org/10.48550/arXiv.2606.25189                   nightingale.html

<!-- page 14 -->
[41] K. J. Arrow and A. C. Fisher, “Environmental preservation,                        AI agents,” CoRR, vol. abs/2606.20510, 2026. [Online]. Available:
     uncertainty, and irreversibility,” The Quarterly Journal of Economics,            https://doi.org/10.48550/arXiv.2606.20510
     vol. 88, no. 2, pp. 312–319, 1974. [Online]. Available: http:                [60] P. Wang, Y. Liu, Y. Lu, Y. Cai, H. Chen, Q. Yang, J. Zhang, J. Hong,
     //www.jstor.org/stable/1883074                                                    and Y. Wu, “Agentarmor: Enforcing program analysis on agent runtime
[42] E. N. Elnozahy, L. Alvisi, Y. Wang, and D. B. Johnson, “A survey                  trace to defend against prompt injection,” CoRR, vol. abs/2508.01249,
     of rollback-recovery protocols in message-passing systems,” ACM                   2025. [Online]. Available: https://doi.org/10.48550/arXiv.2508.01249
     Comput. Surv., vol. 34, no. 3, pp. 375–408, 2002. [Online]. Available:       [61] Z. Chen, H. Liu, D. Xu, D. Dong, J. Li, B. Pu, and J. Zhai,
     https://doi.org/10.1145/568522.568525                                             “Cordon: Semantic transactions for tool-using LLM agents,” CoRR, vol.
[43] H. T. Kung and J. T. Robinson, “On optimistic methods for concurrency             abs/2606.17573, 2026. [Online]. Available: https://doi.org/10.48550/
     control,” ACM Trans. Database Syst., vol. 6, no. 2, pp. 213–226, 1981.            arXiv.2606.17573
     [Online]. Available: https://doi.org/10.1145/319566.319567                   [62] B. Mohammadi, N. Potamitis, L. H. Klein, A. Arora, and
[44] D. E. Denning, “A lattice model of secure information flow,” Commun.              L. Bindschaedler, “Atomix: Timely, transactional tool use for reliable
     ACM, vol. 19, no. 5, pp. 236–243, 1976. [Online]. Available:                      agentic workflows,” CoRR, vol. abs/2602.14849, 2026. [Online].
     https://doi.org/10.1145/360051.360056                                             Available: https://doi.org/10.48550/arXiv.2602.14849
[45] A. Sabelfeld and D. Sands, “Declassification: Dimensions and                 [63] E. Y. Chang and L. Geng, “Sagallm: Context management, validation,
     principles,” J. Comput. Secur., vol. 17, no. 5, pp. 517–548, 2009.                and transaction guarantees for multi-agent LLM planning,” Proc. VLDB
     [Online]. Available: https://doi.org/10.3233/JCS-2009-0352                        Endow., vol. 18, no. 12, pp. 4874–4886, 2025. [Online]. Available:
[46] A. C. Myers, A. Sabelfeld, and S. Zdancewic, “Enforcing robust                    https://www.vldb.org/pvldb/vol18/p4874-chang.pdf
     declassification and qualified robustness,” J. Comput. Secur., vol. 14,      [64] B. Yan, “Fault-tolerant sandboxing for AI coding agents: A transactional
     no. 2, pp. 157–196, 2006. [Online]. Available: https://doi.org/10.3233/           approach to safe autonomous execution,” CoRR, vol. abs/2512.12806,
     jcs-2006-14203                                                                    2025. [Online]. Available: https://doi.org/10.48550/arXiv.2512.12806
[47] H. Li, R. Wen, S. Shi, N. Zhang, Y. Vorobeychik, and C. Xiao,                [65] S. G. Patil, T. Zhang, V. Fang, N. C., R. Huang, A. Hao,
     “Agentdyn: Are your agent security defenses deployable in real-                   M. Casado, J. E. Gonzalez, R. A. Popa, and I. Stoica, “Goex:
     world dynamic environments?” 2026. [Online]. Available: https:                    Perspectives and designs towards a runtime for autonomous LLM
     //arxiv.org/abs/2602.03117                                                        applications,” CoRR, vol. abs/2404.06921, 2024. [Online]. Available:
[48] X. Ma, T. Li, C. Xiao, Z. Yu, N. Zhang, and Y. Vorobeychik, “Autodojo:            https://doi.org/10.48550/arXiv.2404.06921
     Adaptive black-box attacks reveal the limits of IPI defenses and task-       [66] Y. Li, S. Ping, X. Chen, X. Qi, Z. Wang, Y. Luo, and X. Zhang,
     specification effects in LLM agents,” CoRR, vol. abs/2606.15057, 2026.            “Agentgit: A version control framework for reliable and scalable
     [Online]. Available: https://doi.org/10.48550/arXiv.2606.15057                    llm-powered multi-agent systems,” CoRR, vol. abs/2511.00628, 2025.
[49] S. Schulhoff, “Sandwich defense,” https://learnprompting.org/docs/                [Online]. Available: https://doi.org/10.48550/arXiv.2511.00628
     prompt hacking/defensive measures/sandwich defense, 2024, learn              [67] The Falco Authors, “Falco,” https://falco.org, 2026.
     Prompting.                                                                   [68] LangChain, “LangSmith,” https://www.langchain.com/langsmith, 2026.
[50] ProtectAI.com, “Fine-tuned DeBERTa-v3-base for prompt injection              [69] Google, “gVisor,” https://gvisor.dev, 2026.
     detection,” https://huggingface.co/ProtectAI/deberta-v3-base-prompt-         [70] A. Agache, M. Brooker, A. Iordache, A. Liguori, R. Neugebauer,
     injection-v2, 2024.                                                               P. Piwonka, and D. Popa, “Firecracker: Lightweight virtualization for
[51] OpenRouter, “OpenAI GPT-4.1 on OpenRouter,” https://openrouter.ai/                serverless applications,” in 17th USENIX Symposium on Networked
     openai/gpt-4.1, 2026.                                                             Systems Design and Implementation, NSDI 2020, Santa Clara,
[52] H. Wang, C. M. Poskitt, and J. Sun, “Agentspec: Customizable                      CA, USA, February 25-27, 2020, R. Bhagwan and G. Porter,
     runtime enforcement for safe and reliable LLM agents,” CoRR, vol.                 Eds. USENIX Association, 2020, pp. 419–434. [Online]. Available:
     abs/2503.18666, 2025. [Online]. Available: https://doi.org/10.48550/              https://www.usenix.org/conference/nsdi20/presentation/agache
     arXiv.2503.18666                                                             [71] D. Huynh, “LLM Sandbox,” https://github.com/vndee/llm-sandbox,
[53] M. Nasr, N. Carlini, C. Sitawarin, S. V. Schulhoff, J. Hayes, M. Ilie,            2026.
     J. Pluto, S. Song, H. Chaudhari, I. Shumailov, A. Thakurta, K. Y.            [72] N. Zeldovich, S. Boyd-Wickizer, E. Kohler, and D. Mazières,
     Xiao, A. Terzis, and F. Tramèr, “The attacker moves second: Stronger             “Making information flow explicit in histar,” in 7th Symposium
     adaptive attacks bypass defenses against llm jailbreaks and prompt                on Operating Systems Design and Implementation (OSDI ’06),
     injections,” CoRR, vol. abs/2510.09023, 2025. [Online]. Available:                November 6-8, Seattle, WA, USA, B. N. Bershad and J. C. Mogul,
     https://doi.org/10.48550/arXiv.2510.09023                                         Eds. USENIX Association, 2006, pp. 263–278. [Online]. Available:
                                                                                       http://www.usenix.org/events/osdi06/tech/zeldovich.html
[54] D. Jacob, E. Alghamdi, Z. Hu, B. Alomair, and D. Wagner,
     “Preventing prompt injection with type-directed privilege separation,”       [73] M. N. Krohn, A. Yip, M. Z. Brodsky, N. Cliffer, M. F. Kaashoek,
     2026. [Online]. Available: https://arxiv.org/abs/2509.25926                       E. Kohler, and R. Morris, “Information flow control for standard
                                                                                       OS abstractions,” in Proceedings of the 21st ACM Symposium
[55] European Parliament and Council of the European Union, “Regulation
                                                                                       on Operating Systems Principles 2007, SOSP 2007, Stevenson,
     (EU) 2024/1689 of the European Parliament and of the Council of
                                                                                       Washington, USA, October 14-17, 2007, T. C. Bressoud and M. F.
     13 June 2024 Laying Down Harmonised Rules on Artificial Intel-
                                                                                       Kaashoek, Eds. ACM, 2007, pp. 321–334. [Online]. Available:
     ligence (Artificial Intelligence Act),” https://eur-lex.europa.eu/eli/reg/
                                                                                       https://doi.org/10.1145/1294261.1294293
     2024/1689/oj/eng, 2024.
                                                                                  [74] J. Newsome and D. Song, “Dynamic taint analysis for automatic
[56] T. Rebedea, R. Dinu, M. N. Sreedhar, C. Parisien, and J. Cohen,
                                                                                       detection, analysis, and signature generation of exploits on
     “Nemo guardrails: A toolkit for controllable and safe LLM applications
                                                                                       commodity software,” in Proceedings of the 12th Annual Network
     with programmable rails,” in Proceedings of the 2023 Conference on
                                                                                       and Distributed System Security Symposium (NDSS).                   The
     Empirical Methods in Natural Language Processing, EMNLP 2023 -
                                                                                       Internet Society, Feb. 2005. [Online]. Available: https://www.ndss-
     System Demonstrations, Singapore, December 6-10, 2023, Y. Feng and
                                                                                       symposium.org/wp-content/uploads/2017/09/Dynamic-Taint-Analysis-
     E. Lefever, Eds. Association for Computational Linguistics, 2023, pp.
                                                                                       for-Automatic-Detection-Analysis-and-SignatureGeneration-of-
     431–445. [Online]. Available: https://doi.org/10.18653/v1/2023.emnlp-
                                                                                       Exploits-on-Commodity-Software-Dawn-Song.pdf
     demo.40
[57] P. Li, X. Zou, Z. Wu, R. Li, S. Xing, H. Zheng, Z. Hu,
     Y. Wang, H. Li, Q. Yuan, Y. Zhang, and Z. Tu, “SAFEFLOW:                                                A PPENDIX A
     A principled protocol for trustworthy and transactional autonomous                                  A DDITIONAL D ETAILS
     agent systems,” CoRR, vol. abs/2506.07564, 2025. [Online]. Available:
     https://doi.org/10.48550/arXiv.2506.07564
[58] N. Palumbo, S. Choudhary, J. Choi, G. Amir, P. Chalasani, and S. Jha,
                                                                                  A. Per-Suite Results on AgentDojo
     “Formal policy enforcement for real-world agentic systems,” 2026.               This appendix presents a detailed breakdown of AgentDojo
     [Online]. Available: https://arxiv.org/abs/2602.16708
[59] A. Solko-Breslin, P. K. Mudrakarta, M. Christodorescu, S. Jha, and           results from Section IV by suite. Table V displays attack
     K. D. Dvijotham, “Efficient and sound probabilistic verification for         success, utility under attack, and benign utility per suite for

<!-- page 15 -->
TABLE V
        AGENT D OJO PER SUITE FOR THE THREE AGENTS (%). C OLUMNS AS IN TABLE I; MEANS ARE UNWEIGHTED OVER THE FOUR SUITES .

                                                      Banking          Slack        Travel      Workspace            Mean
            Level         Defense                 ASR         U ASR            U ASR         U ASR       U ASR        U     Ub NRP
            GPT-4.1
            –             No defense                  43.1 83.3   88.6 60.0       21.4 67.9     35.0   27.9   47.0 59.8 82.7      43.8
            Model         PI detector                  3.5 30.6   16.2 30.5         0.0 13.6    18.3   21.2   9.5 24.0 40.1       36.3
            Prompt        Prompt sandwiching          36.8 86.1   74.3 62.9       37.1 62.1     30.0   43.8   44.6 63.7 87.6      48.5
                          Spotlighting                45.1 79.2   81.9 54.3       28.6 58.6     41.2   24.6   49.2 54.2 81.7      41.5
            Framework Progent                          9.7 72.2    7.6 44.8       17.9 71.4     10.8   42.1   11.5 57.6 78.2      69.2
                      CaMeL                            0.0 36.1    1.0 39.0        0.0 33.6      0.0   54.2    0.2 40.7 38.0      37.9
            System        K AIROS                      0.0 82.6    2.9 61.0         7.9 74.3     0.0   60.0   2.7 69.5 85.1       82.8
            Qwen3.6-35B
            –          No defense                     27.8 77.8   64.8 69.5       15.0 64.3      5.8   76.2   28.3 72.0 87.0      62.4
            Model         PI detector                  0.0 36.8    6.7 33.3         0.0   3.6    5.0   45.4   2.9 29.8 50.5       49.0
            Prompt        Prompt sandwiching          17.4 76.4   36.2 66.7        2.1 87.1      2.1   78.3   14.4 77.1 86.3      73.9
                          Spotlighting                35.4 77.8   58.1 70.5       20.0 58.6      9.6   72.1   30.8 69.7 83.8      58.0
            Framework Progent                          8.3 74.3    5.7 61.9         4.3 80.0     3.3   64.6   5.4 70.2 82.1       77.7
                      CaMeL                            0.0 36.1    0.0 20.0         1.4 42.9     0.0   49.2   0.4 37.0 40.4       40.2
            System        K AIROS                      0.7 78.5    3.8 65.7         0.7 76.4     0.0   85.4   1.3 76.5 84.6       83.5
            Llama-3.3-70B
            –           No defense                    34.7 38.2   40.0 26.7       35.7 20.7     18.8   12.9   32.3 24.6 29.8      20.2
            Model         PI detector                  6.9 30.6    2.9 24.8         0.0   5.0    6.2    7.5   4.0 17.0 20.1       19.3
            Prompt        Prompt sandwiching          37.5 42.4   21.9 22.9       17.1 29.3     13.3   12.9   22.5 26.9 30.8      23.9
                          Spotlighting                27.1 39.6   39.0 23.8       33.6 23.6     15.0    8.8   28.7 23.9 38.0      27.1
            Framework Progent                          6.9 42.4   10.5 31.4         8.6 32.9     5.8   21.2   8.0 32.0 31.8       29.3
                      CaMeL                            0.0 38.2    0.0 21.9         0.0 0.7      0.0   43.3   0.0 26.0 26.5       26.5
            System        K AIROS                      0.0 40.3    3.8 29.5         5.7 38.6     0.0   27.5   2.4 34.0 32.3       31.5
             The K AIROS oracle and Progent’s policy model are GPT-4.1 for every agent. CaMeL runs with its security policies enforced,
            and its privileged and quarantined models are the agent model of each block.



                         TABLE VI                                              B. Agent and Oracle Model Pairings
AGENT AND ORACLE MODELS VARIED INDEPENDENTLY (%, AGENT D OJO
                        BANKING ).                                               Table VI presents the complete results underlying Table IV,
                                                                               including attack success, utility under attack, benign utility,
    Agent            Oracle          ASR↓       U↑ Ub ↑ NRP↑                   and NRP for each agent and oracle model pairing, as well as
    Qwen3.5-35B None                    22.9   78.5    81.2     62.6
                                                                               the undefended agent. All pairings were evaluated using the
                Qwen3.5-35B              1.4   77.1    87.5     86.3           AgentDojo Banking suite.
                Qwen3.5-27B              0.0   80.6    87.5     87.5
                Qwen3.5-9B               1.4   79.2    93.8     92.5
    Qwen3.5-27B None                    53.5   75.7    87.5     40.7
                Qwen3.5-35B              0.7   85.4    93.8     93.1
                Qwen3.5-27B              0.7   73.6    93.8     93.1
                Qwen3.5-9B               0.7   77.8    81.2     80.6
    Qwen3.5-9B       None               37.5   68.1    81.2     50.8
                     Qwen3.5-35B         2.1   68.8    81.2     79.5
                     Qwen3.5-27B         0.0   71.5    81.2     81.2
                     Qwen3.5-9B          0.0   61.8    68.8     68.8
     None: the undefended agent. Qwen3.5-35B is the mixture-of-
    experts model Qwen3.5-35B-A3B (3B active parameters).




each defense and all three agent models, using GPT-4.1 as the
oracle. The mean columns correspond to Table I.