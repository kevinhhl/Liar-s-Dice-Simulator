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
