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
