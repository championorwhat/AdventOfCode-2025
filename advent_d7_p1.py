grid = [list(line.rstrip("\n")) for line in open("input_d7.txt")]

rows = len(grid)
cols = len(grid[0])

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start_col = c
            break

active = {(0, start_col)}
used_splitters = set()
splits = 0

while active:
    new_active = set()

    for r, c in active:
        nr = r + 1
        if nr >= rows:
            continue

        cell = grid[nr][c]

        if cell == '.':
            new_active.add((nr, c))

        elif cell == '^':
            if (nr, c) not in used_splitters:
                used_splitters.add((nr, c))
                splits += 1

                if c - 1 >= 0:
                    new_active.add((nr, c - 1))
                if c + 1 < cols:
                    new_active.add((nr, c + 1))

    active = new_active

print(splits)