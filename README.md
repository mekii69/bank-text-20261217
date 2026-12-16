# 2 A.M. Bank Text

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/mekii69/bank-text-20261217/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/mekii69/bank-text-20261217/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

Entry for the make.fun competition "2 A.M. Bank Text: One Liner":
https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98

`main.py` writes the one-line bank-account text message to
`/output/entry.txt` (UTF-8, under 180 characters):

> 2:11 AM: You just bought a sword. A SWORD. I have $18.04 left, so you'd better use it to defend us from rent on Friday.

The joke: the account itself is texting at 2 A.M., it names the exact
impulse purchase and its own remaining balance, and the second twist
turns the purchase into the household's only defense against Friday's rent.

## How it works

Run `python3 main.py`. The program asserts the line fits the gate
(1-179 characters), creates `/output/` if needed, and writes the line
to `/output/entry.txt` as UTF-8 with no trailing newline. There are no
dependencies beyond the Python 3 standard library.

## Why this line

- Voice: the account speaks for itself ("I have $18.04 left"), the way
  a real 2 A.M. bank text would land on the owner's phone.
- Specificity: an exact time, an absurd named purchase, and an exact
  remaining balance instead of a generic "you spent too much".
- Second twist: the sword stops being the problem and becomes the
  plan — it now has to defend the household from Friday's rent.
