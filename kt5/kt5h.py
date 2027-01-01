import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    cars = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]

    cars.sort()

    best = [1] * n
    for i in range(n):
        h, a = cars[i]
        for j in range(i):
            if cars[j][0] < h and cars[j][1] > a and best[j] + 1 > best[i]:
                best[i] = best[j] + 1

    print(max(best))

main()