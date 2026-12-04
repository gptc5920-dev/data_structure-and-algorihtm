"""Queue using list.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_queues_array1
"""


if __name__ == "__main__":
    queue = []
    queue.append('first')
    queue.append('last')
    result = queue.pop(0)
    assert result == 'first'
    print(result)
