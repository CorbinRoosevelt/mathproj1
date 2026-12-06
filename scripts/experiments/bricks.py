# Primitive Euler bricks a<b<c<=N (a^2+b^2, a^2+c^2, b^2+c^2 squares); study squarefree part of a^2+b^2+c^2.
import sys
from math import isqrt, gcd
from collections import defaultdict, Counter
from sympy import factorint
N = int(sys.argv[1])
# partners[x] = set of y > x with x^2+y^2 square, via Pythagorean triple generation
partners = defaultdict(set)
m = 2
while 2*m*1 <= 4*N or m*m-1 <= N:
    for n in range(1, m):
        if (m - n) % 2 == 0 or gcd(m, n) != 1: continue
        p, q = m*m - n*n, 2*m*n
        if min(p, q) > N: continue
        k = 1
        while k*min(p,q) <= N:
            x, y = k*p, k*q
            if x <= N and y <= N:
                partners[min(x,y)].add(max(x,y))
            k += 1
    m += 1
    if m*m - (m-1)**2 > 2*N and 2*m > N: break
bricks = []
for a, S in partners.items():
    for b in S:
        for c in S:
            if c > b and c in partners.get(b, ()):
                if gcd(gcd(a,b),c) == 1:
                    bricks.append((a,b,c))
print('primitive Euler bricks with edges <=', N, ':', len(bricks))
def sqfree(n):
    f = factorint(n); r = 1
    for p, e in f.items():
        if e % 2: r *= p
    return r, f
mod4 = Counter(); always = None; ex = []
for (a,b,c) in bricks:
    D = a*a+b*b+c*c
    r, f = sqfree(D)
    odd_primes = sorted(p for p, e in f.items() if e % 2)
    has3 = any(p % 4 == 3 for p in odd_primes)
    mod4[has3] += 1
    sig = frozenset(odd_primes)
    always = set(odd_primes) if always is None else always & set(odd_primes)
    if len(ex) < 12: ex.append(((a,b,c), r, odd_primes))
print('squarefree part has a prime = 3 mod 4:', dict(mod4))
print('primes common to all squarefree parts:', always)
for e in ex: print(e)
# residues of squarefree part mod 8, mod 3
print('sqfree mod 8:', Counter(sqfree(a*a+b*b+c*c)[0] % 8 for a,b,c in bricks))
print('sqfree mod 3:', Counter(sqfree(a*a+b*b+c*c)[0] % 3 for a,b,c in bricks))
print('min #odd-exponent primes:', min(len([p for p,e in sqfree(a*a+b*b+c*c)[1].items() if e%2]) for a,b,c in bricks))
