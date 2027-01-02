import sys

def main():
    data = sys.stdin.buffer.read().split()
    m, n = int(data[0]), int(data[1])
    total = m * n
    w = [int(x) for x in data[2:2 + total]]
    INF = float('inf')
    dist = [INF] * total
    dist[0] = w[0]
    buckets = [[] for _ in range(10)]
    buckets[w[0] % 10].append(0)
    pending = 1
    cur = w[0]
    target = total - 1
    while pending:
        b = buckets[cur % 10]
        while b:
            u = b.pop()
            pending -= 1
            if dist[u] != cur:
                continue
            if u == target:
                print(cur)
                return
            r, c = divmod(u, n)
            nbs = []
            if r > 0:
                nbs.append(u - n)
            if r < m - 1:
                nbs.append(u + n)
            if c > 0:
                nbs.append(u - 1)
            if c < n - 1:
                nbs.append(u + 1)
            for v in nbs:
                nd = cur + w[v]
                if nd < dist[v]:
                    dist[v] = nd
                    buckets[nd % 10].append(v)
                    pending += 1
        cur += 1
    print(dist[target])

main()