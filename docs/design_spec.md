# Design Specification

## Graph Model

Nodes represent stations; edges represent track segments with attributes `travel_time` and `capacity`.

## Algorithms
- A* (A* search algorithm) for shortest path.
- DFS (Depth‑First Search) to enumerate possible paths.
- AO* (AO* algorithm) for AND/OR decisions.
- Hill‑Climbing for local optimisation.

## Delay Handling
Simulate delay events by increasing weights on edges or track failures, then trigger re‑routing.

