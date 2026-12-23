<div align="center">

# 🎲 Liar's Dice

### Exact odds · Monte Carlo simulation · strategy notebooks

**2–10 players · 5 dice each · 1s wild**

*Honest face, lying quantity.*

</div>

---

> **Status:** Preliminary draft. Final Instinct replication results are pending; see
> [`results/PENDING_FINAL_RESULTS.md`](results/PENDING_FINAL_RESULTS.md).

## Abstract

This project studies Liar's Dice (大話骰) as a problem in applied probability:
given your own cup, what is the probability that a bid is true, which face
should you bid, and when should you call bluff? The central quantity is the
**floor**, Floor = m + U/3 — the expected number of matching dice on the table,
where m is your known matches including wild 1s and U is the unseen dice. The
floor is derived below from first principles. A Monte Carlo simulation of
10,000 iterations per table size (2–10 players) derives the probability
matrix from simulated rolls and asserts that it aligns with the exact
binomial formula within a small delta (mean |delta| = 0.123 pp,
max |delta| = 1.18 pp, observed variance 0.70x theoretical). Because they
align, the published matrix is derived from the pure-math formula. Policy simulations of 10,000 games each test three
hypotheses: bidding your most frequent non-1 face, whether naming 1s drives
that edge, and whether signal-aware bluff-calling beats chart-only calling.
Finally, the edge is defined in betting terms: if every player risks 1 unit
per bet at even money, edge = 2p − 1 units per bet, where p is the probability
the bet wins.

## Hypothesis

**H1 — Most frequent face.** At a fixed bid quantity, bidding your most
frequent non-1 face (about two below its floor) wins more often than bidding
your second face, the highest-floor face under alternative tie-breaking, or a
random face. Null: face choice does not affect win rate.

**H2 — Bidding 1s is not the source of the edge.** Allowing the mode-face
player to name 1s does not improve its win rate: under Hong Kong 叫齋 rules
the effect is approximately zero, and when wilds never die it is negative,
because 1s are worth more as wild support than as a named face. Null: naming
1s accounts for the mode-face advantage.

**H3 — Call later than the chart suggests.** A signal-aware caller — at one
above floor, call only if fewer than two other players have bid that face;
always call at two above floor — beats a chart-only caller who calls whenever
the bid exceeds the floor. Null: bidding signals add no information beyond
the exact-odds table.

## The floor, derived from pure mathematics

Fix a bid face f ∈ {2, 3, 4, 5, 6} while 1s are wild. Let:

- **m** = matching dice in your cup (face f, plus wild 1s) — a known constant;
- **U** = unseen dice in other cups;
- **X** = matching dice among the unseen — a random variable;
- **T = m + X** = total matching dice on the table. A bid of quantity q is
  true if and only if T ≥ q.

**Step 1 — one unseen die.** It matches if it shows f (probability 1/6) or a
wild 1 (probability 1/6). The events are disjoint, so

$$P(\text{match}) = \frac{1}{6} + \frac{1}{6} = \frac{1}{3}.$$

**Step 2 — sum of indicators.** Write X = I₁ + … + I_U, where Iᵢ = 1 if unseen
die i matches and 0 otherwise. Each Iᵢ is Bernoulli(1/3), so E[Iᵢ] = 1/3.
Linearity of expectation holds for any random variables, dependent or not:

$$E[X] = \sum_{i=1}^{U} E[I_i] = \frac{U}{3}.$$

**Step 3 — add the known constant.** Since m is known, E[T] = m + E[X]:

$$\boxed{\text{Floor} \;=\; E[T] \;=\; m + \frac{U}{3}}$$

**Distribution, not just mean.** The unseen dice are independent, so
X ~ Binomial(U, 1/3), giving Var(X) = U·(1/3)·(2/3) = 2U/9 and
SD(X) = √(2U/9) — about 1.83 dice on a fresh 4-player table (U = 15). The
exact probability that a bid q is true is the binomial tail

$$P(T \ge q) = P(X \ge q - m) = \sum_{k=q-m}^{U} \binom{U}{k}\left(\tfrac13\right)^k\left(\tfrac23\right)^{U-k}.$$

The floor is therefore an expectation, not a minimum: the actual total
scatters around it. Discreteness makes a bid exactly at an integer floor
better than a coin flip — 4 players, m = 3, floor = 8: bid 8 is 59.59% true,
bid 9 is 38.16%. By the central limit theorem, X is approximately
Normal(U/3, 2U/9) for large U, so the same sharp transition at the floor
appears at every table size, narrowing in relative terms as U grows.

**叫齋 variant.** If 1s are bid and wilds die, an unseen die matches only by
showing f, probability 1/6, and m counts only actual f dice. Identical
derivation: Floor = m + U/6, with X ~ Binomial(U, 1/6).

Full treatment: [`docs/floor_derivation.md`](docs/floor_derivation.md).

## Monte Carlo methodology

