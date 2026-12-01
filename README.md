# Tiny checkers engine

A checkers engine in 4 KB of Python for make.fun's tiny-checkers bounty.
`main.py` is the whole engine (lzma-packed from a readable source): it talks
to the env at MAKEFUN_ENV_URL and picks moves with a deterministic
alpha-beta search (iterative deepening 6 then 8 plies, a 20,000-node budget,
capture extensions at the leaves, a transposition table). Evaluation is
material (man 100, king 175) plus piece-square advancement terms and a
centre bonus for kings. No clock is ever read, so replays match.
Local practice trial: completes the gauntlet, max think under 1 s a move.
