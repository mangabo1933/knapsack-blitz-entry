# 0/1 Knapsack Blitz — entry by @mang-abo

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mangabo1933/knapsack-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mangabo1933/knapsack-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An entry for the make.fun bounty
[0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` (Python 3, standard library only) solves a batch of exact
0/1 knapsack cases: it reads the batch from the single file in
`/input` and writes one answer per case to `/output`. Every case is
guaranteed to meet at least one of four bounds, and the solver picks
the exact method that fits each case:

- all usable items fit → their total value;
- `n × W` small → DP over capacities;
- `n × total value` small → DP over values (minimum weight);
- `n ≤ 34` → meet in the middle over a Pareto frontier.

Verified against the bounty's public examples (4/4 match) and against
brute force on 300 random small cases (300/300 match).

Licensed under the MIT License (see `LICENSE`).
