"""Bst minimum.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_bst_findlowest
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


def bst_minimum(root):
    if root is None:
        raise ValueError("empty tree")
    while root.left:
        root = root.left
    return root.key


if __name__ == "__main__":
    root = None
    for key in (8, 4, 11, 2, 6):
        root = bst_insert(root, key)
    result = bst_minimum(root)
    assert result == 2
    print(result)
