# Non-hyperellipticity of C' = C/<rho>, C: y^p = x^r (1-x)^s  (Hurwitz-Klein, r ≡ ω s).
# Differentials are sums of terms  coeff * x^A (1-x)^B y^C dx, stored as dict {(A,B,C): coeff}.
import sys
from fractions import Fraction
from itertools import combinations_with_replacement as cwr
p=int(sys.argv[1]) if len(sys.argv)>1 else 31
# find r with r^2+r+1 ≡ 0 (s=1), and small (r+s<p)
r=next(u for u in range(2,p) if (u*u+u+1)%p==0); s=1; t=p-r-s
k=pow(r,-1,p)  # rho: y' = eps * y^k / (x^a0 (1-x)^b0)
# need y'^p = x'^r (1-x')^s with x'=1/(1-x): x'^r(1-x')^s = (-1)^s x^s (1-x)^{-(r+s)}
# y^{pk} = x^{rk}(1-x)^{sk}; rk = 1 + p*a0  =>  a0=(rk-1)/p ; sk - p*b0 = -(r+s)  => b0=(sk+r+s)/p
a0=(r*k-1)//p; assert r*k-1==p*a0 and s==1
b0=(s*k+r+s)//p; assert s*k-p*b0==-(r+s), (s*k,r+s)
eps=-1 if s%2 else 1  # (eps)^p = (-1)^s, p odd
def norm(A,B,C,c):
    # reduce y-exponent C into [0,p) using y^p = x^r (1-x)^s
    q,C2=divmod(C,p); return (A+q*r,B+q*s,C2),c
def add(d,key,c):
    d[key]=d.get(key,0)+c
    if d[key]==0: del d[key]
def rho_pull(term):
    (A,B,C),c=term
    # x -> (1-x)^-1 ; (1-x) -> -x (1-x)^-1 ; y -> eps y^k x^-a0 (1-x)^-b0 ; dx -> (1-x)^-2 dx
    nA=B - a0*C
    nB=-A - B - b0*C - 2
    nC=k*C
    nc=c*((-1)**B)*(eps**(C%2))
    return norm(nA,nB,nC,nc)
# holomorphic basis x^a (1-x)^b dx / y^m  (C=-m), check orders at 0,1,inf
basis=[]
for m in range(1,p):
    for a in range(-p,p):
        for b in range(-p,p):
            if 31*0+p*a-r*m+(p-1)>=0 and p*b-s*m+(p-1)>=0 and -p*a-p*b+(r+s)*m-(p+1)>=0:
                basis.append((a,b,-m))
print("p",p,"(r,s,t)",(r,s,t),"genus check:",len(basis),"expected",(p-1)//2)
def apply(d):
    out={}
    for key,c in d.items():
        k2,c2=rho_pull(norm(*key,c)); add(out,k2,c2)
    return out
inv=[]
for b in basis:
    w={norm(*b,1)[0]:1}; w1=apply(w); w2=apply(w1); w3=apply(w2)
    assert w3==w, "rho^3 != id on differential"
    tot={}
    for d in (w,w1,w2):
        for key,c in d.items(): add(tot,key,c)
    if tot and tot not in inv: inv.append(tot)
# dedupe orbits: keep linearly independent ones (distinct supports)
uniq=[]; seen=set()
for w in inv:
    sup=frozenset(w)
    if sup not in seen: seen.add(sup); uniq.append(w)
g=len(uniq); print("rho-invariant holomorphic differentials:",g,"expected genus of C':",(p-1)//6)
# products w_i w_j as functions times dx^2: (A,B,C) adds; reduce C
def mul(u,v):
    out={}
    for (A1,B1,C1),c1 in u.items():
        for (A2,B2,C2),c2 in v.items():
            key,c=norm(A1+A2,B1+B2,C1+C2,c1*c2); add(out,key,c)
    return out
prods=[mul(uniq[i],uniq[j]) for i,j in cwr(range(g),2)]
# Q-linear rank: group by C (y-power mod p); within group, x^A(1-x)^B -> polynomial after common denominator
from collections import defaultdict
def poly(A,B,Am,Bm,deg):
    # x^(A-Am) (1-x)^(B-Bm) as coefficient vector
    v=[0]*(deg+1); e1=A-Am; e2=B-Bm
    from math import comb
    for i in range(e2+1): v[e1+i]+=comb(e2,i)*(-1)**i
    return v
keys=set(k for P in prods for k in P)
Am=min(k[0] for k in keys); Bm=min(k[1] for k in keys)
deg=max(k[0]-Am+k[1]-Bm for k in keys)
Cs=sorted(set(k[2] for k in keys))
rows=[]
for P in prods:
    row=[]
    for C in Cs:
        v=[0]*(deg+1)
        for (A,B,CC),c in P.items():
            if CC==C:
                pv=poly(A,B,Am,Bm,deg); v=[x+c*y for x,y in zip(v,pv)]
        row+=v
    rows.append([Fraction(x) for x in row])
def rank(M):
    M=[r[:] for r in M]; rk=0; cols=len(M[0])
    for c in range(cols):
        piv=next((i for i in range(rk,len(M)) if M[i][c]!=0),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        for i in range(len(M)):
            if i!=rk and M[i][c]!=0:
                f=M[i][c]/M[rk][c]; M[i]=[a-f*b for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
R=rank(rows); N=g*(g+1)//2
print("products:",N,"rank:",R,"=> quadric relations:",N-R)
print("non-hyperelliptic (rank 3g-3):",R==3*g-3,"  hyperelliptic would give rank 2g-1 =",2*g-1)
