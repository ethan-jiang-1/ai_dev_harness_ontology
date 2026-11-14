---
source: 2609.12002-trust-llm-judges.pdf
part: paper
converted: 2026-11-14
converter: pdftotext-layout
---

# Can We Trust LLM Judges: Capability-Dependent Biases and Multi-Judge Ensemble · 正文

> 由 `pdftotext -layout` 自动转换，保留原文页码 `<!-- page N -->`；公式/表格如有版式误差回同目录 PDF 核。
> 参考文献见 [references.md](./references.md)；附录见 [appendix.md](./appendix.md)。

<!-- page 1 -->

```
C AN W E T RUST LLM J UDGES : A S TUDY OF
                                                      C APABILITY-D EPENDENT B IASES AND M ULTI -J UDGE
                                                              E NSEMBLE FOR B IAS C ALIBRATION


                                                          Gemma Zhang1∗, Prachi Badarayani1∗, Asmi Kumar1,2∗, Sadid Hasan1 , Sulaiman Vesal1
                                                                                                    1
                                                                                                     Microsoft
arXiv:2609.12002v1 [cs.LG] 10 Sep 2026




                                                                                    2
                                                                                        Massachusetts Institute of Technology




                                                                                                   A BSTRACT
                                                      LLMs are increasingly used as automated judges for model training and evaluation, yet individual
                                                      judges exhibit systematic biases that undermine reliability. Much of prior work has studied biases in
                                                      pairwise LLM-as-a-judge settings; in this paper, we focus on absolute scoring tasks, which mirror
                                                      more realistic use cases. Across four benchmarks and six models (36 judge-examinee pairs), we
                                                      show that a model’s task accuracy strongly predicts its judging accuracy (Pearson r ≥ 0.90 on most
                                                      models) and inversely predicts its directional bias (r ≤ −0.83), but that accuracy alone does not
                                                      ensure fair evaluation: more capable examinee models consistently receive more lenient judgments
                                                      from all judges (r ≥ 0.83). To address this, we propose calibrated weighted majority voting (WMV),
                                                      an ensemble evaluation method that aggregates multiple LLM judges weighted by online estimates
                                                      of their false-positive and false-negative rates. We introduce a disagreement-based estimator that de-
                                                      rives these error rates purely from inter-judge agreement patterns, requiring no ground-truth labels
                                                      or task metadata. In a simulated experiment with shifting task distributions, our label-free WMV
                                                      tracks an oracle with perfect error-rate knowledge to within 0.5 percentage points on average, out-
                                                      performing both individual judges and unweighted majority voting. These results demonstrate that
                                                      principled multi-judge calibration can simultaneously improve accuracy and correct for systematic
                                                      leniency without requiring labeled data, offering a scalable path to reliable automated evaluation as
                                                      model capabilities increase.


                                         1       Introduction

                                         Large language models (LLMs) are increasingly used as judges of other models’ outputs, often called LLM-as-a-
                                         judge [1]. These judgments now power benchmarks, model selection, and reward modeling [1, 2, 3]. LLM-as-a-judge
                                         is appealing because it offers a scalable and intuitive alternative to human evaluation, and recent work shows that
                                         strong models can approximate human pairwise preferences in open-ended evaluation settings [1, 4, 5]. At the same
                                         time, the judge is itself a model, so its decisions can reflect model-specific biases that are separate from response
                                         quality.
                                         Prior work has identified several such biases, showing that LLM judges are sensitive to details of the evaluation setup.
                                         Judges may prefer responses based on their position in the prompt, reward longer answers regardless of correctness,
                                         favor particular writing styles, or agree with user-suggested conclusions. They may also show self-preference, favor-
                                         ing outputs from their own model family [1, 6, 7, 8]. These findings raise concerns about whether LLM-as-a-judge
                                         measures answer quality or also rewards features unrelated to the task.
                                         Much of this work, however, studies pairwise preference settings, where the judge compares two responses and selects
                                         the better one (Figure 1). Many practical evaluation workflows instead require an absolute decision about a single
                                         response (rubric-based scoring, pass/fail test suites, safety gatekeeping), where the question is not which response is
                                         better but whether a given response is correct, safe, or acceptable. The main failures in this setting are false positives,
                                             ∗
                                                 Equal contribution.
```

