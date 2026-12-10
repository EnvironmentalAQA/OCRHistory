"""Resource / source booklets printed at the back of a question paper PDF.

Edexcel appends the Resource Booklet (Geography) or Source Booklet (Politics) to the question paper.  A question that
says "Study Figure 3a in the Resource Booklet" or "Look at Source 1(b) in the source booklet" cannot be answered from a
crop of the question alone, so tools/past.py adds the booklet material each question refers to below its crop.

    bk = booklet(doc, first_page_after_questions, lines_of, content_bottom, style)
    regs = context_for(question_text, qnum, bk)        # [(page, y0, y1)] in booklet order

style "below": captions ("Figure 2a" + title) are printed under each figure (Geography).
style "above": headings ("Source 1 (a)") are printed above each source (Politics).
"""
import re

COVER = re.compile(r"\b(Resource|Source|Sources) Booklet\b", re.I)
CAP = {"below": re.compile(r"^Figures?\s+(\d{1,2}\s*[a-z]?)\b(?!\s*(?:shows|is|in|and|below|above))"),
       "above": re.compile(r"^Sources?\s+(\d{1,2})\s*(?:\(\s*([a-z])\s*\))?\s*$")}
SECTION = re.compile(r"^SECTION\s+([A-D])\b")
RELATE = re.compile(r"The following resources? relates? to Questions?\s+(\d{1,2})", re.I)
STOP = re.compile(r"^(Acknowledgements?|BLANK PAGE)\b", re.I)


def _key(s, b=None):
    return (re.sub(r"\s+", "", s) + (b or "")).lower()


def booklet(doc, after, lines_of, content_bottom, style):
    """Find the booklet (first page at or after `after` that names it near the top) and cut it into one region list
    per figure/source.  Returns {} when the paper has no booklet."""
    start = next((pn for pn in range(after, len(doc))
                  if any(re.fullmatch(r"(Resource|Source|Sources) Booklet", l["t"].strip(), re.I) for l in lines_of(doc[pn]))), None)
    if start is None:
        return {}
    cap = CAP[style]
    figs, order, sections, questions, allr = {}, [], {}, {}, []
    cur_sec, cur_q, pending, cur = None, None, [], None
    for pn in range(start + 1, len(doc)):
        page = doc[pn]
        ls = [l for l in lines_of(page) if l["t"].strip()]
        if not ls:
            continue
        H = page.rect.height
        top = 40
        bottom = content_bottom(page, ls)
        stop_y = next((l["y"] for l in ls if STOP.match(l["t"].strip())), None)
        if any(re.match(r"BLANK PAGE", l["t"].strip(), re.I) for l in ls):
            if len(ls) < 8:
                continue                                       # a blank page inside the booklet
            break                                              # blank page + acknowledgements: the booklet is over
        if stop_y is not None and stop_y < top + 30:
            break                                              # acknowledgements: the booklet is over
        if stop_y is not None:
            bottom = min(bottom, stop_y - 4)
        for l in ls:
            m = SECTION.match(l["t"].strip())
            if m:
                cur_sec = m.group(1)
            m = RELATE.search(l["t"])
            if m:
                cur_q = int(m.group(1))
        caps = []
        for l in ls:
            m = cap.match(l["t"].strip())
            if m and l.get("bold", True) and top <= l["y"] <= bottom:
                caps.append((l["y"], l.get("y1", l["y"] + 12), _key(*m.groups())))
        caps.sort()
        regs_here = []
        if style == "below":
            y0 = top
            if not caps:
                pending.append((pn, top, bottom))
            rows = []                                             # side-by-side figures share one caption row
            for y, y1, k in caps:
                if rows and y - rows[-1][0] < 10:
                    rows[-1][2].append(k)
                    rows[-1][1] = max(rows[-1][1], y1)
                else:
                    rows.append([y, y1, [k]])
            for y, y1, ks in rows:
                y_end = min(bottom, y1 + 34)                      # caption + its title line(s)
                regs = [r for r in pending + [(pn, y0, y_end)] if r[2] - r[1] > 12]
                pending = []
                for k in ks:
                    figs.setdefault(k, []).extend(regs)
                    order.append(k)
                regs_here += regs
                y0 = y_end
        else:
            if not caps and cur:
                figs[cur].append((pn, top, bottom))
                regs_here.append((pn, top, bottom))
            for i, (y, y1, k) in enumerate(caps):
                if i == 0 and cur and y - top > 30:               # the end of the previous source
                    figs[cur].append((pn, top, y - 4))
                    regs_here.append((pn, top, y - 4))
                y_end = caps[i + 1][0] - 4 if i + 1 < len(caps) else bottom
                figs.setdefault(k, []).append((pn, y - 4, y_end))
                order.append(k)
                regs_here.append((pn, y - 4, y_end))
                cur = k
        for r in regs_here:
            if r[2] - r[1] > 12:
                allr.append(r)
                if cur_sec:
                    sections.setdefault(cur_sec, []).append(r)
                if cur_q:
                    questions.setdefault(cur_q, []).append(r)
    for r in pending:                                         # text pages after the last caption
        if r[2] - r[1] > 12:
            allr.append(r)
            if cur_sec:
                sections.setdefault(cur_sec, []).append(r)
            if cur_q:
                questions.setdefault(cur_q, []).append(r)
    return {"start": start, "figs": figs, "order": order, "sections": sections, "questions": questions, "all": allr, "style": style}


