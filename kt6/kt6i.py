import sys
import heapq

def main():
    data = sys.stdin.buffer.read().split()
    n, m, a, o = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    adj = [[] for _ in range(n)]
    idx = 4
    for _ in range(m):
        u, v, w = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        adj[u].append((v, w))
        adj[v].append((u, w))
    INF = float('inf')
    dist = [INF] * n
    dist[a] = 0
    pq = [(0, a)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        if u == o:
            print(d)
            return
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    print(-1)

main()