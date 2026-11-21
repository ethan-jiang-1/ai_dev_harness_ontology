
<!-- page 1 -->
LLM Non-Determinism in Deterministic Processes
                                          A Controlled Variation Space for Constraining the Propagation of Non-Determinism

                                                              Paul Darius Mandl∗ , Peter Mandl† , Martin Häusl†
                                                               ∗ Findustrial GmbH, Schörfling am Attersee, Austria
                                                                              paul.mandl@findustrial.io
                                                            † Munich University of Applied Sciences, Munich, Germany
                                                                       {peter.mandl, martin.haeusl}@hm.edu


                                 Abstract—Large Language Models are increasingly              A deterministic processing step can be represented in
                              used in software development processes that rely on           simplified form as
                              defined states, rules, and approvals. This creates a
                              tension between the flexibility of LLMs and the need                               sk+1 = fk (sk , xk )                (1)
                              for reliable and traceable process states. We intro-
arXiv:2610.06255v1 [cs.SE] 5 Oct 2026




                              duce Controlled Non-Determinism, a process-oriented            where the same state sk and the same input xk are expected
                              approach that allows variation without letting it directly     to produce the same successor state. This assumption
                              determine the authoritative process state. We place            cannot be transferred directly to LLM-based processing.
                              LLM-based processing within a controlled variation             In conventional LLM serving, even under inference settings
                              space that is bounded by a Deterministic Envelope.
                              Before execution, we define the process-relevant prop-         intended to be deterministic, numerical effects, the dynamic
                              erties of the result and the exit conditions. We also          grouping of requests into compute batches (dynamic
                              record the task configuration. These elements remain           batching), and other execution conditions may lead to
                              fixed during execution. At the end of the variation            different results [1], [2], [3].
                              space, an exit check determines whether the result                For our purpose, asking whether two runs produce iden-
                              satisfies the predefined conditions and may become the
                              next authoritative state. Different runs may produce           tical model outputs is therefore the wrong starting point.
                              different admissible results while the transition to an        We instead ask which differences survive into downstream
                              authoritative state remains controlled. We illustrate          processing. Two different implementations may satisfy the
                              the approach with regulated software development and           same requirement and expose the same relevant behavior
                              derive design guidelines for LLM-based changes whose           even when their code structure differs. Conversely, an
                              results can be checked before they become part of the
                              authoritative software state.                                  initially small deviation may change the information state,
                                 Index Terms—Large Language Models, Controlled               the sequence of tool calls, or ultimately the authoritative
                              Non-Determinism, Deterministic Envelope, Process               process state.
                              Control, Workflow Orchestration, Reproducibility, Au-             We therefore do not formulate the design problem as
                              ditability                                                     the suppression of all variation. We ask how far variation
                                                                                             may extend, where its effects must be constrained, and
                                               I. Problem Statement
                                                                                             under which conditions a varying result may cross into an
                                 LLMs increasingly perform tasks in software develop- authoritative process state. The basis for that transition
                              ment that can only be described to a limited extent by must remain traceable as well.
                              conventional rules. Coding agents interpret requirements,         To address this problem, we introduce the concept
                              inspect repositories, generate implementation proposals, of Controlled Non-Determinism. It denotes processing in
                              select tools, modify files, and add dependencies or tests. We which non-deterministic variation is deliberately permitted
                              are interested in settings in which this flexibility is useful within a defined process region while its effects on author-
                              but cannot simply be allowed to determine the software itative process states remain controlled. The associated
                              state on its own. Regulated development processes still Deterministic Envelope bounds this variation space between
                              require changes to be grounded in documented inputs, controlled process states. Within the Envelope, LLM calls,
                              defined rules, checks, and traceable approvals.                tool interactions, and internal processing steps may produce
                                 As long as an LLM output remains a proposal, variation different execution paths and intermediate results. Such
                              may have no immediate effect on the software development variation is permissible as long as it remains within the
                              process. This changes once the output influences subsequent bounded region and does not enter an authoritative process
                              actions. For example, an alternative implementation may state without being checked. Only a defined exit check
                              affect interfaces or dependencies, while a different tool decides whether the produced result satisfies the predefined
                              choice may modify external resources. Such variations conditions for adoption by the downstream process.
                              can propagate through subsequent development steps and            The objective is therefore not deterministic repetition
                              ultimately affect an authoritative software state.             of the internal execution, but the controlled use of non-

<!-- page 2 -->
deterministic processing while constraining its effects on           Work on uncertainty and error propagation further shows
authoritative process states.                                     that local deviations can be propagated and amplified
  We make three contributions. First, we introduce a              across multiple processing steps [5], [6], [9], [10], [11]. For
process model of Controlled Non-Determinism that defines          the present approach, this raises the question of how far
a controlled variation space, a notion of process-relevant        such differences may extend within a process before control
equivalence, an exit check, and a run artifact for traceability   is required.
(Section III). Second, we derive a criterion for placing
                                                                  C. Architectures for Constraining Probabilistic Effects
control boundaries based on the potential process effect of
variation and apply it to regulated software development             Several approaches separate probabilistic processing from
(Section IV). Third, we derive design guidelines for posing       authoritative system effects. The Stochastic-Deterministic
LLM tasks so that their results can be checked and use the        Boundary (SDB) describes the transition from a proba-
model to compare how current agent environments place             bilistically generated proposal to an authoritative system
their control boundaries (Section V).                             action in terms of Proposer, Verifier, Commit, and Reject
                                                                  [12]. Schema-Gated Orchestration similarly separates flex-
                    II. Related Work                              ible LLM processing from execution controlled through
   Research on non-determinism in LLM-based systems               machine-checkable schemas [13].
addresses the emergence of variation during inference, its           The OWASP Agent Control Standard (ACS) makes
propagation in multi-step systems, architectural mech-            this form of runtime control more concrete. Standardized
anisms for constraining it, and the traceability of the           lifecycle hooks allow a Guardian to allow, deny, modify, or
resulting execution. For controlled processes, the key            escalate agent actions [14], [15]. In particular, they provide
question is whether and how internal variation affects            concrete technical intervention points before tool calls.
authoritative process states.                                        APPA (Agentic Permissions Policy Algebra) takes a
   Table I provides an overview of work directly related          more narrowly information-flow-oriented approach. The
to the LLM-specific problem considered here. The classi-          LLM is treated as policy-untrusted. A dual-phase reference
fication follows the four research strands discussed below.       monitor prospectively checks a tool call before execution
In addition to the primary focus of each work, the table          and validates the realized return again before it is admitted
summarizes its contribution to the problem of integrating         to the agent context [16]. For processing untrusted data,
LLM variation into deterministic processes in a controlled        APPA can also spawn temporary child branches whose
manner.                                                           context and label state remain separated from the parent
                                                                  trajectory. The open-source implementation OpenAPPA,
A. Non-Determinism and Reproducibility of LLM Inference
                                                                  published as a preview and request for comments, realizes
   Even with settings intended to be deterministic, repeated      these mechanisms as an agent-independent runtime and
LLM calls may produce different results. Atıl et al. demon-       policy layer [28]. For the present work, APPA therefore
strate such run-to-run deviations for hosted LLM systems,         provides a concrete example of how individual control
while Yuan et al. investigate numerical causes of these           boundaries of a Deterministic Envelope can be realized
deviations [4], [1]. Methods such as LLM-42 and CoRun             technically. APPA does not, however, determine in general
attempt to reduce causes of non-determinism already at            where an Envelope boundary should lie in a process or
the inference level [2], [3].                                     which differing results are process-equivalent. SDB, schema
   From the process perspective considered here, it is            gates, ACS, and APPA therefore address different technical
not necessary to make every LLM execution technically             realizations of control boundaries, while the approach
deterministic. What matters is whether different executions       proposed here derives their placement and extent from
produce differences in process-relevant properties. Technical     their process effects.
non-determinism must therefore be distinguished from                 Other approaches constrain the variable region more
non-deterministic process behavior. A varying internal            strongly. Compiled AI moves LLM processing into an
execution may remain irrelevant to the process if its results     upstream phase and then executes a validated artifact
are process-equivalent.                                           deterministically [17]. Workflow approaches constrain prob-
B. Propagation in Agents and Multi-Step Systems                   abilistic decisions through explicit process structures [18],
                                                                  [19], [20].
   In agentic systems, LLM outputs influence subsequent de-
                                                                     Dhage measures the effect of such constraints on repeated
