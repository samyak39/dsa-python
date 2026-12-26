"""Sliding windows over hashable values. Index ranges are half-open."""
from collections import Counter


def longest_at_most(values, k):
    """Return the earliest longest slice containing at most k distinct values."""
    if k < 0:
        raise ValueError("Negative distinct limit")
    best = (0, 0)
    counts = Counter()
    start = 0
    for end, item in enumerate(values, 1):
        counts[item] += 1
        while len(counts) > k:
            departing = values[start]
            counts[departing] -= 1
            if not counts[departing]:
                del counts[departing]
            start += 1
        if end - start > best[1] - best[0]:
            best = (start, end)
    return best


def minimum_cover(values, target):
    """Return the shortest slice covering all required multiplicities, or None."""
    need = Counter(target)
    missing = sum(need.values())
    if not missing:
        return 0, 0
    start, best = 0, None
    for end, item in enumerate(values, 1):
        if item in need:
            missing -= int(need[item] > 0)
            need[item] -= 1
        while missing == 0:
            if best is None or end - start < best[1] - best[0]:
                best = (start, end)
            departing = values[start]
            if departing in need:
                need[departing] += 1
                missing += int(need[departing] > 0)
            start += 1
    return best


if __name__ == "__main__":
    source = "ADOBECODEBANC"
    for span in (longest_at_most(source, 3), minimum_cover(source, "ABC")):
        print(span, source[slice(*span)])