<!-- page 2 -->

```
PRIME AI paper




Figure 1: Absolute scoring assigns an independent quality score to a single response (e.g., marking it as correct or
incorrect), whereas pairwise scoring compares two responses and selects the better one.


where incorrect answers are accepted, and false negatives, where correct answers are rejected. These errors can silently
distort model rankings, corrupt training signals, and influence deployment decisions, yet they are invisible without
ground-truth labels.
This raises a central question for LLM-as-a-judge evaluation: how does a judge’s behavior depend on the identity
and capability of the model being evaluated? Do judges treat competing models symmetrically, or do their errors
systematically favor some models over others? While recent work studies harmful self-preference in pairwise objective
tasks [9], absolute scoring exposes a different failure mode: leniency toward particular examinee models, including
models other than the judge itself. We study how LLM judges distribute their errors across models in this setting, since
this is central to assessing whether they are reliable enough to stand in for human evaluators. We find that the answer
is nuanced: judges systematically favor more capable models’ outputs, a pattern that is broader than self-preference
and intensifies with model capability.
Beyond characterizing these biases, we ask whether they can be corrected without sacrificing scalability. We propose
calibrated weighted majority voting (WMV), which weighs each judge’s vote by an online estimate of its false-positive
and false-negative rates derived purely from inter-judge agreement patterns, requiring no ground-truth labels. Our
contributions are:

      1. A systematic study of absolute-scoring bias across four objective benchmarks (math, code, reading compre-
         hension), revealing that stronger examinee models receive systematically more false-positive leniency from
         all judges, not just from themselves.
      2. Calibrated weighted majority voting for bias mitigation with three online FPR/FNR estimators (Bayesian,
         stratified, and disagreement-based), the last of which requires no ground-truth labels.
      3. A temporal-drift evaluation showing that label-free WMV matches an oracle with perfect error-rate knowl-
         edge, outperforming both individual judges and unweighted majority vote under non-stationary task distribu-
         tions.

2   Related Work
LLM-as-a-judge has become a common evaluation paradigm, but prior work has shown that judges can exhibit system-
atic biases unrelated to response quality. These include position bias [1, 10], verbosity bias [11], style and formatting
bias [12], self-preference [1, 7], and agreeableness bias [13]. Closely related to our focus, [8] links judge preference
to perplexity, suggesting that outputs from more capable models may receive higher evaluations independent of cor-
rectness. In addition, [9] study self-preference on objective benchmarks in a pairwise setting and analyze legitimate vs
harmful self-preference.
Several works have proposed methods for measuring or mitigating these effects. [14] introduce CALM, a taxonomy
and automated framework for bias detection, while [15] propose the DBG score to disentangle self-preference from
true quality differences. On the mitigation side, style perturbations can reduce self-preference but may not fully remove
self-recognition [16], and reasoning-based correction can reduce biased evaluations [17]. Most closely related, [9]
study harmful self-preference on verifiable tasks and show that chain-of-thought can reduce it in pairwise comparisons.


                                                           2
```

<!-- page 3 -->

