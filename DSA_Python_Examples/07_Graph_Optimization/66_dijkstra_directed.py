"""Dijkstra directed.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_dijkstra_directed
"""

from heapq import heappop, heappush
from itertools import count
from math import inf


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
    result = dijkstra(graph, 'A')[0]
    assert result == {'A': 0, 'B': 3, 'C': 1, 'D': 5}
    print(result)
