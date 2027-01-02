import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    words = data[1:1 + n]
    src, dst = data[1 + n], data[2 + n]
    nodes = list(dict.fromkeys(words + [src, dst]))
    def adjacent(a, b):
        if len(a) != len(b):
            return False
        diff = 0
        for x, y in zip(a, b):
            if x != y:
                diff += 1
                if diff > 1:
                    return False
        return diff == 1
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        if u == dst:
            break
        for v in nodes:
            if v not in dist and adjacent(u, v):
                dist[v] = dist[u] + 1
                q.append(v)
    print(dist.get(dst, 0))

main()