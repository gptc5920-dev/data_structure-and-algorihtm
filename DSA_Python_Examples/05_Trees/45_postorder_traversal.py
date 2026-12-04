"""Postorder traversal.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_binarytree_postordertraversal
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


if __name__ == "__main__":
    root = Node(8, Node(4, Node(2), Node(6)), Node(11))
    result = list(traverse(root, 'post'))
    assert result == [2, 6, 4, 11, 8]
    print(result)
