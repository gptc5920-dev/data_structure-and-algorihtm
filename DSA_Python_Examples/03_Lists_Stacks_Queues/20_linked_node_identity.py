"""Linked node identity.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_linkedLists_memoryInfo
"""

from dataclasses import dataclass


@dataclass(eq=False)
class Node:
    value: int
    next: "Node | None" = None
    previous: "Node | None" = None


if __name__ == "__main__":
    tail = Node(72)
    head = Node(14, next=tail)
    assert head.next is tail
    # id() reports object identity, not a portable memory address.
    print("Head identity:", id(head), "Next node identity:", id(head.next))
