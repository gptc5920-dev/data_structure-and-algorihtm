"""Bubble sort early exit.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_bubblesort2
"""

def bubble_sort(values, early_stop=False):
    out = list(values)
    for right in range(len(out) - 1, 0, -1):
        changed = False
        for i in range(right):
            if out[i] > out[i + 1]:
                out[i], out[i + 1] = out[i + 1], out[i]
                changed = True
        if early_stop and not changed:
            break
    return out


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = bubble_sort(data, True)
    assert result == sorted(data)
    print(result)
