"""Directed dfs cycle.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_graphs_directed_cycledetect_DFS
"""

def directed_cycle(graph):
    colors = dict.fromkeys(graph, 0)

    def walk(node):
        colors[node] = 1                    # In the active DFS path.
        for neighbor in graph[node]:
            if colors[neighbor] == 1 or (colors[neighbor] == 0 and walk(neighbor)):
                return True
        colors[node] = 2                    # Finished.
        return False

    return any(walk(node) for node in graph if colors[node] == 0)


if __name__ == "__main__":
    result = directed_cycle({'A': 'B', 'B': 'C', 'C': 'A'})
    assert result == True
    print(result)
