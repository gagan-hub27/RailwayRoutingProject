from collections import deque

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        current, path = queue.popleft()
        if current == goal:
            cost = sum(graph[path[i]][path[i+1]].get('travel_time', 0) for i in range(len(path)-1))

            departure_time = "08:00"
            arrival_time   = "08:" + str(int(00 + cost)).zfill(2)
            delay_time     = 0

            return {
                'route': path,
                'cost': cost,
                'departure_time': departure_time,
                'arrival_time':   arrival_time,
                'delay_time':     delay_time,
                'optimal_route': path,
                'optimal_cost': cost,
                'optimal_departure_time': departure_time,
                'optimal_arrival_time':   arrival_time,
                'optimal_delay_time':     delay_time
            }
        for nbr in graph.successors(current):
            if nbr not in visited:
                visited.add(nbr)
                queue.append((nbr, path + [nbr]))
    return {
        'route': None,
        'cost': float('inf'),
        'departure_time': '',
        'arrival_time':   '',
        'delay_time':     None,
        'optimal_route': None,
        'optimal_cost': float('inf'),
        'optimal_departure_time': '',
        'optimal_arrival_time':   '',
        'optimal_delay_time': None
    }
