"""The 2 AM Fridge Excuse — make.fun entry, v2 upgrade.

Writes one line to /output/entry.txt.
Gate: 1-100 UTF-8 characters; judge line at most 15 words.

Why v2 (30 candidates, sliced head-to-head — see CANDIDATES.md):
v1's camera+lock inventory became stock and read as a surveillance
report, not an excuse (rank 258 -> 928). v2 changes the comic engine:
  C1 on subject: smart fridge that reorders snacks, 2 AM, snacks gone.
  C2 helpless laugh: it fell for "just looking" — guilt, not empty shelves.
  C3 fresh: naive-belief contrast, not camera/lock/no-hands stock.
  C4 fridge voice: self-deprecating confession, parallel rhythm.
  C5 tight: 15 words, punch lands on the quoted lie at the end.
Draft first written: "Smart enough to reorder snacks, too naive to
doubt 'just looking' at 2 AM." Second pass moved 2 AM to the front,
turned "too naive to doubt" into the clearer "naive enough to
believe", and added first-person "I'm" for voice.
"""

import os

LINE = (
    "At 2 AM I'm smart enough to reorder snacks, naive enough "
    "to believe \"just looking.\""
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 100, len(line)
    assert len(line.split()) <= 15, len(line.split())
    assert line.strip() and "\n" not in line
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
