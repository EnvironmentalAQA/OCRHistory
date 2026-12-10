"""Whole pages of the site (topic index, past papers, mocks, technique, specification, quick-fire, search, builder).
Everything subject-specific comes from bank/conf.py and bank/topics.py, so the same file serves every site."""
from bank.topics import TOPICS, SECTIONS, PAPERS
from bank import conf as C
from .site import page, hero, esc, fmt, diff, ppills, question_html, mcq_html, series_name, SERIES_ORDER, DL, DG, PAPER_NAME, _doc

__all__ = ["index_page", "past_page", "mocks_page", "mock_page", "technique_page", "spec_page", "practice_page", "search_page", "builder_page"]


def _count_pills(counts):
    return (f'<span class="pill">{counts["q"]} practice questions</span><span class="pill">{counts["m"]} quick checks</span>'
            f'<span class="pill">{counts["past"]} real {C.BOARD} questions</span>' + (f'<span class="pill">{counts["old"]} old-spec questions</span>' if counts.get("old") else "")
            + f'<span class="pill">{counts["mocks"]} mock papers</span>')


def index_page(counts, per_topic):
    hero_ = f'<section class="hero"><div class="wrap"><h1>{esc(C.TITLE)}</h1><p>{C.INDEX_HERO}</p>{_count_pills(counts)}</div></section>'
    cards = []
    for p, info in PAPERS.items():
        cards.append(f'<div class="card"><span class="ppill p{p}">{esc(info["name"])}</span><h3 style="margin-top:6px">{esc(info["code"])} · {esc(info["long"])}</h3>'
                     f'<p>{info["marks"]} marks · {info["time"]}<br><span class="small">{esc(info["layout"])}</span></p><a class="btn sm" href="mocks.html#p{p}">Mock papers</a> '
                     f'<a class="btn ghost sm" href="past.html#p{p}">Past papers</a></div>')
    body = f'<div class="grid g3">{"".join(cards)}</div>'
    body += f'<p class="note" style="margin-top:10px">{C.INDEX_NOTE}</p>'
    body += ('<div class="note" style="margin-top:16px"><b>Difficulty ratings</b>: ' + " · ".join(f"{diff(d)} ≈ {DG[d]}" for d in range(1, 6)) +
             f'. Practice questions are rated when written; real {C.BOARD} questions are rated from the examiners\' reports and the demand of the question.</div>')
    if getattr(C, "INDEX_JUMP", False):
        groups = []
        for sec in SECTIONS:
            if sec["group"] not in groups:
                groups.append(sec["group"])
        body += '<div class="card" style="margin-top:14px"><b>Jump to:</b> ' + " · ".join(
            f'<a href="#g{i}">{esc(g)}</a>' for i, g in enumerate(groups)) + "</div>"
        body += '<div class="card" style="margin-top:8px;columns:2 260px;font-size:.92rem">' + "".join(
            f'<div><a href="#s{sec["n"]}"><b>{esc(sec["letter"])}</b> {esc(sec["name"])}</a></div>' for sec in SECTIONS) + "</div>"
    group, gi = None, -1
    for sec in SECTIONS:
        if sec["group"] != group:
            group = sec["group"]
            gi += 1
            sub = C.GROUP_SUB.get(group, "")
            body += f'<h2 class="sec" id="g{gi}">{esc(group)}{" – " + esc(sub) if sub else ""}</h2>'
        ts = [t for t in TOPICS if t["module"] == sec["n"] or sec["n"] in t.get("mods", ())]
        rows = []
        for t in ts:
            c = per_topic[t["slug"]]
            rows.append(f'<a class="trow mod-{sec["n"] % 8 or 8}" href="topic/{t["slug"]}.html" data-ids="{" ".join(c["ids"])}"><span class="code">{esc(t["code"])}</span>'
                        f'<div style="flex:1"><div class="nm">{esc(t["name"])}</div><div class="meta">{c["q"]} questions · {c["m"]} checks · {c["past"]} {C.BOARD}'
                        f'{" · notes" if c["notes"] else ""} <span class="prog"></span></div><div class="bar"><i></i></div></div></a>')
        body += (f'<div class="modhead mod-{sec["n"] % 8 or 8}" id="s{sec["n"]}"><span class="tag">{esc(sec["letter"])}</span><h2>{esc(sec["name"])}</h2>'
                 f'<span class="pp">{ppills(sec["papers"])}</span></div><div class="tlist">{"".join(rows)}</div>')
    return page("Topics", body, 0, "topics", hero_)


