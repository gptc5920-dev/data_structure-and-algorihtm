"""Euclidean gcd remainder.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_gcd_division
"""

def by_remainder(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    result = by_remainder(84, 30)
    assert result == 6
    print(result)
