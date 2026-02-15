# AI Path Planning using A* and Dijkstra

## Overview

This project implements path planning using the A* Search Algorithm and compares its performance with Dijkstra’s Algorithm on a motion planning graph used in robotic navigation.

The objective is to find the optimal path from a start node to a goal node using graph search techniques.

---

## Project Structure

AI_Pathfinding_Project/

├── data/  
│   ├── nodes.csv  
│   └── edges.csv  

├── src/  
│   ├── main.py  
│   ├── astar.py  
│   ├── dijkstra.py  
│   ├── graph_loader.py  
│   ├── heuristic.py  
│   └── utils.py  

├── output/  
│   ├── astar_path.csv  
│   ├── dijkstra_path.csv  
│   └── comparison.txt  

├── report/  
│   └── report.txt  

└── README.md  

---

## Input Files

### nodes.csv

Format:

ID, x, y, heuristic-cost-to-go

Contains:

- Node ID
- Position in plane
- Predefined heuristic estimate to goal

---

### edges.csv

Format:

ID1, ID2, Cost

Represents bidirectional connections between nodes.

---

## Algorithms Used

### A* Search

Uses evaluation function:

f(n) = g(n) + h(n)

Where:
g(n) = actual path cost from start  
h(n) = heuristic estimate to goal  

---

### Dijkstra’s Algorithm

Computes shortest path without heuristic guidance.

---

## How to Run

Step 1: Open terminal in project root folder.

Step 2: Run:

python src/main.py

---

## Output

After execution, results are generated inside:

output/

Files created:

astar_path.csv → Path found by A*  
dijkstra_path.csv → Path found by Dijkstra  
comparison.txt → Cost and nodes explored  

---

## Start and Goal

Start Node = 1  
Goal Node = 12  

---

## Key Observation

A* explores fewer nodes than Dijkstra while still producing the optimal path.

---

## Requirements

Python 3.x  
No external libraries required  

---

## Author

Ankur  
B.Tech CSE+ECE