DOCS = (("QP", "Question paper"), ("INS", "Insert"), ("MS", "Mark scheme"), ("ER", "Examiners' report"))


def past_page(counts_series, files):
    hero_ = hero(f"Real {C.BOARD} past papers", C.PAST_INTRO)
    body = ""
    for p in PAPERS:
        body += f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">{esc(PAPERS[p]["name"])}</span> {esc(PAPERS[p]["code"])} · {esc(PAPERS[p]["long"])}</h2>'
        compact = getattr(C, "PAST_COMPACT", False)
        crow = []
        for code, label in C.PAST_ROWS.get(p, []):
            rows = []
            for s in SERIES_ORDER:
                fs = files.get((code, s), {})
                if not fs:
                    continue
                n = counts_series.get((code, s), 0)
                if compact:
                    links = " ".join(f'<a href="{_doc("", fs[k])}" target="_blank" title="{nm}">{k}</a>' for k, nm in DOCS if k in fs)
                    rows.append(f'<span class="ser"><b>{series_name(s)}</b> {links} · <a href="paper/{code}-{s}.html">{n} Q</a></span>')
                    continue
                links = " · ".join(f'<a href="{_doc("", fs[k])}" target="_blank">{nm}</a>' for k, nm in DOCS if k in fs)
                rows.append(f'<tr><td><b>{series_name(s)}</b></td><td>{links}</td><td><a href="paper/{code}-{s}.html">By question ({n} questions)</a></td></tr>')
            if compact:
                crow.append(f'<tr><td><b>{esc(code)}</b></td><td>{esc(label)}</td><td class="small">{" &nbsp; ".join(rows) or "<span class=muted>no public papers</span>"}</td></tr>')
                continue
            if label:
                body += f'<h3 style="margin:14px 0 6px">{esc(label)}</h3>'
            body += f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Browse</th></tr>{"".join(rows)}</table>'
        if compact:
            body += f'<table class="list"><tr><th>Unit</th><th>Title</th><th>Series (QP · MS · ER · by question)</th></tr>{"".join(crow)}</table>'
    body += f'<p class="note" style="margin-top:18px">{C.PAST_NOTE}</p>'
    return page("Past papers", body, 0, "past", hero_)


def mocks_page(mocks):
    hero_ = hero("Mock papers", C.MOCKS_INTRO)
    body = ""
    for p in PAPERS:
        rows = []
        for mk in [m for m in mocks if m["paper"] == p]:
            lab = f'<td class="small">{esc(mk["label"])}</td>' if mk.get("label") else ""
            rows.append(f'<tr><td><b>{esc(mk.get("setname") or f"Set {mk[chr(110)]:02d}")}</b></td>{lab}<td><a href="mock/{mk["id"]}.html">Sit online</a></td>'
                        f'<td><a href="pdf/mock/{mk["id"]}-QP.pdf">Question paper</a> · <a href="pdf/mock/{mk["id"]}-MS.pdf">Mark scheme</a></td>'
                        f'<td>{diff(mk["d"])}</td><td class="small muted">{len(mk["questions"])} questions · {mk["marks"]} marks</td>'
                        f'<td class="small" data-score="{mk["id"]}"></td></tr>')
        if not rows:
            rows = ['<tr><td colspan="6" class="muted">The question bank cannot fill this paper yet.</td></tr>']
        head = "<th>Set</th>" + ("<th>Unit</th>" if any(m.get("label") for m in mocks if m["paper"] == p) else "")
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">{esc(PAPERS[p]["name"])}</span> {esc(PAPERS[p]["code"])} · {esc(PAPERS[p]["long"])}</h2>'
                 f'<table class="list"><tr>{head}<th>Online</th><th>PDF</th><th>Difficulty</th><th>Contents</th><th>Your score</th></tr>{"".join(rows)}</table>')
    body += """<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('[data-score]').forEach(td=>{const s=LS.get('score:'+td.dataset.score,null);if(s!==null)td.textContent=s+' marks'}))</script>"""
    return page("Mock papers", body, 0, "mocks", hero_)


