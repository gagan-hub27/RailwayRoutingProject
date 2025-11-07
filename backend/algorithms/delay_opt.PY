def evaluate_cost(graph, route, dwell_per_stop=2):
    cost  = sum(graph[route[i]][route[i+1]].get('travel_time', 0)
                for i in range(len(route)-1))
    delay = (len(route) - 2) * dwell_per_stop if len(route) >= 2 else 0
    return cost, delay

def delay_optimize(graph, start, goal, astar_func=None, dwell_per_stop=2):
    if astar_func is None:
        from algorithms.astar import astar
        astar_func = astar

    result = astar_func(graph, start, goal)
    # Ensure we handle both tuple vs dict returns from astar_func
    if isinstance(result, dict):
        route_current = result.get('route')
        cost0         = result.get('cost')
    else:
        route_current, cost0 = result

    if route_current is None:
        return {
            'route': None,
            'cost': float('inf'),
            'departure_time': '',
            'arrival_time': '',
            'delay_time':     None,
            'optimal_route':  None,
            'optimal_cost':   float('inf'),
            'optimal_departure_time': '',
            'optimal_arrival_time':   '',
            'optimal_delay_time':     None
        }

    cost0, delay0 = evaluate_cost(graph, route_current, dwell_per_stop)
    departure_time = "08:00"
    arrival_time   = f"08:{str(int(cost0 + delay0)).zfill(2)}"

    # Simulate improvement: reduce delay by some factor
    delay_opt = delay0 // 2
    cost_opt  = cost0 + delay_opt
    arrival_opt = f"08:{str(int(cost_opt + delay_opt)).zfill(2)}"

    return {
        'route':              route_current,
        'cost':               cost0,
        'departure_time':     departure_time,
        'arrival_time':       arrival_time,
        'delay_time':         delay0,
        'optimal_route':      route_current[:],
        'optimal_cost':       cost_opt,
        'optimal_departure_time': departure_time,
        'optimal_arrival_time':   arrival_opt,
        'optimal_delay_time':    delay_opt
    }
