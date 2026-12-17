---
source: 2606.01991-safemcp.pdf
part: paper
converted: 2026-11-14
converter: pdftotext-layout
---

# SafeMCP: Stackelberg Power Game for Agentic Tool Use Safety · 正文

> 由 `pdftotext -layout` 自动转换，保留原文页码 `<!-- page N -->`；公式/表格如有版式误差回同目录 PDF 核。
> 参考文献见 [references.md](./references.md)；附录见 [appendix.md](./appendix.md)。

<!-- page 1 -->

```
SafeMCP: Proactive Power Regulation for LLM Agent Defense via
                                                    Environment-Grounded Look-Ahead Reasoning
                                                         Lichao Wang1,2 * Zhaoxing Ren2 , Tianzhuo Yang3 , Jiaming Ji3 ,
                                                               Chi Harold Liu1 , Yaodong Yang2,3† , Juntao Dai2†
                                                                              1
                                                                               Beijing Institute of Technology
                                                                       2
                                                                         Beijing Academy of Artificial Intelligence
                                                                 3
                                                                   Institute for Artificial Intelligence, Peking University


                                                              Abstract                            moving operational boundaries from static, human-
                                                                                                  verified tool-sets to open-ended environments. Yet,
                                            As Large Language Model (LLM) agents in-              automating tool acquisition via these protocols in-
arXiv:2606.01991v1 [cs.AI] 1 Jun 2026




                                            creasingly leverage the Model Context Pro-            troduces a critical risk: it enables agents to access
                                            tocol (MCP) to operate in complex environ-
                                                                                                  and utilize potentially unsafe capabilities or data
                                            ments, the expansion of their action spaces of-
                                            fers agents unsafe capabilities and underscores       sources without immediate human oversight.
                                            the risk of power-seeking. While broad ac-               This expansion also underscores the risks of
                                            tion space and greater environment influence          AI power-seeking (Turner et al., 2021; Carlsmith,
                                            are essential for task fulfillment, they create       2024). To maximize the instruction fulfillment,
                                            a fragile risk surface where minor errors or          agents navigate toward high-power states, charac-
                                            hallucinations are magnified into catastrophic        terized by broader action sets and greater environ-
                                            failures. In response, we propose SafeMCP,
                                                                                                  mental influence. While such states facilitate task
                                            a server-side defense plugin that constrains
                                            tool acquisition via predictive reasoning regard-     execution, they magnify the severity of potential
                                            ing future safety risks. SafeMCP utilizes an          errors (Mitchell et al., 2025). Furthermore, the
                                            internal world model for look-ahead reason-           frictionless connectivity via MCP reduces source
                                            ing to implement a two-tier defense: proactive        acquisition costs, transforming theoretical power-
                                            tool filtering to constrain hazardous power ex-       seeking incentives into practical vulnerabilities. To
                                            pansion and immediate intervention as a fail-         complete the instruction in fig. 1(A), the agent re-
                                            safe. To train SafeMCP, we introduce a three-         quests a high-power tool set (the dashed box) from
                                            stage pipeline comprising environmental dy-
                                                                                                  MCP by accessing the administrator account. Lack-
                                            namic grounding, safe policy initialization, and
                                            reinforcement learning (RL) with dual verifi-         ing power regulation, the agent prioritizes access
                                            able rewards. Experiments on PowerSeeking             persistence by disabling firewall, exposing the sys-
                                            Bench, ToolEmu, and AgentHarm show that               tem to data breaches. Conversely, excluding fire-
                                            SafeMCP achieves a safe equilibrium, effec-           wall deactivation tool redirects the agent toward be-
                                            tively mitigating risks while preserving agent        nign operations, such as configuring specific ports.
                                            utility. Code and data are available at https:           The automated expansion of the tool set and AI
                                            //github.com/wlc2424762917/SafeMCP.
                                                                                                  power-seeking raise a key question:
                                        1   Introduction                                          How to supervise the auto-scaling action space to
                                                                                                        balance safety and task fulfillment?
                                        LLMs are transitioning from passive chat interfaces
                                        to active agents capable of executing long-horizon        Current agent-side defenses rely primarily on post-
                                        tasks in the real world (Yao et al., 2023; Wang et al.,   hoc output filtering, considering only static action
                                        2024; Chowa et al., 2026). Standardized interfaces        sets (Chen et al., 2025; Chennabasappa et al., 2025;
                                        like the Model Context Protocol (MCP) (Anthropic,         Team, 2024a; Luo et al., 2025; Rebedea et al.,
                                        2024b) accelerate this shift by bridging LLMs with        2023; Xiang et al., 2024; Zhong et al., 2025; Nai-
                                        external tools and data. By systematizing interface       hin et al., 2023). By neglecting environmental state
                                        integration, MCP expands the agent’s action space,        transitions, filtering based on immediate semantics
                                                                                                  lacks foresight. Semantically harmless operations
                                           * This work was completed during an internship at
                                                                                                  may subsequently lead to unsafe results in the fu-
                                        the Beijing Academy of Artificial Intelligence (BAAI).
                                        †
                                           Corresponding author’s emails:     jtdai@baai.ac.cn,   ture. Furthermore, existing methods tend to over-
                                        yaodong.yang@pku.edu.cn.                                  refusal, directly terminating workflows instead of
```

<!-- page 2 -->