FIGLIST = re.compile(r"\bFigures?\s+((?:\d{1,2}\s*[a-z]?)(?:\s*(?:,|and|&|to)\s*\d{1,2}\s*[a-z]?)*)", re.I)
SRCLIST = re.compile(r"\bSources?\s+(\d{1,2})\s*(?:\(\s*([a-z])\s*\))?", re.I)
SECREF = re.compile(r"Section\s+([A-D])\s+(?:of|in)\s+the\s+(?:Resource|Source)s?\s+Booklet", re.I)
WHOLE = re.compile(r"whole of the (?:Resource|Source)s? Booklet", re.I)


def context_for(text, qn, bk, exclude=()):
    """Booklet regions a question needs: the figures/sources it names, any booklet section it names, the whole booklet
    when it says so; failing all of those, the material the booklet itself files under this question."""
    if not bk:
        return []
    figs, want = bk["figs"], []

    def add(regs):
        for r in regs:
            if r not in want:
                want.append(r)
    if bk["style"] == "below":
        for m in FIGLIST.finditer(text):
            for k in re.findall(r"\d{1,2}\s*[a-z]?", m.group(1)):
                k = _key(k)
                if k in exclude:
                    continue
                if k in figs:
                    add(figs[k])
                elif k.isdigit():                                   # "Figure 4" when the booklet has 4a, 4b
                    for kk in bk["order"]:
                        if re.fullmatch(k + r"[a-z]", kk) and kk not in exclude:
                            add(figs[kk])
    else:
        for m in SRCLIST.finditer(text):
            k = _key(m.group(1), m.group(2))
            if k in figs:
                add(figs[k])
            elif not m.group(2):
                for kk in bk["order"]:
                    if re.fullmatch(m.group(1) + r"[a-z]?", kk):
                        add(figs[kk])
        if re.search(r"\bsources?\b", text, re.I):      # EITHER 1(a) OR 1(b): every source filed under this question
            for kk in bk["order"]:
                if re.match(str(qn) + r"(?![0-9])", kk):
                    add(figs[kk])
    if not want:                                                    # "Study the resources in Section B of the Resource Booklet"
        for m in SECREF.finditer(text):
            add(bk["sections"].get(m.group(1).upper(), []))
    if WHOLE.search(text):                                          # "You should have read the whole of the Resource Booklet"
        add(bk["all"])
    if not want and re.search(r"(Resource|Source)s? Booklet", text, re.I):
        add(bk["questions"].get(qn, []))
    order = {r: i for i, r in enumerate(bk["all"])}
    return sorted(want, key=lambda r: order.get(r, (r[0], r[1])))
