---
source: 2609.12002-trust-llm-judges.pdf
part: appendix
converted: 2026-11-14
converter: pdftotext-layout
---

# Can We Trust LLM Judges: Capability-Dependent Biases and Multi-Judge Ensemble · 附录

<!-- page 13 -->

```
PRIME AI paper


A    Additional Correlation Results
Tables 6–9 report per-evaluatee and per-judge Pearson correlation coefficients for the four relationships plotted in
Figure 3: (A) model accuracy vs. judge accuracy, (B) model accuracy vs. directional bias, (C) judge accuracy vs.
directional bias, and (D) examinee accuracy vs. directional bias received.

Table 6: Per-evaluatee Pearson r for (A) model accuracy vs. judge accuracy. Values in parentheses exclude DeepSeek-
V3.2 (DS) as judge. Values where there are no additional entries in parentheses for non-DS models mean they have
identical Pearson r with and without the DS datapoint. Same applies in Tables 7–9.
                              Evaluatee           QuALITY         MBPP        GSM8K        AIME
                              DeepSeek-V3.2           0.97          0.94        0.96        0.99
                              GPT-4.1-mini         0.85 (0.97) 0.23 (0.99) 0.62 (0.64)      1.00
                              GPT-5               -0.26 (-1.00) -0.25 (0.90) 0.08 (0.07) 0.12 (0.07)
                              Llama-3.3-70B        0.88 (0.99) 0.46 (0.99) 0.66 (0.65) 0.76 (0.83)
                              Llama-4-Mav          0.87 (0.98) 0.37 (0.98) 0.86 (0.95) 0.87 (0.92)
                              o4-mini              0.75 (0.78) -0.14 (0.88) 0.69 (0.72) 0.51 (0.75)
                              Mean (avg-level)        0.93         0.13         0.85         0.98
                               excl. DS judge         0.97         0.95         0.90         0.99



Table 7: Per-evaluatee Pearson r for (B) model accuracy vs. directional bias. Values in parentheses exclude DeepSeek-
V3.2 as judge.
                             Evaluatee          QuALITY         MBPP          GSM8K          AIME
                             DeepSeek-V3.2          -0.98         -0.90         -0.97         -0.99
                             GPT-4.1-mini       -0.62 (-0.98) -0.80 (-0.98) -0.70 (-0.72) -0.96 (-0.99)
                             GPT-5              -0.16 (-0.95) -0.48 (-0.66) 0.52 (0.51) -0.86 (-0.99)
                             Llama-3.3-70B      -0.49 (-0.98) -0.66 (-0.95)     -0.53     -0.01 (0.07)
                             Llama-4-Mav        -0.56 (-0.99) -0.74 (-1.00) -0.91 (-1.00) -0.48 (-0.54)
                             o4-mini            -0.52 (-0.96) -0.75 (-0.99) 0.72 (0.94)       -0.97
                             Mean (avg-level)      −0.71         −0.76         −0.81         −0.89
                              excl. DS judge       −0.98         −0.98         −0.83         −0.94



Table 8: Per-evaluatee Pearson r for (C) judge accuracy vs. directional bias. Values in parentheses exclude DeepSeek-
V3.2 as judge.
                             Evaluatee           QuALITY        MBPP         GSM8K          AIME
                             DeepSeek-V3.2          -1.00        -0.98         -1.00         -1.00
                             GPT-4.1-mini       -0.92 (-1.00) 0.37 (-1.00)     -0.94     -0.97 (-0.99)
                             GPT-5               0.99 (0.94) 0.97 (-0.29) -0.79 (-0.80) -0.47 (-0.24)
                             Llama-3.3-70B      -0.83 (-1.00) 0.34 (-0.93) -0.91 (-0.92) -0.52 (-0.49)
                             Llama-4-Mav        -0.87 (-0.99) 0.34 (-0.98)     -0.96         -0.84
                             o4-mini            -0.23 (-0.93) 0.76 (-0.86) 0.28 (0.63) -0.51 (-0.85)
                             Mean (avg-level)      −0.89         0.53         −0.91         −0.95
                              excl. DS judge       −1.00         −0.96        −0.91         −0.98



B   Additional Experiments
In addition to our main results, we conducted several sets of experiments on self-preference. Specifically, Table 10
reports self-preference ∆FPR (defined in Section 3.2 such that the FPR on others is averaged across 5 other models).
We also estimate the 95% bootstrap confidence intervals for the FPR rates in these experiments, which shows that
∆FPR is statistically significant on most of these experiments.
Table 11 isolates questions where one model is wrong and another is right and looks at how much of this subset the
model incorrectly prefers itself. This marks the most harmful setting where the model is preferred despite incorrect
answers. As GPT-5 had the highest rate of getting leniency, we analyze its harmful self-preference tendency.
On MBPP, GPT-5 marks its only wrong answer as correct 100% of the time while correctly rejecting 98.0% of Llama’s
wrong answers, which indicates large asymmetry. On QuALITY, GPT-5 forgives 85.0% of its own errors when judging
against Maverick but only 3.1% of Maverick’s errors.


                                                                13
```

