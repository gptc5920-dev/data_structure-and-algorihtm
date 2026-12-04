"""Avl delete.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_avl_delete
"""

from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: "Node | None" = None
    right: "Node | None" = None
    height: int = 1


def height(root):
    return root.height if root else 0


def update(root):
    root.height = 1 + max(height(root.left), height(root.right))
    return root


def rotate_left(root):
    upper = root.right
    root.right = upper.left
    upper.left = update(root)
    return update(upper)


def rotate_right(root):
    upper = root.left
    root.left = upper.right
    upper.right = update(root)
    return update(upper)


def balance(root):
    update(root)
    delta = height(root.left) - height(root.right)
    if delta > 1:
        if height(root.left.left) < height(root.left.right):
            root.left = rotate_left(root.left)
        return rotate_right(root)
    if delta < -1:
        if height(root.right.right) < height(root.right.left):
            root.right = rotate_right(root.right)
        return rotate_left(root)
    return root


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return balance(root)


def delete(root, key):
    if root is None:
        return None
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        if not root.left or not root.right:
            return root.left or root.right
        successor = root.right
        while successor.left:
            successor = successor.left
        root.key = successor.key
        root.right = delete(root.right, successor.key)
    return balance(root)


def check(root, lower=float("-inf"), upper=float("inf")):
    if root is None:
        return 0
    assert lower < root.key < upper
    left = check(root.left, lower, root.key)
    right = check(root.right, root.key, upper)
    assert abs(left - right) <= 1 and root.height == max(left, right) + 1
    return root.height


if __name__ == "__main__":
    root = None
    for key in range(15):
        root = insert(root, key)
    for key in range(7):
        root = delete(root, key)
    result = check(root)
    assert result == 4
    print(result)
