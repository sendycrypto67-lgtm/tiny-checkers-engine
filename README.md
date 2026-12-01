[![Bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sendycrypto67-lgtm/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sendycrypto67-lgtm/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

The strongest checkers engine that fits in 4 KB of Python. Entry for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

- **`main.py` — 4,072 bytes** (limit 4,096), standard library only, Python 3.13.
- **Practice trial Elo: 1,247** (measured against the official kit's ladder on
  `practice/trial-0`: 4 wins, 16 draws, 4 losses over 24 games, no time
  losses). The house baseline, checkers-lite at depth 7, sits around
  1,150-1,250 Elo on the same ladder, so the engine is right at the line
  it has to beat.

## Rules played

8x8 English draughts (OpenSpiel rules): Black moves first, captures are
mandatory, multi-jumps continue with the same piece until no more capture is
available, crowning ends the move, a side with no legal move loses, and the
game is drawn after 40 plies without a capture (400-ply cap).

## How it plays

- **Iterative-deepening alpha-beta** with a per-move node budget (20,000
  nodes), so it uses the move clock well without ever overrunning the
  360-second trial clock. (40,000 nodes scored slightly higher in one
  trial, 1,262, but lost three late games on time, so 20,000 is the
  shipped budget.)
- **Transposition table** keyed on board + side + quiet-ply count, with
  exact / lower / upper bound flags and the best move stored for ordering.
- **Move ordering**: transposition-table move first, then captures by victim
  value (MVV), then killer moves and crowning moves.
- **Quiescence search on captures only**: quiet positions are evaluated
  statically, captures are chased to a quiet position so the evaluation is
  never taken mid-exchange.
- **Evaluation** (all from the side to move's point of view, then negated):
  material (man 100, king 130), piece-square tables for men (advance bonus
  that grows toward the back rank, centre bonus, edge penalty, back-rank
  safety) and kings (centre-seeking), plus a trade term that grows as pieces
  leave the board, so a material lead is worth more in the endgame.
- **Draw awareness**: the search tracks plies since the last capture and
  scores a position with 40 quiet plies as a draw, and the 400-ply cap as a
  draw, so it never chases a win that the draw rules have already killed.
- **Determinism**: no clock, no randomness, fixed node budget. The same
  position always produces the same move, so final trials replay identically.

## How to run

The engine speaks the kit's environment protocol over HTTP. Start the
environment server from the kit, then run the engine with
`MAKEFUN_ENV_URL` pointing at it:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

It loops: request a game, answer every `your_move` with its chosen move
(`a3b4`, multi-jumps as one string, e.g. `g3e5c7`), and exit when the trial
reports `done`.

## Development and testing

The engine was developed and tuned in the open against the kit's real
environment server (`program/env/server.mjs`) and scorer
(`program/scorer/score.mjs`):

- Move generation verified against the environment's legal-move lists on
  100 random positions, 0 mismatches, including multi-jumps, forced
  captures, and kinging.
- Search verified against brute-force minimax at depths 2-4 on 12
  positions, 0 mismatches.
- Full 24-game practice trials against the house ladder (random mover up to
  alpha-beta depth 8):
  - v1 (material + aggressive PST, 20k nodes): Elo 709-826 across trials.
  - v2 (house-style evaluation, killer + history ordering, 20k nodes):
    **Elo 900** (7 wins, 12 draws, 5 losses).
  - v3 (v2 + mobility term in quiescence, 40k nodes): Elo 829, the
    mobility term cost more than it gained, so it was dropped.
  - v4 (v2 + a fix for the root move's capture list, which had been
    wrongly marking quiet moves as captures and breaking draw awareness):
    **Elo 1,249** (5 wins, 13 draws, 6 losses).
  - Final `main.py` (v4 minified to 4,072 bytes, single killer move per
    ply, no history table, 20k nodes): **Elo 1,247** (4 wins, 16 draws,
    4 losses, zero time losses). At 40k nodes it scored 1,262 but lost
    three games on time, so 20k is the shipped budget.
- The strongest version was minified to `main.py` by hand; the minified file
  was re-verified to produce identical move generation and evaluation on
  120 + 200 random positions, and identical move choices on 10 of 12 test
  positions (the other two differ only by search ordering, not by
  evaluation).

## License

MIT. See `LICENSE`.
