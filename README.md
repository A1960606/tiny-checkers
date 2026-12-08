# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/A1960606/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/A1960606/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers (8x8 English draughts) engine in 3,627 bytes of
pure-stdlib Python 3.13. Principal Variation Search (in-tree PVS) with a
depth-preferred transposition table, history heuristic move ordering,
iterative deepening on a fixed node budget (18,000 / 13,000 / 9,000 a
move — never a clock, never randomness), true capture quiescence, and an
endgame conversion evaluation with a capped repetition penalty to break
long shuffling. v5 adds a PV-safe Non-PV late move reduction and a root
aspiration window (±35). On the kit's practice gauntlet it scored 1,244
and 1,257 Elo across two trials, against roughly 800–840 for a 1:1
replica of the house baseline (checkers-lite ported to 4 KB).

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

The engine polls the env at `MAKEFUN_ENV_URL`: it asks for the game in
play with `POST /game {}` and answers each `your_move` with one of the
legal moves via `POST /move`, until the env reports the trial is done.

## Development

v3 was a structural redesign after a design review fixed four defects in
v2 (capture quiescence, in-tree PVS with TT window narrowing, and
depth-preferred TT replacement), keeping the engine at 3,799 bytes and
scoring 1154/1135 in practice trials (v2: 1036).

v4 is a follow-up upgrade after a review found converting won endgames
was the biggest weakness. It layered an endgame conversion evaluation and
a capped game-history repetition penalty on top of the v3 core, with
node-budget, material constants, and determinism unchanged. The
compression plus both changes comes to 4,044 bytes. It scored 1224 and
1233 in practice trials (v3: 1154 / 1135).

v5 compresses the v4 engine to 3,435 bytes with bit-exact equivalence to
v4, then adds a PV-safe Non-PV late move reduction (Stage B 24-game A/B
0.708 vs v4) and a root aspiration window (±35); the final engine is
3,627 bytes. In A/B against v4 it scored 0.750 over 24 games
(W13 D10 L1) and 0.583 over 48 games from a fresh ballot (W10 D36 L2);
official practice trials put it at Elo 1,244 / 1,257
(v4: 1,224 / 1,233).

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