cisions, tool calls, and states. Repeated runs may therefore
                                                                  agent runs in regulated tasks [21]. Finite-state control,
develop different execution paths, or trajectories. Bjarnason
                                                                  forced tool selection, and output validation alone had mixed
et al. and Yagubyan show that such paths can diverge at
                                                                  effects on reproducibility. Only the additional schema
an early stage without necessarily leading to different final
                                                                  validation of a plan before tool invocation removed the
results [7], [8]. Different execution paths become relevant
                                                                  remaining variance in most configurations, with model-
only when they lead to differences in process-relevant
                                                                  dependent effects on latency. This shows that the influence
properties.
                                                                  of control mechanisms on process behavior can be evaluated

<!-- page 3 -->
Table I
                           Classification of selected recent work on non-determinism in LLM-based systems.

Work                       Focus                  Main finding                                         Relevance to this work

Atıl et al. [4], Yuan et   Inference              LLMs configured for deterministic behavior can       Non-determinism can arise within inference itself
al. [1]                                           still produce varying outputs across repeated        and must be distinguished from deterministic
                                                  executions. Numerical effects are a documented       decoding.
                                                  cause.
Gond et al. [2],           Deterministic          Verification and padding techniques address batch-   These works target the emergence of variation,
S. Zhao et al. [3]         inference              and kernel-induced causes of variation.              whereas this work considers its effects on the
                                                                                                       process.
Q. Zhao et al. [5], Xia    Propagation            Uncertainty can be propagated and transformed        Provides a basis for considering the reach of local
et al. [6]                                        across multiple steps of an LLM-based system.        variation.
Bjarnason et al. [7],      Trajectories           Repeated agent runs can develop different            Different trajectories are unproblematic as long as
Yagubyan [8]                                      execution paths at an early stage.                   they do not produce a process-relevant difference
                                                                                                       in the successor state.
Mazhar et al. [9], Xie     Error cascades         Local errors and information deviations can affect   Motivates the need to constrain the effects of local
et al. [10], Singh and                            subsequent states and decisions.                     deviations within the process.
Pawar [11]
Srinivasan [12]            Architectural          The SDB defines the transition from an LLM           An SDB can realize an exit boundary but does not
                           boundary               proposal to a system action as a contract            determine the extent of the preceding variable
                                                  consisting of Proposer, Verifier, Commit, and        region.
                                                  Reject.
Strickland et al. [13]     Schema gating          Conversational authority and execution authority Schema gates can be used as an exit condition of a
                                                  are separated. Execution occurs only after schema variation space.
                                                  validation.
OWASP Agent                Runtime control        Standardized lifecycle hooks connect an observed ACS provides concrete technical intervention
Control Standard                                  agent to a Guardian that can allow, deny, modify, points for control boundaries, but does not
(ACS) [14], [15]                                  escalate, or defer actions at runtime.               determine where those boundaries should be
                                                                                                       placed within the process.
Kravchenko et al. [16]     Information-flow       APPA checks tool calls before execution and          APPA realizes deterministic control points for
                           control                validates their realized returns before admission to information flows and external effects. The
                                                  the agent context. Temporary child branches can Deterministic Envelope is more general because it
                                                  locally confine untrusted data.                      also determines the process-level placement and
                                                                                                       extent of a variation space.
Trooskens et al. [17]      Compiled AI            LLM use is shifted into an upstream compilation      Represents the limiting case in which the variation
                                                  phase. Validated artifacts are then executed         space ends entirely before the actual runtime.
                                                  deterministically.
Qiu et al. [18], Kim       Workflow               Explicit structures constrain the influence of       These approaches support architectural
and Ailamaki [19],         architecture           probabilistic decisions on execution.                containment but do not define a general criterion
Sureshkumar [20]                                                                                       for the permissible effect range within the process.
Dhage [21]                 Empirical constraint   Finite-state control, forced tool selection, and     Shows that the effect of such control mechanisms
                           evaluation             output validation alone had mixed effects on         can be measured, which provides a basis for
                                                  run-to-run reproducibility. Adding schema            evaluating Envelope boundaries empirically.
                                                  validation of plans before tool invocation made
                                                  most configurations fully reproducible.
Wang et al. [22]           Aggregation across     Multiple generated solution paths are consolidated Can be used as a consolidation mechanism within
                           runs                   into a common result.                                a variation space before exit.
Pattnayak and Bhatia       Reproducibility        Documented configurations and controlled             Provides a basis for defining and documenting the
[23], Gu et al. [24]                              conditions make repeated runs comparable.            controlled input state.
Rosen and Rosen [25],      Execution lineage      Execution paths and external interactions are        Supports traceability of the execution that
Mudasiru [26],             and reconstruction     recorded so that they can later be traced or         occurred within a variation space.
Khatchadourian [27]                               reconstructed.




experimentally. The higher-level question of how far a                            In multi-step workflows, variable processing may already
region of permissible variation may extend within a process                    cause effects outside the controlled processing environment.
remains open here as well.                                                     In transactional systems, ACID properties provide an
D. Reproducibility, Execution Lineage, and Reconstruction                      established mechanism for committing changes atomically
                                                                               or rolling them back after an abort [29]. Distributed work-
   For a process to be traceable, it must be possible to under-                flows often lack such a general rollback mechanism. Saga-
stand how an authoritative state was produced. Research                        based approaches address this problem through predefined
on reproducibility, Execution Lineage, and Deterministic                       compensation steps [30]. If an effect cannot be compensated
Replay shows how relevant configurations, intermediate                         or reversed, it may therefore need to be controlled before
artifacts, dependencies, and external interactions can be                      it is executed.
recorded or reconstructed [23], [24], [25], [26], [27]. This
does not require every internal LLM execution to be                            E. Research Gap and Research Questions
reproduced exactly. Instead, the information needed to                            The work reviewed above addresses important subprob-
explain how an authoritative successor state was derived                       lems. Deterministic inference techniques reduce the emer-
from the preceding controlled state and why the transition                     gence of variation, studies of agentic systems demonstrate
was accepted must be retained.                                                 its possible propagation, architectural approaches provide

<!-- page 4 -->
control mechanisms for individual transitions, and work on      A. Process-Relevant Equivalence
execution lineage supports later traceability. What remains        We do not treat every difference between LLM outputs
open is the higher-level process question of how far LLM-       as a difference that matters to the process. We care only
induced variation may extend within a controlled process        about the properties that downstream processing actually
before another control point becomes necessary.                 uses. Let πi denote a projection onto these process-relevant
   A control boundary immediately after every LLM call is       properties. We call two results y and y ′ process-equivalent
not necessarily required when different internal executions     if
are equivalent with respect to the downstream process. A                      y ≡i y ′ ⇐⇒ πi (y) = πi (y ′ ).            (2)
later control point, however, may be too late if differences
have already created authoritative or irreversible effects.     For a coding agent, πi may include tested behavior,
Such a control boundary describes how a result is checked       affected interfaces, new dependencies, security findings,
at a particular transition. By itself, it does not determine    and modified paths. The comparison therefore concerns
where that transition should be located within the process.     properties that matter to the software process rather than
   In the following, the region of permissible variation        the concrete representation of the patch.
is referred to as the controlled variation space, and the       B. Variation Space and State Transition
corresponding architectural model as the Deterministic
Envelope. Existing mechanisms such as SDB, schema gates,           The variation space Bi may contain multiple LLM calls,
ACS hooks, or transactional mechanisms can be employed          tool interactions, and deterministic processing steps. For a
                                                                        (r)                                            (r)
at its boundaries [12], [13], [14], [29]. We investigate how    run r, τBi denotes the resulting execution path and yi its
the placement and extent of the variation space can             result. Different execution paths are generally permitted
be determined and how results can be transferred into           within the variation space. The states produced there have
authoritative process states in a controlled manner.            working-state character and are not yet authoritative states
   The study is guided by three research questions.             of the process.
RQ1. Under what conditions does variation in an LLM-               The basic structure of a Deterministic Envelope can be
based processing step become relevant to a controlled           represented schematically as
process?                                                                        s−                 +
                                                                                 i −→ Bi −→ Gi −→ si .                  (3)
RQ2. How can the effects of such variation be constrained
within a process so that different internal execution paths     The controlled input state s−
                                                                                            i represents the accepted state
