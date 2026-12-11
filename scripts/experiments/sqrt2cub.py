# Perfect cuboids over F = Q(sqrt2) (Z[sqrt2][i] = Z[zeta8] is a PID). Elements (m,n) = m + n*sqrt2.
import sys
from math import isqrt, gcd
from collections import defaultdict
H=int(sys.argv[1])
def mul(x,y): return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def add(x,y): return (x[0]+y[0], x[1]+y[1])
def issq(x):
    m,n=x
    N=m*m-2*n*n
    if N<0: return False
    k=isqrt(N)
    if k*k!=N: return False
    for kk in (k,-k):
        t=m+kk
        if t<0 or t%2: continue
        P=t//2
        p=isqrt(P)
        if p*p!=P: continue
        R=m-P
        if R<0 or R%2: continue
        Q=R//2; q=isqrt(Q)
        if q*q!=Q: continue
        if 2*p*q==abs(n): return True
    return False
els=[(m,n) for m in range(-H,H+1) for n in range(-H,H+1) if (m,n)!=(0,0) and m+n*2**0.5>0]
# up to units/sign: keep all positive in first embedding
sq={x:mul(x,x) for x in els}
part=defaultdict(set)
L=len(els); print('elements',L,flush=True)
for i in range(L):
    a=els[i]; A=sq[a]
    for j in range(i+1,L):
        b=els[j]
        if issq(add(A,sq[b])):
            part[a].add(b); part[b].add(a)
print('pythagorean pairs', sum(len(v) for v in part.values())//2, flush=True)
found=0
for a,S in part.items():
    for b in S:
        if b<=a: continue
        for c in S & part[b]:
            if c<=b: continue
            D=add(add(sq[a],sq[b]),sq[c])
            if issq(D):
                found+=1; print('PERFECT over Q(sqrt2):',a,b,c)
            elif found==0: pass
print('euler bricks found (counted with perfect):', found)
nb=sum(1 for a,S in part.items() for b in S if b>a for c in S&part[b] if c>b)
print('euler bricks over Q(sqrt2):', nb)
