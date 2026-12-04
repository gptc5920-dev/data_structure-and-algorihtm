"""Array backed tree traversal.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_binarytree_arrayimpl_traversals
"""

def array_traversal(values, order="in", index=0):
    if index >= len(values) or values[index] is None:
        return
    if order == "pre":
        yield values[index]
    yield from array_traversal(values, order, 2 * index + 1)
    if order == "in":
        yield values[index]
    yield from array_traversal(values, order, 2 * index + 2)
    if order == "post":
        yield values[index]


if __name__ == "__main__":
    values = [8, 4, 11, 2, 6, None, 13]
    result = list(array_traversal(values, 'in'))
    assert result == [2, 4, 6, 8, 11, 13]
    print(result)
