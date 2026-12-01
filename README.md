# Tiny Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xexdartono-prog/makefun-tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xexdartono-prog/makefun-tiny-checkers-01-run-20261201/reward.svg)

A checkers engine in at most 4,096 bytes of Python for the
[tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
on [make.fun](https://make.fun/r/6k6wxasr).

`main.py` plays English draughts through the env at `MAKEFUN_ENV_URL`:
iterative-deepening alpha-beta search with a transposition table, move
ordering by captures and history, capture quiescence, and a
material/mobility/advancement evaluation, all under a fixed node budget
(no clock, no unseeded randomness).
