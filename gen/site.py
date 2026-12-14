"""Static HTML site generator.  All interactivity (progress, quick checks, filters, exam timer, quick-fire, search,
paper builder) is in site/app.js; state lives in localStorage, so the site works from plain files with no server.
Maths is typeset in the browser by KaTeX (auto-render on \\( \\) and \\[ \\])."""
import html as H, json, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS, PAPERS, OPTION_NAME, OPTION_GROUP
from . import markup, figures
from .model import T, C, P, Q, M, Note
from .pdf import split_ms, mark_label, graded
from bank import conf as C

DL = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
DG = {1: "grade E–D", 2: "grade C", 3: "grade B", 4: "grade A", 5: "grade A*"}
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%236b4f2a%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M5.5 2.8h13M5.5 21.2h13%22/%3E%3Cpath d=%22M7 2.8v2.4c0 3 5 4.6 5 6.8s-5 3.8-5 6.8v2.4M17 2.8v2.4c0 3-5 4.6-5 6.8s5 3.8 5 6.8v2.4%22/%3E%3Cpath d=%22M9.6 19.2h4.8%22/%3E%3C/g%3E%3C/svg%3E">'
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.5 2.8h13M5.5 21.2h13"/><path d="M7 2.8v2.4c0 3 5 4.6 5 6.8s-5 3.8-5 6.8v2.4M17 2.8v2.4c0 3-5 4.6-5 6.8s5 3.8 5 6.8v2.4"/><path d="M9.6 19.2h4.8"/></svg>'  # subject icon, shared with the Stanley Studying Section hub
SERIES_ORDER = C.SERIES_ORDER
PAPER_NAME = C.PAPER_NAME
KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>')


def esc(s):
    return H.escape(s or "", quote=True)


def fmt(s):
    return markup.html(s)


def series_name(s):
    if s.startswith("OCT"):
        return "October 20" + s[3:]
    return {"JUN": "June ", "NOV": "November "}[s[:3]] + "20" + s[3:]


def diff(d, label=True):
    dots = "".join(f'<i class="{"on" if i <= d else ""}"></i>' for i in range(1, 6))
    return f'<span class="diff d{d}" title="Difficulty {d}/5 – {DL[d]} ({DG[d]})">{dots}' + (f" {DL[d]}" if label else "") + "</span>"


def ppills(papers):
    return "".join(f'<span class="ppill p{p}">P{p}</span>' for p in papers)


def page(title, body, depth=0, active="", hero="", extra_head=""):
    r = "../" * depth
    nav = [("index.html", "Topics", "topics"), ("notes.html", "Notes", "notes"), ("past.html", "Past papers", "past"), ("mocks.html", "Mock papers", "mocks"),
           ("builder.html", "Build a paper", "builder"), ("technique.html", "Exam technique", "technique"),
           ("practice.html", "Quick-fire", "practice"), ("search.html", "Search", "search"), ("spec.html", "Specification", "spec")]
    links = "".join(f'<a href="{r}{u}" class="{"on" if k == active else ""}">{t}</a>' for u, t, k in nav)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {C.TITLE}</title><link rel="stylesheet" href="{r}style.css">{KATEX}{extra_head}<script src="{r}app.js"></script><script src="{r}automark.js" data-subject="{C.TITLE}" defer></script><script src="/StanleyStudyingSection/account.js" defer></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{LOGO}<span>{C.BRAND}</span></a>
