"""Class groups of F = Q(i, sqrt D) for fields where kappa-injectivity (docs/13) fails:
Euler bricks (D = squarefree part of a^2+b^2+c^2) and Colman's D = -209 (Q(i,sqrt209) = Q(i,sqrt-209))."""
import sys, cypari2
from math import gcd, isqrt
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
N = int(sys.argv[1])
legs = {}
for m in range(2, isqrt(N) + 2):
    for n in range(1, m):
        if (m - n) % 2 == 0 or gcd(m, n) != 1: continue
        a, b = m*m - n*n, 2*m*n
        k = 1
        while k*max(a, b) <= N:
            legs.setdefault(k*a, set()).add(k*b); legs.setdefault(k*b, set()).add(k*a); k += 1
bricks = []
for a in legs:
    for b in legs[a]:
        if b <= a: continue
        for c in legs[a] & legs.get(b, set()):
            if c > b and gcd(gcd(a, b), c) == 1: bricks.append((a, b, c))
def sqf(n): return int(pari.core(n))
out = {}
for a, b, c in sorted(bricks):
    D = sqf(a*a + b*b + c*c)
    if D not in out: out[D] = (a, b, c)
out[-209] = "Colman"
rows = []
for D, src in sorted(out.items(), key=lambda kv: abs(kv[0])):
    f = pari.polredbest(pari.polcompositum('x^2+1', 'x^2-(%d)' % D)[0])
    bnf = pari.bnfinit(f, 1)
    cyc = [int(x) for x in bnf.bnf_get_cyc()]
    h = 1
    for x in cyc: h *= x
    two = 1
    for x in cyc:
        while x % 2 == 0: two *= 2; x //= 2
    rows.append((D, src, cyc, h, two))
    print(f"D={D:>10}  brick={src}  Cl={cyc}  h={h}  2-part={two}", flush=True)
print("fields:", len(rows), " with trivial 2-part:", [r[0] for r in rows if r[4] == 1])
