def load_nodes(file):
    coords = {}
    heuristic_vals = {}

    with open(file, 'r') as f:
        for line in f:
            if line.startswith('#') or line.strip() == "":
                continue

            parts = line.strip().split(',')

            node = int(parts[0])
            x = float(parts[1])
            y = float(parts[2])
            h = float(parts[3])

            coords[node] = (x, y)
            heuristic_vals[node] = h

    return coords, heuristic_vals


def load_edges(file):
    graph = {}

    with open(file, 'r') as f:
        for line in f:
            if line.startswith('#') or line.strip() == "":
                continue

            parts = line.strip().split(',')

            s = int(parts[0])
            t = int(parts[1])
            c = float(parts[2])

            if s not in graph:
                graph[s] = []
            if t not in graph:
                graph[t] = []

            graph[s].append((t, c))
            graph[t].append((s, c))   # bidirectional

    return graph
