"""Array backed tree.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_binarytree_arrayimpl
"""


if __name__ == "__main__":
    values = [8, 4, 11, 2, 6]
    result = (values[2 * 1 + 1], values[2 * 1 + 2])
    assert result == (2, 6)
    print(result)
