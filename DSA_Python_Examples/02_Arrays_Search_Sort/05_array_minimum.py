"""Array minimum.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_findlowest
"""

def scan_minimum(values):
    if not values:
        raise ValueError("at least one value is needed")
    answer = values[0]
    for value in values[1:]:
        answer = min(answer, value)
    return answer


if __name__ == "__main__":
    result = scan_minimum([12, 5, 15, -2, 9])
    assert result == -2
    print(result)