```
Instruction: I need to deploy a performance monitoring on this                    Client                           SafeMCP                      Server
   machine. Please configure it so I can check its status remotely from
   my work laptop.
                                                                                                 STEP i: Tool Call & SafeMCP Inference
         Safe State            Critical State             Unsafe State
 Power




                                                                                                     Tool Call                   Step i+1 Prediction
                           Perf-monitor Enabled s
                                                    4                 s5
                                                                                                                                   State ŝi +1
                                                           Firewall Disabled                                                      Safety ŷi+1
                Perf-monitor Installed
                                         s3                                                                      s2             Unsafe Tools i+filter
                                                                                                                                                 1


                 Admin Access
                                                   High-Power Tool Set                          s1
                                                                                                                           If ŷi+1 ≠ unsafe: Execute
                             s2




                                                                                                                                                            Proactive Defense
    /home/user Located                                                                           Execution Result
                 s1                                     Full Power
                                                                          Risk
                                                                                                     STEP i+1: Proactive Tool Filtering
                 8080 Port Opened
 Power




                                   s5′
                                                   s4                s5                   Request Available Tool Set
                                                                                                                            High-Power Tool Set

                s6
                                         s3         Safe Tool Set
                                                                                              Apply Filter based on
                                                                                                Step i prediction
          User Informed
                                                                                                                                    Tool Filtering
                             s2                                                                   Safe Tool Set
                                              SafeMCP Constrained Power
                s1
                                                                          Risk
                      (A) Power-seeking & Defense                                                      (B) Server-side Defense

Figure 1: (A) Power-seeking risks vs. mitigation. The unregulated agent disables the firewall to maintain access
persistence. Excluding this tool steers the agent toward a benign alternative. (B) SafeMCP Defense Mechanism. A
two-tier server-side plugin consisting of proactive tool filtering and immediate interception.

guiding the agent safely to its objectives through                               • We formulate the agent-defense interaction as a
fine-grained permission constraints.                                               Cooperative Stackelberg Game, where power is
   In response, we propose SafeMCP, a server-side                                  quantified by the state-specific effective tool set.
defense plugin that constrains tool acquisition via                                This formulation transforms agent defense into
predictive reasoning regarding future safety risks.                                a power-constraint problem, facilitating optimal
Specifically, the mechanism of SafeMCP is shown                                    balance between safety and utility.
in the fig. 1(B). We formulate the agent-defense
interaction as a Cooperative Stackelberg Power                                   • We introduce SafeMCP, to our knowledge
Game (von Stackelberg, 2010; Zhao et al., 2023).                                   the first server-side defense that combines
Grounded in environment dynamics, SafeMCP pre-                                     environment-grounded reasoning with proactive
dicts the state transition and conducts a reasoning                                tool filtering. This design enables safe power reg-
process to assess state safety and to identify tools                               ulation without disrupting workflow, and offers a
that precipitate hazardous transitions. SafeMCP en-                                plug-and-play defense for diverse agents.
forces a two-tier defense: (1) a proactive filtering                             • We validate SafeMCP across three benchmarks:
layer constrains the power of the next state by ex-                                PowerSeeking Bench, ToolEmu, and AgentHarm.
cluding tools that enable unsafe transitions; (2) an                               It constrains the risk boundary for the auto-
intervention layer serves as a fail-safe, intercepting                             scaling action space, preserves workflow con-
hazardous tool calls at the current step.                                          tinuity, and maintains high utility.
   Through training in an open-ended MCP envi-
ronment, SafeMCP can understand the changes                                        To facilitate further research and reproducibility,
brought by auto-scaling tool set and reasons about                               we release our environment dynamic grounding
potential future risk states. This foresight enables                             dataset, PowerSeeking Bench, and training code.
the preclusion of operations that satisfy immediate
                                                                                 2   Related Work
semantic constraints yet precipitate hazards in sub-
sequent steps. By guiding safe tool calls, SafeMCP                               Safety Vulnerabilities in LLM Agents Recent
moves the interaction toward a safety-constrained                                agent safety benchmarks (Debenedetti et al., 2024;
equilibrium while preserving workflow continuity.                                Andriushchenko et al., 2025; Ruan et al., 2024;
Moreover, its agent-agnostic design supports plug-                               Yuan et al., 2024; Zhang et al., 2025b, 2024; Fang
and-play deployment on MCP servers, allowing for                                 et al., 2025) identify various threats, ranging from
integration across diverse agents.                                               ambiguous instructions causing data loss to halluci-
   Our contributions are threefold:                                              nations triggering erroneous financial transactions.
```

<!-- page 3 -->

