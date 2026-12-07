import re
from collections import deque
with open("Data/input-5.txt", "r") as f:
    line = f.readline().strip('\n').split()


def nothing(val, button_val):
    if val == 0:
        return button_val
    else:
        return 10*val+button_val

def star(val,button_val):
    return val*button_val

def div(val, button_val):
    return int(val/button_val)

def arrow(val, a, b):
    valstr = str(val)
    return int(valstr.replace(str(a),str(b)))

def oct(val):
    octal = 0
    i = 0
    while val > 0:
        digit = val % 8
        val = int(val/8)
        octal += digit * 10**i
        i += 1
    return octal

def bksp(val):
    return int(val/10)

def interpret(val, cmd):
    if cmd == "[oct]":
        return oct(val)
    elif cmd == "[bksp]":
        return bksp(val)
    elif m := re.fullmatch(r"\[\*(.+?)\]", cmd):
        a = m.group(1)
        return star(val, int(a))
    elif m := re.fullmatch(r"\[/(.+?)\]", cmd):
        a = m.group(1)
        return div(val, int(a))
    elif m := re.fullmatch(r"\[(.+?)->(.+?)\]", cmd):
        a, b = m.groups()
        return arrow(val, int(a), int(b))
    elif m := re.fullmatch(r"\[(.+?)\]", cmd):
        a = m.group(1)
        return nothing(val, int(a))
    

def solve(commands):
    visited = {0}
    queue = deque([0])
    
    while queue:
        node = queue.popleft()
        for cmd in line:
            neighbor = int(interpret(node, cmd))
            if 0 <= neighbor < 10000 and neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
    return visited

sum = 0
answers = solve(0)

for element in answers:
    sum += element

print(sum)