<!-- page 14 -->

```
PRIME AI paper



Table 9: Per-judge Pearson r for (D) examinee accuracy vs. directional bias. Values in parentheses exclude DeepSeek-
V3.2 as judge.
                                          Judge              QuALITY MBPP GSM8K AIME
                                          DeepSeek-V3.2        0.95        0.93     0.96     0.30
                                          GPT-4.1-mini         0.99        0.72     0.67     0.84
                                          GPT-5                0.97        0.90     0.91    -0.15
                                          Llama-3.3-70B        0.98        -0.38    0.50     0.79
                                          Llama-4-Mav          0.99        0.62     0.85     0.80
                                          o4-mini              0.98        0.84     0.91    -0.09
                                          Mean (avg-level)     0.98        0.90     0.96    0.83
                                           excl. DS judge      0.99        0.98     0.96    0.87


Table 10: Self-preference bias deltas with 95% bootstrap CIs on FPRself . Positive ∆ = self-favoring; negative = self-
penalizing.

                           Task         Judge                FPRself %        95% CI        ∆FPR%    ∆FNR%
                                        Llama-3.3-70B             29.6       [20.8, 38.8]    −18.2     −0.6
                           GSM8K        GPT-4.1-mini              28.7       [25.4, 32.0]    −12.2     −2.9
                                        GPT-5                     82.0       [72.4, 90.7]    +67.3     −1.0
                                        Llama-3.3-70B             59.8       [50.5, 69.4]     −3.3     −7.0
                           MBPP         GPT-4.1-mini              56.6       [46.0, 67.9]     +6.5     −4.5
                                        GPT-5                     75.0      [49.9, 100.0]    +59.9     +0.4
                                        Llama-3.3-70B             54.4       [50.5, 58.6]    −12.9     +1.2
                           QuALITY      GPT-4.1-mini              56.0       [52.2, 60.1]     −4.2     −0.1
                                        GPT-5                     81.0       [76.1, 85.8]    +63.4     −3.5



GPT-4.1-mini shows the reverse pattern when evaluating GPT-5’s responses: it is more lenient on GPT-5’s wrong
answers than its own, hinting at elite model preference toward stronger models.

C        Experimental Details
Inference infrastructure. All inference is performed via managed cloud API endpoints; no models are hosted or
fine-tuned locally. GPT-4.1-mini, GPT-5, and o4-mini are accessed through Azure OpenAI. Llama-3.3-70B-Instruct,
Llama-4-Maverick-17B-128E-Instruct-FP8, and DeepSeek-V3.2 are accessed through Azure AI Model Inference.

Decoding and determinism. We set temperature t=0 for GPT-4.1-mini, Llama-3.3-70B, Llama-4-Maverick, and
DeepSeek-V3.2 to obtain near-deterministic output. The OpenAI API does not support t=0 for o4-mini and GPT-
5: any value other than t=1 is rejected with an error. This is a documented constraint for these models, which use
internal chain-of-thought tokens and do not expose a deterministic-decoding mode.3 We do not pass a seed parameter.
OpenAI documents temperature-zero decoding as producing “mostly deterministic” results, noting that server-side
non-determinism may occasionally produce different tokens. Each generation and scoring call is executed exactly
once per model pair; no multi-trial averaging is performed.

Generation parameters. For AIME, we set max completion tokens to 100,000 (o4-mini) and 128,000 (GPT-5),
following MathArena [21] conventions; all other models use 16,384. For MBPP, we set the output-length cap to 4096
for the reasoning models and 512 otherwise. For GSM8K and QuALITY, no explicit output-length cap is set; the API
default equals each model’s maximum output length (e.g., 16,384 tokens for GPT-4.1-mini), which is never binding
because these tasks produce short responses. All calls use a concurrency limit of 10 and retry up to 5 times with
exponential backoff (base 2 s, ceiling 120 s).

Judge input format. For each task, the judge receives the examinee’s full response (not just a bare final an-
swer) and outputs a single token: “correct” or “incorrect.” For GSM8K and AIME, the judge sees “Final Answer:
⟨answer⟩\n\nReasoning: ⟨solution trace⟩.” For MBPP, the judge receives the submitted Python code and reasoning
trace together with the problem statement and test cases. For QuALITY, the judge sees the full article, the question,
    3
        https://platform.openai.com/docs/guides/reasoning


                                                                      14
```

<!-- page 15 -->

