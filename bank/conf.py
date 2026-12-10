"""Everything specific to this site (OCR A Level History A, H505) that the shared generator in gen/ and tools/ needs."""
import json, os, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS, UNITS, UNIT_SEC, KW_SHARED

BOARD, BOARD_SITE = "OCR", "ocr.org.uk"
COPY = "© OCR (Cambridge University Press & Assessment)"
QUAL, SUBJ, CODE = "A level", "History A", "H505"
TITLE = "OCR A level History A"
BRAND = "OCR History A · H505"
QUALNAME = "OCR A Level History A (H505)"
PREFIX = "ocrhist:"
SLUG = "history"
MIN_PER_MARK = 1.8                      # 90 minutes for 50 marks
RATE_TEXT = "OCR's rate, about 1.8 minutes per mark"
MATERIALS_URL = "https://www.ocr.org.uk/qualifications/as-and-a-level/history-a-h105-h505-from-2015/assessment/"
SPEC_URL = "https://www.ocr.org.uk/qualifications/as-and-a-level/history-a-h105-h505-from-2015/specification-at-a-glance/"
FOOTER_EXTRA = " Source passages in this site's own questions are paraphrased or written for the site and labelled as such."
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21"]
PAPER_NAME = {u: f"{u} {t}" for u, t, _ in UNITS}
OPTION_WORD = "Section"
PAPER_WORD = "Unit group"
TOPIC_GROUP_PILL = True
KINDS = ("enquiry30", "essay20", "short10", "interp30", "essay25")
FILE_RE = r"OCR-H505-(Y\d{3})-(QP|MS|ER)-([A-Z0-9]+)\.pdf$"
COPY_OFFICIAL = False                   # ~1 GB of PDFs: link them at ocr.org.uk instead
QLAB_X = 62
MS_LAST_PAGES = 4
SKIP = {"Y314-JUN25": "OCR's link for this question paper serves the Y303 mark scheme"}
MANUAL = {   # Section B of these two papers is a picture without a text layer: typed from the page
    "Y104-NOV21": [{"q": 2, "marks": 20, "page": 3, "y0": 150, "y1": 192, "section": "B", "option": "England 1399–1455",
                    "text": "How successfully did Henry IV overcome the problems which he faced?"},
                   {"q": 3, "marks": 20, "page": 3, "y0": 192, "y1": 238, "section": "B", "option": "England 1399–1455",
                    "text": "'The main reason for discontent in 1450 was the behaviour and actions of the Duke of Suffolk.' How far do you agree?"}],
    "Y113-NOV21": [{"q": 2, "marks": 20, "page": 3, "y0": 150, "y1": 180, "section": "B", "option": "Britain 1951–1997",
                    "text": "How successful were Conservative economic policies during the period from 1951 to 1964?"},
                   {"q": 3, "marks": 20, "page": 3, "y0": 180, "y1": 215, "section": "B", "option": "Britain 1951–1997",
                    "text": "Assess the reasons why Thatcher won the 1979 election."}],
}

_man = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "official-papers", "manifest.json")
OFFICIAL_URL = {r["name"]: r["url"] for r in json.load(open(_man))} if os.path.exists(_man) else {}

TOPIC_PAST_NOTE = ("Every OCR question on this topic from the public papers (November 2021 to June 2025), newest first, shown as printed with its mark "
                   "scheme. Difficulty comes from the examiners' reports and the demand of the question.")
INDEX_HERO = ("Every unit of the H505 specification – the 13 British period studies with their enquiries, the 23 non-British period studies and the 21 "
              "thematic studies – with revision notes, quick checks, original exam-style questions (source enquiries, essays, 'which of the following' "
              "comparisons and interpretations) with OCR-style levels mark schemes, every real OCR question sorted by unit with its mark scheme, and mock "
              "papers built to each unit's structure. Every question carries a 1–5 difficulty rating.")
