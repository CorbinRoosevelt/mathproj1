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
