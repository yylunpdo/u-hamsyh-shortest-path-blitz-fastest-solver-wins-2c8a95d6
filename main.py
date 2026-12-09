"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
stdin/stdout are not used.

Method: Dijkstra (binary heap, exact integers) once per distinct query
source, stopping as soon as every target asked from that source is
settled. Distances are kept in one reusable list; nodes touched by a
run are reset through a touched list instead of reallocating the list
per source. Input is parsed in one pass with map(int, data.split()).
Only the Python 3.13 standard library is used.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source; keep each answer index with its target.
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, i)]
        else:
            lst.append((t, i))

    ans = [-1] * q
    dist = [INF] * n
    heappush_local = heappush
    heappop_local = heappop

    for s, qlist in by_src.items():
        # targets: target node -> list of answer indices asking for it
        targets = {}
        for t, i in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [i]
            else:
                lst.append(i)
        remaining = len(targets)

        dist[s] = 0
        heap = [(0, s)]
        touched = [s]
        # s == t queries settle here at once: the source pops first with
        # distance 0, so they never pick up a cycle's weight or -1.
        while heap and remaining:
            d, u = heappop_local(heap)
            if d != dist[u]:
                continue
            hit = targets.pop(u, None)
            if hit is not None:
                for i in hit:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush_local(heap, (nd, v))
        for v in touched:
            dist[v] = INF

    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(str(a) for a in ans))
        f.write("\n")


if __name__ == "__main__":
    main()
