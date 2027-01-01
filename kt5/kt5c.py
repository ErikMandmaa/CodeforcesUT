import sys

def main():
    s = int(sys.stdin.read().split()[0])

    denominations = [5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000]

    ways = [0] * (s + 1)
    ways[0] = 1
    for d in denominations:
        for amount in range(d, s + 1):
            ways[amount] += ways[amount - d]

    print(ways[s])

main()