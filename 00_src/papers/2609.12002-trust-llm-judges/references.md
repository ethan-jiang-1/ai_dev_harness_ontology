---
source: 2609.12002-trust-llm-judges.pdf
part: references
converted: 2026-11-14
converter: pdftotext-layout
---

# Can We Trust LLM Judges: Capability-Dependent Biases and Multi-Judge Ensemble · 参考文献

<!-- page 11 -->

```
PRIME AI paper


References
 [1] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan
     Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. Judging LLM-as-a-judge with
     MT-Bench and Chatbot Arena. In Advances in Neural Information Processing Systems, volume 36, 2023.
 [2] Nathan Lambert, Valentina Pyatkin, Jacob Morrison, LJ Miranda, Bill Yuchen Lin, Khyathi Chandu, Nouha
     Dziri, Sachin Kumar, Tom Zick, Yejin Choi, Noah A. Smith, and Hannaneh Hajishirzi. RewardBench: Evaluating
     reward models for language modeling. arXiv preprint arXiv:2403.13787, 2024.
 [3] Mantas Mazeika, Long Phan, Xuwang Yin, Andy Zou, Zifan Wang, Norman Mu, Elham Sakhaee, Nathaniel Li,
     Steven Basart, et al. HarmBench: A standardized evaluation framework for automated red teaming and robust
     refusal. In Proceedings of the 41st International Conference on Machine Learning, 2024.
 [4] Wei-Lin Chiang, Lianmin Zheng, Ying Sheng, Anastasios Nikolas Angelopoulos, Tianle Li, Dacheng Li, Hao
     Zhang, Banghua Zhu, Michael Jordan, Joseph E. Gonzalez, and Ion Stoica. Chatbot arena: An open platform for
     evaluating LLMs by human preference. arXiv preprint arXiv:2403.04132, 2024.
 [5] Yann Dubois, Xuechen Li, Rohan Taori, Tianyi Zhang, Ishaan Gulrajani, Jimmy Ba, Carlos Guestrin, Percy
     Liang, and Tatsunori B. Hashimoto. AlpacaFarm: A simulation framework for methods that learn from human
     feedback. In Advances in Neural Information Processing Systems, volume 36, 2023.
 [6] Guiming Hardy Chen, Shunian Chen, Ziche Liu, Feng Jiang, and Benyou Wang. Humans or LLMs as the judge?
     a study on judgement biases. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language
     Processing, 2024.
 [7] Arjun Panickssery, Samuel R. Bowman, and Shi Feng. LLM evaluators recognize and favor their own genera-
     tions. In Advances in Neural Information Processing Systems, volume 37, 2024.
 [8] Koki Wataoka, Tsubasa Takahashi, and Ryokan Ri. Self-preference bias in llm-as-a-judge. arXiv preprint
     arXiv:2410.21819, 2024.
 [9] Wei-Lin Chen, Zhepei Wei, Xinyu Zhu, Shi Feng, and Yu Meng. Do llm evaluators prefer themselves for a
     reason? arXiv preprint arXiv:2504.03846, 2025.
[10] Lin Shi, Chiyu Ma, Wenhua Liang, Xingjian Diao, Weicheng Ma, and Soroush Vosoughi. Judging the judges:
     A systematic study of position bias in llm-as-a-judge. In Proceedings of the 14th International Joint Conference
     on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of the Association for
     Computational Linguistics, pages 292–314, 2025.
[11] Keita Saito, Akifumi Wachi, Koki Wataoka, and Youhei Akimoto. Verbosity bias in preference labeling by large
     language models. arXiv preprint arXiv:2310.10076, 2023.
[12] Rickard Stureborg, Dimitris Alikaniotis, and Yoshi Suhara. Large language models are inconsistent and biased
     evaluators. arXiv preprint arXiv:2405.01724, 2024.
[13] Suryaansh Jain, Umair Z. Ahmed, Shubham Sahai, and Ben Leong. Beyond consensus: Mitigating the agree-
     ableness bias in LLM judge evaluations. arXiv preprint arXiv:2510.11822, 2025.
[14] Jiayi Ye, Yanbo Wang, Yue Huang, Dongping Chen, Qihui Zhang, Nuno Moniz, Tian Gao, Werner Geyer, Chao
     Huang, Pin-Yu Chen, Nitesh V. Chawla, and Xiangliang Zhang. Justice or prejudice? quantifying biases in
     LLM-as-a-judge. In International Conference on Learning Representations, 2025.
[15] Zhi-Yuan Chen, Hao Wang, Xinyu Zhang, Enrui Hu, and Yankai Lin. Beyond the surface: Measuring self-
     preference in llm judgments. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language
     Processing, pages 1653–1672, 2025.
[16] Taslim Mahbub and Shi Feng. Mitigating self-preference by authorship obfuscation. In Proceedings of the AAAI
     Conference on Artificial Intelligence, pages 37701–37708, 2026.
[17] Haoyan Yang, Runxue Bao, Cao Xiao, Jun Ma, Parminder Bhatia, Shangqian Gao, and Taha Kass-Hout. Any
     large language model can be a reliable judge: Debiasing with a reasoning-based bias detector. In Advances in
     Neural Information Processing Systems, volume 38, 2025.
[18] Richard Yuanzhe Pang, Alicia Parrish, Nitish Joshi, Nikita Nangia, Jason Phang, Angelica Chen, Vishakh Pad-
     makumar, Johnny Ma, Jana Thompson, He He, and Samuel R. Bowman. QuALITY: Question answering with
     long input texts, yes! In Proceedings of the 2022 Conference of the North American Chapter of the Association
     for Computational Linguistics: Human Language Technologies, pages 5336–5358, 2022.
[19] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert,
     Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman. Training verifiers to solve
     math word problems. arXiv preprint arXiv:2110.14168, 2021.


                                                         11
```

