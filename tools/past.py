"""Split every question paper in official-papers/ into whole questions, with question and mark-scheme crops.

Works for the essay papers of OCR and Pearson Edexcel: the question number is bold at the left margin ("3" or "3*"),
parts are "(a)", "(b)", and the marks are either "[20]" at the right (OCR) or a "(Total for Question 3 = 35 marks)" line
(Pearson).  Section headings ("Section A", "SECTION B") and the option heading printed before each question (an OCR enquiry
topic, a Pearson set text, prose theme or poet) are recorded as the question's section and option.  A whole question is one
item.  bank/conf.py says which files to read (FILE_RE), which items to keep (keep_item) and checks every paper (check_paper).

    python tools/past.py --crops --pdfdata      -> data/past.json, past/img, past/pdfdata (always pass both flags)
    python tools/past.py Y106-JUN24 --crops --pdfdata   # one paper
"""
import json, os, re, sys
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")
import pdfkit as K
from gen import printimg
from bank import conf as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "official-papers")
OUT_JSON = os.path.join(ROOT, "data", "past.json")
IMG = os.path.join(ROOT, "past", "img")
PDFDATA = os.path.join(ROOT, "past", "pdfdata")
CHRONO = list(reversed(C.SERIES_ORDER))

SKIP_HEAD = re.compile(r"^(Answer|Begin|You must|Read |Study |in Section B|Indicate|Chosen|Please|Text \d|Prescribed|Texts$|EITHER|OR$|either$|or$|"
                       r"Refer to|END OF|TOTAL|Turn over|Question|Do not|BLANK PAGE|\*|\d+$|DO NOT|Use |Copyright|Oxford|OCR|Source [A-D]|Passage [AB]|"
                       r"Interpretation|and then|mind,|There are)", re.I)


def is_heading(l, W):
    t = l["t"]
    if not l["spans"][0]["bold"] or SKIP_HEAD.match(t) or len(t) < 4:
        return False
    cx = (l["x"] + l["x1"]) / 2
    return abs(cx - W / 2) < 70 and l["x"] > 100


def end_marker(t):
    return re.search(r"END OF QUESTION PAPER|^TOTAL FOR (PAPER|SECTION)|^Indicate which question you are answering|^Chosen question number", t)


