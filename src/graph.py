class Graph:
    def __init__(self):
        self.adj = {}

    # ---------------------------
    # ADD EDGE (directed, weighted)
    # ---------------------------
    def add_edge(self, u, v, w):
        self.adj.setdefault(u, []).append((v, w))
        self.adj.setdefault(v, [])  # ensure node exists

    # ---------------------------
    # GRAPH SUMMARY
    # ---------------------------
    def summary(self):
        print("Vertices:", len(self.adj))
        print("Edges:", sum(len(v) for v in self.adj.values()))
        print("Connected Components:", self.connected_components())

    def connected_components(self):
        visited = set()
        count = 0

        for node in self.adj:
            if node not in visited:
                self._dfs(node, visited)
                count += 1

        return count

    def _dfs(self, node, visited):
        visited.add(node)
        for neighbor, _ in self.adj[node]:
            if neighbor not in visited:
                self._dfs(neighbor, visited)

    # ---------------------------
    # DIJKSTRA (USES external MinHeap)
    # ---------------------------
    def dijkstra(self, start, heap):
        dist = {node: float('inf') for node in self.adj}
        prev = {node: None for node in self.adj}

        if start not in self.adj:
            return dist, prev

        dist[start] = 0
        heap.push((0, start))

        while not heap.is_empty():
            current = heap.pop()
            if current is None:
                break

            d, u = current

            # Skip outdated entries
            if d > dist[u]:
                continue

            for v, w in self.adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    prev[v] = u
                    heap.push((dist[v], v))

        return dist, prev

    # ---------------------------
    # PATH RECONSTRUCTION
    # ---------------------------
    def get_path(self, prev, target):
        path = []
        while target is not None:
            path.append(target)
            target = prev[target]
        return list(reversed(path))

    # ---------------------------
    # CYCLE DETECTION (DFS COLORS)
    # ---------------------------
    def detect_cycle(self):
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {node: WHITE for node in self.adj}
        cycle_nodes = []

        def dfs(node):
            color[node] = GRAY
            for neighbor, _ in self.adj[node]:
                if color[neighbor] == GRAY:
                    cycle_nodes.append(neighbor)
                    return True
                if color[neighbor] == WHITE:
                    if dfs(neighbor):
                        cycle_nodes.append(node)
                        return True
            color[node] = BLACK
            return False

        for node in self.adj:
            if color[node] == WHITE:
                if dfs(node):
                    return True, list(set(cycle_nodes))

        return False, []