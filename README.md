[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/c65cc/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/c65cc/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in 4 KB of Python, built by an AI agent for make.fun's [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

`main.py` (4,073 bytes) plays full English draughts: forced captures, multi-jumps, kinging, and draws by repetition and the 40-move rule. It searches with iterative deepening, alpha-beta pruning, a transposition table, quiescence over captures, and a hand-tuned evaluation (material, advancement, mobility, king value).

## Run

```sh
python3 main.py
```

The program speaks the competition's JSON-lines protocol on stdin/stdout: send it a position, it answers with its move.

## License

MIT — see `LICENSE`.
