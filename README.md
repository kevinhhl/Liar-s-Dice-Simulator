<div align="center">

# 🎲 Liar's Dice — Floor Matrix Table

### One table, any player count · exact binomial odds · tested strategy

**Ongoing experiment** · **1,060,000 games simulated** in local self-improvement batches alone · 1s wild


</div>

---

## Abstract

Can one lookup table serve every table size? Yes. Bid probability depends
only on unseen dice **U** and matches needed **k = q − m**:

$$P(\text{bid true}) = P\left(\text{Binomial}(U, \tfrac13) \ge k\right)$$

Player count, dice distribution and elimination stage are irrelevant except
through U. The 2D matrix (your dice × total dice) and the universal U/k
table are the same function — diagonals constant — proved identical in
simulation (notebooks 05–06).


## Floor = m + U/3

Let **m** = matching dice in your cup (face + wild 1s), **U** = unseen dice,
**T** = total matching dice on the table. Each unseen die matches with
probability 1/6 (the face) + 1/6 (wild 1) = **1/3**. By linearity of
expectation over indicator variables:

$$E[T] = m + U \cdot \tfrac13 = m + \frac{U}{3} \equiv \text{Floor}$$

Floor is an expectation, not a minimum: Var(T) = 2U/9, so SD at U=15 is
1.83 dice. Bidding at floor is ~60% true (discreteness/tie bonus); one
above drops to ~38%. Under 叫齋 (bidding 1s, wilds dead) match probability
falls to 1/6 and Floor = m + U/6. Full derivation: `docs/floor_derivation.md`
on `main`.

## Optimal strategy

1. **Open** most frequent non-1 face at Floor − 2, Floor = m + U/3.
2. **Raise** legal bid with healthiest margin (Floor − quantity).
3. **Call** only when signal-adjusted P(bid true) < 30% and no raise
   with P(true) ≥ 55%. Signal shade: +0.5 expected matches per extra
   player who bid that face.
4. **Bluff** ~10% marginal vs informed, 20%+ vs naive under-callers.
5. **Sit after** the strongest player, never before.

## Universal table — P(bid true %)

**U** = unseen dice = total dice on table − dice in your cup.
**k** = matches still needed from unseen dice = bid quantity q − your
matches m (your face count + wild 1s). Read row U, column k.
Example: 20 total, you hold 5, bid 8, you match 3 → U=15, k=5 → 59.6%.

![Universal table worked example](figures/universal_table_example.svg)

**Recap — how the probability is calculated.** Each unseen die matches
the bid face with probability 1/6 (the face itself) + 1/6 (wild 1) =
1/3, independently. With U unseen dice, matches among them follow
Binomial(U, 1/3). You already hold m matches, so a bid of q needs
k = q − m further matches:

$$P(\text{bid true}) = P(\text{Binomial}(U, \tfrac13) \ge k)
= \sum_{i=k}^{U} \binom{U}{i} \left(\tfrac13\right)^i
\left(\tfrac23\right)^{U-i}$$

Worked example above: U = 15 unseen dice, k = 5 matches still needed,
so P(bid true) = P(Binomial(15, 1/3) >= 5) = 59.6%.

Floor is the expectation of the same distribution:
E[total] = m + U/3. Bidding at floor is therefore roughly 60% true
(discreteness: total exactly q counts as true), one above floor drops
toward 38%. Under 叫齋 (bidding 1s, wilds dead) match probability falls
to 1/6, Floor = m + U/6, and the table must be recomputed with p = 1/6.
Signal shade adjusts k downward by 0.5 per extra player who bid the
face, reflecting information in their bids.


| U \ k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 100.0 | 86.8 | 53.9 | 21.0 | 4.5 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 10 | 100.0 | 98.3 | 89.6 | 70.1 | 44.1 | 21.3 | 7.7 | 2.0 | 0.3 | 0.0 | 0.0 |
| 15 | 100.0 | 99.8 | 98.1 | 92.1 | 79.1 | 59.6 | 38.2 | 20.3 | 8.8 | 3.1 | 0.9 |
| 20 | 100.0 | 100.0 | 99.7 | 98.2 | 94.0 | 84.8 | 70.3 | 52.1 | 33.9 | 19.1 | 9.2 |

