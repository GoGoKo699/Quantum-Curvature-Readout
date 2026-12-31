"""Check small spectra and the auxiliary switches exactly."""
from collections import defaultdict
from itertools import combinations
from math import comb


def q(sites):
    return sum(comb(t, 2) for t in sites)


def runs(n):
    sectors = defaultdict(set)
    for size in range(n + 1):
        for sites in combinations(range(n), size):
            sectors[size, sum(sites)].add(q(sites))
    best = 0
    for values in sectors.values():
        for j in values:
            if j - 1 in values:
                continue
            k = j + 1
            while k in values:
                k += 1
            best = max(best, k - j)
    return best


lengths = [runs(n) for n in range(4, 15)]
assert lengths[0] == 1
print("Longest runs, n = 4 to 14:", *lengths)
for m in range(1, 41):
    starts = [(4*j, 2) for j in range(m+2)]
    b = 4*(m+2)
    starts += [(b, 3)] + [(b+5+2*j, 2*m) for j in range(m)]
    occupied, increments = set(), {0}
    for t, d in starts:
        outer, inner = (t, t+d+1), (t+1, t+d)
        assert sum(outer) == sum(inner)
        assert not occupied.intersection(outer+inner)
        occupied.update(outer+inner)
        delta = q(outer) - q(inner)
        increments |= {x+delta for x in increments}
    assert set(range(2, 2*m*m+2*m+4)) <= increments
    assert 1 not in increments
for k in range(1, 61):
    pairs = [q((2*k-r, 2*k+r-1)) for r in range(1, 2*k+1)]
    assert sum(pairs[k:]) - sum(pairs[:k]) == 2*k**3
    assert all(0 < b-a <= 4*k for a, b in zip(pairs, pairs[1:]))
print("Switch intervals and mirror sweeps verified.")
