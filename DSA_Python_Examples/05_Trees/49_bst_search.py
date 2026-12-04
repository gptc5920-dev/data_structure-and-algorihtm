"""Bst search.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_bst_search
"""

from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: "Node | None" = None
    right: "Node | None" = None


def bst_insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = bst_insert(root.left, key)
    elif key > root.key:
        root.right = bst_insert(root.right, key)
    return root


def bst_search(root, key):
    while root and root.key != key:
        root = root.left if key < root.key else root.right
    return root


if __name__ == "__main__":
    root = None
    for key in (8, 4, 11, 2, 6):
        root = bst_insert(root, key)
    result = (bst_search(root, 6).key, bst_search(root, 7))
    assert result == (6, None)
    print(result)
