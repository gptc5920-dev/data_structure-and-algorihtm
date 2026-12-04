"""Euclidean gcd subtraction.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_gcd_subtraction
"""

def by_subtraction(a, b):
    a, b = abs(a), abs(b)
    while a and b and a != b:
        if a > b:
            a -= b
        else:
            b -= a
    return a or b


if __name__ == "__main__":
    result = by_subtraction(84, 30)
    assert result == 6
    print(result)
