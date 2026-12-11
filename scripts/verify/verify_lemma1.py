"""Lemma 1 (docs/04): j(E_s) has a pole of exact order 4*v_3(s - rho) at each cusp rho, with no cancellation mod 3."""
import sympy as sp
s = sp.symbols('s')
lam = -(s**2 - 1)**2/(4*s**2)
j = sp.factor(256*(lam**2 - lam + 1)**3/(lam**2*(lam - 1)**2))
print("j(s) =", j)
num, den = sp.fraction(j)
N = sp.factor(num)
print("denominator:", sp.factor(den))
# numerator at cusps, mod 3 (over F_9 = F_3(i)): need N(rho) != 0 mod 3 and deg N = 24 = 3*8 (so pole at inf also of order 4... check)
Npoly = sp.Poly(sp.expand(num), s)
print("deg num =", Npoly.degree(), " deg den =", sp.Poly(sp.expand(den), s).degree())
I = sp.I
for rho in [0, 1, -1, I, -I]:
    v = sp.expand(Npoly.eval(rho))
    print("N(%s) =" % rho, v, " divisible by 3:", all(sp.Integer(c) % 3 == 0 for c in [sp.re(v), sp.im(v)]))
print("leading coeff of N:", Npoly.LC())
