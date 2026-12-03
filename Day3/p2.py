def search(i,j,grid):
    count = 0
    for k in range(i, len(grid)):
        for l in range(j+1,len(grid)):
            if grid[k][l] == '#':
                a = l - j
                b = k - i
                if i+a < len(grid) and j-b >= 0 and k+a < len(grid) and l-b >= 0:
                    if grid[i+a][j-b] == '#' and grid[k+a][l-b] == '#':
                        count += 1
    return count

grid = []
with open("Data/input-3.txt", "r") as f:
    for line in f:
        grid.append(list(line.strip('\n')))
full = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == '#':
            full += search(i,j,grid)
print(full)

