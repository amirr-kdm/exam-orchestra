| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls | tokens | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 30 | 29 | 4.9 | 5.0 | 4.9 | 4.66 | 5.0 | re7 un9 ap7 an6 | 28 | 0.97 | 84 | 223542 | 1208 |
| multi-agent + IWF critic | 30 | 30 | 4.89 | 5.0 | 4.9 | 4.6 | 4.97 | re7 un9 ap9 an5 | 29 | 0.97 | 133 | 344545 | 1872 |
| single agent + RAG | 30 | 30 | 4.87 | 5.0 | 4.87 | 4.5 | 5.0 | re7 un9 ap8 an6 | 29 | 0.97 | 30 | 86516 | 403 |
| single agent, no RAG | 30 | 30 | 4.81 | 4.87 | 4.9 | 4.53 | 4.77 | re7 un9 ap8 an6 | 29 | 0.97 | 1 | 10175 | 168 |