def mock_page(mk):
    r = "../"
    p = mk["paper"]
    info = PAPERS[p]
    code, long_ = mk.get("code") or info["code"], mk.get("long") or info["long"]
    marks, mins = mk.get("total") or info["marks"], mk.get("minutes") or info["minutes"]
    time_ = mk.get("time") or info["time"]
    title = f'{mk.get("label") or info["name"]} · {mk.get("setname") or "Set %02d" % mk["n"]}'
    hero_ = hero(esc(title), f'{esc(code)} · {esc(long_)} · {marks} marks · {time_}', [(r + "mocks.html", "Mock papers")])
    bar = (f'<div class="timer"><span class="clock" id="clock"></span><span><button class="btn sm" id="go">Start</button> '
           f'<button class="btn ghost sm" id="reset">Reset</button></span><span class="score" id="score"></span>'
           f'<span><a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-QP.pdf">PDF</a> <a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-MS.pdf">MS PDF</a></span></div>')
    body = bar + (f'<p class="muted" style="text-align:center;margin-top:14px">{C.MOCK_HOW} '
                  'Open each mark scheme when you finish and enter your marks.</p>')
    heads = dict((i, h) for h, i in mk.get("sections", []))
    for i, q in enumerate(mk["questions"]):
        if i in heads:
            body += f'<p class="sechead">{esc(heads[i])}</p>'
        n = int(q.id.rsplit("Q", 1)[1]) if "Q" in q.id.rsplit("-", 1)[-1] else i + 1
        body += question_html(q, f"Question {n}", r, n=n, exam=True)
    body += '<p style="display:none"><button id="revealmcq"></button></p><p class="sechead">END OF QUESTIONS</p>'
    return page(title, f'<div class="exam" data-id="{mk["id"]}" data-secs="{mins * 60}" data-total="{marks}">{body}</div>', 1, "mocks", hero_)


def technique_page():
    T = C.TECH
    hero_ = hero("Exam technique", T["intro"])
    body = ('<div class="card"><h3>Assessment objectives</h3><ul>' + "".join(f"<li><b>{a}</b> – {b}</li>" for a, b in T["aos"]) + "</ul>"
            f'<p class="small muted">{T["aos_note"]}</p></div>')
    body += '<h2 class="sec">Question types</h2><table class="list">' + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in T["types"]) + "</table>"
    for head, html in T["sections"]:
        body += f'<h2 class="sec">{head}</h2><div class="card">{html}</div>'
    return page("Exam technique", body, 0, "technique", hero_)


def spec_page(per_topic):
    hero_ = hero("Specification", f'{esc(C.QUALNAME)}. The full specification is on <a style="color:#fff" href="{C.SPEC_URL}" target="_blank">{C.BOARD}\'s site</a>.')
    body = ('<div class="grid g3">' + "".join(
        f'<div class="card"><span class="ppill p{p}">{esc(info["name"])}</span><h3 style="margin-top:6px">{esc(info["code"])}</h3><p>{esc(info["long"])}<br>{info["marks"]} marks · '
        f'{info["time"]} · {info.get("weight", "")}<br><span class="small">{esc(info["layout"])}</span></p></div>' for p, info in PAPERS.items()) + "</div>")
    body += f'<p class="note" style="margin-top:14px">{C.SPEC_NOTE} See <a href="technique.html">Exam technique</a>.</p>'
    for sec in SECTIONS:
        rows = "".join(f'<tr><td><a href="topic/{t["slug"]}.html">{esc(t["code"])}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">{fmt(t["summary"])}</div></td>'
                       f'<td class="small">{per_topic[t["slug"]]["q"]} Q · {per_topic[t["slug"]]["m"]} checks · {per_topic[t["slug"]]["past"]} {C.BOARD}</td></tr>'
                       for t in TOPICS if t["module"] == sec["n"])
        body += (f'<div class="modhead mod-{sec["n"] % 8 or 8}"><span class="tag">{esc(sec["short"])}</span><h2>{esc(sec["name"])}</h2><span class="pp">{ppills(sec["papers"])}</span></div>'
                 f'<table class="list">{rows}</table>')
    return page("Specification", body, 0, "spec", hero_)


def practice_page():
    hero_ = hero("Quick-fire practice", f"One random question at a time from the whole bank – practice questions, quick checks and real {C.BOARD} questions. "
                 "Questions you mark <i>Needs work</i> come up three times as often; secure ones rarely. Keys: N or space for the next question.")
    topts = "".join(f'<option value="{t["slug"]}">{esc(t["code"])} {esc(t["name"])}</option>' for t in TOPICS)
    popts = "".join(f'<option value="{p}">{esc(info["name"])}</option>' for p, info in PAPERS.items())
    body = (f'<div class="filters"><select id="fpaper"><option value="">All papers</option>{popts}</select>'
            f'<select id="ftopic"><option value="">All topics</option>{topts}</select><select id="fsrc"><option value="">All sources</option><option value="q">Practice questions</option>'
            f'<option value="m">Quick checks</option><option value="past">Real {C.BOARD} questions</option></select><select id="fdiff"><option value="">Any difficulty</option>'
            + "".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6)) +
            '</select><button class="btn sm" id="qfnext">Next question</button><span class="muted small" id="qfn"></span></div><div id="qf"></div>')
    return page("Quick-fire", body, 0, "practice", hero_, '<script src="data.js"></script>')


