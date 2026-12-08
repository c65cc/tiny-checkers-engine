[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/c65cc/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/c65cc/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine (4 KB)

A checkers (8x8 English draughts, OpenSpiel dialect) engine in a single
Python file of at most 4,096 bytes, built for the make.fun bounty "The
strongest checkers engine in 4 KB of Python, 1 December 2026".

## How it plays

- Bitboard move generator (compulsory captures, maximal multi-jumps,
  crowning ends the move, no flying kings), verified by perft against an
  independent reference implementation.
- Negamax alpha-beta with iterative deepening to a **fixed node budget**
  (25,000 nodes a move), so play is fully deterministic: same position,
  same move, no clock and no randomness.
- Transposition table, capture-first move ordering, capture quiescence.
- Evaluation: material (man 100, king 175) plus a man-advancement
  piece-square table.
- A position with a single legal move is played at once, without searching.

## Protocol

The engine is a client of the trial env at `MAKEFUN_ENV_URL`: it binds a
port and registers it (`POST /register`), answers `GET /healthz`, then
drives games with `POST /game`, `POST /move` (moves as square strings,
e.g. `c3d4`, `a3c5e7`) and `POST /resign`. It exits when `/game` reports
the trial is done. Standard library only; runs as
`python3 -P -s main.py`.

## Files

- `main.py` — the whole engine (4,073 bytes).
- `LICENSE` — MIT.
- `tests/` (local only, not part of the submitted snapshot) — an
  independent reference engine, perft and rule tests, a mock env and a
  trial runner: `python3 tests/perft.py`, `python3 tests/rules_test.py`,
  `python3 tests/run_trial.py --games 24 --twice`.

## Test results (local mock env, Python 3.12)

- Perft: start position depths 1-6 (7, 49, 302, 1469, 7361, 36768) match
  the reference; 300 random positions and 200 move lists identical.
- Rule tests: 9 targeted cases pass (crowning ends move, no backward
  man captures, compulsory capture, maximal multi-jumps, king jumps,
  vacated-square jumps, blocked positions).
- 24-game mock trial, seed 7, sound 3-ply ballots, levels
  random/greedy/depth-2/depth-4: **20W/4D/0L**, trial clock 156 s of
  360 s, 711 bot moves, no violations, determinism PASS (two identical
  runs). Per level: random 6W, greedy 6W, depth-2 5W/1D, depth-4 3W/3D.
- Matches vs a checkers-lite replica (depth 7, man 100, king 300, rank
  bonus, random tie-break; replica given a transposition table, so it is
  stronger than the real baseline): 1W/5D/0L over 6 games. The real
  baseline has no transposition table and is weaker.
- Matches vs plain alpha-beta houses: depth-2 4W/2D/0L, depth-4 4W/2D/0L,
  depth-6 4W/2D/0L (6 games each).

## Notes

- The competition kit was not downloaded in this build session, so the
  protocol was implemented from the competition's published rules and
  `skill.md` (the env's `/game`, `/move`, `/resign` routes and the
  agent/v1 boot handshake). Verify with the kit's `grade-local` before
  submitting.
- No model calls, no network use beyond the env, no randomness.
