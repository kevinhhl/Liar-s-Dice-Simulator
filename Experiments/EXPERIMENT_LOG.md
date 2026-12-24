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
