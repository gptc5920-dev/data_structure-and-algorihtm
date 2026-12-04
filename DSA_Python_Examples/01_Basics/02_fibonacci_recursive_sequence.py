"""Fibonacci recursive sequence.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findfibo2
"""

def recursive(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    return n if n < 2 else recursive(n - 2) + recursive(n - 1)


if __name__ == "__main__":
    result = [recursive(i) for i in range(20)]
    assert len(result) == 20 and result[-1] == 4181
    print(result)
