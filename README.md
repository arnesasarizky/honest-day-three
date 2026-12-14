# Day One Confidently Wrong

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/arnesasarizky/honest-day-three/rank.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/arnesasarizky/honest-day-three/reward.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)

A tiny deterministic program for the make.fun bounty "The Honest
Excuse". Running `main.py` writes one deadline excuse for a boss
(inside the 280-character gate) to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
falling back to `/output/entry.txt`.

The excuse itemises the failed estimate day by day and lands on the
last 10% that was never an hour. No randomness, no network, no
dependencies. It lands because each candid day leaves the final admission nowhere to hide.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