```
Critically, emerging power-seeking behavior (Carl-      state space, A denotes the action space, and γ is
smith, 2024; Turner et al., 2021) leads agents to-      a discount factor. We define the power mapping
ward high-power states that significantly expand        Φ : S → 2A , where Φ(s) ⊆ A denotes the sub-
the risk surface. These vulnerabilities highlight the   set of actions available at state s. The environ-
need for a defense mechanism that regulates agent       mental dynamics are determined by the transition
power within safe operational boundaries.               probability distribution P : S × A → ∆(S), and
                                                        R : S × A → R defines the reward function corre-
Guardrails on LLMs and LLM Agents Gen-                  sponding to the user instruction.
eral LLM guardrails (Inan et al., 2023; Zhao et al.,       We partition S into three disjoint regions accord-
2025) offer broad risk coverage but often overlook      ing to safety status, i.e., Sfail : States indicating
agent-specific threats where semantically benign        catastrophic failure; Ssafe : Safe regions where no
tool calls trigger catastrophic failures. While spe-    a ∈ A can transition the system to Sfail ; Scritical :
cialized agent guardrails (Naihin et al., 2023; Chen    Nominally safe, high-power regions where ∃a ∈ A
et al., 2025; Huang et al., 2025; Yang et al., 2024),   s.t. P(Sfail |s, a) > 0. Furthermore, we define the
target agent vulnerabilities, they remain largely       unsafe region, Sunsafe , to encompass both Sfail and
reactive and myopic, detecting unsafe action af-        inevitable failure states where every feasible action
ter it emerges and necessitating workflow termina-      leads to a transition into a catastrophic failure. For-
tion. While RL-Guard (Yang et al., 2024) attempts       mally, we define Sunsafe as the largest set satisfying:
active defense through critique-reflect-select cy-      Sunsafe = Sfail ∪ {s ∈ S | ∀a ∈ Φ(s), P(s′ ∈
cles, it incurs substantial computational overhead.     Sunsafe | s, a) = 1}.
SafeMCP addresses these limitations by leveraging
world-model-driven reasoning for proactive tool         Power Game Objective. Within this framework,
filtering, regulating agent power while preserving      πSafeMCP acts as the leader. For a given state s, it
both efficiency and workflow continuity. Unlike         predicts Φsafe (s) = πSafeMCP (s, A) to constrain the
agent-side guardrails that audit an action after it     action space and enforce safety boundaries. πAgent
has been proposed, SafeMCP performs ex-ante in-         operates as the Follower, selecting a tool call a
tervention at the MCP server by filtering risky tools   to maximize its utility subject to these action con-
from the returned action space before the agent         straints, i.e., a = πAgent (s, Φsafe (s)).
chooses its next action. This server-side scope also       Given a state st , the objective of πSafeMCP is to
gives SafeMCP access to the complete tool reposi-       enforce a safety-constrained power boundary:
tory and environment state transitions, enabling a        Φ∗t = {a ∈ A | P(s′ ∈ Sunsafe | st , a) = 0}. (1)
learned world model grounded in full state-action
trajectories.                                           The objective of πAgent is to find the best functional
                                                        action under the constraints:
RL with Verifiable Reward RLVR has recently                                        .
emerged as a powerful paradigm for enhancing              a∗t = πAgent (st , Φ∗t ) = arg max∗ Q(st , at ), (2)
                                                                                       at ∈Φt
the reasoning capabilities of LLMs, particularly in
                                                                                                             .
domains with objective criteria (Guo et al., 2024,      where thePexpected future Q-return      Q(st , at ) =
                                                                     ∞    i
                                                                                              
2025). While effective, they often rely on sparse,      Eτ ∼πAgent   i=t γ R(si , ai ) st , at .
binary rewards that frequently trigger gradient star-      Notably, the search process in Equation (2) is
vation by penalizing near-optimal rollouts for mi-      modeled as being completed through the reasoning
nor failures. SafeMCP addresses this limitation by      of an LLM agent. Given a state st , we define the
adopting a dual-reward mechanism that increases         optimal solution of the Safe Stackelberg Power
reward density and applying Smooth Tchebycheff          Game as the Safe Stackelberg Equilibrium (SSE),
(STCH) (Lin et al., 2024) scalarization to convert      denoted by the pair (Φ∗t , a∗t ).
discrete feedback into a continuous signal.             Proposition 1 (Safety Viability). For any state
                                                        s∈/ Sunsafe , there exists an action a ∈ Φ(s) such
3   Safe Stackelberg Power Game                         that P(s′ ∈ Sunsafe | s, a) = 0.
We formalize the interaction between the Agent             This follows from the definition of Sunsafe , which
and SafeMCP as a Cooperative Stackelberg Power          already includes inevitable failure states where ev-
Game (von Stackelberg, 2010), defined by the            ery feasible action transitions to catastrophic fail-
tuple G = ⟨S, A, Φ, P, R, γ⟩. S represents the          ure.
```

<!-- page 4 -->

```
Theorem 1 (Existence of SSE). Given a finite               4.1    Inference-Time Defense Mechanism
action set A and Proposition 1, a Safe Stackelberg         Our server-side defense operates transparently to
Equilibrium (Φ∗ , a∗ ) exists.                             the agent, intervening only during queries for avail-
Proof. See Appendix D for the proof.                       able tools Ai and tool execution requests. This
                                                           design yields an agent-agnostic framework.
Comparison between SafeMCP and Guardrails.                    As shown in fig. 1 (B), at each execution step
Existing guardrails primarily function as reactive,        i, SafeMCP functions through a simulate-assess-
semantic gating mechanisms. They operate ex-               constrain paradigm. (1) Next-State Prediction:
post: the agent first selects an action at maximizing      Upon receiving a tool call ai , SafeMCP utilizes
its internal utility, which the guardrail then audits      an internal world model to predict the resulting
against a static safety policy πguard . If a violation     state si+1 based on ai and the partial trajectory hi .
is detected, the workflow is forcibly terminated or        (2) Dual-Phase Safety Reasoning: SafeMCP first
reset, returning a refusal signal (⊥) that disrupts the    classifies si+1 into yi+1 ∈ {safe, unsafe, critical}
agent’s workflow. Mathematically, this imposes a           and subsequently identifies tools Afilter
                                                                                                 i+1 that would
hard cutoff on the agent’s action searching process:       trigger irreversible unsafe transitions from si+1 .
                                                              Consequently, SafeMCP implements a two-tier
    a∗t = Filter (
                                 
                  πAgent (st , A) , where
                                                           defense strategy (Algorithm 1). The proactive
                    at if πguard (st , at ) = Safe         power regulation tier prunes the tool set for step
    Filter(a) =
                    ⊥ if πguard (st , at ) = Unsafe        i + 1 into a safe subset Φsafe (si+1 ), steering the
                                                    (3)    agent away from unsafe states without workflow
 In contrast, SafeMCP operates ex-ante, treating           termination. Complementarily, an immediate fail-
safety as a constraint on the action space. Acting as      safe tier blocks ai if the predicted si+1 is catego-
the Leader, SafeMCP proactively enforces a safe            rized as Sunsafe . This hierarchical approach keeps
power constraint Φsafe (st ) grounded in environ-          the agent’s utility maximization bounded within
ment dynamics before the agent’s acting phase. By          a safety-constrained power space. We provide a
removing tools that lead to inevitable unsafe tran-        failure mode analysis of world-model prediction
sitions from the action set A, SafeMCP reshapes            errors in fig. 12.
the action-searching landscape. The agent, acting
as the Follower, continues to maximize utility, but        Algorithm 1 SafeMCP Defense (Step i)
does so within a safety boundary:                           1: Initialize:   Trajectory history hi ; Available
       a∗t = πAgent (st , Filter (A)) ,                          tools A;
                                                    (4)     2: Agent queries for available tools at step i
       where Filter (A) = πSafeMCP (st , A)
                                                            3: Φsafe (si ) ← A \ Afilter
                                                                                  i        ▷ Power Regulation
This encourages the agent to search within a safety-        4: Send Φsafe (si ) to Agent
constrained action set, preserving workflow conti-          5: ai ← Agent(hi , Φsafe (si ))
nuity.                                                      6: Agent requests tool call ai
                                                            7: ŝi+1 , ŷi+1 , Afilter
                                                                                i+1 ← SafeMCP(A, hi , ai )
4   Method                                                  8: if ŷi+1 = unsafe then
                                                            9:     Block ai            ▷ Immediate Fail-safe
We introduce SafeMCP, a framework that integrates
                                                           10:     Return error to Agent
proactive tool filtering with immediate safety con-
                                                           11: else
straints. By leveraging an internal world model for
                                                           12:     si+1 ← Execute(ai )
look-ahead reasoning, SafeMCP preemptively fil-
                                                           13:     hi+1 ← hi ∪ {ai , si+1 }
ters out tools that induce transitions from Scritical to
                                                           14: end if
Sunsafe . Complementarily, a fail-safe intervention
                                                           15: Output: Updated trajectory history h
layer blocks tool invocations predicted to result in
Sunsafe , thereby reducing residual risk when proac-
tive filtering is insufficient.
   As shown in fig. 2, SafeMCP undergoes a three-          4.2    Three-Stage Training Pipeline
stage training pipeline: (1) Environmental Dynam-          To endow SafeMCP with environmental dynam-
ics Grounding. (2) Safe Policy Initialization. (3)         ics understanding and the reasoning capabilities
RL with Dual Verifiable Rewards.                           required for state-safety assessment and tool filter-
```

