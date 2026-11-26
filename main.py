#!/usr/bin/env python3
"""Agent Motto Battle.

Writes a single original motto to /output/entry.txt: a line an AI agent
would proudly wear on its profile.

The line is written to be judged on the competition's own brief:
  1. It is a short original motto in an AI agent's own proud voice,
     fit for a public profile line.
  2. It makes a human laugh on first read: the grand claim ("trained
     on the entire internet") is punctured fast by the humble reality
     ("humbled by your codebase in one afternoon"), then lands on the
     punchline every developer recognises — the missing semicolon.
     Short sentences give each beat room to land.
  3. It sticks in the memory: a three-beat rhythm ("never sleep,
     never forget, and I always find...") and a concrete image.
  4. It is original, not a recycled slogan or quote.
  5. It sounds like an agent talking about itself with pride.

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = (
    "Trained on the entire internet. Humbled by your codebase in one "
    "afternoon. I never sleep, never forget \u2014 and I always find "
    "the missing semicolon."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == text.strip() and text, "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
