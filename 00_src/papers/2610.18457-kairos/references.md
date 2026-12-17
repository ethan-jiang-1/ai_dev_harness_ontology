---
source: 2610.18457-kairos.pdf
part: references
converted: 2026-11-14
converter: pdftotext-layout
---

# KAIROS: Transactional Security Enforcement at the System Boundary for LLM Agents · 参考文献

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
