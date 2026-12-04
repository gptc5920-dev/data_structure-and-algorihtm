"""Stack using linked nodes.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_stacks_linkedlist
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


class LinkedStack(Chain):
    def push(self, value):
        self.front = Link(value, self.front)
        self.count += 1

    pop = Chain.take_front


if __name__ == "__main__":
    stack = LinkedStack()
    stack.push('first')
    stack.push('last')
    result = (stack.peek(), stack.pop(), len(stack))
    assert result == ('last', 'last', 1)
    print(result)
