#!/usr/bin/env python3
"""Exact quotient maps and Kummer images for the fixed-ratio 5/13 curve.

Coordinates are (a,b,H,M,N), with
  H^2=a^2+b^2,
  M^2=3721*a^2+121*b^2,
  N^2=121*a^2+3721*b^2.

The script checks the four cubic identities and their exact scalings to the
five projection quotients, then evaluates the full eight-point sign-orbits
of P0=(0:1:1:11:61) and P1=(1:0:1:61:11).

Only the Python standard library is used.  This is an exact Kummer-image
calculation for known points, not a Selmer computation or a nonexistence
proof.  At 2-torsion points standard limiting Kummer values are used.
"""

from fractions import Fraction as F
from itertools import product


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0))
            + (b[i] if i < len(b) else F(0)) for i in range(n)]


def pscale(c, a):
    return [F(c)*x for x in a]


def pmul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def psub(a, b):
    return padd(a, pscale(-1, b))


def peq(a, b):
    def trim(x):
        x = list(x)
        while len(x) > 1 and x[-1] == 0:
            x.pop()
        return x
    return trim(a) == trim(b)


q = [F(0), F(1)]
one = [F(1)]
q2 = pmul(q, q)
q2p1 = padd(q2, one)

# The four genus-one cubics obtained from the five coordinate projections.
E0_cubic = pmul(q, pmul([F(61), F(11)], [F(-11), F(61)]))
E3M_cubic = pscale(-1, pmul(q, pmul([F(-1), F(61)], [F(-61), F(121)])))
E3N_cubic = pscale(-1, pmul(q, pmul([F(-61), F(11)], [F(-11), F(61)])))
E2_cubic = pscale(-1, pmul(q, pmul([F(-3721), F(121)], [F(-121), F(3721)])))

# Independent conic-coordinate check for the E0 parameter:
# m=(11-122q-11q^2)/(1+q^2), n=(61q^2-22q-61)/(1+q^2).
m_num = [F(11), F(-122), F(-11)]
n_num = [F(-61), F(-22), F(61)]
assert peq(psub(pmul(m_num, m_num), pscale(121, pmul(q2p1, q2p1))),
           pscale(4, E0_cubic))
assert peq(psub(pmul(n_num, n_num), pscale(3721, pmul(q2p1, q2p1))),
           pscale(-4, E0_cubic))

# For the other three maps, the displayed inverse coordinate X(q) gives
# t^2=X(q)^2-r^2; clearing denominators yields these exact numerators.
E3M_num = pscale(-4, pmul(q, pmul([F(-1), F(61)], [F(-61), F(121)])))
E3N_num = pscale(-4, pmul(q, pmul([F(-61), F(11)], [F(-11), F(61)])))
E2_num = pscale(-4, pmul(q, pmul([F(-3721), F(121)], [F(-121), F(3721)])))
assert peq(E3M_num, pscale(4, E3M_cubic))
assert peq(E3N_num, pscale(4, E3N_cubic))
assert peq(E2_num, pscale(4, E2_cubic))


def scaled_identity(cubic, scale, yscale, roots):
    lhs = pscale(F(yscale)**2, cubic)
    factors = [[-F(r), F(scale)] for r in roots]
    rhs = pmul(factors[0], pmul(factors[1], factors[2]))
    assert peq(lhs, rhs)


E0_roots = (F(-13395600), F(0), F(435600))
E3M_roots = (F(-3721), F(0), F(-121))
E3N_roots = (F(-121), F(0), F(-3721))
E2_roots = (F(-3721**2), F(0), F(-121**2))
scaled_identity(E0_cubic, F(2415600), F(144936000), E0_roots)
scaled_identity(E3M_cubic, F(-7381), F(7381), E3M_roots)
scaled_identity(E3N_cubic, F(-671), F(671), E3N_roots)
scaled_identity(E2_cubic, F(-450241), F(450241), E2_roots)

