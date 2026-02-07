from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def has_cycle_util(self, node, visited, stack):
        visited.add(node)
        stack.add(node)

        for neighbor in self.graph[node]:
            if neighbor not in visited:
                if self.has_cycle_util(neighbor, visited, stack):
                    return True
            elif neighbor in stack:
                return True

        stack.remove(node)
        return False

    def has_cycle(self):
        visited = set()
        stack = set()

        for node in self.graph:
            if node not in visited:
                if self.has_cycle_util(node, visited, stack):
                    return True
        return False


# Demo
g = Graph()
g.add_edge("A", "B")
g.add_edge("B", "C")
g.add_edge("C", "A")

print("Cycle Detected:", g.has_cycle())
