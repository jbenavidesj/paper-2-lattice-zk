# SELF-CONTAINED SAGEMATHCELL VALIDATION — PAPER 2 ADCE
# Copy this entire file into one SageMathCell worksheet and evaluate.
# Frozen q=17, R=2 model. No external files are required.

# Frozen Paper 2 ADCE model constants.
# Run with SageMath; all arithmetic in the message/matrix layer is over GF(17).

q = 17
R = 2
D_R = tuple(range(-R, R + 1))

K1 = matrix(GF(q), [
    [4, 1, 1, 6],
    [13, 11, 13, 2],
    [15, 6, 6, 14],
    [0, 7, 6, 5]
])
K2 = matrix(GF(q), [
    [16, 9, 6, 9],
    [10, 12, 12, 0],
    [11, 15, 14, 6],
    [8, 4, 13, 13]
])
H = matrix(GF(q), [
    [13, 16, 15],
    [0, 13, 3],
    [9, 3, 2],
    [3, 6, 10]
])
T_STAR = matrix(GF(q), [[-1, 0, 1], [1, -1, 1]])
T_CONV = matrix(GF(q), [[1, 0, 1], [0, 1, 2]])

MESSAGES = tuple(tuple(map(ZZ, bits)) for bits in
                 [(0,0,0), (0,0,1), (0,1,0), (0,1,1),
                  (1,0,0), (1,0,1), (1,1,0), (1,1,1)])
MESSAGE_PAIRS = tuple((MESSAGES[i], MESSAGES[j])
                      for i in range(8) for j in range(i + 1, 8))
CONFIGURATIONS = (
    ("STAR", T_STAR, T_STAR),
    ("CONVENTIONAL", T_CONV, T_CONV),
    ("HYBRID_A", T_STAR, T_CONV),
    ("HYBRID_B", T_CONV, T_STAR),
)

def centered_lift(a):
    """Centered representative in {-8,...,8} for q=17."""
    return ((ZZ(a) + 8) % q) - 8

def mod_vector(values):
    return tuple(ZZ(x) % q for x in values)

def parameters(message, T):
    """Return the two scalar parameters T*m over GF(17)."""
    return tuple(ZZ(x) for x in T * vector(GF(q), message))

def target_for_pair(m, mp):
    """tau = -H(m-m') mod 17, with the frozen sign convention."""
    delta = vector(GF(q), m) - vector(GF(q), mp)
    return tuple(ZZ(x) for x in -(H * delta))

assert len(MESSAGE_PAIRS) == 28
assert K1.det() == 8
assert K2.det() == 5
assert K1.is_invertible() and K2.is_invertible()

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


# Image-class aggregation algorithm for compatible difference statistics.

def image_class_summary(hist, K):
    """
    Aggregate a difference histogram by a=K*v mod q.
    For each occupied image a, return (A0,A1,A2,A3), where
    A0=sum nu, A1=sum nu^2, A2=#supported v, A3=max nu.
    """
    accum = {}
    for v, nu in hist.items():
        a = mod_vector(K * vector(GF(q), v))
        if a not in accum:
            accum[a] = [0, 0, 0, 0]
        row = accum[a]
        row[0] += ZZ(nu)
        row[1] += ZZ(nu)^2
        row[2] += 1
        row[3] = max(row[3], ZZ(nu))
    return {a: tuple(row) for a, row in accum.items()}

def image_aggregation_stats(hist1, hist2, target):
    A = image_class_summary(hist1, K1)
    B = image_class_summary(hist2, K2)
    M = Q = S = mu_max = 0
    for a, x in A.items():
        b = mod_vector(tuple(target[i] - a[i] for i in range(4)))
        if b not in B:
            continue
        y = B[b]
        M += x[0] * y[0]
        Q += x[1] * y[1]
        S += x[2] * y[2]
        mu_max = max(mu_max, x[3] * y[3])
    return (ZZ(M), ZZ(Q), ZZ(S), ZZ(mu_max))

# Direct compatible-pair enumeration using one modular inverse.

_K1_INV = K1.inverse()
_K2_INV = K2.inverse()

def direct_enumeration_stats(hist1, hist2, target):
    """
    Traverse the smaller support and solve the other vector modulo q.
    The centered lift is exact for this frozen regime because 4R=8<17.
    """
    M = Q = S = mu_max = 0
    tau = vector(GF(q), target)

    if len(hist1) <= len(hist2):
        for v, nu1 in hist1.items():
            rhs = tau - K1 * vector(GF(q), v)
            w = tuple(centered_lift(x) for x in (_K2_INV * rhs))
            if any(x < -2*R or x > 2*R for x in w):
                continue
            nu2 = hist2.get(w)
            if nu2 is None:
                continue
            weight = ZZ(nu1) * ZZ(nu2)
            M += weight
            Q += weight^2
            S += 1
            mu_max = max(mu_max, weight)
    else:
        for w, nu2 in hist2.items():
            rhs = tau - K2 * vector(GF(q), w)
            v = tuple(centered_lift(x) for x in (_K1_INV * rhs))
            if any(x < -2*R or x > 2*R for x in v):
                continue
            nu1 = hist1.get(v)
            if nu1 is None:
                continue
            weight = ZZ(nu1) * ZZ(nu2)
            M += weight
            Q += weight^2
            S += 1
            mu_max = max(mu_max, weight)
    return (ZZ(M), ZZ(Q), ZZ(S), ZZ(mu_max))

