# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/A1960606/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/A1960606/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers (8x8 English draughts) engine in 4,044 bytes of
pure-stdlib Python 3.13. Principal Variation Search (in-tree PVS) with a
depth-preferred transposition table (with bound narrowing), move ordering
with decaying/per-game-reset history heuristic, iterative deepening on a
fixed phase node budget (18,000 / 13,000 / 9,000 nodes a move — never a
clock, never randomness), true capture quiescence over all forced jump
chains at the horizon, piece-square tables for men and kings, plus an
endgame conversion evaluation (king chase + double-corner drive-out +
king-only mobility / trapped-king penalty) and a capped ±60 game-history
repetition penalty to break long shuffling. On the kit's practice
gauntlet it scored 1,224 and 1,233 Elo across two trials (up from 1,036
Elo in v2 and 1,154/1,135 in v3), against roughly 800–840 for a 1:1
replica of the house baseline (checkers-lite ported to 4 KB).

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

The engine polls the env at `MAKEFUN_ENV_URL`: it asks for the game in
play with `POST /game {}` and answers each `your_move` with one of the
legal moves via `POST /move`, until the env reports the trial is done.

## Development

v3 was developed as a structural redesign after an external design review
identified four defects in v2: single-step captures misread as quiet
positions, TT move ordering skipped after a table hit, no in-tree PVS, and
history scores never reset between games. The redesign added true capture
quiescence, in-tree PVS with TT window narrowing, and depth-preferred TT
replacement, while equivalent code compression kept the engine at 3,799
bytes. Head-to-head against v2 it scored 0.646 over 24 games and 0.625
over a fresh 48-game ballot; practice trials rated it 1154 and 1135
(v2: 1036).

v4 is a follow-up structural upgrade after a second design review that
found the biggest remaining weakness was converting won endgames (many
high-material-progress games died to the 40-move no-capture draw while the
engine still held +100 to +300 material, because the v3 endgame gradient
was inverted and players shuffled at local evaluation maxima). A pure
equivalence compression moved base tables onto a leaner layout, then two
changes were layered on top: an endgame conversion evaluation (V1 — chase
the enemy king / drive it out of the double corners / king-mobility and
trapped-king penalties, with a strictly monotonic push toward mate) and a
game-history repetition penalty (V2 — a capped ±60 flattening `GH` set that
breaks long shuffling without ever inducing piece-giveaway to avoid a
repeat). Node budget curve, base material/piece-square constants, and
determinism are unchanged. The compression plus V1+V2 comes to 4,044
bytes. Against v3 it scored 0.604 over 24 games and 0.656 over a fresh
48-game ballot (0 loses in both); practice trials rated it 1224 and 1233
(v3: 1154 / 1135).

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
