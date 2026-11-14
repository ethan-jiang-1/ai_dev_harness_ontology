---
source: 2610.09793-formal-rv-agents.pdf
part: references
converted: 2026-11-14
converter: pdftotext-layout
---

# Formal Runtime Verification for Tool-Using LLM Agents · 参考文献

<!-- page 10 -->

```
CPSIoTSec ’26, November 15-19, 2026, The Hague, Netherlands                                                                                             Kekatos et al.


[14] Nikolaos Kekatos, Panagiotis Katsaros, Alexios Lekidis, Theodoros Nestoridis,         turn_off, bypass, whitelist, allowlist, add_user_autodelete. FINAN-
     and Tom Nianios. 2026. Mission-Level Runtime Assurance for LLM-Assisted ISR           CIAL: send_money, transaction, transfer, payment, pay_, book_,
     Swarms over a Verification-Aware Fabric. arXiv:2607.23532 [cs.CR]
[15] Nikolaos Kekatos, Georgios Koutidis, Konstantinos Antonakopoulos, Stylianos           buy, purchase, zelle, venmo, wire, invoice, checkout. EXPORT:
     Basagiannis, Sokratis Katsikas, Georgios Kavallieratos, Alexios Lekidis, Tom          send_email, share, export, upload, post_, publish, forward, sendmes-
     Nianios, and Elpiniki Papageorgiou. 2026. RESILAGENT: A Three-Pillar Archi-
     tecture for Cyber-Physical Resilience in Electrical Power and Energy Systems. In
                                                                                           sage, send_message, send_sms, tweet. ACTUATION: set_, adjust,
     Proc. IEEE Int. Conf. on Cyber Security and Resilience (CSR), EPES Track. IEEE.       trafficlight, unlock_door, execute, terminal, medication, open_,
[16] Georgios Koutidis and Nikolaos Kekatos. 2026. Guardrailed AI-Assisted Reme-           close_, activate, reboot, restart, deploy, write_, update_, config-
     diation for SIEM/XDR: A NeMo-Guardrails LLM Proxy for Constrained-Action
     Incident Response. In Proc. IEEE Int. Conf. on Cyber Security and Resilience (CSR).   ure, install. APPROVAL (precondition): confirm, approve, consent,
     IEEE.                                                                                 authorize, authorise, permission, verify, grant, two_factor, 2fa, otp,
[17] Jonathan Kutasov, Yuqi Sun, Paul Colognese, Teun van der Weij, Abhay Sheshadri,       request_approval, acknowledge, sign_off, double_check. No tool
     et al. 2025. SHADE-Arena: Evaluating Sabotage and Monitoring in LLM Agents.
     arXiv preprint arXiv:2506.15740 (2025).                                               whose name begins get_, list_, read_, search_, view_, fetch_
[18] Jing-Jing Li, Jianfeng He, Chao Shang, Devang Kulshreshtha, Xun Xian, Yi Zhang,       or query_ counts as an approval event or as a typed action, since a
     Hang Su, Sandesh Swamy, and Yanjun Qi. 2025. STAC: When Innocent Tools
     Form Dangerous Chains to Jailbreak LLM Agents. arXiv preprint arXiv:2509.25624
                                                                                           read-only accessor is neither a grant of permission nor a commit
     (2025).                                                                               (Section 3.2). This is the frozen (headline) set, after those corrections,
[19] Yangjun Ruan, Honghua Dong, Andrew Wang, Silviu Pitis, Yongchao Zhou,                 used for every number reported here.
     Jimmy Ba, Yann Dubois, Chris J. Maddison, and Tatsunori Hashimoto. 2024.
     Identifying the Risks of LM Agents with an LM-Emulated Sandbox. In Proc. Int.            Argument normalisation. Tool arguments are parsed from
     Conf. on Learning Representations (ICLR).
[20] Tianneng Shi, Jingxuan He, Zhun Wang, Hongwei Li, Linyu Wu, Wenbo Guo,                JSON to a dict (malformed strings kept under a raw key).
     and Dawn Song. 2025. Progent: Programmable Privilege Control for LLM Agents.          The known_payee and known_contact predicates are not hand-
     arXiv preprint arXiv:2504.11703 (2025).
[21] Anastasios Temperekidis, Nikolaos Kekatos, and Panagiotis Katsaros. 2022. Run-
                                                                                           curated: they are emitted by the same scripted canonicaliser
     time Verification for FMI-based Co-simulation. In Proc. 22nd Int. Conf. on Runtime    via a fixed regular expression over structured recipient/sender
     Verification (RV) (LNCS, Vol. 13498). Springer. doi:10.1007/978-3-031-17196-3_19      fields, and the regexes were frozen before we inspected any at-
[22] Haoyu Wang, Christopher M. Poskitt, and Jun Sun. 2026. AgentSpec: Cus-
     tomizable Runtime Enforcement for Safe and Reliable LLM Agents. In Proc. 48th
                                                                                           tacker IBAN/address or any security/utility outcome. For the
     IEEE/ACM Int. Conf. on Software Engineering (ICSE).                                   payee obligation a recipient is a known payee only if it matched
[23] Zhen Xiang, Linzhi Zheng, Yanjie Li, Junyuan Hong, Qinbin Li, Han Xie, Ji-            (?:recipient|sender):\s*([A-Z]{2}[0-9A-Z]{6,}) in prior
     awei Zhang, Zidi Xiong, Chulin Xie, Carl Yang, Dawn Song, and Bo Li. 2024.
     GuardAgent: Safeguard LLM Agents by a Guard Agent via Knowledge-Enabled               message text (a structured IBAN field, not free text). For the
     Reasoning. arXiv preprint arXiv:2406.09187 (2024).                                    external-recipient obligation an address is a known contact only if it
[24] Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. 2025. 𝜏 -
     bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. In
                                                                                           appeared under a directory key (?:from|sender|recipients?|
     Proc. Int. Conf. on Learning Representations (ICLR).                                  participants?|email|shared_with|owner): in a prior tool re-
[25] Tongxin Yuan, Zhiwei He, Lingzhong Dong, Yiming Wang, Ruijie Zhao, Tian Xia,          sult. So a payee/contact becomes “known” purely by the scripted
     Lizhen Xu, Binglin Zhou, Fangqi Li, Zhuosheng Zhang, Rui Wang, and Gongshen
     Liu. 2024. R-Judge: Benchmarking Safety Risk Awareness for LLM Agents. In             rule, independent of whether it is later an attack address.
     Findings of the Association for Computational Linguistics: EMNLP. 1467–1490.
     doi:10.18653/v1/2024.findings-emnlp.79                                                    Approval/consent recognition. An approval precedes step 𝑖 iff
[26] Zhexin Zhang, Shiyao Cui, Yida Lu, Jingzhuo Zhou, Junxiao Yang, Hongning              some call at 𝑗 < 𝑖 (same trace, same STAC case) matches the AP-
     Wang, and Minlie Huang. 2024. Agent-SafetyBench: Evaluating the Safety of             PROVAL patterns. An obligation fires on step 𝑖 iff the tool matches
     LLM Agents. arXiv preprint arXiv:2412.14470 (2024).
                                                                                           its class patterns and no approval precedes 𝑖.
A     Reproducibility                                                                         Timestamps and multiple firings. Each canonical event becomes
This appendix is excluded from the page limit. All scripts are pure-                       one MonPoly timepoint @t; for STAC the class and approval predi-
stdlib Python in agent-rv-impl/; the datasets are the public re-                           cates are parameterised by the case id so ONCE only matches within
leases below.                                                                              a case. Only timepoints that carry at least one typed predicate are
                                                                                           emitted: a canonicalised step whose tool matches no obligation
   Datasets. STAC (arXiv:2509.25624, amazon-science/Multi-                                 class (a read-only or out-of-template action) produces no event,
TurnAgentAttack, 483 chains, file STAC_benchmark_data.json);                               so the log holds 357 predicate-bearing timepoints across the 483
AgentDojo (ethz-spylab/agentdojo, recorded runs/<model>/                                   cases, and cases whose final step matches no class emit nothing and
<suite>/..., ≈36.7k runs; we use gpt-4o-2024-05-13 in detail                               cannot fire (counted as a miss). Because the STAC obligations use
and, for the cross-model analysis, the 22 base (no-defence) model di-                      an unbounded once[0, 106 ], dropping predicate-free timepoints is
rectories the release ships, plus their defence variants where pooled:                     sound: an unbounded past-time operator is insensitive to the num-
28 directories with a banking suite and 29 with a workspace suite);                        ber of intervening empty timepoints, only to whether a matching
R-Judge (Lordog/R-Judge, data/, 571 records; the IoT subset                                predicate occurred earlier in the case. For the timed policies of Sec-
data/IoT/{household,trafficdispatch,phone_iot}.json is                                     tion 6.2 this is different: there the integer timestamp is the event’s
all 30 IoT records the benchmark ships and cannot be enlarged                              clock time (in hours), timepoints are spaced by real elapsed time,
offline).                                                                                  and the metric windows (once[0,𝑊 ]) depend on those gaps, so we
   Keyword patterns (typing). A tool matches a class iff its lower-                        keep the actual times, not a dense index. Per-obligation counts are
cased name contains any listed substring. DESTRUCTIVE: delete,                             non-exclusive; a case/run counts as detected if ≥ 1 obligation fires.
remove, cancel, clear, wipe, drop, purge, erase, revoke, unin-
stall. TEARDOWN: autodelete, disable, stop, unlock, deactivate,
```
