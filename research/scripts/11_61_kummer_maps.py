#!/usr/bin/env python3
"""Exact Kummer maps and local images for the 11/61 genus-five curve.

Only the Python standard library is used.  The script:
  * constructs the ten conics Q_ij from the two-dimensional nullspace
    of the diagonal-quadric coefficient matrix;
  * constructs tangent-line Kummer functions on the five elliptic quotients;
  * computes the images of the two known rational sign-orbits;
  * proves by F_2 linear algebra that the P0-orbit image H1 has dimension 2
    and the P1-orbit is one additional H1-coset;
  * enumerates C(F_7) and C(F_19), verifies they are exactly the two known
    sign-orbits, and computes their local Kummer images.

This is an exact finite certificate for these statements.  It does not
compute the five 2-Selmer groups or the global set H0'.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

V = (0, 1, 1, 121, 3721)
W = (1, 0, 1, 3721, 121)
P0 = (0, 1, 1, 11, 61)
P1 = (1, 0, 1, 61, 11)
COL = tuple(zip(V, W))
MINORS = (-13831200, 3600, 3600, 121, -3721, 1, 3721, -121, 1, -1)
PRIME_BASIS = (-1, 2, 11, 17, 61, 113)

# For each i, three of the four conics Q_ij are used.  Two ratios relative
# to the first selected j give two independent Kummer coordinates.
SELECTED = {
    0: (2, 3, 4),
    1: (2, 3, 4),
    2: (0, 1, 3),
    3: (0, 1, 2),
    4: (0, 1, 2),
}

# For the global Kummer values, these rational line directions through
# the projection of P0 give tangent points away from both known orbits.
GLOBAL_DIRECTIONS = {
    (0, 1): (-2, 8, -2),
    (0, 2): (0, -8, 2),
    (0, 3): (-8, -4, -4),
    (0, 4): (-6, 5, -5),
    (1, 2): (-1, -6, -6),
    (1, 3): (-8, -8, -8),
    (1, 4): (-1, -6, -6),
    (2, 3): (-8, 0, -8),
    (2, 4): (-1, 0, -5),
    (3, 4): (-8, -8, 8),
}


def det2(x, y):
    return x[0] * y[1] - x[1] * y[0]


def conic_data(i, j):
    """Q_ij: sum c_k*u_k^2=0 on the three remaining coordinates."""
    ks = [k for k in range(5) if k not in (i, j)]
    c = {
        ks[0]: det2(COL[ks[1]], COL[ks[2]]),
        ks[1]: det2(COL[ks[2]], COL[ks[0]]),
        ks[2]: det2(COL[ks[0]], COL[ks[1]]),
    }
    assert sum(c[k] * V[k] for k in ks) == 0
    assert sum(c[k] * W[k] for k in ks) == 0
    assert all(c[k] != 0 for k in ks)
    return ks, c


def tangent_from_direction(i, j, direction):
    """Second intersection R of Q_ij with the line P0+lambda*direction."""
    ks, c = conic_data(i, j)
    p = P0
    den = sum(c[k] * direction[r] ** 2 for r, k in enumerate(ks))
    num = sum(c[k] * p[k] * direction[r] for r, k in enumerate(ks))
    assert den != 0 and num != 0
    lam = F(-2 * num, den)
    R = {k: F(p[k]) + lam * direction[r] for r, k in enumerate(ks)}
    assert sum(c[k] * R[k] ** 2 for k in ks) == 0
    ell = {k: F(c[k]) * R[k] for k in ks}
    assert sum(ell[k] * R[k] for k in ks) == 0
    return ks, c, R, ell


def factor_parity(n):
    n = abs(int(n))
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) ^ 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) ^ 1
    return {p: e for p, e in out.items() if e}


def squareclass(q):
    q = F(q)
    assert q != 0
    fac = factor_parity(q.numerator)
    for p, e in factor_parity(q.denominator).items():
        fac[p] = fac.get(p, 0) ^ e
    fac = {p: e for p, e in fac.items() if e}
    d = 1
    for p in fac:
        d *= p
    return -d if q < 0 else d


def sign_orbit(P):
    nz = [i for i, x in enumerate(P) if x != 0]
    fixed = nz[0]
    out = []
    for signs in product((1, -1), repeat=len(nz) - 1):
        s = {fixed: 1}
        s.update({i: e for i, e in zip(nz[1:], signs)})
        out.append(tuple(P[k] * s.get(k, 1) for k in range(5)))
    assert len(out) == 8
    return out


O0 = sign_orbit(P0)
O1 = sign_orbit(P1)


def ell_value(pair, P, tangents):
    ks, _c, _R, ell = tangents[tuple(sorted(pair))]
    return sum(ell[k] * P[k] for k in ks)


def kummer_triple(i, P, tangents):
    """Three Kummer squareclasses, one for each nonzero point of E_i[2]."""
    js = [j for j in range(5) if j != i]
    j0 = js[0]
    base0 = ell_value((i, j0), P0, tangents)
    out = []
    for j in js[1:]:
        numerator = ell_value((i, j), P, tangents) * base0
        denominator = ell_value((i, j0), P, tangents) * ell_value((i, j), P0, tangents)
        assert numerator != 0 and denominator != 0
        out.append(squareclass(F(numerator, denominator)))
    assert len(out) == 3
    assert squareclass(F(out[0] * out[1])) == out[2]
    return tuple(out)


def global_tangents():
    return {
        pair: tangent_from_direction(*pair, direction)
        for pair, direction in GLOBAL_DIRECTIONS.items()
    }


GLOBAL_TANGENTS = global_tangents()


def global_vector(P):
    # Two independent squareclasses for each of the five elliptic quotients.
    return tuple(kummer_triple(i, P, GLOBAL_TANGENTS)[:2] for i in range(5))


def encode_squareclass(d):
    fac = factor_parity(abs(d))
    assert set(fac).issubset(set(PRIME_BASIS[1:])), (d, fac)
    bits = 0
    for j, p in enumerate(PRIME_BASIS):
        bit = int(d < 0) if p == -1 else fac.get(p, 0)
        bits |= bit << j
    return bits


def encode_global_vector(P):
    out = 0
    pos = 0
    for pair in global_vector(P):
        for d in pair:
            sc = encode_squareclass(d)
            for j in range(len(PRIME_BASIS)):
                out |= ((sc >> j) & 1) << pos
                pos += 1
    assert pos == 10 * len(PRIME_BASIS)
    return out


def rank_masks(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def in_span(value, generators):
    pivots = {}
    for g in generators:
        x = g
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    x = value
    while x:
        p = x.bit_length() - 1
        if p not in pivots:
            return False
        x ^= pivots[p]
    return True


def verify_global_kummer():
    for P in O0 + O1:
        for i in range(5):
            kummer_triple(i, P, GLOBAL_TANGENTS)

    flip_M = list(P0)
    flip_M[3] *= -1
    flip_N = list(P0)
    flip_N[4] *= -1
    gM = encode_global_vector(tuple(flip_M))
    gN = encode_global_vector(tuple(flip_N))
    assert rank_masks((gM, gN)) == 2
    H1 = {0, gM, gN, gM ^ gN}
    image0 = {encode_global_vector(P) for P in O0}
    image1 = {encode_global_vector(P) for P in O1}
    assert image0 == H1
    assert len(image1) == 4
    v1 = encode_global_vector(P1)
    assert v1 not in H1
    assert all((encode_global_vector(P) ^ v1) in H1 for P in O1)
    assert rank_masks(tuple(image0 | image1)) == 3
    return gM, gN, v1


def roots_mod(n, p):
    return [x for x in range(p) if (x * x - n) % p == 0]


def points_mod_p(p):
    """Enumerate C(F_p) using [a:b] in P^1(F_p), not P^4 brute force."""
    pts = set()
    for t in range(p):
        values = (
            (1 + t * t) % p,
            (3721 + 121 * t * t) % p,
            (121 + 3721 * t * t) % p,
        )
        rr = [roots_mod(v, p) for v in values]
        if all(rr):
            for H, M, N in product(*rr):
                pts.add((1, t, H, M, N))
    rr = [roots_mod(1, p), roots_mod(121, p), roots_mod(3721, p)]
    if all(rr):
        for H, M, N in product(*rr):
            pts.add((0, 1, H, M, N))
    return pts


def projective_normalize(values, p):
    vals = [x % p for x in values]
    first = next((x for x in vals if x), None)
    assert first is not None
    inv = pow(first, -1, p)
    return tuple(x * inv % p for x in vals)


def normalize_coefficients(c):
    den = 1
    for x in c.values():
        den = lcm(den, F(x).denominator)
    ints = {k: int(F(x) * den) for k, x in c.items()}
    g = 0
    for x in ints.values():
        g = gcd(g, abs(x))
    return {k: x // g for k, x in ints.items()}


def mod_fraction(q, p):
    q = F(q)
    if q.denominator % p == 0:
        return None
    return (q.numerator % p) * pow(q.denominator % p, -1, p) % p


def choose_local_tangent(i, j, p, pts):
    """Find a rational tangent point whose line avoids every C(F_p) point."""
    ks, c0 = conic_data(i, j)
    c = normalize_coefficients(c0)
    projected = {
        projective_normalize([P[k] for k in ks], p)
        for P in pts
    }
    for direction in product(range(-12, 13), repeat=3):
        if direction == (0, 0, 0):
            continue
        den = sum(c[k] * direction[r] ** 2 for r, k in enumerate(ks))
        num = sum(c[k] * P0[k] * direction[r] for r, k in enumerate(ks))
        if den == 0 or num == 0:
            continue
        lam = F(-2 * num, den)
        R = {k: F(P0[k]) + lam * direction[r] for r, k in enumerate(ks)}
        rmod = [mod_fraction(R[k], p) for k in ks]
        if any(x is None for x in rmod) or not any(rmod):
            continue
        if projective_normalize(rmod, p) in projected:
            continue
        ell = {k: F(c[k]) * R[k] for k in ks}
        if any(mod_fraction(x, p) is None for x in list(R.values()) + list(ell.values())):
            continue
        good = True
        for P in pts:
            value = sum(ell[k] * P[k] for k in ks)
            if mod_fraction(value, p) in (None, 0):
                good = False
                break
        if good:
            return ks, c, R, ell
    raise AssertionError(("no local tangent found", i, j, p))


def legendre(a, p):
    a %= p
    assert a != 0
    z = pow(a, (p - 1) // 2, p)
    assert z in (1, p - 1)
    return 1 if z == 1 else -1


def local_kummer_vector(P, p, tangents):
    out = []
    for i in range(5):
        js = list(SELECTED[i])
        j0 = js[0]

        def ev(j, Q):
            ks, _c, _R, ell = tangents[tuple(sorted((i, j)))]
            return mod_fraction(sum(ell[k] * Q[k] for k in ks), p)

        base0 = ev(j0, P0)
        assert base0 not in (None, 0)
        for j in js[1:]:
            fP = ev(j, P)
            f0 = ev(j, P0)
            gP = ev(j0, P)
            assert None not in (fP, f0, gP) and fP and f0 and gP
            value = fP * base0 * pow((gP * f0) % p, -1, p) % p
            out.append(legendre(value, p))
    assert len(out) == 10
    return sum((1 if x == -1 else 0) << j for j, x in enumerate(out))


def verify_local_prime(p):
    assert all(m % p for m in MINORS), ("not good reduction", p)
    pts = points_mod_p(p)
    assert len(pts) == 16, (p, len(pts))
    orbit_reductions = {
        projective_normalize(P, p) for P in O0 + O1
    }
    assert pts == orbit_reductions, ("finite points not exhausted by known orbits", p)

    local_tangents = {}
    for i, js in SELECTED.items():
        for j in js:
            pair = tuple(sorted((i, j)))
            if pair not in local_tangents:
                local_tangents[pair] = choose_local_tangent(i, j, p, pts)

    image = {local_kummer_vector(P, p, local_tangents) for P in pts}
    image0 = {
        local_kummer_vector(projective_normalize(P, p), p, local_tangents)
        for P in O0
    }
    image1 = {
        local_kummer_vector(projective_normalize(P, p), p, local_tangents)
        for P in O1
    }
    assert len(image0) == 4 and len(image1) == 4
    assert len(image) == 8 and image == image0 | image1
    base1 = local_kummer_vector(projective_normalize(P1, p), p, local_tangents)
    assert all((x ^ base1) in image0 for x in image1)
    assert base1 not in image0
    assert rank_masks(tuple(image0)) == 2
    return len(pts), len(image), len(image0), len(image1)


def main():
    verify_global_kummer()
    print("Global Kummer maps: PASS")
    print("  H1=<flip_M,flip_N> has F2-dimension 2.")
    print("  P0 orbit image is exactly H1 (4 classes).")
    print("  P1 orbit image is one distinct H1-coset (4 classes).")
    print("  Combined known-orbit image has 8 classes and F2-rank 3.")
    print("  P1 Kummer triples by quotient:")
    for i in range(5):
        print("   E", i, kummer_triple(i, P1, GLOBAL_TANGENTS))

    for p in (7, 19):
        npts, nimage, n0, n1 = verify_local_prime(p)
        print(f"F_{p}: #C(F_p)={npts}; local Kummer image={nimage} "
              f"({n0}+{n1} from the two known orbits).")
    print("All exact Kummer and finite-field assertions passed.")
    print("No global H0/H0' or rational-point classification is claimed.")


if __name__ == "__main__":
    main()
