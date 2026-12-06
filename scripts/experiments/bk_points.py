"""Search for Q(i)-points of the box variety B off the known curves.

A point (s, t) in K^2 (K = Q(i), s, t not cusps) lies on B iff the Kummer triples
kappa(s) = classes of (s, s^2+1, s^2-1) in K*/K*^2 coincide with kappa(t).
Pairs with t an octahedral image of s lie on the 140 known curves of Stoll-Testa
(32 conics for V4, elliptic / genus-3 graph preimages otherwise; see docs/11).
Any other coincidence is a K-point of B off all known curves.

Exact arithmetic in Z[i] (a UFD): the class of z in K*/K*^2 is (unit mod squares, set of
normalised Gaussian primes with odd exponent). Uses a smallest-prime-factor sieve on norms.
Usage: python3 bk_points.py H     (s = alpha/beta, alpha, beta in Z[i] with |coords| <= H)
"""
import sys
from math import gcd
from collections import defaultdict

H = int(sys.argv[1])
LIM = (4 * H * H) ** 2 + 10           # bound on norms of alpha^2 +- beta^2 and of alpha*beta
import numpy as np
spf = np.zeros(LIM + 1, dtype=np.uint32)
for p in range(2, int(LIM ** 0.5) + 1):
    if spf[p] == 0:
        blk = spf[p*p::p]
        blk[blk == 0] = p
spf_np = spf
class _SPF:
    def __getitem__(self, n):
        v = int(spf_np[n]); return v if v else n
spf = _SPF()

def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def gdivexact(a, b):
    n = b[0]*b[0] + b[1]*b[1]
    c = gmul(a, (b[0], -b[1]))
    if c[0] % n or c[1] % n: return None
    return (c[0] // n, c[1] // n)
def normalise(p):                      # associate in the first quadrant with re > 0, im >= 0
    a, b = p
    for _ in range(4):
        if a > 0 and b >= 0: return (a, b)
        a, b = -b, a
    raise ValueError
gp_cache = {}
def gprime_of(p):                      # a Gaussian prime above rational p = 1 mod 4
    if p in gp_cache: return gp_cache[p]
    x = 1
    while True:
        x += 1
        if pow(x, (p - 1) // 2, p) == p - 1:
            r = pow(x, (p - 1) // 4, p); break
    a, b = p, r                        # gcd(p, r + i) via Euclid on reals (Cornacchia)
    import math
    while b * b > p: a, b = b, a % b
    c = int(math.isqrt(p - b * b))
    pi = normalise((b, c)); gp_cache[p] = (pi, normalise((pi[0], -pi[1])))
    return gp_cache[p]

def gclass(z):
    """class of nonzero Gaussian integer z in K*/K*^2: (unitclass in {0,1} for {1,i}, frozenset of odd primes)"""
    n = z[0]*z[0] + z[1]*z[1]
    odd = []
    while n > 1:
        p = spf[n]; e = 0
        while n % p == 0: n //= p; e += 1
        if p == 2:
            q = (1, 1)
            for _ in range(e): z = gdivexact(z, q)
            if e % 2: odd.append(q)
        elif p % 4 == 3:
            for _ in range(e // 2): z = (z[0] // p, z[1] // p)
            if (e // 2) % 2: odd.append((p, 0))
        else:
            for q in gprime_of(p):
                k = 0
                while True:
                    w = gdivexact(z, q)
                    if w is None: break
                    z = w; k += 1
                if k % 2: odd.append(q)
    u = {(1, 0): 0, (-1, 0): 0, (0, 1): 1, (0, -1): 1}[z]
    return (u, frozenset(odd))
def cmul(c1, c2):                      # product of classes (unit parts multiply; i*i = -1 = square)
    return ((c1[0] + c2[0]) % 2, c1[1] ^ c2[1])

seen = set()
buckets = defaultdict(list)
R = range(-H, H + 1)
for a0 in R:
    for a1 in R:
        al = (a0, a1)
        if al == (0, 0): continue
        for b0 in R:
            for b1 in R:
                be = (b0, b1)
                if be == (0, 0): continue
                # reduce alpha/beta: require gcd of norms structure via Gaussian gcd = unit
                # cheap filter: rational gcd of all coords
                if gcd(gcd(a0, a1), gcd(b0, b1)) != 1: continue
                # canonical key of s as a complex fraction
                n = be[0]*be[0] + be[1]*be[1]
                num = gmul(al, (be[0], -be[1]))
                g = gcd(gcd(num[0], num[1]), n)
                key = (num[0] // g, num[1] // g, n // g)
                if key in seen: continue
                seen.add(key)
                a2 = gmul(al, al); b2 = gmul(be, be)
                p1 = (a2[0] + b2[0], a2[1] + b2[1]); m1 = (a2[0] - b2[0], a2[1] - b2[1])
                if p1 == (0, 0) or m1 == (0, 0) or a0 == a1 == 0: continue
                # cusps: s in {0, inf, +-1, +-i} excluded by the conditions above (alpha, beta, alpha^2 +- beta^2 nonzero)
                k = (cmul(gclass(al), gclass(be)), gclass(p1), gclass(m1))
                buckets[k].append(key)

def frac(k): return complex(k[0], k[1]) / k[2]
def octa(s):
    I = 1j; out = []
    for v in (s, -s, 1/s, -1/s):
        for m in (lambda u: u, lambda u: (u+1)/(u-1), lambda u: (u+I)/(u-I),
                  lambda u: I*u, lambda u: I*(u+1)/(u-1), lambda u: I*(u+I)/(u-I)):
            try: out.append(m(v))
            except ZeroDivisionError: pass
    return out
nontriv = []
multi = 0
for k, L in buckets.items():
    if len(L) < 2: continue
    multi += 1
    vals = [frac(x) for x in L]
    for x in range(len(L)):
        for y in range(x + 1, len(L)):
            s, t = vals[x], vals[y]
            if not any(abs(t - g) < 1e-9 for g in octa(s)):
                nontriv.append((L[x], L[y]))
print("H =", H, " distinct s:", len(seen), " multi-point buckets:", multi, " non-octahedral pairs:", len(nontriv))
for a, b in nontriv[:50]:
    print("  s =", a, " t =", b, "  (s = (re + i im)/den)")
