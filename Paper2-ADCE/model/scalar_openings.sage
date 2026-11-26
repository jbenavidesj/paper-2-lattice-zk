# Scalar opening domain and exact four-coordinate difference histograms.
from itertools import product
from collections import Counter

_opening_cache = {}
_histogram_cache = {}

def valid_openings(t):
    """
    Enumerate z=(v1,s1,v2,s2) in D_R^4 satisfying the frozen ADCE rules:
      u2 = lift_17(-(v2+s2))
      u1 = lift_17(-(v1+s1-t)+(v2+s2)).
    """
    t = ZZ(t) % q
    if t in _opening_cache:
        return _opening_cache[t]
    out = []
    for z in product(D_R, repeat=4):
        v1, s1, v2, s2 = z
        u2 = centered_lift(-(v2 + s2))
        u1 = centered_lift(-(v1 + s1 - t) + (v2 + s2))
        if u1 in D_R and u2 in D_R:
            out.append(tuple(ZZ(x) for x in z))
    _opening_cache[t] = tuple(out)
    return _opening_cache[t]

def difference_histogram(t, tp):
    """
    nu(v) counts ordered opening pairs (z,z') with z-z'=v in Z^4.
    This deliberately uses the original four opening coordinates.
    """
    key = (ZZ(t) % q, ZZ(tp) % q)
    if key in _histogram_cache:
        return _histogram_cache[key]
    A = valid_openings(key[0])
    B = valid_openings(key[1])
    counts = Counter()
    for z in A:
        for zp in B:
            counts[tuple(z[i] - zp[i] for i in range(4))] += 1
    _histogram_cache[key] = dict(counts)
    return _histogram_cache[key]

def opening_count_table():
    return tuple(len(valid_openings(t)) for t in range(q))