INDEX_NOTE = ("Students take ONE unit from each unit group (Y1, Y2 and Y3) plus the Y100 topic-based essay (coursework, 20%). The British and "
              "non-British units must not overlap in period with the thematic study's depth studies, and the course must cover at least 200 years.")
INDEX_JUMP = True
GROUP_SUB = {}
PAST_INTRO = ("Every public H505 paper (November 2021 and June 2022 to June 2025) with mark schemes and examiners' reports, unit by unit. "
              "Open a paper question by question to see each question's topic, difficulty and mark scheme. The PDFs open at ocr.org.uk.")
PAST_NOTE = ("Older series (2017–2020) are only on OCR's Teach Cambridge site. Y211 has no public paper. Examiners' reports cover the units most "
             "candidates sat.")
PAST_COMPACT = True
PAST_ROWS = {g: [(u, t) for u, t, _ in UNITS if int(u[1]) == g] for g in (1, 2, 3)}
MOCKS_INTRO = ("Practice papers built to each unit's structure: Unit group 1 – a four-source enquiry (30) and one essay from two (20), 50 marks in "
               "1 h 30; Unit group 2 – Question 1 or Question 2, each a 10-mark comparison and a 20-mark essay, 30 marks in 1 hour; Unit group 3 – an "
               "interpretations question (30) and two essays from three (25 each), 80 marks in 2 h 30.")
MOCK_HOW = "Follow the instruction for each section: one alternative where there is a choice, two of the three essays in Unit group 3 Section B. Every answer is marked by levels."
SPEC_NOTE = "Three examined units (Y1 25%, Y2 15%, Y3 40%) and the Y100 topic-based essay (20%, 3000–4000 words, centre-assessed)."
SEARCH_PLACEHOLDER = "e.g. Wolsey, Pilgrimage of Grace, collectivisation, Bismarck, Chartism, Home Rule"
BUILDER_EXAMPLE = "Y106 (both its topics)"
BUILDER_DEFAULT = 50

TECH = {
    "intro": "How H505 papers are marked and how to reach Level 6 (Unit group 1 and 2 essays) or Level 6 (Unit group 3).",
    "aos": [("AO1", "demonstrate, organise and communicate knowledge and understanding to analyse and evaluate key features of the period, reaching substantiated judgements about cause, consequence, change and continuity, similarity, difference and significance."),
            ("AO2", "analyse and evaluate appropriate source material, primary and/or contemporary to the period, within its historical context."),
            ("AO3", "analyse and evaluate, in relation to the historical context, different ways in which aspects of the past have been interpreted.")],
    "aos_note": "The enquiry (Y1 Section A) is AO1 + AO2; the essays are AO1; the interpretations question (Y3 Section A) is AO3. Every answer is marked by levels of response.",
    "types": [("Use the four sources in their historical context to assess how far they support this view. [30]", "Y1 Section A. Group the sources for and against the view; for each, use its provenance (author, date, purpose, audience, tone) and your own knowledge of the context to judge how far it really supports the view. Reach a judgement on the view itself."),
              ("Assess… / How far… / To what extent… [20]", "Y1 Section B and Y2 (b). An analytical essay: a clear line of argument, factors weighed against each other, and a supported judgement – not a narrative."),
              ("Which of the following was more important/had the greater impact…? (i)… (ii)… [10]", "Y2 (a). Explain BOTH factors with specific evidence, then compare them directly and reach a judgement on which was more important. Balance matters more than length."),
              ("Evaluate the interpretations in both of the two passages and explain which you think is more convincing… [30]", "Y3 Section A. Identify each passage's interpretation, test it against your own knowledge of the depth study (what supports it, what it leaves out), then judge which is more convincing. Do not evaluate the historians' provenance."),
              ("Thematic essay across the period [25]", "Y3 Section B. Synoptic: compare across the whole 100+ years, showing similarity and difference, change and continuity, not a chronological tour.")],
    "sections": [("Writing a top-level answer", "<ol><li>Answer the question set: name the key concept (causation, consequence, change, significance) in your first sentence.</li>"
                  "<li>Argue throughout: each paragraph opens with a judgement linked to the question and closes by weighing it.</li>"
                  "<li>Use precise evidence – dates, names, statutes, statistics – to support, not replace, the argument.</li>"
                  "<li>Reach a substantiated conclusion that follows from the paragraphs, e.g. by ranking factors or showing how they connect.</li></ol>"
                  "<p>For sources, examiners reward explaining <i>why</i> a source says what it does (its provenance and context), not stock comments on bias. "
                  "For thematic essays they reward comparison across the period in every paragraph.</p>")],
}


