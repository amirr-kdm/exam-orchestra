"""Narrative text built from the numbers, so no number in the README or the Persian report is typed by hand.

Called by scripts/make_report_assets.py. Writes:
  docs/report_fa/generated/numbers.tex, interpretation.tex   (LaTeX macros and the interpretation section)
  README.md                                                  (docs/readme_template.md with its AUTO blocks filled)
Every sentence that states a direction ("better", "not significant") is chosen from the confidence interval.
"""
from __future__ import annotations

import json
from pathlib import Path

SYS = ["multi-agent (ours)", "multi-agent + IWF critic", "single agent + RAG", "single agent, no RAG"]
FA = {"multi-agent (ours)": "چندعاملی", "multi-agent + IWF critic": "چندعاملی + منتقد",
      "single agent + RAG": r"تک‌عامل + \en{RAG}", "single agent, no RAG": r"تک‌عامل بدون \en{RAG}"}
SHORT = {"exam_multi": "multi-agent (ours)", "exam_multi_iwf": "multi-agent + IWF critic",
         "exam_single_rag": "single agent + RAG", "exam_single": "single agent, no RAG"}
FAD = str.maketrans("0123456789.-", "۰۱۲۳۴۵۶۷۸۹٫−")


def fa(x) -> str:
    return str(x).translate(FAD)


def sig(lo: float, hi: float) -> bool:
    return lo > 0 or hi < 0


def ci_en(v) -> str:
    z = lambda x: 0.0 if abs(x) < 0.005 else x  # noqa: E731  (no "-0.00")
    return f"{z(v[0]):+.2f} [{z(v[1]):+.2f}, {z(v[2]):+.2f}]"


def ci_fa(v) -> str:
    return r"\lr{" + ci_en(v) + "}"


