lookup = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


with open("Data/input-2.txt", "r") as f:
    cmd = f.readline().strip('\n')

current = 0
sum = 0

for l in cmd:
    target = lookup[l]
    if target > current:
        sum += target - current
    else:
        sum += target - current + 6
    current = target

print(sum)