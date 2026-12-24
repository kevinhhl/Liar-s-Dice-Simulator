# Floor Matrix Table — Experiment Log

Branch `experiment/floor-matrix-table` from `main`, 2026-12-24.
2D table rows your dice 1-5, cols total dice 5-20, cell binomial
P(bid at ceil(Floor) true). Player count disregarded.

## 2026-12-24 — Notebook 05: table policy vs rule policy

Runtime: simulation 22.3s total; notebook execution 24.0s, zero errors.
Design: 4 players, 5 dice, elimination, 10,000 games each, seed 20261224.
Seat 0 table policy vs adjusted rule; seats 1-3 Hard model.
Notebook: `notebooks/05_floor_matrix_table.ipynb`
Data: `data/floor_matrix_table.csv`

Table policy win 11.84%, rule 24.51%, seat-after-table 41.93%.
Conclusion: table exact as prior, disastrous as raw decision rule; signals
and raise option matter.

## 2026-12-24 — Notebook 06: universal U/k table vs 2D matrix

Runtime: simulation 11.8s; notebook execution 13.2s, zero errors.
10,000 games, seed 20261224, 4 players. Universal policy identical to
notebook 05 table policy in every digit: seat0 11.84%, rounds 173,891.
Conclusion: representations equivalent; universal more general, 2D friendlier;
both fail as raw decision rules vs rule policy 24.51%.
Notebook: `notebooks/06_universal_table.ipynb`
Data: `data/universal_table.csv`

## 2026-12-24 — Notebook 07: fixed table policy (autonomous)

Runtime: simulation 61.9s total; notebook execution 62.8s, zero errors.
Fix: signal shade +0.5/extra face bidder, call only below threshold with
no good raise. Sweep 25/30/35/40% vs rule, 10,000 games each.
Best thr30 win 31.52% vs rule 24.51% vs broken table 11.84%.
Caveat threshold tuned same seed/field; out-of-sample validation pending.
Notebook: `notebooks/07_fixed_table_policy.ipynb`
Data: `data/fixed_table_policy.csv`

## 2026-12-24 — Notebook 08: repeat table30 out-of-sample

Runtime: simulation 36.1s total; notebook execution 37.1s, zero errors.
table30 fresh seeds 31.39%/31.18% vs rule 24.72%, original 31.52%.
Validated, not seed-tuning artefact.
Notebook: `notebooks/08_fixed_table_repeat.ipynb`
Data: `data/fixed_table_repeat.csv`

---

# Player-Count Edge — Experiment Log

Branch `experiment/player-count-edge` from `main`.

## 2026-12-24 — Notebook 05: 2/3/4-player table30 edge

Runtime: simulation 47.0s total; notebook execution 48.5s, zero errors.
Hypothesis: edge positive all counts, pp largest heads-up declining.
Design: 10,000 games/config, seed 20261224, seat0 table30 vs Hard,
rule control. Results: 2p 57.61% (+7.61pp), 3p 41.22% (+7.89pp),
4p 31.52% (+6.52pp); rule at fair share. Conclusion: edge general,
peaks 3p, relative edge grows with table size.
Notebook: `notebooks/05_player_count_edge.ipynb`
Data: `data/player_count_edge.csv`

## 2026-12-24 — Notebook 06: more players 5-10

Runtime: simulation 316.3s total; notebook execution 317.2s, zero errors.
Plan reviewed/approved by Kevin before commit (players to 10).
10,000 games/config, seed 20261224. table30 edge +4.90/+3.07/+3.54/+2.84/
+2.28/+2.77pp at 5-10p, relative ~1.2-1.28x. Hypothesis confirmed.
Notebook: `notebooks/06_more_players_edge.ipynb`
Data: `data/more_players_edge.csv`

---

# Opponent Strategies — Experiment Log

Branch `experiment/opponent-strategies` from `main`, plan approved by Kevin.

## 2026-12-24 — Notebook 05: opponent combinations, threshold sweep

Runtime: simulation ~445s; notebook execution 446.3s, zero errors after
autonomous colluder best-None bug fix and full rerun.
6 scenarios x thresholds 20-40% + control, 10,000 games each, seed 20261224.
All-rational ~25% all thresholds; vs_naive optimum thr20 63.19%;
vs_hard thr30 31.52%; mixed/colluders below fair (positional externality);
adaptive erodes edge; rule vs rational 17.72%.
Notebook: `notebooks/05_opponent_strategies.ipynb`
Data: `data/opponent_strategies.csv`

---

## 2026-12-24 — Closing consolidation

Notebooks renumbered 09 player-count (2-4p), 10 more-players (5-10p),
11 opponent-strategies. All rerun end-to-end zero errors before upload.
Repo closed 24 Dec 2026 pending Kevin merge of consolidation PR;
branches deleted after merge.
