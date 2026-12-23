<div align="center">

# 🎲 Liar's Dice

### Exact odds · simulations · strategy notebooks

**2–10 players · 5 dice each · 1s wild**

*Honest face, lying quantity.*

</div>

---

> **Status:** Preliminary draft. Final Instinct replication results are pending; see
> [`results/PENDING_FINAL_RESULTS.md`](results/PENDING_FINAL_RESULTS.md).

## 🧮 The floor formula, derived

For a bid on a face 2–6 while 1s are wild, let **m** be your matching dice
(the face plus your wild 1s — known exactly) and **U** the unseen dice in
everyone else's cups. The table total is T = m + X, where X is the matching
dice among the unseen.

1. One unseen die matches with probability 1/6 (the face) + 1/6 (wild 1) = **1/3**.
2. X is a sum of U indicators each with expectation 1/3, so by linearity of
   expectation E[X] = **U/3** — no independence assumption needed.
3. Therefore E[T] = m + U/3. That expected total is the floor:

$$\boxed{\text{Floor} = m + \frac{U}{3}}$$

The floor is an expectation, not a minimum: X ~ Binomial(U, 1/3), with
SD = √(2U/9) — about 1.83 dice on a fresh 4-player table. A bid exactly at an
integer floor is better than a coin flip (4 players, m = 3: bid 8 is 59.59%
true, bid 9 is 38.16%). After 叫齋 kills the wilds, the same derivation with
match probability 1/6 gives Floor = m + U/6. Full derivation:
[`docs/floor_derivation.md`](docs/floor_derivation.md).

## 📓 Notebooks

| # | Notebook | What it shows |
|---|---|---|
| 01 | [`01_exact_odds_2_to_10_players.ipynb`](notebooks/01_exact_odds_2_to_10_players.ipynb) | Exact binomial odds for 2–10 players, validated against the reference tables; the sharp line at your floor |
| 02 | [`02_mode_face_and_bidding_ones.ipynb`](notebooks/02_mode_face_and_bidding_ones.ipynb) | The most-frequent-face hypothesis, and the ablation showing bidding 1s does not drive the edge |
| 03 | [`03_call_timing_and_signals.ipynb`](notebooks/03_call_timing_and_signals.ipynb) | When to call bluff: chart odds vs bidding signals, 10,000 games per calling rule |
| 04 | [`04_monte_carlo_probability_matrix.ipynb`](notebooks/04_monte_carlo_probability_matrix.ipynb) | Derives the probability matrix by Monte Carlo simulation (10,000 iterations) and asserts it approximates exact expectation within a small delta |

## 🗂️ Supporting files

| Path | Contents |
|---|---|
| [`src/liars_dice_simulator.py`](src/liars_dice_simulator.py) | Seat-rotated policy-ablation simulator — Hong Kong 叫齋 rules and wilds-never-die variant, seed `20261223` |
| [`data/simulation_results.csv`](data/simulation_results.csv) | Headline results from every experiment so far |
| [`docs/probability_matrix.md`](docs/probability_matrix.md) | Probability matrix derived by Monte Carlo simulation (10,000 iterations), 2–10 players |
| [`data/monte_carlo_probability_matrix.csv`](data/monte_carlo_probability_matrix.csv) | Monte Carlo matrix with exact expectation and delta per entry |

## 💡 Headline conclusions

*Preliminary, pending final replication.*

### 1. Bid your most frequent non-1 face

Open about two below its floor:

$$\text{Floor} = m + \frac{U}{3}$$

where **m** is your matching dice including wild 1s, and **U** is everyone
else's dice. At a fixed quantity this is the highest-probability face —
and wild 1s never change which face is your mode, because they add equally
to every face from 2 to 6.

### 2. Naming 1s does not drive the edge

| Rule variant | Effect of allowing the mode bot to bid 1s |
|---|---:|
| Hong Kong 叫齋 rules | −0.32 pp *(p = 0.71 — a wash)* |
| Wilds never die | −9.82 pp *(p < 0.0001 — actively harmful)* |

Your 1s are worth more as wild support for another face than as a named face.

### 3. Call bluff later than the chart suggests

| Situation | Play |
|---|---|
| Bid at or below your floor | Raise your honest face |
| One above floor, face has followers | Raise — do not call |
| Two above floor | **Call** |

Signal-aware calling gained **+1.49 pp** win rate over chart-only calling
across 10,000 games each.

### 4. Exact odds are prior odds

The odds tables assume earlier bids reveal nothing. In a real game they do:
players who raised a face usually hold it. So challenged bids are true far
more often than the table implies at the borderline — calls one above floor
succeeded only 41–45% in play, versus the 61.8% the table suggests.

---

<div align="center">

*Exact odds tell you where the line is. Bidding signals tell you which side of it you're on.*

</div>
