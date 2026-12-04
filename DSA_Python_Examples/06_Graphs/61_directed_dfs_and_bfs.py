"""Directed dfs and bfs.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_directed_traversal
"""

from collections import deque


class Graph:
    def __init__(self, vertices, directed=False):
        self.adjacency = {vertex: {} for vertex in vertices}
        self.directed = directed

    def add_edge(self, u, v, weight=1):
        if u not in self.adjacency or v not in self.adjacency:
            raise KeyError("both endpoints must be declared")
        self.adjacency[u][v] = weight
        if not self.directed:
            self.adjacency[v][u] = weight

    def matrix(self):
        return [[self.adjacency[u].get(v) for v in self.adjacency] for u in self.adjacency]

    def edges(self):
        emitted = set()
        for u, neighbors in self.adjacency.items():
            for v, weight in neighbors.items():
                if self.directed or (v, u) not in emitted:
                    yield u, v, weight
                    emitted.add((u, v))


def dfs(graph, start):
    seen, stack = set(), [start]
    while stack:
        node = stack.pop()
        if node not in seen:
            seen.add(node)
            yield node
            stack.extend(reversed(graph[node]))


def bfs(graph, start):
    seen, queue = {start}, deque([start])
    while queue:
        node = queue.popleft()
        yield node
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)


if __name__ == "__main__":
    graph = Graph('ABCD', directed=True)
    for a, b, weight in [('A', 'B', 7), ('A', 'C', 3), ('B', 'D', 2)]:
        graph.add_edge(a, b, weight)
    result = (list(dfs(graph.adjacency, 'A')), list(bfs(graph.adjacency, 'A')))
    assert result == (list('ABDC'), list('ABCD'))
    print(result)
