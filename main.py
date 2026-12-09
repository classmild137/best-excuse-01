#!/usr/bin/env python3
"""Best Excuse Wins entry for make.fun bounty
u-cukimbekk-best-excuse-wins-ff0b70e9.

The program writes one line, 1-140 characters, to /output/entry.txt:
the funniest excuse for missing a deadline, in a single sentence.

The joke: the deadline was not missed through laziness but through a
laptop that updated itself at midnight, restarted, and then had the
cheek to greet its owner with "you're welcome" — as if it had done
them a favour. Specific, sayable out loud, a sharp turn at the end,
and tight: every word carries weight.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.

The line is also checked here to be exactly one sentence: the task
asks for a single sentence, so a stray extra period would weaken it
against the judge's first criterion (stays on the subject, one line).
"""

import os
import re

LINE = (
    "I was on track until my laptop updated itself at midnight, "
    "restarted, and greeted me with 'you're welcome'."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 139 characters.
    assert 1 <= len(LINE) <= 139, "entry line outside 1-139 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"
    # Exactly one sentence: one sentence-terminating mark, at the end.
    assert len(re.findall(r"[.!?]", LINE)) == 1, "entry must be one sentence"
    assert LINE.rstrip().endswith((".", "!", "?")), "sentence must end with terminator"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 chars"
    print(f"wrote {path} ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
