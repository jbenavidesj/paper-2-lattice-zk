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
