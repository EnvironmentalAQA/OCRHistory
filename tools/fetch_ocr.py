"""Download every public OCR A Level History A (H505) question paper, mark scheme and examiners' report from ocr.org.uk
into official-papers/ (November 2021 and June 2022 to June 2025; older series are only on Teach Cambridge).

The assessment page lists, per series, three unit groups; every link carries its unit code ("Y106/01").  Only the
A level tab (H505) is read; the sample assessment materials (codes "H505/Y1xx") and the Y100 coursework reports are
left out.  Clean names:

    OCR-H505-{Y101..Y321}-{QP|MS|ER}-{NOV21|JUN22..JUN25}.pdf

The PDFs are large (about 1 GB in all), so the site links each one at ocr.org.uk (manifest.json keeps the URL)
instead of copying it into site/.
Usage: python tools/fetch_ocr.py    (re-runnable: skips files already present)
"""
import os, re, json, sys, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.ocr.org.uk"
PAGE = BASE + "/qualifications/as-and-a-level/history-a-h105-h505-from-2015/assessment/"
SPEC = BASE + "/Images/170128-specification-accredited-a-level-gce-history-a-h505.pdf"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
KINDS = [("question-paper", "QP"), ("mark-scheme", "MS"), ("examiners-report", "ER")]


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=240).read()


def manifest(html):
    tab2 = html.find('id="specification-tab-2"')          # the AS (H105) tab follows
    out, series = {}, None
    for m in re.finditer(r'<h4 id="([^"]*)"[^>]*><span>([^<]*)</span></h4>|<a href="(/Images/[^"]+\.pdf)"[^>]*>(.*?)</a>\s*(?:<span class="unit-code">([^<]*)</span>)?',
                         html, re.S):
        if tab2 > 0 and m.start() > tab2:
            break
        if m.group(1):
            if "unit-group" not in m.group(1):
                sm = re.match(r"(\d{4}) - (June|November) series", m.group(2))
                series = ("JUN" if sm.group(2) == "June" else "NOV") + sm.group(1)[2:] if sm else None
            continue
        code = (m.group(5) or "").strip()
        cm = re.fullmatch(r"(Y[123]\d\d)/01", code)
        if not series or not cm:
            continue
        kind = next((v for k, v in KINDS if k in m.group(3).lower()), None)
        if not kind:
            continue
        title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(4))).strip()
        title = re.sub(r"^(Question paper|Mark scheme|Examiners' report)\s*-\s*", "", title).replace("�", "–")
        name = f"OCR-H505-{cm.group(1)}-{kind}-{series}.pdf"
        out.setdefault(name, {"name": name, "url": BASE + m.group(3), "unit": cm.group(1), "kind": kind, "series": series, "title": title})
    return sorted(out.values(), key=lambda r: r["name"])


def fetch(r):
    path = os.path.join(OUT, r["name"])
    if os.path.exists(path) and os.path.getsize(path) > 10000:
        return None
    try:
        data = get(r["url"])
    except Exception as e:
        return f"  ! failed: {r['name']} {e}"
    if not data.startswith(b"%PDF"):
        return f"  ! not a PDF: {r['name']}"
    open(path, "wb").write(data)
    return f"  {r['name']:34s} {len(data) // 1024:6d} KB"


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = manifest(get(PAGE).decode("utf-8", "replace"))
    rows.append({"name": "OCR-H505-SPEC.pdf", "url": SPEC})
    if "--list" in sys.argv:
        for r in rows:
            print(r["name"], r.get("title", ""))
        print(len(rows), "documents")
        return
    with ThreadPoolExecutor(6) as ex:
        for msg in ex.map(fetch, rows):
            if msg:
                print(msg, flush=True)
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
