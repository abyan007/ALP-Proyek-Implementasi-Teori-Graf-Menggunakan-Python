import networkx as nx
import matplotlib.pyplot as plt

class Graf:
    def __init__(self, directed=False):
        self.directed = directed
        self.G = nx.DiGraph() if directed else nx.Graph()

    # ===== METODE DASAR =====
    def add_node(self, node):
        self.G.add_node(node)

    def add_edge(self, u, v, weight=1):
        self.G.add_edge(u, v, weight=weight)

    def visualize_graph(self):
        pos = nx.spring_layout(self.G)
        weights = nx.get_edge_attributes(self.G, 'weight')

        nx.draw(self.G, pos, with_labels=True, node_color='lightblue',
                node_size=1500, font_weight='bold')
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels=weights)
        plt.show()

    def shortest_path(self, source, target):
        return nx.shortest_path(self.G, source, target, weight='weight')

    def visual_shortest_path(self, source, target):
        path = self.shortest_path(source, target)
        pos = nx.spring_layout(self.G)

        nx.draw(self.G, pos, with_labels=True, node_color='lightgray',
                node_size=1500)

        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_nodes(self.G, pos, nodelist=path,
                               node_color='orange')
        nx.draw_networkx_edges(self.G, pos, edgelist=path_edges,
                               edge_color='red', width=3)

        plt.show()

    # ===== METODE TAMBAHAN (>=5) =====
    def degree(self):
        return dict(self.G.degree())

    def is_connected(self):
        if self.directed:
            return nx.is_strongly_connected(self.G)
        return nx.is_connected(self.G)

    def has_cycle(self):
        try:
            cycles = list(nx.find_cycle(self.G))
            return True, cycles
        except:
            return False, []

    def bfs(self, start):
        return list(nx.bfs_tree(self.G, start))

    def dfs(self, start):
        return list(nx.dfs_preorder_nodes(self.G, start))

    def dijkstra(self, start):
        return nx.single_source_dijkstra(self.G, start)

    def all_cycles(self):
        if self.directed:
            return list(nx.simple_cycles(self.G))
        return nx.cycle_basis(self.G)