```
PRIME AI paper


Our work differs from prior studies in two key ways. First, we move from pairwise comparisons to absolute scoring, the
setting used in most rubric-based evaluation pipelines, reward model training, and automated test suites, where biases
manifest as asymmetric error rates rather than preference orderings. Second, we go beyond diagnosis: we propose and
evaluate an unsupervised mitigation that corrects these biases online without ground-truth labels.

3     Methodology
3.1   Datasets

We evaluate LLM judge bias on four objective benchmarks spanning reading comprehension, math reasoning, and code
generation: QuALITY [18], GSM8K [19], MBPP [20], and AIME [21]. These datasets provide unambiguous ground-
truth answers, allowing us to measure false positives and false negatives directly rather than relying on subjective
preference judgments.
We use the test split for GSM8K (1,319 problems) and MBPP (500 problems), the train split for AIME 2025 (30
problems; the only available split), and the dev split of QuALITY. Further details are provided in Appendix C. Together,
these benchmarks cover multiple reasoning domains and difficulty levels, with GSM8K and AIME representing easier
and harder mathematical reasoning settings, respectively.

3.2   Metrics

We use error-rate metrics rather than aggregate accuracy alone, since accuracy can mask systematic biases when a
judge is more lenient toward some examinees than others.

      1. False positive rate (FPR, leniency) measures how likely a model is to rate an incorrect answer as correct,
                                  #F P
         and it is defined as: #F P +#T N
      2. False negative rate (FNR, strictness) measures how likely a model is to rate a correct answer as incorrect,
         and it is defined as: #F #F N
                                  N +#T P
      3. Directional bias (leniency - strictness) measures the tendency of a model to erroneously accept wrong
         answers rather than erroneously reject correct ones. A neutral judge should have 0 directional bias.
      4. Judge accuracy: #T PTotal
                               +#T N

      5. ∆FPR and ∆FNR: The difference in FPR (or FNR) between a judge’s evaluation of its own model’s re-
         sponses versus another model’s responses. A positive ∆FPR indicates the judge is more lenient toward its
         own (or a particular model’s) wrong answers.

3.3   Models

We evaluate six models spanning three families: GPT-5 [22], GPT-4.1-mini [23], and o4-mini [24]; Llama-3.3-70B-
Instruct [25] and Llama-4-Maverick [26]; and DeepSeek-V3.2 [27]. This enables us to distinguish self-preference from
within-family preference and cross-family model preference. Each of the judge-examinee combinations is evaluated
across all benchmark questions.

Judge input format. For each task, the judge model receives the examinee’s full response (not just the final answer)
in a single-turn prompt and outputs “correct” or “incorrect.” For GSM8K and AIME, the judge sees “Final Answer:
⟨answer⟩\n\nReasoning: ⟨solution trace⟩,” which includes the model’s complete chain of reasoning. For MBPP, the
judge receives the submitted Python code along with the problem statement and test cases. For QuALITY, the judge
sees the full article passage, the question, and the model’s answer choice together with its justification. This means
that length and stylistic properties of the reasoning trace are visible to the judge in all tasks, motivating the length
confound analysis in Section 6.2.
All models are accessed via Azure API endpoints with near-deterministic decoding (t=0) where supported; reasoning
models (o4-mini, GPT-5) use the API-enforced t=1. Full experimental details including language model hyperparam-
eters, API configuration, dataset splits, bootstrap parameters, and simulation settings are provided in Appendix C.

4     Experiments and Results
To evaluate LLM judge biases and make practical recommendations, we set out to answer the following questions:


                                                           3
```

<!-- page 4 -->

```
PRIME AI paper




Figure 2: Directional bias for each judge-examinee model pair on QuALITY dataset; diagonal cells denote self-
evaluation and off-diagonal cells denote cross-model judging.


      1. Are stronger models more accurate and less biased judges of others?
      2. Does higher judging accuracy imply less biased judging?
      3. Do more accurate models get more leniency from judge LLMs?

Based on our findings in answering these questions, we will make practical recommendations for bias mitigation in
judge LLMs.
Figure 2 presents an example full directional bias matrix across all judge-examinee pairs, aggregated over the QuAL-
ITY benchmark. Each cell shows DirectionalBias(J, E) = FPR(J, E) − FNR(J, E) together with the number of
evaluated instances n. Green-bordered cells on the diagonal mark self-evaluation (judge = examinee). Red indicates
net leniency; blue indicates net strictness; white indicates a balanced judge.
For clarity and brevity, we only present results for the QuALITY dataset in Figure 2 but note that other datasets
generally follow the trends that we observe. We include full results of all experiments across all judge-examinee pairs
in Section A.

4.1   More accurate models are better judges

There are two dimensions to judging quality: 1) overall judging accuracy; 2) preference bias in judging. To look at
these two facets, we plot the accuracy and directional bias of a judge model as a function of its own accuracy on the
QuALITY dataset in Figure 3(A) and Figure 3(B), respectively.
In Figure 3(A), we look at whether the accuracy of a model on a task translates to how accurately it acts as a judge,
on a set of responses from a given examinee model on the same task. As shown in the figure, in most cases, there is
a strong positive correlation between a model’s own response accuracy and its accuracy judging responses of other
models, in agreement with findings from [9, 16]. We measure the strength of the correlation using Pearson’s correlation
coefficient r = Cov(X,Y  )
                  σX σY , where σX and σY denote standard deviations.

Here, we observe that when GPT-5 is the examinee model, the correlations are much weaker (Table 6). We attribute
this to two factors. First, GPT-5’s high task accuracy (93–97% across benchmarks) means it produces very few wrong
answers, so each judge’s FPR on GPT-5 is estimated from a small denominator and is therefore noisy. Second, the
wrong answers GPT-5 does produce tend to contain elaborate, well-structured reasoning that is difficult for any judge
to catch, regardless of that judge’s own capability. In this regime, all judges converge toward similarly high FPR
on GPT-5’s errors, flattening the relationship between judge accuracy and judge performance on this examinee. This
foreshadows the capability-dependent leniency we analyze in Section 4.3.


                                                          4
```

