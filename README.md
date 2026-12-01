# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

[![make.fun bounty](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/sendycrypto67-lgtm/placard-from-3026/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/sendycrypto67-lgtm/placard-from-3026/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

A single deadpan museum wall card from the year 3026, explaining an ordinary
2026 household object — the vinyl shower curtain — to future archaeologists.

## The entry

> Shower curtain, vinyl, 2026: hung to keep bathwater in the tub, it clung
> to bathers, grew mold in its folds, and was replaced only when the smell
> could no longer be blamed on the drain.

185 characters, one sentence, in the flat official voice of a real curatorial
label: the object is named with its material and date, its habits are stated
exactly (it clung, it grew mold, it was replaced for a smell), and the joke
lands on its own without ever winking at the reader. Every claim in it is
literally true of a 2026 shower curtain, which is what keeps the deadpan
voice honest.

## How it works

`main.py` (standard library only, no network, deterministic) writes the
placard text to `/output/entry.txt`, then reads it back and asserts it is
byte-identical, 1–280 characters, a single line, and exactly one sentence.

```sh
python3 main.py
```
