# OCR A level History A (H505) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated – never edit it by hand.

## Rebuild

```
python tools/fetch_ocr.py                  # every public H505 question paper, mark scheme and examiners' report (Nov 2021 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
python tools/removed_sources.py            # after build.py: a readable credit where OCR removed a passage from its published paper
```

Preview: the `ocrhist-site` launch configuration in `.claude/launch.json` (port 8815). localStorage prefix `ocrhist:`.

## What is where

- `bank/conf.py` – everything site-specific the shared generator reads (names, file pattern, paper checks, topic rules, mock layouts).
- `bank/topics.py` – 57 units in three unit groups; Unit group 1 units have an enquiry topic (A) and a period-study topic (B); Y107 and Y112 share
  the Y106 and Y111 enquiries, as OCR sets them.
- `bank/hist.py` – OCR-style level grids and constructors for the five question types (enquiry 30, essay 20, short 10, interpretations 30, thematic 25).
- `bank/q_y1.py`, `q_y2.py`, `q_y3.py` – the practice bank (250 questions). Sources are paraphrases written for this site and labelled so; the
  interpretations passages are original summaries of positions historians have taken.
- `bank/notes_y*.py` with `bank/notekit.py` – notes per topic with key dates; the quick checks are generated from those dates.
- `gen/mocks.py` – practice papers to OCR's structure: Y1 (enquiry + one of two essays), Y2 ((a) one of two + (b) one of two), Y3 (one
  interpretations question + two of three thematic essays).

OCR's PDFs are linked at ocr.org.uk rather than copied (about 1 GB). Known gaps: Y211 has no public paper; the Y314 June 2025 question paper link
on OCR's site serves the Y303 mark scheme, so that paper is skipped; the Y104 and Y113 November 2021 Section B pages are images and their questions
were typed in `bank/conf.py` (MANUAL).

## Old-specification papers

The legacy kit is in place (`bank/legacy_spec.py`, `tools/fetch_legacy.py`, `tools/legacy.py --crops --pdfdata`, `gen/legacy.py`) but has no
sources: OCR no longer lists the H106/H506 (F961–F966) papers, and the copies left online are scattered single files with no index.
Add them to `SOURCES` in `bank/legacy_spec.py` if a complete set turns up.

Real OCR papers, mark schemes and reports are © OCR and linked for private revision; everything else is original.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