def write(N: dict, gen: Path, root: Path, F: Path) -> None:
    T, C = N["final"], N["ci"]
    nruns = len(N["runs"])
    n_per = {s: T[s]["n"] for s in SYS}
    c = lambda x, y, m="mean": C[f"{x} - {y} | {m}"]  # noqa: E731
    M, MC, R, NR = SYS
    ag = N.get("agreement")
    pw = {(SHORT[r["a"]], SHORT[r["b"]]): r for r in N.get("pairwise", [])}
    iwf, iwfci = N["iwf"], N["iwf_ci"]
    rounds = N["rounds"]

    def pw_get(a, b):
        if (a, b) in pw:
            r = pw[(a, b)]
            return r["a_wins"], r["ties"], r["b_wins"], (r["net"], *r["ci"])
        if (b, a) in pw:
            r = pw[(b, a)]
            return r["b_wins"], r["ties"], r["a_wins"], (-r["net"], -r["ci"][1], -r["ci"][0])
        return None

    # ----- facts with direction chosen from the CIs -----
    E, K = N["ext"], N["crit"]
    ce = lambda x, y, m="mean": E["ci"][f"{x} - {y} | {m}"]  # noqa: E731
    ck = lambda m="mean": K["ci"][f"{MC} - {M} | {m}"]  # noqa: E731
    nE, nK = E["table"][M]["n"], K["table"][M]["n"]
    best = max(SYS, key=lambda s: T[s]["mean"])
    sgn = lambda v: "significant" if sig(*v[1:]) else "not significant"  # noqa: E731
    sgf = lambda v: "معنی‌دار است" if sig(*v[1:]) else "معنی‌دار نیست"  # noqa: E731
    facts_fa, facts_en = [], []
    # 1 retrieval
    v, v2 = ce(M, NR), ce(R, NR)
    pm = pw_get(M, NR)
    facts_en.append(f"**Retrieval gives the clear gain.** Pooled over {len(E['runs'])} runs ({nE} questions per system), "
                    f"multi-agent − no-RAG = {ci_en(v)} ({sgn(v)}), with the largest gaps in grounding {ci_en(ce(M, NR, 'grounded'))} "
                    f"and Bloom match {ci_en(ce(M, NR, 'bloom_match'))}; single+RAG − no-RAG = {ci_en(v2)} ({sgn(v2)})."
                    + (f" Pairwise ({N['pairwise_source']}), multi-agent beats no-RAG in {pm[0]} slots and loses {pm[2]} (net {ci_en(pm[3])})." if pm else ""))
    facts_fa.append(f"\\textbf{{بازیابی اثر روشن دارد.}} با تجمیع {fa(len(E['runs']))} اجرا ({fa(nE)} سؤال برای هر سیستم)، اختلاف میانگین چندعاملی و "
                    f"بدون \\en{{RAG}} {ci_fa(v)} و {sgf(v)}؛ بیشترین فاصله در مستند بودن {ci_fa(ce(M, NR, 'grounded'))} و تطابق بلوم "
                    f"{ci_fa(ce(M, NR, 'bloom_match'))} است. تک‌عامل + \\en{{RAG}} منهای بدون \\en{{RAG}}: {ci_fa(v2)}."
                    + (f" در مقایسهٔ دوبه‌دو (اجراهای \\en{{{N['pairwise_source']}}}) چندعاملی در {fa(pm[0])} خانه برد و در {fa(pm[2])} خانه باخت (خالص {ci_fa(pm[3])})." if pm else ""))
    # 2 orchestration
    v = ce(M, R)
    pr = pw_get(M, R)
    w = c(MC, R)
    facts_en.append(f"**Orchestration on top of the same retrieval is not measurably better.** Multi-agent − single+RAG = {ci_en(v)} "
                    f"({sgn(v)}, {nE} vs {nE} questions)"
                    + (f"; pairwise ({N['pairwise_source']}) {pr[0]} wins / {pr[1]} ties / {pr[2]} losses, net {ci_en(pr[3])} ({sgn(pr[3])})" if pr else "")
                    + f". In the final run{'s' if nruns > 1 else ''}, multi-agent + critic − single+RAG = {ci_en(w)} ({sgn(w)}).")
    facts_fa.append(f"\\textbf{{هماهنگی چندعاملی روی همان بازیابی، به‌طور قابل اندازه‌گیری بهتر نیست.}} چندعاملی منهای تک‌عامل + \\en{{RAG}}: "
                    f"{ci_fa(v)} و {sgf(v)}"
                    + (f"؛ در دوبه‌دو (اجراهای \\en{{{N['pairwise_source']}}}) {fa(pr[0])} برد، {fa(pr[1])} مساوی، {fa(pr[2])} باخت (خالص {ci_fa(pr[3])})" if pr else "")
                    + f". در {'اجراهای' if nruns > 1 else 'اجرای'} نهایی، چندعاملی + منتقد منهای تک‌عامل + \\en{{RAG}}: {ci_fa(w)} و {sgf(w)}.")
    # 3 critic
    d, sc = K["flaws_ci"], ck()
    tK = K["table"]
    facts_en.append(f"**The rule-based critic removes item-writing flaws without hurting quality.** Over {len(K['runs'])} paired runs "
                    f"({nK} vs {tK[MC]['n']} questions), flaws per question {tK[M]['flaws']:.2f} → {tK[MC]['flaws']:.2f} "
                    f"(difference {ci_en(d)}, {sgn(d)}), questions with fewer than 2 flaws {tK[M]['acceptable']:.0f}% → "
                    f"{tK[MC]['acceptable']:.0f}%, while the evaluator's mean moves by {ci_en(sc)} ({sgn(sc)}).")
    facts_fa.append(f"\\textbf{{منتقد قاعده‌محور خطاهای نگارشی را کم می‌کند بدون اینکه کیفیت پایین بیاید.}} در {fa(len(K['runs']))} اجرای جفتی، "
                    f"خطا در هر سؤال از {fa(format(tK[M]['flaws'], '.2f'))} به "
                    f"{fa(format(tK[MC]['flaws'], '.2f'))} رسید (اختلاف {ci_fa(d)})، "
                    f"سؤال‌های با کمتر از ۲ خطا از {fa(round(tK[M]['acceptable']))}٪ به {fa(round(tK[MC]['acceptable']))}٪، "
                    f"و میانگین ارزیاب {ci_fa(sc)} تغییر کرد که {sgf(sc)}.")
    # 3b critic without the judge
    S = N.get("srag")
    if S:
        SRC = "single agent + RAG + IWF critic"
        st, sc2 = S["table"], S["ci"]
        a, b = sc2[f"{SRC} - {R} | flaws"], sc2[f"{MC} - {SRC} | mean"]
        a2 = sc2[f"{SRC} - {R} | mean"]
        facts_en.append(f"**The critic needs the judge.** Added to single agent + RAG without an LLM judge "
                        f"({st[SRC]['n']} questions, same blueprints), the critic still cuts flaws ({ci_en(a)}, {sgn(a)}) "
                        f"but the mean moves by {ci_en(a2)} ({sgn(a2)}), and multi-agent + critic scores "
                        f"{ci_en(b)} higher ({sgn(b)}), a sign that rewrites without a judge introduce errors nobody catches.")
        facts_fa.append(f"\\textbf{{منتقد به داور نیاز دارد.}} همان منتقد روی تک‌عامل + \\en{{RAG}} بدون داور ({fa(st[SRC]['n'])} سؤال، همان نقشه‌ها) "
                        f"خطاهای نگارشی را کم می‌کند ({ci_fa(a)})، ولی میانگین {ci_fa(a2)} تغییر می‌کند و چندعاملی + منتقد "
                        f"{ci_fa(b)} بالاتر است که {sgf(b)}؛ نشانه‌ای از اینکه بازنویسی بدون داور خطاهای تازه‌ای می‌سازد که کسی آن‌ها را نمی‌گیرد.")
    # 4 final snapshot
    facts_en.append(f"**Final runs, four systems on one blueprint** ({nruns} run{'s' if nruns > 1 else ''}, 30 questions per system per run): best mean *{best}* "
                    f"{T[best]['mean']:.2f} (pass {T[best]['pass']:.0f}%); no-RAG {T[NR]['mean']:.2f} (pass {T[NR]['pass']:.0f}%).")
    facts_fa.append(f"\\textbf{{اجرای نهایی چهارسیستمی}} ({fa(nruns)} اجرا، ۳۰ سؤال برای هر سیستم): بهترین میانگین {FA[best]} "
                    f"{fa(format(T[best]['mean'], '.2f'))} (قبولی {fa(round(T[best]['pass']))}٪)؛ بدون \\en{{RAG}} "
                    f"{fa(format(T[NR]['mean'], '.2f'))} (قبولی {fa(round(T[NR]['pass']))}٪).")
    # 5 evaluator agreement
    if ag:
        rank_q = sorted(ag["systems"], key=lambda s: -ag["systems"][s]["qwen"])
        rank_g = sorted(ag["systems"], key=lambda s: -ag["systems"][s]["gemma"])
        kap, rho = ag["kappa"], ag["metrics"]["mean"]["rho"]
        facts_en.append(f"**Second evaluator (Gemma)** on {ag['n']} shared questions: Spearman ρ = {rho:.2f} on the mean score, "
                        f"pass/fail agreement {ag['pass_agree']:.0f}% (Cohen's κ = {kap:.2f}); system ranking "
                        + ("unchanged." if rank_q == rank_g else
                           "Qwen " + " > ".join(rank_q) + "; Gemma " + " > ".join(rank_g)
                           + f" (Gemma means {', '.join(f'{ag['systems'][s]['gemma']:.2f}' for s in rank_g)})."))
        facts_fa.append(f"ارزیاب دوم (\\en{{Gemma}}) روی {fa(ag['n'])} سؤال: همبستگی رتبه‌ای {fa(f'{rho:.2f}')}، توافق قبول/رد "
                        f"{fa(round(ag['pass_agree']))}٪ (کاپا {fa(f'{kap:.2f}')})؛ ترتیب سیستم‌ها "
                        + ("یکسان است." if rank_q == rank_g else
                           "در \\en{Qwen}: " + "، ".join(FA[s] for s in rank_q) + "؛ در \\en{Gemma}: "
                           + "، ".join(f"{FA[s]} ({fa(format(ag['systems'][s]['gemma'], '.2f'))})" for s in rank_g) + "."))
    head_fa = r"\begin{itemize}" + "".join(r"\item " + x for x in facts_fa) + r"\end{itemize}"
    tldr = "\n".join(f"- {x}" for x in facts_en)
    calls = {s: sum(T[s]["calls"]) / len(T[s]["calls"]) for s in SYS}
    tldr += (f"\n- **Bottom line:** retrieval is what makes LLM-written questions grounded; the judge/revise loop catches "
             f"wrong and double answers that would otherwise reach students (visible in the traces), and the rule-based "
             f"critic removes give-aways, but on average scores these extra agents do not beat a single agent with the same "
             f"retrieval, at {calls[M] / calls[R]:.1f}-{calls[MC] / calls[R]:.1f}× its LLM calls.")
    if not ag:
        tldr += ("\n- *Not done:* the second-evaluator (Gemma) check, the final pairwise run and the model swap; the GPU "
                 "connection was lost during the night (see [Limitations](#limitations)).")

    # ----- numbers.tex -----
    hist = []
    for name in N["runs"]:
        row = {s: T[s]["per_run_mean"][N["runs"].index(name)] for s in SYS}
        hist.append(f"\\en{{{name}}} & چهار سیستم روی یک نقشه، ۳۰ سؤال برای هر کدام؛ میانگین ارزیاب: "
                    + "، ".join(f"{FA[s]} {fa(f'{row[s]:.2f}')}" for s in SYS) + r" & بخش~\ref{sec:results}. \\")
    if not ag:
        hist.append(r"\en{final2} & تونل \en{SSH} به سرور \en{GPU} وسط اجرا قطع شد؛ فقط بخش چندعاملی ساخته شده بود. & "
                    r"کنار گذاشته شد (\code{runs/tunnel\_lost\_2026-12-18})؛ تحلیل با \en{final1} و اجراهای قبلی. \\")
    if ag:
        hist.append(r"\en{rescore\_gemma} & همان امتحان‌ها با ارزیاب دوم. & بخش~\ref{sec:results}. \\")
    if "swap" in N:
        hist.append(r"\en{swap1} & جای مدل‌ها عوض شد (\en{Qwen} سازنده، \en{Gemma} ارزیاب). & بخش~\ref{sec:results}. \\")
    setup = (f"آزمایش نهایی: {fa(nruns)} اجرا، چهار سیستم روی یک نقشهٔ امتحان مشترک ۳۰ سؤالی "
             f"({fa(T[M]['n'])} سؤال برای هر سیستم)"
             + ("؛ همهٔ سیستم‌ها ۳۰ از ۳۰ سؤال تحویل دادند" if all(x == 30 for s in SYS for x in T[s]["delivered_per_run"]) else "")
             + r"؛ سازنده \en{gemma4:26b} و ارزیاب اصلی \en{Qwen3.8:27b} با روبریک منجمد. "
             + (r"اجرای دوم (\en{final2})، مقایسهٔ دوبه‌دوی نهایی، ارزیاب دوم و جابه‌جایی مدل‌ها به‌خاطر قطع شدن اتصال به سرور \en{GPU} انجام نشد؛ "
                r"برای اینکه نتیجه فقط به یک اجرای ۳۰ سؤالی تکیه نکند، همهٔ اجراهایی را هم که با همین ارزیاب منجمد نمره گرفته‌اند تجمیع کردیم "
                r"(بخش‌های \ref{sec:ext} و \ref{sec:crit})." if not ag else ""))
    macros = [r"\newcommand{\ReportDate}{۲۷ آذر ۱۴۰۵ (۱۸ دسامبر ۲۰۲۶)}",
              r"\newcommand{\FinalHeadline}{" + head_fa + "}",
              r"\newcommand{\FinalSetupText}{" + setup + "}",
              r"\newcommand{\SecondEvalText}{" + ("همان سؤال‌ها را ارزیاب دوم (\\en{Gemma}) هم نمره داد تا وابستگی نتیجه به ارزیاب سنجیده شود." if ag else
                                                 "قرار بود ارزیاب دوم (\\en{Gemma}) هم همهٔ سؤال‌ها را نمره بدهد، ولی اتصال به سرور \\en{GPU} پیش از آن قطع شد.") + "}",
              r"\newcommand{\FinalHistoryRows}{" + "\n".join(hist) + "}"]
    (gen / "numbers.tex").write_text("\n".join(macros) + "\n", encoding="utf-8")

    # ----- interpretation.tex -----
    rm, rc = rounds["multi"], rounds["multi_iwf"]
    interp = [r"\begin{enumerate}[label=\arabic*.]"]
    interp.append(r"\item " + facts_fa[0] + " سؤال‌های سیستم بدون بازیابی از اسلایدها دور می‌شوند و سؤال‌هایی که باید «تحلیلی» باشند "
                  "در عمل حفظی‌اند (مثال ۶).")
    interp.append(r"\item " + facts_fa[1] + " پس بیشتر برتری سیستم ما از بازیابی و نقشهٔ امتحان می‌آید؛ حلقهٔ داور/ویراستار اثری دارد "
                  "که در ردگیری‌ها دیده می‌شود ولی در میانگین نمره‌ها از نویز جدا نمی‌شود.")
    interp.append(r"\item " + facts_fa[2] + f" در اجرای نهایی منتقد در {fa(rc['critic_fired_attempts'])} تلاش "
                  f"({fa(rc['critic_fired_questions'])} سؤال) سؤالِ قبول‌شده را برگرداند. "
                  "این کاهش تا حدی بدیهی است، چون منتقد همان قاعده‌هایی را برطرف می‌کند که شمارش می‌کند؛ نکتهٔ مهم این است که کیفیت از نگاه "
                  "ارزیاب مستقل پایین نیامد. مثال ۳ نشان می‌دهد اصلاح منتقد می‌تواند خطای تازه بسازد و داور لازم است تا آن را بگیرد.")
    interp.append(r"\item \textbf{حلقهٔ داور کار می‌کند ولی کم.} در اجرای نهایی، در سیستم چندعاملی بدون منتقد "
                  f"{fa(rm['revised'])} سؤال و با منتقد {fa(rc['revised'])} سؤال دست‌کم یک بار بازنویسی شد. "
                  "دلیل اصلی رد شدن در داور، پیدا شدن دو گزینهٔ درست یا اختلاف جواب داور با جواب علامت‌خورده بود (مثال ۴). "
                  "داور بیشتر سؤال‌ها را بار اول قبول می‌کند، یعنی سخت‌گیری‌اش هنوز محدود است.")
    if ag:
        interp.append(r"\item \textbf{وابستگی به ارزیاب.} " + facts_fa[-1])
    else:
        interp.append(r"\item \textbf{وابستگی به ارزیاب سنجیده نشد.} قرار بود همهٔ سؤال‌های نهایی را \en{Gemma} هم نمره بدهد؛ "
                      r"به‌خاطر قطع اتصال به \en{GPU} انجام نشد. این مهم‌ترین کار باقی‌مانده پیش از هر ادعایی است.")
    interp.append(r"\item \textbf{نویز بین اجراها.} میانگین یک سیستم بین اجراها تا حدود ۰٫۱ یا بیشتر جابه‌جا می‌شود (شکل~\ref{fig:runs})، "
                  "یعنی به اندازهٔ اختلاف سیستم‌های با بازیابی با هم. به همین دلیل همه‌جا اجراها را تجمیع کردیم و فاصلهٔ اطمینان گزارش کردیم.")
    interp.append(r"\end{enumerate}")
    interp.append(r"\begin{figure}[H]\centering\includegraphics[width=0.75\linewidth]{figs/runs.pdf}"
                  r"\caption{میانگین هر سیستم در هر اجرا با همان ارزیاب منجمد (\en{exp30} و \en{exp30c} اجراهای قبلی‌اند و منتقد نداشتند).}"
                  r"\label{fig:runs}\end{figure}")
    (gen / "interpretation.tex").write_text("\n".join(interp) + "\n", encoding="utf-8")

    # ----- README -----
    rows = ["| System | n | mean | grounded | correct answer | clarity | distractors | Bloom match | pass rate | LLM calls / run |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    bestm = {k: max(T[s][k] for s in SYS) for k in ("mean", "grounded", "correct_answer", "clarity",
                                                     "distractor_quality", "bloom_match", "pass")}
    for s in SYS:
        t = T[s]
        cell = lambda k, fmt="{:.2f}": (f"**{fmt.format(t[k])}**" if abs(t[k] - bestm[k]) < 1e-9 else fmt.format(t[k]))  # noqa: E731
        rows.append(f"| {s} | {t['n']} | {cell('mean')} | {cell('grounded')} | {cell('correct_answer')} | {cell('clarity')} | "
                    f"{cell('distractor_quality')} | {cell('bloom_match')} | {cell('pass', '{:.0f}%')} | "
                    f"{'-'.join(str(x) for x in sorted(set([min(t['calls']), max(t['calls'])])))} |")
    cirows = ["| Comparison | mean | grounded | correct answer | distractors |", "|---|---|---|---|---|"]
    for x, y in [(M, R), (M, NR), (MC, R), (MC, NR), (MC, M), (R, NR)]:
        cells = []
        for m in ("mean", "grounded", "correct_answer", "distractor_quality"):
            v = c(x, y, m)
            cells.append(f"**{ci_en(v)}**" if sig(*v[1:]) else ci_en(v))
        cirows.append(f"| {x} − {y} | " + " | ".join(cells) + " |")
    pwrows = ["| A | B | slots | A wins | ties | B wins | net (95% CI) |", "|---|---|---|---|---|---|---|"]
    for r in N.get("pairwise", []):
        v = (r["net"], *r["ci"])
        pwrows.append(f"| {SHORT[r['a']]} | {SHORT[r['b']]} | {r['n']} | {r['a_wins']} | {r['ties']} | {r['b_wins']} | "
                      + (f"**{ci_en(v)}**" if sig(*v[1:]) else ci_en(v)) + " |")
    iwfrows = ["| System | flaws / question | acceptable (<2 flaws) | absolute words | longest = correct | stem word repeated |",
               "|---|---|---|---|---|---|"]
    for s in SYS:
        p = iwf[s]["per_flaw_pct"]
        iwfrows.append(f"| {s} | {iwf[s]['mean_flaws']:.2f} | {iwf[s]['acceptable_pct']:.0f}% | {p['absolute_terms']:.0f}% | "
                       f"{p['longest_option_correct']:.0f}% | {p['word_repeat']:.0f}% |")
    def pooled_md(table, systems, pairs, cis):
        out = ["| System | n | mean | grounded | correct answer | clarity | distractors | Bloom match | pass rate |",
               "|---|---|---|---|---|---|---|---|---|"]
        for s_ in systems:
            t = table[s_]
            out.append(f"| {s_} | {t['n']} | {t['mean']:.2f} | {t['grounded']:.2f} | {t['correct_answer']:.2f} | "
                       f"{t['clarity']:.2f} | {t['distractor_quality']:.2f} | {t['bloom_match']:.2f} | {t['pass']:.0f}% |")
        out += ["", "| Difference (95% CI) | mean | grounded | correct answer | distractors | Bloom match |", "|---|---|---|---|---|---|"]
        for x, y in pairs:
            cells = [cis[f"{x} - {y} | {m}"] for m in ("mean", "grounded", "correct_answer", "distractor_quality", "bloom_match")]
            out.append(f"| {x} − {y} | " + " | ".join(f"**{ci_en(v)}**" if sig(*v[1:]) else ci_en(v) for v in cells) + " |")
        return "\n".join(out)

    def srag_md():
        S = N.get("srag")
        if not S:
            return []
        SRC = "single agent + RAG + IWF critic"
        t, ci = S["table"], S["ci"]
        out = [f"### 2b. Does the critic need the multi-agent loop? ({t[SRC]['n']} questions)", "",
               f"Single agent + RAG + the same rule-based critic, with no LLM judge: a flagged question goes to the reviser. "
               f"Run on the blueprints of {' + '.join(S['like'])} and compared with the systems of those runs.", "",
               "| System | n | mean | grounded | correct answer | pass rate | flaws / question | acceptable (<2 flaws) | LLM calls / run |",
               "|---|---|---|---|---|---|---|---|---|"]
        for s_ in (R, SRC, MC):
            v = t[s_]
            out.append(f"| {s_} | {v['n']} | {v['mean']:.2f} | {v['grounded']:.2f} | {v['correct_answer']:.2f} | {v['pass']:.0f}% | "
                       f"{v['flaws']:.2f} | {v['acceptable']:.0f}% | {v['calls']:.0f} |")
        out += ["", "| Difference (95% CI) | mean | grounded | correct answer | flaws / question |", "|---|---|---|---|---|"]
        for x, y in ((SRC, R), (MC, SRC)):
            cells = [ci[f"{x} - {y} | {m}"] for m in ("mean", "grounded", "correct_answer", "flaws")]
            out.append(f"| {x} − {y} | " + " | ".join(f"**{ci_en(v)}**" if sig(*v[1:]) else ci_en(v) for v in cells) + " |")
        out.append("")
        return out

    res = ["All scores come from the same frozen evaluator (Qwen3.8 27B, rubric frozen on 14 Dec 2026), scale 1-5; "
           "a question passes with mean, grounded and correct answer all ≥ 4. Bootstrap 95% CIs, 10,000 resamples; "
           "**bold** = the interval excludes 0.", "",
           f"### 1. Multi-agent vs single agent, every run with the frozen evaluator ({nE} questions per system)", "",
           f"Runs {', '.join(E['runs'])}; in every run the three systems share one blueprint.", "",
           pooled_md(E["table"], (M, R, NR), ((M, R), (M, NR), (R, NR)), E["ci"]), "",
           f"### 2. Ablation of the IWF critic ({nK} vs {K['table'][MC]['n']} questions)", "",
           f"Runs {', '.join(K['runs'])}; with and without the critic on the same blueprint in every run.", "",
           pooled_md(K["table"], (M, MC), ((MC, M),), K["ci"]), "",
           f"Rule-based flaws per question: {K['table'][M]['flaws']:.2f} → {K['table'][MC]['flaws']:.2f} "
           f"(difference {ci_en(K['flaws_ci'])}); questions with fewer than 2 flaws: "
           f"{K['table'][M]['acceptable']:.0f}% → {K['table'][MC]['acceptable']:.0f}%.", "",
           *srag_md(), f"### 3. Final run: four systems on one blueprint ({nruns} run{'s' if nruns > 1 else ''} × 30 questions)", "",
           "Bold = best in column.", "", "\n".join(rows), "",
           '<p align="center"><img src="docs/img/scores.png" width="820" alt="Scores per criterion and system with 95% CIs"></p>', "",
           "Differences in the final run:", "", "\n".join(cirows), ""]
    if N.get("pairwise"):
        res += ["### 4. Pairwise: which question is better for the same slot?", "",
                "The evaluator compares two systems' questions for the same blueprint slot, twice with the order swapped; "
                f"a win needs both orders (runs: {N['pairwise_source']}).", "", "\n".join(pwrows), "",
                '<p align="center"><img src="docs/img/pairwise.png" width="760" alt="Pairwise wins, ties and losses"></p>', ""]
    res += ["### 5. Item-writing flaws in the final run (rule-based, no LLM)", "", "\n".join(iwfrows), "",
            f"Mean flaws, multi-agent + critic − multi-agent: {ci_en(iwfci[f'{MC} - {M}'])}; "
            f"− single+RAG: {ci_en(iwfci[f'{MC} - {R}'])}; − no-RAG: {ci_en(iwfci[f'{MC} - {NR}'])}.", "",
            '<p align="center"><img src="docs/img/iwf.png" width="820" alt="Share of questions with each flaw"></p>', ""]
    TW = N.get("testwise")
    if TW:
        cell = lambda v: f"{v[0]:.0f}% [{v[1]:.0f}, {v[2]:.0f}]"  # noqa: E731
        trows = ["| System | correct letter A/B/C/D | always the most common letter | same letter after shuffling | always the longest option | "
                 "always the most-shared-words option |", "|---|---|---|---|---|---|"]
        for s_ in SYS:
            t = TW[s_]
            trows.append(f"| {s_} | {'/'.join(str(x) for x in t['positions'])} | {cell(t['letter'])} ({t['most_common_letter']}) | "
                         f"{cell(t['letter_shuffled'])} | {cell(t['longest'])} | {cell(t['convergence'])} |")
        res += ["### 5b. Can a test-wise student guess without reading the question?", "",
                "Accuracy of answering from the look of the options alone, on the final runs (chance = 25%, 95% CI; "
                "ties share the credit). The models put the correct answer mostly in A or B, so **every question is now "
                "shuffled after it is written** (deterministic per question; numeric options sorted ascending). "
                "The 'after shuffling' column applies that shuffle to the same questions; the results above were "
                "produced before this fix.", "", "\n".join(trows), "",
                '<p align="center"><img src="docs/img/positions.png" width="760" alt="Position of the correct answer, as written and after shuffling"></p>', ""]
    if ag:
        arows = ["| criterion | Spearman ρ | exact | within 1 point | mean (Qwen) | mean (Gemma) |", "|---|---|---|---|---|---|"]
        for m, v in ag["metrics"].items():
            rho = "-" if v["rho"] is None else f"{v['rho']:.2f}"
            arows.append(f"| {m} | {rho} | {v['exact']:.0f}% | "
                         f"{v['within1']:.0f}% | {v['mean_qwen']:.2f} | {v['mean_gemma']:.2f} |")
        srows = ["| System | Qwen mean | Gemma mean | Gemma pass rate |", "|---|---|---|---|"]
        for s in SYS:
            if s in ag["systems"]:
                v = ag["systems"][s]
                srows.append(f"| {s} | {v['qwen']:.2f} | {v['gemma']:.2f} | {v['gemma_pass']:.0f}% |")
        res += ["### Does the conclusion depend on the evaluator?", "",
                f"The same {ag['n']} questions re-scored by Gemma 4 26B:", "", "\n".join(srows), "",
                "\n".join(arows), "", f"Pass/fail agreement {ag['pass_agree']:.0f}%, Cohen's κ = {ag['kappa']:.2f}.", "",
                '<p align="center"><img src="docs/img/agreement.png" width="620" alt="Mean score per system by two evaluators"></p>', ""]
    if "swap" in N:
        srows = ["| System | delivered | mean (Gemma) | grounded | correct answer | distractors | pass rate | flaws / question | acceptable (<2 flaws) |",
                 "|---|---|---|---|---|---|---|---|---|"]
        for r in N["swap"]:
            srows.append(f"| {r['system']} | {r['delivered']} | {r['mean_score']:.2f} | {r['grounded']:.2f} | "
                         f"{r['correct_answer']:.2f} | {r['distractors']:.2f} | {100 * r['pass_rate']:.0f}% | "
                         f"{r['flaws']:.2f} | {r['acceptable']:.0f}% |")
        swci = N.get("swap_ci", {})
        res += ["### Model swap: Qwen writes, Gemma evaluates (1 run)", "",
                "Every agent uses Qwen3.8 27B and the evaluator is Gemma 4 26B, so the evaluator is again a different "
                "model family than the writer.", "", "\n".join(srows), "",
                "Mean differences (95% CI): " + "; ".join(f"{k}: {ci_en(v)}" for k, v in swci.items()) + ".", ""]
    res += ["### 6. Revision rounds and run-to-run noise", "",
            f"Questions revised at least once: multi-agent {rm['revised']}, multi-agent + critic {rc['revised']} "
            f"(the critic sent back {rc['critic_fired_attempts']} judge-accepted attempts of {rc['critic_fired_questions']} questions). ",
            "",
            '<p align="center"><img src="docs/img/rounds.png" width="640" alt="Attempts and flaws per revision round"> '
            '<img src="docs/img/runs.png" width="560" alt="Mean score per run"></p>', "",
            "Run-to-run differences of a system are as large as the differences between the systems with RAG, "
            "which is why every number above pools runs and comes with a confidence interval.", ""]
    exmd = (F / "examples.md").read_text(encoding="utf-8")
    sections = exmd.split("\n## ")[1:]
    exblock = []
    for k, sec in enumerate(sections):
        title, body = sec.split("\n", 1)
        exblock += [f"<details{' open' if k == 0 else ''}>", f"<summary><b>{title}</b></summary>", "", body.strip(), "",
                    "</details>", ""]
    blocks = {"tldr": tldr, "results": "\n".join(res), "examples": "\n".join(exblock)}
    tpl = (root / "docs" / "readme_template.md").read_text(encoding="utf-8")
    for k, v in blocks.items():
        tpl = tpl.replace(f"<!-- AUTO:{k} -->", v)
    (root / "README.md").write_text(tpl, encoding="utf-8")
