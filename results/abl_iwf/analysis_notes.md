# Ablation abl1+abl2 pooled (2026-12-18)

| system | n | mean | grounded | correct | distractors | clarity | Bloom | pass | IWF flaws/q | acceptable (<2) |
|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent | 59 | 4.62 | 4.92 | 4.81 | 3.92 | 4.64 | 4.81 | 93% | 0.85 | 81% |
| multi-agent + IWF critic | 58 | 4.61 | 4.97 | 4.88 | 3.88 | 4.60 | 4.71 | 93% | 0.22 | 98% |

Bootstrap 95% CI (multi - critic): mean +0.013 [-0.110,+0.133]; grounded -0.050 [-0.220,+0.070];
correct -0.066 [-0.302,+0.158]; distractor +0.036 [-0.169,+0.241]; clarity +0.041 [-0.180,+0.262];
bloom +0.107 [-0.065,+0.279]. IWF flaws +0.62 [+0.38,+0.88].

Critic fired: abl1 22 attempts / 16 questions; abl2 19 attempts / 13 questions.
On critic-revised accepted questions (n=28): distractor score first->final: same 21, up 5, down 2.
Rounds (critic, pooled): rev0 64 att 4.81 / 0.59 flaws; rev1 30 att 4.83 / 0.57; rev2 15 att 4.88 / 0.80; 21 of 30 revised ended with fewer flaws, 0 with more.
Rounds (no critic, pooled): rev0 63 / 4.81 / 0.76; rev1 4 / 4.70 / 1.25; rev2 1 / 3.80 / 0.00.

Limitation: trace attempts log stem + option_checks but not option texts, so original options of revised
questions cannot be shown verbatim; only the final options.
