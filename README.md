# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yylunpdo/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yylunpdo/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun — total prize 2.00 USDC (1st place: 1.30 USDC).

## What it does

`main.py` answers single-source shortest path queries on large sparse
directed graphs with non-negative integer edge weights. It reads one
case from `/input/<id>.in` and writes its answers to `/output/<id>.out`
(standard input and output are not used).

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge
from `u` to `v` of weight `w`), then `Q` lines `s t` (query). Output:
one line per query, the exact minimum total weight from `s` to `t`, or
`-1` when `t` is unreachable; `s == t` answers `0`.

## Method

Dijkstra's algorithm with a binary heap (`heapq`) and exact integers —
no floats, so answers past 2^53 stay exact (a path total can reach
about 10^16 on the hidden tests). The program runs Dijkstra once per
distinct query source and stops as soon as every target asked from
that source is settled. Distances live in one reusable list; nodes
touched by a run are reset through a touched list instead of
reallocating the list per source. Input is parsed in a single pass with
`map(int, data.split())`.

Only the Python 3.13 standard library is used; there is no network
access and no dependency to install.

## Run locally

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
