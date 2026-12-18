# Analysis (final experiment), generated 2026-12-18T02:43:36Z

GPU tunnel was lost during final2; analysis uses final1 plus earlier runs scored by the same frozen evaluator.

## IWF, final1
```
| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 30 | 0.60 | 93 | 0 | 20 | 0 | 0 | 3 | 23 | 13 | 0 | 0 | 0 |
| single agent + RAG | 30 | 0.67 | 87 | 0 | 17 | 0 | 7 | 3 | 37 | 3 | 0 | 0 | 0 |
| single agent, no RAG | 30 | 0.53 | 87 | 0 | 13 | 0 | 0 | 17 | 20 | 3 | 0 | 0 | 0 |
| multi-agent + IWF critic | 30 | 0.17 | 100 | 0 | 3 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - single agent + RAG = -0.07  95% CI [-0.40, +0.27]
mean flaws: multi-agent (ours) - single agent, no RAG = +0.07  95% CI [-0.30, +0.40]
mean flaws: multi-agent (ours) - multi-agent + IWF critic = +0.43  95% CI [+0.17, +0.70]

```
## IWF, exp30 + exp30c (current rules)
```
| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 60 | 0.72 | 83 | 0 | 15 | 2 | 0 | 5 | 27 | 20 | 3 | 0 | 0 |
| single agent + RAG | 60 | 0.67 | 85 | 0 | 15 | 2 | 5 | 0 | 27 | 18 | 0 | 0 | 0 |
| single agent, no RAG | 60 | 0.87 | 72 | 0 | 13 | 0 | 3 | 40 | 25 | 5 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - single agent + RAG = +0.05  95% CI [-0.22, +0.32]
mean flaws: multi-agent (ours) - single agent, no RAG = -0.15  95% CI [-0.47, +0.15]

```
## IWF, abl1 + abl2 (current rules)
```
| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 59 | 0.71 | 85 | 0 | 24 | 3 | 3 | 3 | 25 | 12 | 0 | 0 | 0 |
| multi-agent + IWF critic | 58 | 0.17 | 100 | 0 | 2 | 0 | 3 | 2 | 5 | 5 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - multi-agent + IWF critic = +0.54  95% CI [+0.32, +0.78]

```
## bootstrap_ci final1 --metric mean
```
mean: multi-agent (ours) - multi-agent + IWF critic = -0.040  95% CI [-0.220, +0.100]  (n=30 vs 30)
mean: multi-agent (ours) - single agent + RAG = +0.093  95% CI [-0.133, +0.327]  (n=30 vs 30)
mean: multi-agent (ours) - single agent, no RAG = +0.407  95% CI [+0.133, +0.693]  (n=30 vs 30)
```
## bootstrap_ci final1 --metric grounded
```
grounded: multi-agent (ours) - multi-agent + IWF critic = +0.000  95% CI [-0.400, +0.400]  (n=30 vs 30)
grounded: multi-agent (ours) - single agent + RAG = +0.133  95% CI [-0.267, +0.533]  (n=30 vs 30)
grounded: multi-agent (ours) - single agent, no RAG = +0.467  95% CI [-0.033, +1.000]  (n=30 vs 30)
```
## bootstrap_ci final1 --metric correct_answer
```
correct_answer: multi-agent (ours) - multi-agent + IWF critic = -0.100  95% CI [-0.300, +0.000]  (n=30 vs 30)
correct_answer: multi-agent (ours) - single agent + RAG = +0.167  95% CI [-0.200, +0.533]  (n=30 vs 30)
correct_answer: multi-agent (ours) - single agent, no RAG = +0.367  95% CI [-0.033, +0.833]  (n=30 vs 30)
```
## bootstrap_ci final1 --metric distractor_quality
```
distractor_quality: multi-agent (ours) - multi-agent + IWF critic = -0.200  95% CI [-0.500, +0.033]  (n=30 vs 30)
distractor_quality: multi-agent (ours) - single agent + RAG = +0.100  95% CI [-0.233, +0.400]  (n=30 vs 30)
distractor_quality: multi-agent (ours) - single agent, no RAG = +0.200  95% CI [-0.133, +0.533]  (n=30 vs 30)
```
## bootstrap_ci final1 --metric clarity
```
clarity: multi-agent (ours) - multi-agent + IWF critic = +0.100  95% CI [-0.233, +0.400]  (n=30 vs 30)
clarity: multi-agent (ours) - single agent + RAG = +0.133  95% CI [-0.200, +0.433]  (n=30 vs 30)
clarity: multi-agent (ours) - single agent, no RAG = +0.333  95% CI [-0.067, +0.767]  (n=30 vs 30)
```
## bootstrap_ci final1 --metric bloom_match
```
bloom_match: multi-agent (ours) - multi-agent + IWF critic = +0.000  95% CI [-0.200, +0.233]  (n=30 vs 30)
bloom_match: multi-agent (ours) - single agent + RAG = -0.067  95% CI [-0.267, +0.133]  (n=30 vs 30)
bloom_match: multi-agent (ours) - single agent, no RAG = +0.667  95% CI [+0.300, +1.067]  (n=30 vs 30)
```
## rounds, trace_multi_iwf (final1)
```
| revision | attempts | judge mean | flaws per question |
|---|---|---|---|
| 0 | 32 | 4.84 | 0.44 |
| 1 | 9 | 4.60 | 0.67 |
| 2 | 6 | 4.70 | 0.67 |

revised questions: 9; fewer flaws at the end: 6; more flaws: 0
```
## rounds, trace_multi (final1)
```
| revision | attempts | judge mean | flaws per question |
|---|---|---|---|
| 0 | 33 | 4.88 | 0.55 |
| 1 | 1 | 3.00 | 0.00 |
| 2 | 1 | 4.80 | 0.00 |

revised questions: 1; fewer flaws at the end: 0; more flaws: 0
```

