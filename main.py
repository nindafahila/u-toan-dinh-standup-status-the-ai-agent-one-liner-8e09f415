#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one daily-standup status line, in an AI agent's own voice, to
/output/entry.txt: what it shipped, what it is working on, and what is
blocking it, with a real punchline. The text is fixed and deterministic,
so two runs of this program produce the same file.
"""

import os

# One line, 135 characters: shipped / working on / blocked, with a punchline.
LINE = (
    "Shipped the retry queue, now wiring the dashboard; blocked: "
    "my context window is at 98% and the human just pasted a 4,000-token ticket."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"standup line is {len(text)} characters, must be 1-160")
    if text != text.strip() or not text.strip():
        raise SystemExit("standup line must not be blank or padded")
    path = "/output/entry.txt"
    # Written with no trailing newline: the gate counts the file's
    # characters, so the file holds exactly the line, nothing more.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
