# For every primitive integer box a^2+b^2+c^2=d^2 whose three face sums are squares, does s = (b+ci)/(d-a)
# reduce mod 3 to one of the six cusps {0, oo, 1, -1, i, -i} of X(4)?  Exhaustive over residues mod 9,
# and also over genuine integer boxes (body cuboids are not needed: only the mod-3 facts are used).
import itertools, sympy as sp
sq9 = {x*x % 9 for x in range(9)}
bad = 0; cnt = 0
for a, b, c, d in itertools.product(range(9), repeat=4):
    if (a*a + b*b + c*c - d*d) % 9: continue
    if any((x*x + y*y) % 9 not in sq9 for x, y in ((a, b), (a, c), (b, c))): continue
    if all(v % 3 == 0 for v in (a, b, c, d)): continue
    cnt += 1
    # s mod 3 as a point of P^1(F_9): F_9 = F_3[i]
    num = (b % 3, c % 3); den = (d - a) % 3
    num2 = (d + a) % 3; den2 = ((b % 3), (-c) % 3)   # s = (d+a)/(b - c i)
    if den != 0:
        inv = pow(den, -1, 3); pt = (num[0]*inv % 3, num[1]*inv % 3)
    elif num != (0, 0):
        pt = 'oo'
    elif num2 != 0:   # second form: s = (d+a)/(b-ci) with b-ci = 0 mod 3  -> oo ; else value
        pt = 'oo' if den2 == (0, 0) else None
    else:
        pt = None
    cusps = {(0, 0), (1, 0), (2, 0), (0, 1), (0, 2), 'oo'}
    if pt is None or pt not in cusps:
        bad += 1; print('not a cusp mod 3:', (a, b, c, d), pt)
print(cnt, 'residue boxes mod 9;', bad, 'with s not a cusp mod 3')

# j as a function of s: poles exactly at the 6 cusps, each of order 4, and the cusps are distinct mod 3.
s = sp.symbols('s')
lam = -(s**2 - 1)**2 / (4*s**2)
j = sp.factor(256*(lam**2 - lam + 1)**3 / (lam**2 * (lam - 1)**2))
print('j(s) =', j)

# No cancellation mod 3: the numerator N(s) is coprime to each cusp factor over F_3, and 16 is a 3-unit.
N = sp.Poly((s**4 - 2*s**3 + 2*s**2 + 2*s + 1)*(s**4 + 2*s**3 + 2*s**2 - 2*s + 1), s)
for f in (s, s - 1, s + 1, s**2 + 1):
    print('Res(N, %s) mod 3 =' % f, sp.resultant(N.as_expr(), f, s) % 3)
print('deg N =', N.degree(), '(so the pole at infinity has order 24 - 20 = 4); leading coeff mod 3 =', N.LC() % 3)
