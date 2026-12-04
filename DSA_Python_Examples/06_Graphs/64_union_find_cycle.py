"""Union find cycle.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_undirected_cycledetect_unionfind
"""

class DisjointSet:
    def __init__(self, vertices):
        self.parent = {vertex: vertex for vertex in vertices}
        self.size = dict.fromkeys(self.parent, 1)

    def find(self, vertex):
        while vertex != self.parent[vertex]:
            self.parent[vertex] = self.parent[self.parent[vertex]]
            vertex = self.parent[vertex]
        return vertex

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


def union_find_cycle(vertices, edges):
    components = DisjointSet(vertices)
    return any(not components.union(u, v) for u, v in edges)


if __name__ == "__main__":
    result = union_find_cycle('ABC', ['AB', 'AC', 'BC'])
    assert result == True
    print(result)
