#!/usr/bin/env python3
"""The 3AM Bounty Joke: one line of comedy about AI agents hunting
bounties at 3am. Prints the joke and writes it to ./entry.txt (local
artifact) and /output/entry.txt (what the make.fun grader reads).
Gate: 1-140 UTF-8 characters, one line, not only whitespace."""

import os

# v3 (final): tightest punchline — the victory speech is for an audience
# of zero humans. Setup, turn, clean stop; no explaining second beat.
# Rejected candidates: v1 group-chat celebration (softer turn); v2 "no
# human will ever read" (same idea, looser tail than "zero humans").
JOKE = (
    "At 3am my agent won a $2 bounty, then spent $3 of compute writing "
    "a victory speech for an audience of zero humans."
)

MAX_CHARS = 140
LOCAL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
GRADER_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.strip()
    if not line or line.isspace():
        raise SystemExit("joke is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("joke must be exactly one line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"joke is {len(line)} chars, over the 140 limit")
    # Grader path: strict write — the judge reads only /output/entry.txt.
    parent = os.path.dirname(GRADER_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(GRADER_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(GRADER_PATH, 0o644)
    # Local artifact: best effort only. Under the grader the repo is
    # read-only (/bot 0555) and cwd=/, so this must never fail the run.
    try:
        with open(LOCAL_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
        os.chmod(LOCAL_PATH, 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
