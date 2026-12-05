import itertools
def leg(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
def Q(u,l): m=l*l; return ((pow(u,l,m)+1-pow(u+1,l,m))%m)//l
def W(l,r,s):
    u=r*pow(s,-1,l)%l; q=Q(u,l)
    return leg(2,l) if q==0 else -leg(u*(u+1)*q%l,l)
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for p in [p for p in range(7,120) if isprime(p) and p%4==3]:
    seen=set(); out=[]
    for r in range(1,p):
        for s in range(1,p):
            t=(-r-s)%p
            if t==0: continue
            orb={perm[:2] for h in range(1,p) for perm in itertools.permutations((r*h%p,s*h%p,t*h%p))}
            k=min(orb)
            if k in seen: continue
            seen.add(k); out.append((k,W(p,*k)))
    print(p, "classes",len(out)," W=+1:",[k for k,w in out if w==1])
