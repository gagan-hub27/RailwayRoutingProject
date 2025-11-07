def dfs(graph, start, goal, visited=None, path=None):
    if visited is None:
        visited = set()
    if path    is None:
        path    = [start]
    visited.add(start)

    if start == goal:
        cost = sum(graph[path[i]][path[i+1]].get('travel_time',0) for i in range(len(path)-1))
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

    for nbr in graph.successors(start):
        if nbr not in visited:
            result = dfs(graph, nbr, goal, visited, path + [nbr])
            if result and result['route'] is not None:
                return result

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