<!-- page 12 -->

```
PRIME AI paper


[20] Jacob Austin, Augustus Odena, Maxwell Nye, Maarten Bosma, Henryk Michalewski, David Dohan, Ellen Jiang,
     Carrie Cai, Michael Terry, Quoc Le, and Charles Sutton. Program synthesis with large language models. arXiv
     preprint arXiv:2108.07732, 2021.
[21] Mislav Balunović, Jasper Dekoninck, Ivo Petrov, Nikola Jovanović, and Martin Vechev. MathArena: Evaluating
     LLMs on uncontaminated math competitions. arXiv preprint arXiv:2505.23281, 2025.
[22] OpenAI. GPT-5 system card. https://openai.com/index/gpt-5-system-card/, 2025.
[23] OpenAI. GPT-4.1 in the API. https://openai.com/index/gpt-4-1/, 2025.
[24] OpenAI. o3 and o4-mini system card. https://openai.com/index/o3-o4-mini-system-card/, 2025.
[25] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, et al. The Llama 3 herd of models. arXiv preprint
     arXiv:2407.21783, 2024.
[26] Meta.      Introducing Llama 4: Multimodal intelligence.            https://ai.meta.com/blog/llama-4-multimodal-
     intelligence/, 2025.
[27] DeepSeek-AI. DeepSeek-V3 technical report. arXiv preprint arXiv:2412.19437, 2025.
[28] Naman Jain, King Han, Alex Gu, Wen-Ding Li, Fanjia Yan, Tianjun Zhang, Sida Wang, Armando Solar-Lezama,
     Koushik Sen, and Ion Stoica. LiveCodeBench: Holistic and contamination free evaluation of large language
     models for code. arXiv preprint arXiv:2403.07974, 2024.
[29] Colin White, Samuel Dooley, Manley Roberts, Arka Pal, Ben Feuer, Siddhartha Jain, Ravid Shwartz-Ziv, Neel
     Jain, Khalid Saifullah, Siddartha Naidu, et al. LiveBench: A challenging, contamination-limited LLM bench-
     mark. In International Conference on Learning Representations, 2025.
[30] Vikas C. Raykar, Shipeng Yu, Linda H. Zhao, Gerardo Hermosillo Valadez, Charles Florin, Luca Bogoni, and
     Linda Moy. Learning from crowds. Journal of Machine Learning Research, 11:1297–1322, 2010.
[31] Jacob Whitehill, Paul Ruvolo, Tingfan Wu, Jacob Bergsma, and Javier Movellan. Whose vote should count more:
     Optimal integration of labels from labelers of unknown expertise. In Advances in Neural Information Processing
     Systems, volume 22, 2009.
[32] A. P. Dawid and A. M. Skene. Maximum likelihood estimation of observer error-rates using the EM algorithm.
     Journal of the Royal Statistical Society: Series C (Applied Statistics), 28(1):20–28, 1979.




                                                         12
```
