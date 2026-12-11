# "Body cuboids": a^2+b^2, a^2+c^2, a^2+b^2+c^2 squares; b^2+c^2 = r*square (r>1). Perfect over Q(sqrt r).
import sys
from math import isqrt, gcd
from collections import Counter, defaultdict
from sympy import factorint
N=int(sys.argv[1])
def issq(n): return isqrt(n)**2==n
def sqf(n):
    r=1
    for p,e in factorint(n).items():
        if e%2: r*=p
    return r
part=defaultdict(set)
for m in range(2,isqrt(N)+2):
    for n in range(1,m):
        if (m-n)%2 and gcd(m,n)==1:
            p,q=m*m-n*n,2*m*n; k=1
            while k*max(p,q)<=N:
                x,y=k*p,k*q; part[x].add(y); part[y].add(x); k+=1
res=Counter(); ex={}
for a,S in part.items():
    L=sorted(S)
    for i,b in enumerate(L):
        for c in L[i+1:]:
            if gcd(gcd(a,b),c)!=1: continue
            if issq(a*a+b*b+c*c):
                r=sqf(b*b+c*c)
                if r>1: res[r]+=1; ex.setdefault(r,(a,b,c))
print('fields:',len(res))
for r,cnt in sorted(res.items())[:30]: print(r,cnt,ex[r], factorint(r))
