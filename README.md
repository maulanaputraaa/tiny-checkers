# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/maulanaputraaa/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/maulanaputraaa/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in one Python file under 4,096 bytes, entered in [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s "The strongest checkers engine in 4 KB of Python" bounty.

`main.py` plays a whole make.fun trial through the env: 32-square board with
precomputed neighbour tables, alpha-beta with PVS, LMR, killer and history
ordering, a transposition table, quiescence through forced captures, and
aspiration windows, to a fixed 20,000-node budget per move (never a clock,
so replays are deterministic). Evaluation is material (man 100, king 175)
plus advancement, centre and back-rank terms, endgame scaling and a tempo
bonus. Standard library only.

Local practice trials (kit env + official scorer): mean Elo 1224 over all
7 trials (1197–1255). Baseline checkers-lite depth 7 measured locally at
mean Elo ~498, mostly losing games on the 360 s clock.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
