"""Hash map updates.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_hashmap
"""

def bucket_index(key, size):
    code = 0
    for character in key:
        code = (31 * code + ord(character)) % size
    return code


class HashMap:
    def __init__(self, size=8):
        if size < 1:
            raise ValueError("positive bucket count required")
        self.buckets = [[] for _ in range(size)]

    def _bucket(self, key):
        return self.buckets[bucket_index(key, len(self.buckets))]

    def put(self, key, value):
        bucket = self._bucket(key)
        for pos, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[pos] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        for existing, value in self._bucket(key):
            if existing == key:
                return value
        raise KeyError(key)

    def __contains__(self, key):
        return any(existing == key for existing, _ in self._bucket(key))

    def discard(self, key):
        bucket = self._bucket(key)
        for pos, (existing, _) in enumerate(bucket):
            if existing == key:
                del bucket[pos]
                return True
        return False


if __name__ == "__main__":
    grades = HashMap(2)
    grades.put('A', 80)
    grades.put('C', 85)
    grades.put('A', 92)
    result = (grades.get('A'), grades.get('C'))
    assert result == (92, 85)
    print(result)
