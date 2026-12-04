"""Fibonacci tabulation.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findfibo_tab
"""

def tabulated(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    table = [0] * (n + 1)
    if n:
        table[1] = 1
    for i in range(2, n + 1):
        table[i] = table[i - 2] + table[i - 1]
    return table[n]


if __name__ == "__main__":
    result = tabulated(10)
    assert result == 55
    print(result)
