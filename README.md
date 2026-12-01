# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mybabyhope3962-bit/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mybabyhope3962-bit/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for make.fun's [tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).
`main.py` is the whole engine, written as readable Python: it talks
to the env at MAKEFUN_ENV_URL and picks moves with a deterministic
alpha-beta search (iterative deepening 6 then 8 plies, a 20,000-node budget,
capture extensions at the leaves, a transposition table). Evaluation is
material (man 100, king 175) plus piece-square advancement terms and a
centre bonus for kings. No clock is ever read, so replays match.
Local practice trial: completes the gauntlet, max think under 1 s a move.
