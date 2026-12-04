"""Binary tree nodes.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_binarytree
"""

from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: "Node | None" = None
    right: "Node | None" = None


if __name__ == "__main__":
    root = Node(8, Node(4, Node(2), Node(6)), Node(11))
    result = (root.left.key, root.right.key)
    assert result == (4, 11)
    print(result)
