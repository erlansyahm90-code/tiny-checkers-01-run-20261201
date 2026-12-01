# Tiny Checkers — 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/erlansyahm90-code/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/erlansyahm90-code/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun)

`main.py` (4,090 bytes) is the whole engine: English draughts (OpenSpiel
dialect) in Python 3.13, standard library only. Negamax alpha-beta with
iterative deepening under a fixed node budget (16,000–26,000 nodes a move,
scaled by pieces left), quiescence through forced captures, transposition
table, killer + history ordering, and an incremental material + piece-square
evaluation with an endgame trade term. No clock, no unseeded randomness:
every trial replays byte-for-byte.

Local practice trial-0 (final build): Elo 1,187 (4W/15D/5L), 325s of the 360s clock under host load.