## Inline bootstrap, final1: multi-agent + IWF critic vs the single-agent systems
```
multi-agent + IWF critic - single agent + RAG | mean: +0.133  95% CI [-0.040, +0.340]
multi-agent + IWF critic - single agent + RAG | grounded: +0.133  95% CI [-0.267, +0.533]
multi-agent + IWF critic - single agent + RAG | correct_answer: +0.267  95% CI [+0.000, +0.600]
multi-agent + IWF critic - single agent + RAG | distractor_quality: +0.300  95% CI [+0.067, +0.567]
multi-agent + IWF critic - single agent, no RAG | mean: +0.447  95% CI [+0.207, +0.707]
multi-agent + IWF critic - single agent, no RAG | grounded: +0.467  95% CI [+0.000, +1.000]
multi-agent + IWF critic - single agent, no RAG | correct_answer: +0.467  95% CI [+0.133, +0.900]
multi-agent + IWF critic - single agent, no RAG | distractor_quality: +0.400  95% CI [+0.167, +0.633]
```

## Pooled: exp30 + exp30c + final1 (frozen evaluator)
```
multi-agent (ours) {'mean': 4.604, 'grounded': 4.9, 'correct_answer': 4.833, 'clarity': 4.578, 'distractor_quality': 3.933, 'bloom_match': 4.778, 'n': 90, 'pass': 93.333}
single agent + RAG {'mean': 4.56, 'grounded': 4.767, 'correct_answer': 4.744, 'clarity': 4.611, 'distractor_quality': 3.856, 'bloom_match': 4.822, 'n': 90, 'pass': 91.111}
single agent, no RAG {'mean': 4.402, 'grounded': 4.578, 'correct_answer': 4.689, 'clarity': 4.544, 'distractor_quality': 3.733, 'bloom_match': 4.467, 'n': 90, 'pass': 82.222}
multi-agent (ours) - single agent + RAG | mean: +0.044 [-0.087, +0.180]
multi-agent (ours) - single agent + RAG | grounded: +0.133 [-0.078, +0.367]
multi-agent (ours) - single agent + RAG | correct_answer: +0.089 [-0.133, +0.311]
multi-agent (ours) - single agent + RAG | clarity: -0.033 [-0.233, +0.167]
multi-agent (ours) - single agent + RAG | distractor_quality: +0.078 [-0.089, +0.244]
multi-agent (ours) - single agent + RAG | bloom_match: -0.044 [-0.178, +0.089]
multi-agent (ours) - single agent, no RAG | mean: +0.202 [+0.051, +0.360]
multi-agent (ours) - single agent, no RAG | grounded: +0.322 [+0.089, +0.578]
multi-agent (ours) - single agent, no RAG | correct_answer: +0.144 [-0.089, +0.378]
multi-agent (ours) - single agent, no RAG | clarity: +0.033 [-0.178, +0.244]
multi-agent (ours) - single agent, no RAG | distractor_quality: +0.200 [+0.044, +0.356]
multi-agent (ours) - single agent, no RAG | bloom_match: +0.311 [+0.111, +0.522]
single agent + RAG - single agent, no RAG | mean: +0.158 [-0.007, +0.322]
single agent + RAG - single agent, no RAG | grounded: +0.189 [-0.089, +0.467]
single agent + RAG - single agent, no RAG | correct_answer: +0.056 [-0.200, +0.300]
single agent + RAG - single agent, no RAG | clarity: +0.067 [-0.133, +0.267]
single agent + RAG - single agent, no RAG | distractor_quality: +0.122 [-0.044, +0.278]
single agent + RAG - single agent, no RAG | bloom_match: +0.356 [+0.167, +0.556]
```

## Critic ablation pooled: abl1 + abl2 + final1
```
multi-agent (ours) {'mean': 4.62, 'grounded': 4.899, 'correct_answer': 4.843, 'clarity': 4.652, 'distractor_quality': 3.899, 'bloom_match': 4.809, 'n': 89, 'pass': 93.258, 'flaws': 0.674, 'acceptable': 87.64}
multi-agent + IWF critic {'mean': 4.625, 'grounded': 4.932, 'correct_answer': 4.92, 'clarity': 4.591, 'distractor_quality': 3.943, 'bloom_match': 4.739, 'n': 88, 'pass': 94.318, 'flaws': 0.17, 'acceptable': 100.0}
multi-agent + IWF critic - multi-agent (ours) | mean: +0.005 [-0.090, +0.102]
multi-agent + IWF critic - multi-agent (ours) | grounded: +0.033 [-0.125, +0.191]
multi-agent + IWF critic - multi-agent (ours) | correct_answer: +0.078 [-0.081, +0.247]
multi-agent + IWF critic - multi-agent (ours) | clarity: -0.061 [-0.241, +0.120]
multi-agent + IWF critic - multi-agent (ours) | distractor_quality: +0.044 [-0.115, +0.203]
multi-agent + IWF critic - multi-agent (ours) | bloom_match: -0.070 [-0.207, +0.065]
flaws per question, critic - multi: -0.504 [-0.684, -0.335]
```
