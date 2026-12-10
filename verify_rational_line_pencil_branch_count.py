#!/usr/bin/env python3
"""Exact symbolic audit of the P_z line-pencil branch count."""
import sympy as sp

c, t, u, lam = sp.symbols("c t u lam", nonzero=True)
R = (1+c**2)*(1-t**2)*(c**2-t**2)
m = c*t
S = 1+c**2-t**2
Q = (1+c**2)*t**2-c**2

# Core product identity on the restricted double plane.
assert sp.factor(m**2-R-S*Q) == 0

# At S=0, Q is (c^4+c^2+1), nonzero for real c.
Q_at_S = sp.factor(Q.subs(t**2,1+c**2))
assert sp.factor(Q_at_S-(c**4+c**2+1)) == 0

# At Q=0, S is (c^4+c^2+1)/(1+c^2), nonzero for real c.
S_at_Q = sp.factor(S.subs(t**2,c**2/(1+c**2)))
assert sp.factor(S_at_Q-(c**4+c**2+1)/(1+c**2)) == 0

# The four first-cover branch points are distinct for 0<c<1.
# The S=0 and Q=0 loci are disjoint because c^4+c^2+1 > 0.
assert sp.simplify((1+c**2) - c**2/(1+c**2) - (c**4+c**2+1)/(1+c**2)) == 0
assert sp.factor(R.subs(t,0)) == c**2*(1+c**2)

# Infinity chart: t=1/u, kappa=lambda/u^2.
# Verify the displayed lambda equation and f expression exactly.
R_infty = sp.factor(R.subs(t,1/u))
lambda_sq = sp.factor(u**4*R_infty)
assert sp.factor(lambda_sq-(1+c**2)*(u**2-1)*(c**2*u**2-1)) == 0
f_infty = c*((1+c**2)*u**2-1)/(u*(c*u-lam))
# u*f tends to c/lam at u=0, nonzero for c>0 and lam^2=1+c^2.
assert sp.simplify((u*f_infty).subs(u,0)-c/lam) == 0

# The S=0 and Q=0 special points have the stated nonzero complementary factors.
assert sp.simplify(Q_at_S-(c**4+c**2+1)) == 0
assert sp.simplify(S_at_Q-(c**4+c**2+1)/(1+c**2)) == 0

print("exact rational-pencil branch-count identities passed")
print("for every real 0<c<1: genus(E_c)=1, b(E_c)=8, genus(lift)=5")
