"""Symbolic polynomial audit for the norm/factor identities in M-97.

This checks the displayed algebra modulo D^2=A^2+B^2+C^2.
It does not verify the prime-by-prime valuation argument or a cuboid search.
"""
import sympy as sp

A, B, C, D = sp.symbols("A B C D")
E2 = A**2 + B**2
F2 = A**2 + C**2
relation = A**2 + B**2 + C**2 - D**2

R2 = E2 + A*D
R3 = F2 + A*D

assert sp.factor(R2**2 + (B*C)**2 - E2*(D+A)**2) == B**2*relation
assert sp.factor(R3**2 + (B*C)**2 - F2*(D+A)**2) == C**2*relation
assert sp.factor((D-A)*R2 - (D*B**2 + A*C**2)) == -A*relation
assert sp.factor((D-A)*R3 - (D*C**2 + A*B**2)) == -A*relation

# The s^2 +/- 1 numerators reduce to 2*z_2 and 2*z_3.
I = sp.I
s = (B + I*C)/(D-A)
plus_num = sp.expand((D+A)**2 + (B-I*C)**2)
minus_num = sp.expand((D+A)**2 - (B-I*C)**2)
assert sp.expand(plus_num - 2*(E2 + A*D - I*B*C)) == -relation
assert sp.expand(minus_num - 2*(F2 + A*D + I*B*C)) == -relation

print("M-97 symbolic polynomial audit: PASS")
print("The four norm/factor identities hold modulo the cuboid equation.")
print("Prime valuation and Gaussian-square orientation arguments remain hand proofs.")
