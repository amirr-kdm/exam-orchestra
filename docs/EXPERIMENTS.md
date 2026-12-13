# Experiment log

Course: "Principles of Robot Design" slides (4 PDFs, 919 pages -> 298 chunks, 358 picture slides
described by a vision model). Generator/judge: `gemma4:26b`. Independent evaluator: `Qwen3.8:27b`.
All runs on one RTX 3090 (24 GB) via Ollama.

## Run 1: exp15 (15 questions per system), 13 Dec 2026

| system | delivered | mean | grounded | correct answer | distractors | Bloom match | pass rate | LLM calls | seconds |
|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 15 | 4.44 | 4.64 | 4.57 | 3.86 | 4.79 | 86% | 40 | 157 |
| single agent + RAG | 15 | 4.43 | 4.47 | 4.60 | 3.73 | 4.80 | 80% | 16 | 76 |
| single agent, no RAG | 15 | 4.72 | 4.80 | 4.87 | 4.00 | 5.00 | 93% | 1 | 20 |

**The simplest baseline "won", and the comparison was not fair.** What we found when reading the questions:

1. **Difficulty confound.** The no-RAG baseline chose its own Bloom levels and wrote only easy questions
   (9 remember, 6 understand, 0 apply/analyze); the multi-agent exam had 6 apply and 3 analyze questions.
   Easy recall questions score high on every rubric item, and "Bloom match" was judged against the level the
   baseline had picked for itself, so it got a perfect 5.00.
2. **Near-duplicates in our system.** The planner put 4-5 questions on some topics; three questions asked the
   same "12 equations, 6 unknowns" fact in different words. Deduplication only caught identical text.
   The multi-agent exam covered 6 topics, the no-RAG one 13.
3. **Lenient judges.** The in-loop Gemma judge accepted 16/16; the Qwen evaluator gave ~4.8 to almost
   everything and almost always 4 for distractors, so 1-2 weak questions move the averages more than
   the systems do. With 15 questions, a 0.01 gap (multi vs single+RAG) is noise.

**Lesson:** an LLM-judged comparison is only meaningful when every system is asked for the same
topics at the same Bloom levels. Otherwise the baseline that writes easier questions looks best.

**Changes for the next run (commit d007d8f):** all three systems share the planner's round-1 blueprint
(same topics and Bloom levels; the no-RAG baseline is scored against the requested level); at most
2 questions per topic; paraphrase-aware deduplication (word overlap of stem + answer); stricter rubric
anchors (5 = flawless); the results table reports Bloom mix and topic count; n raised to 30.

## Earlier pipeline bugs found by small 5-question tests

| test | problem | fix |
|---|---|---|
| v1 | all questions from one slide deck; repeated questions; "Chunk 12" in explanations | planner overview samples every file; sibling questions get distinct sub-points; student-facing explanation rules |
| v2 | one request hung >10 min | cap reply length, turn off hidden "thinking", no silent client retries |
| v3 | 2/5 delivered: model copied the JSON schema back; LaTeX backslashes broke JSON | server-side structured output; show a shape example instead of the raw schema; general escape repair |
| v4 | a wrong marked answer passed the judge | judge must solve the question first; disagreement caps correct_answer at 2 |
| v5 | 5/5 delivered, all answers correct against the slides | - |
