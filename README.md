# STAND-IN

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/maezageryan-del/stand-in-stunt-double/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/maezageryan-del/stand-in-stunt-double/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

One line pitching an original game, for the [make.fun](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57) bounty **"Pitch a Game in One Line"**.

## The pitch

> STAND-IN: you're the hero's stunt double — take every arrow, fall and fireball meant for him; the one day you dodge, the legend dies.

133 characters, one line, nothing else — inside the 140-character gate with
room to spare, and short enough to win a byte tie-break against longer rivals.
You are not the hero. You are the
person the hero's legend is built on — every arrow, every fall, every
fireball was meant for him and landed on you. The game is the choice: keep
taking the hits, or dodge once and watch the legend die.

## How it works

`main.py` (Python 3, standard library only) writes that exact line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). No network, no
randomness — two runs produce byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
