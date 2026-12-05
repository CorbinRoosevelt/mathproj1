# Test predictions at p=31:
# (A) Jordan-Holder: 31 | #J0(F_l) = P_l(1)  <=>  3 does not divide ord_31(l)
# (B) gap 2 at the cusp P0: gaps = { p - max(O) : O holomorphic orbit }
import cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
pari('P=polsubcyclo(31,10); K=bnfinit(P,1); pr=idealprimedec(K,31)[1]; gc=gcharinit(K,idealpow(K,pr,2)); chi=[48,0,-1,2,1,0,-1,0,0,0,0,-1/2]~; L=lfuncreate([gc,chi]);')
p=31; bad=0; rows=[]
for l in [int(x) for x in pari('primes(60)')]:
    if l==p: continue
    v=pari(f'my(v=Vec(1/lfuneuler(L,{l})+O(x^11)));apply(z->round(real(z)),v)')
    N=sum(int(c) for c in v)          # #J0(F_l) = P_l(1)
    o=int(pari(f'znorder(Mod({l},{p}))'))
    pred=(o%3!=0); obs=(N%p==0)
    bad+= pred!=obs; rows.append((l,o,N%p,pred,obs))
print("l, ord, #J0 mod 31, predicted 31|#, observed:"); [print(r) for r in rows]
print("mismatches:",bad)
# (B)
w=next(u for u in range(2,p) if (u*u+u+1)%p==0)
H=[m for m in range(1,p) if (w*m%p)+m+(w*w*m%p)==2*p]
orbs={tuple(sorted({m,w*m%p,w*w*m%p})) for m in H}
print("gaps at P0:",sorted(p-max(O) for O in orbs),"  genus",len(orbs))
