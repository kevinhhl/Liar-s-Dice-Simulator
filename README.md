<div align="center">

# 🎲 Liar's Dice — Player-Count Edge

### Does the table30 edge survive at 2, 3 and 4 players?

**Branch `experiment/player-count-edge`** · from `main` · 1s wild

</div>

---

## Abstract

The fixed universal-table strategy (table30) earned ~31.3% at four players
vs 25% fair share. This branch tests whether that edge is a four-player
artefact or a general property, simulating 10,000 games each at 2, 3 and
4 players against modelled Hard opponents, with a rule-policy control.

## Hypothesis

Table30 — open mode face at Floor − 2 (Floor = m + U/3, m your matches
including wild 1s, U unseen dice), raise healthiest margin, call only when
signal-adjusted P(bid true) < 30% with no good raise, signal shade +0.5
expected matches per extra face bidder — beats fair share at every player
count, edge in percentage points largest heads-up and declining as players
increase. Falsified if edge ≤ 0 at any count, or edge grows with count.

## Environment and methodology

Simulated environment, not live play: Python engine, seeded dice
(seed 20261224), elimination penalty (challenge loser loses a die, last
standing wins), 5 dice each, 1s wild except bidding 1s, seat 0 table30
or rule control, other seats Hard model (informed rule, 20% bluff),
opener rotates, 10,000 games per configuration, six configurations.
Exact binomial probabilities supply table30 decisions; Monte Carlo
simulation measures win rates (SE ≈ 0.5 pp at 2p, 0.43 pp at 4p).

## Results

| Players | table30 win | Fair | Edge | Rule control | Call success |
|---:|---:|---:|---:|---:|---:|
| 2 | 57.61% | 50.0% | +7.61 pp | 50.52% | 53.5% |
| 3 | 41.22% | 33.3% | +7.89 pp | 32.94% | 60.7% |
| 4 | 31.52% | 25.0% | +6.52 pp | 24.51% | 62.1% |

## Observations and conclusions

Hypothesis half right. Edge is positive and large at every count, so it is
not a four-player artefact. But it peaks at **3 players**, not heads-up:
the decline-with-players prediction is falsified in pp terms. Mechanism:
call success rises with player count (53.5% → 60.7% → 62.1%) because more
bidders produce stronger face signals for the shade to exploit, offsetting
field dilution. In relative terms (win ÷ fair) edge actually grows with
table size: 1.15× / 1.24× / 1.26×. Rule control sits at fair share at
every count, confirming the edge comes from table30 decisions, not seat or
engine bias.

## Files

- `notebooks/05_player_count_edge.ipynb` — hypothesis, simulation, conclusions
- `data/player_count_edge.csv` — per-seat results
- `Experiments/EXPERIMENT_LOG.md` — dated log with runtime
- `Experiments/results.csv` — all results

Notebooks 01–04 and docs inherited from `main`.

## Caveats — assumptions and variables

Fair independent dice; opponents fixed Hard policy, no adaptation or
collusion; threshold 30% tuned at 4 players and applied unchanged at
2–3 players (re-sweep may find larger edges there); elimination penalty
only — drink-penalty bar rules change the objective; live environments
with scoring bonuses shift probabilities above table priors.
