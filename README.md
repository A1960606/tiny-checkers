# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/A1960606/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/A1960606/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers (8x8 English draughts) engine in 3,354 bytes of
pure-stdlib Python 3.13. Negamax alpha-beta search with a transposition
table, iterative deepening on a fixed node budget (12,000 nodes a move,
tapering as the game progresses — never a clock, never randomness),
capture quiescence at the horizon, and piece-square tables for men and
kings. On the kit's practice gauntlet it averaged about 1,096 Elo across
three trials, against roughly 800–840 for a 1:1 replica of the house
baseline (checkers-lite ported to 4 KB).

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

The engine polls the env at `MAKEFUN_ENV_URL`: it asks for the game in
play with `POST /game {}` and answers each `your_move` with one of the
legal moves via `POST /move`, until the env reports the trial is done.

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
