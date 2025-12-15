from graf import Graf

graph = Graf()

for i in range(1, 6):
    graph.add_node(i)

graph.add_edge(1, 2, weight=4.5)
graph.add_edge(1, 3, weight=3.2)
graph.add_edge(2, 4, weight=2.7)
graph.add_edge(3, 4, weight=1.8)
graph.add_edge(1, 4, weight=6.7)
graph.add_edge(3, 5, weight=2.7)

graph.visualize_graph()

print("Jalur terpendek 1 ke 5:", graph.shortest_path(1, 5))

graph.visual_shortest_path(1, 5)
