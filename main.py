#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
brutally honest restart popup that arrives mid-work. The joke is in
the timing the popup confesses to -- it waited for the worst possible
moment -- and in the two buttons, where "remind me later" is exposed
as "remind me during the presentation". No trailing newline: the
gate counts every character.
"""

import os

LINE = (
    "Restart required to fix a printer driver you don't own: we "
    "waited for your 40 unsaved tabs, expiring flight price, and "
    "half-written boss apology. [Restart now] [Remind me during "
    "the presentation]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
