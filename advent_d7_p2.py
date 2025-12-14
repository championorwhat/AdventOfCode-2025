from collections import defaultdict

grid = [list(line.rstrip("\n")) for line in open("input_d7.txt")]
rows = len(grid)
cols = len(grid[0])

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start = (r, c)
            break
dp = defaultdict(int)
dp[start] = 1

for r in range(start[0], rows - 1):
    next_dp = defaultdict(int)
    for (cr, cc), count in dp.items():
        nr = cr + 1
        if nr >= rows:
            continue
        cell = grid[nr][cc]

        if cell == '.':
            next_dp[(nr, cc)] += count

        elif cell == '^':
            if cc - 1 >= 0:
                next_dp[(nr, cc - 1)] += count
            if cc + 1 < cols:
                next_dp[(nr, cc + 1)] += count

    dp = next_dp

answer = sum(dp.values())
print(answer)