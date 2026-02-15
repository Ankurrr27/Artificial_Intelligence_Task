import heapq

def dijkstra(graph, start, goal):

    pq = []
    heapq.heappush(pq, (0, start))

    dist = {start: 0}
    parent = {}
    visited = 0

    while pq:
        cost, current = heapq.heappop(pq)
        visited += 1

        if current == goal:
            break

        for neighbor, w in graph.get(current, []):
            new_cost = cost + w

            if neighbor not in dist or new_cost < dist[neighbor]:
                dist[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor))
                parent[neighbor] = current

    return parent, dist.get(goal, float('inf')), visited
