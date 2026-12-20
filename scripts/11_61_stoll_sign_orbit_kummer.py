#!/usr/bin/env python3
"""Exact Kummer images of the two known sign-orbits on the 11/61 curve.

Coordinates are (a,b,H,M,N), and the elliptic factors are ordered
(E_a,E_b,E_H,E_M,E_N), i.e. omit the indicated coordinate.  This script
evaluates all 16 projective sign-orbit points, including the exceptional
charts where the generic quotient formula is 0/0 or has a pole.

It computes only the known-point subgroup H1 in the product of the five
elliptic Kummer groups.  It does NOT compute Stoll's compatible H0 or the
locally surviving H0'.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt

PRIME_BASIS = (2, 3, 5, 11, 17, 61, 113)
E0_ROOTS = (F(0), F(435600), F(-13395600))
EH_ROOTS = (F(0), F(14641), F(-13831200))
E3_ROOTS = (F(0), F(121), F(-3600))
FACTOR_NAMES = ("E_a", "E_b", "E_H", "E_M", "E_N")
FACTOR_ROOTS = (E0_ROOTS, E0_ROOTS, EH_ROOTS, E3_ROOTS, E3_ROOTS)


def factor_integer(n):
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


def squareclass(q):
    q = F(q)
    if q == 0:
        raise ValueError("zero is not a squareclass representative")
    parity = {}
    for p, e in factor_integer(q.numerator).items():
        parity[p] = (parity.get(p, 0) + e) % 2
    for p, e in factor_integer(q.denominator).items():
        parity[p] = (parity.get(p, 0) + e) % 2
    d = 1
    for p, e in parity.items():
        if e:
            d *= p
    return -d if q < 0 else d


def squareclass_bits(q):
    d = squareclass(q)
    fac = factor_integer(abs(d))
    assert set(fac).issubset(set(PRIME_BASIS))
    return (int(d < 0),) + tuple(fac.get(p, 0) % 2 for p in PRIME_BASIS)


def rational_sqrt(q):
    q = F(q)
    if q < 0:
        return None
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    if n*n == q.numerator and d*d == q.denominator:
        return F(n, d)
    return None


def kummer_at_x(x, roots):
    """Full three-coordinate Kummer value, including O and 2-torsion."""
    if x is None:                 # elliptic identity
        return (1, 1, 1)
    x = F(x)
    if x in roots:
        i = roots.index(x)
        out = []
        for j, root in enumerate(roots):
            if j == i:
                k, ell = [r for r in range(3) if r != i]
                out.append(squareclass((x-roots[k])*(x-roots[ell])))
            else:
                out.append(squareclass(x-root))
        result = tuple(out)
    else:
        result = tuple(squareclass(x-root) for root in roots)
    assert squareclass(F(result[0])*result[1]*result[2]) == 1
    return result


def curve_rhs(x, roots):
    return F(x-roots[0])*(x-roots[1])*(x-roots[2])


def assert_rational_point(x, roots):
    if x is None or F(x) in roots:
        return
    y2 = curve_rhs(F(x), roots)
    assert rational_sqrt(y2) is not None, (x, roots, y2)


def b_omitted_x(a, H, M, N):
    """b-omitted map, on a!=0 and D=M-11H!=0."""
    D = F(M-11*H)
    assert a != 0 and D != 0
    t = F(-11*a, D)
    N_normalized = F(2662*N, D)
    X = (N_normalized + 7381)/(t*t)
    return F(61, 2)*(X-219600)


def b_omitted_kummer_formula(a, H, M, N):
    """Homogeneous squareclass formula [2 F_i] for the b-omitted E0."""
    D = F(M-11*H)
    B = 61*(2662*F(N)*D + 7381*D*D)
    F0 = B - 13395600*121*F(a)*F(a)
    F1 = B - 14266800*121*F(a)*F(a)
    F2 = B + 13395600*121*F(a)*F(a)
    return tuple(squareclass(2*v) for v in (F0, F1, F2))


def E0_b(P, orbit, h, m, n):
    a, b, H, M, N = P
    if orbit == "P0":
        # Exceptional a=0 chart.  At t=0 the limits are x=435600 or O;
        # at t=infinity they are x=0 or x=-13395600.
        if m == h:
            return F(0) if n == h else F(-13395600)
        return F(435600) if n == h else None
    return b_omitted_x(a, H, M, N)


def E0_a(P, orbit, h, m, n):
    a, b, H, M, N = P
    if orbit == "P1":
        # Apply E0_b's exceptional chart after (a,b,M,N)->(b,a,N,M).
        if n == h:
            return F(0) if m == h else F(-13395600)
        return F(435600) if m == h else None
    return b_omitted_x(b, H, N, M)


def E_H(P, orbit, h, m, n):
    a, b, H, M, N = P
    if orbit == "P0":
        # D=M-11b.  D=0 gives O when N=61 and x=0 when N=-61;
        # the latter limit follows by expanding in a at the point.
        if m == 1:
            return None if n == 1 else F(0)
        return F(-13831200) if n == 1 else F(14641)
    D = F(M-11*b)
    Q = F(1331*M + 226981*N + 13831200*b)
    assert D != 0
    return F(11)*Q/D


def E_N(P, orbit, h, m, n):
    a, b, H, M, N = P
    if orbit == "P0":
        # D=M-11b.  At D=0,H=1 the map tends to O; at D=0,H=-1
        # expansion in a gives x=0.  The other two cases are roots.
        if m == 1:
            return None if h == 1 else F(0)
        return F(-3600) if h == 1 else F(121)
    D = F(M-11*b)
    assert D != 0
    return F(40931*H + 121*M + 39600*b, D)


def E_M(P, orbit, h, m, n):
    # Exact symmetry (a,b,M,N) <-> (b,a,N,M) of the original curve.
    if orbit == "P0":
        return F(792) if h == n else F(-550)
    if n == 1:
        return None if h == 1 else F(0)
    return F(-3600) if h == 1 else F(121)


def f2_rank(rows, ncols):
    if not rows:
        return 0
    a = [list(row) for row in rows]
    rank = 0
    for col in range(ncols):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                a[i] = [x ^ y for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


def point_data(orbit, h, m, n):
    if orbit == "P0":
        P = (0, 1, h, 11*m, 61*n)
    else:
        P = (1, 0, h, 61*m, 11*n)
    xs = (
        E0_a(P, orbit, h, m, n),
        E0_b(P, orbit, h, m, n),
        E_H(P, orbit, h, m, n),
        E_M(P, orbit, h, m, n),
        E_N(P, orbit, h, m, n),
    )
    triples = tuple(kummer_at_x(x, roots)
                    for x, roots in zip(xs, FACTOR_ROOTS))
    for x, roots in zip(xs, FACTOR_ROOTS):
        assert_rational_point(x, roots)
    return P, xs, triples


def main():
    rows = []
    for orbit in ("P0", "P1"):
        for h, m, n in product((1, -1), repeat=3):
            P, xs, triples = point_data(orbit, h, m, n)
            rows.append((orbit, (h, m, n), P, xs, triples))

    # The generic b-omitted formula is checked against the direct x-map
    # at every P1 point; the a-omitted check is its exact symmetry.
    for orbit, signs, P, xs, triples in rows:
        a, b, H, M, N = P
        if orbit == "P1":
            direct = b_omitted_x(a, H, M, N)
            assert kummer_at_x(direct, E0_ROOTS) == b_omitted_kummer_formula(a, H, M, N)
        else:
            direct = b_omitted_x(b, H, N, M)
            assert kummer_at_x(direct, E0_ROOTS) == b_omitted_kummer_formula(b, H, N, M)

    # Every displayed quotient x-coordinate lies on its stated elliptic curve.
    # This also checks the exceptional-chart limits land on the correct curve.
    for _, _, _, xs, _ in rows:
        for x, roots in zip(xs, FACTOR_ROOTS):
            assert_rational_point(x, roots)

    # The quotient-to-Weierstrass maps above use convenient auxiliary
    # origins, not necessarily the Stoll origin pi_j(P0)=O.  Translate each
    # factor by its P0=(0:1:1:11:61) image: in E(Q)/2E(Q), subtraction is
    # multiplication of Kummer squareclasses.  This is essential: the
    # normalized P0 image must be the identity in every factor.
    base_triples = rows[0][4]  # first row is P0 with all three signs positive
    normalized = []
    for orbit, signs, P, xs, triples in rows:
        relative = tuple(
            tuple(squareclass(F(q)*base_q)
                  for q, base_q in zip(triple, base_triple))
            for triple, base_triple in zip(triples, base_triples)
        )
        normalized.append((orbit, signs, P, xs, relative))
    assert all(q == 1 for triple in normalized[0][4] for q in triple)

    # Encode the first two coordinates of each full, basepoint-normalized
    # Kummer triple.  The third is determined by the product relation.
    vectors = []
    for _, _, _, _, triples in normalized:
        vec = []
        for triple in triples:
            vec.extend(squareclass_bits(triple[0]))
            vec.extend(squareclass_bits(triple[1]))
        vectors.append(tuple(vec))

    rank = f2_rank(vectors, 5*2*(1+len(PRIME_BASIS)))
    distinct_images = len(set(vectors))
    p0_vectors = [v for (o, _, _, _, _), v in zip(normalized, vectors) if o == "P0"]
    p1_vectors = [v for (o, _, _, _, _), v in zip(normalized, vectors) if o == "P1"]
    p0_rank = f2_rank(p0_vectors, 5*2*(1+len(PRIME_BASIS)))
    p1_rank = f2_rank(p1_vectors, 5*2*(1+len(PRIME_BASIS)))
    assert rank == 3
    assert p0_rank == 2
    assert p1_rank == 3
    assert distinct_images == 8
    assert 2**rank == 8

    # Find a deterministic independent set of known points generating H1.
    generators = []
    selected = []
    for i, row in enumerate(normalized):
        if f2_rank(selected+[vectors[i]], len(vectors[i])) > f2_rank(selected, len(vectors[i])):
            generators.append(row)
            selected.append(vectors[i])
    assert len(generators) == 3

    print("All 16 projective sign-orbit points evaluated.")
    print("Factor order:", FACTOR_NAMES)
    print("Prime squareclass basis:", (-1,) + PRIME_BASIS)
    print("Auxiliary-origin Kummer value at P0:", base_triples)
    print("After translating each factor so pi_j(P0)=O:")
    print("  P0-orbit subgroup rank/order:", p0_rank, 2**p0_rank)
    print("  P1-orbit subgroup rank/order:", p1_rank, 2**p1_rank)
    print("  combined known-point subgroup H1 rank/order:", rank, 2**rank)
    print("Distinct combined point images:", distinct_images)
    print("Independent generators (orbit, (eps_H,eps_M,eps_N)):")
    for orbit, signs, P, xs, triples in generators:
        print(" ", orbit, signs)
        for name, x, triple in zip(FACTOR_NAMES, xs, triples):
            print("   ", name, "x =", x, "relative Kummer =", triple)
    print("Full basepoint-normalized table:")
    for orbit, signs, P, xs, triples in normalized:
        print(orbit, signs, "x =", xs, "relative Kummer =", triples)
    print("PASS: basepoint-normalized known-point Kummer image H1 has order 8.")
    print("BOUNDARY: H0 and H0' have not been computed.")


if __name__ == "__main__":
    main()
