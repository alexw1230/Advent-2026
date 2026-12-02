lookup = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

with open("Data/input_2_small.txt", "r") as f:
    cmd = f.readline().strip('\n')

start = min(lookup[i] for i in set(cmd) if lookup[i] > 0)
print((len(cmd)-1)*6+start)