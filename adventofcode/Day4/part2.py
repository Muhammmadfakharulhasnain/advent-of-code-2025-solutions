grid = [
# (same full grid as above)
]

rows = len(grid)
cols = len(grid[0])

directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

total_removed = 0
current_grid = [list(row) for row in grid]  # Make mutable

while True:
    to_remove = []
    for r in range(rows):
        for c in range(cols):
            if current_grid[r][c] == '@':
                adj = sum(1 for dr, dc in directions
                          if 0 <= r+dr < rows and 0 <= c+dc < cols and current_grid[r+dr][c+dc] == '@')
                if adj < 4:
                    to_remove.append((r, c))

    if not to_remove:
        break

    total_removed += len(to_remove)

    for r, c in to_remove:
        current_grid[r][c] = '.'

print("Part 2:", total_removed)