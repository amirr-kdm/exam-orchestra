| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls | tokens | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 30 | 30 | 4.62 | 4.87 | 4.9 | 3.87 | 4.8 | re5 un8 ap12 an5 | 20 | 0.93 | 72 | 168792 | 449 |
| multi-agent + IWF critic | 30 | 30 | 4.66 | 4.87 | 5.0 | 4.07 | 4.8 | re5 un8 ap10 an7 | 19 | 0.97 | 95 | 225760 | 388 |
| single agent + RAG | 30 | 30 | 4.53 | 4.73 | 4.73 | 3.77 | 4.87 | re5 un7 ap11 an7 | 17 | 0.9 | 30 | 87920 | 156 |
| single agent, no RAG | 30 | 30 | 4.21 | 4.4 | 4.53 | 3.67 | 4.13 | re5 un7 ap11 an7 | 17 | 0.7 | 1 | 7326 | 35 |
