import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    size = n + 1
    adj = [[] for _ in range(size)]
    idx = 2
    for _ in range(m):
        a, b = int(data[idx]), int(data[idx + 1])
        idx += 2
        if a == b:
            print("EI")
            return
        adj[a].append(b)
        adj[b].append(a)
    color = [-1] * size
    for s in range(size):
        if color[s] != -1:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    print("EI")
                    return
    print("JAH")

main()