from collections import deque

class Graph:
    def __init__(self):
        # ใช้ dictionary เพื่อเก็บ node และเพื่อนบ้าน
        self.graph = {}

    def add_edge(self, u, v):
        # เพิ่ม edge แบบไม่กำหนดทิศทาง (Undirected Graph)
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append(v)
        self.graph[v].append(u)

    def add_directed_edge(self, u, v):
        # เพิ่ม edge แบบมีทิศทาง (Directed Graph)
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)

    def display(self):
        print("Graph Structure:")
        for node in self.graph:
            print(f"{node} --> {self.graph[node]}")

    def bfs(self, start):
        visited = set()
        queue = deque([start])
        bfs_order = []

        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                bfs_order.append(node)
                # เพิ่มเพื่อนบ้านของ node ลงใน queue
                for neighbor in self.graph.get(node, []):
                    if neighbor not in visited:
                        queue.append(neighbor)

        print("BFS Traversal:", " -> ".join(map(str, bfs_order)))
        return bfs_order

    def dfs(self, start):
        visited = set()
        dfs_order = []

        def dfs_recursive(node):
            visited.add(node)
            dfs_order.append(node)
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    dfs_recursive(neighbor)

        dfs_recursive(start)
        print("DFS Traversal:", " -> ".join(map(str, dfs_order)))
        return dfs_order


if __name__ == "__main__":
    g = Graph()
    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('C', 'E')
    g.add_edge('D', 'F')
    g.add_edge('E', 'F')

    print("Graph Structure:")
    g.display()

    g.bfs('A')
    g.dfs('A')
