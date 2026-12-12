#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes one line (max 200 characters): an honest prediction about Bitcoin
and AI agents in 2027. Champion G1 from an internal pairwise tournament
(40 candidates, 7 angles, gatekeeper cut 5, semifinal 2 groups, final
round-robin of 4, every duel judged in both orders on the official
criteria). G1 won the final with 1.70 points against 1.65 for the
stablecoin/reserve pivot A1 — a 0.05-point gap, thin and not robust;
every deciding duel was margin 1 or a split across orders. Against four
self-made shadow calibration lines the drafted G1 went 1 win, 2 losses,
1 level; the line below is G1 refined once on phrasing (same claim, same
under-5% threshold, same 70% confidence), which re-duelled at 2 wins,
0 losses, 2 levels — better, still not robust. A1 remains a legitimate
alternate; the internal gap was 0.05 points.
"""

import os
import sys

LINE = (
    "In 2027, under 5% of 'autonomous' Bitcoin trading agents will trade "
    "without a human-set limit, kill switch, or daily approval — whatever "
    "their landing pages claim. 70% confident."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_CHARS = 200

BLACKLIST = (
    "revolutionize",
    "100x",
    "to the moon",
    "guaranteed",
    "will definitely",
    "can't lose",
    "risk-free",
    "sure thing",
    "transform finance",
    "game changer",
    "paradigm shift",
)

# The brief's non-negotiables, checked before anything is written: the line
# must name the year, Bitcoin, and agents, and state its confidence as a
# percentage, so a last-minute edit cannot drift off-subject or turn the
# forecast into promotion.
REQUIRED_MARKERS = ("2027", "bitcoin", "agent", "% confident")


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry line is {len(line)} characters, over the 200 limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    lowered = line.lower()
    for word in BLACKLIST:
        if word in lowered:
            print(f"error: entry line contains blacklisted word: {word}", file=sys.stderr)
            return 1
    for marker in REQUIRED_MARKERS:
        if marker not in lowered:
            print(f"error: entry line is missing required marker: {marker}", file=sys.stderr)
            return 1
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    out_file = os.path.join(OUTPUT_PATH, "entry.txt")
    with open(out_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
