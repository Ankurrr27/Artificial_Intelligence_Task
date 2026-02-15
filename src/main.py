from graph_loader import load_nodes, load_edges
from astar import astar
from dijkstra import dijkstra
from utils import get_path
import os

# Load graph data
coords, heuristic_vals = load_nodes("data/nodes.csv")
graph = load_edges("data/edges.csv")

start = 1
goal = 12

# Run A*
parent_a, cost_a, visit_a = astar(graph, heuristic_vals, start, goal)
path_a = get_path(parent_a, start, goal)

# Run Dijkstra
parent_d, cost_d, visit_d = dijkstra(graph, start, goal)
path_d = get_path(parent_d, start, goal)

# Print results
print("\n--- FINAL RESULT ---")

print("\nA* Path:", path_a)
print("A* Cost:", cost_a)
print("Nodes Explored:", visit_a)

print("\nDijkstra Path:", path_d)
print("Dijkstra Cost:", cost_d)
print("Nodes Explored:", visit_d)

# Create output folder if not exists
os.makedirs("output", exist_ok=True)

# Save results
with open("output/astar_path.csv", "w") as f:
    f.write(str(path_a))

with open("output/dijkstra_path.csv", "w") as f:
    f.write(str(path_d))

with open("output/comparison.txt", "w") as f:
    f.write("A* Cost: " + str(cost_a) + "\n")
    f.write("A* Nodes Explored: " + str(visit_a) + "\n\n")
    f.write("Dijkstra Cost: " + str(cost_d) + "\n")
    f.write("Dijkstra Nodes Explored: " + str(visit_d))


