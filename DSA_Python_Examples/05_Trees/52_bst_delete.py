"""Bst delete.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_bst_delete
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


def bst_minimum(root):
    if root is None:
        raise ValueError("empty tree")
    while root.left:
        root = root.left
    return root.key


def bst_delete(root, key):
    if root is None:
        return None
    if key < root.key:
        root.left = bst_delete(root.left, key)
    elif key > root.key:
        root.right = bst_delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        root.key = bst_minimum(root.right)
        root.right = bst_delete(root.right, root.key)
    return root


if __name__ == "__main__":
    root = None
    for key in (8, 4, 11, 2, 6):
        root = bst_insert(root, key)
    root = bst_delete(root, 8)
    result = list(traverse(root))
    assert result == [2, 4, 6, 11]
    print(result)