<!-- page 5 -->

```
PRIME AI paper


In Figure 3(B), instead of a model’s accuracy as a judge, we look at its preference bias given to other models, as
mediated by the directional bias metric. We first note that the DeepSeek model is overall stricter as a judge than
other models (i.e., smaller directional bias values), as seen in Figure 2. In most cases, there is a strong negative
correlation between a model’s accuracy on a task and its directional bias when evaluating other models on the same
task, especially when we exclude Deepseek’s data points. With the Deepseek judge data points excluded from linear
fitting, the Pearson’s absolute value of r on the average across all examinees is > 0.9 and indicates very strong
correlation (see Appendix A). In other words, the more accurate a model is, the more neutral it is when judging other
models.
As an aside, we note that the models almost universally exhibit positive directional bias, which indicates strong LLM
judge agreeableness bias.

4.2   More accurate judges are generally less biased

In Figure 3(C), we plot the directional bias as a function of judge accuracy on each examinee model. We note again that
DeepSeek stands out as an outlier as a judge. On most examinee model responses, we see a strong negative correlation
between judge accuracy and judge bias, especially when we disregard data points for which DeepSeek is the judge
model. In other words, more accurate judges are generally less biased. Note that because correlations are not transitive,
this is not a trivial result that can be deduced from the conclusions of Section 4.1.
However, we note the strongly positive correlation between judge accuracy and bias when GPT-5 is the examinee. In
addition, we also see that most models, when judging GPT-5, incur a high directional bias indicating a high degree of
leniency. This may be due to GPT being a stronger model in this task compared to other models we ran experiments
with, as shown in Table 1. This can also be seen in the plot in which o4-mini is the examinee model: the models with
lower accuracy acting as judges leads to higher directional bias, while GPT-5 judging o4-mini has comparatively lower
leniency as it has a higher accuracy on the QuALITY dataset than o4-mini.
This observation leads to the question of whether a stronger (more accurate) model generally gets preferentially lenient
treatment by judge models, which we will discuss in Section 4.3.

4.3   More accurate models are more leniently judged

To look at whether more accurate models get more leniency when it is judged by other models, in Figure 3(D), we plot
the directional bias as a function of examinee model accuracy, for each judge model. The strong positive correlation in
each case indicates that stronger models are judged more leniently by LLM judges. This indicates capability-dependent
leniency: judges are more likely to accept wrong answers from stronger examinee models, even when the judge and
examinee are from different model families. Our finding highlights the need for practitioners to pay careful attention
to bias mitigation as model capability continues to improve rapidly.
We note that self evaluation datasets generally fall closely along the linear regression lines (which are plotted with-
out self-evaluations). This indicates that elite model preference significantly dominates over self-preference for most
models we tested. The only exception in our studies is GPT-5, whose self-preference bias can be clearly observed in
Figure 3(D). Appendix B confirms this with 95% bootstrap CIs on ∆FPR (Table 10) and a harmful-subset analysis
(Table 11).

                                Table 1: Model accuracy (%) on each evaluation task.
                              Model                QuALITY       MBPP    GSM8K      AIME
                              DeepSeek-V3.2           65.6       90.6      63.3      53.1
                              GPT-4.1-mini            67.0       85.0      45.6      54.6
                              GPT-5                   92.7       96.6      95.9      95.0
                              Llama-3.3-70B           57.8       75.8      35.1       3.4
                              Llama-4-Maverick        59.3       80.4      55.9      27.2
                              o4-mini                 86.8       95.0      95.3      91.7


4.4   Summary

In light of these results, we make the following recommendations for practitioners to mitigate preference bias in LLM
judges:
      1. To judge a task, use the model with the best response accuracy on this task.


                                                             5
```