1. **Probability matrix (notebook 04).** For each table size, 2–10 players,
   roll all U = 5·(players − 1) unseen dice for **10,000 iterations**
   (seed `20261223`, NumPy `default_rng`). Count matches (face or wild 1) per
   iteration; estimate each of the 774 matrix entries as the empirical
   frequency of m + X ≥ q. Assert approximation to exact expectation:
   mean |delta| < 0.5 pp and max |delta| < 2.0 pp. Result: mean 0.123 pp,
   max 1.18 pp — assertion passed. The published matrix is then derived from the exact formula, with the simulation as validation.
2. **Fresh-table face test.** 200,000 simulated opening cups (4 players);
   compare P(bid true) for the mode face, second face and a random face at
   fixed quantities 7, 8, 9.
3. **Policy ablation (simulator in `src/`).** 10,000 full games per rule
   variant (Hong Kong 叫齋; wilds never die), seat-rotated so each policy —
   mode incl. 1s, mode excl. 1s, highest floor, random face — occupies each
   seat exactly 2,500 times. Shared opening, raise and challenge logic; only
   face selection differs, isolating the effect of naming 1s.
4. **Call-timing test (notebook 03).** 10,000 games per calling rule,
   seat-rotated, against Conservative / Aggressive / Bluffer opponents;
   only the calling rule differs (chart-only vs signal-aware).
5. **Reproducibility.** Fixed seeds throughout; every notebook is executed
   end-to-end with zero errors before upload, outputs embedded.

## 📓 Notebooks

| # | Notebook | What it shows |
|---|---|---|
| 01 | [`01_exact_odds_2_to_10_players.ipynb`](notebooks/01_exact_odds_2_to_10_players.ipynb) | Exact binomial odds for 2–10 players; the sharp line at your floor |
| 02 | [`02_mode_face_and_bidding_ones.ipynb`](notebooks/02_mode_face_and_bidding_ones.ipynb) | H1 and H2: most-frequent-face hypothesis and the bidding-1s ablation |
| 03 | [`03_call_timing_and_signals.ipynb`](notebooks/03_call_timing_and_signals.ipynb) | H3: when to call bluff — chart odds vs bidding signals |
| 04 | [`04_monte_carlo_probability_matrix.ipynb`](notebooks/04_monte_carlo_probability_matrix.ipynb) | Derives the matrix by Monte Carlo (10,000 iterations), asserts alignment with the exact formula |

## 🗂️ Supporting files

| Path | Contents |
|---|---|
| [`docs/floor_derivation.md`](docs/floor_derivation.md) | Full derivation of Floor = m + U/3 |
| [`docs/probability_matrix.md`](docs/probability_matrix.md) | Probability matrix derived from the exact pure-math formula, 2–10 players (validated by Monte Carlo) |
| [`data/monte_carlo_probability_matrix.csv`](data/monte_carlo_probability_matrix.csv) | Monte Carlo matrix with exact expectation and delta per entry |
| [`src/liars_dice_simulator.py`](src/liars_dice_simulator.py) | Seat-rotated policy-ablation simulator, seed `20261223` |
| [`data/simulation_results.csv`](data/simulation_results.csv) | Headline results from every experiment so far |

## Conclusion — the edge, at 1 unit per bet

Suppose every player risks **1 unit per bet** at even money: win and you gain
1 unit, lose and you forfeit 1 unit, no rake. If a bet wins with probability
p, its expected value — its **edge** — is

$$\text{Edge} = p \cdot (+1) + (1-p) \cdot (-1) = 2p - 1 \quad \text{units per bet.}$$

Edge is positive exactly when p > 50%. Applied to the results above:

| Bet (risk 1 unit, even money) | p (win) | Edge per bet |
|---|---:|---:|
| Bid exactly at your floor (4 players, m = 3, bid 8) | 59.59% | **+0.192 units** |
| Bid one above your floor (bid 9) | 38.16% | −0.237 units |
| Bid 8 on your mode face, fresh table | 55.4% | **+0.108 units** |
| Bid 8 on your second face | 38.9% | −0.222 units |
| Bid 8 on a random face | 28.4% | −0.432 units |
| Call bluff at floor + 1 (in play) | 41.36% | −0.173 units |
| Call bluff at floor + 2 or more (in play) | 63.69% | **+0.274 units** |
| Signal-aware calls overall | 51.28% | **+0.026 units** |
| Chart-only calls overall | 46.95% | −0.061 units |

So the edge is not in the dice — it is in **where you place the bet relative
to the floor**. Honest-face bidding at or below the floor carries a positive
edge of roughly +0.11 to +0.19 units per bet; every step above the floor
flips it negative. Calling is the mirror image: negative at floor + 1,
strongly positive at floor + 2. Signal-aware calling turns a losing call
portfolio (−0.061 units/bet) into a winning one (+0.026 units/bet), a swing
of about 0.087 units per call. In a zero-sum game these edges are paid by the
other players: the player who bets above the floor, or calls too early,
funds the player who does neither.

---

<div align="center">

*Exact odds tell you where the line is. Bidding signals tell you which side of it you're on.*

</div>
