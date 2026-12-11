# Residues mod 16 of primes in the squarefree obstruction class of near-cuboids (docs/14 addendum 4). Usage: python3 nearcuboid_sqfprimes.py N
import sys; from math import isqrt, gcd; from collections import defaultdict, Counter; from sympy import factorint
N=int(sys.argv[1])
part=defaultdict(set)
for m in range(2,isqrt(N)+2):
    for n in range(1,m):
        if (m-n)%2 and gcd(m,n)==1:
            p,q=m*m-n*n,2*m*n;k=1
            while k*max(p,q)<=N: x,y=k*p,k*q; part[x].add(y); part[y].add(x); k+=1
def issq(n): return n>=0 and isqrt(n)**2==n
res={'brick':Counter(),'face':Counter()}; cnt=Counter()
for a,S in part.items():
    L=sorted(S)
    for i,b in enumerate(L):
        for c in L[i+1:]:
            if gcd(gcd(a,b),c)!=1: continue
            if c in part[b]:   # Euler brick (a<->b, a<->c, b<->c)
                if a<b:
                    D=a*a+b*b+c*c; cnt['brick']+=1
                    for p,e in factorint(D).items():
                        if e%2: res['brick'][p%16]+=1
            elif issq(a*a+b*b+c*c):  # body/face type: b^2+c^2 irrational
                cnt['face']+=1
                for p,e in factorint(b*b+c*c).items():
                    if e%2: res['face'][p%16]+=1
print(cnt); 
for k,v in res.items(): print(k, sorted(v.items()))
