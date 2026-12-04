"""Undirected dfs cycle.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_undirected_cycledetect_dfs
"""

def undirected_cycle(graph):
    seen, no_parent = set(), object()

    def walk(node, parent):
        seen.add(node)
        for neighbor in graph[node]:
            if neighbor in seen:
                if neighbor != parent:
                    return True
            elif walk(neighbor, node):
                return True
        return False

    return any(walk(node, no_parent) for node in graph if node not in seen)


if __name__ == "__main__":
    result = undirected_cycle({'A': 'BC', 'B': 'AC', 'C': 'AB'})
    assert result == True
    print(result)
