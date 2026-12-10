#!/usr/bin/env python3
"""Shortest Path Blitz: fastest solver.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
For each query (s, t) the answer is the least total weight of a directed
path from s to t, or -1 when t is unreachable from s.

Method: fast bulk input parsing, parallel-edge reduction to the minimum
weight per (u, v) pair, then Dijkstra (heapq) once per distinct query
source, stopping as soon as every target asked from that source is
settled.  All arithmetic is exact Python integers.
"""

import os
from heapq import heappop, heappush


def load_case():
    """Read the single case file under /input and parse it.

    Returns (n, adjacency, queries) where adjacency[u] is a list of
    (v, w) with parallel edges reduced to the minimum weight, and
    queries is a list of (s, t) in input order.
    """
    # The harness mounts the case under /input and /output in the
    # sandbox, and passes the same paths through MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR (which point at temp dirs under the local
    # process driver); honour the env vars, fall back to the mounts.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    data = open(os.path.join(in_dir, name), "rb").read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Deduplicate parallel edges: keep the minimum weight per (u, v).
    best = {}
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        key = (u, v)
        old = best.get(key)
        if old is None or w < old:
            best[key] = w

    adj = [[] for _ in range(n)]
    for (u, v), w in best.items():
        adj[u].append((v, w))

    queries = []
    for _ in range(q):
        queries.append((nums[idx], nums[idx + 1]))
        idx += 2
    return n, adj, queries


def solve(n, adj, queries):
    """Answer every query, one Dijkstra run per distinct source.

    Runs stop as soon as all targets asked from that source are settled.
    Repeated (s, t) pairs are answered from a per-source cache.
    """
    answers = [-1] * len(queries)

    # Group query indices by source, and distinct targets per source.
    by_source = {}
    for qi, (s, t) in enumerate(queries):
        by_source.setdefault(s, []).append(qi)

    # One shared distance array, reset per source via the touched list,
    # so a run costs O(reach) instead of O(N) per source.  2**62 exceeds
    # any possible path total (<= 25000 * 10**12).
    INF = 1 << 62
    dist = [INF] * n

    for s, qidxs in by_source.items():
        targets = {}
        for qi in qidxs:
            t = queries[qi][1]
            targets.setdefault(t, []).append(qi)
        pending = set(targets)

        # s == t is always 0; settle it without searching.
        if s in pending:
            for qi in targets[s]:
                answers[qi] = 0
            pending.discard(s)

        if not pending:
            continue

        dist[s] = 0
        touched = [s]
        heap = [(0, s)]
        while heap and pending:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in pending:
                for qi in targets[u]:
                    answers[qi] = d
                pending.discard(u)
                if not pending:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for v in touched:
            dist[v] = INF
    return answers


def main():
    n, adj, queries = load_case()
    answers = solve(n, adj, queries)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    os.makedirs(out_dir, exist_ok=True)
    in_name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    out_name = in_name.replace(".in", ".out")
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(str(a) for a in answers))
        if answers:
            f.write("\n")


if __name__ == "__main__":
    main()