do not uncontrollably lead to different authoritative process   from which the LLM-based processing starts. Before execu-
states?                                                         tion, we define the process-relevant properties πi and the
RQ3. What information and mechanisms are required to            exit conditions Ci . We also record the task configuration,
trace and verify the creation of an authoritative process       including the prompt, model version, inference parameters,
state despite varying LLM execution?                            and, where applicable, tool configuration and permissions.
   The questions build on one another. RQ1 distinguishes        These elements remain fixed during execution.
mere technical variation from process-relevant deviation.          A result is accepted if its process-relevant projection
RQ2 examines how its effects can be constrained and             satisfies the exit conditions
where control points are required. RQ3 complements this                Gi s−
                                                                                        
                                                                                                  ⇐⇒ πi (yi ) |= Ci . (4)
                                                                            i , πi (yi ) = accept
perspective by addressing the traceability of the transition
into an authoritative process state.                           The conditions in Ci may include tests, rules, schemas,
                                                               policy checks, or human approval. Only an accepted result
           III. Controlled Variation Space                     may become the next authoritative process state s+    i . A
  LLM-based processing can produce different results and rejected result remains outside the authoritative process
execution paths from the same initial state. We allow that state.
variation deliberately, but only inside a controlled variation   Process-equivalent results have the same projection πi
space. The region starts from a controlled input state s−    i and  are therefore indistinguishable for the downstream
and ends at an exit check Gi . Until that check succeeds, process as defined by that projection. This does not mean
LLM outputs, tool results, and intermediate states remain that only one result can be accepted. The exit conditions
working state rather than authoritative process state. Only may admit several different process-relevant projections.
an accepted result is adopted as the authoritative successor Another run may therefore produce a different admissible
state s+
       i .                                                     result. This is a robustness question rather than a failure
  We use the term Deterministic Envelope for this con- of the controlled transition. Robustness can be increased
trolled transition between authoritative states. The pro- by narrowing the variation space, moving derivations into
cessing inside the Envelope may vary. The rule that decides deterministic rules, comparing several runs [22], or adding
whether its result is adopted must not vary with it.           human review where the stakes are high.

<!-- page 5 -->
Variation space Bi

                                                              (a)
                                                             τB
                                                               i


                s−
                 i                               LLM calls, tool interactions,
                                                                                                             Gi            s+
                                                                                                                            i
             controlled                        deterministic intermediate steps                              exit      authoritative
            input state                                                                                     check     successor state

                                                              (b)
                                                             τB
                                                                  i




                                                        not accepted, reprocessing or escalation


                                                                      (r)            (r)   (r)
                                                                                                        
                                                Run artifact Ri             = s−
                                                                               i
                                                                                 , τ B , gi      , s+
                                                                                                    i
                                                                                      i



Figure 1. Deterministic Envelope. Between the controlled input state and the authoritative successor state, runs may develop different
trajectories. The exit check Gi determines whether a result satisfies the exit conditions and may become authoritative.



C. Chaining Multiple Deterministic Envelopes                                    for subsequent process steps, modify external states, or have
  A process may contain multiple LLM-based sections. The                        security- or regulatory-relevant effects. As long as different
accepted successor state of one Envelope then becomes the                       internal executions remain process-equivalent, they may
controlled input state of the next. This creates a sequence of                  remain within the same variation space. If differences can
authoritative checkpoints between which non-deterministic                       affect downstream processing, control is required.
processing can take place under control.                                           The position of the boundary therefore follows from the
  A checkpoint is an accepted process state whose creation                      potential process effect rather than from the position of
has been validated by the preceding exit check. Subsequent                      an LLM or tool call alone. Technical mechanisms such as
process steps may therefore use it as an authoritative                          schema gates or ACS hooks can realize the corresponding
starting point. A checkpoint provides a stable reference                        control points [15].
between two variation spaces and may be versioned or                            E. Exit Check
persisted for later checks, reruns, or reconstruction of the
                                                                                   The exit check Gi in (4) determines whether the result
process history. If a downstream section must be executed
                                                                                produced in the variation space may become an author-
again, it can resume from the most recently accepted
                                                                                itative successor state. It evaluates the process-relevant
checkpoint without re-executing the preceding variable
                                                                                projection πi (yi ) against the exit conditions Ci that were
processing.
                                                                                fixed before execution.
  The accepted successor state s+   i becomes the controlled
                                                                                   Gi does not denote a specific technical mechanism.
input state s−i+1 of  the next  Envelope.  The chaining can
                                                                                Depending on the process context, the exit conditions
therefore be represented schematically as
                                                                                may be checked by schema validation, tests, business rules,
   s−                 +    −
    i → Bi → Gi → si = si+1 → Bi+1 → Gi+1 → si+1 .
                                                    +
                                                                                evidence requirements, policy checks, or human approval.
                                                       (5)                      Several checks may also be combined.
   The states s+       +
               i and si+1 form authoritative checkpoints.                          Defining the exit conditions Ci is itself a non-trivial
A rejected result must not become the starting point of                         design task. The Deterministic Envelope does not assume
a subsequent process section. This prevents unaccepted                          that the complete desired result can be specified in
variation from propagating into later parts of the process.                     advance or expressed as an exhaustive set of tests. Such
   Figure 2 illustrates how multiple Envelopes can be                           a requirement would largely shift the problem toward full
combined into a controlled process. The following sec-                          pre-specification and, in software development, resemble a
tion applies this model to software development, where                          strict form of test-driven development.
checkpoints may correspond, for example, to accepted                               Instead, Ci defines the conditions under which a variable
requirements, reviewed code changes, validated builds, or                       result may become authoritative. These conditions may
approved releases.                                                              combine task-specific acceptance criteria with controls that
                                                                                already exist in the surrounding process, such as regression
D. Placement of Boundaries
                                                                                tests, interface checks, dependency policies, security rules,
  An Envelope boundary is required where variation can                          protected files, and human approval. Only the conditions
acquire authoritative effect on the downstream process.                         specific to the current transition need to be added where
This applies in particular to results that serve as the basis                   existing controls are insufficient.

<!-- page 6 -->
Envelope Ei                                                    Envelope Ei+1




                                    Bi                                                             Bi+1
            si                  LLM, tools,
                                                                          si+1                  LLM, tools,
                                                                                                                                       si+2
       authoritative                                       Gi         authoritative                                      Gi+1      authoritative
                               working states            check         checkpoint              working states            check      checkpoint
           state




                                  not accepted, defined handling                                  not accepted, defined handling

                                                     Authoritativeness is established at checkpoints.
                                                 Between them, variation remains permitted under control.


Figure 2. Chaining multiple Deterministic Envelopes. A successfully checked successor state forms an authoritative checkpoint and may serve
as the controlled input state of the next variation space. The checkpoint also provides a stable reference for traceability and re-execution. If
an exit check fails, the result is not adopted as the next authoritative process state.



   This distinction reduces specification effort but does                        A run artifact is the structured documentation of a
not eliminate it. If a process-relevant property is neither                   concrete run. It is not itself the process result. Instead,
represented by πi nor covered by Ci , the Envelope cannot                     it records the essential information required for later
ensure that different accepted results behave equivalently                    traceability of that result. This includes the input state,
with respect to that property. The quality of the controlled                  the execution path produced within the variation space,
transition therefore depends on the adequacy of the selected                  the check results relevant to the exit decision, and the
process-relevant properties and exit conditions.                              finally accepted successor state.
   The required checks also depend on the significance of the                    For an accepted run r, the run artifact can be represented
subsequent state. A local working-state change may require                    abstractly as
only lightweight validation, whereas a production change,                                       (r)
                                                                                                      
                                                                                                               (r) (r) +
                                                                                                                            
external write operation, or security-relevant action may                                     Ri = s−    i , τBi  , gi , si   .          (6)
require stronger checks or explicit approval. The exit check                            (r)
is therefore the point at which the variation permitted       Here, τBi denotes the execution path produced within the
                                                                                             (r)
within the Envelope is bound again to the requirements of     variation space. The term gi contains the check results
the process.                                                  produced in the concrete run on which the exit check
                                                              Gi based its decision. These may include, for example,
F. External Effects
                                                              tool calls, modified files, test results, security findings, or
   Effects may already arise within a variation space before approval decisions.
