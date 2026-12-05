def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
out={}
for p in range(7,3000):
    if not isprime(p) or p%6!=1: continue
    w=next(u for u in range(2,p) if (u*u+u+1)%p==0)
    H=[m for m in range(1,p) if (w*m%p)+m+(w*w*m%p)==2*p]
    gaps={p-max((m,w*m%p,w*w*m%p)) for m in H}
    out[p]=(4 in gaps, p%24)
bad=[p for p,(g,_) in out.items() if not g]
print("p ≡ 1 mod 6, 7<=p<3000:",len(out)," with 4 NOT a gap:",bad)
print("p ≡ 7 mod 24 with 4 not a gap:",[p for p in bad if p%24==7])
