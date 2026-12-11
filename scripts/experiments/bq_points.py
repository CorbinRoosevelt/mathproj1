"""Rational points of B with s, t in Q: st, (s^2+1)(t^2+1), (s^2-1)(t^2-1) all squares in Q.
Kummer triple of s = a/b in (Q*/Q*^2)^3: (sqf(ab), sqf(a^2+b^2), sqf(a^2-b^2)) with signs.
Trivial: t in {s, -s, 1/s, -1/s} (over Q the other octahedral maps need i). Usage: python3 bq_points.py H"""
import sys
from math import gcd
from collections import defaultdict
import numpy as np
H = int(sys.argv[1]); LIM = 2*H*H + 1
spf = np.zeros(LIM + 1, dtype=np.uint32)
for p in range(2, int(LIM**0.5) + 1):
    if spf[p] == 0:
        blk = spf[p*p::p]; blk[blk == 0] = p
def sqf(n):
    sgn = -1 if n < 0 else 1; n = abs(n); r = 1
    while n > 1:
        p = int(spf[n]) or n; e = 0
        while n % p == 0: n //= p; e += 1
        if e % 2: r *= p
    return sgn * r
def sqf_prod(*ns):
    r = 1
    for n in ns: r *= sqf(n)
    return sqf_big(r)
def sqf_big(n):   # n is a product of squarefree numbers each <= LIM: reduce by repeated gcd-free method
    sgn = -1 if n < 0 else 1; n = abs(n)
    # factor using trial over primes from spf would be slow; instead track via dict
    return sgn * n
buckets = defaultdict(list)
for b in range(1, H + 1):
    for a in range(-H, H + 1):
        if a == 0 or abs(a) == b or gcd(a, b) != 1: continue
        # classes as frozensets of primes with sign
        def cls(n):
            sgn = n < 0; n = abs(n); ps = []
            while n > 1:
                p = int(spf[n]) or n; e = 0
                while n % p == 0: n //= p; e += 1
                if e % 2: ps.append(p)
            return (sgn, frozenset(ps))
        ca, cb = cls(a), cls(b)
        k = ((ca[0] ^ cb[0], ca[1] ^ cb[1]), cls(a*a + b*b), cls(a*a - b*b))
        buckets[k].append((a, b))
from fractions import Fraction as F
hits = []
for k, L in buckets.items():
    if len(L) < 2: continue
    vals = [F(a, b) for a, b in L]
    for x in range(len(L)):
        for y in range(x + 1, len(L)):
            s, t = vals[x], vals[y]
            if t not in (s, -s, 1/s, -1/s): hits.append((s, t))
print("H =", H, " fractions:", sum(len(L) for L in buckets.values()), " non-trivial rational pairs:", len(hits))
for h in hits[:30]: print("  ", h)
