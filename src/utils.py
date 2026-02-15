def get_path(parent, start, goal):
    path = []
    node = goal

    while node != start:
        path.append(node)
        node = parent[node]

    path.append(start)
    return path[::-1]
