"""Knapsack recursion.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_knapsack_bruteforce
"""

from functools import lru_cache


def top_down(items, capacity, memo=True):
    def choose(i, space):
        if i == len(items):
            return 0
        weight, value = items[i]
        skip = visit(i + 1, space)
        return max(skip, value + visit(i + 1, space - weight)) if weight <= space else skip

    visit = lru_cache(maxsize=None)(choose) if memo else choose
    return visit(0, capacity)


if __name__ == "__main__":
    items = [(1, 2), (3, 8), (4, 9), (5, 10)]
    result = top_down(items, 7, memo=False)
    assert result == 17
    print(result)
