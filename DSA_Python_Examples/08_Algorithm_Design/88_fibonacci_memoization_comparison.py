"""Fibonacci memoization comparison.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findfibo_memo3
"""

from functools import lru_cache


def recursive(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    return n if n < 2 else recursive(n - 2) + recursive(n - 1)


@lru_cache(maxsize=None)
def memoized(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    return n if n < 2 else memoized(n - 2) + memoized(n - 1)


if __name__ == "__main__":
    from time import perf_counter
    for method in (recursive, memoized):
        start = perf_counter()
        assert method(30) == 832040
        print(f'{method.__name__}: {perf_counter() - start:.6f} seconds')
    result = memoized(30)
    assert result == 832040
    print(result)
