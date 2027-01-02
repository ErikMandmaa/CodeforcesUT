import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    m, n = int(data[0]), int(data[1])
    grid = []
    idx = 2
    for _ in range(m):
        grid.append([int(x) for x in data[idx:idx + n]])
        idx += n
    sr, sc, er, ec = int(data[idx]), int(data[idx + 1]), int(data[idx + 2]), int(data[idx + 3])
    sd = "NESW".index(data[idx + 4][0].upper())
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]

    def ok(r, c):
        if r < 1 or r > m - 1 or c < 1 or c > n - 1:
            return False
        return not (grid[r - 1][c - 1] or grid[r - 1][c] or grid[r][c - 1] or grid[r][c])

    if not ok(sr, sc) or not ok(er, ec):
        print(0 if (sr, sc) == (er, ec) else -1)
        return
    dist = [[[-1] * 4 for _ in range(n + 1)] for _ in range(m + 1)]
    dist[sr][sc][sd] = 0
    q = deque([(sr, sc, sd)])
    while q:
        r, c, d = q.popleft()
        t = dist[r][c][d]
        if r == er and c == ec:
            print(t)
            return
        for nd in ((d + 1) % 4, (d + 3) % 4):
            if dist[r][c][nd] == -1:
                dist[r][c][nd] = t + 1
                q.append((r, c, nd))
        nr, nc = r, c
        for _ in range(3):
            nr += dr[d]
            nc += dc[d]
            if not ok(nr, nc):
                break
            if dist[nr][nc][d] == -1:
                dist[nr][nc][d] = t + 1
                q.append((nr, nc, d))
    print(-1)

main()