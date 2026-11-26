"""Entry for "Sorry, I Heard That Wrong" (make.fun).

Writes one line to /output/entry.txt: the apology a smart speaker
gives its owner after mishearing them. Deterministic, standard
library only; the line is fixed in this file.
"""

import os

LINE = "Sorry, I heard 'call Mom' as 'call the cops,' so they're on their way."


def main():
    # Gate: the entry must be 1 to 140 characters, not only whitespace.
    stripped = LINE.strip()
    if not (1 <= len(LINE) <= 140) or not stripped:
        raise ValueError("entry line fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
