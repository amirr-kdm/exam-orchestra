| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) [exp30] | 30 | 30 | 4.65 | 5.0 | 4.83 | 3.97 | 4.87 | re4 un7 ap9 an10 | 18 | 0.97 | 0 |
| single agent + RAG [exp30] | 30 | 30 | 4.5 | 4.6 | 4.63 | 3.87 | 4.73 | re4 un7 ap9 an10 | 18 | 0.87 | 0 |
| single agent, no RAG [exp30] | 30 | 30 | 4.6 | 4.93 | 4.97 | 3.7 | 4.7 | re4 un7 ap9 an10 | 18 | 0.97 | 0 |
| multi-agent (ours) [exp30c] | 30 | 30 | 4.54 | 4.83 | 4.77 | 3.97 | 4.67 | re4 un10 ap8 an8 | 18 | 0.9 | 0 |
| single agent + RAG [exp30c] | 30 | 30 | 4.65 | 4.97 | 4.87 | 3.93 | 4.87 | re6 un9 ap8 an7 | 15 | 0.97 | 0 |
| single agent, no RAG [exp30c] | 30 | 30 | 4.39 | 4.4 | 4.57 | 3.83 | 4.57 | re6 un9 ap8 an7 | 15 | 0.8 | 0 |
| multi-agent (ours) [pooled] | 60 | 60 | 4.6 | 4.92 | 4.8 | 3.97 | 4.77 | re8 un17 ap17 an18 | 36 | 0.93 | 0 |
| single agent + RAG [pooled] | 60 | 60 | 4.58 | 4.78 | 4.75 | 3.9 | 4.8 | re10 un16 ap17 an17 | 33 | 0.92 | 0 |
| single agent, no RAG [pooled] | 60 | 60 | 4.5 | 4.67 | 4.77 | 3.77 | 4.63 | re10 un16 ap17 an17 | 33 | 0.88 | 0 |
