"""Merge sort recursive.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_mergesort
"""

def merge(left, right):
    i = j = 0
    out = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]


def merge_sort(values):
    if len(values) < 2:
        return list(values)
    mid = len(values) // 2
    return merge(merge_sort(values[:mid]), merge_sort(values[mid:]))


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = merge_sort(data)
    assert result == sorted(data)
    print(result)
