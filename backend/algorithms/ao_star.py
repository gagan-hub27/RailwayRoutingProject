from .astar import astar

def ao_star(graph, start, goal):
    # Simple fallback to A* for now
    return astar(graph, start, goal)
