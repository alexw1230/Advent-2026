from collections import deque

def bfs(graph, start_node, targets):
    distances = {start_node: 0}
    queue = deque([start_node])
    target_distances = []
    while queue:
        current = queue.popleft()
        if current in targets:
            targets.remove(current)
            target_distances.append((current, distances[current]))
        if not targets:
            return target_distances
        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
            
    return None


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

#targets = {1:(47,30), 2:(29,59), 3:(56,35)}

mappings = []
for corner in corners:
    for element in bfs(map,corner,[1,2,3]):
        mappings.append((corner, *element))
mappings = sorted(mappings, key=lambda x: (x[2]))
print(mappings)
