#!/usr/bin/env python3
"""Stoll-style 11/61 Selmer-superset and local-image sieve.

This script deliberately computes over-approximations, not exact
2-Selmer groups. Every rational Kummer class is included in the candidate
sets because the support and p-adic congruence tests are necessary
conditions. The product of the five quotient candidate sets is then cut
down by exact local Kummer images at 7, 19, and 23.

Only the Python standard library is used.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "kummer_maps", HERE / "11_61_kummer_maps.py"
)
KM = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(KM)

ROOTS = {
    "E0": (0, 435600, -13395600),
    "E2": (0, -3721**2, -121**2),
    "E3": (0, -121, -3721),
}
QUOTIENT_CURVES = ("E0", "E0", "E2", "E3", "E3")
EXPECTED_PERMUTATIONS = (
    (2, 1, 0),
    (2, 0, 1),
    (0, 1, 2),
    (0, 2, 1),
    (0, 1, 2),
)
EXPONENTS = {2: 8, 3: 4, 5: 4, 11: 4, 17: 3, 61: 3, 113: 3}


def prime_factors(n):
    n = abs(int(n))
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.append(n)
    return out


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


def squarefree_part(n):
    n = int(n)
    d = 1
    for p in factor_parity(n):
        d *= p
    return -d if n < 0 else d


def signed_squarefree_divisors(n):
    ps = prime_factors(n)
    out = []
    for mask in range(1 << len(ps)):
        d = 1
        for i, p in enumerate(ps):
            if (mask >> i) & 1:
                d *= p
        out.extend((d, -d))
    return sorted(set(out))


def candidate_triples(roots):
    """All supported triples (d1,d2,d3) with square product."""
    g = [
        (roots[i] - roots[(i + 1) % 3]) *
        (roots[i] - roots[(i + 2) % 3])
        for i in range(3)
    ]
    allowed = [set(signed_squarefree_divisors(x)) for x in g]
    out = []
    for d1 in allowed[0]:
        for d2 in allowed[1]:
            d3 = squarefree_part(d1 * d2)
            if d3 in allowed[2]:
                out.append((d1, d2, d3))
    return g, sorted(set(out))


def unit_is_square_mod_power(u, p, exponent):
    if exponent <= 0:
        return True
    modulus = p ** exponent
    u %= modulus
    if u % p == 0:
        return False
    if p == 2:
        if exponent == 1:
            return True
        if exponent == 2:
            return u % 4 == 1
        return u % 8 == 1
    return pow(u % p, (p - 1) // 2, p) == 1


def twisted_square_mod(n, d, p, exponent):
    """Whether n == d*z^2 mod p^exponent for some z."""
    modulus = p ** exponent
    n %= modulus
    if n == 0:
        return True
    valuation = 0
    unit = n
    while unit % p == 0:
        valuation += 1
        unit //= p
    dvaluation = 1 if d % p == 0 else 0
    if valuation < dvaluation or (valuation - dvaluation) % 2:
        return False
    remaining = exponent - valuation
    dunit = d // (p ** dvaluation)
    mod2 = p ** remaining
    ratio = (unit * pow(dunit % mod2, -1, mod2)) % mod2
    return unit_is_square_mod_power(ratio, p, remaining)


def covering_has_point_mod_power(d1, d2, d3, delta12, delta13, p, exponent):
    r"""Necessary local test for
       d1*z1^2-d2*z2^2=delta12*z0^2,
       d1*z1^2-d3*z3^2=delta13*z0^2.
    A primitive solution must have (z0,z1) primitive: if p divides both,
    the two equations force p|z2,z3 as well. The two P^1 charts below
    exhaust primitive pairs modulo p^exponent.
    """
    modulus = p ** exponent
    # Chart z0=1, z1=t.
    for t in range(modulus):
        t2 = t * t % modulus
        n2 = (d1 * t2 - delta12) % modulus
        n3 = (d1 * t2 - delta13) % modulus
        if twisted_square_mod(n2, d2, p, exponent) and \
           twisted_square_mod(n3, d3, p, exponent):
            return True
    # Chart z1=1, z0=p*s.
    for s in range(p ** (exponent - 1)):
        z0 = p * s
        z02 = z0 * z0 % modulus
        n2 = (d1 - delta12 * z02) % modulus
        n3 = (d1 - delta13 * z02) % modulus
        if twisted_square_mod(n2, d2, p, exponent) and \
           twisted_square_mod(n3, d3, p, exponent):
            return True
    return False


def selmer_superset(name):
    roots = ROOTS[name]
    g, candidates = candidate_triples(roots)
    primes = sorted(set().union(*(set(prime_factors(x)) for x in g)))
    survivors = []
    for d1, d2, d3 in candidates:
        if all(
            covering_has_point_mod_power(
                d1, d2, d3, roots[1] - roots[0], roots[2] - roots[0],
                p, EXPONENTS[p]
            )
            for p in primes
        ):
            survivors.append((d1, d2, d3))
    return g, candidates, set(survivors), primes


def multiply_triples(x, y):
    return tuple(squarefree_part(a * b) for a, b in zip(x, y))


def verify_group_closure(values):
    S = set(values)
    for x in S:
        for y in S:
            assert multiply_triples(x, y) in S
    assert (1, 1, 1) in S


def selected_global_tangents():
    pairs = sorted({
        tuple(sorted((i, j)))
        for i, js in KM.SELECTED.items()
        for j in js
    })
    return {
        pair: KM.tangent_from_direction(*pair, KM.GLOBAL_DIRECTIONS[pair])
        for pair in pairs
    }


GLOBAL_TANGENTS_SELECTED = selected_global_tangents()


def selected_kummer_triple(i, P):
    js = list(KM.SELECTED[i])
    j0 = js[0]
    base0 = KM.ell_value((i, j0), KM.P0, GLOBAL_TANGENTS_SELECTED)
    vals = []
    for j in js[1:]:
        numerator = KM.ell_value((i, j), P, GLOBAL_TANGENTS_SELECTED) * base0
        denominator = (
            KM.ell_value((i, j0), P, GLOBAL_TANGENTS_SELECTED) *
            KM.ell_value((i, j), KM.P0, GLOBAL_TANGENTS_SELECTED)
        )
        vals.append(KM.squareclass(F(numerator, denominator)))
    vals.append(KM.squareclass(F(vals[0] * vals[1])))
    return tuple(vals)


def valid_coordinate_permutation(i, candidate_set):
    known = [
        selected_kummer_triple(i, P)
        for P in KM.O0 + KM.O1
    ]
    valid = []
    for perm in permutations(range(3)):
        if all(tuple(t[j] for j in perm) in candidate_set for t in known):
            valid.append(tuple(perm))
    assert len(valid) == 1, (i, valid)
    return valid[0]


def transform_to_selected_basis(candidate_set, perm):
    # Standard triple s satisfies s[k]=t[perm[k]], where t is in the
    # tangent-function basis.  Thus t[j]=s[perm^{-1}(j)].
    inverse = [perm.index(j) for j in range(3)]
    return {
        tuple(s[inverse[j]] for j in range(3))
        for s in candidate_set
    }


def compute_local_image(p):
    assert all(m % p for m in KM.MINORS)
    pts = KM.points_mod_p(p)
    tangents = {}
    for i, js in KM.SELECTED.items():
        for j in js:
            pair = tuple(sorted((i, j)))
            if pair not in tangents:
                tangents[pair] = KM.choose_local_tangent(i, j, p, pts)
    image = {
        KM.local_kummer_vector(P, p, tangents)
        for P in pts
    }
    return pts, image


def legendre_bit(d, p):
    value = pow(int(d) % p, (p - 1) // 2, p)
    assert value in (1, p - 1)
    return 0 if value == 1 else 1


def main():
    candidate_sets = {}
    for name in ("E0", "E2", "E3"):
        _g, candidates, survivors, primes = selmer_superset(name)
        expected = {"E0": 16, "E2": 32, "E3": 8}[name]
        assert len(survivors) == expected, (name, len(survivors))
        verify_group_closure(survivors)
        candidate_sets[name] = survivors
        print(f"{name}: {len(candidates)} supported triples -> "
              f"{len(survivors)} congruence survivors at {primes}")
    print("These are certified supersets of the corresponding 2-Selmer groups,")
    print("not asserted to be the exact 2-Selmer groups.")

    perms = []
    selected_sets = []
    for i, name in enumerate(QUOTIENT_CURVES):
        perm = valid_coordinate_permutation(i, candidate_sets[name])
        assert perm == EXPECTED_PERMUTATIONS[i], (i, perm)
        perms.append(perm)
        selected_sets.append(
            transform_to_selected_basis(candidate_sets[name], perm)
        )
    assert [len(S) for S in selected_sets] == [16, 16, 32, 8, 8]
    print("Unique Kummer-coordinate permutations:", perms)

    product_size = 1
    for S in selected_sets:
        product_size *= len(S)
    assert product_size == 524288
    print("Product candidate set size:", product_size)

    local_images = {}
    for p, expected_size in ((7, 8), (19, 8), (23, 12)):
        pts, image = compute_local_image(p)
        assert len(image) == expected_size, (p, len(pts), len(image))
        local_images[p] = image
        print(f"F_{p}: #C(F_p)={len(pts)}, local Kummer image={len(image)}")

    candidate_data = []
    for S in selected_sets:
        candidate_data.append([
            (triple, {p: (
                legendre_bit(triple[0], p) |
                (legendre_bit(triple[1], p) << 1)
            ) for p in (7, 19, 23)})
            for triple in S
        ])

    survivors = list(product(*candidate_data))
    assert len(survivors) == product_size
    stage_counts = []
    for p in (7, 19, 23):
        kept = []
        for combo in survivors:
            mask = 0
            for i, (_triple, chunks) in enumerate(combo):
                mask |= chunks[p] << (2 * i)
            if mask in local_images[p]:
                kept.append(combo)
        survivors = kept
        stage_counts.append(len(survivors))
    assert stage_counts == [4096, 32, 8], stage_counts

    surviving_triples = {
        tuple(item[0] for item in combo)
        for combo in survivors
    }
    known_triples = {
        tuple(selected_kummer_triple(i, P) for i in range(5))
        for P in KM.O0 + KM.O1
    }
    assert len(known_triples) == 8
    assert surviving_triples == known_triples

    print("Local intersection sizes after p=7,19,23:", stage_counts)
    print("The final eight product Kummer classes are exactly the")
    print("images of the two known eight-point sign-orbits.")
    print("Therefore every rational point of C has one of these eight")
    print("Kummer images. The fibres over those images remain to be analyzed.")


if __name__ == "__main__":
    main()
