<div align="center">

# 🎲 Liar's Dice — Opponent Strategies

### Fixed 4 players · threshold as tunable argument · who you face decides edge

**Branch `experiment/opponent-strategies`** · from `main` · 1s wild

</div>

---

## Abstract

Table30 edge was measured against one opponent model. This branch fixes
4-player configuration and varies opponent strategies, sweeping agent call
threshold 20/25/30/35/40% in each field, 10,000 games per configuration.

## Hypothesis

Threshold optimum is field-specific; all-rational field yields fair share
at every threshold; edge grows as opponents weaken; collusion and
adaptation erode edge. Falsified if all-rational deviates from 25% beyond
noise or one threshold optimal everywhere.

## Environment and combinations

Simulated, not live: elimination, 5 dice, 1s wild, seed 20261224, opener
rotates. Agent seat 0 table-threshold; scenarios all_rational (4× table),
vs_hard, vs_naive, vs_mixed (hard+naive+bluffer), vs_colluders (pair never
call each other + hard), vs_adaptive (opponent threshold 45%→30%),
rule_vs_rational control.

## Results — seat 0 win %

| Scenario | thr20 | thr25 | thr30 | thr35 | thr40 |
|---|---:|---:|---:|---:|---:|
| all_rational | 24.69 | 25.42 | 24.28 | 24.87 | 24.73 |
| vs_hard | 30.26 | 30.98 | **31.52** | 30.34 | 28.98 |
| vs_naive | **63.19** | 61.77 | 50.51 | 35.77 | 33.67 |
| vs_mixed | **21.77** | 21.55 | 20.71 | 17.51 | 17.49 |
| vs_colluders | 18.86 | 18.85 | **19.56** | 17.74 | 17.22 |
| vs_adaptive | 24.53 | **25.83** | 25.56 | 23.05 | 21.81 |

Rule agent vs rational: 17.72%.

## Observations and conclusions

Rational field: no edge, threshold-indifferent — confirms equilibrium
logic. Naive field: lower threshold dramatically better (call rarely,
let naive execute each other; seat after agent inherits positional
externality as threshold rises). Mixed/colluder fields: agent below fair
despite optimal threshold — seat-after-agent (Hard/colluder) captures
45–62%, position and collusion overwhelm strategy. Adaptive opponents
erode edge to ~fair. Conclusion: tune threshold to field; choose seat
after strongest player; leave colluding tables.

## Files

- `notebooks/05_opponent_strategies.ipynb`
- `data/opponent_strategies.csv`
- `Experiments/EXPERIMENT_LOG.md`, `Experiments/results.csv`

## Caveats — assumptions and variables

Opponent policies are models, not measured humans; adaptive rule stylised;
colluders share no cup information (only never-call); threshold sweep
coarse 5pp steps; seat fixed for agent, positional effects confound
mixed/colluder scenarios by design and are reported, not hidden.
