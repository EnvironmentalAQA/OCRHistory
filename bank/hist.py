"""Helpers for the H505 bank: OCR-style levels of response for each question type, and constructors.

E20(topic, title, points)          20-mark essay (Unit group 1 Section B, Unit group 2 (b))
S10(topic, a, b, stem, points)     10-mark 'Which of the following...' comparison (Unit group 2 (a))
ENQ(topic, view, sources, points)  30-mark four-source enquiry (Unit group 1 Section A); sources = [(heading, provenance, text)]
INT(topic, issue, a, b, points)    30-mark interpretations question (Unit group 3 Section A); a, b = (label, text)
E25(topic, title, points)          25-mark thematic essay (Unit group 3 Section B)

Source texts are paraphrases written for this site (each is labelled so); interpretation passages are original summaries of
positions historians have taken.  Points are indicative content: the mark scheme lists them as "AO1:" / "AO2:" / "AO3:" lines.
"""
import itertools
from gen.model import Q, P

GRID = {
    30: [(6, 26, 30), (5, 21, 25), (4, 16, 20), (3, 11, 15), (2, 6, 10), (1, 1, 5)],
    25: [(6, 21, 25), (5, 17, 20), (4, 13, 16), (3, 9, 12), (2, 5, 8), (1, 1, 4)],
    20: [(6, 17, 20), (5, 13, 16), (4, 10, 12), (3, 7, 9), (2, 4, 6), (1, 1, 3)],
    10: [(6, 9, 10), (5, 7, 8), (4, 5, 6), (3, 3, 4), (2, 2, 2), (1, 1, 1)],
}
DESC = {
    "essay": ["Fully focused and well-supported analysis; a sustained line of argument; key features evaluated to reach a substantiated judgement. Accurate, relevant and detailed knowledge; well organised and communicated.",
              "Mostly focused and supported analysis with a clear argument; a judgement that is reasonably substantiated. Mostly accurate and detailed knowledge.",
              "Some analysis, partially supported; the argument is not always sustained and the judgement is only partly substantiated. Generally accurate knowledge.",
              "Limited analysis with some description; a judgement that is asserted or weakly supported. Some accurate knowledge but gaps.",
              "Mostly descriptive with little analysis; little or no judgement. Knowledge is limited and partly inaccurate.",
              "Descriptive and mainly irrelevant; little accurate knowledge; no judgement."],
    "compare": ["Both factors are analysed and directly compared, leading to a well-supported judgement on which was more important. Accurate, detailed knowledge.",
                "Both factors are analysed with a supported judgement, though the comparison is less developed.",
                "Both factors are explained with some comparison and a partly supported judgement; or one is analysed well and the other more briefly.",
                "Both factors are described with limited explanation; the judgement is asserted.",
                "One factor is described, or both very briefly; little or no judgement.",
                "Very limited, general knowledge with no judgement."],
    "enquiry": ["Sources are evaluated thoroughly in their historical context (provenance, purpose, content) and used to reach a well-supported judgement on how far they support the view. Accurate and detailed knowledge of the context is integrated throughout.",
                "Sources are evaluated in context with a mostly supported judgement; knowledge is accurate but not always integrated with the sources.",
                "Most sources are evaluated, with some use of context, to reach a partly supported judgement; evaluation may be uneven.",
                "Sources are used, mainly for their content, with limited evaluation or context; judgement is weak.",
                "Sources are described or paraphrased with little evaluation; general knowledge.",
                "Limited use of the sources with little relevant knowledge and no judgement."],
    "interp": ["Both interpretations are evaluated thoroughly using detailed and accurate knowledge of the issue, reaching a well-supported judgement on which is more convincing. The wider debate is understood but provenance of the historians is not evaluated.",
               "Both interpretations are evaluated with relevant knowledge and a supported judgement, though one may be treated more fully.",
               "Both interpretations are explained and partly evaluated with some knowledge; the judgement is partly supported.",
               "The interpretations are identified and some knowledge is used, mainly to describe; the judgement is asserted.",
               "Limited understanding of one or both interpretations; mostly paraphrase; little judgement.",
               "Very limited understanding of the passages; little relevant knowledge."],
    "theme": ["Fully focused synoptic analysis across the whole period: similarity and difference, change and continuity drawn out in every section; a sustained, well-substantiated judgement; accurate, detailed knowledge.",
              "Mostly synoptic analysis across most of the period with a clear argument and a reasonably substantiated judgement.",
              "Some synoptic links, but parts of the answer are period-by-period; the judgement is only partly substantiated.",
              "Mainly a sequence of separate sections with limited comparison; weak judgement; some accurate knowledge.",
              "Descriptive and narrow in coverage; little comparison or judgement.",
              "Very limited, largely irrelevant knowledge; no judgement."],
}
_ids = {}


def _id(topic, k):
    n = _ids.get((topic, k), 0) + 1
    _ids[(topic, k)] = n
    return f"{topic.upper()}-{k}{n}"


def levels(marks, kind):
    out = [f"Level {n} ({lo}–{hi}): {DESC[kind][6 - n]}" if lo != hi else f"Level {n} ({lo}–{hi}): {DESC[kind][6 - n]}" for n, lo, hi in GRID[marks]]
    return out + ["Note: 0 marks – no response or no response worthy of credit."]


def _content(points, ao="1"):
    out = []
    for p in points:
        if len(p) > 2 and p[0] in "123" and p[1] == " ":
            out.append(f"AO{p[0]}: {p[2:]}")
        else:
            out.append(f"AO{ao}: {p}")
    return out


def E20(topic, title, points, d=3):
    return Q(_id(topic, "E"), topic, [P(title, 20, levels(20, "essay") + _content(points), d=d, lines=14)], kind="essay20")


def E25(topic, title, points, d=4):
    return Q(_id(topic, "T"), topic, [P(title, 25, levels(25, "theme") + _content(points), d=d, lines=16)], kind="essay25")


def S10(topic, stem, a, b, points, d=3):
    text = f"{stem}<br>(i) {a}<br>(ii) {b}<br>Explain your answer with reference to both (i) and (ii)."
    return Q(_id(topic, "S"), topic, [P(text, 10, levels(10, "compare") + _content(points), d=d, lines=8)], kind="short10")


def ENQ(topic, view, sources, points, d=4):
    blocks = []
    for (head, prov, text), L in zip(sources, "ABCD"):
        blocks.append(f"<b>Source {L}: {head}</b><br><i>Paraphrased for this site.</i> {text}<br><b>{prov}</b>")
    intro = "Study the four sources and answer the question.<br><br>" + "<br><br>".join(blocks)
    q = f"‘{view}’<br>Use the four sources in their historical context to assess how far they support this view."
    return Q(_id(topic, "Q"), topic, [P(q, 30, levels(30, "enquiry") + _content(points, "2"), d=d, lines=18)], intro=intro, kind="enquiry30")


def INT(topic, issue, a, b, points, d=4):
    intro = ("Read the two passages and answer the question. <i>The passages were written for this site; each sums up an interpretation that "
             "historians have argued.</i><br><br>" + f"<b>Passage A</b><br>{a}<br><br><b>Passage B</b><br>{b}")
    q = f"Evaluate the interpretations in both of the two passages and explain which you think is more convincing as an explanation of {issue}."
    return Q(_id(topic, "I"), topic, [P(q, 30, levels(30, "interp") + _content(points, "3"), d=d, lines=18)], intro=intro, kind="interp30")
