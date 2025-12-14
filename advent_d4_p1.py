grid = []

with open("input_d4.txt") as f:
    for line in f:
        grid.append(line.strip())

rows = len(grid)
cols = len(grid[0])

directions = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1)
]

accessible = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != '@':
            continue

        neighbors = 0
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == '@':
                    neighbors += 1

        if neighbors < 4:
            accessible += 1

print(accessible)