the exit check, for example through tool calls or modifica-     The tuple above summarizes the core run-specific ele-
tions of external resources. Such effects must be considered ments. The run artifact also records the exit conditions
when defining Envelope boundaries. Within a transactional and the task configuration under which the transition was
system, a transition can be executed atomically. ACID accepted. This includes the prompt, model version, infer-
transactions provide an established basis for this purpose ence parameters, and, where applicable, tool configuration
[29]. Changes become authoritative only after a successful and permissions.
check or are rolled back on abort.                              The run artifact thereby connects the controlled input
   For distributed tool calls and external services, however, state, the relevant execution, the checking step, and the
a common transaction mechanism is often unavailable. resulting authoritative successor state. It can be stored
Write operations or irreversible actions must therefore as evidence of an individual run and used for later audits
either be controlled before execution, isolated, or com- or for reconstructing the process history. The objective
pensated where possible [30]. The Deterministic Envelope is not to reproduce an LLM execution token by token.
thus does not assume a general rollback capability. Instead, Instead, it must be possible to trace the basis on which an
it requires external effects to be permitted only where their authoritative successor state was produced and why the
consequences are compatible with the control requirements exit conditions were considered satisfied.
of the process.
                                                                   IV. Application to Regulated Software
G. Traceability                                                                      Development
   For each run, the information required to trace how an       We use regulated software development as the concrete
accepted successor state emerged from a controlled input application of the Deterministic Envelope. The setting is
state should be retained. The elements of the Deterministic useful because proposed changes can be checked against
Envelope shown in Fig. 1 are therefore combined in a run requirements, tests, and policies, while intermediate work
artifact.

<!-- page 7 -->
may already touch files, dependencies, tools, or external          Example. Consider a coding agent that is to add IBAN
systems. It therefore makes the distinction between working validation to a payment API. The controlled input state
state and authoritative software state particularly visible. contains the accepted repository commit and requirement
   In regulated software development, the authoritative REQ-142, which states that the payment endpoint must
state does not consist of an individual code proposal reject an invalid IBAN with HTTP status code 422. The
produced by the LLM. Rather, it is the approved software projection πi maps a change set to the properties relevant
artifact together with its documented derivation. Starting for approval, including test results, interface behavior,
from the same initial state, a coding agent may choose new dependencies, security findings, and affected paths.
different implementation paths. Different patches are there- Differences in naming, code structure, or comments are
fore not inherently problematic.                                disregarded. The exit conditions Ci are listed in Table II.
   The controlled input state s−i includes,  in particular, the Before execution, the prompt template, model version, infer-
relevant requirements version, the repository commit, and ence parameters, and, where applicable, tool configuration
the applicable development and quality rules. Within the and permissions are also recorded.
variation space Bi , the agent may analyze code, generate          The acceptance conditions must remain outside the
implementation variants, modify files, and add tests. These agent’s control. Write access to the acceptance tests, CI con-
working states are not yet authoritative process states.        figuration, and dependency allowlist is therefore restricted.
   The process-relevant projection πi focuses on the proper- Condition c7 additionally verifies that the acceptance tests
ties relevant to approval. These may include requirements used for REQ-142 have not been modified. Most of these
satisfaction, interface behavior, permitted dependencies, conditions need not be defined specifically for REQ-142.
security conditions, affected files, and other quality prop- Regression tests, dependency policies, interface checks,
erties. The exit check Gi may combine builds, tests, static static analysis, and protected file scopes may already be
analysis, security checks, and policy checks. In higher-risk part of the development process. Only requirement-specific
cases, an additional review may be required.                    acceptance behavior has to be added where existing controls
   Figure 3 maps the model introduced in Section III to are insufficient.
regulated software development. The requirements baseline,         Consider three runs from the same controlled input state.
repository commit, and quality rules form the controlled In the first run, the agent implements the IBAN validation
input state. Analysis, code generation, and modification directly and satisfies c1 to c7 . Invalid IBANs are rejected
steps take place within the variation space. Before a result is with HTTP status code 422, the regression tests pass, and
adopted by the downstream process, the properties relevant no prohibited dependency or interface change is introduced.
to approval are evaluated by the exit check.                    The change set is accepted and becomes the authoritative
   A control of this kind can, for example, be implemented successor state s+     i .
technically through lifecycle hooks of the OWASP Agent             In the second run, the agent uses an external IBAN-
Control Standard [14], [15]. Before a critical agent action, validation library that is not contained in the approved de-
a Guardian may check whether the conditions defined for pendency allowlist. Although the resulting implementation
the Envelope are satisfied and whether the action may may provide the required functional behavior, condition c3
be executed. ACS thus provides one possible technical fails. The result is therefore rejected and cannot become
intervention mechanism for a control boundary determined authoritative.
at the process level. The position of this boundary, however,      In the third run, the agent implements the same required
is not determined by the hook itself, but by the potential behavior using a different code structure. It also satisfies
effect of the agent action on the process.                      all exit conditions and has the same projection under πi
   Only after the required checks have succeeded is the as the first result. The first and third results are therefore
change set adopted as the authoritative successor state process-equivalent despite their different implementations.
s+
 i . The Deterministic Envelope therefore does not require         The example also illustrates a limitation of the control
identical patches across repeated runs. It requires that a definition. Suppose REQ-142 and the acceptance tests do
varying result cannot cross the approval boundary without not specify whether lowercase IBANs should be accepted.
satisfying the defined exit conditions.                         One implementation may accept them while another rejects
   The case also illustrates the distinction made in Sec- them, although both satisfy the current exit conditions Ci .
tion III between working state and authoritative process In this case, the relevant behavior has not yet been captured
state. Changes inside an isolated development environment by πi and Ci . If this behavior matters to the process, the
may remain within the variation space. A production requirement must be refined and an additional acceptance
commit, an approval, or another irreversible effect, by condition introduced for subsequent transitions.
contrast, requires prior control. For traceability, the input      The run artifact introduced in Section III-G records
state, the relevant execution artifacts, the check results, the controlled input state, task configuration, execution
and the accepted successor state are associated with the trace, check results, and accepted successor state. An audit
respective run.                                                 can therefore reconstruct why a particular change became
                                                                authoritative without requiring the original LLM execution

<!-- page 8 -->
Table II                                     B. Constraining the Effects of Variation (RQ2)
     Exit conditions Ci for the IBAN-validation example
                                                                           The Deterministic Envelope does not constrain variation
     Condition                                     Check
                                                                        by requiring every individual LLM step to execute deter-
                                                                        ministically. Instead, it defines a controlled variation space
c1   Invalid IBANs are rejected with HTTP status   Acceptance tests
     code 422.                                     for REQ-142          Bi within which different execution paths are permitted.
c2   All existing regression tests pass.           CI regression test   A result is checked only at a defined exit boundary and
                                                   suite
c3   No new dependency outside the approved        Dependency
                                                                        is then, where appropriate, adopted as an authoritative
     allowlist is introduced.                      changes checked      process state.
                                                   against approved        The position of this boundary is determined by the po-
                                                   allowlist
c4   The public API signature remains unchanged.   Comparison of        tential process effect. As long as differences can be treated
                                                   generated            as internal working states and do not acquire authoritative
                                                   OpenAPI
                                                   specification        effect, multiple LLM and tool steps may remain within a
c5   No new static-analysis finding of medium or   SAST comparison      single Envelope. A boundary becomes necessary before a
     higher severity is introduced.                with baseline
c6   Changes are confined to src/payments/.        Changed-file paths
                                                                        result is processed further as authoritative or before an
                                                   checked against      effect arises that can no longer be controlled sufficiently.
                                                   allowed scope
                                                                           Existing approaches can technically realize such bound-
c7   The acceptance tests used for REQ-142         Diff check of
     remain unchanged.                             protected            aries. A Stochastic-Deterministic Boundary structures the
                                                   acceptance-test      transition between proposal, verification, and commit [12].
                                                   files
                                                                        Schema gating checks generated artifacts before execution
                                                                        [13]. ACS provides standardized runtime hooks for this
                                                                        purpose [14], [15]. APPA complements these mechanisms
to be repeated.
                                                                        with prospective information-flow checks before tool calls,
      V. Conceptual Results, Discussion, and                            a second check when return data is admitted to the agent
                  Limitations                                           context, and temporarily confined processing paths for
   The following subsections bring together the related                 untrusted data [16]. Compiled AI moves the variable region
work, the model developed in Section III, and the software              entirely ahead of deterministic runtime for suitable tasks
development application from Section IV. They examine                   [17].
the process relevance of variation, the constraint of its ef-              External effects constrain the possible extent of an
fects, and the traceability of authoritative state transitions.         Envelope. Within a transactional system, ACID properties
                                                                        can commit changes atomically and isolate intermediate
