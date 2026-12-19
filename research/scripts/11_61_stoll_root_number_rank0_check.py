#!/usr/bin/env python3
"""Exact root-number and torsion checks for the two best rational Stoll models.

Curves:
  E0: y^2 = x^3 - 6369*x^2 - 101488750*x
  E1: y^2 = x^3 + 3687084*x^2 - 1050322204800*x

The local root-number cases use:
  - Kellock, Root numbers and parity phenomena, Theorem 2.3 and Corollary 2.4;
  - the Q_2 table in Appendix A.1 (Rizzo/Halberstadt).

This script verifies the invariant arithmetic, residue symbols, 2-adic table
conditions, global signs, good-prime point counts, and the E1 torsion bound.
It does NOT implement Tate's algorithm or prove the cited 2-converse theorem.
The reduction types are explicitly documented in the accompanying audit note.
No Magma or external CAS is used.
"""

from math import gcd


def invariants(a2, a4):
    b2 = 4 * a2
    b4 = 2 * a4
    b8 = -(a4 * a4)
    c4 = b2 * b2 - 24 * b4
    c6 = -(b2 ** 3) + 36 * b2 * b4
    delta = -(b2 * b2 * b8) - 8 * (b4 ** 3)
    return c4, c6, delta


def valuation(n, p):
    n = abs(int(n))
    if n == 0:
        return 10**9
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    z = pow(a, (p - 1) // 2, p)
    return 1 if z == 1 else -1


def ec_count(p, a2, a4):
    """#E(F_p) for y^2=x^3+a2*x^2+a4*x, including O."""
    count = 1
    for x in range(p):
        rhs = (x*x*x + a2*x*x + a4*x) % p
        if rhs == 0:
            count += 1
        elif legendre(rhs, p) == 1:
            count += 2
    return count


E0 = (-6369, -101488750)
E1 = (3687084, -1050322204800)

# Exact rational 2-torsion factorizations.
assert (E0[0] == -(13750 - 7381))
assert (E0[1] == -(13750 * 7381))
assert (E1[0] == 3952800 - 265716)
assert (E1[1] == -(265716 * 3952800))

c4_0, c6_0, delta_0 = invariants(*E0)
c4_1, c6_1, delta_1 = invariants(*E1)

# Check the factorizations used to identify all bad primes and valuations.
assert c4_0 == 5520486576
assert c6_0 == 202692573490176
assert delta_0 == 73586117516654361025000000
assert c4_1 == 267928880599296
assert c6_1 == -4323277270013927878656
assert delta_1 == 314111963726799037767302809284771840000

# Check odd-prime reduction types used below.
for p in (5, 17, 61, 113):
    assert valuation(c4_0, p) == 0  # multiplicative for E0.
assert valuation(delta_0, 11) == 8
assert valuation(c4_0, 11) == 2 and valuation(c6_0, 11) == 3
assert 3 * valuation(c4_0, 11) - valuation(delta_0, 11) < 0  # potentially multiplicative.

for p in (5, 11, 17, 113):
    assert valuation(c4_1, p) == 0  # multiplicative for E1.
assert valuation(delta_1, 61) == 6
assert valuation(c4_1, 61) == 2 and valuation(c6_1, 61) == 5  # I_0^*.

# E0 at 2: normalized Rizzo/Halberstadt triple (C_Delta,C6,C4)=(6,10,4).
assert E0[0] % 2 != 0  # minimal at 2.
c4p_0 = c4_0 // (2**4)
c6_7_0 = c6_0 // (2**7)
assert c4p_0 % 4 == 3
assert (c4p_0 - 4*c6_7_0) % 16 == 11
w2_0 = +1  # Appendix A.1 row (6, >=7, 4).

# E1 at 2: scale by 2 once; a2/4 is odd, so the model is minimal.
assert E1[0] % 4 == 0 and E1[1] % 16 == 0
assert (E1[0] // 4) % 2 == 1
# Normalized triple (C_Delta,C6,C4)=(10,6,4).
c6p_1 = c6_1 // (2**12)
assert c6p_1 % 4 == 1
w2_1 = +1  # Appendix A.1 row (10,6,4).

# Odd-prime local root numbers.
# Multiplicative: w_p=-1 iff -c6 is a square in F_p.
w0 = {2: w2_0, 3: +1}  # E0 has good reduction at 3.
for p in (5, 17, 61, 113):
    w0[p] = -legendre(-c6_0, p)
# E0 at 11 is additive potentially multiplicative: w_11=(-1/11).
w0[11] = legendre(-1, 11)
w0[float("inf")] = -1

# E1 at 3: scale x=3^2 X, y=3^3 Y to a minimal model.
assert E1[0] % 9 == 0 and E1[1] % 81 == 0
a2_3 = E1[0] // 9
a4_3 = E1[1] // 81
assert a2_3 == 409676
assert a4_3 == -12966940800
c4_3, c6_3, delta_3 = invariants(a2_3, a4_3)
assert valuation(delta_3, 3) == 4
assert valuation(c4_3, 3) == 0
assert legendre(-c6_3, 3) == -1  # nonsplit I_4, hence w_3=+1.
w1 = {2: w2_1, 3: -legendre(-c6_3, 3)}
for p in (5, 11, 17, 113):
    w1[p] = -legendre(-c6_1, p)
# E1 at 61 is additive potentially good of type I_0^*: w_61=(-1/61).
assert valuation(delta_1, 61) == 6
assert valuation(c4_1, 61) == 2
assert valuation(c6_1, 61) == 5
w1[61] = legendre(-1, 61)
w1[float("inf")] = -1

global_w0 = 1
for value in w0.values():
    global_w0 *= value
global_w1 = 1
for value in w1.values():
    global_w1 *= value

assert global_w0 == -1
assert global_w1 == +1

# Good-prime point counts for E1. These primes avoid its discriminant support.
good_primes = (7, 13, 19, 23, 29, 31)
counts = tuple(ec_count(p, *E1) for p in good_primes)
assert counts == (12, 16, 24, 24, 36, 28)

# For each torsion prime ell among the six, omit p=ell; the remaining gcd is 4.
for ell in good_primes:
    g = 0
    for p, n in zip(good_primes, counts):
        if p != ell:
            g = gcd(g, n)
    assert g == 4
assert gcd(*counts) == 4

print("E0: local root numbers", w0, "global", global_w0)
print("E1: local root numbers", w1, "global", global_w1)
print("E1 good-prime counts", dict(zip(good_primes, counts)))
print("E1 torsion order divides 4; its full rational 2-torsion gives torsion order 4.")
print("Conditional on the cited 2-converse and |Sel_2(E_i)| <= 8:")
print("  rank(E0/Q)=1; rank(E1/Q)=0.")
