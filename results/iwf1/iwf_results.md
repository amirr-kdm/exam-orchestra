| system | n | mean flaws | acceptable (<2) % | all_or_none_of_the_above | absolute_terms | vague_terms | negative_stem | longest_option_correct | word_repeat | convergence | lost_sequence | duplicate_options | answer_in_stem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 60 | 0.92 | 73 | 0 | 35 | 2 | 0 | 5 | 27 | 20 | 3 | 0 | 0 |
| single agent + RAG | 60 | 0.80 | 80 | 0 | 28 | 2 | 5 | 0 | 27 | 18 | 0 | 0 | 0 |
| single agent, no RAG | 60 | 0.93 | 70 | 0 | 20 | 0 | 3 | 40 | 25 | 5 | 0 | 0 | 0 |

Flaw columns are % of questions with that flaw.

mean flaws: multi-agent (ours) - single agent + RAG = +0.12  95% CI [-0.20, +0.42]
mean flaws: multi-agent (ours) - single agent, no RAG = -0.02  95% CI [-0.35, +0.30]
