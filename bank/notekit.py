"""Build Note objects and date-based quick checks (M) from compact per-topic data.

topic(slug, overview, dates, themes, exam, mistakes)
  dates   [(date, event)] in order – shown as a key-dates table and used for quick checks
  themes  [(heading, [bullets])]
  exam    bullets on how the unit is examined
Quick checks: for each dated event, "Which of these happened in <date>?" with three other events from the same topic as distractors,
and "When did <event>?" with three other dates – so every check is built from facts stated in the notes.
"""
import random
from gen.model import Note, M

class Kit:
    def __init__(self):
        self.NOTES, self.MCQS = [], []

    def __call__(self, *a, **k):
        topic(self.NOTES, self.MCQS, *a, **k)


def topic(NOTES, MCQS, slug, overview, dates, themes, exam, mistakes, checks=6):
    secs = [("Overview", overview if isinstance(overview, list) else [overview])]
    secs += [("Key dates", [f"<b>{d}</b> – {e}" for d, e in dates])]
    secs += list(themes)
    secs += [("How it is examined", exam)]
    NOTES.append(Note(slug, secs, keys=[(d, e) for d, e in dates], mistakes=mistakes))
    rng = random.Random(slug)
    idx = list(range(len(dates)))
    rng.shuffle(idx)
    n = 0
    for k, i in enumerate(idx):
        if n >= checks or len(dates) < 4:
            break
        d, e = dates[i]
        others = [j for j in range(len(dates)) if j != i and dates[j][0] != d]
        if len(others) < 3:
            continue
        pick = rng.sample(others, 3)
        if k % 2 == 0:
            opts = [e[0].upper() + e[1:]] + [dates[j][1][0].upper() + dates[j][1][1:] for j in pick]
            stem = f"Which of these happened in {d}?"
        else:
            opts = [d] + [dates[j][0] for j in pick]
            stem = f"When did this happen: {e}?"
        if len(set(opts)) < 4:
            continue
        MCQS.append(M(f"{slug.upper()}-M{n + 1}", slug, stem, opts, "A", d=2, why=f"{d}: {e}."))
        n += 1
