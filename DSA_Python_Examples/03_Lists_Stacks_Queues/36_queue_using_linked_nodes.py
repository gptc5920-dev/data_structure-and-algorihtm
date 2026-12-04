"""Queue using linked nodes.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_queues_linkedlist
"""

from dataclasses import dataclass


@dataclass
class Link:
    value: object
    next: "Link | None" = None


class Chain:
    def __init__(self):
        self.front = self.back = None
        self.count = 0

    def __len__(self):
        return self.count

    def peek(self):
        if self.front is None:
            raise IndexError("empty")
        return self.front.value

    def take_front(self):
        value = self.peek()
        self.front = self.front.next
        if self.front is None:
            self.back = None
        self.count -= 1
        return value


class LinkedQueue(Chain):
    def enqueue(self, value):
        link = Link(value)
        if self.back is None:
            self.front = link
        else:
            self.back.next = link
        self.back = link
        self.count += 1

    dequeue = Chain.take_front


if __name__ == "__main__":
    queue = LinkedQueue()
    queue.enqueue('first')
    queue.enqueue('last')
    result = (queue.peek(), queue.dequeue(), len(queue))
    assert result == ('first', 'first', 1)
    print(result)
