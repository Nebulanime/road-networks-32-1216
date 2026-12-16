"""Road Networks 32: fastest exact multi-source Dijkstra (Python 3.13, stdlib only).

I/O contract: reads the single *.in file in $MAKEFUN_INPUT_DIR (fallback /input)
and writes <stem>.out to $MAKEFUN_OUTPUT_DIR (fallback /output). stdin/stdout
are never touched.
"""
import os
from _heapq import heappush, heappop

INF = 1 << 62


def solve(data):
    toks = data.split()
    maps = int(toks[0])
    pos = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(maps):
        n = int(toks[pos])
        m = int(toks[pos + 1])
        s = int(toks[pos + 2])
        pos += 3
        end = pos + s
        hubs = [int(x) for x in toks[pos:end]]
        pos = end
        end = pos + 3 * m
        adj = [{} for _ in range(n)]
        it = map(int, toks[pos:end])
        pos = end
        for u, v, w in zip(it, it, it):
            edge = adj[u]
            old = edge.get(v)
            if old is None or w < old:
                edge[v] = w
        dist = [INF] * n
        heap = sorted(hubs)
        for h in hubs:
            dist[h] = 0
        cnt = 0
        total = 0
        while heap:
            e = pop(heap)
            d = e >> 16
            u = e & 65535
            if d != dist[u]:
                continue
            cnt += 1
            total += d
            if cnt == n:
                break
            for v, w in adj[u].items():
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 16) | v)
        out.append("%d %d\n" % (cnt, total))
    return out


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(e for e in os.listdir(indir) if e.endswith(".in"))
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    lines = solve(data)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as f:
        f.write("".join(lines).encode())


if __name__ == "__main__":
    main()
