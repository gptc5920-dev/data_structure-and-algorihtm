"""Dijkstra all paths.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_dijkstra_path
"""

from heapq import heappop, heappush
from itertools import count
from math import inf


def path_to(previous, start, target):
    path = [target]
    while path[-1] != start:
        if path[-1] not in previous:
            return []
        path.append(previous[path[-1]])
    return path[::-1]


def dijkstra(graph, start, target=None):
    """With a target, only that target's settled result is guaranteed."""
    if any(weight < 0 for edges in graph.values() for weight in edges.values()):
        raise ValueError("Dijkstra requires nonnegative edge weights")
    distance, previous = dict.fromkeys(graph, inf), {}
    distance[start] = 0
    order = count()
    queue = [(0, next(order), start)]
    while queue:
        cost, _, node = heappop(queue)
        if cost != distance[node]:
            continue
        if node == target:
            break
        for neighbor, weight in graph[node].items():
            proposed = cost + weight
            if proposed < distance[neighbor]:
                distance[neighbor] = proposed
                previous[neighbor] = node
                heappush(queue, (proposed, next(order), neighbor))
    return distance, previous


if __name__ == "__main__":
    graph = {'A': {'B': 5, 'C': 1}, 'B': {'D': 2}, 'C': {'B': 2}, 'D': {}}
    dist, previous = dijkstra(graph, 'A')
    result = {v: path_to(previous, 'A', v) for v in graph}
    assert result == {'A': ['A'], 'B': ['A', 'C', 'B'], 'C': ['A', 'C'], 'D': ['A', 'C', 'B', 'D']}
    print(result)
