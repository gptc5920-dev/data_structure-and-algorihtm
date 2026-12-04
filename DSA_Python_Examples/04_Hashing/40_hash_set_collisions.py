"""Hash set collisions.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_hashset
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


class HashSet:
    def __init__(self, size=8):
        self.storage = HashMap(size)

    def add(self, value):
        self.storage.put(value, True)

    def __contains__(self, value):
        return value in self.storage

    def discard(self, value):
        return self.storage.discard(value)


if __name__ == "__main__":
    students = HashSet(2)
    students.add('A')
    students.add('C')
    assert students.discard('A')
    result = ('A' in students, 'C' in students)
    assert result == (False, True)
    print(result)
