"""Explicit pointer style.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_linkedlists_singlyc
"""

from dataclasses import dataclass


@dataclass(eq=False)
class Node:
    value: int
    next: "Node | None" = None
    previous: "Node | None" = None


if __name__ == "__main__":
    third = Node(79)
    second = Node(42, next=third)
    first = Node(16, next=second)
    result = first.next.next.value
    assert result == 79
    print(result)
