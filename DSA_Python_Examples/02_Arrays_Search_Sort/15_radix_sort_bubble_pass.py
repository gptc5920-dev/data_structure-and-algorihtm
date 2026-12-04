"""Radix sort bubble pass.

Original offline implementation. Related W3Schools editor:
https://www.w3schools.com/dsa/trydsa.php?filename=demo_radixsortbbl
"""

def radix_sort(values, use_bubble=False):
    """Stable decimal digit passes. Offset keys so negative inputs work."""
    if not values:
        return []
    out = list(values)
    offset = min(out)
    place = 1
    while (max(out) - offset) // place:
        def digit(value):
            return ((value - offset) // place) % 10
        if use_bubble:
            for end in range(len(out) - 1, 0, -1):
                for i in range(end):
                    if digit(out[i]) > digit(out[i + 1]):
                        out[i], out[i + 1] = out[i + 1], out[i]
        else:
            buckets = [[] for _ in range(10)]
            for value in out:
                buckets[digit(value)].append(value)
            out = [v for bucket in buckets for v in bucket]
        place *= 10
    return out


if __name__ == "__main__":
    data = [28, -12, 0, 101, 28, 3]
    result = radix_sort(data, True)
    assert result == sorted(data)
    print(result)
