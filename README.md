# Shortest Path Blitz — Fastest Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nguyenhuong74/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nguyenhuong74/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty **"Shortest Path Blitz: Fastest Solver Wins"** — a Python 3.13 (stdlib only) solver for single-source shortest path queries on large sparse directed graphs with non-negative integer edge weights.

## The program

`main.py` reads one case from `/input/<id>.in` and writes its answers to `/output/<id>.out`.

Input: first line `N M Q`, then `M` lines `u v w` (a directed edge `u -> v` of weight `w`), then `Q` lines `s t` (a query). Output: `Q` lines, one per query in input order, the exact minimum total weight from `s` to `t` as a decimal integer, or `-1` if `t` is unreachable.

## How it works

- **Fast parsing** — the whole input is read as bytes and converted with a single `map(int, data.split())`.
- **Parallel-edge reduction** — duplicate edges between the same pair are collapsed to the minimum weight before the search, so the heap never re-relaxes a worse copy.
- **One Dijkstra per distinct source** — queries are grouped by source; each source runs Dijkstra (binary heap via `heapq`) once, stopping as soon as every target asked from that source is settled.
- **Exact integers** — all arithmetic uses Python ints, so totals past 2^53 stay exact; zero-weight edges and zero cycles are handled (a node's distance is fixed only when popped from the heap, never when first reached).
- **Edge cases** — `s == t` answers `0` immediately, `M = 0` works, unreachable targets answer `-1`, self-loops and parallel edges are supported.

## Running locally

```sh
mkdir -p /input /output
cp <case>.in /input/
python3 main.py
cat /output/<case>.out
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=6nfavmbn)
