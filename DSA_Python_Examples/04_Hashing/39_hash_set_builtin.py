"""Hash set builtin.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_hashset_2
"""


if __name__ == "__main__":
    students = {'Mia', 'Ben', 'Mia'}
    result = sorted(students)
    assert result == ['Ben', 'Mia']
    print(result)
