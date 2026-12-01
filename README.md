# Tiny Checkers — 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/erlansyahm90-code/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/erlansyahm90-code/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun)

`main.py` (4,088 bytes) is the whole engine: English draughts (OpenSpiel
dialect) in Python 3.13, standard library only. Negamax alpha-beta with
iterative deepening under a fixed node budget (12,000–20,000 nodes a move,
scaled by pieces left), quiescence through forced captures, transposition
table, killer + history ordering, and an incremental material + piece-square
evaluation with an endgame trade term. No clock, no unseeded randomness:
every trial replays byte-for-byte.

Local practice trials (final build): trial-0 Elo 1,244 / 1,277 (two runs),
trial-1 Elo 1,233 — average ~1,251; 0 time losses, max one move 889ms.
