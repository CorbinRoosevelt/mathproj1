# Pairs s != t in Q(i) (small height) with the same Kummer classes (s, s^2+1, s^2-1) mod K*^2,
# t not in the orbit of s under the 24 cusp-permuting Mobius maps.  (K-points of the box variety
# off the trivial curves = "Gaussian perfect cuboids".)
import sys
sys.path.insert(0, '/home/user/mathproj1')
from math import gcd
from collections import defaultdict
from cuboid.gauss import gmul, gsub, gadd
from scripts.cover_quotients import sqfree
def cls(x):
    y = sqfree(x)
    return max(y, (-y[0], -y[1]))
H = int(sys.argv[1])
buckets = defaultdict(list)
for q in range(1, H+1):
    for a in range(-H, H+1):
        for b in range(-H, H+1):
            if gcd(gcd(a,b),q) != 1 or (a,b) == (0,0): continue
            s = (a,b); Q = (q,0)
            # classes of s, s^2+1, s^2-1 with denominators cleared by even powers of q
            c1 = cls(gmul(s, Q))
            s2 = gmul(s,s); q2 = gmul(Q,Q)
            if gadd(s2,q2) == (0,0) or gsub(s2,q2) == (0,0): continue
            c2 = cls(gadd(s2,q2)); c3 = cls(gsub(s2,q2))
            buckets[(c1,c2,c3)].append((a,b,q))
from fractions import Fraction as F
def val(p): return complex(p[0]/p[2], p[1]/p[2])
def orbit(z):
    # the 24 octahedral Mobius images of z (as complex numbers)
    import cmath
    out=set()
    gens=[lambda w: 1j*w, lambda w: (w+1)/(-w+1) if w!=1 else None]
    frontier=[z]; seen={complex(round(z.real,9),round(z.imag,9))}
    while frontier:
        new=[]
        for w in frontier:
            for g in gens:
                try: v=g(w)
                except ZeroDivisionError: v=None
                if v is None: continue
                k=complex(round(v.real,9),round(v.imag,9))
                if k not in seen: seen.add(k); new.append(v)
        frontier=new
    return seen
found=0
for key, L in buckets.items():
    if len(L) < 2: continue
    base = L[0]; orb = orbit(val(base))
    others = [p for p in L if complex(round(val(p).real,9),round(val(p).imag,9)) not in orb]
    if others:
        found+=1
        if found<=10: print('class', key, 'points', [(p[0],p[1],p[2]) for p in L][:6])
print('buckets with non-orbit pairs:', found, 'of', sum(1 for L in buckets.values() if len(L)>=2), 'multi-point buckets')
