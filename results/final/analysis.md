# Analysis (final experiment), generated 2026-12-18T11:33:45Z

Final runs: final1 and final2 (4 systems x 30 questions each, one shared blueprint per run). Main evaluator Qwen3.8:27b (frozen rubric); second evaluator gemma4:26b.

## IWF, final1 + final2
```
| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 60 | 0.53 | 92 | 0 | 15 | 2 | 0 | 3 | 23 | 10 | 0 | 0 | 0 |
| single agent + RAG | 60 | 0.63 | 87 | 0 | 13 | 0 | 3 | 3 | 33 | 10 | 0 | 0 | 0 |
| single agent, no RAG | 60 | 0.60 | 82 | 0 | 15 | 0 | 0 | 23 | 20 | 2 | 0 | 0 | 0 |
| multi-agent + IWF critic | 60 | 0.18 | 98 | 0 | 2 | 0 | 0 | 3 | 2 | 12 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - single agent + RAG = -0.10  95% CI [-0.35, +0.15]
mean flaws: multi-agent (ours) - single agent, no RAG = -0.07  95% CI [-0.35, +0.20]
mean flaws: multi-agent (ours) - multi-agent + IWF critic = +0.35  95% CI [+0.15, +0.55]

```

## bootstrap_ci final1 + final2 --metric mean
```
mean: multi-agent (ours) - multi-agent + IWF critic = -0.040  95% CI [-0.223, +0.130]  (n=60 vs 60)
mean: multi-agent (ours) - single agent + RAG = +0.090  95% CI [-0.123, +0.307]  (n=60 vs 60)
mean: multi-agent (ours) - single agent, no RAG = +0.237  95% CI [+0.007, +0.460]  (n=60 vs 60)
```

## bootstrap_ci final1 + final2 --metric grounded
```
grounded: multi-agent (ours) - multi-agent + IWF critic = +0.017  95% CI [-0.283, +0.317]  (n=60 vs 60)
grounded: multi-agent (ours) - single agent + RAG = +0.133  95% CI [-0.200, +0.483]  (n=60 vs 60)
grounded: multi-agent (ours) - single agent, no RAG = +0.367  95% CI [-0.017, +0.750]  (n=60 vs 60)
```

## bootstrap_ci final1 + final2 --metric correct_answer
```
correct_answer: multi-agent (ours) - multi-agent + IWF critic = +0.000  95% CI [-0.283, +0.283]  (n=60 vs 60)
correct_answer: multi-agent (ours) - single agent + RAG = +0.200  95% CI [-0.133, +0.550]  (n=60 vs 60)
correct_answer: multi-agent (ours) - single agent, no RAG = +0.250  95% CI [-0.083, +0.583]  (n=60 vs 60)
```

## bootstrap_ci final1 + final2 --metric distractor_quality
```
distractor_quality: multi-agent (ours) - multi-agent + IWF critic = -0.067  95% CI [-0.283, +0.133]  (n=60 vs 60)
distractor_quality: multi-agent (ours) - single agent + RAG = +0.083  95% CI [-0.133, +0.300]  (n=60 vs 60)
distractor_quality: multi-agent (ours) - single agent, no RAG = +0.200  95% CI [-0.017, +0.400]  (n=60 vs 60)
```

## bootstrap_ci final1 + final2 --metric clarity
```
clarity: multi-agent (ours) - multi-agent + IWF critic = -0.133  95% CI [-0.417, +0.133]  (n=60 vs 60)
clarity: multi-agent (ours) - single agent + RAG = +0.050  95% CI [-0.267, +0.367]  (n=60 vs 60)
clarity: multi-agent (ours) - single agent, no RAG = +0.083  95% CI [-0.233, +0.400]  (n=60 vs 60)
```

## bootstrap_ci final1 + final2 --metric bloom_match
```
bloom_match: multi-agent (ours) - multi-agent + IWF critic = -0.017  95% CI [-0.217, +0.183]  (n=60 vs 60)
bloom_match: multi-agent (ours) - single agent + RAG = -0.017  95% CI [-0.217, +0.183]  (n=60 vs 60)
bloom_match: multi-agent (ours) - single agent, no RAG = +0.283  95% CI [+0.017, +0.550]  (n=60 vs 60)
```

## rounds, trace_multi_iwf (final1 + final2)
```
| revision | attempts | judge mean | flaws per question |
|---|---|---|---|
| 0 | 62 | 4.86 | 0.47 |
| 1 | 20 | 4.66 | 0.60 |
| 2 | 11 | 4.82 | 0.73 |

revised questions: 20; fewer flaws at the end: 14; more flaws: 0
```

## rounds, trace_multi (final1 + final2)
```
| revision | attempts | judge mean | flaws per question |
|---|---|---|---|
| 0 | 64 | 4.89 | 0.52 |
| 1 | 2 | 3.60 | 0.50 |
| 2 | 2 | 4.50 | 0.50 |

revised questions: 2; fewer flaws at the end: 0; more flaws: 0
```

