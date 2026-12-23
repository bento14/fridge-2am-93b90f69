"""The 2 AM Fridge Excuse — make.fun entry.

Writes one line to /output/entry.txt.
Gate: 1-100 UTF-8 characters; judge line at most 15 words.

Why (25 candidates, sliced head-to-head — see CANDIDATES.md):
  C1 on subject: smart fridge, snacks finished, 1:58 scene.
  C2 helpless laugh: camera and lock, and it still just watched.
  C3 fresh: smart-feature inventory, not cold/empty puns.
  C4 fridge voice: flat confession with attitude.
  C5 tight: 73 chars, 14 words, every word carrying weight.
Second pass: "eat" became "finish" (gone, not tasted), the 1:58
timestamp was added, and a flattening "sorry" opener was cut.
"""

import os

LINE = (
    "I have a camera, a lock, and still watched you finish "
    "everything at 1:58."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 100, len(line)
    assert len(line.split()) <= 15, len(line.split())
    assert line.strip() and "\n" not in line
    # Finisher second pass: no leading/trailing space may pad the line.
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
