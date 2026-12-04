"""Bellman ford undirected.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_bellmanford
"""

from math import inf


def bellman_ford(vertices, edges, start):
    vertices, edges = tuple(vertices), tuple(edges)
    distance, previous = dict.fromkeys(vertices, inf), {}
    distance[start] = 0
    for _ in range(len(vertices) - 1):
        changed = False
        for u, v, weight in edges:
            if distance[u] + weight < distance[v]:
                distance[v] = distance[u] + weight
                previous[v] = u
                changed = True
        if not changed:
            break
    if any(distance[u] + weight < distance[v] for u, v, weight in edges):
        raise ValueError("reachable negative-weight cycle")
    return distance, previous


if __name__ == "__main__":
    edges = [('A', 'B', 5), ('A', 'C', 1), ('B', 'C', 2)]
    pairs = edges + [(b, a, w) for a, b, w in edges]
    result = bellman_ford('ABC', pairs, 'A')[0]
    assert result == {'A': 0, 'B': 3, 'C': 1}
    print(result)