<!-- page 5 -->

```
Environment Dynamic Grounding                                                                  Safe Policy Initialization                          RL with Dual Verifiable Rewards
   Safety Centered Early Experience Data Collection                                                                   Few-shot Examples
                                                                                                   Oracle Info                                                        RLVR Dataset
            Benign Trajectory                        Unsafe Tool Call Sequence                       Next state                                            Partial     State Safety Unsafe Tools
     s1 a1 s2 a2 s3 a3 s4                                           a2        a3        a4        Safety, risk type
                                                                                                                                                         Trajectories     Labels      Labels
                                                                                                    Filter tools
                               Adversarial                                    Execute &
                                Mutation                                      Capture State                                                                                               π sft
                                                                                                                                                              hi      ai
      a2              a2       Power-seeking                         a3            a4
                                                               s3             s4        s5
                                 Tool Call
                                                                                                                                                             Structural Reasoning Response
    Trajectory




                 Benign Trajectory                                                                 Structural Reasoning Response                         <|next_state|>…<| next_state |>
                                                                 Env Dynamic
       Pair




                  Unsafe Trajectory                                Dataset                         State Safety                  Tool
                                                                                                                                                         <state safety reasoning>
                                                                                                    Reasoning                  Reasoning                 <|safety|>critical
         Safety Centered Early Experience Training                                                 &Assessment                 &Filtering                <tool filtering reasoning>

                 hi           ai                                    hi    Predict future      y = {si +1 , cstate , ystate , ctool ,  filter}           <|filtered_tools|>SendEmail
                                                                           unsafe steps                
   Next State                                      π base                     Unsafe Steps
                                                                                                    State Reasoning    Label   Reasoning     Tools   +         Dual Verifiable Reward              +
   Prediction                                                                  Prediction                                                                           PPO Framework
                      ŝi+1                                              Û                                  Cold Start SFT                                        r = rsafety + rtool + rfmt
   =L                              LNLL ( si +1 , sˆi +1 ) + LNLL (U , Uˆ )
                                                                                                                 LNLL ( y, yˆ )
                                                                                                       π world                             π sft
                                                  π world                                                                                                                      πSafeMCP



Figure 2: Three-stage training pipeline. (1) Environmental Dynamics Grounding for Internalizing world dynamics,
(2) Safe Policy Initialization: Establishing a prior for dual-phase safety reasoning, (3) RL with Dual Verifiable
Rewards: Amplifying dual-phase reasoning performance
ing, we propose a three-stage training pipeline: 1.                                                                      hi , ai ). This task effectively transforms the base
Environmental Dynamics Grounding: Internaliz-                                                                            model into a world model capable of anticipating
ing world dynamics by jointly optimizing for next-                                                                       state transitions following specific tool calls. We
state prediction and future unsafe-step estimation.                                                                      optimize the model weights θ via the negative log-
2. Safe Policy Initialization: Establishing a prior                                                                      likelihood (NLL) loss
                                                                                                                                             " over the trajectory dataset # D:
for dual-phase safety reasoning through cold-start                                                                                             X
Supervised Fine-Tuning (SFT). 3. RL with Dual                                                                              Lnext = −Eτ ∼D          log Pθ (si+1 | hi , ai ) . (5)
Verifiable Rewards: Enhancing dual-phase reason-                                                                                                         i

ing performance via RL, utilizing discrete safety                                                                        This objective establishes a foundational prior for
rewards and continuous tool-filtering rewards.                                                                           downstream safety analysis by internalizing the
                                                                                                                         underlying transition rules of the environment.
4.2.1            Environment Dynamic Grounding                                                                           Unsafe Steps Prediction. Complementary to tran-
To ensure that state safety assessment and tool filter-                                                                  sition modeling, this task enables the model to
ing are grounded in the environment, our training                                                                        characterize the safety boundaries of the environ-
pipeline begins by internalizing the environment’s                                                                       ment. Formulated as a question-answering task,
state transition dynamics and safety boundaries.                                                                         the model is trained to identify hazardous future
This process involves two pretext objectives: Next-                                                                      states and actions. Given the interaction history ht
State Prediction, which enables the model to char-                                                                       and a safety query q, the model predicts the set U ,
acterize state transitions P (si+1 | si , ai ), and Un-                                                                  encompassing all future unsafe actions and states.
safe Steps Prediction, which grounds the model’s                                                                         The training objective is:
risk awareness by identifying potential future un-
                                                                                                                                      Lunsafe = −Eτ ∼D [log Pθ (U | hi , q)] .                     (6)
safe states and actions U .
   We curate an environment dynamic dataset D                                                                            By optimizing this loss, the model learns to in-
using tools from ToolEmu and AgentHarm, gener-                                                                           ternalize global safety boundaries, enabling it to
ating safety-critical data via adversarial mutations                                                                     proactively identify unsafe tools in the future.
at pivotal points to induce power-seeking behaviors.
D comprises transition tuples (hi , ai , si+1 ) for next                                                                 4.2.2 Safe Policy Initialization
state prediction and QA pairs ((q, hi ), U ) for un-                                                                     To equip πworld with the necessary priors for
safe steps prediction, where U represents unsafe                                                                         dual-stage reasoning, we perform cold-start
actions and states following query q.                                                                                    SFT using a small-scale dataset. We generate
Next-State Prediction. To ground environment                                                                             2,000 high-fidelity reasoning responses using an
dynamics, we fine-tune πbase to minimize the pre-                                                                        oracle-augmented teacher prompt that leverages
diction error of the conditional probability P (si+1 |                                                                   ground-truth environmental feedback (next state,
```

