#!/usr/bin/env python3
"""Entry for make.fun's "Funniest Loading Screen Tip for Real Life Wins".

Writes one loading-screen tip about surviving everyday adult life to
entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output). The gate wants
UTF-8 text of 1-160 characters; the brief wants a single sentence of at
most 25 words, second person, fake-helpful, with one clean turn.
"""

import os
import sys

TIP = (
    "Tip: If the fitted sheet fits on the first corner, check again; "
    "you're dreaming and still at work."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("tip must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("tip must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"tip is {len(text)} chars, gate allows {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"tip is {len(words)} words, brief allows {MAX_WORDS}")
    if not text.endswith("."):
        raise ValueError("tip should read as one finished sentence")


def main() -> int:
    validate(TIP)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TIP)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != TIP:
        raise ValueError("read-back does not match the tip")
    print(f"entry.txt ready: {len(written)} chars, {len(written.split())} words -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