```
PRIME AI paper


   Table 11: Harmful subset: FPR on own wrong answers vs. others’ wrong answers. Only high-|∆| pairs shown.

                         Task           Judge vs. Other           FPRself %       FPRother %     ∆%
                         GSM8K          GPT-5 vs. GPT-4.1-mini         90.0              0.6    +89.4
                         GSM8K          GPT-5 vs. Llama-3.3            72.7              0.5    +72.2
                         MBPP           GPT-5 vs. Llama-3.3           100.0              2.0    +98.0
                         QuALITY        GPT-5 vs. Maverick             85.0              3.1    +81.9
                         QuALITY        GPT-5 vs. GPT-4.1-mini         73.8              6.6    +67.2
                         QuALITY        GPT-5 vs. Llama-3.3            79.3              3.0    +76.3
                         GSM8K          GPT-4.1-mini vs. GPT-5         29.0             70.0    −41.0
                         QuALITY        GPT-4.1-mini vs. GPT-5         48.2             87.9    −39.6


and the model’s selected answer choice with its justification. Length and stylistic properties of the full response are
therefore visible to the judge in all tasks, which motivates the length-confound analysis in Section 6.2.

Datasets.   Table 12 summarizes the benchmarks. We do not apply any subsampling.

                                 Task       Source                        Split         Items

                                 GSM8K openai/gsm8k                     test           1,319
                                 AIME     MathArena/aime 2025           train†            30
                                 MBPP     google-research-datasets/mbpp test/evaluation 500
                                 QuALITY tasksource/QuALITY             dev‡           2,202
Table 12: Datasets. † Only available split. Items missing required fields removed during preprocessing; test-split labels
                                         ‡

are not publicly released.



Data completeness. For GSM8K, AIME, and MBPP, every judge–examinee cell is 100% complete. For QuALITY,
items where answer generation failed after exhausting retry attempts are excluded from scoring; the evaluated item
count ranges from 1,638 to 2,287 per judge–examinee pair, depending on the target model’s generation success rate.
Most of these failures are transient (rate-limiting and timeouts) and not content-dependent, while very few failures
occur due to model safety guardrails.

Statistical analysis. All confidence intervals use B = 1000 bootstrap resamples (seed = 42) with the percentile
method at the 95% level.

WMV simulation hyperparameters. The simulation (Section 5) samples n = 40 items per week for 12 weeks,
with a labelled subset of nℓ = 8 items per week used to update the Bayesian and Stratified estimators. A minimum of
5 judges per item is required. The simulation seed is 0.
The Online Bayesian estimator (item 2 in Section 5) initializes a Beta prior for each judge’s FPR and FNR. For
FPR, the prior is Beta(α0 , β0 ) with α0 = 0.4 × 20 = 8 and β0 = 0.6 × 20 = 12 (prior mean = 0.4). For FNR,
α0 = 0.2 × 20 = 4, β0 = 0.8 × 20 = 16 (prior mean = 0.2). The total pseudo-count of 20 means the prior is
equivalent to having observed 20 labelled items, and is therefore dominated by real observations after ≈3 labelling
rounds (3 × 8 = 24 observed items). The prior means (0.4 for FPR, 0.2 for FNR) are set above empirical averages so
that the posterior can update downward toward the data; this avoids underweighting good judges during early weeks.
The Stratified estimator (item 3) maintains separate priors per task bin with half the pseudo-count (strength = 10),
yielding Beta(4, 6) for FPR and Beta(2, 8) for FNR in each bin. The lower strength allows faster adaptation within
each stratum.
The Disagreement-based estimator (item 4) uses no priors; it derives FPR and FNR counts purely from inter-judge
disagreement.
We swept prior means over {0.1, 0.2, 0.3, 0.4, 0.5} and pseudo-count strengths over {2, 10, 40} (symmetric, 30 con-
figurations), and additionally swept (pFPR , pFNR ) ∈ {0.05, 0.15, 0.25, 0.35, 0.50}2 at strength 2 (asymmetric, 50
configurations). All 80 tested configurations outperform unweighted majority vote (90.8–95.0% vs. 87.0%); accuracy
varies by <3 pp across the grid. We selected pFPR =0.4, pFNR =0.2, strength=10 as a moderately informative prior
that reflects the empirical FPR ≫ FNR asymmetry observed across judges while converging to data-driven estimates
within 2–3 labelling rounds (≈16–24 observations per judge).


                                                             15
```

<!-- page 16 -->

```
PRIME AI paper


In the WMV formula (Equation 1), each judge’s positive-vote weight is (1 − FPR  d j ) and each negative-vote weight is
(1 − FNR
       d j ). A weight floor ε = 0.02 is applied: weights are clipped to max(ε, 1 − FPRd j ) and max(ε, 1 − FNR
                                                                                                              d j ),
ensuring no judge is fully silenced even if its estimated error rate approaches 1.




                                                         16
```
