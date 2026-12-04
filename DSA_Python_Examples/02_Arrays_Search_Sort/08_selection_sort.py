"""Selection sort.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_selectionsort
"""

def selection_sort(values):
    out = list(values)
    for left in range(len(out) - 1):
        best = left
        for i in range(left + 1, len(out)):
            if out[i] < out[best]:
                best = i
        out[left], out[best] = out[best], out[left]
    return out


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = selection_sort(data)
    assert result == sorted(data)
    print(result)
