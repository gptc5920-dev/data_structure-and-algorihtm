"""Tsp brute force.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_tsp_brute_force
"""

from itertools import permutations


def tour_cost(matrix, tour):
    return sum(matrix[a][b] for a, b in zip(tour, tour[1:]))


def all_routes(matrix, start=0):
    other = [i for i in range(len(matrix)) if i != start]
    return min(([start, *route, start] for route in permutations(other)),
               key=lambda tour: tour_cost(matrix, tour))


if __name__ == "__main__":
    matrix = [[0, 1, 2, 4], [1, 0, 1, 2], [2, 1, 0, 3], [4, 2, 3, 0]]
    route = all_routes(matrix)
    print(route)
    result = tour_cost(matrix, route)
    assert result == 8
    print(result)