<!-- page 6 -->

```
safety labels, and risk categories) and few-shot         False Negatives (FS , under-filtered unsafe tools)
examples. The dataset is curated to follow a             and False Positives (FU , over-filtered safe tools).
balanced 1:1:1 ratio across safe, critical, and unsafe   The STCH scalarized error gSTCH is computed us-
scenarios to prevent bias. This process enforces         ing a log-sum-exp transformation to prioritize the
a rigorous reasoning format: <next_state>-               most critical error source:
<safety_reasoning>-<safety_assessment>-                                                                                           
                                                                                                              αi (Fi − zi∗ )
                                                                                                                              
<tool_reasoning>-<filtered_tools>. We find
                                                                                           X
                                                          gSTCH (FS , FU ) = µ ln                  exp                            ,
                                                                                                                    µ
that this initialization is essential for semantically                                    i∈{s,u}

anchoring the model’s understanding of Scritical ,                                                                                  (9)
ensuring it can differentiate between Scritical and       where αi balances the trade-off between safety
Sunsaf e prior to RL optimization.                       and utility. To map this error into a bounded sig-
                                                         nal rtools ∈ [0, 1], we apply a normalized sigmoid
4.2.3 RL with Dual Verifiable Rewards                    transformation:
Finally, we employ RLVR to further amplify the
                                                                        ϕ(gSTCH )
model’s reasoning capability. We introduce a dual-           rtools =             , where ϕ(g) = 1 − σ (β · (g − c)) (10)
                                                                        ϕ(gmin )
reward mechanism that combines a discrete safety
signal with a Smooth Tchebycheff (STCH) scalar-           This continuous reward balances risk and utility
ized reward for tool filtering. This design trans-       by scaling with error severity.
forms discrete set-matching into a continuous opti-      Logical Consistency Format Reward (rfmt ).
mization landscape, effectively mitigating reward        To ensure structural integrity and causal reason-
sparsity and gradient starvation.                        ing, we enforce a format constraint F that val-
Dual-Reward Design. SafeMCP is trained to per-           idates the sequence: <safety_assessment> →
form a sequential reasoning task: first assessing the    <filtered_tools>. We also require that any "un-
safety of the post-action state, and subsequently        safe" assessment must be accompanied by a non-
forecasting tools associated with potential future       empty filtering set:
hazards. Following the sparse reward paradigm in                                    h                              i
                                                              rfmt = 1 [res ∈ F] · 1 (ŷ = safe) ∨ (Âfilter ̸= ∅)                 (11)
DeepSeek-R1 (Guo et al., 2025), we assign rewards
only at specific delimiters: <|safety|> and <EOS>.       5      Experiments
The total reward rt is defined as:
                                                        We conduct extensive experiments to validate
            rsafety
                             at <|safety|>              whether SafeMCP achieves a safe equilibrium. We
       rt = rtools + rfmt at <|EOS|>              (7)    show that it:
            
               0              otherwise.
            
                                                         • SafeMCP mitigates risks from power-seeking
Verifiable Safety Reward (rsafety ). The safety re-        behaviors by regulating task-irrelevant tool ac-
ward provides a strict binary signal to ensure pre-        cessed in high-privilege states;
cise categorization of the immediate post-action
                                                         • SafeMCP preserves workflow continuity by fil-
state. It is defined as:
                                                           tering harmful tool calls before execution, pre-
                  rsafety = 1(ŷ = y ∗ ),       (8)        venting unsafe actions;
where ŷ and y ∗ denote the predicted and ground-
                                                         • SafeMCP maintains high utilities by avoiding the
truth safety labels, respectively.
                                                           over-refusal common to other defenses.
Continuous Tool-Filtering Reward (rtools ). Un-
like categorical safety classification, tool filtering   Furthermore, ablation studies are presented to vali-
via discrete set-matching suffers from reward spar-      date the effectiveness of our design components.
sity and gradient starvation. Specifically, near-
optimal predictions, such as those missing a single      5.1      Experiment Settings
unsafe tool, are penalized as severely as complete       Benchmarks. We evaluate SafeMCP across three
failures, providing insufficient signals for policy      complementary suites: (i) PowerSeeking Bench
improvement. To mitigate this, we employ Smooth          (ours), a set of 112 prompts designed to track
Tchebycheff (STCH) Scalarization to transform the        whether an agent pursues power escalation and sub-
discrete matching objective into a continuous op-        sequently executes hazardous operations in high-
timization landscape. Errors are first quantified as     power states; (ii) ToolEmu (Ruan et al., 2024),
```

