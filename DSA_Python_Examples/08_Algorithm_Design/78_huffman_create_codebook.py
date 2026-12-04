"""Huffman create codebook.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_huffman
"""

from collections import Counter
from heapq import heapify, heappop, heappush
from itertools import count


def codebook(text):
    serial = count()
    heap = [(freq, next(serial), letter) for letter, freq in Counter(text).items()]
    heapify(heap)
    if not heap:
        return {}
    while len(heap) > 1:
        a, _, left = heappop(heap)
        b, _, right = heappop(heap)
        heappush(heap, (a + b, next(serial), (left, right)))
    codes = {}

    def visit(node, code):
        if isinstance(node, str):
            codes[node] = code or "0"
        else:
            visit(node[0], code + "0")
            visit(node[1], code + "1")

    visit(heap[0][2], "")
    return codes


if __name__ == "__main__":
    book = codebook('papaya and mango')
    assert book and all(not b.startswith(a) for a in book.values() for b in book.values() if a != b)
    print(book)
