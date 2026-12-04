"""Circular singly linked list.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_linkedlists_circsingly
"""

from dataclasses import dataclass


@dataclass(eq=False)
class Node:
    value: int
    next: "Node | None" = None
    previous: "Node | None" = None


class LinkedList:
    def __init__(self, doubly=False, circular=False):
        self.head = self.tail = None
        self.doubly, self.circular = doubly, circular

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next
            if node is self.head:
                break

    def append(self, value):
        node = Node(value, previous=self.tail if self.doubly else None)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._close_ring()

    def _close_ring(self):
        if self.tail is not None:
            self.tail.next = self.head if self.circular else None
            if self.doubly:
                self.head.previous = self.tail if self.circular else None

    def insert_after(self, existing, value):
        node = self._find(existing)[0]
        if node is None:
            return False
        if node is self.tail:
            self.append(value)
        else:
            successor = node.next
            node.next = Node(value, successor, node if self.doubly else None)
            if self.doubly:
                successor.previous = node.next
        return True

    def _find(self, value):
        previous, node = None, self.head
        while node is not None:
            if node.value == value:
                return node, previous
            previous, node = node, node.next
            if node is self.head:
                break
        return None, None

    def delete(self, value):
        node, previous = self._find(value)
        if node is None:
            return False
        if self.head is self.tail:
            self.head = self.tail = None
            return True
        if previous is None:
            self.head = node.next
        else:
            previous.next = node.next
        if node is self.tail:
            self.tail = previous
        elif self.doubly and node.next is not None:
            node.next.previous = previous
        self._close_ring()
        return True


if __name__ == "__main__":
    linked = LinkedList(doubly=False, circular=True)
    for value in (12, 4, 27):
        linked.append(value)
    assert list(linked) == [12, 4, 27]
    assert (linked.tail.next is linked.head) is True
    assert (linked.tail.previous is not None) is False
    print(list(linked))
