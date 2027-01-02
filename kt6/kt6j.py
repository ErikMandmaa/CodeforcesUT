import sys
import heapq

def main():
    lines = [l for l in sys.stdin.read().splitlines() if l.strip()]
    n, k = map(int, lines[0].split())
    speed = list(map(int, lines[1].split()))
    stops = [list(map(int, lines[2 + i].split())) for i in range(n)]
    on = [set(s) for s in stops]
    INF = float('inf')
    dist = {}
    pq = []
    for e in range(n):
        if 0 in on[e]:
            dist[(e, 0)] = 0
            pq.append((0, e, 0))
    heapq.heapify(pq)
    while pq:
        d, e, f = heapq.heappop(pq)
        if d > dist.get((e, f), INF):
            continue
        if f == k:
            print(d)
            return
        for g in stops[e]:
            nd = d + abs(g - f) * speed[e]
            if nd < dist.get((e, g), INF):
                dist[(e, g)] = nd
                heapq.heappush(pq, (nd, e, g))
        for e2 in range(n):
            if e2 != e and f in on[e2]:
                nd = d + 60
                if nd < dist.get((e2, f), INF):
                    dist[(e2, f)] = nd
                    heapq.heappush(pq, (nd, e2, f))
    print(-1)

main()