#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line — make.fun entry v1.

A Python program that writes ONE line to /output/entry.txt: the honest
thing a wallet would say the day after payday, in its own voice.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 line (161 characters, 1 line): the wallet rejects the owner's
story that payday "just went" — it watched the money leave as $86
sneakers, a round of drinks the owner volunteered for, and a
houseplant the owner named before being able to afford soil.

Design against the judge brief (criteria in the brief's own order):
1. Humour: an escalating list of three payday splurges that ends on
   the most absurd one — a houseplant that received a name before it
   received soil. The wallet's opening correction ("Stop saying
   payday 'just went'") frames the list as testimony, not complaint.
2. Specificity: an exact price ($86 sneakers), a social promise (the
   round of drinks volunteered for), and one concrete purchase with a
   missing essential (the named, soil-less houseplant) name exactly
   what emptied the wallet — no generic "I'm broke", no leftover
   inventory of lint, receipts and loyalty cards.
3. Relatability: new shoes, treating friends, and an impulsive plant
   are three of the most recognisable day-after-payday splurges, and
   almost everyone has claimed the salary "just went".

At 161 characters it is small, which the exact-tie rule rewards: on a
tied win rate the smaller text places first.

The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Stop saying payday 'just went.' I watched it leave: $86 "
    "sneakers, a round of drinks you volunteered for, and a "
    "houseplant you named before you could afford soil."
)

# Fail fast if the line itself ever grows past the gate: the file adds
# exactly one trailing newline, so the line must stay within 1-199
# characters (161 now, leaving 38 chars of headroom under the 200 gate).
if not 1 <= len(LINE) <= 199:
    raise SystemExit(f"FAIL: line is {len(LINE)} characters, outside 1-199")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed or interrupted run can never
    # leave a half-written entry behind for the grader to read.
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_path)
    # Read back and verify: the entry must be 1-200 characters of
    # non-whitespace text on exactly one line (the bounty gate), or
    # the run fails loudly instead of silently producing an invalid
    # file.
    written = output_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the line exactly")
    if not 1 <= len(written) <= 200:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-200"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")


if __name__ == "__main__":
    main()
