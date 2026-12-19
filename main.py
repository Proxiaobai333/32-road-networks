#!/usr/bin/env python3
"""32 Road Networks: multi-source Dijkstra shortest paths (optimized).

Input (per map): 'N M S', then S hub indices, then M lines 'u v w'
(directed, non-negative weights). A stream starts with T = number of maps.
Output per map: '<reachable_count> <sum_of_shortest_distances>'.

Grading I/O: reads each /input/<id>.in (directory from MAKEFUN_INPUT_DIR,
falling back to /input) and writes answers to /output/<id>.out (directory
from MAKEFUN_OUTPUT_DIR, falling back to /output). With no input files
present it reads stdin and writes stdout, for local manual checks.

Speed: pure standard library (the graders install nothing). Dijkstra uses
packed integer heap keys ((dist << 13) | node, valid since N <= 5000 <
8192) over flat CSR arrays, and accumulates the answer as nodes settle.
"""
import sys
import os
import glob
from heapq import heappush, heappop

INF = 10 ** 18
SHIFT = 13
MASK = (1 << SHIFT) - 1


def dijkstra(n, off, to, wt, hubs):
    """Multi-source Dijkstra over CSR arrays; return (reachable, dist_sum)."""
    dist = [INF] * n
    heap = []
    push = heappush
    pop = heappop
    for h in hubs:
        if 0 <= h < n and dist[h] != 0:
            dist[h] = 0
            push(heap, h)  # key = (0 << SHIFT) | h
    count = 0
    total = 0
    while heap:
        key = pop(heap)
        d = key >> SHIFT
        u = key & MASK
        if d != dist[u]:
            continue
        count += 1
        total += d
        start = off[u]
        end = off[u + 1]
        for idx in range(start, end):
            v = to[idx]
            nd = d + wt[idx]
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << SHIFT) | v)
    return count, total


# --------------------------------------------------------------------------
# solver
# --------------------------------------------------------------------------

def _build_csr_py(data, j, n, m):
    """Build CSR (off, to, wt) from edge tokens starting at data[j]."""
    deg = [0] * n
    end = j + 3 * m
    for k in range(j, end, 3):
        deg[data[k]] += 1
    off = [0] * (n + 1)
    acc = 0
    for v in range(n):
        off[v] = acc
        acc += deg[v]
    off[n] = acc
    to = [0] * m
    wt = [0] * m
    pos = off[:-1]  # mutable copy of write cursors
    for k in range(j, end, 3):
        u = data[k]
        p = pos[u]
        to[p] = data[k + 1]
        wt[p] = data[k + 2]
        pos[u] = p + 1
    return off, to, wt


def _solve_stream_py(data):
    total_len = len(data)
    if total_len == 0:
        return []

    def try_parse(start, count):
        results = []
        i = start
        for _ in range(count):
            if i + 3 > total_len:
                return None
            n = data[i]
            m = data[i + 1]
            s = data[i + 2]
            if n < 0 or m < 0 or s < 0:
                return None
            j = i + 3
            if j + s + 3 * m > total_len:
                return None
            hubs = data[j:j + s]
            off, to, wt = _build_csr_py(data, j + s, n, m)
            i = j + s + 3 * m
            results.append(dijkstra(n, off, to, wt, hubs))
        return results, i

    t = data[0]
    if t >= 1:
        got = try_parse(1, t)
        if got is not None and got[1] == total_len:
            return ["%d %d" % r for r in got[0]]
    got = try_parse(0, 1)
    if got is not None and got[1] == total_len:
        return ["%d %d" % r for r in got[0]]
    if t >= 1:
        got = try_parse(1, t)
        if got is not None:
            return ["%d %d" % r for r in got[0]]
    got = try_parse(0, 1)
    if got is not None:
        return ["%d %d" % r for r in got[0]]
    return []


def solve_raw(raw):
    return _solve_stream_py(list(map(int, raw.split())))


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    paths = sorted(glob.glob(os.path.join(in_dir, "*.in")))
    if paths:
        os.makedirs(out_dir, exist_ok=True)
        for p in paths:
            with open(p, "rb") as f:
                out = solve_raw(f.read())
            name = os.path.splitext(os.path.basename(p))[0] + ".out"
            with open(os.path.join(out_dir, name), "wb") as f:
                f.write(("\n".join(out) + ("\n" if out else "")).encode())
    else:
        out = solve_raw(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
