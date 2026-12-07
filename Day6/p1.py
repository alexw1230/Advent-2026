from collections import deque

def bfs(graph, start_nodes):
    visited = set(start_nodes)
    queue = deque(start_nodes)
    
    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return current

map = {}
with open("Data/input-6.txt", "r") as f:
    for line in f:
        line = line.strip('\n')
        key, val = line.split('-')
        key = int(key)
        vals = val.split(',')

        if key not in map:
            map[key] = set()
        for item in vals:
            item = int(item)
            map[key].add(item)
            if item not in map:
                map[item] = set([key])
            else:
                map[item].add(key)
    corners = []
    for key,val in map.items():
        if len(val) == 2:
            corners.append(key)

print(bfs(map,corners))