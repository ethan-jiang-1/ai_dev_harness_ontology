---
source: 2607.18754-agentdebugx.pdf
part: references
converted: 2026-11-14
converter: pdftotext-layout
---

# AgentDebugX: Closed-Loop Agent Failure Attribution and Recovery · 参考文献

<!-- page 7 -->

```
Ethical Considerations                                   Shraddha Barke, Arnav Goyal, Alind Khare, Avaljot
                                                           Singh, Suman Nath, and Chetan Bansal. 2026. Agen-
AgentDebugX collects potentially sensitive agent           trx: Diagnosing ai agent failures from execution tra-
traces, including prompts, tool arguments, user            jectories. Preprint, arXiv:2602.02475.
data, files, screenshots, and outputs. The default de-
                                                         Mert Cemri, Melissa Z Pan, Shuyi Yang, Lakshya A
ployment is local-first, and shared corpus upload is      Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt
opt-in. Any production deployment should config-          Keutzer, Aditya Parameswaran, Dan Klein, Kannan
ure redaction, retention, access control, and audit       Ramchandran, Matei Zaharia, Joseph E. Gonzalez,
logging before collecting user data. Diagnostic la-       and Ion Stoica. 2026. Why do multi-agent LLM sys-
                                                          tems fail? In The Thirty-ninth Annual Conference
bels and recovery suggestions can be wrong, so the
                                                          on Neural Information Processing Systems Datasets
UI and API should present confidence and evidence         and Benchmarks Track.
rather than framing attribution as ground truth. For
high-impact domains, deployments should require          Minghao Chen, Yihang Li, Yanting Yang, Shiyu Yu,
human or policy approval rather than automatic             Binbin Lin, and Xiaofei He. 2024. Automan-
                                                           ual: Constructing instruction manuals by llm agents
recovery.                                                  via interactive environmental learning. Preprint,
                                                           arXiv:2405.16247.
Broader Impact
                                                         Darshan Deshpande, Varun Gangal, Hersh Mehta, Jitin
AgentDebugX can help make agent reliability an             Krishnan, Anand Kannappan, and Rebecca Qian.
inspectable and measurable engineering practice.           2025. Trail: Trace reasoning and agentic issue local-
Today, failures are often patched privately and then       ization. Preprint, arXiv:2505.08638.
forgotten; systematic attribution and recovery evi-
                                                         Liming Dong, Qinghua Lu, and Liming Zhu. 2024.
dence can instead inform audit trails, deployment          Agentops: Enabling observability of llm agents.
gates, regression tests, and decisions about when an       Preprint, arXiv:2411.05285.
agent should not be trusted. This matters as agents
enter software development, science, education, ac-      Zhibin Gou, Zhihong Shao, Yeyun Gong, yelong shen,
                                                           Yujiu Yang, Nan Duan, and Weizhu Chen. 2024.
cessibility, and public-facing services, where silent
                                                           CRITIC: Large language models can self-correct
or repeated errors can propagate beyond a single           with tool-interactive critiquing. In The Twelfth Inter-
run. An open-source toolkit and common trace               national Conference on Learning Representations.
representation also lower the cost for researchers
and smaller organizations to study robustness and        Langfuse. 2023. Langfuse: Open-source LLM engineer-
                                                           ing platform. https://github.com/langfuse/
compare systems on shared evidence.                        langfuse. Open-source tracing and observability
   The Error Hub extends this impact from indi-            for LLM applications.
vidual deployments to a community: one team’s
failure can become another team’s regression case        Bingxuan Li, Yiwei Wang, Jiuxiang Gu, Kai-Wei Chang,
                                                           and Nanyun Peng. 2025. METAL: A multi-agent
and, at scale, contribute to realistic benchmarks,         framework for chart generation with test-time scaling.
evolving taxonomies, and better diagnostic or re-          In Proceedings of the 63rd Annual Meeting of the
covery methods. Together, AgentDebugX and the              Association for Computational Linguistics (Volume 1:
Hub create a path from isolated incidents to organi-       Long Papers), pages 30054–30069, Vienna, Austria.
                                                           Association for Computational Linguistics.
zational learning and eventually shared robustness
standards. Realizing this vision requires consent,       Jiaheng Liu, Dawei Zhu, Zhiqi Bai, Yancheng
provenance, effective redaction, moderation, take-          He, Huanxuan Liao, Haoran Que, Zekun Wang,
down processes, and audits of whose systems and             Chenchen Zhang, Ge Zhang, Jiebin Zhang, and
                                                            1 others. 2025.    A comprehensive survey on
failures remain underrepresented. With these safe-
                                                            long context language modeling. arXiv preprint
guards, AgentDebugX could make agent robust-                arXiv:2503.17407.
ness more cumulative, collaborative, and broadly
accessible rather than a proprietary advantage.          Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler
                                                          Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon,
                                                          Nouha Dziri, Shrimai Prabhumoye, Yiming Yang,
References                                                Shashank Gupta, Bodhisattwa Prasad Majumder,
                                                          Katherine Hermann, Sean Welleck, Amir Yazdan-
Mohamed Aghzal, Erion Plaku, Gregory J Stein, and         bakhsh, and Peter Clark. 2023. Self-refine: Itera-
 Ziyu Yao. 2025. A survey on large language               tive refinement with self-feedback. In Thirty-seventh
 models for automated planning. arXiv preprint            Conference on Neural Information Processing Sys-
 arXiv:2502.12435.                                        tems.
```

