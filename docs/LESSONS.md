# Challenges and lessons (running log)

Everything we ran into while building and testing exam-orchestra, so it can be reused in the README,
a paper, or an interview. Newest at the bottom of each section.

## Evaluation / research
- **Uncontrolled difficulty makes the simplest baseline "win".** In exp15 the one-call no-RAG baseline
  picked its own Bloom levels, wrote only remember/understand questions, and scored highest (4.72 vs 4.44).
  Fix: every system gets the same blueprint (topics + Bloom levels) and is scored against the requested level.
- **LLM judges are lenient.** The in-loop Gemma judge accepted 16/16; the Qwen evaluator gave ~4.8 to almost
  everything. Needed explicit score anchors ("5 = flawless", "typical distractors get 3-4").
- **Self-preference bias.** The final evaluator is a different model family (Qwen) than the generator (Gemma).
- **Small samples are noisy.** With 15 questions, one or two bad questions move the mean more than the system
  does; use 30+ per system, repeat runs, and add human evaluation before claiming a difference.
- **A judge that only reads must also solve.** A wrong marked answer passed until the judge had to write its
  own solution and answer first (structured output, field order) and was overruled on disagreement.
- **Duplicates hide behind rewording.** Exact-text dedup missed three paraphrases of one fact; word-overlap
  (Jaccard on stem + answer) and max 2 questions per topic fixed it.

## LLM engineering
- **Hidden "thinking" eats the token budget.** Gemma's reasoning consumed max_tokens, giving empty vision
  descriptions (80/81 pages) and later a request that hung >10 min. Turn thinking off, cap max_tokens,
  short timeout, no silent client retries.
- **Showing the raw JSON schema invites copying it.** The model returned the schema itself ("description": ...)
  instead of an answer. Use server-side structured output + a filled-in shape example.
- **LaTeX inside JSON breaks parsing.** `\text` becomes TAB+"ext", `\mathbb` is an invalid escape.
  Repair backslashes that are LaTeX commands or not valid JSON escapes before parsing.
- **Models mistype ids and invent file names.** Map evidence ids to the closest id the model was shown;
  build the citation (file, page range) from data, not from the model's text.
- **Explanations must not name option letters**: Moodle shuffles options, so "option C" becomes wrong.
- **Case-sensitive model names** in Ollama (`Qwen3.8:27b`).

## Data / RAG
- **Slides are hard to retrieve from.** Many are pictures; 358 picture slides needed a vision model.
  PDF extraction lost word spacing (pypdf), fixed with pypdfium2; boilerplate, page numbers, formula debris,
  image credits and garbled Persian lines had to be filtered.
- **Keyword search misses synonyms** ("intrinsic matrix" vs "calibration matrix"); hybrid BM25 + embeddings
  (reciprocal rank fusion) found 8/8 vs BM25's 5/8 on our probe set.
- **The planner only saw the first deck** because its overview took the first N chunks; sample every file.

## Infrastructure
- One 24 GB GPU fits one big model: generate with all systems first, then evaluate in one pass (fewer swaps).
- Long jobs must be resumable: per-page cache for vision (an 84-minute run once saved nothing).
- Code on the laptop, model on the lab server through an SSH tunnel (port 11435 -> 11434).
- Test with a 5-question run before every long run: each small run found a real bug cheaply.

## Judge loop (exp30 finding)
- **The in-loop judge did nothing.** In exp30 the Gemma judge accepted 30/30 on the first try (0 revisions)
  and agreed with every marked answer, including "Which transform keeps parallel lines parallel? -> Affine"
  where similarity and rigid transforms are also correct. The independent Qwen evaluator caught it.
  So the measured gain came from RAG + planning, not from judge/revise.
- Fix (next run): the judge must check every option on its own (true / false / unsupported) before solving
  and scoring; if not exactly one option, the marked one, is true, correct_answer is capped at 2 and the
  question goes to the reviser with the reason.
- **Bug in the first version of that fix (exp30b).** The per-option checks were a list with a free-text
  "option" field, and the code took its first letter. The model sometimes wrote the option's text instead of
  its letter ("as the ..." -> "A"; "The ..." -> "T"), so correct questions were failed, "fixed" by unchanged
  rewrites, and the evaluator (same Judge class) also penalised baseline questions wrongly
  (single+RAG dropped from 87% to 70% pass). exp30b numbers are therefore not trusted.
  Fix: fixed keys A/B/C/D with an enum verdict (true | false | unsupported) and an enum own_answer, enforced
  by structured output; every verdict and reason is saved in the trace.
- **Lesson:** never parse meaning out of free text the model writes when a schema field can force it
  (enums, fixed keys). And read the trace of "caught" errors before believing a score improvement.
- **Open caveat:** the evaluator uses the same rubric as the in-loop judge, so the multi-agent system is
  partly optimised toward the evaluator's criteria; human evaluation is needed to confirm gains.
- **exp30c (valid run, bug fixed):** multi 4.49/87%, single+RAG 4.53/80%, no-RAG 4.34/73%. Run-to-run noise
  (~0.1-0.15 on the same code) is as large as the gaps between systems: averages from one run of 30 questions
  cannot rank the systems. Stable signals over runs: multi-agent is best grounded (4.97), covers more topics
  (18 vs 15), and has fewer questions with a wrong/double answer (3 vs 5 for single+RAG).
- **Judge loop: 3 real catches, 3 false rejections, 2 misses.** Caught: a wrong marked answer (fixed), a
  two-answer question (fixed), an answer not in the slides (fixed). False rejections: the judge marked all 4
  options "true" because each was a true sentence from the slides, even though only one answered the question.
  The per-option question was ambiguous. Fix: ask "is this option a correct ANSWER to the question as asked?".
