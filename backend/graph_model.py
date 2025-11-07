import os
import json
import networkx as nx

class RailwayGraph:
    def __init__(self, network_file_rel):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.normpath(os.path.join(base_dir, network_file_rel))
        print("Loading network file from:", file_path)
        self.graph = self._load_network(file_path)

    def _load_network(self, path):
        with open(path, 'r') as f:
            data = json.load(f)
        G = nx.DiGraph()
        for station in data['stations']:
            G.add_node(station['id'], **station)
        for track in data['tracks']:
            G.add_edge(track['from'], track['to'],
                       travel_time=track['travel_time'],
                       capacity=track.get('capacity', 1))
        return G

    def get_graph(self):
        return self.graph
    def get_station_info(self, station_id):
        return self.graph.nodes[station_id] if station_id in self.graph.nodes else None