# For each map, q-roots are (image of P0, second root, third root).
# q=None denotes the point at infinity of the cubic q-model.
MAPS = {
    "omit b": (E0_roots, F(2415600),
               (F(-61, 11), F(0), F(11, 61))),
    "omit a": (E0_roots, F(2415600),
               (F(-61, 11), F(0), F(11, 61))),
    "omit M": (E3M_roots, F(-7381),
               (F(61, 121), F(0), F(1, 61))),
    "omit N": (E3N_roots, F(-671),
               (F(11, 61), F(0), F(61, 11))),
    "omit H": (E2_roots, F(-450241),
               (F(3721, 121), F(0), F(121, 3721))),
}


def factor(n):
    n = abs(int(n))
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def squareclass(value):
    value = F(value)
    if value == 0:
        raise ValueError("zero is not a Kummer squareclass")
    parity = {}
    for p, e in factor(value.numerator).items():
        parity[p] = (parity.get(p, 0) + e) % 2
    for p, e in factor(value.denominator).items():
        parity[p] = (parity.get(p, 0) + e) % 2
    d = 1
    for p, e in parity.items():
        if e:
            d *= p
    return -d if value < 0 else d


def torsion_pairs(roots):
    e1, e2, e3 = map(F, roots)
    return {
        "O": (1, 1),
        "T1": (squareclass((e1-e2)*(e1-e3)), squareclass(e1-e2)),
        "T2": (squareclass(e2-e1), squareclass((e2-e1)*(e2-e3))),
        "T3": (squareclass(e3-e1), squareclass(e3-e2)),
    }


def kummer_pair_torsion_shift(map_name, qvalue):
    """Kummer pair after translating by the basepoint 2-torsion T1."""
    roots, scale, qroots = MAPS[map_name]
    e1, e2, e3 = map(F, roots)
    tors = torsion_pairs(roots)
    if qvalue is None:                 # original O; O+T1=T1
        return tors["T1"]
    qvalue = F(qvalue)
    if qvalue == qroots[0]:            # original T1; T1+T1=O
        return tors["O"]
    if qvalue == qroots[1]:            # original T2; T2+T1=T3
        return tors["T3"]
    if qvalue == qroots[2]:            # original T3; T3+T1=T2
        return tors["T2"]
    x = scale*qvalue
    xp = e1 + (e1-e2)*(e1-e3)/(x-e1)
    pair = (squareclass(xp-e1), squareclass(xp-e2))
    third = squareclass(xp-e3)
    assert squareclass(F(pair[0])*F(pair[1])*F(third)) == 1
    return pair


def ratio(num, den, tangent_limit):
    if den == 0:
        return tangent_limit if num == 0 else None
    return F(num, den)


def p0_q_values(h, m, n):
    # P0 orbit representatives: (a,b,H,M,N)=(0,1,h,11m,61n).
    c = F(61, 11)
    return {
        "omit b": ratio(11*(m-h), 61*(n-h), F(-61, 11)),
        "omit a": ratio(61*n-11*h, 11*m-61*h, F(-61, 11)),
        "omit M": ratio(h-1, 61*(n-1), F(61, 121)),
        "omit N": ratio(61*(h-1), 11*(m-1), F(11, 61)),
        "omit H": ratio(11*(m-1), c*61*(n-1), F(3721, 121)),
    }


def p1_q_values(h, m, n):
    # P1 orbit representatives: (a,b,H,M,N)=(1,0,h,61m,11n).
    return {
        "omit b": ratio(61*m-11*h, 11*n-61*h, F(-61, 11)),
        "omit a": ratio(11*(n-h), 61*(m-h), F(-61, 11)),
        "omit M": F(h, 11*n),
        "omit N": F(h, m),
        "omit H": F(m, n),
    }


