"""Fibonacci loop.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findfibo1
"""

def sequence(count):
    a, b = 0, 1
    values = []
    for _ in range(count):
        values.append(a)
        a, b = b, a + b
    return values


if __name__ == "__main__":
    result = sequence(20)
    assert len(result) == 20 and result[-1] == 4181
    print(result)
