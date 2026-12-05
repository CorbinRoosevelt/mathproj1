import cypari2, itertools, cmath
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
pari('P=polsubcyclo(31,10); K=bnfinit(P,1); pr=idealprimedec(K,31)[1]; gc=gcharinit(K,idealpow(K,pr,2));')
targets={311:[1, 83, 2990, 63027, 952065, 14528983, 296092215, 6096034467, 89939890690, 776461002803, 2909390022551],
         373:[1, 114, 6493, 247105, 6994368, 153003937, 2608899264, 34379471545, 336954994681, 2206684165074, 7220115733093]}
def esym(vals):
    c=[1]
    for v in vals:
        c=[ (c[i] if i<len(c) else 0) - (v*c[i-1] if i>0 else 0) for i in range(len(c)+1)]
    return c
def tnorm(q):  # normalized target: prod(1 - (alpha/sqrt q) X) ; target poly T^10+c1T^9.. = prod(T - (-alpha))?
    c=targets[q]; return [c[k]/q**(k/2) for k in range(11)]
primes={q:pari(f'idealprimedec(K,{q})') for q in targets}
found=[]
for typ in itertools.product([[1,0],[0,1]],repeat=5):
    if typ[0]!=[1,0]: continue  # conj symmetry handled by testing conj values
    base=pari('gcharalgebraic')(pari('gc'),pari(str(list(typ))))
    if len(base)==0: continue
    base=base[0]
    for a in range(93):
      for b in range(3):
        chi=base.Vec(); chi[0]+=a; chi[1]+=b
        chi=pari(chi).Col()
        ok=True
        for q in targets:
            vals=[complex(pari.gchareval(pari('gc'),chi,P,1)) for P in primes[q]]
            vals=[v/abs(v) for v in vals]
            t=tnorm(q)
            for conj in (False,True):
                vv=[v.conjugate() for v in vals] if conj else vals
                c=esym(vv)
                # target poly coefficients c_k correspond to prod(T+alpha): e_k(alpha)=c_k  -> e_k(-alpha) = (-1)^k c_k
                if all(abs(c[k]-(t[k])) < 1e-6 for k in range(11)): break
            else: ok=False
            if not ok: break
        if ok: found.append((typ,a,b,str(chi)))
print(len(found)); [print(f) for f in found]
