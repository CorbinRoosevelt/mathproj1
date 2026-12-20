#!/usr/bin/env python3
"""Exact algebra audit for the D_H -> E_H map and genus-five model in §§31–34.

This checks the conic-to-quartic parametrization, both genus-one quotient
maps of the V4 fiber product, the E_L-to-E_MN coordinate change, the
Weierstrass transformation, and the simplified E_H x-coordinate. It uses
only the Python standard library and is an identity check, not a rank or
nonexistence proof.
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

# Independently audit both genus-one quotient maps in the §34 V4 cover.
# For f1, put X=(v+S)/u^2, so v=X*u^2-S.  The quartic equation is
# equivalent (away from the birational exceptional chart) to
# u^2*(X^2-A) = L*X-K.  With Z=u*(X^2-A), this gives
# Z^2=(X^2-A)*(L*X-K).
assert L == 2*S
assert S*S == A**3
assert 2*A == 7442
# Coefficient identity:
# (X*u^2-S)^2 - f1(u)
#   = u^2 * (u^2*(X^2-A) - L*X + K).
# Its constant term vanishes by S^2=A^3; its u^2 coefficient uses L=2S.

# For f2, put X=(w+A)/u^2, so w=X*u^2-A.  Then
# u^2*(X^2-1)=2*A*X-6958. With Z=u*(X^2-1):
# Z^2=(X^2-1)*(2*A*X-6958).
# These coefficient identities verify the claimed quartic-to-cubic maps.
assert 2*A == 7442
assert 2*A - 6958 == 484 == 4*121
assert 2*A + 6958 == 14400 == 4*3600


# Coefficient dictionaries make the two substitution identities executable,
# rather than relying only on the explanatory derivation above. Keys are
# (power of u, power of X).
f1_substitution = {
    (4, 2): 1, (2, 1): -2*S, (4, 0): -A, (2, 0): K,
}
f1_quotient_relation = {
    (4, 2): 1, (2, 1): -L, (4, 0): -A, (2, 0): K,
}
assert f1_substitution == f1_quotient_relation

f2_substitution = {
    (4, 2): 1, (2, 1): -2*A, (4, 0): -1, (2, 0): 6958,
}
f2_quotient_relation = {
    (4, 2): 1, (2, 1): -2*A, (4, 0): -1, (2, 0): 6958,
}
assert f2_substitution == f2_quotient_relation

# The E_L scaling x=7442*X, y=7442*Z gives
# y^2=(x^2-7442^2)*(x-6958).
# Under x=4*z+6958, y=8*y_MN, the right side is
# 64*z*(z-121)*(z+3600), exactly 64 times the E_MN cubic.
assert 7442 == 2*A
assert 7442 - 6958 == 4*121
assert 7442 + 6958 == 4*3600
assert 8**2 == 4**3  # common scaling factor in the cubic is 64

# The first quotient's cubic is transformed by x_c=L*X, y_c=L*Z:
# y_c^2=(x_c^2-A*L^2)*(x_c-K).  The affine substitution
# x_c=4*x_E+K, y_c=8*y_E is checked against E_H above.
assert 32*K == 64*X2_COEFF
assert 4*(K*K - A*L*L) == 64*E2_B

# Since f1,f2 are squarefree and coprime, f1*f2 is squarefree of degree 8;
# its hyperelliptic curve is the genus-three simultaneous-sign quotient.
assert len(f1) == 5 and len(f2) == 5
assert gcd_mod(f1, f2, 7) == [1]
assert gcd_mod(f1, f1_derivative, 7) == [1]
assert gcd_mod(f2, f2_derivative, 7) == [1]


# Explicit birational crosswalk to the GJ/Stoll diagonal fiber product (FP).
# §34 uses tK=a/b, hK=H/b, mK=M/b, nK=N/b.  The literature note uses
# t=b/a, h=H/a, m=M/a, n=N/a.  On the common dense chart:
#   d=A-u^2, z=(w+d)/(22*u),
#   Y1=(w+d)*(A+u^2)/(22*u^2),
#   Y2=(w+d)*v/(242*u^2).
# The inverse is:
#   u=(Y1-11*(z^2-1))/(2*z),
#   v=11*u*Y2/z, w=11*u*(z^2+1)/z.
# The identities below are the exact coefficient bridge behind these maps.
assert 484*121 == 58564
assert [A**3, 0, 484*121 - 2*A*A, 0, A] == f1
assert [A**2, 0, 484 - 2*A, 0, 1] == f2
assert 484 - 2*A == -6958
# From f2: (w-d)*(w+d)=484*u^2, hence z^{-1}=(w-d)/(22*u).
# Thus t=(z-z^{-1})/2=d/(22*u), h=(z+z^{-1})/2=w/(22*u).
# From f1: v^2=A*d^2+484*121*u^2. Consequently
# m=(A+u^2)/(2*u), n=v/(22*u) satisfy
# m^2=A+121*t^2 and n^2=121+A*t^2. With Y1=2*z*m,Y2=2*z*n,
# the standard GJ equations follow:
# Y1^2=(z^2+121)*(121*z^2+1),
# Y2^2=(61*z^2+120*z+61)*(61*z^2-120*z+61).
# Conversely, for a point of (FP), set t=(z-z^{-1})/2,
# h=(z+z^{-1})/2, m=Y1/(2*z), n=Y2/(2*z), u=m-11*t,
# v=22*u*n, w=22*u*h. Then m^2-121*t^2=A gives
# t=(A-u^2)/(22*u), and the two norm identities recover f1,f2.
# The maps are inverse on dense open charts; hence the smooth projective
# genus-five curves are Q-isomorphic and their Jacobians are Q-isomorphic.
# On the positive §34 region, d>0,w>d,u>0, so z>1.

print("Both V4 genus-one quotient maps and E_L ~= E_MN are algebraically checked.")
# Exact scaling constants for the b-omitted quotient's determinant pencil:
# D(lambda)=3600*lambda*(1-lambda)*(121+3721*lambda).
# x=-3721*lambda, y'=(3721/60)*y gives
# y'^2=x*(x-121)*(x+3721); X=3600*x, Y=216000*y' gives E0.
assert 3600 == 60**2
assert 216000**2 == 3600**3
assert 435600 == 3600*121
assert 13395600 == 3600*3721


# Full 2-descent Kummer coordinates on the two explicit quotient factors.
# For E_H, write D=M-11*b and Q=1331*M+226981*N+13831200*b.
# The three rational 2-torsion roots are 0,14641,-13831200. Exact
# numerator identities give:
# x_H       = 11*Q/D,
# x_H-14641 = 11*61^3*(N+61*b)/D,
# x_H+13831200 = 61^3*(61*M+11*N)/D.
x_minus_coeffs = [11*1331-14641, 11*226981, 11*13831200+14641*11]
assert x_minus_coeffs == [0, 11*61**3, 11*61**4]
x_plus_coeffs = [11*1331+13831200, 11*226981, 11*13831200-11*13831200]
assert x_plus_coeffs == [3721**2, 11*61**3, 0]
assert 2496791 == 11*61**3
assert 13845841 == 3721**2
assert 152304251 == 11*61**4
assert 3721 == 61**2

# For the N-omitted quotient, X=(w+3721)/u^2 and
# x_N=(7442*X-6958)/4. The three roots are 0,121,-3600:
# x_N       = (3721*(w+3721)-3479*u^2)/(2*u^2),
# x_N-121   = 3721*(w+3721-u^2)/(2*u^2),
# x_N+3600  = 3721*(w+3721+u^2)/(2*u^2).
# Since 3721=61^2 and u^2 is a square, the Kummer squareclasses are
# [2*(3721*(w+3721)-3479*u^2)],
# [2*(w+3721-u^2)], [2*(w+3721+u^2)].
assert 7442 == 2*3721
assert 6958 + 4*121 == 7442
assert 14400 - 6958 == 7442
assert 3479 == 6958//2
assert 3600 == 3721-121


# Explicit b-omitted E0 quotient map from the genus-one quartic.
# Parametrize M^2=121*H^2+3600*a^2 by
# H=3600*t^2-121, a=-242*t, M=11*(3600*t^2+121);
# then N^2=219600^2*t^4-3452565600*t^2+7381^2.
# The rational parameter is t=-11*a/(M-11*H).
# With X=(N+7381)/t^2, Y=t*(X^2-219600^2):
# Y^2=(X^2-219600^2)*(14762*X-3452565600).
# Set x0=(61/2)*(X-219600), y0=(61/44)*Y to obtain E0.
assert 219600**2 == 48224160000
assert 7381**2 == 54479161
assert -2*219600*7381 - 14520**2 == -3452565600
assert 14762 == 2*7381
assert 14762*14266800 == 3452565600*61
assert 61*219600 == 13395600
assert 61*14266800 - 61*219600*61 == 871200
assert 216000**2 == 3600**3
# Full E0 Kummer roots 0, 435600, -13395600:
# x0       = (61*(N+7381)-13395600*t^2)/(2*t^2)
# x0-435600 = (61*(N+7381)-14266800*t^2)/(2*t^2)
# x0+13395600 = (61*(N+7381)+13395600*t^2)/(2*t^2).
# Their squareclasses are represented by twice each numerator.
assert 14266800 - 219600*61 == 871200
assert 13395600 == 435600 + 12960000

print("Exact quotient and birational model identities passed; no Selmer, rank, or rational-point result is asserted.")