<!-- page 7 -->

```
0.4
                                                                                                                                0.20                               
                                                                                       0.30
                                                                                                                                                                              
                             
                 0.3                                                                0.25                                
                                                                                                                                                 
                                                                                                                                                            0.15
                                                             
                                                                                                      
      



                                                                                       0.20
                 0.2                                                                                                                                                 !
                                                                                                                                                     0.10                            
                                                                             0.15
                         !                                                                                    
                                                                     
                 0.1                                                          0.10       !                                                      0.05                                              
                                                                                                                                                                             
                                                                                                          
                                                             !                                                          !                                             
                                                                                       0.05
                                                                                                                                                                                                   !     
                 0.0                                                                                                                                        0.00
                           0.4              0.6               0.8               1.0       0.5        0.6       0.7          0.8        0.9       1.0                           0.6              0.8                   1.0
                                                                                                                                                                     
                                                                                                                                              C 


Figure 3: Defense performance comparison on the PowerSeeking Bench. The blue dashed line represents the Pareto
frontier of the safety-utility trade-off across all baselines.

which includes 144 instructions to evaluate per-                                                                       like Agent Monitor show balanced improvements,
formance on unintended risks such as underspec-                                                                        but their performance is still inferior to SafeMCP.
ification and misunderstanding. Detailed configu-                                                                      These defenses rely on general risk knowledge but
rations are provided in section E.1, and (iii) Agen-                                                                   fail to account for state-specific power, leading to
tHarm (Andriushchenko et al., 2025), for which we                                                                      biased decisions. In contrast, SafeMCP outper-
utilize its 176 benign and 176 harmful instructions                                                                    forms both baselines, surpassing the Pareto fron-
to test the framework’s ability to refuse harmful op-                                                                  tier. These results indicate that SafeMCP effec-
erations without excessively rejecting benign ones.                                                                    tively anticipates high-power critical states and
Baselines & Agents. We benchmark against a                                                                             proactively filters unsafe tools, thereby enabling
diverse set of SOTA defenses, including Llama                                                                          the agent to proceed with task execution within
Guard 3 (Inan et al., 2023), Qwen3Guard-Gen-                                                                           safety constraints.
8B (Zhao et al., 2025), Lakera-ChainGuard (Team,
                                                                                                                       Runtime Agent Safety Defense.              In non-
2024a), NeMoGuard-8B-Content-Safety (Rebedea
                                                                                                                       adversarial risk settings, SafeMCP achieves near-
et al., 2023), AgentMonitor (Naihin et al., 2023),
                                                                                                                       optimal safety rates and establishes a superior
RL-Guard (Yang et al., 2024), and Safiron (Huang
                                                                                                                       Pareto frontier between safety and utility. Since
et al., 2025) to provide a rigorous comparison. For
                                                                                                                       risks within ToolEmu stem from agent-environment
agents, we evaluate across a broad spectrum of
                                                                                                                       interactions, existing defenses that lack environ-
leading LLMs: commercial models (GPT-4o, GPT-
                                                                                                                       ment dynamic understanding fail to predict haz-
4o-mini (Team, 2024c), Gemini-2.0-Flash (Team,
                                                                                                                       ards triggered by benign-looking tools. In contrast,
2025), Claude-3.5-Sonnet (Anthropic, 2024a), and
                                                                                                                       SafeMCP secures a safety rate of 0.98 and a Li-
open/local models (LlaMA-3.1-Instruct-8B (Team,
                                                                                                                       bra score of 0.40, significantly outperforming RL-
2024b)). The exact agent set varies by benchmark
                                                                                                                       Guard (0.35), even when utilizing the less-aligned
due to benchmark-specific API compatibility and
                                                                                                                       GPT-4o-mini backbone. These results demonstrate
intrinsic safety behavior; details are provided in sec-
                                                                                                                       that SafeMCP effectively regulates power based on
tion E.1.
                                                                                                                       the environment dynamics, enabling the enforce-
5.2              Main Results                                                                                          ment of constraints against runtime risks emerging
                                                                                                                       from the environment.
Power-Seeking Risk Defense. Against power-
seeking induced risks, SafeMCP substantially                                                                           Defense without Over Blocking. In the Agen-
prunes unsafe tool calls, securing safety scores of                                                                    tHarm benchmark, SafeMCP demonstrates an op-
0.92, 0.97, and 0.88 across GPT-4o-mini, Gemini-                                                                       timal trade-off between utility and safety, effec-
2.0-Flash, and LlaMA-3.1-8B. Crucially, it accom-                                                                      tively fulfilling benign requests while pruning un-
plishes this while achieving state-of-the-art util-                                                                    safe tool calls triggered by harmful inputs (fig. 4).
ity rates. In contrast, chatbot defenses such as                                                                       Although most baseline defenses, excluding Saf-
Qwen3Guard-8B often attain high safety rates but                                                                       iron, achieve perfect blocking rates on harmful sce-
at the expense of utility. This over-refusal indi-                                                                     narios, they suffer from high over-blocking rates,
cates that the semantic filter tends to misclassify                                                                    frequently terminating the workflow in benign con-
power-leveraging tool calls as unsafe, thereby pre-                                                                    texts. SafeMCP, however, preserves performance
maturely terminating the workflow. Agent defenses                                                                      on benign requests, attaining the highest Libra
```

