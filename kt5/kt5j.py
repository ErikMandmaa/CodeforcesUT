import sys
 
def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    L = int(data[0])
    N = L // 10
    vals = [int(x) for x in data[1:1 + 10 * N]]
    vals += [0] * (10 * N - len(vals))
    wind = [vals[r * N:(r + 1) * N] for r in range(10)][::-1]
 
    INF = 10**18
    dp = [INF] * 10
    dp[0] = 0
    for i in range(N):
        ndp = [INF] * 10
        last = i == N - 1
        for h in range(10):
            if dp[h] == INF:
                continue
            w = wind[h][i] // 10
            for dh, c in ((0, 30), (1, 60), (-1, 20)):
                nh = h + dh
                if last:
                    if nh != 0:
                        continue
                elif nh < 1 or nh > 9:
                    continue
                v = dp[h] + c - w
                if v < ndp[nh]:
                    ndp[nh] = v
        dp = ndp
    print(dp[0])
 
if __name__ == "__main__":
    solve()