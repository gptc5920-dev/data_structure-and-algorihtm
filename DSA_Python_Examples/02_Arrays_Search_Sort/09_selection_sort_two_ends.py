"""Selection sort two ends.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_selectionsort2
"""

def selection_sort_two_ends(values):
    out = list(values)
    for lo in range(len(out) // 2):
        hi = len(out) - lo - 1
        smallest = largest = lo
        for i in range(lo + 1, hi + 1):
            if out[i] < out[smallest]:
                smallest = i
            if out[i] > out[largest]:
                largest = i
        out[lo], out[smallest] = out[smallest], out[lo]
        if largest == lo:
            largest = smallest
        out[hi], out[largest] = out[largest], out[hi]
    return out


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = selection_sort_two_ends(data)
    assert result == sorted(data)
    print(result)
