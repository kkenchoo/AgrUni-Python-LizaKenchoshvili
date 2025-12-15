graph1 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'E': ['G'],
    'M': ['I', 'P'],
    'P': ['K', 'L']
}

def path_finder(path, graph):
    paths = path.split(',')
    start, end = paths[0], paths[1]
    queue = [start]
    visited = set()

    while queue:
        current = queue.pop(0)

        if current == end:
            return True

        visited.add(current)

        if current in graph:
            for neighbor in graph[current]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return False

print(path_finder('A,G', graph1))
print(path_finder('A,I', graph1))
print(path_finder('B,A', graph1))
print(path_finder('M,L', graph1))