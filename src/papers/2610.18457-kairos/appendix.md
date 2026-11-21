---
source: 2610.18457-kairos.pdf
part: appendix
converted: 2026-11-14
converter: pdftotext-layout
---

# KAIROS: Transactional Security Enforcement at the System Boundary for LLM Agents · 附录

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
