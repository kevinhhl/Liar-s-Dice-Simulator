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