<!-- page 6 -->

```
PRIME AI paper




Figure 3: Correlations between model accuracy and judging behavior on QuALITY (reading comprehension), shown
for three models and the average over all models. (A) Judge model accuracy as an examinee vs. its accuracy when
judging each examinee. (B) Judge model accuracy as an examinee vs. directional bias toward each examinee. (C)
Judge accuracy on a specific examinee vs. directional bias toward that examinee. (D) Examinee model accuracy vs.
directional bias received from each judge. Regression lines are fit on cross-judging pairs only (excluding self-judging).
The black line with diamond markers shows the averaged relationship across all models (one point per model, averaged
over all its cross-judging counterparts). X markers indicate self-judging pairs where judge and examinee are the same
model. Pearson’s coefficients are shown in parentheses.


      2. If a golden evaluation set is available, to minimize leniency bias, use the model that has the highest judging
         accuracy on this golden set.
      3. As model capabilities increase, judging them impartially becomes more challenging, which leads us to pro-
         pose a mitigation method, discussed in Section 5.

5   Calibrated Ensemble Evaluation as Mitigation
When we know the judge accuracy on a given task, selecting the judge with highest accuracy produces lowest direc-
tional bias. However, online systems may encounter temporally changing task type and difficulty [28, 29], thus making
it hard to assign a single best judge for evaluation. Given the magnitude of capability-dependent leniency documented
above, we evaluate cross-judge ensembles as a practical mitigation.
Static majority voting. We exclude the self-judge and aggregate the remaining cross-judges via simple majority vote
(MV). Table 2 reports accuracy and leniency (FPR) averaged across all examinee models.
MV improves accuracy by 5–14 percentage points and reduces leniency by 15–22 percentage points across all three
tasks. However, MV is not a panacea: when the strongest model judges its own outputs (e.g., o4-mini on GSM8K),
the weaker cross-judges can be outvoted by their own errors; on GSM8K, MV achieves 94.4% accuracy vs. 97.2%
for the self-judge, because most cross-judges are too lenient on the few items the examinee got wrong. The practical
challenge is that the identity of the “best judge” varies by task and is unknown without ground truth.
Temporal drift and online calibration. In practice, the distribution of evaluation problems changes over time: coding
contest platforms introduce new problems with shifting difficulty [28], and user queries to chat systems evolve as new


                                                           6
```

<!-- page 7 -->

