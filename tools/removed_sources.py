"""OCR took some passages out of its published papers for copyright and left only a credit in 4pt type, often running off
the page.  This prints that credit in readable type under the question: the book, the pages, the first and last lines.

data/removed_sources.json: {item id: {"qp": pdf, "body": [[page, y0, y1], ...], "note": [credit, ...]}}
Run after tools/past.py --crops --pdfdata and build.py (re-runnable):  python tools/removed_sources.py
"""
import json, os, sys, textwrap
import pymupdf
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.dirname(os.path.abspath(__file__))]
import pdfkit as K
from gen import printimg

SITE = os.path.join(ROOT, "site")
PAST = os.path.join(ROOT, "data", "past.json")
LABEL = "OCR removed the text of these from its published paper (copyright). Where to find them:"


def note_block(notes, W, zoom):
    f = ImageFont.load_default(10.5 * zoom)
    n = int((W - 24 * zoom) / f.getlength("abcdefghij klmnopqrstuvwxyz") * 27)
    lines = [l for t in notes for l in textwrap.wrap(t, n) + [""]][:-1]
    lh, bar = int(15 * zoom), int(24 * zoom)
    im = Image.new("L", (W, bar + lh * len(lines) + int(16 * zoom)), 236)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, bar), fill=90)
    d.text((8 * zoom, 5 * zoom), LABEL, fill=255, font=ImageFont.load_default(11 * zoom))
    for i, l in enumerate(lines):
        d.text((10 * zoom, bar + 8 * zoom + i * lh), l, fill=0, font=f)
    return im


def cut_black(im):
    """Some removed texts are solid black boxes: keep a strip of each."""
    out, run = [], 0
    for y in range(im.height):
        run = run + 1 if sum(im.crop((0, y, im.width, y + 1)).histogram()[:60]) > im.width * 0.85 else 0
        if run <= 24:
            out.append(y)
    new = Image.new("L", (im.width, len(out)), 255)
    for i, y in enumerate(out):
        new.paste(im.crop((0, y, im.width, y + 1)), (0, i))
    return new


def main():
    spec = json.load(open(os.path.join(ROOT, "data", "removed_sources.json"), encoding="utf-8"))
    papers = json.load(open(PAST, encoding="utf-8"))
    items = {i["id"]: i for p in papers for i in p["items"]}
    for id_, s in spec.items():
        doc = pymupdf.open(os.path.join(ROOT, "official-papers", s["qp"]))
        png = os.path.join(SITE, "past", items[id_]["img"])
        K.render(doc, s["body"], png)
        top = cut_black(Image.open(png).convert("L"))
        low = note_block(s["note"], top.width, 1.5)
        im = Image.new("L", (top.width, top.height + 12 + low.height), 255)
        im.paste(top, (0, 0))
        im.paste(low, (0, top.height + 12))
        im.quantize(colors=16).save(png, optimize=True)
        items[id_]["size"] = list(im.size)
        js = os.path.join(SITE, "pdfdata", id_ + ".js")
        head, body = open(js, encoding="utf-8").read().split("]=", 1)
        data = json.loads(body.rstrip().rstrip(";"))
        b = note_block(s["note"], 1032, 2.0)
        data["q"] = data["q"][:len(s["body"])] + [{"w": b.width, "h": b.height, "z": 2.0, "d": printimg.encode(b), "l": []}]
        with open(js, "w", encoding="utf-8") as f:
            f.write(head + "]=" + json.dumps(data, separators=(",", ":")) + ";\n")
    with open(PAST, "w", encoding="utf-8") as f:
        json.dump(papers, f, indent=1, ensure_ascii=False)
    print(len(spec), "questions given their credits")


if __name__ == "__main__":
    main()
