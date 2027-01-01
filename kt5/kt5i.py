import sys

def main():
    data = sys.stdin.read().split()
    k = int(data[0])
    n = int(data[1])
    heights = [int(x) for x in data[2:2 + n]]

    if k <= 0:
        print(0, 0)
        return

    limit = min(sum(heights), k + max(heights) - 1) if heights else 0

    INF = float('inf')
    fewest = [INF] * (limit + 1)
    fewest[0] = 0
    for h in heights:
        for s in range(limit, h - 1, -1):
            if fewest[s - h] + 1 < fewest[s]:
                fewest[s] = fewest[s - h] + 1

    for s in range(k, limit + 1):
        if fewest[s] != INF:
            print(fewest[s], s)
            return

    print(0, 0)  

main()