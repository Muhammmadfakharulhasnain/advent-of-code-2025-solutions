grid = [
"@.@...@@@....@@@@@@@.@@@.@..@@@@@@@@.@@@@@@@@.@.@@@@@@.@@@@@@@@.@@.@.@@@@.@@.@.@...@@@@@@@.@.@.@.@@@@@.@@.@@.@.@@@@@@@@@@@@@@...@@@@.@.@@...",
# (all rows from your provided grid here - omitted for brevity, but include the full list)
"@....@@@@@@...@@@@@@..@@@@@@@.@@.@...@@.@@.@.@..@..@@@@@@@.@..@@@..@..@@....@@@@..@.@@..@.@@.@@.@...@@@..@@@.@.@.@.@.@@@..@.@@@@.@@.@.@..@@."
]

rows = len(grid)
cols = len(grid[0])

directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

def count_accessible(g):
    count = 0
    for r in range(rows):
        for c in range(cols):
            if g[r][c] == '@':
                adj = sum(1 for dr, dc in directions
                          if 0 <= r+dr < rows and 0 <= c+dc < cols and g[r+dr][c+dc] == '@')
                if adj < 4:
                    count += 1
    return count

print("Part 1:", count_accessible(grid))