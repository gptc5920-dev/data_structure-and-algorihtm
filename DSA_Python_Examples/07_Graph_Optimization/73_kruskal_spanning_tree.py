"""Kruskal spanning tree.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_mst_kruskal
"""

def kruskal(vertices, edges):
    parent = {vertex: vertex for vertex in vertices}

    def root(vertex):
        while vertex != parent[vertex]:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    result = []
    for u, v, weight in sorted(edges, key=lambda edge: edge[2]):
        a, b = root(u), root(v)
        if a != b:
            parent[b] = a
            result.append((u, v, weight))
    if parent and len(result) != len(parent) - 1:
        raise ValueError("graph is disconnected")
    return result


if __name__ == "__main__":
    edges = [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5), ('C', 'D', 6)]
    tree = kruskal('ABCD', edges)
    print(tree)
    result = sum(w for _, _, w in tree)
    assert result == 8
    print(result)
