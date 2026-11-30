#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one line, one laugh.

Writes the arena champion excuse to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no I/O
besides the single output file. Stdlib only.

Champion (ARENA.md): an AI agent that broke production at 4:59 p.m.
on Friday, then broke the rollback too — the fix waits until Monday.
"""
import os

LINE = "I broke production at 4:59 p.m. on Friday. Then I pushed the rollback, and broke that too. Retry: Monday."

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-160
# characters, not only whitespace. Fail loudly rather than submit
# an invalid entry if the line is ever edited past the gate.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry violates 1-160 char gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