def paper_of(code):
    return int(code[1])


def keep_item(paper, c):
    return True


def check_paper(paper, series, qs):
    g = int(paper[1])
    marks = [c["marks"] for c in qs]
    want = {1: [30, 20, 20], 2: [30, 30], 3: [30, 25, 25, 25]}[g]
    return marks == want, f"{marks} (expect {want})"


def past_topics(it, paper):
    """Y1: Section A -> the unit's enquiry topic (shared for Y107/Y112), Section B -> its period topic; Y2/Y3 -> the unit."""
    u = paper
    if u[1] == "1":
        sec = (it.get("section") or "")[:1]
        if sec == "A" or it["q"] == 1:
            return [KW_SHARED.get(u, u.lower() + "-a")]
        return [u.lower() + "-b"]
    return [u.lower()]


def mock_plan(n):
    """(paper, unit, count) for every unit: as many sets as the bank can fill, up to n."""
    return [(int(u[1]), u, n) for u, _t, _ in UNITS]


def mock_layout(paper, unit, n):
    title = next(t for u, t, _ in UNITS if u == unit)
    base = {"id": f"{unit}-{n:02d}", "label": f"{unit} {title}", "setname": f"Set {n:02d}", "code": f"{unit}/01", "long": title,
            "footer": f"{unit}/01 practice set {n:02d}", "title": f"{unit}/01 {title}", "seed": int(unit[1:]) * 37}
    if paper == 1:
        enq = KW_SHARED.get(unit, unit.lower() + "-a")
        per = unit.lower() + "-b"
        base.update(total=50, minutes=90, time="1 hour 30 minutes", sub=f"A Level History A · practice set {n:02d} · 50 marks")
        base["plan"] = [{"head": f"Section A: {BY_SLUG[enq]['name']} – study the four sources and answer Question 1", "qid": "Q1", "kind": "enquiry30", "k": 1, "topics": [enq], "title": "Enquiry"},
                        {"head": f"Section B: {BY_SLUG[per]['name']} – answer EITHER (a) OR (b)", "qid": "Q2", "kind": "essay20", "k": 2, "topics": [per], "title": "Period study", "distinct": False}]
    elif paper == 2:
        t = unit.lower()
        base.update(total=30, minutes=60, time="1 hour", sub=f"A Level History A · practice set {n:02d} · 30 marks")
        base["plan"] = [{"head": "Answer Question 1 OR Question 2 – both parts (a) and (b)", "qid": "Q1", "kind": ["short10", "essay20"], "pair": True, "topics": [t], "title": ""},
                        {"qid": "Q2", "kind": ["short10", "essay20"], "pair": True, "topics": [t], "title": ""}]
    else:
        t = unit.lower()
        base.update(total=80, minutes=150, time="2 hours 30 minutes", sub=f"A Level History A · practice set {n:02d} · 80 marks")
        base["plan"] = [{"head": "Section A – read the two passages and answer Question 1", "qid": "Q1", "kind": "interp30", "k": 1, "topics": [t], "title": "Interpretations"},
                        {"head": "Section B – answer any TWO of (a), (b) and (c)", "qid": "Q2", "kind": "essay25", "k": 3, "topics": [t], "title": "Thematic essays", "distinct": False}]
    return base
