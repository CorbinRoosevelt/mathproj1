#!/usr/bin/env python3
"""Exact symbolic audit of the genus-three C3 quotient splitting.

Checks the quartic invariants, the 2-isogeny from E3 to E_ab, the reciprocal
involutions on G2, and the two rational elliptic quotient isomorphisms.
This is an identity/regression checker only: it does not compute MW groups,
saturations, Selmer groups, or rational points.
"""
import sympy as sp

u, t, X, x0, x1, y0, y1, Yp, Ym = sp.symbols(
    "u t X x0 x1 y0 y1 Yp Ym"
)
s = sp.Integer(3721)
k = s**2
A = sp.Integer(27633118)
B = sp.Integer(6958)
q1 = s*t**2 - A*t + s**3
q2 = t**2 - B*t + s**2
P = sp.expand(q1*q2)

# The two factors are reciprocal under t -> k/t.
assert sp.factor(t**2*q1.subs(t, k/t) - k*q1) == 0
assert sp.factor(t**2*q2.subs(t, k/t) - k*q2) == 0
assert sp.gcd(P, sp.diff(P, t)) == 1
assert sp.gcd(P, t) == 1

# Quartic invariants for E3: z^2=P(t), coefficients a,b,c,d,e.
a, b, c, d, e = sp.Poly(P, t).all_coeffs()
I = sp.expand(12*a*e - 3*b*d + c**2)
J = sp.expand(72*a*c*e + 9*b*c*d - 27*a*d**2 - 27*b**2*e - 2*c**3)
assert I == 64617182273825280000
assert J == 43201252683917961633792000000

A3 = -27*I
B3 = -27*J
cubic = x0**3 + A3*x0 + B3
r0 = sp.Integer(-41430787200)
assert sp.factor(cubic) == (
    (x0 + 41430787200)
    * (x0**2 - 41430787200*x0 - 28153793381598720000)
)

# Translate the rational 2-torsion point to (0,0).
a2 = 3*r0
a4 = 3*r0**2 + A3
assert a2 == -124292361600
assert a4 == 3404866462641768960000

# The standard 2-isogenous curve has coefficients -2*a2 and a2^2-4*a4.
A2 = -2*a2
B2 = a2**2 - 4*a4
assert A2 == 248584723200
assert B2 == 1829125301538078720000

# Verify the standard isogeny formula symbolically on y^2=x^3+a2*x^2+a4*x.
X1 = (x1**3 + a2*x1**2 + a4*x1) / x1**2
Y1_sq = (x1**3 + a2*x1**2 + a4*x1) * (a4 - x1**2)**2 / x1**4
assert sp.factor(Y1_sq - (X1**3 - 2*a2*X1**2 + (a2**2 - 4*a4)*X1)) == 0

# Complete the square in x on the 2-isogenous curve.
A_short = sp.factor(B2 - A2**2 / 3)
B_short = sp.factor(2*A2**3 / 27 - A2*B2 / 3)
Eab_x = sp.symbols("Eab_x")
Eab_poly = sp.expand(Eab_x*(Eab_x-121)*(Eab_x+3721))
Eab_a2 = sp.Poly(Eab_poly, Eab_x).all_coeffs()[1]
Eab_a4 = sp.Poly(Eab_poly, Eab_x).all_coeffs()[2]
Eab_A_short = sp.factor(Eab_a4 - Eab_a2**2/3)
Eab_B_short = sp.factor(2*Eab_a2**3/27 - Eab_a2*Eab_a4/3)
mu = sp.Integer(7920)
assert Eab_A_short == -4770241
assert Eab_B_short == 3996289200
assert A_short == mu**4 * Eab_A_short
assert B_short == mu**6 * Eab_B_short

# Verify the reciprocal involutions, their action on G2, and invariant functions.
# y^2=t*P(t), X=t+k/t, Y_+=(t+s)y/t^2, Y_-=(t-s)y/t^2.
y = sp.symbols("y")
sigma_t = k/t
sigma_y = s**3*y/t**3
tau_y = -s**3*y/t**3
assert sp.factor(sigma_t * P.subs(t, sigma_t) - s**6 * P / t**5) == 0
assert sp.factor((sigma_t+s)*sigma_y/sigma_t**2 - (t+s)*y/t**2) == 0
assert sp.factor((sigma_t-s)*tau_y/sigma_t**2 - (t-s)*y/t**2) == 0
Xinv = t + k/t
Eplus = sp.factor((t+s)**2 * P / t**3)
Eminus = sp.factor((t-s)**2 * P / t**3)
Eplus_target = sp.factor((Xinv+2*s)*(s*Xinv-A)*(Xinv-B))
Eminus_target = sp.factor((Xinv-2*s)*(s*Xinv-A)*(Xinv-B))
assert sp.factor(Eplus-Eplus_target) == 0
assert sp.factor(Eminus-Eminus_target) == 0

# Exact rational isomorphism E_+ -> E_ab.
cp = s / sp.Integer(14400)
x_ab = sp.factor(cp*(X+7442)-3721)
Eplus_X = (X+7442)*(3721*X-27633118)*(X-6958)
y_ab_sq = sp.factor((s/sp.Integer(120**3))**2 * Eplus_X)
assert sp.factor(y_ab_sq - x_ab*(x_ab-121)*(x_ab+3721)) == 0

# Exact rational isomorphism E_- -> E_MN.
cm = s / sp.Integer(484)
z_mn = sp.factor(cm*(X-7442)+121)
Eminus_X = (X-7442)*(3721*X-27633118)*(X-6958)
y_mn_sq = sp.factor((s/sp.Integer(22**3))**2 * Eminus_X)
assert sp.factor(y_mn_sq - z_mn*(z_mn-121)*(z_mn+3600)) == 0

# All quotient cubics are nonsingular.
assert sp.discriminant(Eplus_X, X) != 0
assert sp.discriminant(Eminus_X, X) != 0

print("PASS: quartic invariants and E3 rational 2-isogeny")
print("PASS: reciprocal involutions on G2 and both elliptic quotient equations")
print("PASS: E_+ is Q-isomorphic to E_ab; E_- is Q-isomorphic to E_MN")
print("Conclusion: J(C3) is Q-isogenous to E_ab^2 x E_MN by Kani-Rosen.")
print("Boundary: no MW saturation, Selmer, Prym rank, or rational-point result.")
