"""Stack using list.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_stacks_array1
"""


if __name__ == "__main__":
    stack = []
    stack.append('first')
    stack.append('last')
    result = stack.pop()
    assert result == 'last'
    print(result)
