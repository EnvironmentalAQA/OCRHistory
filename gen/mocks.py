"""Assemble mock papers from the bank to the structure bank/conf.py describes (conf.mock_layout).

A layout is a list of questions; each question offers `k` alternatives (EITHER (a) OR (b) ..., or "answer TWO of three")
drawn from bank questions of one kind on a set of topics.  Questions are combined into one printed question whose parts
are the alternatives, as the boards print them.  Least-used questions first; reproducible (seeded)."""
import random
from collections import Counter
from dataclasses import replace
from bank.topics import BY_SLUG, PAPERS
from bank import conf as C
from gen.model import Q


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"]


def take(pool, k, rng, used, distinct=True):
    cands = pool[:]
    rng.shuffle(cands)
    cands.sort(key=lambda q: used[q.id] + rng.random() * 0.6)
    out, seen = [], set()
    for q in cands:
        if distinct and q.topic in seen and len({c.topic for c in cands}) >= k:
            continue
        out.append(q)
        seen.add(q.topic)
        if len(out) == k:
            break
    return out if len(out) == k else None


def combine(qid, parts, title, intro=""):
    main = Counter(q.topic for q in parts).most_common(1)[0][0]
    ps = []
    if parts[0].intro and not any(q.intro for q in parts[1:]):     # one stimulus: keep it as the question's own intro (it may run over pages)
        intro = (intro + "<br><br>" if intro else "") + parts[0].intro
        parts = [replace(parts[0], intro="")] + list(parts[1:])
    for q in parts:
        for j, p in enumerate(q.parts):
            t = p.text
            if j == 0 and q.intro:
                t = q.intro + "<br><br>" + t
            ps.append(replace(p, text=t))
    return Q(qid, main, ps, also=sorted({q.topic for q in parts} - {main}), title=title, intro=intro, kind=parts[0].kind)


def assemble(paper, n, questions, used, option=None, seed=0):
    L = C.mock_layout(paper, option, n)
    rng = random.Random(L.get("seed", 1000 * paper) + n + seed)
    qs, sections, ok, why = [], [], True, ""
    for e in L["plan"]:
        if e.get("head"):
            sections.append((e["head"], len(qs)))
        kinds = e["kind"] if isinstance(e["kind"], (list, tuple)) else [e["kind"]]
        if e.get("pair"):                        # one printed question = a fixed sequence of parts, each its own kind (OCR Y2: (a) 10 + (b) 20)
            parts = []
            for kd in kinds:
                cands = [q for q in questions if q.kind == kd and q.topic in e["topics"] and q not in parts]
                got = take(cands, 1, rng, used)
                if not got:
                    parts = None
                    break
                parts += got
        else:
            cands = [q for q in questions if q.kind in kinds and q.topic in e["topics"]]
            parts = take(cands, e.get("k", 2), rng, used, distinct=e.get("distinct", True))
        if not parts:
            ok, why = False, f"{e['qid']}: not enough {'/'.join(kinds)} questions"
            continue
        for q in parts:
            used[q.id] += 1
        cq = combine(f"{L['id']}-{e['qid']}", parts, e.get("title", ""))
        if e.get("pair"):
            cq.parts = [replace(p) for p in cq.parts]
        qs.append(cq)
    printed = sum(q.marks for q in qs)
    d = round(sum(q.d * q.marks for q in qs) / (printed or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    out = {k: L.get(k) for k in ("id", "title", "sub", "code", "long", "label", "setname", "total", "minutes", "time", "footer")}
    out.update({"paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "marks": L["total"] if ok else 0, "printed": printed,
                "sections": sections, "option": option, "d": max(1, min(5, d)), "topics": topics, "ok": ok, "why": why})
    return out
