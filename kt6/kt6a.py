import sys

def main():
    data = sys.stdin.read().split()
    instr = data[-1]
    grid = [list(row) for row in data[3:-1]]
    rows = len(grid)
    dirs = {'N': 0, 'E': 1, 'S': 2, 'W': 3}
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]
    r = c = d = 0
    for i in range(rows):
        for j in range(len(grid[i])):
            if grid[i][j] in dirs:
                r, c, d = i, j, dirs[grid[i][j]]
    visited = set()
    for ch in instr:
        if ch == 'V':
            d = (d + 3) % 4
        elif ch == 'P':
            d = (d + 1) % 4
        else:
            nr, nc = r + dr[d], c + dc[d]
            if 0 <= nr < rows and 0 <= nc < len(grid[nr]) and grid[nr][nc] != '#':
                r, c = nr, nc
                if grid[r][c] == '*':
                    visited.add((r, c))
    print(len(visited))

main()
