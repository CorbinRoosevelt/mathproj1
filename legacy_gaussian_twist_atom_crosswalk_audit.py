"""Finite exact audit for M-95's Gaussian twist/atom formula.

The proof is the hand argument in LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md.
This audit enumerates pairs of primitive Pythagorean triples sharing G and checks
the exact Gaussian-square identity in both 2-adic orientations. It is not a cuboid search.
"""
from math import gcd


def primitive_triples(limit):
    out = []
    for m in range(2, limit + 1):
        for n in range(1, m):
            if gcd(m, n) == 1 and (m - n) % 2 == 1:
                odd, even, hyp = m*m - n*n, 2*m*n, m*m + n*n
                out.append((odd, even, hyp, m, n))
    return out


def audit(limit=12):
    triples = primitive_triples(limit)
    checked = 0
    orientations = {0: 0, 1: 0}
    for odd_a, even_g, hyp_d, ma, na in triples:
        # First triangle is (A/q_A, G/q_A, D/q_A).
        for odd_b, even_c, hyp_g, mb, nb in triples:
            # The second triangle may put its odd leg in either B/e or C/e.
            for b, c in ((odd_b, even_c), (even_c, odd_b)):
                q_a, e = hyp_g, even_g
                if gcd(q_a, e) != 1:
                    continue
                A, G, D = q_a*odd_a, q_a*even_g, q_a*hyp_d
                B, C = e*b, e*c
                assert G == e*hyp_g
                assert D*D == A*A + G*G
                assert G*G == B*B + C*C
                assert gcd(A, D) == gcd(A, G) == q_a
                assert gcd(B, C) == e
                r = na
                assert D - A == 2*q_a*r*r

                if b % 2:  # B/e odd: b+ic=(m+ni)^2
                    c1 = 2*e*q_a
                    root_re, root_im = mb, nb
                    orientations[0] += 1
                else:       # B/e even: b+ic=i(m-ni)^2
                    c1 = e*q_a
                    root_re, root_im = mb + nb, mb - nb
                    orientations[1] += 1

                # Verify (B+iC)/((D-A)c1) = ((root_re+i root_im)/(2 q_A r))^2.
                den = 2*q_a*r
                square_re = root_re*root_re - root_im*root_im
                square_im = 2*root_re*root_im
                assert B*den*den == square_re*(D-A)*c1
                assert C*den*den == square_im*(D-A)*c1
                checked += 1
    return checked, orientations


if __name__ == "__main__":
    n, orient = audit()
    assert n > 0 and all(orient.values())
    print("M-95 finite identity audit: PASS")
    print("independent primitive-triangle pairs checked:", n)
    print("B/e odd and B/e even orientations:", orient)
    print("This is a bounded consistency audit, not a perfect-cuboid search.")