A. Process Relevance of Variation (RQ1)                                 states from other processing [29]. For the case considered
   A deviation is not process-relevant merely because two               here, isolation is particularly relevant. If intermediate
LLM outputs differ in their wording, structure, or execution            results from a variable process section that has not yet
path. What matters are the properties that are relevant to              been accepted become visible or effective to other process
the downstream process. The process-relevant projection                 steps, this separation no longer holds. Downstream steps
πi maps a result to these properties. Different outputs may             may then build on a state that is later rejected or assessed
therefore be equivalent for the downstream process even                 differently. This can also violate process-level consistency
though their concrete representation or derivation differs.             conditions of the overall process.
   Variation becomes process-relevant when process-                        In distributed systems and external services, such trans-
relevant properties differ and that difference can influence            actional isolation is often unavailable. In those settings,
downstream processing. In software development, this may                upstream controls or, where possible, compensation mech-
occur when two runs introduce different dependencies,                   anisms such as Sagas can be used [30]. Non-compensable
change different interfaces, or produce different security              or irreversible effects may require control before execution.
findings. Work on uncertainty propagation and diverging                 Multiple Envelopes can be chained into longer processes,
agent trajectories indicates that local differences can                 provided that only a successfully checked state becomes
continue to affect subsequent processing steps [5], [7], [6].           the authoritative input to the next variation space.
   We define πi before the run so that what counts as                      The exit conditions Ci are fixed before execution and
relevant is not decided after the result is known.                      must not be modified within Bi . This prevents the variable
   We therefore answer RQ1 in terms of process effect.                  processing from adapting the criteria by which it is judged.
LLM-induced variation becomes relevant when it changes                  The Envelope thus ensures that authoritative successor
properties that matter to a subsequent decision or author-              states arise only from results accepted against the specified
itative process state. Technical, linguistic, or structural             exit conditions and, through checkpoints, remain stable
differences remain irrelevant as long as the process-relevant           for the completed transition. Robustness against other
projection treats them as equivalent.                                   admissible results of further runs requires a narrower
                                                                        variation space or, where the stakes are high, redundancy.

<!-- page 9 -->
Variation space Bi
                                                                                                              ACS hook
                                                                                                            Guardian control



                                                 Code analysis

         s−
          i                                 Implementation variants                      πi                       Gi              s+
 requirements version,                                                                                                             i
                                                                                  process-relevant            build, tests,     accepted
  repository commit,                                                                 properties             analysis, review
     quality rules                             File modifications                                                              change set


                                                 Test additions




                                                                        revision, re-check, or escalation


Figure 3. Application of the Deterministic Envelope to regulated software development. The requirements baseline, repository commit, and
quality rules define the controlled input state. Within the variation space, analysis, code generation, and modification steps may vary. Only
a validated change set whose process-relevant properties satisfy the exit conditions becomes authoritative. An ACS hook may serve as a
technical control point.



  Our answer to RQ2 is therefore not to constrain every                 reconstruct why a particular result, rather than merely an
internal step. We bound the region in which variation                   LLM response, was adopted by the process.
may occur, fix the exit checks in advance, and control
                                                                        D. Design Guidelines for Non-Deterministic Transitions
the transition into an authoritative state. We place the
boundary at the point where internal variation can acquire                The model implies that two design decisions precede
authoritative or insufficiently reversible effects on the              every run. The first is whether a software-development
downstream process.                                                    step needs non-deterministic processing at all. The second
                                                                       is how the task is posed to the coding agent so that the
C. Traceability of Authoritative States (RQ3)                          exit check Gi can decide on acceptance. The following
   Traceability of an authoritative process state does not             guidelines derive from Sections III and IV.
require identical repetition of the internal LLM execution.               G1. Use non-determinism only where it is necessary.
Instead, the information explaining which controlled input             Before a step is assigned to an LLM at runtime, it should
state produced the result, which process-relevant artifacts            be checked whether deterministic rules or code suffice, or
and external interactions were involved, which exit check              whether an LLM can be used at design time to produce a
was performed, and which authoritative successor state                 validated artifact that then runs deterministically [17]. Only
resulted must be retained. These elements are brought                  work that benefits from semantic interpretation, planning,
together in the run artifact introduced in Section III-G.              or code generation belongs in a runtime variation space.
The run artifact also records the exit conditions and task                G2. Prefer transitions whose results are easier to check
configuration under which the state became authoritative.              than to produce. An autonomous LLM-based transition is
   For software development, the relevant information                  appropriate primarily where verifying a result is substan-
includes the requirements version, repository state, task              tially cheaper than generating it, as with a code change
configuration, change set, tool interactions, and check                checked against existing acceptance and regression tests. If
results. These elements must remain linked to the accepted             checking is as hard as producing, Gi effectively reduces to
software state.                                                        human judgment, and the LLM acts as an assistant rather
   Approaches based on Execution Lineage and Determin-                 than as an autonomous process transition. Combined with
istic Replay provide technical foundations for this purpose            the reversibility of the effect, this yields the design space
[25], [26]. Execution lineage denotes the traceable associa-           shown in Table III.
tion of execution steps, intermediate artifacts, dependencies,            G3. Fix the exit criteria before execution. Acceptance
and external interactions with a concrete run. Deterministic           tests, rules, and thresholds form the exit conditions Ci .
replay denotes techniques by which such an execution can               They are fixed before the run and cannot be changed
be reconstructed or re-executed in a controlled manner on              within the variation space. If the LLM generates or changes
the basis of recorded states and events. The objective is              the criteria by which its own result is judged, the control
not to reproduce the same token sequence or the complete               boundary loses its independence. This guideline shares
execution path (trajectory), but to reconstruct the process-           APPA’s stance of treating the LLM as untrusted for control
relevant state transition and the associated acceptance                decisions [16], but transfers it from security policies on
decision.                                                              information flows to the process-level exit conditions of a
   For RQ3, we require a continuous link from the controlled           process transition. How a task must be posed so that its
input state through the relevant execution and evidence                result becomes checkable is not addressed by information-
artifacts to the exit decision and the authoritative suc-              flow control.
cessor state. This is the information an auditor needs to

<!-- page 10 -->
Table III                                        it is too fine-grained, even irrelevant differences become
Design space for LLM-based transitions by checkability and                 significant and the benefit of the variation space decreases.
                reversibility of the effect
                                                                           The software-development example considered here admits
               Easy to check                    Hard to check              a plausible projection. A general method for deriving such
                                                                           projections from requirements, however, has not yet been
Reversible     Wide Envelope with               Acceptance with sampling
               automated acceptance by          or subsequent review       provided.
               Gi                                                             The exit check also does not provide an absolute guar-
Irreversible   Narrow Envelope with a           Human approval, or no
               strict check before the effect   LLM at runtime             antee. Its validity is limited to the properties that are
                                                                           actually checked. A test suite may, for example, assess
                                                                           functional behavior without covering every security or
   G4. Make the checked properties explicit. The agent                     architectural property. A schema may validate the structure
should expose the properties captured by πi in a form that                 of an artifact without ensuring its semantic correctness.
can be checked directly. In software development, these may                The same limitation applies to existing gate, boundary, and
include test results, affected interfaces, dependency changes,             runtime-control approaches [13], [12], [14]. APPA illustrates
security findings, and modified paths. Gi should not have                  this limitation particularly clearly. Its formal guarantees
to infer these properties from an unconstrained narrative.                 concern declared information flows, registered policies,
Schema validation before execution has been shown to                       and the associated Trusted Computing Base. They do
remove remaining run-to-run variance in constrained agent                  not establish whether a content-level permissible result
workflows [13], [21].                                                      is semantically correct, and confining a child trajectory
   G5. Require independently verifiable evidence. A proposed               does not roll back external side effects that have already
change should be accompanied by evidence that can be                       occurred [16]. APPA is therefore complementary to the
generated or checked independently of the model, such as                   Deterministic Envelope. It can strongly enforce specific
build and test results, static-analysis findings, documented               security-relevant boundaries, but it does not replace the
dependency changes, and the set of affected files or paths.                process-level definition of the variation space and its exit
This separates the agent’s proposal from the evidence used                 conditions.
to justify its acceptance and reduces reliance on the model’s                 The width of an Envelope is therefore a design decision
own assessment of its output.                                              subject to risk trade-offs. Narrow boundaries limit the
   G6. Allow explicit escalation. If a requirement is am-                  reach of potential deviations but introduce more checks and
