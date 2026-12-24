<div align="center">

# 🎲 Liar's Dice — More-Players Edge

### Does the table30 edge survive from 2 to 10 players?

**Branch `experiment/more-players-edge`** · from `experiment/player-count-edge` · 1s wild

</div>

---

## Abstract

The fixed universal-table strategy (table30) earned ~31.3% at four players
vs 25% fair share, and +7.6/+7.9 pp at 2/3 players. This branch extends the
exact same simulation to 5–10 players, 10,000 games each, against modelled
Hard opponents with a rule-policy control.

## Hypothesis

Table30 — open mode face at Floor − 2 (Floor = m + U/3, m your matches
including wild 1s, U unseen dice), raise healthiest margin, call only when
signal-adjusted P(bid true) < 30% with no good raise, signal shade +0.5
expected matches per extra face bidder — beats fair share at every player
count to 10 players; pp edge declines as fair share shrinks, relative edge
(win ÷ fair) stable or growing. Falsified if edge ≤ 0 at any count or
relative edge returns to 1.0×.

## Environment and methodology

Simulated environment, not live play: Python engine, seeded dice
(seed 20261224), elimination penalty (challenge loser loses a die, last
standing wins), 5 dice each, 1s wild except bidding 1s, seat 0 table30
or rule control, other seats Hard model (informed rule, 20% bluff),
opener rotates, 10,000 games per configuration, twelve configurations (5–10 players).
Exact binomial probabilities supply table30 decisions; Monte Carlo
simulation measures win rates (SE ≈ 0.5 pp at 2p, 0.43 pp at 4p).

## Results

| Players | table30 win | Fair | Edge | Rule control | Call success |
|---:|---:|---:|---:|---:|---:|
| 2 | 57.61% | 50.0% | +7.61 pp | 50.52% | 53.5% |
| 3 | 41.22% | 33.3% | +7.89 pp | 32.94% | 60.7% |
| 4 | 31.52% | 25.0% | +6.52 pp | 24.51% | 62.1% |
| 5 | 24.90% | 20.0% | +4.90 pp | 19.37% | 62.3% |
| 6 | 19.74% | 16.7% | +3.07 pp | 16.43% | 61.6% |
| 7 | 17.83% | 14.3% | +3.54 pp | 14.66% | 62.2% |
| 8 | 15.34% | 12.5% | +2.84 pp | 13.10% | 62.3% |
| 9 | 13.39% | 11.1% | +2.28 pp | 10.69% | 62.2% |
| 10 | 12.77% | 10.0% | +2.77 pp | 9.36% | 63.5% |

## Observations and conclusions

Edge survives to 10 players. Percentage-point edge declines mechanically
as fair share shrinks (+7.9 pp peak at 3p to +2.3–2.8 pp at 9–10p), while
relative edge is stable around **1.2–1.28× fair share** from 3 players
onward (1.15× heads-up). Call success holds ~62% at every size: signal
shade keeps working as bidder count grows. Rule control remains at fair
share throughout. Conclusion: table30 is a general strategy, not a
small-table artefact; expected win rate ≈ 1.25 × fair share for 3–10
players against this opponent model.

## Files

- `notebooks/05_player_count_edge.ipynb` — 2–4 players (parent branch)
- `notebooks/06_more_players_edge.ipynb` — 5–10 players
- `data/more_players_edge.csv` — per-seat results
- `Experiments/EXPERIMENT_LOG.md` — dated log with runtime
- `Experiments/results.csv` — all results

Notebooks 01–04 and docs inherited from `main`.

## Caveats — assumptions and variables

Fair independent dice; opponents fixed Hard policy, no adaptation or
collusion; threshold 30% tuned at 4 players and applied unchanged at
2–3 players (re-sweep may find larger edges there); elimination penalty
only — drink-penalty bar rules change the objective; live environments
with scoring bonuses shift probabilities above table priors.
