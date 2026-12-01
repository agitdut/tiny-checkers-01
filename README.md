# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/agitdut/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/agitdut/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python, for the make.fun bounty
`tiny-checkers-01-run-20261201`: a single dependency-free `main.py`
(Python 3.13, stdlib only) that plays 8x8 English draughts against the
house ladder through the env at `MAKEFUN_ENV_URL`.

## Engine

- Bitboard move generator: compulsory captures, multi-jumps with the
  same piece, crowning ends the move, kings move one square diagonally.
- Alpha-beta search with quiescence through forced captures,
  transposition table, and move ordering (TT move, captures first).
- Evaluation: material (man 100, king 175) plus piece-square terms for
  men and kings.
- Iterative deepening to a fixed node budget per move — never a clock,
  no unseeded randomness — so a replay plays the same moves.

## License

MIT — see [LICENSE](LICENSE).