def parse_qp(path):
    """-> list of question dicts {q, page, y, stop, marks, parts[{part, marks, text}], section, option, stem}."""
    doc = pymupdf.open(path)
    events = []                          # (pos, kind, data)
    pos = lambda pn, y: pn * 10000 + y
    q = 0
    for pn, page in enumerate(doc):
        if pn == 0:
            continue
        W = page.rect.width
        xoff = max(0, (W - 595.3) / 2)
        ls = [l for l in K.lines_of(page) if 30 < l["x"] < W - 30 and not re.search(r"DO NOT WRITE IN THIS AREA", l["t"])]
        bottom = K.content_bottom(page, ls)
        for l in ls:
            t, P = l["t"], pos(pn, l["y"])
            if l["y"] < 50 or l["y"] > bottom + 2:
                continue
            if end_marker(t):
                events.append((P, "end", t))
                continue
            mt = re.search(r"\(Total for Question (\d{1,2}) = (\d{1,3}) marks\)", t, re.I)
            if mt:
                events.append((P, "total", (int(mt.group(1)), int(mt.group(2)), pos(pn, l["y1"] + 6))))
                continue
            bold = l["spans"][0]["bold"]
            ms_ = re.match(r"^SECTION\s+([A-D])\b[:\s]*(.*)$", t, re.I)
            if ms_ and bold:
                events.append((P, "section", ms_.group(1).upper() + (": " + ms_.group(2).strip() if ms_.group(2).strip() else "")))
                continue
            m = re.match(r"^(\d{1,2})\*?(?:\s*\(([a-z])\)\*?)?(?=\s|$)", t)
            if m and bold and l["x"] - xoff < C.QLAB_X and int(m.group(1)) in (q + 1, q + 2):
                q = int(m.group(1))
                events.append((P, "q", (q, pn, l["y"])))
                rest = t[m.end():].strip()
                if m.group(2):
                    events.append((P + 0.1, "part", m.group(2)))
                mk = re.search(r"\[\s*(\d{1,2})\s*\]\s*$", rest)
                if mk:
                    events.append((P + 0.2, "marks", int(mk.group(1))))
                    rest = rest[:mk.start()].strip()
                if rest:
                    events.append((P + 0.15, "text", rest))
                continue
            m = re.match(r"^\(([a-z])\)\*?(?=\s|$)", t)
            if m and q and l["x"] - xoff < C.QLAB_X + 30 and bold:
                events.append((P, "part", m.group(1)))
                rest = t[m.end():].strip()
                mk = re.search(r"\[\s*(\d{1,2})\s*\]\s*$", rest)
                if mk:
                    events.append((P + 0.2, "marks", int(mk.group(1))))
                    rest = rest[:mk.start()].strip()
                if rest:
                    events.append((P + 0.1, "text", rest))
                continue
            mk = re.search(r"\[\s*(\d{1,2})\s*\]\s*$", t)
            if mk and l["x1"] > W - 120:
                events.append((P, "marks", int(mk.group(1))))
                pre = t[:mk.start()].strip()
                if pre:
                    events.append((P - 0.1, "text", pre))
                continue
            if is_heading(l, W):
                events.append((P, "head", t))
                continue
            if not re.search(r"\.{8,}", t):
                events.append((P, "text", t))
    n_pages = len(doc)
    doc.close()
    events.sort(key=lambda e: e[0])
    qs, cur, section, option = [], None, None, None
    for P, kind, data in events:
        if kind == "section":
            section, option = data, None
            if cur:
                cur["stop"] = min(cur["stop"], P)
            continue
        if kind == "head":
            option = data
            if cur:
                cur["stop"] = min(cur["stop"], P)
            continue
        if kind == "end":
            if cur:
                cur["stop"] = min(cur["stop"], P)
            continue
        if kind == "q":
            if cur:
                cur["stop"] = min(cur["stop"], P)
            qn, pn, y = data
            cur = {"q": qn, "page": pn, "y": y, "stop": 10 ** 9, "parts": [{"part": None, "marks": 0, "text": ""}], "section": section, "option": option,
                   "total": None}
            qs.append(cur)
            continue
        if not cur or P >= cur["stop"]:
            continue
        if kind == "part":
            if cur["parts"][-1]["part"] is None and not cur["parts"][-1]["marks"] and len(cur["parts"]) == 1:
                stem = cur["parts"][-1]["text"]
                cur["parts"] = [{"part": data, "marks": 0, "text": ""}]
                cur["stem"] = stem
            else:
                cur["parts"].append({"part": data, "marks": 0, "text": ""})
        elif kind == "marks":
            cur["parts"][-1]["marks"] += data
        elif kind == "total":
            qn, tot, after = data
            if qn == cur["q"]:
                cur["total"] = tot
                cur["stop"] = min(cur["stop"], after)
        elif kind == "text":
            cur["parts"][-1]["text"] += " " + data
    for c in qs:
        got = sum(p["marks"] for p in c["parts"])
        if c["total"] and got < c["total"]:
            c["parts"][-1]["marks"] += c["total"] - got
        c["marks"] = sum(p["marks"] for p in c["parts"])
        for p in c["parts"]:
            p["text"] = re.sub(r"\s+", " ", p["text"]).strip()
        c["stem"] = re.sub(r"\s+", " ", c.get("stem", "")).strip()
        c["stop_pos"] = (int(c["stop"] // 10000), c["stop"] % 10000) if c["stop"] < 10 ** 9 else None
    return qs, n_pages


def files():
    out = {}
    for n in os.listdir(SRC):
        m = re.match(C.FILE_RE, n)
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
    return out


def main():
    crops = "--crops" in sys.argv
    pdfdata = "--pdfdata" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for d in (PDFDATA, IMG, os.path.dirname(OUT_JSON)):
        os.makedirs(d, exist_ok=True)
    allp, ok, nq = [], True, 0
    for (paper, series), fs in sorted(files().items(), key=lambda kv: (kv[0][0], CHRONO.index(kv[0][1]) if kv[0][1] in CHRONO else 99)):
        if "QP" not in fs or (only and f"{paper}-{series}" not in only) or series not in CHRONO:
            continue
        qp_path = os.path.join(SRC, fs["QP"])
        if f"{paper}-{series}" in getattr(C, "SKIP", {}):
            print(f"-- {paper} {series}: skipped ({C.SKIP[paper + '-' + series]})")
            continue
        qs, npg = parse_qp(qp_path)
        for m in getattr(C, "MANUAL", {}).get(f"{paper}-{series}", []):   # questions printed as pictures (no text layer)
            qs.append({"q": m["q"], "page": m["page"], "y": m["y0"], "stop_pos": (m["page"], m["y1"]), "marks": m["marks"], "stem": "",
                       "parts": [{"part": None, "marks": m["marks"], "text": m["text"]}], "section": m.get("section"), "option": m.get("option"),
                       "manual_regs": [(m["page"], m["y0"], m["y1"])]})
        qs.sort(key=lambda c: c["q"])
        qs = [c for c in qs if C.keep_item(paper, c)]
        good, msg = C.check_paper(paper, series, qs)
        ok &= good
        msl = []
        if "MS" in fs:
            msl, _ = K.parse_ms(os.path.join(SRC, fs["MS"]))
        ms_q = sorted({m[2] for m in msl})
        qnums = [c["q"] for c in qs]
        miss = [x for x in qnums if x not in ms_q]
        print(f"{'OK' if good else '!!'} {paper} {series:5s} questions={len(qs):2d} marks={sum(c['marks'] for c in qs):4d} {msg}"
              f"  ms_questions={len(ms_q)}{'  MS MISSING ' + str(miss) if miss and 'MS' in fs else ''}", flush=True)
        rec = {"paper": paper, "series": series, "label": K.series_label(series), "qp": fs["QP"], "ms": fs.get("MS"), "er": fs.get("ER"),
               "total": sum(c["marks"] for c in qs), "items": []}
        doc = pymupdf.open(qp_path)
        xoff = max(0, (doc[min(1, len(doc) - 1)].rect.width - 595.3) / 2)
        K.X0, K.X1, K.PX0, K.PX1 = 40 + xoff, 556 + xoff, 40 + xoff, 556 + xoff
        msdoc = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        for i, c in enumerate(qs):
            regs = c.get("manual_regs") or K.regions(doc, (c["page"], c["y"]), c["stop_pos"])
            subs = [{"part": p["part"], "marks": p["marks"], "text": p["text"]} for p in c["parts"]]
            item = {"id": f"{paper}-{series}-{c['q']:02d}", "q": c["q"], "marks": c["marks"], "essay": False, "stem": c["stem"],
                    "section": c["section"], "option": c["option"], "subs": subs,
                    "page": regs[0][0] + 1 if regs else c["page"] + 1, "pages": sorted({r[0] + 1 for r in regs})}
            if crops and regs:
                item["img"] = f"{item['id']}.png"
                item["size"] = K.render(doc, regs, os.path.join(IMG, item["img"]), x0=K.X0, x1=K.X1, nolines=not c.get("manual_regs"))
            pq, pms = [], []
            if pdfdata and regs:
                pq = K.print_regions_qp(doc, regs, [{"page": c["page"], "y": c["y"]}])
            if msdoc is not None:
                mine = [m for m in msl if m[2] == c["q"]]
                later = [m for m in msl if m[2] > c["q"]]
                if mine:
                    item["ms_page"] = mine[0][0] + 1
                    if crops or pdfdata:
                        st = (mine[0][0], mine[0][1] + 6)
                        sp = (later[0][0], later[0][1] + 6) if later else None
                        mregs = K.regions(msdoc, st, sp, top_default=40, skip_blank=False)
                        if not later:
                            mregs = mregs[:C.MS_LAST_PAGES]
                        if crops and mregs:
                            item["ms_img"] = f"{item['id']}-ms.png"
                            item["ms_size"] = K.render(msdoc, mregs, os.path.join(IMG, item["ms_img"]), x0=30, x1=msdoc[mregs[0][0]].rect.width - 25, zoom=1.3)
                        if pdfdata:
                            pms = K.print_regions_ms(msdoc, mregs, c["q"])
            if pq:
                with open(os.path.join(PDFDATA, item["id"] + ".json"), "w") as f:
                    json.dump({"q": pq, "ms": pms}, f, separators=(",", ":"))
            rec["items"].append(item)
            nq += 1
        doc.close()
        if msdoc:
            msdoc.close()
        allp.append(rec)
    if only and os.path.exists(OUT_JSON):
        old = [r for r in json.load(open(OUT_JSON, encoding="utf-8")) if f"{r['paper']}-{r['series']}" not in only]
        allp = sorted(old + allp, key=lambda r: (r["paper"], CHRONO.index(r["series"])))
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(allp, f, indent=1, ensure_ascii=False)
    print(f"{nq} questions;", "all totals OK" if ok else "SOME TOTALS WRONG")


if __name__ == "__main__":
    main()