- **Methodology note:** the in-loop judge and the evaluator share one prompt, so every judge change also changes
  the evaluator and makes runs incomparable. Next step: freeze a separate evaluator prompt.
- **Fixed (14 Dec):** the evaluator now has its own frozen prompt (prompts.EVALUATOR); the in-loop judge can keep
  changing. New `rescore` command re-scores saved exams from earlier runs with the frozen evaluator, so runs made
  with different judge versions become comparable and can be pooled (e.g. exp30 + exp30c = 60 questions/system).

## Rescore with the frozen evaluator (14 Dec, runs/rescore1)
exp30 + exp30c pooled, 60 questions per system, all scored by Qwen with the same frozen rubric:

| system | mean | grounded | correct answer | distractors | Bloom | pass |
|---|---|---|---|---|---|---|
| multi-agent | 4.60 | 4.92 | 4.80 | 3.97 | 4.77 | 93% |
| single + RAG | 4.58 | 4.78 | 4.75 | 3.90 | 4.80 | 92% |
| single, no RAG | 4.50 | 4.67 | 4.77 | 3.77 | 4.63 | 88% |

Bootstrap 95% CI of the difference (10,000 resamples): multi vs single+RAG mean +0.02 [-0.14, +0.19];
multi vs no-RAG mean +0.10 [-0.07, +0.28], grounded +0.25 [0.00, +0.53] (the only borderline effect).

- **Honest conclusion:** with 60 questions per system and an LLM evaluator, the multi-agent system is not
  measurably better than a single agent with the same RAG and the same blueprint. The ranking flips between
  runs (exp30: multi first; exp30c: single+RAG first). Most of the measurable gain over a no-RAG baseline comes
  from retrieval (grounding), not from multi-agent orchestration.
- **Ceiling effect:** scores sit at 4.5-5 out of 5, so the evaluator cannot separate good from very good
  questions; only distractor quality (~3.8-4.0) has room. A harder or human evaluation is needed.
- What the orchestration demonstrably adds (from traces, not averages): topic coverage control, catching wrong
  or double answers before output, and per-question evidence/trace for auditing.

## Rule-based item-writing flaws + blind human-eval form (16-17 Dec)
Idea from related work (Calgary ASEE 2026: 19-item IWF rubric; Wang et al. SIGCSE 2025: expert rating form).
`exam_orchestra/iwf.py` counts 10 objective flaws without an LLM; `scripts/iwf_report.py` pools runs;
`scripts/human_eval.py` makes a blind, shuffled Excel form (30 questions, 10 per system) and scores filled forms.

- **Two parallel versions.** A second local version of the same task was started on the Mac while the pushed one
  was written; `git pull` was blocked by untracked files with the same names. Nothing was deleted: the local
  version was moved to exam-orchestra-local-notes/iwf_parallel_2026-12-17/. Both versions agreed: no significant
  difference in flaws between systems, but the exact ranking changed with the rule thresholds.
  Lesson: rule-based metrics are sensitive to thresholds; report the rules and treat small rank changes as noise.
- **False alarms in "duplicate options".** First version ignored numbers and short tokens ('1 units' = '2 units');
  second version compared bags of words ([4,8] = [8,4], 'EM faster than sound' = 'sound faster than EM').
  All 15 flagged questions were checked by hand: all false alarms, they were deliberate distractors.
  Fix: only options identical after normalisation count. Lesson: hand-check every flagged example before
  trusting a new automatic metric.
- **Excel drop-downs split on commas**, so 'Yes, as is' became two choices. Fix: no commas in choices (asserted).
- **Blinding:** explanations and slide citations are hidden in the form, because the no-RAG baseline has none and
  would be recognised; the target Bloom level is hidden so raters classify it themselves.

## Overnight run (18 Dec)
- **A long unattended run needs an unattended connection.** The SSH tunnel to the GPU server dropped in the middle
  of the night and needs a password to reopen, so four hours of planned GPU work were lost. Next time: key-based
  auth with `autossh` (or run the jobs on the server itself in `tmux`), and a health check that pauses the queue
  instead of letting every following job fail in seconds.
- **Make every reported number reproducible.** Tables, figures, the README results and the Persian report are now
  generated from the result files (`scripts/make_report_assets.py`), and `scripts/check_numbers.py` recomputes the
  key numbers independently and compares them with the README and the report. No number is typed by hand.
- **Persian LaTeX: decimals.** With `\setdigitfont`, xepersian reversed decimal numbers (4.62 printed as 62.4).
  Write numbers with Persian digits and the Persian decimal separator (۴٫۶۲) and do not set a digit font.
- **The critic can introduce errors.** In final1 the reviser, asked only to remove the word "only", turned a
  distractor into a second correct answer; the judge caught it in the next round. A rule-based critic is only
  safe inside a loop that still has a judge.

- **A dropped connection should pause a run, not end it.** Losing the tunnel cost the whole second final run once.
  The client now resends the same request when the server comes back. A tunnel can also die *silently* (the ssh process
  lives, requests hang): treat a timeout as a drop only if a quick health probe also fails, otherwise a slow reply
  would wait forever. On the client side, `ssh -o ServerAliveInterval=15 -o ServerAliveCountMax=3` makes a dead link
  exit instead of hang.
- **One random stream shared by several CIs makes them depend on the file.** Reseed per comparison.
- **A fixer needs a checker.** The rule-based critic alone (no LLM judge) removes the flaws it counts, but its rewrites
  lowered quality enough that the full loop scored significantly higher: every automatic rewrite needs a check after it.
- **Look at the exam the way a student would.** Rubric scores and flaw rules all missed that the correct answer was
  almost always A or B; a user who had seen AI-made exams spotted it. Count answer positions and run simple
  "test-wise" guessing strategies on every new generator.
