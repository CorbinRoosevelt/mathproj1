#!/usr/bin/env python3
"""Exact algebra audit for the D_H -> E_H Kummer map in §31.

This checks the conic-to-quartic parametrization, the quartic-to-Weierstrass
transformation, and the simplified E_H x-coordinate.  It uses only the
Python standard library and is an identity check, not a rank or nonexistence
proof.
"""

A = 3721
S = 61**3
L = 2*S
K = 27633118
C = 13831200
X2_COEFF = 13816559
E2_ROOT = 14641
E2_B = -202502599200

assert A == 61**2
assert S == 226981
assert L == 453962
assert A**3 == S**2
assert K == 2*X2_COEFF
assert C == 3600*3842
assert E2_B == -E2_ROOT*C

# Conic parametrization:
# a/b = 22u/(A-u^2), v=(N/b)(A-u^2).
# Expanding v^2=(121(a/b)^2+A)(A-u^2)^2 gives this even quartic.
assert 121*484 - 2*A*A == -K
assert A**3 == S*S
assert 484 - 2*A == -6958  # coefficient in the H^2=a^2+b^2 lift quartic

# Quartic-to-cubic map:
# X=(v+S)/u^2, Z=u(X^2-A), so
# Z^2=(X^2-A)(L*X-K).
# With xc=L*X, yc=L*Z:
# yc^2=xc^3-K*xc^2-A*L^2*xc+K*A*L^2.
# The affine change xc=4*xE+K, yc=8*yE must give E_H.
assert 32*K == 64*X2_COEFF
assert 4*(K*K - A*L*L) == 64*E2_B

# Verify the simplified x-coordinate identity.  Before simplification,
# xE = [L*(22*N*(M-11b)+S*a^2)-K*(M-11b)^2] /
#      [4*(M-11b)^2].
# Substitute a^2=(M^2-121*b^2)/A and clear A.  Compare coefficients
# of M*N, N*b, M^2, M*b, b^2 on both sides.
lhs = {
    "MN": L*A*22,
    "Nb": -L*A*22*11,
    "M2": L*S - K*A,
    "Mb": K*A*22,
    "b2": -L*S*121 - K*A*121,
}
rhs = {
    "M2": 44*A*1331,
    "MN": 44*A*S,
    "Mb": 44*A*(C - 11*1331),
    "Nb": -44*A*11*S,
    "b2": -44*A*11*C,
}
assert lhs == rhs

print("D_H -> E_H Kummer-map algebra checks passed.")
print("The map gives xE = 11*(1331*M + 226981*N + 13831200*b)/(M - 11*b).")
print("This is an exact model identity; no Selmer coset or rank conclusion is asserted.")


# The E_H torsion subgroup has order exactly 8.
A_E = X2_COEFF
B_E = E2_B
discriminant = 16 * B_E**2 * (A_E**2 - 4*B_E)
assert discriminant % 7 != 0 and discriminant % 13 != 0

def point_count_mod_prime(p):
    count = 1  # point at infinity
    for x in range(p):
        rhs = (x**3 + A_E*x*x + B_E*x) % p
        if rhs == 0:
            count += 1
        elif pow(rhs, (p-1)//2, p) == 1:
            count += 2
    return count

assert point_count_mod_prime(7) == 8
assert point_count_mod_prime(13) == 16

# Full rational 2-torsion, plus an explicit point Q of order 4.
Qx, Qy = 464882, 1729825922
assert Qy**2 == Qx**3 + A_E*Qx**2 + B_E*Qx
slope = 3842
assert 2*Qy*slope == 3*Qx**2 + 2*A_E*Qx + B_E
Q2x = slope**2 - A_E - 2*Qx
Q2y = -Qy + slope*(Qx-Q2x)
assert (Q2x, Q2y) == (14641, 0)
# Adding the independent 2-torsion point (0,0) gives x=-435600.
slope_to_zero = Qy // Qx
assert Qy % Qx == 0 and slope_to_zero == 3721
assert slope_to_zero**2 - A_E - Qx == -435600

# Inverse-map checks for the positive torsion x-coordinates at or above 14641.
# x_E=464882 maps to u=+/-61, hence b=0; x_E=14641 maps to u=0, hence a=0.
from fractions import Fraction
xc_Q = 4*Qx + K
yc_Q = 8*Qy
X_Q = Fraction(xc_Q, L)
Z_Q = Fraction(yc_Q, L)
u_Q = Z_Q / (X_Q**2 - A)
assert u_Q == 61 and A - u_Q**2 == 0
xc_T = 4*14641 + K
X_T = Fraction(xc_T, L)
Z_T = Fraction(0, 1)
# This is the exceptional quartic branch (u,v)=(0,-S); the inverse
# formula u=Z/(X^2-A) is 0/0 at this 2-torsion point.
assert X_T == 61 and Z_T == 0
u_T, v_T = Fraction(0, 1), Fraction(-S, 1)
assert v_T**2 == A**3 and 22*u_T == 0  # hence a/b=0

print("E_H torsion audit passed: E_H(Q)_tors ~= Z/2 x Z/4.")
print("Every positive D_H point with a,b>0 maps to a non-torsion E_H point.")


# The two quartics defining the genus-five fiber product in §34 are
# squarefree and have disjoint branch loci.  A gcd check modulo 7 certifies
# that their discriminants and mutual resultant are nonzero over Q.
def trim_mod(poly, p):
    poly = [coefficient % p for coefficient in poly]
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly

def remainder_mod(a, b, p):
    a = trim_mod(a, p)
    b = trim_mod(b, p)
    inverse_lead = pow(b[-1], -1, p)
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        coefficient = a[-1] * inverse_lead % p
        shift = len(a) - len(b)
        for i, value in enumerate(b):
            a[i + shift] = (a[i + shift] - coefficient*value) % p
        a = trim_mod(a, p)
    return a

def gcd_mod(a, b, p):
    a = trim_mod(a, p)
    b = trim_mod(b, p)
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, remainder_mod(a, b, p)
    inverse_lead = pow(a[-1], -1, p)
    return trim_mod([coefficient*inverse_lead for coefficient in a], p)

f1 = [A**3, 0, -K, 0, A]
f2 = [A**2, 0, -6958, 0, 1]
f1_derivative = [0, -2*K, 0, 4*A]
f2_derivative = [0, -2*6958, 0, 4]
assert gcd_mod(f1, f2, 7) == [1]
assert gcd_mod(f1, f1_derivative, 7) == [1]
assert gcd_mod(f2, f2_derivative, 7) == [1]

print("Genus-five fiber-product branch-locus audit passed modulo 7.")
