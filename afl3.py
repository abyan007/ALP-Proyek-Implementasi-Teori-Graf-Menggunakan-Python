from graf import Graf

# ================= SOAL 1 =================
print("\n=== SOAL 1 ===")
g1 = Graf()

edges1 = [('A','B'),('A','C'),('B','D'),
          ('C','E'),('D','E'),('E','F'),('C','F')]

for u, v in edges1:
    g1.add_edge(u, v)

g1.visualize_graph()

print("Derajat simpul:", g1.degree())
print("Connected:", g1.is_connected())
print("Cycle:", g1.has_cycle())

# ================= SOAL 2 =================
print("\n=== SOAL 2 ===")
g2 = Graf(directed=True)

edges2 = [
    (1,3,4),(3,2,6),(2,4,3),
    (4,5,2),(5,3,5)
]

for u, v, w in edges2:
    g2.add_edge(u, v, w)

g2.visualize_graph()

print("Path 1 ke 5:", g2.shortest_path(1,5))
print("Semua cycle:", g2.all_cycles())
print("Strongly Connected:", g2.is_connected())

# ================= SOAL 3 =================
print("\n=== SOAL 3 ===")
g3 = Graf()

edges3 = [
    ('A','B',2),('A','C',5),('B','D',4),
    ('B','E',6),('C','F',3),('D','G',2),
    ('E','F',4),('F','G',1)
]

for u, v, w in edges3:
    g3.add_edge(u, v, w)

g3.visualize_graph()

print("BFS dari A:", g3.bfs('A'))
print("DFS dari A:", g3.dfs('A'))

dist, path = g3.dijkstra('A')
print("Jarak minimum:", dist)
print("Jalur terpendek A ke G:", path['G'])