# Canonical Paper 2 experiment runner.
# Execute from the repository root:
#   sage Paper2-ADCE/experiments/run_experiments.sage





from math import log

def entropy_h2(M, Q):
    if M == 0:
        return None
    if Q <= 0:
        raise ArithmeticError("Q must be positive whenever M is positive.")
    return log(float(M)^2 / float(Q), 2)

def run_canonical_experiments(start_pair=1, end_pair=28):
    """
    Run a consecutive pair block. Use smaller ranges in SageMathCell
    to stay within execution limits; pair indices are inclusive, 1..28.
    """
    if not (1 <= start_pair <= end_pair <= 28):
        raise ValueError("Require 1 <= start_pair <= end_pair <= 28.")
    rows = []
    for pair_index in range(start_pair, end_pair + 1):
        m, mp = MESSAGE_PAIRS[pair_index - 1]
        print("Starting pair %s/28: %s-%s" % (pair_index, "".join(map(str,m)), "".join(map(str,mp))), flush=True)
        target = target_for_pair(m, mp)
        for name, T1, T2 in CONFIGURATIONS:
            print("  configuration: %s" % name, flush=True)
            p1 = parameters(m, T1)
            pp1 = parameters(mp, T1)
            p2 = parameters(m, T2)
            pp2 = parameters(mp, T2)

            hist1 = difference_histogram(p1[0], pp1[0])
            hist2 = difference_histogram(p2[1], pp2[1])

            image_stats = image_aggregation_stats(hist1, hist2, target)
            direct_stats = direct_enumeration_stats(hist1, hist2, target)
            if image_stats != direct_stats:
                raise AssertionError("Method mismatch at pair %s, config %s: %s != %s"
                                     % (pair_index, name, image_stats, direct_stats))
            M, Q, S, mu_max = direct_stats
            rows.append({
                "pair": pair_index,
                "message_1": "".join(map(str, m)),
                "message_2": "".join(map(str, mp)),
                "configuration": name,
                "parameters": (p1[0], pp1[0], p2[1], pp2[1]),
                "M": M, "Q": Q, "S": S, "mu_max": mu_max,
                "H2": entropy_h2(M, Q),
                "support1": len(hist1), "support2": len(hist2),
                "validation": "DIRECT_IMAGE_MATCH"
            })
    expected_count = 4 * (end_pair - start_pair + 1)
    if len(rows) != expected_count:
        raise AssertionError("Expected %s evaluations; got %s" % (expected_count, len(rows)))
    return rows



# SageMathCell batch selection. Run four pairs at a time.
# Batch 1: 1-4; Batch 2: 5-8; Batch 3: 9-12; etc.
START_PAIR = 1
END_PAIR = 4
print("Beginning batch: pairs %s-%s (%s evaluations)." %
      (START_PAIR, END_PAIR, 4*(END_PAIR-START_PAIR+1)), flush=True)
rows = run_canonical_experiments(START_PAIR, END_PAIR)
print('BATCH VALIDATION: pairs %s-%s; %s records — PASS' %
      (START_PAIR, END_PAIR, len(rows)), flush=True)
print('Opening counts:', opening_count_table())
print('First record in batch:', rows[0])
print('Last record in batch:', rows[-1])

# Export every record in this batch as CSV text.
# Copy the complete block between the BEGIN/END markers into a .csv file.
import csv
from io import StringIO

CSV_FIELDS = [
    "pair", "message_1", "message_2", "configuration", "parameters",
    "M", "Q", "S", "mu_max", "H2", "support1", "support2", "validation"
]
_csv_buffer = StringIO()
_csv_writer = csv.writer(_csv_buffer, lineterminator="\\n")
_csv_writer.writerow(CSV_FIELDS)
for _row in rows:
    _csv_writer.writerow([
        _row["pair"], _row["message_1"], _row["message_2"],
        _row["configuration"], repr(tuple(_row["parameters"])),
        _row["M"], _row["Q"], _row["S"], _row["mu_max"],
        "" if _row["H2"] is None else "%.15g" % _row["H2"],
        _row["support1"], _row["support2"], _row["validation"]
    ])
print("BEGIN_BATCH_CSV")
print(_csv_buffer.getvalue(), end="")
print("END_BATCH_CSV")
