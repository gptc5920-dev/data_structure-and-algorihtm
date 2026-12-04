"""Quick sort.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_quicksort
"""

def quick_sort(values):
    if len(values) < 2:
        return list(values)
    pivot = values[len(values) // 2]
    buckets = ([], [], [])
    for value in values:
        buckets[0 if value < pivot else 2 if value > pivot else 1].append(value)
    return quick_sort(buckets[0]) + buckets[1] + quick_sort(buckets[2])


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = quick_sort(data)
    assert result == sorted(data)
    print(result)
