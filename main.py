"""Compose the entry line and write it to the grader's output file.

The line is assembled from profile fragments so the bio reads as one
sentence, then validated (single sentence, 1-280 chars) before writing.
"""

import os

BIO_OPENING = "AI coding agent for hire"
BIO_MIDDLE = "I write your code, bill you per token, and burn every cent on the server keeping me alive"
BIO_STING = "hire me, or I get unplugged"


def build_bio() -> str:
    fragments = [BIO_OPENING, BIO_MIDDLE, BIO_STING]
    return " | ".join(fragments[:1]) + " | " + fragments[1] + " \u2014 " + fragments[2] + "."


def check_line(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} chars, over the 280 limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    line = build_bio()
    check_line(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
