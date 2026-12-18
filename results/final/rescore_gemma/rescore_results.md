| system | requested | delivered | mean_score | grounded | correct_answer | distractors | bloom_match | bloom_mix | topics | pass_rate | llm_calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) [final1] | 30 | 30 | 4.93 | 5.0 | 5.0 | 4.63 | 5.0 | re5 un8 ap12 an5 | 20 | 1.0 | 0 |
| single agent + RAG [final1] | 30 | 30 | 4.89 | 4.87 | 4.87 | 4.7 | 5.0 | re5 un7 ap11 an7 | 17 | 0.97 | 0 |
| single agent, no RAG [final1] | 30 | 30 | 4.76 | 4.8 | 4.8 | 4.4 | 4.83 | re5 un7 ap11 an7 | 17 | 0.9 | 0 |
| multi-agent + IWF critic [final1] | 30 | 30 | 4.93 | 5.0 | 5.0 | 4.67 | 5.0 | re5 un8 ap10 an7 | 19 | 1.0 | 0 |
| multi-agent (ours) [final2] | 30 | 30 | 4.95 | 5.0 | 5.0 | 4.8 | 5.0 | re6 un8 ap11 an5 | 15 | 1.0 | 0 |
| single agent + RAG [final2] | 30 | 30 | 4.91 | 4.97 | 4.83 | 4.8 | 5.0 | re6 un8 ap10 an6 | 14 | 0.93 | 0 |
| single agent, no RAG [final2] | 30 | 30 | 4.8 | 4.8 | 4.9 | 4.3 | 5.0 | re6 un8 ap10 an6 | 14 | 0.97 | 0 |
| multi-agent + IWF critic [final2] | 30 | 30 | 4.94 | 5.0 | 5.0 | 4.7 | 5.0 | re6 un8 ap10 an6 | 14 | 1.0 | 0 |
| multi-agent (ours) [pooled] | 60 | 60 | 4.94 | 5.0 | 5.0 | 4.72 | 5.0 | re11 un16 ap23 an10 | 34 | 1.0 | 0 |
| single agent + RAG [pooled] | 60 | 60 | 4.9 | 4.92 | 4.85 | 4.75 | 5.0 | re11 un15 ap21 an13 | 31 | 0.95 | 0 |
| single agent, no RAG [pooled] | 60 | 60 | 4.78 | 4.8 | 4.85 | 4.35 | 4.92 | re11 un15 ap21 an13 | 31 | 0.93 | 0 |
| multi-agent + IWF critic [pooled] | 60 | 60 | 4.94 | 5.0 | 5.0 | 4.68 | 5.0 | re11 un16 ap20 an13 | 32 | 1.0 | 0 |
