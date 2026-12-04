"""Counting sort.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_countingsort
"""

from collections import Counter


def counting_sort(values):
    """For integers in a reasonably narrow range; supports negative values."""
    if not values:
        return []
    counts = Counter(values)
    return [value for value in range(min(counts), max(counts) + 1) for _ in range(counts[value])]


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = counting_sort(data)
    assert result == sorted(data)
    print(result)
