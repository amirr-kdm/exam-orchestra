| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 60 | 0.72 | 83 | 0 | 15 | 2 | 0 | 5 | 27 | 20 | 3 | 0 | 0 |
| single agent + RAG | 60 | 0.67 | 85 | 0 | 15 | 2 | 5 | 0 | 27 | 18 | 0 | 0 | 0 |
| single agent, no RAG | 60 | 0.87 | 72 | 0 | 13 | 0 | 3 | 40 | 25 | 5 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - single agent + RAG = +0.05  95% CI [-0.22, +0.32]
mean flaws: multi-agent (ours) - single agent, no RAG = -0.15  95% CI [-0.47, +0.15]
