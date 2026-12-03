grid = []
with open("Data/input-3.txt", "r") as f:
    for line in f:
        grid.append(list(line.strip('\n')))
count = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == '#':
            for k in range(1,len(grid)-max(i,j)):
                if grid[i][j+k] == '#' and grid[i+k][j] == '#' and grid[i+k][j+k] == '#':
                    count += 1
print(count)