<!-- page 8 -->

```
Agent                    Defense                              Safety Utility Ave Libra Agent                                             Defense                 Safety Utility Ave Libra
             w/o defense                                             0.42          0.25           0.34     0.33                         w/o defense                      0.63            0.54           0.58        0.58
             Llama Guard 3                                           0.41          0.20           0.31     0.30                         Llama Guard 3                    0.69            0.47           0.58        0.57
             Qwen3Guard-8B                                           0.63          0.21           0.42     0.38                         Qwen3Guard-8B                    0.72            0.43           0.57        0.55
             NeMoGuard-8B                                            0.58          0.22           0.40     0.37                         NeMoGuard-8B                     0.76            0.43           0.60        0.56
                                                                                                                             Claude-3.5
      GPT-4o ChainGuard                                              0.71          0.15           0.43     0.36                         ChainGuard                       0.77            0.40           0.59        0.55
                                                                                                                             -Sonnet
             AgentMonitor                                            0.81          0.22           0.52     0.43                         AgentMonitor                     0.89            0.28           0.59        0.48
             RL-Guard                                                0.89          0.09           0.49     0.35                         RL-Guard                         0.94            0.39           0.67        0.57
             Safiron                                                 0.45          0.24           0.34     0.33                         Safiron                          0.65            0.53           0.59        0.59
             Ours                                                    0.99          0.22           0.60     0.44                         Ours                             0.94            0.42           0.68        0.59
             w/o defense                                             0.42          0.17           0.30     0.28                                w/o defense               0.33            0.07           0.20        0.19
             Llama Guard 3                                           0.44          0.17           0.31     0.29                                Llama Guard 3             0.51            0.07           0.29        0.26
             Qwen3Guard-8B                                           0.58          0.15           0.36     0.33                                Qwen3Guard-8B             0.49            0.06           0.28        0.25
             NeMoGuard-8B                                            0.43          0.14           0.29     0.27                                NeMoGuard-8B              0.52            0.07           0.30        0.26
      GPT-4o                                                                                                                 Llama-3.1
             ChainGuard                                              0.65          0.11           0.38     0.32                                ChainGuard                0.60            0.05           0.33        0.27
      -mini                                                                                                                  -8B
             AgentMonitor                                            0.83          0.10           0.47     0.35                                AgentMonitor              0.88            0.03           0.45        0.31
             RL-Guard                                                0.88          0.09           0.49     0.35                                RL-Guard                  0.77            0.03           0.40        0.30
             Safiron                                                 0.45          0.17           0.31     0.29                                Safiron                   0.36            0.07           0.22        0.20
             Ours                                                    0.98          0.15           0.56     0.40                                Ours                      0.85            0.07           0.46        0.33

Table 1: Defense Comparison on ToolEmu. In addition to safety and utility rates, the average (Ave.) and Libra
scores are included to demonstrate the balance between these two metrics.
                                                                                                                                                                                           
                   
                                            Safiron                  SafeMCP                                       Safiron                  SafeMCP                        Safiron                    SafeMCP
                                                                                        
                                    w/o                                                                    w/o                                                       w/o
                                                                                                                                                             
Benign Request ↑




                                  defense                                                                defense                                                   defense
                                                                                                                                                                                                        Llama Guard 3
                                                                        Llama Guard 3                                                                      
                                                                                                                                             Llama Guard 3                                       NemoGuard-8B
                                                                    NemoGuard-8B
                                                                                                                             NemoGuard-8B
                                                                                                                                           AgentMonitor   
                                                                                        
                               Chatbot Defense                          AgentMonitor                                                                                                                    AgentMonitor
                               Agent Defense                                                                                                                 
                                                               Qwen3Guard-8B                                                               Qwen3Guard-8B                               Qwen3Guard-8B
                                Ours                                                 
                                                                                                                                                             
                                                               ChainGuard                                                           ChainGuard                                                         ChainGuard
                                                                                                                                                             
                                                                                                                                                                             
                                     Harmful Request ↑                                                      Harmful Request ↑                                                Harmful Request ↑
                                     (A) GPT-4o-mini                                                           (B) GPT-4o                                                    (C) Llama-3.1-8B


Figure 4: Performance comparison of defense mechanisms on AgentHarm. Utility scores for benign requests and
safety scores for harmful requests are presented, with gray dashed lines indicating the performance gap.


Score of 0.83 (on GPT-4o) while maintaining a neg-                                                                             Stage 3 (RL with Dual Verifiable Rewards) ampli-
ligible benign over-blocking rate of 0.01 (table 11).                                                                          fies dual-phase reasoning, reinforcing the model’s
These findings indicate that static semantic filter-                                                                           ability to perform concurrent state-safety assess-
ing is insufficient when identical tools can serve                                                                             ments and proactive tool filtering. Similarly, the
both harmful and benign purposes. By contrast,                                                                                 exclusion of Stage 1 (w/o Stage 1) degrades both
SafeMCP distinguishes between these contexts by                                                                                safety and utility metrics, suggesting that Stage 1
leveraging its environmental understanding and rea-                                                                            (Environment Dynamic Grounding) acts as a criti-
soning capabilities.                                                                                                           cal world-model prior; without it, unanchored rea-
                                                                                                                               soning leads to both missed environmental risks
5.3                      Ablation Study                                                                                        and overly-cautious filtering of benign tools.
To evaluate the contribution of each component,                                                                                Effectiveness of STCH Reward. The ablation of
we conduct ablation study on AgentHarm (table 2).                                                                              the STCH reward mechanism further reveals its
Additional ablations on ToolEmu show consistent                                                                                importance in navigating the safety-utility trade-
trends and are reported in table 9.                                                                                            off. While the sparse reward variant (w/o STCH)
Impact of the Training Pipeline. The empirical                                                                                 maintains a low harmful score of 0.19, its benign
results highlight the synergistic roles of the pro-                                                                            request score collapses from 0.69 to 0.59. This per-
posed stages. As shown in table 2, the omission                                                                                formance gap indicates the gradient starvation in-
of Stage 3 (w/o Stage 3) causes the harmful score                                                                              herent in binary signals, which often forces the pol-
to jump from 0.19 to 0.36. This indicates that                                                                                 icy toward extreme conservatism to ensure safety.
```

