| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls | tokens | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 30 | 30 | 4.42 | 4.63 | 4.67 | 3.93 | 4.63 | re6 un8 ap11 an5 | 15 | 0.8 | 68 | 163801 | 278 |
| multi-agent + IWF critic | 30 | 30 | 4.46 | 4.6 | 4.57 | 3.87 | 4.67 | re6 un8 ap10 an6 | 14 | 0.8 | 92 | 215046 | 372 |
| single agent + RAG | 30 | 30 | 4.33 | 4.5 | 4.43 | 3.87 | 4.6 | re6 un8 ap10 an6 | 14 | 0.8 | 30 | 85698 | 156 |
| single agent, no RAG | 30 | 30 | 4.35 | 4.37 | 4.53 | 3.73 | 4.73 | re6 un8 ap10 an6 | 14 | 0.77 | 1 | 7872 | 41 |
