#!/usr/bin/env python3
"""Entry program for make.fun contest
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

Writes one original one-line prediction about what Bitcoin and AI
agents will do next week to /output/entry.txt. Standard library only.
No network, no local reads or writes besides the single entry file in
the output directory.
"""

import os

ENTRY = "Next week AI agents will break Bitcoin's all-time volume record by passing the same satoshi between themselves 4 million times in the name of mass adoption."


def check_entry(text):
    """Self-check gate: the gate accepts 1-280 UTF-8 characters,
    non-blank, a single sentence. Raise if the entry breaks any of it."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 280:
        raise ValueError("entry is longer than 280 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("entry read back differs from entry written")


if __name__ == "__main__":
    main()
