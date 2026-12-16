# 32 Road Networks: Fastest Python Shortest Paths

[![Bounty](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![Rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Nebulanime/road-networks-32-1216/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![Reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Nebulanime/road-networks-32-1216/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## Algorithm

`main.py` solves each map with an exact multi-source Dijkstra search. Every hub
starts at distance zero, so the search computes the shortest distance from the
nearest hub to all reachable nodes in one pass. The graph uses non-negative
integer edge weights, and duplicate arcs are collapsed to their cheapest weight. A
binary heap stores packed `(distance, node)` keys for fast comparisons. For
each map, the solver outputs the number of reachable nodes and the sum of their
shortest distances.

Complexity is `O((n + m) log n)` time and `O(n + m)` memory per map.

## Usage

The program reads the single `.in` file from `MAKEFUN_INPUT_DIR` (falling back
to `/input`) and writes the matching `.out` file to `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`). It uses only the Python standard library.

```bash
MAKEFUN_INPUT_DIR=./input MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Input begins with the number of maps. Each map provides `n`, `m`, the number
of hubs, the hub indices, and then `m` directed weighted edges. Output contains
one line per map: `<reachable-count> <distance-sum>`.

## License

See `LICENSE`.
