"""Fibonacci memoized recursion.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findfibo_memo2
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def memoized(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    return n if n < 2 else memoized(n - 2) + memoized(n - 1)


if __name__ == "__main__":
    result = memoized(6)
    assert result == 8
    print(result)
