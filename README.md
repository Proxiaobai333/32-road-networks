# 32 Road Networks — Fastest Python Shortest Paths

![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)
![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/proxiaobai333/32-road-networks/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/proxiaobai333/32-road-networks/reward.svg)

Entry for the make.fun bounty [32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

## Approach

Multi-source Dijkstra over flat CSR adjacency arrays, pure Python standard
library:

- All hubs enter the heap at distance 0; heap keys are packed into single
  integers `(dist << 13) | node` (valid since N ≤ 5000 < 8192), which is
  faster than tuple keys.
- Adjacency is built by counting sort into flat `off`/`to`/`wt` arrays.
- Reachable count and distance sum are accumulated as nodes settle, so no
  final scan is needed.
- Input is tokenized in one pass with `map(int, raw.split())`.

## I/O

Reads `/input/<id>.in` (directory from `MAKEFUN_INPUT_DIR`, falling back to
`/input`) and writes one answer line per map to `/output/<id>.out`
(directory from `MAKEFUN_OUTPUT_DIR`, falling back to `/output`). Each line
is `<reachable_count> <sum_of_shortest_distances>`. With no input files
present it reads stdin and writes stdout for local checks.

## License

MIT — see `LICENSE`.
