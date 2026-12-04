"""Insertion sort swaps.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_insertionsort
"""

def insertion_sort(values, shifts=True):
    out = list(values)
    for i in range(1, len(out)):
        j = i
        if shifts:
            item = out[i]
            while j > 0 and out[j - 1] > item:
                out[j] = out[j - 1]
                j -= 1
            out[j] = item
        else:
            while j > 0 and out[j - 1] > out[j]:
                out[j - 1], out[j] = out[j], out[j - 1]
                j -= 1
    return out


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = insertion_sort(data, False)
    assert result == sorted(data)
    print(result)