## Pairwise, final1 + final2
| A | B | slots | A wins | ties | B wins | win - loss rate (95% CI) |
|---|---|---|---|---|---|---|
| multi-agent + IWF critic | single agent + RAG | 58 | 11 | 41 | 6 | +0.09 [-0.05, +0.22] |
| multi-agent + IWF critic | multi-agent (ours) | 56 | 10 | 36 | 10 | +0.00 [-0.16, +0.16] |
| single agent + RAG | multi-agent (ours) | 56 | 8 | 40 | 8 | +0.00 [-0.14, +0.14] |

A system wins a slot only if it wins with both orders; otherwise tie.

## Evaluator agreement: Qwen (final runs) vs Gemma (rescore_gemma)
```
questions scored by both: 240

| metric | Spearman rho | exact | within 1 | mean A | mean B |
|---|---|---|---|---|---|
| grounded | 0.49 | 87% | 91% | 4.62 | 4.93 |
| correct_answer | 0.36 | 88% | 91% | 4.67 | 4.92 |
| clarity | 0.12 | 62% | 89% | 4.45 | 4.98 |
| distractor_quality | 0.31 | 32% | 91% | 3.85 | 4.62 |
| bloom_match | 0.26 | 75% | 94% | 4.65 | 4.98 |
| mean | 0.27 | 16% | 89% | 4.45 | 4.89 |

pass/fail agreement: 85%, Cohen's kappa = 0.22

| system | mean (A) | mean (B) |
|---|---|---|
| multi-agent (ours) | 4.52 | 4.94 |
| multi-agent + IWF critic | 4.56 | 4.94 |
| single agent + RAG | 4.43 | 4.90 |
| single agent, no RAG | 4.28 | 4.78 |
```

## Pooled: exp30 + exp30c + final1 + final2 (frozen evaluator)
```
multi-agent (ours) {'mean': 4.558, 'grounded': 4.833, 'correct_answer': 4.792, 'clarity': 4.492, 'distractor_quality': 3.933, 'bloom_match': 4.742, 'n': 120, 'pass': 90.0}
single agent + RAG {'mean': 4.503, 'grounded': 4.7, 'correct_answer': 4.667, 'clarity': 4.525, 'distractor_quality': 3.858, 'bloom_match': 4.767, 'n': 120, 'pass': 88.333}
single agent, no RAG {'mean': 4.39, 'grounded': 4.525, 'correct_answer': 4.65, 'clarity': 4.508, 'distractor_quality': 3.733, 'bloom_match': 4.533, 'n': 120, 'pass': 80.833}
multi-agent (ours) - single agent + RAG | mean: +0.055 [-0.082, +0.195]
multi-agent (ours) - single agent + RAG | grounded: +0.133 [-0.067, +0.350]
multi-agent (ours) - single agent + RAG | correct_answer: +0.125 [-0.092, +0.358]
multi-agent (ours) - single agent + RAG | clarity: -0.033 [-0.233, +0.167]
multi-agent (ours) - single agent + RAG | distractor_quality: +0.075 [-0.075, +0.217]
multi-agent (ours) - single agent + RAG | bloom_match: -0.025 [-0.158, +0.108]
multi-agent (ours) - single agent, no RAG | mean: +0.168 [+0.025, +0.315]
multi-agent (ours) - single agent, no RAG | grounded: +0.308 [+0.083, +0.542]
multi-agent (ours) - single agent, no RAG | correct_answer: +0.142 [-0.075, +0.358]
multi-agent (ours) - single agent, no RAG | clarity: -0.017 [-0.217, +0.183]
multi-agent (ours) - single agent, no RAG | distractor_quality: +0.200 [+0.058, +0.333]
multi-agent (ours) - single agent, no RAG | bloom_match: +0.208 [+0.033, +0.392]
single agent + RAG - single agent, no RAG | mean: +0.113 [-0.042, +0.272]
single agent + RAG - single agent, no RAG | grounded: +0.175 [-0.092, +0.442]
single agent + RAG - single agent, no RAG | correct_answer: +0.017 [-0.225, +0.258]
single agent + RAG - single agent, no RAG | clarity: +0.017 [-0.175, +0.208]
single agent + RAG - single agent, no RAG | distractor_quality: +0.125 [-0.008, +0.267]
single agent + RAG - single agent, no RAG | bloom_match: +0.233 [+0.067, +0.417]
```

