import sys

def main():
    data = sys.stdin.read().split()
    t, w, n = int(data[0]), int(data[1]), int(data[2])
    depths = []
    values = []
    for i in range(n):
        depths.append(int(data[3 + 2 * i]))
        values.append(int(data[4 + 2 * i]))

    costs = [3 * w * d for d in depths]

    dp = [[0] * (t + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        cost, value = costs[i - 1], values[i - 1]
        prev, cur = dp[i - 1], dp[i]
        for c in range(t + 1):
            cur[c] = prev[c]
            if cost <= c and prev[c - cost] + value > cur[c]:
                cur[c] = prev[c - cost] + value

    taken = [False] * n
    c = t
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            taken[i - 1] = True
            c -= costs[i - 1]

    out = [f"{depths[i]} {values[i]}" for i in range(n) if taken[i]]
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

main()