#!/usr/bin/env python3
"""Exact local regression for M-147.

Checks the d_{++}-local valuation table used to identify h_{1,z}
with gcd(q_A, d_{++}). It does not test cuboid realizability, the
imported master-tuple crosswalk, or the Gaussian root divisibilities.
"""

def check():
    profiles = 0

    # Unequal signed-factor endpoint valuations alpha != gamma.
    # The local table allows z to be a unit or to have the full 2M exponent.
    for alpha in range(1, 41):
        for gamma in range(1, 41):
            if alpha == gamma:
                continue
            e = min(alpha, gamma)
            M = max(alpha, gamma)
            for c, r, s, h1z in ((0, 0, M, 0), (2 * M, M, 0, 0)):
                vA = r + s  # A = r*s, so v_p(A) = v_p(r) + v_p(s)
                qA = min(c, 2 * vA - c) if c <= 2 * vA else 0
                assert c == h1z + 2 * r
                assert min(c, e) == h1z + min(r, e)
                assert qA == h1z
                profiles += 1

    # Equal signed-factor endpoint valuations alpha = gamma = e.
    for e in range(1, 41):
        # beta < c: beta + c = 2e.
        for beta in range(e):
            c = 2 * e - beta
            r, s, h1z = e - beta, beta, beta
            vA = r + s
            qA = min(c, 2 * vA - c)
            assert c == h1z + 2 * r
            assert min(c, e) == h1z + min(r, e)
            assert qA == h1z
            profiles += 1

        # beta > c: c = e; beta can be larger.
        for beta in range(e + 1, 2 * e + 21):
            c = e
            r, s, h1z = 0, e, e
            vA = r + s
            qA = min(c, 2 * vA - c)
            assert c == h1z + 2 * r
            assert min(c, e) == h1z + min(r, e)
            assert qA == h1z
            profiles += 1

        # beta = c <= e.
        for c in range(e + 1):
            r, s, h1z = 0, e, c
            vA = r + s
            qA = min(c, 2 * vA - c)
            assert c == h1z + 2 * r
            assert min(c, e) == h1z + min(r, e)
            assert qA == h1z
            profiles += 1

    print("M-147 local valuation profiles passed: {}".format(profiles))
    print("Checks: z exponent transfer; gcd(z,d++) exponent; q_A++ = h_{1,z}.")
    print("Scope: transcription regression only, not proof of source tables or cuboid realizability.")

if __name__ == "__main__":
    check()
