<div align="center">

# 🎲 Liar's Dice — Floor Matrix Table

### One table, any player count · exact binomial odds · tested strategy

**Closed 24 Dec 2026** · consolidated results · 1s wild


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

Used raw as a decision rule the table fails (11.84% win). Fixed with signal
shade and a 30% call threshold it becomes the best policy tested:
**31.3% win vs Hard field** (fair 25%), replicated out-of-sample
(notebooks 07–08).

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


## Live environment — kuakua.app

Live tests run at [kuakua.app bar games](https://kuakua.app/en/games/bar-games),
free, no account, in Kevin's Chrome. Settings: English, 3 AI opponents,
**Hard** difficulty, **party scoring on**.

Rules differ from pure Hong Kong bar 大話骰 (loser drinks, dice never lost)
and from straight Perudo: kuakua is **elimination** (challenge loser loses
a die, last standing wins) with Hong Kong flavour — opening bid at least
player count, face ladder 2<3<4<5<6<1 (bidding 1s strongest at same
quantity, 叫齋-like), 圍骰 party bonuses (+2 pure/all-1s, +1 mixed wild).
Party bonuses inflate true counts above binomial priors; strategy shades
floor +0.5/+1.0 in small-cup endgames.

Integrity rule: visibly peek before every decision, read only shown dice,
never page/DOM labels for covered dice. Results: 23 Dec series 4 won / 1
lost of 5; 24 Dec table30 test won 1/1 in 19 rounds. Small samples —
simulation (10,000 games) is the measurement, live play is the sanity check.
Mimic simulation: branch `experiment/kuakua-environment`.

## Have we found an edge?

**Yes, against modelled Hard opponents.** Fixed table30 wins **31.3%**
(31.52 / 31.39 / 31.18 across three seeds, 10,000 games each) vs 25% fair
share — **+6.3 pp**, roughly 15 standard errors, call success 62.1%.
In betting terms (1 unit even money): edge = 2p − 1 applied per decision;
calling only below 30% posterior converts the table prior into positive
expected value, funded by opponents who overbid and over-challenge.

**Caveats.** Edge is vs our Hard AI model, not a theorem: against equally
optimal play it shrinks toward fair share, and table30 threshold was tuned
on one field (validated on fresh seeds, not fresh opponent types). Live
test results are reported separately below.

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

## Closing conclusion (24 Dec 2026)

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
- **Status.** Repo closed 24 Dec 2026. Simulations, exact tables and
  logs consolidated on `main` via consolidation PR; experiment branches
  deleted after merge. No further nightly experiments.
