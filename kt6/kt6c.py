import sys

def main():
    data = sys.stdin.read().split()
    h, w = int(data[0]), int(data[1])
    rows = data[2:2 + h]
    grid = []
    for row in rows:
        bits = []
        for ch in row[:w]:
            v = int(ch, 16)
            bits.extend(((v >> 3) & 1, (v >> 2) & 1, (v >> 1) & 1, v & 1))
        grid.append(bits)
    width = 4 * w
    seen = [[False] * width for _ in range(h)]
    count = 0
    for i in range(h):
        for j in range(len(grid[i])):
            if grid[i][j] and not seen[i][j]:
                count += 1
                seen[i][j] = True
                stack = [(i, j)]
                while stack:
                    r, c = stack.pop()
                    for dr in (-1, 0, 1):
                        for dc in (-1, 0, 1):
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < h and 0 <= nc < len(grid[nr]) and grid[nr][nc] and not seen[nr][nc]:
                                seen[nr][nc] = True
                                stack.append((nr, nc))
    print(max(count - 1, 0))

main()