Full U = 1–20 table: notebook 06.

## Experiments (10,000 games each, 4 players)

These are **simulated environments, not live play**: a Python game engine
deals seeded random dice, bots act by fixed policies, and 10,000 complete
elimination games are aggregated. Abstractly, an environment is defined by
player count, dice per player, wild-die rule, legal-bid rules, penalty
(die loss vs drink), opponent policies, and scoring bonuses. Changing any
component defines a new environment; results transfer only where components
match. Simulation measures strategy vs modelled opponents with tight
standard errors (~0.43 pp); live play, described separately below, is a
small-sample sanity check against a real implementation.

| Notebook | Test | Seat 0 win |
|---|---|---:|
| 05 | 2D matrix raw policy vs rule | 11.84% vs 24.51% |
| 06 | Universal U/k table | 11.84% — identical |
| 07 | Fixed table, threshold sweep 25/30/35/40 | **31.52%** at 30% |
| 08 | Repeat table30, fresh seeds | 31.39% / 31.18% |


## Threshold

The call threshold is the posterior probability below which challenging
beats raising: call only when signal-adjusted P(bid true) < threshold
and no raise has P(true) >= raise bar. It is a tunable argument, not a
constant. Sweeps (10,000 games each): vs Hard optimum 30% (25% and 35%
both lower across seeds); vs naive optimum 20-25% (63.19-64.82%, calling
rarely lets naive opponents execute each other); vs adaptive 25%;
rational field indifferent 20-40% (~25% fair share, equilibrium
indifference). Randomising threshold per decision hurt
(23.65-25.46% vs fixed ~25.1-25.2%): unpredictability without opponent
modelling is noise, not mixed strategy. Absent-face special threshold
also hurt (thr50 29.87% vs control 33.13%): absence is already priced
through m in k = q - m. Endgame threshold changes hurt. Conclusion:
keep 30% vs informed fields, lower toward 20-25% vs under-calling
fields, re-sweep when field composition changes.

## Overall observations across simulations

- **Scale:** 190+ simulation configurations, 10,000 games each
  (106 local self-improvement runs appended since `main` alone:
  1,060,000 games, target 1,000,000 reached and stopped), 2–10 players, plus exact binomial derivation and
  Monte Carlo matrix validation (774 entries, mean |delta| 0.123 pp).
- **Live environments tested: 3** — kuakua.app (Hard AI, party scoring,
  5 wins / 6 completed games), dudo.ai (CFR opponent, 1–1), FunNode
  (attempted, stopped before result). Live play is sanity check only;
  simulation is measurement.
- **Edge:** fixed table policy ~31.3% vs Hard field (fair 25%),
  ~1.25x fair share 3–10 players; rational field returns fair share at
  every threshold; naive field optimum thr20 (63.19%); mixed/colluding
  fields below fair through positional externality; seat after strongest,
  before weakest won 74.29% in mixed field.
- **Self-improvement (local, uncommitted):** open Floor-3 + raise bar 45%
  validated 33.3-33.8% vs Hard (+2.06 pp, 3 seeds); randomised threshold,
  bluff substitution, endgame threshold and opponent modelling all
  harmful as implemented; shade 0.5 and thr30 remain optimal.

## Files

- `notebooks/05_floor_matrix_table.ipynb` — 2D matrix test
- `notebooks/06_universal_table.ipynb` — universal table equivalence
- `notebooks/07_fixed_table_policy.ipynb` — autonomous fix + sweep
- `notebooks/08_fixed_table_repeat.ipynb` — out-of-sample repeat
- `notebooks/09_player_count_edge.ipynb` — 2–4 players, 10,000 games each
- `notebooks/10_more_players_edge.ipynb` — 5–10 players, 10,000 games each
- `notebooks/11_opponent_strategies.ipynb` — opponent fields × threshold sweep
- `Experiments/EXPERIMENT_LOG.md` — dated log with runtimes
- `Experiments/results.csv` — all results
- `data/*.csv` — per-experiment data

Notebooks 01–04 and docs inherited from `main`: exact odds, mode face,
call timing, Monte Carlo matrix validation.

