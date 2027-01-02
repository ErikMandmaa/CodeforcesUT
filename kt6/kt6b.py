import sys

def main():
    data = sys.stdin.buffer.read().split()
    m, n = int(data[0]), int(data[1])
    rows = data[2:2 + m]
    grid = bytearray(m * n)
    for i in range(m):
        row = rows[i]
        base = i * n
        for j in range(min(n, len(row))):
            if row[j] == 109:
                grid[base + j] = 1
    best = 0
    for start in range(m * n):
        if grid[start]:
            grid[start] = 0
            stack = [start]
            size = 0
            while stack:
                cur = stack.pop()
                size += 1
                r, c = divmod(cur, n)
                left = cur - 1 if c > 0 else cur + n - 1
                right = cur + 1 if c < n - 1 else cur - n + 1
                for nb in (left, right):
                    if grid[nb]:
                        grid[nb] = 0
                        stack.append(nb)
                if r > 0 and grid[cur - n]:
                    grid[cur - n] = 0
                    stack.append(cur - n)
                if r < m - 1 and grid[cur + n]:
                    grid[cur + n] = 0
                    stack.append(cur + n)
            if size > best:
                best = size
    print(best)

main()