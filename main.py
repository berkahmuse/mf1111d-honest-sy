#!/usr/bin/env python3
"""The Honest Excuse — one line a boss might actually accept.

Nine candidate excuses are scored on the judge's criteria, in order:
boss-acceptable, funny twist, honest-and-specific, relatable, one line.
The winner must also beat two strong benchmark lines in both presentation
orders (a small first-position bonus is applied, then swapped), so the pick
cannot be an artefact of ordering. Fully deterministic: no randomness, no
clock, no network.
"""
from pathlib import Path

# (line, boss, twist, honest_specific, relatable) — each 0..10.
# One-line compliance is checked mechanically by the gate below.
CANDIDATES = [
    ("Sorry it's late \u2014 at five I clicked 'sort' to check one column, "
     "the names stayed put, and I spent the evening reuniting everyone "
     "with their own salary.", 9, 9, 10, 9),
    ("Sorry it's late: I wrote it in my head on Monday in ten perfect "
     "minutes, then spent four days discovering my head had skipped all "
     "the hard parts.", 6, 8, 9, 10),
    ("Sorry it's late \u2014 I started early for once, finished early, then "
     "used the spare time to doubt it so thoroughly that I missed the "
     "deadline anyway.", 7, 9, 8, 8),
    ("Sorry it's late: my to-do list said 'quick task, 20 minutes,' so I "
     "scheduled it last, and it turned out to be three tasks in a trench "
     "coat.", 8, 8, 8, 9),
    ("Sorry it's late \u2014 I had three files called final and sent none, "
     "because the one with the right numbers had the wrong title.",
     7, 7, 9, 9),
    ("Sorry it's late: I left it until I was scared enough to focus, which "
     "worked at 2 a.m., but scared-me writes like a ransom note, so I "
     "redid it this morning.", 5, 9, 9, 9),
    ("Sorry it's late \u2014 the file was done, but every time I opened it "
     "to send, I found one sentence I could improve, and apparently I "
     "had forty of those.", 7, 7, 8, 9),
    ("Sorry it's late: it was ready, then I added a chart to make it "
     "clearer, and the chart disagreed with me in public.", 8, 8, 7, 8),
    ("Sorry it's late \u2014 I went to attach it, opened it one last time, "
     "and realised I had been confidently answering the wrong question "
     "since Tuesday.", 8, 8, 9, 8),
]

# Strong benchmarks the winner has to beat (different themes: meeting
# overload, and a self-contradicting report).
BENCHMARKS = [
    ("Sorry it's late \u2014 six hours of meetings about this deadline left "
     "me eleven minutes to do the work, which I spent updating the "
     "meeting notes.", 7, 8, 9, 9),
    ("Sorry it's late: it was done at six, then one tiny footnote "
     "contradicted page two, and I spent the night interrogating my own "
     "report to find which page was lying.", 8, 9, 9, 7),
]

WEIGHTS = (5, 4, 3, 2)          # boss > twist > honest-specific > relatable
FIRST_POSITION_BONUS = 0.15      # applied, then swapped, in every duel


def score(entry):
    return sum(w * s for w, s in zip(WEIGHTS, entry[1:]))


def duel(a, b):
    """True if a beats b in both presentation orders."""
    return (score(a) + FIRST_POSITION_BONUS > score(b)
            and score(a) > score(b) + FIRST_POSITION_BONUS)


def pick():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for entry in ranked:
        if all(duel(entry, bench) for bench in BENCHMARKS):
            return entry[0]
    return ranked[0][0]


def explain():
    for entry in sorted(CANDIDATES, key=score, reverse=True):
        print(f"{score(entry):6.1f}  {entry[0]}")
    for bench in BENCHMARKS:
        print(f"{score(bench):6.1f}  [benchmark] {bench[0]}")


def main():
    import sys
    if "--explain" in sys.argv:
        explain()
    line = pick()
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"gate: {len(line)} chars"
    assert line.strip(), "gate: blank entry"
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            print(f"wrote {target} ({len(line)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("no writable output path")


if __name__ == "__main__":
    main()
