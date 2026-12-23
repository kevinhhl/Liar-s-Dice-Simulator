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
