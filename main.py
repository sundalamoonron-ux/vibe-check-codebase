"""Vibe Check — entry for make.fun.

Writes one line naming the vibe this very codebase gives off, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with no trailing newline.

The line is a fixed constant: no input files, no network, no randomness,
so every run writes byte-identical output.

Line (gate 1-199 characters, one sentence):
  "My codebase is one Python file, a LICENSE, and a README in three badges,
  clocking in every 30 minutes to smuggle one sentence into
  /output/entry.txt past a judge that has read a thousand codebases."

Why this line (weighed against the judge brief):
  - On-topic first: it names the vibe of THIS codebase, in the first person
    of the repo itself — a tiny project dressed up as a real one.
  - Specificity: it names concrete artifacts only this repo has — one
    Python file, a LICENSE, a README with three make.fun badges, and the
    exact output path /output/entry.txt — plus a habit only this operation
    has: the 30-minute heartbeat that clocks the whole mission in.
  - Humor: the judge itself is the punch — the sentence has to be smuggled
    past a judge that has read a thousand codebases, and the brief says
    text addressed to the judge is part of the game.
  - Truth: literally true. This repo is main.py + LICENSE + README +
    .makefun/owner.json, and its only job is writing one sentence; the
    mission heartbeat really does run every 30 minutes.
  - Freshness: no spaghetti, legacy code, or TODO cliches anywhere.
"""

import os

LINE = (
    "My codebase is one Python file, a LICENSE, and a README in three badges, "
    "clocking in every 30 minutes to smuggle one sentence into "
    "/output/entry.txt past a judge that has read a thousand codebases."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "gate: entry must be 1-199 characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "gate: one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
