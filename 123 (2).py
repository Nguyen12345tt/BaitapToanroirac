import networkx as nx
import matplotlib.pyplot as plt

# Tạo một đồ thị vô hướng
G = nx.Graph()

# Thêm các đỉnh từ 0 đến 13
G.add_nodes_from(range(14))

# Thêm các cạnh dựa trên hình ảnh
edges = [
    (0, 1), (0, 12),
    (1, 2), (1, 3), (1, 11),
    (2, 1), (2, 4), (2, 0),
    (3, 4), (3, 1),
    (4, 2), (4, 6),
    (5, 6), (5, 9), (5, 10), (5, 13),
    (6, 2), (6, 4), (6, 5), (6, 7), (6, 8),
    (7, 6), (7, 8), (7, 10),
    (8, 6), (8, 7), (8, 10),
    (9, 5), (9, 10), (9, 13),
    (10, 5), (10, 8),
    (11, 1), (11, 13),
    (12, 0), (12, 13),
    (13, 9), (13, 11), (13, 12)
]

G.add_edges_from(edges)

# Tự động tạo layout
pos = nx.spring_layout(G, seed=42)  # Sử dụng seed để có layout cố định

# Vẽ đồ thị
nx.draw(G, pos, with_labels=True, node_color='lightgreen', node_size=700, font_size=10)
plt.title("Biểu đồ DFS")
plt.show()

# Tìm DFS bắt đầu từ đỉnh 0
dfs_edges = list(nx.dfs_edges(G, source=0))
print("DFS Edges:", dfs_edges)

# Tìm BFS bắt đầu từ đỉnh 0
bfs_edges = list(nx.bfs_edges(G, source=0))
print("BFS Edges:", bfs_edges)