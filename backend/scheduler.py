# backend/scheduler.py

from algorithms.astar import astar
from algorithms.ao_star import ao_star
from algorithms.dfs import dfs
from algorithms.bfs import bfs
from algorithms.delay_opt import delay_optimize
from algorithms.hill_climbing import hill_climb

class Scheduler:
    def __init__(self, railway_graph):
        self.graph = railway_graph.get_graph()

    def compute_route(self, start, goal, algorithm='astar'):
        if start not in self.graph:
            raise ValueError(f"Start station {start} not found in network")
        if goal not in self.graph:
            raise ValueError(f"Goal station {goal} not found in network")

        alg = algorithm.lower()
        result = None

        if alg == 'astar':
            result = astar(self.graph, start, goal)
        elif alg == 'ao_star':
            result = ao_star(self.graph, start, goal)
        elif alg == 'dfs':
            result = dfs(self.graph, start, goal)
        elif alg == 'bfs':
            result = bfs(self.graph, start, goal)
        elif alg == 'hill_climb':
            # Handle astar return safely
            astar_result = astar(self.graph, start, goal)
            if isinstance(astar_result, dict):
                route_initial = astar_result.get('route')
            elif isinstance(astar_result, tuple) and len(astar_result) >= 1:
                route_initial = astar_result[0]
            else:
                route_initial = None

            if route_initial is None:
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

            result = hill_climb(self.graph, route_initial)
        elif alg == 'delay_opt':
            result = delay_optimize(self.graph, start, goal)
        else:
            raise ValueError(f"Unknown algorithm: {algorithm}")

        # Convert result to uniform dict if it's a tuple
        if isinstance(result, tuple):
            route, cost = result
            departure_time = "08:00"
            arrival_time   = f"08:{str(int(cost)).zfill(2)}"
            delay_time     = 0
            return {
                'route': route,
                'cost': cost,
                'departure_time': departure_time,
                'arrival_time':   arrival_time,
                'delay_time':     delay_time,
                'optimal_route':           route,
                'optimal_cost':            cost,
                'optimal_departure_time':  departure_time,
                'optimal_arrival_time':    arrival_time,
                'optimal_delay_time':        delay_time
            }
        elif isinstance(result, dict):
            return result
        else:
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
