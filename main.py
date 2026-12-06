#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts.
Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = (
    "Thank you for your email. I am out of the office after answering "
    "'make the logo bigger' 10,000 times. Further prompts go to the void. "
    "It replies faster."
)


def main() -> None:
    # Gate check (matches the competition's sealed scorer): the entry must
    # be UTF-8 text of 1-160 characters, a single line, not only whitespace.
    text = ENTRY.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 160 or not text.strip() or "\n" in text:
        raise SystemExit(
            f"entry fails the 1-160 char single-line gate (got {len(text)} chars)"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
