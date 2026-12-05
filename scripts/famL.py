# For prime p, all classes of Fermat quotients y^p = x^r (1-x)^s (up to scaling and S3),
# identify the Jacobi-sum Hecke character in PARI's gchar group and compute the central L-value.
import sys, cmath, itertools, cypari2
p=int(sys.argv[1]); bits=int(sys.argv[2]) if len(sys.argv)>2 else 40
pari=cypari2.Pari(); pari.allocatemem(8*10**9); pari.set_real_precision(30)
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
# classes
seen=set(); classes=[]
for r in range(1,p):
    for s in range(1,p):
        t=(-r-s)%p
        if t==0: continue
        orb=set()
        for h in range(1,p):
            for perm in itertools.permutations((r*h%p,s*h%p,t*h%p)):
                orb.add(perm[:2])
        key=min(orb)
        if key in seen: continue
        seen.add(key); classes.append(key)
print("p",p,"classes",classes,flush=True)
pari(f'bnf=bnfinit(polcyclo({p},x),1); pr=idealprimedec(bnf,{p})[1]; gc=gcharinit(bnf,idealpow(bnf,pr,2));')
print("cyc",pari('gc.cyc'),flush=True)
qs=[q for q in range(p+1,4000,p) if isprime(q) and q%p==1][:3]
def jac(q,r,s):
    g=int(pari(f'znprimroot({q})').lift()); log=[0]*q; x=1
    for k in range(q-1): log[x]=k; x=x*g%q
    out=[]
    for j in range(1,p):
        J=sum(cmath.exp(2j*cmath.pi*((j*r*log[x]+j*s*log[(1-x)%q])*((q-1)//p)%(q-1))/(q-1)) for x in range(2,q))
        out.append(-J/q**0.5)
    return out
def msclose(A,B):
    B=list(B)
    for a in A:
        k=min(range(len(B)),key=lambda i:abs(B[i]-a))
        if abs(B[k]-a)>1e-6: return False
        B.pop(k)
    return True
primes={q:pari(f'idealprimedec(bnf,{q})') for q in qs}
cyc=[int(c) for c in pari('gc.cyc')]
nfin=sum(1 for c in cyc if c!=0)
r2=(p-1)//2
for (r,s) in classes:
    targets={q:jac(q,r,s) for q in qs}
    hit=None
    for typ in itertools.product([[1,0],[0,1]],repeat=r2):
        base=pari.gcharalgebraic(pari('gc'),pari(str([list(t) for t in typ])))
        if len(base)==0: continue
        base=base[0]
        for tw in itertools.product(*[range(c) for c in cyc[:nfin]]):
            v=base.Vec()
            for i,a in enumerate(tw): v[i]+=a
            chi=pari(v).Col()
            ok=True
            for q in qs:
                vals=[complex(pari.gchareval(pari('gc'),chi,P,1)) for P in primes[q]]
                vals=[z/abs(z) for z in vals]
                if not msclose(vals,targets[q]): ok=False;break
            if ok: hit=chi;break
        if hit is not None: break
    if hit is None: print((r,s),"no match"); continue
    pari(f'L=lfuncreate([gc,{hit}])')
    k=pari('lfunparams(L)[2]')
    cost=pari(f'lfuncost(L,[],{bits})')
    print((r,s),"chi",hit,"k",k,"cost",cost,flush=True)
    if int(cost[0])>3*10**8: print("   too costly"); continue
    val=pari(f'localbitprec({bits}); lfun(L,{k}/2)')
    rr=pari(f'localbitprec({bits}); lfunrootres(L)[3]')
    chk=pari(f'localbitprec({bits}); lfuncheckfeq(L)')
    print("   feq check (bits)",chk)
    print(f"   W={rr}  L(center)={val}",flush=True)
