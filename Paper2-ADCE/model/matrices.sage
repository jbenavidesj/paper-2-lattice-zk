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