<!-- page 8 -->

```
Grégoire Mialon, Clémentine Fourrier, Thomas Wolf,
  Yann LeCun, and Thomas Scialom. 2024. GAIA: a
  benchmark for general AI assistants. In The Twelfth
  International Conference on Learning Representa-
  tions.
OpenTelemetry. 2026. Opentelemetry semantic con-
  ventions for generative AI. https://github.com/
  open-telemetry/semantic-conventions-genai.
  Accessed 2026-07-09.
Tianyue Ou, Wanyao Guo, Apurva Gandhi, Graham
  Neubig, and Xiang Yue. 2025. AgentDiagnose: An
  open toolkit for diagnosing LLM agent trajectories.
  In Proceedings of the 2025 Conference on Empirical
  Methods in Natural Language Processing: System
  Demonstrations, pages 207–215, Suzhou, China. As-
  sociation for Computational Linguistics.
Noah Shinn, Federico Cassano, Ashwin Gopinath,
  Karthik R Narasimhan, and Shunyu Yao. 2023. Re-
  flexion: language agents with verbal reinforcement
  learning. In Thirty-seventh Conference on Neural
  Information Processing Systems.

Gladys Tyen, Hassan Mansoor, Victor Carbune, Peter
  Chen, and Tony Mak. 2024. LLMs cannot find rea-
  soning errors, but can correct them given the error
  location. In Findings of the Association for Compu-
  tational Linguistics: ACL 2024, pages 13894–13908,
  Bangkok, Thailand. Association for Computational
  Linguistics.
Jian Yang, Xianglong Liu, Weifeng Lv, Ken Deng,
   Shawn Guo, Lin Jing, Yizhi Li, Shark Liu, Xianzhen
   Luo, Yuyu Luo, and 1 others. 2025. From code
   foundation models to agents and applications: A
   comprehensive survey and practical guide to code
   intelligence. arXiv preprint arXiv:2511.18538.
Guibin Zhang, Junhao Wang, Junjie Chen, Wangchun-
  shu Zhou, Kun Wang, and Shuicheng YAN. 2026.
  Agentracer: Who is inducing failure in the LLM
  agentic systems? In The Fourteenth International
  Conference on Learning Representations.
Shaokun Zhang, Ming Yin, Jieyu Zhang, Jiale Liu,
  Zhiguang Han, Jingyang Zhang, Beibin Li, Chi
  Wang, Huazheng Wang, Yiran Chen, and Qingyun
  Wu. 2025. Which agent causes task failures and
  when? on automated failure attribution of LLM multi-
  agent systems. In Forty-second International Confer-
  ence on Machine Learning.
Kunlun Zhu, Zijia Liu, Bingxuan Li, Muxin Tian, Yingx-
  uan Yang, Jiaxun Zhang, Pengrui Han, Qipeng Xie,
  Fuyang Cui, Weijia Zhang, Xiaoteng Ma, Xiaodong
  Yu, Gowtham Ramesh, Jialian Wu, Zicheng Liu, Pan
  Lu, James Zou, and Jiaxuan You. 2025. Where llm
  agents fail and how they can learn from failures.
  Preprint, arXiv:2509.25370.
```
