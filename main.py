#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM (cap 139 characters).

Gemini (gemini-4-neon) gave a candidate round on 2026-12-21; its
slot-machine door idea was fine, but the pickle-and-ranch lasagna
was funnier. I rewrote by hand as a cold order: close the door.
Hand-written 2026-12-21.
"""
import os
from pathlib import Path

# Order first, ingredients second, checking last.
# Revised once by hand: 'assembling' over 'turning'.
LINE = ("Close the door. The pickle and the expired ranch are "
        "not assembling into a lasagna, no matter how often "
        "you check.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 139, len(line)
    assert "lasagna" in line and "ranch" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