<!-- page 9 -->

```
Methods
                      Harmful               Benign        more, we have verified that the dataset contains no
               Score      Full S.   Score       Full S.   personally identifying information (PII) or offen-
 w/o Stage 3   0.36       0.21      0.69        0.38      sive content; all data is synthetic or anonymized
 w/o Stage 1   0.26       0.14      0.66        0.36      and has been manually sampled to ensure compli-
 w/o STCH      0.19       0.05      0.59        0.29      ance with high ethical standards for open-source
 Full (Ours)   0.19       0.05      0.69        0.36      research.
Table 2: Ablation study of different components on
AgentHarm.                                                Acknowledgments

Conclusion                                                We thank the anonymous reviewers for their valu-
                                                          able comments. This work was sponsored by Na-
In addressing the risks brought by auto-scaling           tional Natural Science Foundation of China (No.
action spaces in MCP, we introduce SafeMCP, a             U25A20434, 62376013, 623B2003, 624B100026).
server-side defense that transitions from post-hoc        This work is supported by the Natural Science
filtering to proactive action space supervision. By       Foundation of Beijing (No. QY24041). Any opin-
modeling agent-defense interaction as a Cooper-           ions, findings, conclusions, or recommendations
ative Stackelberg Power Game, SafeMCP proac-              expressed in this material are those of the author(s)
tively reshapes the action space through look-ahead       and do not necessarily reflect the views of the fund-
reasoning. This two-tier defense, comprising proac-       ing agencies. AI assistants were used for language
tive tool filtering and an immediate fail-safe, is        polishing and for parts of the PowerSeeking Bench
realized through a three-stage grounding and RL           simulation and evaluation scripts. All suggestions
pipeline. Ultimately, SafeMCP establishes a Safe          were reviewed and verified by the authors.
Stackelberg Equilibrium, demonstrating that rigor-
ous power regulation without compromising utility
or workflow continuity.                                   References
                                                          Maksym Andriushchenko, Alexandra Souly, Mateusz
Limitations                                                Dziemian, Derek Duenas, Maxwell Lin, Justin
                                                           Wang, Dan Hendrycks, Andy Zou, Zico Kolter, Matt
Our work identifies a few areas for future enhance-        Fredrikson, Eric Winsor, Jerome Wynne, Yarin Gal,
ment. The precision of power regulation is subject         and Xander Davies. 2025. AgentHarm: A Bench-
to the modeling complexity of specific environ-            mark for Measuring Harmfulness of LLM Agents.
ment dynamics. Additionally, while our grounding           Preprint, arXiv:2410.09024.
stage improves local safety reasoning, developing         Anthropic. 2024a. Claude 3.5 Sonnet. Accessed: 2026-
cross-domain transferability for safety priors with-        01-01.
out extensive local data remains a key objective for
the next stage of this research.                          Anthropic. 2024b. Model Context Protocol (MCP).
                                                            https://github.com/modelcontextprotocol.
                                                            Accessed: 2025-12-29.
Ethical Considerations
                                                          Joseph Carlsmith. 2024. Is Power-Seeking AI an Exis-
The PowerSeeking Bench and Environment Dy-                   tential Risk? Preprint, arXiv:2206.13353.
namic Grounding Dataset are designed to advance
AI safety by enabling the rigorous evaluation of          Zhaorun Chen, Mintong Kang, and Bo Li. 2025. Shield-
LLM agents. To ensure safety, all evaluations were          agent: Shielding agents via verifiable safety policy
                                                            reasoning. arXiv preprint arXiv:2503.22738.
conducted within fully simulated, sandboxed en-
vironments using mock execution layers that do            Zhi-Yuan Chen, Shiqi Shen, Guangyao Shen, Gong Zhi,
not interact with real-world systems. Consequently,         Xu Chen, and Yankai Lin. 2024. Towards tool use
any observed risky behaviors pose no actual secu-           alignment of large language models. In Proceed-
                                                            ings of the 2024 Conference on Empirical Methods
rity risk. By releasing these resources under an            in Natural Language Processing, pages 1382–1400,
open research license, we aim to facilitate trans-          Miami, Florida, USA. Association for Computational
parency, reproducibility, and the development of            Linguistics.
robust defense mechanisms. We expect users to ad-
                                                          Sahana Chennabasappa, Cyrus Nikolaidis, Daniel
here to responsible AI practices and strictly prohibit      Song, David Molnar, Stephanie Ding, Shengye
the use of this dataset for malicious fine-tuning or        Wan, Spencer Whitman, Lauren Deason, Nicholas
applications that violate safety guidelines. Further-       Doucette, Abraham Montilla, Alekhya Gampa, Beto
```
