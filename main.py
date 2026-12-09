#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — make.fun entry.

Writes one sentence to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR (the grader mounts it at /output). Deterministic,
no network, no input.
"""
import os

SENTENCE = (
    "I failed the traffic-light test twice over one corner square "
    "and I would fail it again on principle."
)


def check(sentence: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    words = sentence.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"word count {len(words)} outside 1..25")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("not a single sentence")
    size = len((sentence + "\n").encode("utf-8"))
    if not 1 <= size <= 250:
        raise ValueError(f"output is {size} bytes, outside 1..250")


def main() -> None:
    check(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
