"""Bst insert.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_bst_insert
"""

from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: "Node | None" = None
    right: "Node | None" = None


def traverse(node, order="in"):
    if node is None:
        return
    if order == "pre":
        yield node.key
    yield from traverse(node.left, order)
    if order == "in":
        yield node.key
    yield from traverse(node.right, order)
    if order == "post":
        yield node.key


def bst_insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = bst_insert(root.left, key)
    elif key > root.key:
        root.right = bst_insert(root.right, key)
    return root


if __name__ == "__main__":
    root = None
    for key in (8, 4, 11, 2, 6):
        root = bst_insert(root, key)
    root = bst_insert(root, 9)
    result = list(traverse(root))
    assert result == [2, 4, 6, 8, 9, 11]
    print(result)