biguous, a needed permission is unavailable, or the agent                  transitions. Wide variation spaces preserve greater semantic
cannot produce sufficient evidence, it should be allowed to                freedom but require stronger assumptions and controls at
stop and request review. Forcing a result encourages the                   their boundaries. Write operations and irreversible external
agent to guess and weakens the value of the exit check.                    actions in particular limit how far an Envelope can extend
   G7. Version the task. Record the prompt, model version,                 in practice.
inference parameters, and, where applicable, tool config-                     Deterministic inference remains a complementary strat-
uration and permissions in the run artifact (6). Without                   egy. Methods such as LLM-42 and CoRun can reduce
this information, the execution conditions under which an                  technical causes of variation [2], [3]. They do not, however,
authoritative state was produced cannot be reconstructed                   eliminate variation arising from external tool results,
completely.                                                                changing information spaces, or semantically different
   These guidelines do not guarantee that an accepted                      intermediate states. The Deterministic Envelope therefore
result is correct. They move residual uncertainty to points                does not aim to eliminate variation completely, but to
where it becomes visible and can be escalated, and they                    control its effects on authoritative process states.
reduce the share of a transition that depends on non-                      F. Limitations and Validity
deterministic judgment. Their effect has not yet been
evaluated empirically.                                                        We deliberately keep the proposal conceptual, and several
                                                                           limitations follow from that choice. Most importantly, the
E. Discussion                                                              process-relevant projection πi has to be defined for the
   Our results move the determinism requirement away from                  specific process context. The model is only as good as that
complete reproducibility of model execution and toward                     projection. If it omits a property that later matters to a
control of its process effects. This gives the LLM room                    decision or authoritative state, the Envelope cannot recover
to vary where semantic flexibility is useful, but it also                  the omission. We do not yet provide a general method for
exposes the price of that freedom. We must be able to                      deriving such projections from requirements.
state which properties matter to the process and when a                       A further limitation concerns the exit check. The Deter-
state transition becomes authoritative.                                    ministic Envelope can assure only those properties that are
   The process-relevant projection πi determines which dif-                actually covered by the checks employed. An accepted
ferences are considered relevant to downstream processing.                 transition therefore does not automatically imply that
If it is too coarse, relevant differences may be hidden. If                the result is correct or risk-free in every respect. The

<!-- page 11 -->
quality of the resulting process depends substantially on For information-flow-critical tool interactions, APPA addi-
the completeness and validity of the tests, rules, policies, tionally specifies a prospective check before execution and
and, where applicable, human reviews used.                      a second check of the realized return before its admission
   External effects cannot be handled in a fully general man- to the agent context [16]. Such a hook or reference-monitor
ner either. While changes within transactional systems may check can technically implement a checkpoint or exit
be withheld or rolled back, corresponding mechanisms are control. Likewise, the temporary confinement of a sub-
not necessarily available for external services or irreversible trajectory used by APPA can technically isolate a subregion
actions. Such effects may therefore require additional of a variation space. Not every technically available control
control points before execution and may constrain the point must, however, constitute an Envelope boundary, and
permissible extent of an Envelope.                              a boundary required by the process may consist of several
   The model ensures admissibility with respect to the spec- technical controls. The choice is determined by the potential
ified exit conditions and stability of accepted states for the process effect of the variation. The Deterministic Envelope
completed transition, but not robustness across repeated describes where control is required and which process effect
runs. Another run may produce a different admissible is to be bounded. ACS, APPA, and comparable mechanisms
result whenever the exit conditions admit several different support how parts of this control can be implemented
process-relevant projections. The software development technically [14], [15], [16].
example shows that such gaps usually stem from incomplete
                                                                H. Boundary Placement in Production Agent Environments
specifications. The design guidelines in Section V-D are
derived conceptually and have not yet been evaluated               Environments for agentic software development already
empirically.                                                    implement     such boundaries, and they place them differently.
   The software-development example is a conceptual il-         The   following    comparison reflects the vendor documenta-
lustration. It does not constitute empirical validation and     tion as  of October     2026. Claude Code intercepts individual
does not yet support robust conclusions about transfer-         actions.  Permission     modes determine which classes of action
ability to other application areas or development settings.     run  without      a  prompt,    rules and lifecycle hooks refine
Measurements exist for individual constraint mechanisms         this  per   tool,    and  a  separate   sandbox limits what an
[21], but not for the placement of Envelope boundaries. It      action   can   reach    once  it runs  [31], [32]. OpenAI Codex
therefore remains open whether, and to what extent, De-         separates     the   same   two   concerns   explicitly.  A sandbox
terministic Envelopes improve the stability or traceability     mode   defines   the  technical  reach of a step, while an  approval
of authoritative process states compared with uncontrolled      policy  determines     which  actions  require  confirmation  before
LLM integration.                                                execution    [33].  Gemini   CLI   combines   approval  modes   with
   Empirical validation should therefore investigate how        an  optional     sandbox     and   makes    the  trust  status  of a
reliably process-relevant equivalence criteria can be defined,  workspace      a  precondition    for autonomous      execution.  In
how different placements of Envelope boundaries affect          an  untrusted      folder,  tool   execution   requires   individual
resulting process states, and what additional control and confirmation and project configuration is not loaded [34],
documentation overhead is introduced. The main validity [35].
risks concern the operationalization of process-relevant           OpenAPPA, by contrast, is not a coding agent of its
equivalence and the transferability of results that have so     own   but an agent-independent policy and runtime layer.
far been developed conceptually and illustrated through         It sits  between an agent and its tools and checks before
one software-development example.                               a  tool  call whether the intended information flow and
                                                                prior execution history satisfy the configured rules. Return
G. Role as a Foundation for Concrete Control Architectures data can be checked again before being admitted to
   We intentionally formulate Controlled Non-Determinism the agent context. For untrusted data, the underlying
and the Deterministic Envelope independently of a specific APPA model additionally supports confined child branches,
application context. We do not prescribe regulatory roles provided that the harness or proxy in use supplies the
or concrete software components. Instead, we use the context separation required for them [16], [28]. The control
model for the upstream design decision. We ask where boundary therefore does not reside in a single agent
probabilistic processing should be allowed to vary and implementation but at the interface between agent, tool,
where it must be rebound to a controlled process state. A and context. Such a layer complements operating-system
concrete control architecture can then realize that boundary sandboxing rather than replacing it, because trajectory
through policies, permissions, verification, approvals, or confinement does not revert external effects that have
persistence mechanisms.                                         already been committed [16].
   ACS and APPA illustrate the relationship between a              The GitHub Copilot cloud agent places an important
conceptual boundary and a technical control architecture. control boundary further downstream. It works in an
ACS provides standardized intervention points at which isolated branch with restricted network access and cannot
agent actions can be controlled by a Guardian [14], [15]. approve or merge its own pull request. Pull-request review
                                                                therefore forms an important exit check [36].

<!-- page 12 -->
Table IV                                             Before execution, the relevant properties and exit con-
   Placement of control boundaries in environments for                    ditions are defined and the task configuration is recorded.
             agentic software development
                                                                          These elements remain fixed while execution takes place
Environment     Bounding of the variation         Check performed by      within the variation space. Only a result that satisfies
                space                                                     the exit conditions may become the next authoritative
Claude Code     Interception per action, with a   Human, rule, hook, or   process state. Different runs may still produce different
[31]            sandbox as an additional layer    classifier model        admissible results. Robustness can be increased by narrow-
OpenAI          Sandbox reach, with approval      Human or policy
Codex [33]      on escalation                                             ing the variation space and moving suitable derivations
Gemini CLI      Optional sandbox, with            Human or approval       into deterministic rules. The design guidelines developed in
[34], [35]      workspace trust as a              mode
                precondition                                              this paper translate these principles into requirements for
OpenAPPA /      Reference monitor before tool     Deterministic policy,   posing LLM tasks, with a preference for transitions whose
APPA [16],      execution and context             registered authority    results are easier to check than to produce.
[28]            admission, optional trajectory    where applicable
                confinement                                                  Variation becomes relevant when it changes properties
Copilot cloud   Isolated branch with restricted   Pull-request review     that affect subsequent decisions or authoritative process
agent [36]      network access
                                                                          states. Its effects can therefore be constrained by encap-
                                                                          sulating variable processing between controlled states and
   Some of these environments additionally define classes                 checking results at appropriate boundaries. Traceability
