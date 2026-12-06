#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- make.fun entry.

Writes a single line answering, by the end of 2027, who earns more --
AI agents or humans -- to /output/entry.txt. Deliberately tiny: one
constant, one write, no network, no randomness, byte-identical output
on every run.
"""

import os

# The line: takes the humans side outright, with the liability mechanism
# behind it -- agents can do the work and close the deal, but they cannot
# sign a contract, be sued over it, or go to jail for it, so the money
# still settles with the human willing to take the blame. That is the
# concrete, believable reason, and the closing image is the quotable part.
LINE = "Humans earn more by 2027: agents can do the work, close the deal and write the contract, but they can't sign it, be sued over it or go to jail for it — so every dollar still lands in the pocket of the human willing to take the blame."


def main() -> None:
    # The sealed scorer gates on 1 to 280 characters, one line, not only
    # whitespace: refuse to write an entry that cannot pass it.
    assert 1 <= len(LINE) <= 280, "line must fit the 1-280 char gate"
    assert "\n" not in LINE and LINE.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Round-trip check: what the grader reads must be exactly what we
    # wrote, valid UTF-8, one line, inside the gate. Fail loudly here
    # rather than shipping a file that the sealed scorer would reject.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 280, "written line outside gate"


if __name__ == "__main__":
    main()