## Caveats — assumptions and variables

Yes: caveats restate assumptions and fixed variables, and what changes if
they differ.

**Assumptions.** Fair independent dice; 1s wild except when bidding 1s;
bids reveal information only through face choice (signal shade +0.5 per
extra bidder is an estimate, not derived); opponents do not adapt within
a game; no collusion; no rake or fees.

**Variables fixed in simulation.** 4 players, 5 dice each, elimination
penalty, Hard opponent policy (informed rule, 20% bluff), table30 call
threshold tuned on this field, seeds 20261224–20261226.

**If variables differ.** More/fewer players or dice: table still exact
(U, k only), but win-rate edge re-measures. Drink penalty instead of
elimination: objective becomes drinks avoided per round, positional
externality disappears. Stronger/adaptive opponents: edge shrinks toward
fair share; weaker opponents: edge grows. Party scoring bonuses: true
counts exceed binomial priors, shade floor upward. Different bluff/call
frequencies in field: optimal threshold moves away from 30% — re-sweep
before trusting it.

## Conclusion so far

- **Universal floor table.** Bid maths depends only on unseen dice U and
  matches needed k = q − m: P(true) = P(Binomial(U, 1/3) ≥ k). Player
  count is irrelevant to bid probability except through U — one table
  serves 2–10 players (notebooks 05–06, 09–10; edge ~1.25× fair share
  3–10 players vs Hard field).
- **Threshold per opponent field.** The 30% call threshold is a tunable
  argument, not a constant: optimum 20% vs naive (63.19% win), 30% vs
  Hard (31.52%), 25% vs adaptive; mixed/colluding fields put agent below
  fair share through positional externality (notebook 11).
- **Rational field = no edge.** All-rational table play returns fair
  share at every threshold (~25%); edge exists only against systematic
  opponent mistakes, and house rake/fees would make rational play
  negative. Rule policy vs rational field: 17.72%.
- **Live check.** Against dudo.ai CFR opponent, play was ~even 1–1 —
  consistent with no edge against near-optimal play.
- **Status.** Ongoing experiment. 1,060,000 games simulated in local
  self-improvement batches (106 runs x 10,000), plus 190+ configurations
  overall. Hypotheses, simulations and README revisions continue on a
  rolling basis; results batched into PRs after plan review.

## Plan

1. Consolidation PR #3 merged to `main` 25 Dec 2026.
2. One batched PR next: notebook 12 self-improvement
   (106 local runs, 1,060,000 games), data CSVs, experiment log,
   README strategy update (Floor-3 opening, 45% raise bar,
   field-specific threshold, seat selection), universal-table image.
   Notebooks rerun end-to-end zero errors before upload; plan reviewed
   by Kevin before commit approval. Binary image upload route to verify
   (snapshot push is text-only; may need Kevin's Chrome).
3. Delete experiment branches after merge. Repo not archived.

## Next test cases

1. Shade 0.4 validation, fresh seeds, Hard/adaptive/table fields.
2. Opening bluff (distinct from call-substitution bluff, which failed).
3. Opponent modelling redesign: per-opponent call-rate posterior,
   threshold adjustment sign/scale sweep.
4. Equilibrium mixed strategy heads-up (CFR / exact solve small dice).
5. Absent-face subset tagging: call success conditional on face absent,
   bidder type, shade level.
6. Kuakua party-scoring shade recalibration; Hong Kong bar drink rules.
7. Collusion detection: never-call pair identification, seat escape.

## Current hypotheses

- H1: Floor-3 + raise bar 45% generalises across fields/seeds
  (validated Hard/adaptive/table/heads-up; falsified if fresh-seed
  edge <= 0).
- H2: Optimal threshold is field-specific: 30% informed, 20-25% naive,
  25% adaptive, indifferent rational.
- H3: Seat after strongest, before weakest is largest free edge in
  mixed fields (74.29% observed).
- H4: Deterministic calibrated policy beats naive randomisation;
  adaptive/CFR opponents require opponent modelling or equilibrium
  mixing, not parameter tuning.
- H5: Absence of bid face in hand is already priced through m;
  special absent-face aggression is harmful (thr50 29.87 vs 33.13%).