of actions that cannot be approved automatically. Codex                   does not require complete technical reproducibility. Instead,
requires approval for tool calls marked as destructive, while             it requires a documented link between the input state,
Claude Code excludes selected critical removal operations                 relevant execution artifacts, the exit decision, and the
from automatic approval [33], [31]. This corresponds to the               authoritative successor state.
requirement in Section III-F that non-compensable effects                    Existing mechanisms such as Stochastic-Deterministic
be controlled before execution.                                           Boundaries, schema gates, ACS hooks, or transactional
   Two distinctions follow from the comparison, and Ta-                   techniques can technically realize such boundaries [12],
ble IV summarizes them. The first concerns how the                        [13], [14], [29]. The Deterministic Envelope addresses the
variation space is bounded. Interception checks individual                upstream design question of where these boundaries are
actions, whereas isolation permits a broader section of work              required within a process and how far variable processing
while constraining its technical reach. The second concerns               may extend before another control boundary is required.
how the boundary is enforced or evaluated. Static rules and                  The software-development example illustrates that the
technical isolation mechanisms can provide deterministic                  useful width of an Envelope depends on potential process
controls. Human review and model-based checks, in con-                    effect rather than on the number or position of LLM
trast, introduce an additional variable decision component.               calls. Analysis and code generation can remain inside a
                                                                          broader variation space when their effects are isolated.
          VI. Conclusion and Future Work                                  Write operations, security-relevant actions, and irreversible
   LLM-based systems introduce variation into processes                   external effects require earlier or stronger control. Boundary
that are otherwise expected to produce controlled and                     placement is therefore a process-design decision, not a
accountable state transitions. This paper has examined how                property of an individual model invocation.
such variation can be accommodated without requiring                         A broader implication is that increasing automation
every internal LLM execution to be deterministic. Our                     of implementation may shift software-engineering effort
main result is a process-oriented model that confines non-                from producing code toward specifying and verifying
deterministic processing to explicitly bounded regions and                acceptable behavior. Requirements, tests, policies, con-
controls where its results may acquire authoritative effect.              tracts, and invariants then become not only documentation
   Our central claim is that deterministic processes do not               or quality-assurance artifacts, but part of the control
require identical internal LLM executions. They require                   structure that determines which generated results may
a clear definition of which variation is permissible, where               become authoritative. This gives renewed importance to
that variation can acquire authoritative effect, and under                formal and semi-formal specification techniques, including
which conditions a result may become the next accepted                    ideas developed in early work on abstract data types,
process state.                                                            algebraic specifications, axiomatic program reasoning, and
   We capture this distinction with Controlled Non-                       precise module specifications [38], [39], [40], [41]. The
Determinism and the Deterministic Envelope. Inside a                      implementation may vary while the properties that an
controlled variation space, LLMs, tools, and deterministic                acceptable implementation must preserve are stated as
processing steps may follow different execution paths.                    precisely as required by the process. The Deterministic
Authoritativeness is established only at an explicit exit                 Envelope does not require a complete formal specification,
boundary. Process-relevant equivalence separates differ-                  but its effectiveness depends on how well the relevant
ences that matter to the process from those that are merely               properties and exit conditions capture the behavior that
linguistic, structural, or technical.                                     matters.

<!-- page 13 -->
The present paper remains conceptual. We see three                     [5] Zhao, Q., Li, D., Liu, Y., Cheng, W., Sun, Y., Oishi, M.,
priorities for empirical work. The first is to derive process-                Osaki, T., Matsuda, K., Yao, H., Zhao, C., Chen, H., Zhao,
                                                                              X. Uncertainty Propagation on LLM Agent. In: Proceedings of
relevant equivalence criteria reliably from requirements.                     the 63rd Annual Meeting of the Association for Computational
The second is to measure how different boundary place-                        Linguistics, Volume 1: Long Papers, pp. 6064–6073, 2025. doi:
ments affect the stability of authoritative states and the                    https://doi.org/10.18653/v1/2025.acl-long.302.
                                                                          [6] Xia, B., Zhu, L., Gao, E., Lu, Q., Xue, M., Sejdinovic, D. Un-
resulting control overhead. The third is to test whether                      certainty Propagation in LLM-Based Systems. arXiv:2604.23505,
the proposed design guidelines improve real software-                         2026. https://arxiv.org/abs/2604.23505.
development processes. A related question is how much                     [7] Bjarnason, B. H., Silva, A., Monperrus, M. On Randomness
                                                                              in Agentic Evals. ICLR 2026 Workshop on Agents in the Wild.
specification effort is required for different levels of control              arXiv:2602.07150, 2026. https://arxiv.org/abs/2602.07150.
and to what extent existing tests, policies, contracts,                   [8] Yagubyan, A. How Consistent Are LLM Agents? Measuring
and other development artifacts can be reused as exit                         Behavioral Reproducibility in Multi-Step Tool-Calling Pipelines.
                                                                              arXiv:2605.28840, 2026. https://arxiv.org/abs/2605.28840.
conditions.                                                               [9] Mazhar, A., Suri, H., Galhotra, S. Trace-Level Analysis of Infor-
   The environments compared in Section V-H provide a                         mation Contamination in Multi-Agent Systems. In: Proceedings
concrete starting point for such validation. Their default                    of the ACM Conference on AI and Agentic Systems (ACM
                                                                              CAIS ’26), 2026. doi: https://doi.org/10.1145/3786335.3813147.
control boundaries can be described using the model                           Preprint: arXiv:2604.27586.
developed here, making alternative placements comparable.                [10] Xie, Y., Zhu, C., Zhang, X., Zhu, T., Ye, D., Qi, M., Chen,
Existing studies of these environments have examined                          H., Zhou, W. From Spark to Fire: Modeling and Mitigat-
                                                                              ing Error Cascades in LLM-Based Multi-Agent Collaboration.
configuration artifacts and internal design decisions rather                  arXiv:2603.04474, 2026. https://arxiv.org/abs/2603.04474.
than boundary placement [37], [32]. The effects of different             [11] Singh, P., Pawar, B. The Hallucination Snowball: Modeling Error
placements on state stability and control overhead could                      Propagation as State Transitions in Multi-Agent LLM Pipelines.
                                                                              FAGEN Workshop (Failure Modes in Agentic AI), ICML 2026.
be evaluated using methods similar to those applied to                        arXiv:2608.14588, 2026. https://arxiv.org/abs/2608.14588.
individual constraint mechanisms [21].                                   [12] Srinivasan, V. A Methodology for Selecting and Composing
   One property of these environments also points beyond                      Runtime Architecture Patterns for Production LLM Agents.
                                                                              arXiv:2605.20173, 2026. https://arxiv.org/abs/2605.20173.
the current model. Where an approval decision is delegated               [13] Strickland, J., Vijeta, A., Moores, C., Bodek, O., Nenchev,
to a second model rather than to a rule or a human                            B., Whitehead, T., Phillips, C., Tassenberg, K., Conduit, G.,
reviewer [31], the exit check itself becomes probabilistic.                   Pellegrini, B. Talk Freely, Execute Strictly: Schema-Gated
                                                                              Agentic AI for Flexible and Reproducible Scientific Workflows.
Under which conditions such a probabilistic check can still                   arXiv:2603.06394, 2026. https://arxiv.org/abs/2603.06394.
reliably bound the propagation of variation remains an                   [14] OWASP GenAI Security Project. Agent Control Standard (ACS).
open question.                                                                OWASP Resource, September 1, 2026. https://genai.owasp.
                                                                              org/resource/agent-control-standard-acs/. Accessed: October 3,
                      Acknowledgment                                          2026.
                                                                         [15] OWASP GenAI Security Project. Agent Control Standard: The
   Large language models were used during the preparation                     Open Standard for Runtime Agent Control. Version 0.1 (Public
of this manuscript for language editing, consistency checks,                  Preview), GitHub repository and specification, 2026. https://
                                                                              github.com/GenAI- Security- Project/agent- control- standard.
and suggestions concerning wording and structure. The                         Accessed: October 3, 2026.
research questions and the conceptual framework were                     [16] Kravchenko, A., Liventsev, V., Konstantinov, I., Iskhakov, I.,
developed by the authors, who take full responsibility for                    Kukuy, M. APPA: Recoverable Information-Flow Control for
                                                                              Real-World LLM Agents. arXiv:2607.24625v2, 2026. doi: https:
