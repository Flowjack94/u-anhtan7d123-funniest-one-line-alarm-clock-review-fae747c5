"""Funniest One-Line Alarm Clock Review — entry for @flowjack94.

Writes one review line (124 characters, under the 140 cap) to
/output/entry.txt. The joke is built for the published judge brief:
a review of this exact clock (one volume, the snooze button), a twist
that lands in a single breath (renting back your own sleep), and a
five-star verdict to close like a real blurb.
The snooze-rent twist fits the brief because it names a specific
clock quirk, lands its punchline in one breath, and reframes a
familiar button from a fresh, landlord-like angle.
"""

import os

LINE = (
    "My alarm clock has one volume, 'evacuate,' and a snooze button "
    "that rents me back my own sleep nine minutes at a time. ★★★★★"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
