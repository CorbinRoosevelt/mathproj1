# "Edge cuboids": integer a,b (a^2+b^2 square), c^2 = t integer non-square (t may be <0),
# with a^2+t, b^2+t, a^2+b^2+t all squares. Then the box is perfect over Q(sqrt t).
import sys
from math import isqrt, gcd
from collections import Counter
from sympy import factorint
N=int(sys.argv[1]); X=int(sys.argv[2])
def issq(n): return n>=0 and isqrt(n)**2==n
def sqf(n):
    s=-1 if n<0 else 1; r=1
    for p,e in factorint(abs(n)).items():
        if e%2: r*=p
    return s*r
pairs=set()
for m in range(2,isqrt(N)+2):
    for n in range(1,m):
        if (m-n)%2 and gcd(m,n)==1:
            p,q=m*m-n*n,2*m*n
            k=1
            while k*max(p,q)<=N:
                pairs.add((k*min(p,q),k*max(p,q))); k+=1
res=Counter(); ex={}
for a,b in pairs:
    for x in range(0,X):          # x^2 = a^2 + t
        t=x*x-a*a
        if t==0 or issq(t): continue
        if issq(b*b+t) and issq(a*a+b*b+t):
            r=sqf(t); res[r]+=1; ex.setdefault(r,(a,b,t))
print(len(pairs),'pairs; fields found:',len(res))
for r,cnt in sorted(res.items(), key=lambda z: abs(z[0]))[:40]: print(r,cnt,ex[r])
