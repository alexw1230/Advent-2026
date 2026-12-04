def count_code(c):
    size = len(c)
    for cyc_size in range(1, size):
        flag = False
        for cyc_num in range(cyc_size):
            current = c[cyc_num]
            for hop in range(1,int(size/cyc_size)+1):
                if cyc_num+hop*cyc_size < size:
                    if current == '?' and c[cyc_num+hop*cyc_size] != '?':
                        current = c[cyc_num+hop*cyc_size]
                    if c[cyc_num+hop*cyc_size] != current and c[cyc_num+hop*cyc_size] != '?':
                        flag = True
                        break
            if flag:
                break
        if not flag:
            return cyc_size
    return size

count = 0
with open("Data/input-4.txt", "r") as f:
    for line in f:
        count += count_code(line.strip('\n'))
print(count)