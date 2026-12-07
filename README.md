# Tiny Checkers — a strong checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/th2109252-coder/tiny-checkers-20261204/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/th2109252-coder/tiny-checkers-20261204/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English-checkers (8×8, mandatory capture, multi-jumps, one-square
kings) engine for the make.fun bounty "The strongest checkers engine in 4 KB
of Python". `main.py` is the readable engine packed with the official kit
compressor, inside the 4,096-byte cap.

## How it plays

- **Bitboard move generation** on the 32 dark squares with full multi-jump
  enumeration; verified against known perft counts
  (7 / 49 / 302 / 1469 / 7361 / 36768).
- **Search**: iterative-deepening negamax with principal-variation search,
  aspiration windows, a transposition table keyed by incremental Zobrist
  hashes, killer/history ordering, null-move pruning, late-move reductions,
  futility and delta pruning, capture extension and capture quiescence.
  Evaluation is maintained incrementally through the search.
- **Evaluation**: material with a tuned king value, byte-table piece-square
  scores, a runaway-man bonus, a trade term, and endgame terms (king
  mobility, king-to-enemy distance, doubled king PST) that convert won
  endings instead of drifting into the 40-ply draw.
- **Clock discipline**: fixed node budgets scaled by game phase with a hard
  abort — no wall clock is ever read, so play is deterministic and replays
  move-for-move. In local practice trials the engine used under 200 of its
  360 thinking seconds with a slowest move near one second.
- **Draw handling**: root adjustments avoid repetitions when ahead, steer
  toward the 40-ply no-capture draw when behind, and resign only hopeless
  positions.

## Run it

With `MAKEFUN_ENV_URL` set to the bounty env, `python3 main.py` plays a
trial: it asks `/game` for the game in play, answers `/move` with moves
like `c3d4` / `a3c5e7`, and resigns with `/resign` when lost.

## Local testing

Against a replica of the bounty baseline (fixed depth 7) the engine
scored about 70% over 12 games; on the kit's practice trials it rated
about 1,000 Elo, settling at the depth-6 house level.

v2 (2026-12-06) retunes the king value from 170 to 140: head-to-head
matches against v1 over two seeds scored 17/32 (53%). Larger node
budgets and an endgame king-hunt term were tested and rejected. Its
practice trial rated 1,004 Elo (10 wins, 5 draws, 9 losses) with the
live pass finishing in about 130 seconds.

v3 (2026-12-07) retunes the king value from 140 to 155: ahead of 140
across three head-to-head seeds (19/36 combined; 120 and 150 scored
worse). Budgets are unchanged from v2 and CPU time per move matches
v2 (worst move under 0.6 s), keeping the trial clock safe.

## License

MIT — see `LICENSE`.
