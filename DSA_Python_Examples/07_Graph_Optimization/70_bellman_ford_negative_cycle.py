"""Bellman ford negative cycle.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_bellmanford_cycledetection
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
    edges = [('A', 'B', 3), ('B', 'C', -4), ('C', 'B', 1)]
    try:
        bellman_ford('ABC', edges, 'A')
    except ValueError as error:
        assert 'negative-weight cycle' in str(error)
        print(error)
    else:
        raise AssertionError("reachable cycle was missed")
