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
