"""Ford fulkerson max flow.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_fordfulkerson
"""

from collections import deque


def max_flow(edges, source, sink, use_bfs=True):
    if source == sink:
        raise ValueError("source and sink must differ")
    residual = {source: {}, sink: {}}
    for u, v, capacity in edges:
        if not isinstance(capacity, int) or capacity < 0 or u == v:
            raise ValueError("use nonnegative integer capacity and no self-loops")
        forward = residual.setdefault(u, {})
        backward = residual.setdefault(v, {})
        forward[v] = forward.get(v, 0) + capacity
        backward.setdefault(u, 0)

    total = 0
    while True:
        predecessors, pending = {source: source}, deque([source])
        while pending and sink not in predecessors:
            node = pending.popleft() if use_bfs else pending.pop()
            for neighbor, available in residual[node].items():
                if available > 0 and neighbor not in predecessors:
                    predecessors[neighbor] = node
                    pending.append(neighbor)
        if sink not in predecessors:
            return total, set(predecessors)  # Source side of the minimum cut.

        path, node = [], sink
        while node != source:
            previous = predecessors[node]
            path.append((previous, node))
            node = previous
        capacity = min(residual[u][v] for u, v in path)
        for u, v in path:
            residual[u][v] -= capacity
            residual[v][u] += capacity
        total += capacity


if __name__ == "__main__":
    edges = [('S', 'A', 7), ('S', 'B', 4), ('A', 'B', 3), ('A', 'T', 4), ('B', 'T', 7)]
    result = max_flow(edges, 'S', 'T', use_bfs=False)[0]
    assert result == 11
    print(result)
