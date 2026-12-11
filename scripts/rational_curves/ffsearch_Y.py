"""Variant Y: only the genus-2 character, key = odd part of N*D*(N^4-D^4); trivial = octahedral Moebius graphs.
Search for rational curves on the cuboid surface B over F_p (discovery tool, not a proof).

A rational curve on B is x -> (s(x), t(x)) with s t, (s^2+1)(t^2+1), (s^2-1)(t^2-1) squares in Fbar_p(x).
Over Fbar_p(x) "square" depends only on parities of multiplicities at points, so the condition is:
the odd parts (product of irreducible factors with odd multiplicity, as binary forms incl. the point
at infinity) of N*D, N^2+D^2, N^2-D^2 coincide for s=N/D and t=N'/D'.
We hash all s = N/D of degree <= dmax by this key and report collisions not explained by the
trivial relations t in {s, -s, 1/s, -1/s} (the 32 conics) and inseparable ones.
Usage: python3 ffsearch.py p dmax
"""
import sys, itertools, cypari2
from collections import defaultdict
pari = cypari2.Pari()
p = int(sys.argv[1]); dmax = int(sys.argv[2])
I = [x for x in range(p) if (x*x+1) % p == 0]
assert I, "need p = 1 mod 4"
ii = I[0]

def poly(coeffs):           # coeffs low->high
    return pari('Mod(1,%d)*(%s)' % (p, '+'.join('%d*x^%d' % (c, k) for k, c in enumerate(coeffs)) or '0'))

def oddpart(f, deg):
    """odd part of binary form f of formal degree deg: returns (sorted tuple of monic factor coeffs, inf_flag)"""
    if f == 0:
        return None
    d = int(pari.poldegree(f))
    inf = (deg - d) % 2
    fa = pari.factor(f)
    out = []
    for k in range(int(pari.matsize(fa)[0])):
        if int(fa[1][k]) % 2:
            g = fa[0][k]
            out.append(tuple(int(pari.lift(c)) for c in pari.Vec(g)))
    return (tuple(sorted(out)), inf)

def key(Nc, Dc, a):
    N = poly(Nc); D = poly(Dc)
    return oddpart(N*D*(N**4 - D**4), 6*a)

buckets = defaultdict(list)
count = 0
for a in range(1, dmax+1):
    # forms N, D of degree <= a (formal degree a), coprime, not both of lower degree; up to common scalar:
    # normalize: first nonzero coefficient of (N, D) concatenated equals 1
    for Nc in itertools.product(range(p), repeat=a+1):
        for Dc in itertools.product(range(p), repeat=a+1):
            if Nc[a] == 0 and Dc[a] == 0:
                continue
            v = Nc + Dc
            fnz = next((c for c in v if c), 0)
            if fnz != 1:
                continue
            N = poly(Nc); D = poly(Dc)
            if N == 0 or D == 0:
                continue
            if pari.poldegree(pari.gcd(N, D)) > 0:
                continue
            k = key(Nc, Dc, a)
            buckets[k].append((a, Nc, Dc))
            count += 1
print("functions:", count, "buckets:", len(buckets), flush=True)

def OCT(s):
    i = pari('Mod(%d,%d)' % (ii, p))
    V = [s, -s, 1/s, -1/s]
    M = [lambda u: u, lambda u: (u+1)/(u-1), lambda u: (u+i)/(u-i), lambda u: i*u, lambda u: i*(u+1)/(u-1), lambda u: i*(u+i)/(u-i)]
    out = []
    for v in V:
        for m in M:
            try: out.append(m(v))
            except Exception: pass
    return out
def ev(Nc, Dc):
    return poly(Nc) / poly(Dc)
hits = 0
for k, L in buckets.items():
    if len(L) < 2:
        continue
    for (a, N1, D1), (b, N2, D2) in itertools.combinations(L, 2):
        s = ev(N1, D1); t = ev(N2, D2)
        if any(t == g for g in OCT(s)):
            continue
        hits += 1
        if hits <= int(__import__("os").environ.get("MAXPRINT", "40")):
            print("HIT deg", a, b, " s =", s, "  t =", t)
print("nontrivial pairs:", hits)