def kummer_pair_omit_a(qvalue, tvalue):
    """Kummer pair for omit-a, translated by Q=pi_a(P0), not by 2-torsion.

    The raw E0 point is R=(x,y).  P0 maps to
    Q=(-2415600, 8696160000).  The returned x-coordinate is that of R-Q.
    """
    e1, e2, e3 = E0_roots
    xq, yq = F(-2415600), F(8696160000)
    a2, a4 = F(12960000), e1*e3
    if qvalue is None:                 # R=O, so R-Q=-Q
        xs = xq
        assert yq*yq == xq*(xq-e1)*(xq-e3)
    else:
        qvalue = F(qvalue)
        xr = F(2415600)*qvalue
        wr = F(30)*F(tvalue)*(1+qvalue*qvalue)
        yr = F(144936000)*wr
        if xr == xq and yr == yq:      # R=Q, so R-Q=O
            return (1, 1)
        if xr == xq and yr == -yq:     # R=-Q, so R-Q=-2Q
            slope = (3*xq*xq+2*a2*xq+a4)/(2*(-yq))
            xs = slope*slope-a2-2*xq
            ys = yq+slope*(xq-xs)
        else:
            slope = (yr+yq)/(xr-xq)
            xs = slope*slope-a2-xr-xq
            ys = -yr+slope*(xr-xs)
        assert ys*ys == xs*(xs-e1)*(xs-e3)
    tors = torsion_pairs(E0_roots)
    if xs == e1:
        return tors["T1"]
    if xs == e2:
        return tors["T2"]
    if xs == e3:
        return tors["T3"]
    return (squareclass(xs-e1), squareclass(xs-e2))


def orbit_records(which):
    records = []
    for h, m, n in product((1, -1), repeat=3):
        qs = p0_q_values(h, m, n) if which == "P0" else p1_q_values(h, m, n)
        pairs = []
        for name in MAPS:
            if name == "omit a":
                # t=b/H equals h on P0 and 0 on P1.
                tvalue = F(h) if which == "P0" else F(0)
                pairs.extend(kummer_pair_omit_a(qs[name], tvalue))
            else:
                pairs.extend(kummer_pair_torsion_shift(name, qs[name]))
        records.append((h, m, n, qs, tuple(pairs)))
    return records


def f2_rank(vectors):
    pivots = {}
    for vector in vectors:
        x = vector
        while x:
            bit = x.bit_length()-1
            if bit in pivots:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                break
    return len(pivots)


def independent_indices(vectors):
    pivots, chosen = {}, []
    for i, vector in enumerate(vectors):
        x = vector
        while x:
            bit = x.bit_length()-1
            if bit in pivots:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                chosen.append(i)
                break
    return chosen


def class_primes(c):
    return set(factor(abs(int(c))))


def encode_vector(classes, prime_basis):
    width, out = len(prime_basis), 0
    for i, c in enumerate(classes):
        if c < 0:
            out |= 1 << (i*width)       # the -1 squareclass
        for p in class_primes(c):
            out |= 1 << (i*width + prime_basis.index(p))
    return out


P0_RECORDS = orbit_records("P0")
P1_RECORDS = orbit_records("P1")
ALL_CLASSES = [c for row in P0_RECORDS+P1_RECORDS for c in row[4]]
PRIMES = sorted({p for c in ALL_CLASSES for p in class_primes(c)})
PRIME_BASIS = ([-1] if any(c < 0 for c in ALL_CLASSES) else []) + PRIMES
P0_VECTORS = [encode_vector(row[4], PRIME_BASIS) for row in P0_RECORDS]
P1_VECTORS = [encode_vector(row[4], PRIME_BASIS) for row in P1_RECORDS]

assert len(P0_RECORDS) == len(P1_RECORDS) == 8
assert f2_rank(P0_VECTORS) == 2
assert f2_rank(P1_VECTORS) == 3
assert f2_rank(P0_VECTORS + P1_VECTORS) == 3

print("Verified five projection maps to E0, E0, E3, E3, E2.")
print("Kummer convention: (x-e1, x-e2) modulo Q*^2, after subtracting pi_j(P0).")
print("Prime basis:", PRIME_BASIS)
for label, records in (("P0", P0_RECORDS), ("P1", P1_RECORDS)):
    print(label, "orbit:")
    for h, m, n, qs, classes in records:
        print("  signs (H,M,N)=", (h, m, n),
              "q=", tuple(qs[name] for name in MAPS),
              "Kummer=", tuple(tuple(classes[i:i+2])
                                 for i in range(0, 10, 2)))
print("rank of P0-orbit image H1 =", f2_rank(P0_VECTORS))
print("independent P0 orbit rows =", independent_indices(P0_VECTORS))
print("rank of P1-orbit image =", f2_rank(P1_VECTORS))
print("independent P1 orbit rows =", independent_indices(P1_VECTORS))
print("rank of joint span =", f2_rank(P0_VECTORS + P1_VECTORS))
print("Exact quotient-map and orbit Kummer audit passed.")
