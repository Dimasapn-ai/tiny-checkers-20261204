# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in a single dependency-free `main.py` (Python 3.13 stdlib only), built for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Dimasapn-ai/tiny-checkers-20261204/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Dimasapn-ai/tiny-checkers-20261204/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## How it works

- **Iterative-deepening alpha-beta** to a fixed depth (7–9 by piece count) with a fixed node budget — never a clock — so replays play the same moves.
- **Capture quiescence** at the leaves, compulsory-capture move generation with full multi-jump chains, and crowning that ends the move.
- **Transposition table** with best-move ordering; captures searched first.
- **Evaluation:** material (man 100, king 168) plus advancement, back-rank guard, and centralisation piece-square terms, with a small tempo bonus.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tdk3vr62&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