## Critic ablation pooled: abl1 + abl2 + final1 + final2
```
multi-agent (ours) {'mean': 4.57, 'grounded': 4.832, 'correct_answer': 4.798, 'clarity': 4.546, 'distractor_quality': 3.908, 'bloom_match': 4.765, 'n': 119, 'pass': 89.916, 'flaws': 0.622, 'acceptable': 88.235}
multi-agent + IWF critic {'mean': 4.583, 'grounded': 4.847, 'correct_answer': 4.831, 'clarity': 4.593, 'distractor_quality': 3.924, 'bloom_match': 4.72, 'n': 118, 'pass': 90.678, 'flaws': 0.178, 'acceptable': 99.153}
multi-agent + IWF critic - multi-agent (ours) | mean: +0.013 [-0.096, +0.126]
multi-agent + IWF critic - multi-agent (ours) | grounded: +0.016 [-0.154, +0.184]
multi-agent + IWF critic - multi-agent (ours) | correct_answer: +0.032 [-0.153, +0.209]
multi-agent + IWF critic - multi-agent (ours) | clarity: +0.047 [-0.130, +0.232]
multi-agent + IWF critic - multi-agent (ours) | distractor_quality: +0.016 [-0.127, +0.160]
multi-agent + IWF critic - multi-agent (ours) | bloom_match: -0.044 [-0.179, +0.083]
flaws per question, critic - multi: -0.444 [-0.596, -0.292]
```

## Model swap (swap1): Qwen writes, Gemma evaluates
| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls | tokens | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 30 | 29 | 4.9 | 5.0 | 4.9 | 4.66 | 5.0 | re7 un9 ap7 an6 | 28 | 0.97 | 84 | 223542 | 1208 |
| multi-agent + IWF critic | 30 | 30 | 4.89 | 5.0 | 4.9 | 4.6 | 4.97 | re7 un9 ap9 an5 | 29 | 0.97 | 133 | 344545 | 1872 |
| single agent + RAG | 30 | 30 | 4.87 | 5.0 | 4.87 | 4.5 | 5.0 | re7 un9 ap8 an6 | 29 | 0.97 | 30 | 86516 | 403 |
| single agent, no RAG | 30 | 30 | 4.81 | 4.87 | 4.9 | 4.53 | 4.77 | re7 un9 ap8 an6 | 29 | 0.97 | 1 | 10175 | 168 |
```
| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 29 | 0.97 | 69 | 0 | 17 | 3 | 7 | 0 | 45 | 24 | 0 | 0 | 0 |
| single agent + RAG | 30 | 1.17 | 60 | 0 | 17 | 7 | 3 | 10 | 57 | 23 | 0 | 0 | 0 |
| single agent, no RAG | 30 | 1.63 | 50 | 0 | 27 | 0 | 0 | 47 | 63 | 27 | 0 | 0 | 0 |
| multi-agent + IWF critic | 30 | 0.60 | 83 | 0 | 3 | 3 | 3 | 0 | 27 | 23 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - single agent + RAG = -0.20  95% CI [-0.61, +0.21]
mean flaws: multi-agent (ours) - single agent, no RAG = -0.67  95% CI [-1.15, -0.20]
mean flaws: multi-agent (ours) - multi-agent + IWF critic = +0.37  95% CI [-0.07, +0.77]

```

## Single agent + RAG + IWF critic (srag_iwf1, srag_iwf2) on the blueprints of final1, final2
| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls | tokens | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single agent + RAG + IWF critic | 30 | 30 | 4.37 | 4.43 | 4.37 | 3.77 | 4.83 | re5 un7 ap11 an7 | 17 | 0.8 | 45 | 128122 | 236 |
| single agent + RAG + IWF critic | 30 | 30 | 4.29 | 4.47 | 4.57 | 3.67 | 4.6 | re6 un8 ap10 an6 | 14 | 0.8 | 52 | 152245 | 501 |

```
single agent + RAG {'n': 60, 'mean': 4.43, 'grounded': 4.617, 'correct_answer': 4.583, 'pass': 85.0, 'flaws': 0.633, 'acceptable': 86.667, 'calls': 30.0}
single agent + RAG + IWF critic {'n': 60, 'mean': 4.333, 'grounded': 4.45, 'correct_answer': 4.467, 'pass': 80.0, 'flaws': 0.3, 'acceptable': 98.333, 'calls': 48.5}
multi-agent + IWF critic {'n': 60, 'mean': 4.56, 'grounded': 4.733, 'correct_answer': 4.783, 'pass': 88.333, 'flaws': 0.183, 'acceptable': 98.333, 'calls': 93.5}
single agent + RAG + IWF critic - single agent + RAG | mean: -0.097 [-0.357, +0.157]
single agent + RAG + IWF critic - single agent + RAG | grounded: -0.167 [-0.583, +0.250]
single agent + RAG + IWF critic - single agent + RAG | correct_answer: -0.117 [-0.533, +0.300]
single agent + RAG + IWF critic - single agent + RAG | flaws: -0.333 [-0.567, -0.117]
multi-agent + IWF critic - single agent + RAG + IWF critic | mean: +0.227 [+0.007, +0.467]
multi-agent + IWF critic - single agent + RAG + IWF critic | grounded: +0.283 [-0.100, +0.700]
multi-agent + IWF critic - single agent + RAG + IWF critic | correct_answer: +0.317 [-0.033, +0.683]
multi-agent + IWF critic - single agent + RAG + IWF critic | flaws: -0.117 [-0.283, +0.050]
```
