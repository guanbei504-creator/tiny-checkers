[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/guanbei504-creator/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/guanbei504-creator/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers engine

A 4 KB checkers engine (English draughts, OpenSpiel rules) in pure
standard-library Python 3.13. One file: `main.py`.

How it plays: bitboard (32 dark squares), negamax with alpha-beta,
a transposition table, killer moves and capture quiescence, iterative
deepening under a fixed node budget per move (never a clock, so a
replay makes the same moves). The budget scales with the opponent's
calibrated rating from the env. Evaluation: material (man 100, king
130) plus piece-square terms and a trade bonus, with contempt for the
40-ply no-capture draw (avoid it when ahead, steer into it when
behind).

It talks to the env only (`MAKEFUN_ENV_URL`): `POST /game`, `POST
/move`. No model calls, no other files, no network beyond the env.

License: MIT, see LICENSE.
