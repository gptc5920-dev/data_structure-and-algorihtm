"""Bellman ford shortest path.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_bellmanford_paths
"""

from math import inf


def path_to(previous, start, target):
    path = [target]
    while path[-1] != start:
        if path[-1] not in previous:
            return []
        path.append(previous[path[-1]])
    return path[::-1]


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
    edges = [('A', 'B', 8), ('A', 'C', 6), ('B', 'C', -4)]
    dist, prev = bellman_ford('ABC', edges, 'A')
    result = (dist['C'], path_to(prev, 'A', 'C'))
    assert result == (4, list('ABC'))
    print(result)
