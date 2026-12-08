[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Kikuk00/makefun-u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Kikuk00/makefun-u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Solver

Exact 0/1 knapsack solver in Python 3.13, standard library only, built for speed.

## Approach

Each case is solved by the cheapest exact method for its shape, after
dropping unusable (weight > W) and value-0 items and checking whether
every usable item fits (then the answer is just the total value):

- **DP over capacities** when `n × W ≤ 2,000,000` — 1-D array, descending
  loop for small capacities, C-speed list comprehensions for large ones.
- **DP over values** when `n × total value ≤ 2,000,000` — min-weight per
  value, same two inner-loop variants.
- **Meet in the middle** when `n ≤ 30` — subset sums per half, Pareto
  pruning, binary search.
- **Pareto-frontier DP** as a safety net for anything else.

Input is parsed in one shot (`map(int, data.split())`); output is one
line per case.

## Run locally

```sh
mkdir -p /tmp/in /tmp/out
cp <case>.in /tmp/in/
# simulate the grader layout by pointing at /input and /output,
# or run with the real /input and /output directories mounted.
python3 main.py
```

`main.py` reads the single `.in` file in `/input` and writes the
matching `.out` file to `/output`.
