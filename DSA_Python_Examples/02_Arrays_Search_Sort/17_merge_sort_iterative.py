"""Merge sort iterative.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_mergesort2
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


def merge_sort_iterative(values):
    out = list(values)
    width = 1
    while width < len(out):
        for start in range(0, len(out), width * 2):
            mid, end = start + width, start + width * 2
            out[start:end] = merge(out[start:mid], out[mid:end])
        width *= 2
    return out


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = merge_sort_iterative(data)
    assert result == sorted(data)
    print(result)