<nav class="main">{links}<button class="tbtn" id="themebtn" title="Light / dark">◐</button></nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Revision site for {C.QUALNAME}. Practice questions, notes, mock papers and mark schemes on this site are original,
written to the specification; they are not {C.BOARD} material. Real past papers, mark schemes and examiners' reports are {C.COPY} and are linked for
private revision; the originals are free at <a href="{C.MATERIALS_URL}">{C.BOARD_SITE}</a>.{C.FOOTER_EXTRA}
Difficulty ratings are estimates.</div></footer></body></html>"""


def hero(title, sub, crumbs=None, pills=""):
    cr = ('<div class="crumbs">' + " / ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs) + "</div>") if crumbs else ""
    return f'<section class="hero small"><div class="wrap">{cr}<h1>{title}</h1><p>{sub}</p>{pills}</div></section>'


# ----------------------------------------------------------------------------- figures
def fig_html(f, r):
    if isinstance(f, T):
        head = "".join(f"<th>{fmt(h)}</th>" for h in f.header)
        rows = "".join("<tr>" + "".join(f'<td class="{"blank" if f.blank and not c else ""}">{fmt(c)}</td>' for c in row) + "</tr>" for row in f.rows)
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure>{cap}<table class="dt"><tr>{head}</tr>{rows}</table></figure>'
    rr = figures.render(f)
    cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
    return f'<figure>{cap}<span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{min(rr["w"], 620)}" alt="graph" loading="lazy"></span></figure>'


def figs_html(figs, r):
    return "".join(fig_html(f, r) for f in figs)


# ----------------------------------------------------------------------------- bank questions
def part_html(p: P, r):
    ext = '<span class="ext" title="Extended response">extended response</span>' if p.ext else ""
    mk = f'<span class="mk">[{p.marks} mark{"s" if p.marks != 1 else ""}]</span>'
    out = f'<div>{mk}{fmt(p.text)}{ext}<span class="pd">{diff(p.d, False)}</span></div>' + figs_html(p.figs, r)
    if p.after:
        out += f"<div>{fmt(p.after)}</div>"
    if p.unit is not None:
        out += f'<div class="ansline calc"><span></span><span>{fmt(p.unit)}</span></div>'
    return out


def lab(n, j=None):
    return f"{n}" + (f" ({chr(96 + j)})" if j is not None else "")


def parts_html(q: Q, r, n=1):
    one = len(q.parts) == 1
    return "".join(f'<div class="part"><div class="lab">{lab(n, None if one else j)}</div><div>{part_html(p, r)}</div></div>' for j, p in enumerate(q.parts, 1))


def ms_part(label, p: P):
    from .model import split_levels
    levels, content, other = split_levels(p.ms)
    if levels:
        lv_rows = "".join(f'<div class="lvl"><b>Level {n} ({lo}–{hi})</b> {fmt(t)}</div>' for n, lo, hi, t in levels)
        cont = "".join(f'<div class="pt"><span class="tk">AO{ao}</span><span>{fmt(t)}</span></div>' for ao, t in content)
        cells = f'<div class="anyn">Marked by levels: choose the level that best fits the whole answer, then the mark within it.</div>{lv_rows}'
        if cont:
            cells += f'<div class="anyn" style="margin-top:6px">Possible content:</div>{cont}'
        g = "".join(f"<div>{fmt(x)}</div>" for x in other)
        return f'<tr><td class="ql">{label}</td><td>{cells}</td><td class="mk">{p.marks}</td><td class="guide">{g}</td></tr>'
    pts, guide = split_ms(p.ms)
    cells = []
    if p.answer:
        cells.append(f'<div class="anyn">Correct answer: {fmt(p.answer)} → {p.marks} mark{"s" if p.marks > 1 else ""}</div>')
        pts = pts[1:] if p.marks > 1 else []
        if pts:
            cells.append('<div class="anyn">Otherwise, credit working:</div>')
    elif len(pts) > p.marks and not graded(p):
        cells.append(f'<div class="anyn">Any {p.marks} from:</div>')
    cells += [f'<div class="pt"><span class="tk">✓</span><span>{fmt(s)}</span></div>' for s in pts]
    g = "".join(f"<div>{fmt(x)}</div>" for x in guide)
    return f'<tr><td class="ql">{label}</td><td>{"".join(cells)}</td><td class="mk">{mark_label(p)}</td><td class="guide">{g}</td></tr>'


def ms_html(q: Q, n=1):
    rows = "".join(ms_part(lab(n, None if len(q.parts) == 1 else j), p) for j, p in enumerate(q.parts, 1))
    return (f'<details class="ms"><summary>Mark scheme</summary><table class="mst"><tr><th>Question</th><th>Answers (click a point to tick it)</th>'
            f'<th>Mark</th><th>Comments</th></tr>{rows}<tr><td></td><td><b>Total</b></td><td class="mk">{q.marks}</td><td></td></tr></table></details>')


def qtypes(q: Q):
    ty = {"structured"}
    if any(p.unit is not None or p.answer for p in q.parts):
        ty.add("calc")
    if q.ext_marks:
        ty.add("ext")
    if q.kind:
        ty.add(q.kind)
    return " ".join(sorted(ty))


def question_html(q: Q, label, r, n=None, exam=False, link=True):
    topics = [q.topic] + q.also
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in topics) if link else ""
    st = ('<span class="stbtns"><button data-v="1" title="Needs more work">Needs work</button><button data-v="2" title="I can do this">Secure</button></span>'
          if not exam else "")
    title = f" – {esc(q.title)}" if q.title else ""
    kind = ' <span class="ext">Practical / data analysis</span>' if q.kind == "prac" else ""
    intro = f"<div>{fmt(q.intro)}</div>" if q.intro else ""
    num = n or 1
    markin = f'<div class="markin">Marks awarded <input type="number" min="0" max="{q.marks}" data-q="{esc(q.id)}"> / {q.marks}</div>' if exam else ""
    return (f'<article class="q" id="{esc(q.id)}" data-id="{esc(q.id)}" data-d="{q.d}" data-ty="{qtypes(q)}">'
            f'<div class="qh"><div><span class="num">{label}{title}</span>{kind} <span class="meta">{q.marks} marks · {esc(q.id)}</span></div>'
            f'<div class="right">{diff(q.d)}{st}</div></div>{tags and f"<div>{tags}</div>"}{intro}{figs_html(q.figs, r)}'
            f'{parts_html(q, r, num)}{ms_html(q, num)}{markin}</article>')


def mcq_html(m: M, label, r, exam=False):
    opts = "".join(f'<button class="opt" data-l="{L}"><b>{L}</b><span>{fmt(o)}</span></button>' for L, o in zip("ABCD", m.options))
    st = "" if exam else '<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span>'
    return (f'<article class="q mcq" id="{esc(m.id)}" data-id="{esc(m.id)}" data-d="{m.d}" data-ans="{m.answer}" data-ty="mcq">'
            f'<div class="qh"><div><span class="num">{label}</span> <span class="meta">1 mark · {esc(m.id)}</span></div>'
            f'<div class="right">{diff(m.d)}{st}</div></div>'
            f'<div>{fmt(m.stem)}</div>{figs_html(m.figs, r)}<div class="opts">{opts}</div><div class="fb"><b>Answer: {m.answer}.</b> {fmt(m.why)}</div></article>')


# ----------------------------------------------------------------------------- real exam-board questions
def _doc(r, n):
    """Link to an official PDF: copied ones live in official/, old-specification ones link to their source."""
    if not n:
        return ""
    if str(n).startswith("http"):
        return n
    return C.OFFICIAL_URL.get(n) or f"{r}official/{n}"


def past_label(it):
    if it.get("legacy"):
        return it["legacy"]
    opt = f" · {C.OPTION_WORD}: {it['option']}" if it.get("option") else ""
    return f"{series_name(it['series'])} · {PAPER_NAME[it['paper']]}{opt} · Question {it['q']}"


def past_html(it, r, show_topics=True):
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in it["topics"]) if show_topics else ""
    parts = ""
    pt = [(s["part"], s.get("topic")) for s in it["subs"] if s.get("part") is not None]
    if pt and show_topics:
        parts = '<div class="partlist">' + " · ".join(f"{it['q']:02d}.{p} {BY_SLUG[t]['code'] if t else '–'}" for p, t in pt) + "</div>"
    ms_link = f'<a class="btn ghost sm" href="{_doc(r, it["ms"])}#page={it.get("ms_page") or 1}" target="_blank">MS PDF p.{it.get("ms_page") or 1}</a>' if it.get("ms") else ""
    er_link = f'<a class="btn ghost sm" href="{_doc(r, it["er"])}" target="_blank">Examiners’ report</a>' if it.get("er") else ""
    if it.get("key"):
        msb = '<button class="btn sm showms-btn">Show answer</button>'
        msimg = f'<div class="msimg keyans">Answer: <b>{it["key"]}</b> (1 mark)</div>'
    else:
        msb = '<button class="btn sm showms-btn">Mark scheme</button>' if it.get("ms_img") else ""
        msimg = f'<div class="msimg crop"><img data-src="{r}past/{it["ms_img"]}" alt="mark scheme"></div>' if it.get("ms_img") else ""
    img = f'<div class="crop"><img src="{r}past/{it["img"]}" alt="{esc(past_label(it))}" loading="lazy"></div>' if it.get("img") else ""
    kind = ' <span class="ext">multiple choice</span>' if it.get("key") else ""
    return (f'<article class="q past" id="{esc(it["id"])}" data-id="{esc(it["id"])}" data-d="{it["diff"]}" data-ty="past{" mcq" if it.get("key") else ""}">'
            f'<div class="qh"><div><span class="num">{esc(past_label(it))}</span>{kind} <span class="meta">{it["marks"]} mark{"s" if it["marks"] != 1 else ""}</span></div>'
            f'<div class="right">{diff(it["diff"])}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'{tags and f"<div>{tags}</div>"}{parts}{img}<div class="acts">{msb}'
            f'<a class="btn ghost sm" href="{_doc(r, it["qp"])}#page={it["page"]}" target="_blank">Question paper p.{it["page"]}</a>{ms_link}{er_link}</div>{msimg}</article>')


# ----------------------------------------------------------------------------- shared bits
def filters(scope, types=True):
    ds = "".join(f'<label><input type="checkbox" name="d" value="{d}" checked>{diff(d, False)} {DL[d]}</label>' for d in range(1, 6))
    ty = ('<select name="ty"><option value="">All types</option><option value="calc">Calculations</option><option value="ext">Extended response</option>'
          '<option value="prac">Practical / data analysis</option><option value="mcq">Multiple choice</option></select>') if types else ""
    return (f'<div class="filters" data-scope="{scope}"><div class="grp"><b>Difficulty</b>{ds}</div><div class="grp">{ty}'
            '<select name="st"><option value="">Any status</option><option value="0">Not tried</option><option value="1">Needs work</option><option value="2">Secure</option></select>'
            '<input type="search" placeholder="Filter by keyword"> <span class="count muted small"></span></div></div>')


def notes_html(n: Note):
    if not n:
        return '<p class="muted">Notes for this topic are being written.</p>'
    out = '<div class="notes">'
    for head, bullets in n.sections:
        out += f"<h3>{fmt(head)}</h3><ul>" + "".join(f"<li>{fmt(b)}</li>" for b in bullets) + "</ul>"
    if n.keys:
        out += '<h3>Key equations and terms</h3><div class="keys">' + "".join(f"<div><b>{fmt(k)}</b>{fmt(v)}</div>" for k, v in n.keys) + "</div>"
    for qtext, steps in n.examples:
        out += (f'<div class="worked"><div class="wq"><b>Worked example.</b> {fmt(qtext)}</div><details><summary>Solution</summary><ol>'
                + "".join(f"<li>{fmt(s)}</li>" for s in steps) + "</ol></details></div>")
    if n.mistakes:
        out += '<div class="mist"><b>Where marks are lost</b><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in n.mistakes) + "</ul></div>"
    return out + "</div>"


# ----------------------------------------------------------------------------- pages
def topic_page(t, qs, ms, past, note, pdfs):
    r = "../"
    pills = "".join(f'<span class="pill">{C.PAPER_WORD} {p}</span>' for p in t["papers"]) + (f'<span class="pill">{esc(t["group"])}</span>' if C.TOPIC_GROUP_PILL else "")
    hero_ = hero(f'{t["code"]} {esc(t["name"])}', esc(t["section"]), [(r + "index.html", "Topics")], pills)
    ids = [q.id for q in qs] + [m.id for m in ms] + [it["id"] for it in past]
    spec = f'<div class="card mod mod-{t["module"]}"><b>What the specification requires</b><p style="margin:6px 0 0">{fmt(t["summary"])}</p></div>'
    dl = ('<p class="small" style="margin-top:12px">Printable: ' + " · ".join(f'<a href="{r}{u}">{esc(nm)}</a>' for nm, u in pdfs) + " · " if pdfs else '<p class="small" style="margin-top:12px">')
    dl += f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>'
    prog = f'<div data-ids="{" ".join(ids)}" style="margin-top:8px"><span class="prog small muted"></span><div class="bar"><i></i></div></div>'
    tabs = (f'<div class="tabs"><button data-p="tn" class="on">Notes</button><button data-p="tq">Practice questions<span class="n">{len(qs)}</span></button>'
            f'<button data-p="tm">Quick checks<span class="n">{len(ms)}</span></button>'
            f'<button data-p="tp">Real {C.BOARD} questions<span class="n">{len(past)}</span></button></div>')
    p1 = filters("tq") + "".join(question_html(q, f"Question {i}", r) for i, q in enumerate(qs, 1)) if qs else '<p class="muted">No practice questions yet.</p>'
    p2 = filters("tm", types=False) + "".join(mcq_html(m, f"Check {i}", r) for i, m in enumerate(ms, 1)) if ms else '<p class="muted">No multiple-choice questions yet.</p>'
    p3 = (filters("tp", types=True) + f'<p class="small muted">{C.TOPIC_PAST_NOTE}</p>' + "".join(past_html(it, r) for it in past))         if past else f'<p class="muted">No {C.BOARD} question in the papers indexed has its main focus here.</p>'
    body = (spec + dl + prog + tabs + f'<div class="panel on" id="tn">{notes_html(note)}</div><div class="panel" id="tq">{p1}</div>'
            f'<div class="panel" id="tm">{p2}</div><div class="panel" id="tp">{p3}</div>')
    return page(f'{t["code"]} {t["name"]}', body, 1, "topics", hero_)


def paper_page(items, code, s):
    r = "../"
    title = f"{series_name(s)} · {PAPER_NAME[code]}"
    hero_ = hero(title, "Question by question, with topics, difficulty and mark schemes.", [(r + "past.html", "Past papers")])
    tot = sum(it["marks"] for it in items)
    body = f'<p class="muted">{len(items)} questions · {tot} marks</p>' + filters("pp", True) + '<div id="pp">' + "".join(past_html(it, r) for it in items) + "</div>"
    return page(title, body, 1, "past", hero_)



from .site_pages import *  # noqa: E402,F401  (index, past, mocks, technique, spec, practice, search, builder pages)


def data_js(items):
    return "window.QDATA=" + json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")) + ";"


# ----------------------------------------------------------------------------- notes section
def notes_index_page(notes):
    """Top-level Notes section: every topic that has notes, grouped under the specification's own headings."""
    hero_ = hero("Revision notes", "Exam-focused notes for every topic in the specification: the content you need, how to word it for the marks, "
                 "key terms, worked examples and where marks are lost.", None, f'<span class="pill">{len(notes)} topics</span>')
    body, cur = "", None
    for t in TOPICS:
        n = notes.get(t["slug"])
        if not n:
            continue
        if t["section"] != cur:
            if cur is not None:
                body += "</div>"
            cur = t["section"]
            body += f'<h2 class="nsec">{esc(cur)}</h2><div class="notes-grid">'
        extra = len(getattr(n, "examples", []) or [])
        meta = f'{len(n.sections)} sections' + (f' · {extra} worked example{"s" if extra != 1 else ""}' if extra else "") + (f' · {len(n.keys)} key terms' if n.keys else "")
        body += f'<a class="ncard" href="notes/{t["slug"]}.html"><b>{esc(t["code"])} {esc(t["name"])}</b><span>{meta}</span></a>'
    if cur is not None:
        body += "</div>"
    return page("Revision notes", body, 0, "notes", hero_)


def notes_topic_page(t, note):
    r = "../"
    hero_ = hero(f'{esc(t["code"])} {esc(t["name"])}', "Revision notes · " + esc(t["section"]), [(r + "index.html", "Topics"), (r + "notes.html", "Notes")])
    toc = '<div class="ntoc"><b>Contents:</b> ' + " ".join(f'<a href="#n{i}">{fmt(h)}</a>' for i, (h, _) in enumerate(note.sections, 1)) + "</div>"
    html_ = notes_html(note)
    i = [0]
    def anchor(m):
        i[0] += 1
        return f'<h3 id="n{i[0]}">' if i[0] <= len(note.sections) else m.group(0)
    html_ = re.sub(r"<h3>", anchor, html_)
    links = (f'<p class="small nlinks"><a href="{r}topic/{t["slug"]}.html">Practice questions on this topic</a> · '
             f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    return page(f'Notes: {t["name"]}', links + toc + html_, 1, "notes", hero_)
