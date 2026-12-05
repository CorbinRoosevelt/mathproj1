# Abstract test of Lemma 5 (Bartolome-Mihailescu v4): A = prime of degree 1 over q, z = q.
# beta(t) = normalized Jacobi number generating A^t, for t = t1+t2 in J_1 (t != N).
# Look for primes r (r != p,q) with beta(t) == rational (mod r)  [i.e. beta == sigma beta mod r for all sigma],
# and check whether beta(t) == z^k (mod r).
import sys, itertools, math
from bmcheck import fueter, act, phi, add
p=int(sys.argv[1]); nq=int(sys.argv[2]) if len(sys.argv)>2 else 30
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def red(v):  # reduce length-p vector (coeffs of zeta^0..zeta^{p-1}) to basis 1..zeta^{p-2}
    return [v[i]-v[p-1] for i in range(p-1)]
def mul(a,b):
    c=[0]*p
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: c[(i+j)%p]+=x*y
    return c
def gal(v,s):  # sigma_s : zeta -> zeta^s
    w=[0]*p
    for i,x in enumerate(v): w[i*s%p]+=x
    return w
def jac(q,ind,a,b):  # -sum chi^a(x) chi^b(1-x), chi(x)=zeta^{ind(x)}
    v=[0]*p
    for x in range(2,q):
        v[(a*ind[x]+b*ind[(1-x)%q])%p]-=1
    return v
def normalize(v):
    # find sign and zeta-power so that v == 1 mod lambda^2: f(1)==1 mod p and f'(1)==0 mod p
    for sgn in (1,-1):
        for j in range(p):
            w=[0]*p
            for i,x in enumerate(v): w[(i+j)%p]+=sgn*x
            f1=sum(w); d1=sum(i*x for i,x in enumerate(w))
            if f1%p==1 and d1%p==0: return w
    raise Exception("no normalization")
# J_1 elements as pairs
F={}
for n in range(1,(p+1)//2):
    for s in range(1,p):
        F[tuple(sorted(act(p,s,fueter(p,n)).items()))]=(s,n)
pairs=[]
for (k1,(s1,n1)),(k2,(s2,n2)) in itertools.combinations_with_replacement(F.items(),2):
    t=add(dict(k1),dict(k2))
    if phi(p,t)!=0 or all(t.get(c,0)==1 for c in range(1,p)): continue
    pairs.append(((s1,n1),(s2,n2)))
print("p",p,"J_1 pairs (t!=N):",len(pairs))
qs=[q for q in range(p+1,10**6,p) if isprime(q)][:nq]
hits=0; total=0
for q in qs:
    g=next(g for g in range(2,q) if all(pow(g,(q-1)//d,q)!=1 for d in range(2,q) if (q-1)%d==0 and isprime(d)))
    ind=[0]*q; x=1
    for e in range(q-1): ind[x]=e%p*0+ (e*1)%p if False else e; x=x*g%q
    ind=[ (e*1) for e in ind]
    # p-th power residue character: chi(x)=zeta^{ind(x)*(q-1)/p ... } -> exponent ind(x) mod p after scaling
    ind=[ (e % (q-1)) for e in ind]
    indp=[ (e % p) for e in ind]  # chi(g)=zeta, since (q-1)/p-th power map; fine up to choice of chi
    J={}
    for (s,n) in set(x for pr in pairs for x in pr):
        J[(s,n)]=normalize(gal(jac(q,indp,1,n),s))
    for (a,b) in pairs:
        beta=mul(J[a],J[b])
        bb=mul(beta,gal(beta,p-1))
        assert red(bb)==[q*q]+[0]*(p-2), ("norm",q)
        r=red(beta)
        cont=math.gcd(*r[1:])           # beta rational mod r  <=> r | cont
        cont2=math.gcd(cont, r[0]-q)    # and beta == z mod r
        for P in [p,q]:
            while cont%P==0 and cont>0: cont//=P
            while cont2%P==0 and cont2>0: cont2//=P
        total+=1
        if cont>1:
            hits+=1
            print(f"  q={q} t={a}+{b}: beta rational mod {cont}; beta==z^k mod gcd {cont2}")
print("tested",total,"cases; rational-mod-r hits:",hits)
