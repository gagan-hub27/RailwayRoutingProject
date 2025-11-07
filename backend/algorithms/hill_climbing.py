import random

def evaluate_route(graph, route, dwell_per_stop=2):
    """
    Evaluate a route by cost (travel_time) and delay (dwell time at intermediate stops).
    Returns: (total_cost, cost, delay_time)
    """
    cost  = sum(graph[route[i]][route[i+1]].get('travel_time', 0)
                for i in range(len(route)-1))
    delay = (len(route) - 2) * dwell_per_stop if len(route) >= 2 else 0
    total = cost + delay
    return total, cost, delay

def tweak_route(graph, route):
    if len(route) <= 3:
        return route[:]
    new_route = route[:]
    i, j = sorted(random.sample(range(1, len(route)-1), 2))
    new_route[i], new_route[j] = new_route[j], new_route[i]
    return new_route

def hill_climb(graph, initial_route, iterations=1000, dwell_per_stop=2):
    if initial_route is None:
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

    best_route  = initial_route[:]
    best_total, best_cost, best_delay = evaluate_route(graph, best_route, dwell_per_stop)

    for _ in range(iterations):
        candidate  = tweak_route(graph, best_route)
        cand_total, cand_cost, cand_delay = evaluate_route(graph, candidate, dwell_per_stop)
        # Prefer lower delay; if tie, lower cost
        if (cand_delay < best_delay) or (cand_delay == best_delay and cand_cost < best_cost):
            best_route  = candidate
            best_cost   = cand_cost
            best_delay  = cand_delay
            best_total  = cand_total

    departure_time = "08:00"
    arrival_time   = f"08:{str(int(best_total)).zfill(2)}"

    return {
        'route':              best_route,
        'cost':               best_cost,
        'departure_time':     departure_time,
        'arrival_time':       arrival_time,
        'delay_time':         best_delay,
        'optimal_route':      best_route,
        'optimal_cost':       best_cost,
        'optimal_departure_time': departure_time,
        'optimal_arrival_time':   arrival_time,
        'optimal_delay_time':    best_delay
    }
