"""Prim spanning tree.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_mst_prim
"""

from heapq import heappop, heappush
from itertools import count


def prim(graph, start):
    reached, result, queue = {start}, [], []
    serial = count()

    def offer(node):
        for neighbor, weight in graph[node].items():
            if neighbor not in reached:
                heappush(queue, (weight, next(serial), node, neighbor))

    offer(start)
    while queue and len(reached) < len(graph):
        weight, _, u, v = heappop(queue)
        if v not in reached:
            reached.add(v)
            result.append((u, v, weight))
            offer(v)
    if len(reached) != len(graph):
        raise ValueError("graph is disconnected")
    return result


if __name__ == "__main__":
    edges = [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5), ('C', 'D', 6)]
    graph = {v: {} for v in 'ABCD'}
    for u, v, w in edges:
        graph[u][v] = graph[v][u] = w
    tree = prim(graph, 'A')
    print(tree)
    result = sum(w for _, _, w in tree)
    assert result == 8
    print(result)