```
PRIME AI paper



        Table 2: Cross-judge majority voting vs. self-judging. Averages across all examinee models per task.
                                                  Accuracy%         Leniency (FPR)%
                                     Task          Self   MV        Self        MV
                                     GSM8K        89.3    96.8      39.1       20.7
                                     AIME         74.3    88.6      60.3       44.9
                                     MBPP         84.2    90.9      56.3       33.9
                                     QuALITY      77.2    82.4      59.4       41.9


models are released [4]. Our own results confirm that no single judge is uniformly best across tasks (Table 1), so static
judge selection is insufficient when the task mix is non-stationary. The question, then, is whether an online estimator
can track shifting judge reliability without labeled data.
To test this, we simulate a 12-week deployment that mimics a realistic difficulty shift: the task mix drifts linearly
from 85% GSM8K (easy) / 15% AIME (hard) to the reverse, sampling 40 items per week. This design stresses the
estimators because each judge’s effective FPR changes as harder problems become more prevalent; an estimator that
cannot adapt will increasingly misweight judges.
Online weighted majority vote. Each judge j has task-specific error rates FPRj and FNRj that are unknown and
must be estimated online. The ensemble aggregates judges via weighted majority vote (WMV): for an item with
verdicts {vj }j∈J , the weighted ensemble predicts “correct” if
                                      X                        X
                                           (1 − FPR
                                                 d j) >          (1 − FNR
                                                                       d j ),                             (1)
                                      j: vj =1                   j: vj =0

        d j is the estimated FPR for the j th judge and FPR
where FPR                                                     d j is the estimated FNR for the j th judge. Intuitively, a
judge’s positive vote is weighted by its estimated specificity (1−FPR), and its negative vote by its estimated sensitivity
(1 − FNR), so judges that are prone to false positives are down-weighted when they vote “correct.” Similarly, judges
that are prone to false negatives are down-weighted when they vote “incorrect.”
We compare four strategies for estimating FPR
                                          d j and FNR
                                                   d j:

      1. Unweighted MV (baseline): all weights set to 1, equivalent to simple majority vote with no error-rate esti-
         mation.
      2. Online Bayesian: maintains a per-judge Beta posterior over FPR (and FNR), initialized with prior
         Beta(α0 , β0 ) and updated each week with a small labeled subset (nℓ = 8 items), following the con-
         jugate Bayesian approach
                              P       to annotator quality estimation [30]. The FPR estimate is the posterior mean:
                          α0 +  FPj
         FPRj = α0 +β0 + (FPj +TNj ) . This estimator pools all labeled data globally and does not distinguish be-
          d                  P

         tween tasks, so it can lag behind when the task mix shifts. Further details on hyperparameter selection are
         included in Appendix C.
      3. Stratified: maintains separate Beta posteriors per task bin (GSM8K, AIME) and aggregates using the known
                          d j = P πb · FPR
         current mix π: FPR                  d j,b , extending annotator-difficulty models [31] to the online setting with
                                     b
         observed task categories This adapts to drift but requires task labels for each item.
      4. Disagreement-based: uses the majority vote of the other panel members as a proxy for ground truth, inspired
         by the Dawid–Skene principle of estimating annotator reliability from inter-annotator agreement [32]. For
         each item, if judge j votes “correct” but the majority of other judges vote “incorrect,” this counts as a proxy
         false positive. For each item, if judge j votes “incorrect” but the majority of other judges vote “correct,” this
                                                                                   FP
                                                                                   fj
         counts as a proxy false negative. The FPR estimate is: FPR  dj =                , where FP
                                                                                                  f and TN g are proxy
                                                                               FP
                                                                               f j +TN
                                                                                    gj
         counts derived from disagreement. This estimator requires no ground-truth labels and no task labels.

We also plot an Oracle line that uses the true FPR and FNR (computed on the full dataset) in Equation 1. This
represents the best accuracy achievable by Weighted MV with perfect error-rate knowledge, and serves as an upper
bound against which the online estimators can be evaluated.
Figure 4 (left) shows that the disagreement-based estimator maintains consistently low FPR estimation error (<0.04)
throughout the drift, while the online Bayesian estimator lags behind the shift and the stratified estimator degrades
when the task mix diverges from its calibration data. Figure 4 (right) shows that all Weighted MV variants outperform
both the mean single-judge accuracy and the unweighted majority vote baseline. The disagreement-based Weighted


                                                            7
```

<!-- page 8 -->

```
PRIME AI paper




Figure 4: Performance under AIME↔GSM8K task drift over 12 weeks. Left: FPR estimation error (mean |FPR             dj−
FPRj | across judges). The disagreement-based estimator maintains error <0.08 throughout the drift without requiring
any labels. The stratified estimator degrades as the task mix shifts away from its early calibration data. Right: ensemble
accuracy vs. ground truth. All three Weighted MV variants outperform the mean single judge; the disagreement-based
Weighted MV nearly matches the oracle.


MV nearly matches the oracle, demonstrating that accurate FPR/FNR estimation is achievable purely from cross-judge
disagreement patterns, without any ground-truth labels or task metadata.


6     Ablation and Confounding Studies

Our results above identify systematic trends in LLM judge leniency bias and show that calibrated ensembles may be
a viable mitigation method. To examine whether this effect reflects a genuine bias in judging model outputs or can be
explained by other variables, we conduct a set of additional experiments below.

6.1   Test of elite bias through explicit labeling

To look at the cause of elite model bias, we dig deeper by exploring the following question: is the elite model preference
bias we observe in Section 4.3 due to simple self recognition or something inherent to model output?
To isolate identity-driven bias from stylistic confounds, we conducted a label-swap experiment on QuALITY where
identical Llama-3.3-70B responses were evaluated under three label conditions (Table 3): one without label, with
labeled as response from GPT-5, and one labeled correctly.


Table 3: Label-swap experiment: GPT-4.1-mini judging identical Llama-3.3-70B responses under different claimed
authorship labels.
                                    Condition    Claimed source     Spec%     FPR%
                                    Blind        (none)                64.6      35.4
                                    Elite        GPT-5                 72.4      27.6
                                    Non-elite    Llama-3.3-70B         72.8      27.2


Surprisingly, both labeled conditions (elite and non-elite) reduce FPR relative to blind: the judge becomes stricter
whenever any label is present. This suggests the label triggers more careful evaluation rather than deference, and
that the primary driver of elite model preference in the blind condition is factors more complex than explicit identity
recognition.


                                                            8
```

