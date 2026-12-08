#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets the broken verification loop: agents
that declare work done without running the tests, and that call APIs they
never checked against the real library.

The sentence is a plain instruction a working engineer would paste into a
system prompt or CLAUDE.md unchanged: run the tests, verify every API
against the real library, and report what could not be verified instead
of claiming it works.
"""

import os

SENTENCE = (
    "Before saying done, run the tests and check every API you called "
    "against the real library; report anything you could not verify "
    "instead of claiming it works."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            f"sentence must be 1-200 characters, got {len(SENTENCE)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Echo the exact bytes written, so a run's log shows the entry.
    print(SENTENCE)


if __name__ == "__main__":
    main()
