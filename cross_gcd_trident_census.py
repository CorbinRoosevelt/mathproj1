#!/usr/bin/env python3
"""Exact census of the cross-gcd trident for primitive Euler bricks.

Enumerates every primitive Euler brick with odd edge A <= MAX_ODD_EDGE.
There is no bound on the even edges: all Pythagorean triples with odd leg A
are generated from the factorization A = d (m^2 - n^2).
"""
from math import gcd, isqrt

MAX_ODD_EDGE = 100_000


def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def triples_on_odd_leg(A):
    """Return all (even_leg, hypotenuse) pairs for right triangles on odd leg A."""
    out = set()
    for scale in divisors(A):
        odd_primitive_leg = A // scale
        # m^2 - n^2 = (m-n)(m+n) = odd_primitive_leg.
        for r in divisors(odd_primitive_leg):
            s = odd_primitive_leg // r
            if r >= s:
                continue
            m, n = (r + s) // 2, (s - r) // 2
            if m <= n or gcd(m, n) != 1:
                continue
            even_leg = scale * 2 * m * n
            hypotenuse = scale * (m * m + n * n)
            out.add((even_leg, hypotenuse))
    return sorted(out)


def v_p(n, p):
    """Exact p-adic valuation of a positive integer."""
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def prime_factors(n):
    """Distinct prime factors, by exact trial division."""
    factors = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.add(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.add(n)
    return factors


def enumerate_primitive_euler_bricks(max_odd_edge):
    bricks = set()
    for A in range(3, max_odd_edge + 1, 2):
        choices = triples_on_odd_leg(A)
        for i, (B, E) in enumerate(choices):
            for C, F in choices[i + 1:]:
                if B == C or gcd(A, gcd(B, C)) != 1:
                    continue
                G2 = B * B + C * C
                G = isqrt(G2)
                if G * G != G2:
                    continue
                if B < C:
                    bricks.add((A, B, C, E, F, G))
                else:
                    bricks.add((A, C, B, F, E, G))
    return sorted(bricks)


def main():
    bricks = enumerate_primitive_euler_bricks(MAX_ODD_EDGE)
    qx_nontrivial = qy_nontrivial = qz_nontrivial = 0
    any_nontrivial = 0
    max_q = 1
    examples = {}
    five_atom_counts = {}
    h5_support_counts = {}
    h5_valuation_counts = {}

    for A, B, C, E, F, G in bricks:
        # The three opposite-edge/face-diagonal cross-gcds.
        qx = gcd(A, G)
        qy = gcd(B, F)
        qz = gcd(C, E)

        # Peschmann's master-tuple edge gcds:
        # u = gcd(A,C), v = gcd(A,B), A = g*u*v.
        u, v, e = gcd(A, C), gcd(A, B), gcd(B, C)
        assert gcd(u, v) == 1
        assert A % (u * v) == 0
        g = A // (u * v)

        # The six Beauville gcd atoms are pairwise coprime.
        atoms = (u, v, e, qx, qy, qz)
        assert all(gcd(atoms[i], atoms[j]) == 1
                   for i in range(len(atoms)) for j in range(i + 1, len(atoms)))
        assert gcd(e, g) == 1

        # Exact trident assertions.
        assert gcd(qx, qy) == gcd(qx, qz) == gcd(qy, qz) == 1
        assert g % qx == 0
        assert gcd(g, qy) == gcd(g, qz) == 1
        for p in prime_factors(qx) | prime_factors(qy) | prime_factors(qz):
            assert p % 4 == 1

        # The six atoms contain 5 in exactly one place for every Euler brick:
        # if one edge is 5-divisible, either a second edge is (edge-edge atom),
        # or the opposite face diagonal is (edge/opposite-diagonal atom).
        atom_names = ("u", "v", "e", "qX", "qY", "qZ")
        atom_values = (u, v, e, qx, qy, qz)
        five_atoms = [name for name, value in zip(atom_names, atom_values)
                      if value % 5 == 0]
        assert len(five_atoms) == 1
        five_atom = five_atoms[0]
        five_atom_counts[five_atom] = five_atom_counts.get(five_atom, 0) + 1

        # E1 normalization gcds are (g*qX, g*qY, g*qZ). Their 5-adic
        # valuation signature has only four possible supports.
        h = (g * qx, g * qy, g * qz)
        hv = tuple(v_p(value, 5) for value in h)
        support = tuple(value > 0 for value in hv)
        h5_support_counts[support] = h5_support_counts.get(support, 0) + 1
        h5_valuation_counts[hv] = h5_valuation_counts.get(hv, 0) + 1
        if five_atom == "qX":
            assert hv[0] > hv[1] == hv[2] > 0
        elif five_atom == "qY":
            assert hv[1] > 0 and hv[0] == hv[2] == 0
        elif five_atom == "qZ":
            assert hv[2] > 0 and hv[0] == hv[1] == 0
        else:
            assert hv[0] == hv[1] == hv[2]
        assert support in ((False, False, False),
                           (False, True, False),
                           (False, False, True),
                           (True, True, True))

        # Product-only complementary-divisor identities for the two known faces.
        x, y = E - B, F - C
        assert A * A % x == 0 and A * A % y == 0
        assert gcd(x, (A * A) // x) == v
        assert gcd(y, (A * A) // y) == u

        qx_nontrivial += qx > 1
        qy_nontrivial += qy > 1
        qz_nontrivial += qz > 1
        any_nontrivial += max(qx, qy, qz) > 1
        max_q = max(max_q, qx, qy, qz)

        for name, q in (("qX", qx), ("qY", qy), ("qZ", qz)):
            if q > 1 and name not in examples:
                examples[name] = (A, B, C, q, g)

    print(f"primitive Euler bricks enumerated: {len(bricks)}")
    print(f"odd edge bound: A <= {MAX_ODD_EDGE}; even edges unbounded")
    print(f"nontrivial qX/qY/qZ: {qx_nontrivial}/{qy_nontrivial}/{qz_nontrivial}")
    print(f"bricks with at least one nontrivial q: {any_nontrivial}")
    print(f"largest q observed: {max_q}")
    print("first examples by orientation:")
    for name in ("qX", "qY", "qZ"):
        print(f"  {name}: {examples.get(name)}")
    print("5-divisible atom counts:", five_atom_counts)
    print("E1 gcd 5-support counts:", h5_support_counts)
    print("E1 gcd 5-valuation signatures:", h5_valuation_counts)
    print("PASS: unique 5-atom and the four allowed E1 gcd 5-adic signatures.")
    print("PASS: six-factor pairwise coprimality, trident prime classes, qX|g,")
    print("      qY,qZ coprime to g, and both product-only complementary-gcd identities.")


if __name__ == "__main__":
    main()