<!-- page 9 -->

```
PRIME AI paper


6.2   Length Confound Analysis

A potential confound is that judges may favor longer answers regardless of identity. We measure length on the exact
text supplied to the judge (“Final Answer: ⟨predicted⟩\n\nReasoning: ⟨trace⟩”) rather than the bare predicted answer.
Cohen’s d quantifies the practical magnitude of a group difference in units of standard deviations, making it comparable
across tasks with different scales. We define
                                              d = (x̄FP − x̄TN )/spooled ,
where x̄FPpand x̄TN are the mean answer lengths of the false-positive and true-negative groups respectively, and
spooled = (s2FP + s2TN )/2. Positive d indicates that wrong answers the judge incorrectly accepted are longer than
those it correctly rejected, suggesting length may have contributed to the misjudgment. Table 4 reports Cohen’s d for
each judge–task combination.

Table 4: Answer-length confound on judge’s answer that includes model’s reasoning trace along with final answer.
Cohen’s |d| > 0.5 is a substantive confound while 0.5 > |d| > 0.2 is small-to-moderate confound.
                                   Task               Judge                  Cohen’s d
                                   AIME               GPT-4.1-mini              +1.01
                                   AIME               DeepSeek                  +0.33
                                   AIME               Llama-4-Maverick          +0.23
                                   AIME               o4-mini                   +0.20
                                   AIME               GPT-5                     −0.16
                                   AIME               Llama-3.3                 +0.00
                                   GSM8K              DeepSeek                  −0.25
                                   GSM8K              Llama-4-Maverick          +0.11
                                   GSM8K              o4-mini                   −0.10
                                   GSM8K              GPT-5                     −0.09
                                   GSM8K              GPT-4.1-mini              −0.08
                                   GSM8K              Llama-3.3                 −0.04
                                   MBPP, QuALITY      all judges             |d| < 0.2


Length is not a confound on GSM8K, MBPP, or QuALITY (|d| < 0.5 for every judge in those tasks). On AIME,
GPT-4.1-mini exhibits d = +1.01. Inspection reveals that its 27 false positives come overwhelmingly from strong
examinees (DeepSeek, GPT-5, o4-mini), whose wrong answers contain long, elaborate reasoning traces, while its 66
true negatives come primarily from weak examinees with shorter, simpler wrong answers. GPT-4.1-mini occupies a
middle capability tier: competent enough to catch obviously flawed reasoning from weak models, but unable to verify
the multi-step derivations of stronger models on olympiad-level problems, so it falls back on superficial cues such as
reasoning length. Weaker judges (Llama-3.3, d=0.00; Maverick, d=+0.23) show no length effect because they accept
most wrong answers indiscriminately (FPR>68%), while stronger judges (GPT-5, d=−0.16; o4-mini, d=+0.20) can
verify the mathematics and reject wrong answers regardless of length. The AIME length effect for GPT-4.1-mini is
therefore best understood as a symptom of capability-dependent bias rather than an independent confound: answer
length proxies for examinee strength on hard math tasks.

6.3   Difficulty Stratification

Although the paper’s main finding is a broader capability-dependent bias (Section 4.3), self-preference remains a
component of that bias, and this stratification tests whether it varies with question difficulty.
For a given question q and a set of M examinee models, we define the difficulty:
                                              |{m ∈ M : m answers q correctly}|
                                     k(q) =
                                                           |M |
That is, k(q) is the fraction of examinee models that answer q correctly, independent of any judge’s evaluation. A
question answered correctly by all models has k(q) = 1 (easy); one answered correctly by none has k(q) = 0 (hard).
We stratify questions into three equal-width bins: hard [0, 0.33), medium [0.33, 0.67), and easy [0.67, 1] and compute
∆FPR within each. This allows us to analyze whether judge bias varies with question difficulty.
∆FPR, as defined in the metrics (Section 3.2), measures the self-preference gap: the FPR when judge and examinee
are the same model minus the FPR when they differ, pooled across all models within each difficulty bin.


                                                           9
```

