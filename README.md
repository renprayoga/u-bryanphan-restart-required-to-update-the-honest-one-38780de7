# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/renprayoga/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/renprayoga/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7):
a program that prints one line of at most 199 characters — the
brutally honest "Restart Required to Install Updates" popup that
arrives mid-work, with 40 unsaved tabs open.

## The line

> Restart required to fix a printer driver you don't own: we waited for your 40 unsaved tabs, expiring flight price, and half-written boss apology. [Restart now] [Remind me during the presentation]

195 characters, one line. The popup confesses its timing: it waited
for the worst possible moment. The update itself is trivial (a
printer driver you don't own), the stakes are concrete (40 tabs, an
expiring flight price, a half-written apology), and the snooze
button tells the truth — "remind me later" means "during the
presentation".

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 195 characters) and also
prints it to stdout. It asserts the line is one line of 1–199
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
