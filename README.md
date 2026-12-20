# The Funniest One-Line Excuse for Forgetting a Birthday

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rizalarkana77/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rizalarkana77/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

Everyone knows the drawer. The one where important things go to be
"safe" and are never seen again: spare keys, loose batteries, a card
bought months early by a version of you who had their life together.
This excuse is for that drawer — the birthday was not forgotten, it was
archived by an overconfident past self, and the archive has no index.

## The line

> I bought you a card in March, hid it somewhere safe, and now it's in witness protection with my spare keys and every good intention.

132 characters, inside the 200-character cap, on a single line.

## Running it

```sh
python3 main.py
```

The script checks the line first — non-empty, one line only, within the
cap — then writes it to `/output/entry.txt`, falling back to
`./output/entry.txt` if that folder is not writable. Standard library
only, no network, no dependencies to install.

Licence: MIT, full text in `LICENSE`.
