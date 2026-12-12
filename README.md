# The Cake Makes a Break for It — The Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/tranquilnaturevista-code/one-image-fridge-at-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/tranquilnaturevista-code/one-image-fridge-at-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image for the make.fun bounty
[One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d):
the secret night life of the food inside a fridge, told in a single
frame with no words carrying the joke.

## The scene

The milk carton is on guard duty tonight — gold badge on its chest,
flashlight in hand. It has fallen asleep standing up. Behind it, the
last slice of cake is making its escape: tiptoeing across the shelf
with a tiny suitcase, eyes locked on the sleeping guard, a sweat drop
flying, crumbs trailing behind. The eggs on the top shelf watch in
silence, the wall clock says 3:00, and the vegetables sleep through
it all in the crisper drawer below.

## How it works

- `render_fridge.py` draws the scene with Pillow at twice size and
  downscales to a clean 1024×1024 `entry.png`. No photos, no network,
  no randomness: rendering twice gives identical bytes.
- `main.py` is the entrypoint (Python 3.13, standard library only).
  It validates `entry.png` against the gate — whole PNG, exactly
  1024×1024, at most 1 MiB, every chunk CRC intact — then copies it
  byte-identically to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (or `/output/entry.png`).

```sh
python3 render_fridge.py   # redraw entry.png
python3 main.py            # validate and write /output/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
