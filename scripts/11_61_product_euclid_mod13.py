#!/usr/bin/env python3
"""Exact F_13 audit of the coupled 11/61 product-Euclid system.

The search is exhaustive over r,s,m,n,u,v in F_13, with (r,s)!=(0,0),
for each d in {1,5} and g0 in {1,11,61,671}. It checks only necessary
congruences, so any forced divisibility conclusion applies to every global
integer solution. It is not a global nonexistence proof.
"""
from collections import Counter, defaultdict

P = 13
D_VALUES = (1, 5)
G0_VALUES = (1, 11, 61, 671)


def modinv(x):
    x %= P
    if x == 0:
        raise ZeroDivisionError("denominator divisible by 13")
    return pow(x, -1, P)


pairs = []
mn_by_sum_diff = defaultdict(list)
uv_by_diff_prod_sum = defaultdict(list)
for x in range(P):
    for y in range(P):
        xx = x*x % P
        yy = y*y % P
        total = (xx + yy) % P
        difference = (xx - yy) % P
        product2 = (2*x*y) % P
        pairs.append((x, y, total, difference, product2))
        mn_by_sum_diff[(total, difference)].append((x, y))
        uv_by_diff_prod_sum[(difference, product2, total)].append((x, y))


def audit_branch(d, g0):
    invd = modinv(d)
    invd2 = modinv(d*d)
    invg = modinv(g0)
    patterns = Counter()
    examples = {}
    total_tuples = 0

    for r in range(P):
        for s in range(P):
            if r == 0 and s == 0:
                continue
            a = (2*r*s) % P
            b = (r*r - s*s) % P
            H = (r*r + s*s) % P
            h = (H*invd) % P

            # Exact reductions of the five coupled equations:
            # u^2-v^2 = 671 h^2/g0
            # 2uv = 3600 ab/(d^2 g0)
            # u^2+v^2 = mn/g0
            # m^2+n^2 = 3842 h^2
            # m^2-n^2 = 3600(a^2-b^2)/d^2
            rhs_uv_diff = (671*h*h*invg) % P
            rhs_uv_prod = (3600*a*b*invd2*invg) % P
            rhs_mn_sum = (3842*h*h) % P
            rhs_mn_diff = (3600*invd2*(a*a-b*b)) % P

            for m, n in mn_by_sum_diff.get((rhs_mn_sum, rhs_mn_diff), ()):
                target_uv_sum = (m*n*invg) % P
                for u, v in uv_by_diff_prod_sum.get(
                    (rhs_uv_diff, rhs_uv_prod, target_uv_sum), ()
                ):
                    total_tuples += 1
                    pattern = (
                        "H0" if H == 0 else "H*",
                        "a0" if a == 0 else "a*",
                        "b0" if b == 0 else "b*",
                    )
                    patterns[pattern] += 1
                    examples.setdefault(pattern, (r, s, a, b, H, h, m, n, u, v))

    return total_tuples, patterns, examples


def main():
    for d in D_VALUES:
        for g0 in G0_VALUES:
            total, patterns, examples = audit_branch(d, g0)
            if g0 in (1, 61):
                expected = {("H0", "a*", "b*"): 192}
            else:
                expected = {
                    ("H*", "a0", "b*"): 192,
                    ("H*", "a*", "b0"): 192,
                }
            assert dict(patterns) == expected, (d, g0, total, patterns, examples)
            assert total == sum(expected.values())
            print(f"d={d:>1}, g0={g0:>3}: {total} tuples; {dict(patterns)}")

    # The maximal-gcd survivor (r,s)=(2856,2185) has g0=671 and
    # a,b,H all nonzero modulo 13, contrary to the forced g0=671 pattern.
    r, s = 2856, 2185
    a = 2*r*s
    b = r*r-s*s
    H = r*r+s*s
    assert a % 13 == 5 and b % 13 == 2 and H % 13 == 4
    assert 671 % 13 == 8
    print("PASS: the (2856,2185) maximal-gcd survivor is excluded by the coupled mod-13 condition.")
    print("Conclusion: g0 square mod 13 (1 or 61) forces 13|H and 13∤ab;")
    print("            g0 nonsquare mod 13 (11 or 671) forces 13|ab and 13∤H.")
    print("Boundary: this is a necessary local condition, not a global contradiction.")


if __name__ == "__main__":
    main()
