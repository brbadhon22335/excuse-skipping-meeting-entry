"""The Funniest Excuse for Skipping a Meeting.

Writes one line - the funniest excuse for skipping a meeting - to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "I have to skip \u2014 my neighbour's parrot learned my voice "
    "and is answering my work emails as me."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, must be 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
