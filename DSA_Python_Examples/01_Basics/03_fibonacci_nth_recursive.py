"""Fibonacci nth recursive.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findfibo3
"""

def recursive(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    return n if n < 2 else recursive(n - 2) + recursive(n - 1)


if __name__ == "__main__":
    result = recursive(12)
    assert result == 144
    print(result)
