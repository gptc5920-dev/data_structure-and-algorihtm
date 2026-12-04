"""Binary search.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_binarysearch
"""

def binary_search(values, key):
    """Find the first match in a sorted list, or return -1."""
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] < key:
            low = mid + 1
        else:
            high = mid
    return low if low < len(values) and values[low] == key else -1


if __name__ == "__main__":
    values = [6, 6, 12, 41]
    result = (binary_search(values, 6), binary_search(values, 99))
    assert result == (0, -1)
    print(result)
