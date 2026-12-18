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
