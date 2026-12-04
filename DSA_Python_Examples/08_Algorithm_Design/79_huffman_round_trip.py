"""Huffman round trip.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_huffman_decoding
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


def encode(text, codes):
    return "".join(codes[letter] for letter in text)


def decode(bits, codes):
    reverse = {code: letter for letter, code in codes.items()}
    prefixes = {code[:i] for code in reverse for i in range(1, len(code) + 1)}
    out, prefix = [], ""
    for bit in bits:
        prefix += bit
        if prefix in reverse:
            out.append(reverse[prefix])
            prefix = ""
        elif prefix not in prefixes:
            raise ValueError("invalid encoded data")
    if prefix:
        raise ValueError("incomplete final code")
    return "".join(out)


if __name__ == "__main__":
    text = 'papaya and mango'
    book = codebook(text)
    bits = encode(text, book)
    print(bits)
    result = decode(bits, book)
    assert result == text
    print(result)
