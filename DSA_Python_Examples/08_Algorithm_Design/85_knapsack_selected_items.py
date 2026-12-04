"""Knapsack selected items.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_knapsack_tabulation_items
"""

def bottom_up(items, capacity):
    """Items are (nonnegative integer weight, value); result includes indices."""
    table = [[0] * (capacity + 1) for _ in range(len(items) + 1)]
    for row, (weight, value) in enumerate(items, start=1):
        for space in range(capacity + 1):
            skip = table[row - 1][space]
            take = value + table[row - 1][space - weight] if space >= weight else skip
            table[row][space] = max(skip, take)

    selected, space = [], capacity
    for row in range(len(items), 0, -1):
        if table[row][space] != table[row - 1][space]:
            selected.append(row - 1)
            space -= items[row - 1][0]
    return table[-1][capacity], selected[::-1]


if __name__ == "__main__":
    items = [(1, 2), (3, 8), (4, 9), (5, 10)]
    result = bottom_up(items, 7)
    assert result == (17, [1, 2])
    print(result)
