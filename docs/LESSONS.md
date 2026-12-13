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
