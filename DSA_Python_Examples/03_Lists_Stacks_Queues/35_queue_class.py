"""Queue class.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_queues_array2
"""

from collections import deque


class Queue:
    def __init__(self):
        self.values = deque()

    def enqueue(self, value):
        self.values.append(value)

    def dequeue(self):
        return self.values.popleft()

    def peek(self):
        return self.values[0]

    def __len__(self):
        return len(self.values)


if __name__ == "__main__":
    queue = Queue()
    queue.enqueue('first')
    queue.enqueue('last')
    result = (queue.peek(), queue.dequeue(), len(queue))
    assert result == ('first', 'first', 1)
    print(result)