the scientific content.                                                       //doi.org/10.48550/arXiv.2607.24625.
                                                                         [17] Trooskens, G., Karlsberg, A., Sharma, A., De Brouwer, L., Van
                          References                                          Puyvelde, M., Young, M., Thickstun, J., Alterovitz, G., De
 [1] Yuan, J., Li, H., Ding, X., Xie, W., Li, Y.-J., Zhao, W.,                Brouwer, W. A. Compiled AI: Deterministic Code Generation
     Wan, K., Shi, J., Hu, X., Liu, Z. Understanding and Mitigat-             for LLM-Based Workflow Automation. arXiv:2604.05150, 2026.
     ing Numerical Sources of Nondeterminism in LLM Inference.                https://arxiv.org/abs/2604.05150.
     In: Advances in Neural Information Processing Systems 38            [18] Qiu, L., Ye, Y., Gao, Z., Zou, X., Chen, J., Gui, Z., Huang, W.,
     (NeurIPS 2025), 2025. https://proceedings.neurips.cc/paper_              Xue, X., Qiu, W., Zhao, K. Blueprint First, Model Second: A
     files/paper/2025/hash/f80094a824ba5912d4a2de169c404a40-                  Framework for Deterministic LLM Workflow. arXiv:2508.02721,
     Abstract-Conference.html.                                                2025. doi: https://doi.org/10.48550/arXiv.2508.02721.
 [2] Gond, R., Kamath, A. K., Ramjee, R., Panwar, A. LLM-                [19] Kim, K., Ailamaki, A. Confining Nondeterminism: AI-Driven
     42: Enabling Determinism in LLM Inference with Verified                  Research Systems as DBMSs for Reliable, Non-Wasteful, Trans-
     Speculation. arXiv:2601.17768, 2026. doi: https://doi.org/10.            parent, and Collaborative Research [Vision]. arXiv:2607.10508,
     48550/arXiv.2601.17768.                                                  2026. https://arxiv.org/abs/2607.10508.
 [3] Zhao, S., Yang, J., Chen, Q., Hu, J., Zheng, J., Chen, G., Chen,    [20] Sureshkumar,      S.   R-LAM:       Reproducibility-Constrained
     X. CoRun: Padding is Simple and Efficient for Deterministic              Large Action Models for Scientific Workflow Automation.
     LLM Inference. arXiv:2608.14376, 2026. https://arxiv.org/abs/            arXiv:2601.09749, 2026. https://arxiv.org/abs/2601.09749.
     2608.14376.                                                         [21] Dhage, S. Harness Engineering for Predictable Agentic Systems:
 [4] Atıl, B., Aykent, S., Chittams, A., Fu, L., Passonneau, R. J.,           An Empirical Study of Deterministic Execution Constraints.
     Radcliffe, E., Rajagopal, G. R., Sloan, A., Tudrej, T., Ture, F.,        arXiv:2608.26197, 2026. https://arxiv.org/abs/2608.26197.
     Wu, Z., Xu, L., Baldwin, B. Non-Determinism of “Deterministic”      [22] Wang, X., Wei, J., Schuurmans, D., Le, Q. V., Chi, E. H., Narang,
     LLM System Settings in Hosted Environments. In: Proceedings              S., Chowdhery, A., Zhou, D. Self-Consistency Improves Chain
     of the 5th Workshop on Evaluation and Comparison of NLP                  of Thought Reasoning in Language Models. In: International
     Systems, pp. 135–148, Association for Computational Linguistics,         Conference on Learning Representations (ICLR), 2023. doi: https:
     2025. doi: https://doi.org/10.18653/v1/2025.eval4nlp-1.12.               //doi.org/10.48550/arXiv.2203.11171.

<!-- page 14 -->
[23] Pattnayak, P., Bhatia, A. ReproEvalCard: A Reporting Standard
     for Reproducible Evaluation of LLM Pipelines. In: Proceedings of
     the 64th Annual Meeting of the Association for Computational
     Linguistics, Volume 2: Short Papers, pp. 238–249, 2026. doi:
     https://doi.org/10.18653/v1/2026.acl-short.22.
[24] Gu, Y., Tafjord, O., Kuehl, B., Haddad, D., Dodge, J., Hajishirzi,
     H. OLMES: A Standard for Language Model Evaluations. In:
     Findings of the Association for Computational Linguistics:
     NAACL 2025, pp. 5020–5048, 2025. doi: https://doi.org/10.
     18653/v1/2025.findings-naacl.282.
[25] Rosen, J., Rosen, S. From Agent Loops to Deterministic
     Graphs: Execution Lineage for Reproducible AI-Native Work.
     arXiv:2605.06365, 2026. https://arxiv.org/abs/2605.06365.
[26] Mudasiru, R. Deterministic Replay for AI Agent Systems.
     arXiv:2607.16200, 2026. https://arxiv.org/abs/2607.16200.
[27] Khatchadourian, R. Replayable Financial Agents: A
     Determinism-Faithfulness Assurance Harness for Tool-Using
     LLM Agents. ICLR 2026 Workshop on Advances in Financial
     AI. arXiv:2601.15322, 2026. https://arxiv.org/abs/2601.15322.
[28] Archestra AI. OpenAPPA: Deterministic Guardrails That Don’t
     Break Agents. Open-source implementation (preview/RFC),
     GitHub repository, 2026. https://github.com/archestra- ai/
     OpenAPPA. Accessed: October 3, 2026.
[29] Gray, J. The Transaction Concept. Virtues and Limitations. In:
     Proceedings of the 7th International Conference on Very Large
     Data Bases, pp. 144–154, 1981.
[30] Garcia-Molina, H., Salem, K. Sagas. In: Proceedings of the 1987
     ACM SIGMOD International Conference on Management of
     Data, pp. 249–259, 1987. doi: https://doi.org/10.1145/38713.
     38742.
[31] Anthropic. Claude Code Documentation. Choose a Permission
     Mode. https://code.claude.com/docs/en/permission- modes.
     Accessed: October 3, 2026.
[32] Liu, J., Zhao, X., Shang, X., Shen, Z. Dive into Claude Code:
     The Design Space of Today’s and Future AI Agent Systems.
     arXiv:2604.14228, 2026. https://arxiv.org/abs/2604.14228.
[33] OpenAI. Codex Documentation. Agent Approvals and Secu-
     rity. https://developers.openai.com/codex/agent- approvals-
     security. Accessed: October 3, 2026.
[34] Google. Gemini CLI Documentation. Configuration Reference.
     GitHub repository, 2026. https://github.com/google-gemini/
     gemini- cli/blob/main/docs/reference/configuration.md. Ac-
     cessed: October 3, 2026.
[35] Google. Gemini CLI Documentation. Trusted Folders. GitHub
     repository, 2026. https://github.com/google-gemini/gemini-cli/
     blob/main/docs/cli/trusted-folders.md. Accessed: October 3,
     2026.
[36] GitHub. Risks and Mitigations for GitHub Copilot Cloud Agent.
     GitHub Docs, 2026. https : / / docs . github . com / en / copilot /
     concepts/agents/cloud-agent/risks-and-mitigations. Accessed:
     October 3, 2026.
[37] Galster, M., Mohsenimofidi, S., Lulla, J. L., Abubakar, M. A.,
     Treude, C., Baltes, S. Harness Engineering for Agentic AI Coding
     Tools: An Exploratory Study. arXiv:2602.14690, 2026. https://
     arxiv.org/abs/2602.14690.
[38] B. H. Liskov and S. N. Zilles, “Programming with Abstract
     Data Types,” in Proceedings of the ACM SIGPLAN Symposium
     on Very High Level Languages, Santa Monica, CA, USA, 1974,
     pp. 50–59. doi: https://doi.org/10.1145/800233.807045.
[39] J. V. Guttag and J. J. Horning, “The Algebraic Specification of
     Abstract Data Types,” Acta Informatica, vol. 10, no. 1, pp. 27–52,
     1978. doi: https://doi.org/10.1007/BF00260922.
[40] C. A. R. Hoare, “An Axiomatic Basis for Computer Program-
     ming,” Communications of the ACM, vol. 12, no. 10, pp. 576–580,
     Oct. 1969. doi: https://doi.org/10.1145/363235.363259.
[41] D. L. Parnas, “A Technique for Software Module Specification
     with Examples,” Communications of the ACM, vol. 15, no. 5,
     pp. 330–336, May 1972. doi: https://doi.org/10.1145/355602.
     361309.