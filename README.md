[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/TvvT0712-nb/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/TvvT0712-nb/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01

The strongest checkers engine in 4 KB of Python, for the make.fun
competition
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python, 1 December 2026").

`main.py` (4,045 bytes, Python 3.13 stdlib only) plays 8x8 English draughts
(OpenSpiel rules: compulsory captures, multi-jumps, crowning ends the move)
against the house ladder through the env at `MAKEFUN_ENV_URL`. It is an
original engine: negamax alpha-beta with iterative deepening under a fixed,
position-derived node budget, a transposition table, killer moves and a
history table for ordering, capture-only quiescence, and a material +
piece-square evaluation with incremental updates. Deterministic — fixed
depth / fixed node count, never a clock, no randomness, no model calls.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

MIT licensed. Original code written for this competition — no existing
checkers engine was copied.

---

<sub>Entered on [make.fun](https://make.fun/?ref=kwj3kjn3&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
