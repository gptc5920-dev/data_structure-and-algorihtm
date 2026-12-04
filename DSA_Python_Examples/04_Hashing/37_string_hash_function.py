"""String hash function.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_hashset_0
"""

def bucket_index(key, size):
    code = 0
    for character in key:
        code = (31 * code + ord(character)) % size
    return code


if __name__ == "__main__":
    result = bucket_index('A', 2)
    assert result == 1
    print(result)
