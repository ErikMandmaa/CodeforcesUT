import sys

def main():
    data = sys.stdin.read().split()
    m, n = int(data[0]), int(data[1])
    values = list(map(int, data[2:2 + m * n]))
    grid = [values[i * n:(i + 1) * n] for i in range(m)]

    best = None
    for top in range(m):
        col_sums = [0] * n
        for bottom in range(top, m):
            row = grid[bottom]
            for j in range(n):
                col_sums[j] += row[j]

            current = col_sums[0]
            row_best = current
            for j in range(1, n):
                x = col_sums[j]
                current = max(x, current + x)
                if current > row_best:
                    row_best = current

            if best is None or row_best > best:
                best = row_best

    print(best)

main()