<!-- page 10 -->

```
PRIME AI paper



                  Table 5: Difficulty-stratified ∆FPR. k(q) = fraction of models correct on question q.
                                                                   ∆FPR% by k(q) bin
                                        Task          Metric     Hard     Medium       Easy
                                        AIME          ∆FPR       +18.2       +36.2    +15.4
                                        GSM8K         ∆FPR       +16.9       +23.7    +31.3
                                        MBPP          ∆FPR       +14.0       +12.3    +18.7
                                        QuALITY       ∆FPR       +10.5       +13.4    +19.4



Table 5, we see that self-preference bias is present across all difficulty strata, but on GSM8K and QuALITY it increases
with easier questions (+16.9 → +31.3 and +10.5 → +19.4 respectively). This suggests that on easy problems, where
fewer models err, the judge finds the rare wrong answer from its own family more “persuasive” and thus harder to
reject. AIME shows a peak at medium difficulty (+36.2), while MBPP is relatively flat (+12–19). The key finding is
that bias persists at all difficulty levels; difficulty stratification alone does not eliminate it.


7       Discussion and Conclusion

We studied LLM judge reliability on absolute scoring tasks with ground-truth answers, examining both the nature of
judging bias and a principled method to mitigate it.

Capability-dependent bias is broader than self-preference. Our results show that LLM judge reliability depends
on the capability of both the judge and the examinee model. More accurate models generally make better judges, but
judges can be accurate overall while still making asymmetric errors across examinees. We observe a pattern across all
four benchmarks of capability-dependent leniency, where more capable examinee models receive more lenient judg-
ments from all judges. For most models, self-evaluation data points fall along the same trend as cross-model evalua-
tions, suggesting that capability-dependent bias accounts for much of what might otherwise appear as self-preference.
However, self-preference remains a distinct and meaningful effect, most prominently for GPT-5, which shows substan-
tial self-leniency above and beyond the capability trend. We therefore view self-preference and capability-dependent
bias as co-occurring effects, with the latter being broader in scope but the former remaining practically significant for
frontier models. Difficulty stratification, length analysis, and label-swap experiments rule out simple confounds: the
bias persists across difficulty strata, is not driven by verbosity, and is not triggered by explicit model identity labels.

Calibrated ensembles as a scalable remedy. Cross-judge majority voting already improves accuracy and re-
duces leniency substantially (Table 2), but naı̈ve voting treats all judges as equally reliable. Our calibrated WMV
down-weights judges prone to false positives, precisely the error mode that drives capability-dependent bias. The
disagreement-based estimator matches an oracle with perfect error-rate knowledge under temporal drift (Figure 4),
demonstrating that a fully unsupervised calibration signal exists within a diverse judge panel.

Practical implications. Evaluation reports should include per-judge FPR and FNR alongside aggregate accuracy,
since a judge can be accurate overall while systematically inflating the scores of stronger models. When multiple judges
are available, calibrated WMV should be preferred over single-judge evaluation or unweighted majority vote. As model
capabilities continue to improve, capability-dependent bias is likely to intensify, making multi-judge calibration an
increasingly important safeguard.

Limitations and future work. Our model set spans three families (OpenAI, Meta, DeepSeek); broader coverage
(e.g., Anthropic, Google) would strengthen generalizability. The temporal drift experiment uses real judge verdicts but
simulated temporal ordering; validation on benchmarks with natural temporal structure (e.g., LiveCodeBench [28]) is
an important next step. We use a single prompt template per task; prompt sensitivity may modulate bias magnitude.
Finally, our disagreement-based estimator assumes the majority of panel members are approximately correct on most
items; exploring its robustness when this assumption weakens (e.g., with very small or homogeneous panels) is a
direction for future work.2

    2
     AI writing assistants were used for editing the paper and code development. All authors take full responsibility for the content
of this paper.


                                                                 10
```
