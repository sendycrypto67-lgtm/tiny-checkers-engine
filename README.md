[![Bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sendycrypto67-lgtm/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sendycrypto67-lgtm/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

The strongest checkers engine that fits in 4 KB of Python. Entry for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
"The strongest checkers engine in 4 KB of Python".

- **`main.py` — 4,072 bytes** (limit 4,096), standard library only, Python 3.13.
- **Practice trial Elo: 1,247** — 4 wins, 16 draws, 4 losses over 24 games
  against the official kit's ladder (`practice/trial-0`), with zero time
  losses. The house baseline (checkers-lite, depth 7) is around
  1,150-1,250 Elo on the same ladder.

## Rules

8x8 English draughts (OpenSpiel rules): Black moves first, captures are
mandatory, multi-jumps continue with the same piece, crowning ends the
move, no legal move loses, and the game is drawn after 40 plies without a
capture (400-ply cap).

## How it plays

- **Iterative-deepening alpha-beta** with a 20,000-node per-move budget,
  so it stays inside the 360-second trial clock. (40,000 nodes scored
  Elo 1,262 but lost three late games on time, so 20,000 ships.)
- **Transposition table** keyed on board + side + quiet-ply count, with
  bound flags and the best move stored for ordering.
- **Move ordering**: transposition-table move first, then captures by victim
  value, then killer and crowning moves.
- **Quiescence search on captures only**, so the evaluation is never taken
  mid-exchange.
- **Evaluation**: material (man 100, king 130), piece-square tables for men
  and kings, plus a trade term that grows as pieces leave.
- **Draw awareness**: 40 quiet plies, or the 400-ply cap, scores as a draw.
- **Determinism**: no clock, no randomness, fixed node budget — the same
  position always gives the same move.

## How to run

The engine speaks the kit's environment protocol over HTTP. Start the
environment server, then run:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

It answers every `your_move` with its chosen move (`a3b4`; multi-jumps as
one string, e.g. `g3e5c7`) and exits when the trial reports `done`.

## Verification

- Move generation verified against the environment's legal-move lists on 89
  random positions: 0 mismatches, including multi-jumps, forced captures,
  kinging. Search verified against brute-force minimax at depths 2-4
  on 12 positions: 0 mismatches.
- Minified `main.py` re-verified for identical move generation and
  evaluation on 120 + 200 random positions.

## License

MIT. See `LICENSE`.
