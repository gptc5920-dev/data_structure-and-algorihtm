"""Tsp nearest neighbor.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_tsp_nearest_neighbor
"""

def tour_cost(matrix, tour):
    return sum(matrix[a][b] for a, b in zip(tour, tour[1:]))


def nearest_neighbor(matrix, start=0):
    unused = set(range(len(matrix))) - {start}
    tour = [start]
    while unused:
        choice = min(unused, key=lambda city: (matrix[tour[-1]][city], city))
        tour.append(choice)
        unused.remove(choice)
    return tour + [start]


if __name__ == "__main__":
    matrix = [[0, 1, 2, 4], [1, 0, 1, 2], [2, 1, 0, 3], [4, 2, 3, 0]]
    route = nearest_neighbor(matrix)
    print(route)
    result = tour_cost(matrix, route)
    assert result == 9
    print(result)
