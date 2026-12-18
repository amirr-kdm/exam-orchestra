"""Command line entry point.

  python -m exam_orchestra ingest  data/slides/robotics --out runs/robotics/chunks.json [--vision]
  python -m exam_orchestra generate runs/robotics/chunks.json --n 10 --out runs/robotics
  python -m exam_orchestra experiment runs/robotics/chunks.json --n 10 --out runs/robotics
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from . import prompts
from .agents import Generator, Judge, Planner, Reviser
from .baselines import single_agent, single_rag
from .config import load_settings
from .export import write_exam
from .graph import build_exam_graph
from .ingest import load_chunks, load_corpus, save_chunks
from .llm import LLM, Usage
from .retriever import build_retriever
from .schemas import Question


def cmd_ingest(a, s):
    files = sorted(p for p in Path(a.slides).iterdir() if p.suffix.lower() in (".pdf", ".txt", ".md"))
    describe = None
    if a.vision or s.vision.enabled:
        from .vision import make_describer
        cache = Path(a.out).with_name("figures_cache.json")
        describe = make_describer(LLM(s.llm).client, s.vision.model, cache)
        print(f"vision on: descriptions cached in {cache} (safe to stop and rerun)", flush=True)
    chunks = load_corpus(files, s.pipeline.chunk_chars, describe)
    save_chunks(chunks, a.out)
    figures = sum(c.text.count("[figure]") for c in chunks)
    print(f"{len(files)} files -> {len(chunks)} chunks ({figures} figure descriptions) -> {a.out}")
    if describe is not None:
        print(f"vision stats: {describe.stats}")


def build(s, chunks, llm):
    retr = build_retriever(chunks, s.embeddings.backend, llm.client, s.embeddings.model)
    by_id = {c.id: c for c in chunks}
    p = s.pipeline
    return (Planner(llm), Generator(llm, retr, p.top_k), Judge(llm, by_id, p.pass_threshold),
            Reviser(llm, retr, p.top_k), retr, by_id)


def run_multi(s, chunks, n, iwf_critic: bool = False, first_blueprint=None):
    llm = LLM(s.llm)
    planner, gen, judge, rev, _, _ = build(s, chunks, llm)
    g = build_exam_graph(chunks, planner, gen, judge, rev, s.pipeline.max_revisions,
                         iwf_critic=iwf_critic, first_blueprint=first_blueprint)
    t0 = time.perf_counter()
    out = g.invoke({"n_questions": n}, {"max_concurrency": s.pipeline.max_concurrency})
    return out["accepted"], llm.usage, time.perf_counter() - t0, out


def write_trace(state: dict, out_dir, name: str = "multi") -> None:
    """Save what happened to EVERY question, including rejected ones and crashes,
    so we can see why a question was dropped (judge feedback per attempt, or the error)."""
    rows = []
    for r in state.get("results", []):
        q = r.get("question")
        rows.append({"topic": r.get("topic") or (q.topic if q else None),
                     "status": "error" if "error" in r else ("accepted" if r["judgement"].passed else "rejected"),
                     "error": r.get("error"),
                     "final_stem": q.stem if q else None,
                     "attempts": r.get("history", [])})
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"trace_{name}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    counts = {k: sum(x["status"] == k for x in rows) for k in ("accepted", "rejected", "error")}
    print(f"trace: {counts} -> {out / f'trace_{name}.json'}", flush=True)


def cmd_generate(a, s):
    chunks = load_chunks(a.chunks)
    qs, usage, secs, state = run_multi(s, chunks, a.n)
    write_exam(qs, a.out, "exam_multi", {c.id: c for c in chunks})
    write_trace(state, a.out)
    print(f"{len(qs)} questions in {secs:.0f}s, {usage.calls} LLM calls, "
          f"{usage.truncated} replies hit max_tokens -> {a.out}")


def evaluate(s, chunks, questions, by_id):
    """Score every final question with ONE shared evaluator, so systems are compared fairly."""
    llm = LLM(s.llm)
    ev = Judge(llm, by_id, s.pipeline.pass_threshold, prompt=prompts.EVALUATOR)  # frozen rubric
    ev.role = "evaluator"
    retr = build_retriever(chunks, s.embeddings.backend, llm.client, s.embeddings.model)
    rows = []
    for q in questions:
        try:
            ctx = retr.search(f"{q.topic} {q.stem}", s.pipeline.top_k)
            try:
                j = ev.run(q, ctx)
            except Exception:  # one retry: a single timeout should not drop a question from the score
                j = ev.run(q, ctx)
            rows.append({"id": q.id, **j.scores.model_dump(), "mean": j.scores.mean, "passed": j.passed})
        except Exception as e:
            rows.append({"id": q.id, "error": str(e)})
    return rows


def summarize(name, n, questions, rows, usage: Usage, secs):
    ok = [r for r in rows if "error" not in r]
    avg = lambda k: round(sum(r[k] for r in ok) / len(ok), 2) if ok else 0  # noqa: E731
    return {"system": name, "requested": n, "delivered": len(questions),
            "mean_score": avg("mean"), "grounded": avg("grounded"), "correct_answer": avg("correct_answer"),
            "distractors": avg("distractor_quality"), "bloom_match": avg("bloom_match"),
            "bloom_mix": " ".join(f"{b[:2]}{sum(q.bloom == b for q in questions)}"
                                  for b in ("remember", "understand", "apply", "analyze")),
            "topics": len({q.topic for q in questions}),
            "pass_rate": round(sum(r["passed"] for r in ok) / len(ok), 2) if ok else 0,
            "topics": len({q.topic for q in questions}), "llm_calls": usage.calls,
            "tokens": usage.prompt_tokens + usage.completion_tokens, "seconds": round(secs)}


def cmd_experiment(a, s):
    """Generate with all three systems first, then score everything in one evaluation pass.
    Grouping by model avoids swapping two large models in and out of one GPU."""
    chunks = load_chunks(a.chunks)
    out = Path(a.out)
    by_id = {c.id: c for c in chunks}
    runs = []  # (name, questions, usage, seconds)

    qs, usage, secs, state = run_multi(s, chunks, a.n)
    write_exam(qs, out, "exam_multi", by_id)
    write_trace(state, out)
    runs.append(("multi-agent (ours)", qs, usage, secs))
    print(f"multi-agent: {len(qs)} questions, {usage.calls} calls, {secs:.0f}s", flush=True)
    blueprint = state.get("first_blueprint") or state["blueprint"]  # same plan for every system

    if getattr(a, "with_critic", False):
        qs, usage, secs, st2 = run_multi(s, chunks, a.n, iwf_critic=True, first_blueprint=blueprint)
        write_exam(qs, out, "exam_multi_iwf", by_id)
        write_trace(st2, out, "multi_iwf")
        runs.append(("multi-agent + IWF critic", qs, usage, secs))
        print(f"multi-agent + IWF critic: {len(qs)} questions, {usage.calls} calls, {secs:.0f}s", flush=True)

    llm = LLM(s.llm)
    _, gen, _, _, _, _ = build(s, chunks, llm)
    t0 = time.perf_counter()
    qs = single_rag(gen, blueprint)
    write_exam(qs, out, "exam_single_rag", by_id)
    runs.append(("single agent + RAG", qs, llm.usage, time.perf_counter() - t0))
    print(f"single+RAG: {len(qs)} questions", flush=True)

    llm = LLM(s.llm)
    t0 = time.perf_counter()
    try:
        qs = single_agent(llm, chunks, a.n, blueprint)
    except Exception as e:
        print("single agent failed:", e, flush=True)
        qs = []
    write_exam(qs, out, "exam_single", by_id)
    runs.append(("single agent, no RAG", qs, llm.usage, time.perf_counter() - t0))
    print(f"single no-RAG: {len(qs)} questions", flush=True)

    print(f"evaluating with {s.llm.model_for('evaluator')} ...", flush=True)
    results, scores = [], {}
    for name, qs, usage, secs in runs:
        rows = evaluate(s, chunks, qs, by_id)
        scores[name] = rows
        results.append(summarize(name, a.n, qs, rows, usage, secs))
        print(results[-1], flush=True)

    (out / "results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    (out / "scores.json").write_text(json.dumps(scores, indent=1), encoding="utf-8")
    cols = list(results[0])
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    md += ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in results]
    (out / "results.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


SYSTEMS = {"exam_multi": "multi-agent (ours)", "exam_single_rag": "single agent + RAG",
           "exam_single": "single agent, no RAG", "exam_multi_iwf": "multi-agent + IWF critic",
           "exam_single_rag_iwf": "single agent + RAG + IWF critic"}


def cmd_rescore(a, s):
    """Re-score saved exams from earlier runs with the CURRENT (frozen) evaluator rubric, so runs made
    with different judge versions can be compared, and pooled into one larger sample per system."""
    chunks = load_chunks(a.chunks)
    by_id = {c.id: c for c in chunks}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pooled: dict[str, list] = {}
    results, all_rows = [], {}
    for run in a.runs:
        for stem, name in SYSTEMS.items():
            f = Path(run) / f"{stem}.json"
            if not f.exists():
                continue
            qs = [Question.model_validate(x) for x in json.loads(f.read_text(encoding="utf-8"))]
            rows = evaluate(s, chunks, qs, by_id)
            all_rows[f"{Path(run).name}/{name}"] = rows
            pooled.setdefault(name, []).append((qs, rows))
            results.append(summarize(f"{name} [{Path(run).name}]", len(qs), qs, rows, Usage(), 0))
            print(results[-1], flush=True)
    for name, parts in pooled.items():  # all runs together = one bigger sample per system
        qs = [q for p, _ in parts for q in p]
        rows = [r for _, r in parts for r in r]
        results.append(summarize(f"{name} [pooled]", len(qs), qs, rows, Usage(), 0))
    (out / "rescore_results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    (out / "rescore_scores.json").write_text(json.dumps(all_rows, indent=1), encoding="utf-8")
    cols = [c for c in results[0] if c not in ("calls", "tokens", "seconds")]
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    md += ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in results]
    (out / "rescore_results.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


def write_results(results, out: Path, name: str = "results") -> None:
    cols = [c for c in results[0]]
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    md += ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in results]
    (out / f"{name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / f"{name}.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    print("\n".join(md))


def cmd_ablation(a, s):
    """Controlled ablation of the rule-based IWF critic: the multi-agent system with and without it,
    on the SAME round-1 blueprint, both scored by the frozen evaluator."""
    chunks = load_chunks(a.chunks)
    out = Path(a.out)
    by_id = {c.id: c for c in chunks}
    runs = []
    qs, usage, secs, state = run_multi(s, chunks, a.n)
    write_exam(qs, out, "exam_multi", by_id)
    write_trace(state, out, "multi")
    runs.append(("multi-agent (ours)", qs, usage, secs))
    print(f"multi-agent: {len(qs)} questions, {usage.calls} calls, {secs:.0f}s", flush=True)
    blueprint = state.get("first_blueprint") or state["blueprint"]
    qs, usage, secs, state = run_multi(s, chunks, a.n, iwf_critic=True, first_blueprint=blueprint)
    write_exam(qs, out, "exam_multi_iwf", by_id)
    write_trace(state, out, "multi_iwf")
    runs.append(("multi-agent + IWF critic", qs, usage, secs))
    print(f"multi-agent + IWF critic: {len(qs)} questions, {usage.calls} calls, {secs:.0f}s", flush=True)
    print(f"evaluating with {s.llm.model_for('evaluator')} ...", flush=True)
    results, scores = [], {}
    for name, qs, usage, secs in runs:
        rows = evaluate(s, chunks, qs, by_id)
        scores[name] = rows
        results.append(summarize(name, a.n, qs, rows, usage, secs))
        print(results[-1], flush=True)
    (out / "scores.json").write_text(json.dumps(scores, indent=1), encoding="utf-8")
    write_results(results, out)


def cmd_critic_single(a, s):
    """single agent + RAG + rule-based critic, on the blueprint of an earlier run (rebuilt from its single+RAG
    exam), scored by the frozen evaluator: compare with that run's single+RAG and multi-agent + critic."""
    from .baselines import blueprint_from_questions, single_rag_iwf
    chunks = load_chunks(a.chunks)
    out = Path(a.out)
    by_id = {c.id: c for c in chunks}
    base = [Question.model_validate(x) for x in
            json.loads((Path(a.like) / "exam_single_rag.json").read_text(encoding="utf-8"))]
    bp = blueprint_from_questions(base)
    llm = LLM(s.llm)
    _, gen, _, rev, _, _ = build(s, chunks, llm)
    t0 = time.perf_counter()
    qs, trace = single_rag_iwf(gen, rev, bp, s.pipeline.max_revisions)
    secs = time.perf_counter() - t0
    write_exam(qs, out, "exam_single_rag_iwf", by_id)
    (out / "trace_single_rag_iwf.json").write_text(json.dumps(trace, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"single+RAG+critic on the blueprint of {a.like}: {len(qs)} questions, {llm.usage.calls} calls, {secs:.0f}s", flush=True)
    print(f"evaluating with {s.llm.model_for('evaluator')} ...", flush=True)
    name = SYSTEMS["exam_single_rag_iwf"]
    rows = evaluate(s, chunks, qs, by_id)
    (out / "scores.json").write_text(json.dumps({name: rows}, indent=1), encoding="utf-8")
    write_results([summarize(name, sum(t.n_questions for t in bp.topics), qs, rows, llm.usage, secs)], out)


def cmd_pairwise(a, s):
    from .pairwise import run_pairwise
    run_pairwise(s, load_chunks(a.chunks), a.runs, Path(a.out), a.systems)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="exam_orchestra")
    ap.add_argument("--config", default="configs/default.yaml")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ingest"); p.add_argument("slides"); p.add_argument("--out", required=True); p.add_argument("--vision", action="store_true")
    for name in ("generate", "experiment"):
        p = sub.add_parser(name); p.add_argument("chunks"); p.add_argument("--n", type=int, default=10); p.add_argument("--out", required=True)
        if name == "experiment":
            p.add_argument("--with-critic", action="store_true", help="also run multi-agent + IWF critic (4 systems)")
    p = sub.add_parser("rescore"); p.add_argument("chunks"); p.add_argument("--runs", nargs="+", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("ablation"); p.add_argument("chunks"); p.add_argument("--n", type=int, default=30); p.add_argument("--out", required=True)
    p = sub.add_parser("critic-single"); p.add_argument("chunks"); p.add_argument("--like", required=True, help="earlier run whose blueprint to reuse"); p.add_argument("--out", required=True)
    p = sub.add_parser("pairwise"); p.add_argument("chunks"); p.add_argument("--runs", nargs="+", required=True); p.add_argument("--out", required=True)
    p.add_argument("--systems", nargs="+", default=["exam_multi", "exam_single_rag", "exam_single"])
    a = ap.parse_args(argv)
    s = load_settings(a.config)
    {"ingest": cmd_ingest, "generate": cmd_generate, "experiment": cmd_experiment, "rescore": cmd_rescore,
     "ablation": cmd_ablation, "pairwise": cmd_pairwise,
     "critic-single": cmd_critic_single}[a.cmd](a, s)


if __name__ == "__main__":
    main()
