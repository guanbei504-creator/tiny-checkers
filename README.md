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
