import heapq
from heuristic import heuristic

def astar(graph, heuristic_vals, start, goal):

    pq = []
    heapq.heappush(pq, (0, start))

    g = {start: 0}
    parent = {}
    visited = 0

    while pq:
        _, current = heapq.heappop(pq)
        visited += 1

        if current == goal:
            break

        for neighbor, cost in graph.get(current, []):
            new_cost = g[current] + cost

            if neighbor not in g or new_cost < g[neighbor]:
                g[neighbor] = new_cost
                f = new_cost + heuristic(neighbor, heuristic_vals)
                heapq.heappush(pq, (f, neighbor))
                parent[neighbor] = current

    return parent, g.get(goal, float('inf')), visited