def search_page():
    hero_ = hero("Search", f"Search every practice question, quick check and real {C.BOARD} question by words in the question.")
    body = (f'<input type="search" id="srch" placeholder="{esc(C.SEARCH_PLACEHOLDER)}" style="width:100%;font-size:1.1rem">'
            '<div id="res" style="display:grid;gap:8px;margin-top:12px"></div>')
    return page("Search", body, 0, "search", hero_, '<script src="data.js"></script>')


def builder_page(per_topic):
    hero_ = hero("Build your own paper", f"Pick any topics – a whole section such as {esc(C.BUILDER_EXAMPLE)}, or single topics from anywhere – choose how many marks, "
                 f"and get a paper that adds up exactly. Section A uses real {C.BOARD} questions; Section B uses questions written for this site. "
                 "Every paper has a link, so you can come back to the same one or share it.")
    secs = ""
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = "".join(f'<label class="bt"><input type="checkbox" name="t" value="{t["slug"]}"><span class="code">{esc(t["code"])}</span> {esc(t["name"])}'
                       f'<span class="muted small"> · {per_topic[t["slug"]]["past"]} {C.BOARD} · {per_topic[t["slug"]]["q"]} ours</span></label>' for t in ts)
        secs += (f'<details class="bsec mod-{sec["n"] % 8 or 8}"><summary><label onclick="event.stopPropagation()"><input type="checkbox" class="secall" data-sec="{sec["n"]}">'
                 f' <b>{esc(sec["letter"])} {esc(sec["name"])}</b></label> <span class="muted small">({len(ts)} topic{"s" if len(ts) != 1 else ""} · {ppills(sec["papers"])})</span></summary>'
                 f'<div class="btopics" data-sec="{sec["n"]}">{rows}</div></details>')
    opts = "".join(f'<option value="{v}">{t}</option>' for v, t in (("0.5", f"Half real {C.BOARD}, half generated"), ("0.67", f"Two thirds real {C.BOARD}"),
                                                                  ("0.33", f"One third real {C.BOARD}"), ("1", f"Real {C.BOARD} questions only"), ("0", "Generated questions only")))
    form = f"""<div class="card builder" id="bform">
<h3>1. Topics</h3><p class="small muted">Tick a section to take all of it, or open it to choose single topics. You can mix topics from different sections and papers.</p>
<div class="bsecs">{secs}</div>
<div class="small" id="bsel" style="margin-top:6px"></div>
<h3 style="margin-top:16px">2. Size and mix</h3>
<div class="brow"><label>Total marks <input type="number" id="btotal" min="5" max="250" value="{C.BUILDER_DEFAULT}"></label>
<label>Split <select id="bsplit">{opts}</select></label>
<span class="small muted" id="bsplitout"></span></div>
<div class="brow"><label>Difficulty from <select id="bdmin">{"".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label>
<label>to <select id="bdmax">{"".join(f'<option value="{d}"{" selected" if d == 5 else ""}>{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label></div>
<div class="brow"><label><input type="checkbox" id="bstrict" checked> Real questions must be mostly on my topics (at least half their marks)</label></div>
<div class="brow"><label>Old-specification questions <select id="bold"><option value="1">Current papers first, old ones fill the gaps</option><option value="2">Mix old and current papers freely</option><option value="0">Leave old-specification questions out</option><option value="3">Old-specification questions only</option></select></label></div>
<div class="brow"><label><input type="checkbox" id="bsecure"> Leave out questions I have marked <i>Secure</i></label>
<label><input type="checkbox" id="bfresh"> Prefer questions I have not tried yet</label></div>
<div class="brow"><button class="btn" id="bgo">Build my paper</button><span class="small muted" id="bpool"></span></div>
</div>
<div id="bpaper"></div>"""
    return page("Build a paper", form, 0, "builder", hero_, '<script src="data.js"></script>')
