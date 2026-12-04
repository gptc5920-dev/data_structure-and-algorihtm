"""Linear search.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_linearsearch
"""

def linear_search(values, key):
    for index, value in enumerate(values):
        if value == key:
            return index
    return -1


if __name__ == "__main__":
    values = [41, 6, 12, 6]
    result = (linear_search(values, 6), linear_search(values, 99))
    assert result == (1, -1)
    print(result)
