"""Stack class.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_stacks_array2
"""

class Stack:
    def __init__(self):
        self.values = []

    def push(self, value):
        self.values.append(value)

    def pop(self):
        return self.values.pop()

    def peek(self):
        return self.values[-1]

    def __len__(self):
        return len(self.values)


if __name__ == "__main__":
    stack = Stack()
    stack.push('first')
    stack.push('last')
    result = (stack.peek(), stack.pop(), len(stack))
    assert result == ('last', 'last', 1)
    print(result)
