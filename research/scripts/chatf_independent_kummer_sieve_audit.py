#!/usr/bin/env python3
"""Independent standard-library audit of the 11/61 product Kummer sieve.

This file deliberately does not import either repository audit script. It
reconstructs supported squareclasses, finite congruence supersets,
finite-field local images, and the final product intersection.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, lcm, prod

ROOTS = {
    "E0": (0, 435600, -13395600),
    "E2": (0, -(3721**2), -(121**2)),
    "E3": (0, -121, -3721),
}
EXPONENTS = {2: 8, 3: 4, 5: 4, 11: 4, 17: 3, 61: 3, 113: 3}
QUOTIENT_CURVES = ("E0", "E0", "E2", "E3", "E3")
PERMS = ((2,1,0), (2,0,1), (0,1,2), (0,2,1), (0,1,2))
SELECTED = {0:(2,3,4), 1:(2,3,4), 2:(0,1,3), 3:(0,1,2), 4:(0,1,2)}
V=(0,1,1,121,3721); W=(1,0,1,3721,121); COL=tuple(zip(V,W))
P0=(0,1,1,11,61); P1=(1,0,1,61,11)
GLOBAL_DIRECTIONS = {
    (0,2):(0,-8,2), (0,3):(-8,-4,-4), (0,4):(-6,5,-5),
    (1,2):(-1,-6,-6), (1,3):(-8,-8,-8), (1,4):(-1,-6,-6),
    (2,3):(-8,0,-8), (2,4):(-1,0,-5),
}
LOCAL_DIRECTIONS = {
  7:{(0,2):(-12,-12,-10),(0,3):(-12,-11,-10),(0,4):(-12,-11,-10),
     (1,2):(-12,-12,-10),(1,3):(-12,-12,-12),(1,4):(-12,-12,-12),
     (2,3):(-12,-12,-9),(2,4):(-12,-12,-12)},
  19:{(0,2):(-12,-12,-12),(0,3):(-12,-11,-12),(0,4):(-12,-11,-12),
      (1,2):(-12,-12,-12),(1,3):(-12,-12,-12),(1,4):(-12,-12,-12),
      (2,3):(-12,-12,-12),(2,4):(-12,-12,-12)},
  23:{(0,2):(-12,-12,-10),(0,3):(-12,-11,-12),(0,4):(-12,-11,-12),
      (1,2):(-12,-12,-10),(1,3):(-12,-12,-12),(1,4):(-12,-12,-11),
      (2,3):(-12,-12,-10),(2,4):(-12,-12,-10)},
}

def prime_factors(n):
    n=abs(int(n)); out=[]; p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p=3 if p==2 else p+2
    if n>1: out.append(n)
    return out

def factor_parity(n):
    n=abs(int(n)); out={}; p=2
    while p*p<=n:
        while n%p==0: out[p]=out.get(p,0)^1; n//=p
        p=3 if p==2 else p+2
    if n>1: out[n]=out.get(n,0)^1
    return {p:e for p,e in out.items() if e}

def squarefree_part(n):
    f=factor_parity(n)
    d=prod(f) if f else 1
    return -d if n<0 else d

def signed_divisors(n):
    ps=prime_factors(n); out=[]
    for mask in range(1<<len(ps)):
        d=1
        for i,p in enumerate(ps):
            if mask>>i&1: d*=p
        out.extend((d,-d))
    return sorted(set(out))

def candidate_triples(roots):
    g=[(roots[i]-roots[(i+1)%3])*(roots[i]-roots[(i+2)%3]) for i in range(3)]
    allowed=[set(signed_divisors(x)) for x in g]
    triples=[]
    for d1 in allowed[0]:
        for d2 in allowed[1]:
            d3=squarefree_part(d1*d2)
            if d3 in allowed[2]: triples.append((d1,d2,d3))
    return g, sorted(set(triples))

def unit_square(u,p,n):
    if n<=0: return True
    u%=p**n
    if u%p==0: return False
    if p==2:
        return True if n==1 else (u%4==1 if n==2 else u%8==1)
    return pow(u%p,(p-1)//2,p)==1

def twisted_square(n,d,p,k):
    mod=p**k; n%=mod
    if n==0: return True
    v=0; unit=n
    while unit%p==0: v+=1; unit//=p
    dv=1 if d%p==0 else 0
    if v<dv or (v-dv)%2: return False
    rem=k-v
    dunit=d//(p**dv)
    ratio=unit*pow(dunit%p**rem,-1,p**rem)%p**rem
    return unit_square(ratio,p,rem)

def cover_test(d1,d2,d3,delta12,delta13,p,k):
    mod=p**k
    # z0 unit chart: scale to z0=1.
    for t in range(mod):
        t2=t*t%mod
        n2=(d1*t2-delta12)%mod; n3=(d1*t2-delta13)%mod
        if twisted_square(n2,d2,p,k) and twisted_square(n3,d3,p,k):
            return True
    # Remaining primitive chart: z1=1 and z0 divisible by p.
    for s in range(p**(k-1)):
        z0=p*s; z02=z0*z0%mod
        n2=(d1-delta12*z02)%mod; n3=(d1-delta13*z02)%mod
        if twisted_square(n2,d2,p,k) and twisted_square(n3,d3,p,k):
            return True
    return False

def survivors(name):
    roots=ROOTS[name]; g,cs=candidate_triples(roots)
    ps=sorted(set().union(*(set(prime_factors(x)) for x in g)))
    out=set()
    for d1,d2,d3 in cs:
        if all(cover_test(d1,d2,d3,roots[1]-roots[0],roots[2]-roots[0],p,EXPONENTS[p]) for p in ps):
            out.add((d1,d2,d3))
    return g,cs,out,ps

def conic_data(i,j):
    ks=[k for k in range(5) if k not in (i,j)]
    det=lambda x,y:x[0]*y[1]-x[1]*y[0]
    c={ks[0]:det(COL[ks[1]],COL[ks[2]]),
       ks[1]:det(COL[ks[2]],COL[ks[0]]),
       ks[2]:det(COL[ks[0]],COL[ks[1]])}
    assert sum(c[k]*V[k] for k in ks)==sum(c[k]*W[k] for k in ks)==0
    return ks,c

def tangent(i,j,direction):
    ks,c=conic_data(i,j)
    den=sum(c[k]*direction[r]**2 for r,k in enumerate(ks))
    num=sum(c[k]*P0[k]*direction[r] for r,k in enumerate(ks))
    assert den and num
    lam=F(-2*num,den)
    R={k:F(P0[k])+lam*direction[r] for r,k in enumerate(ks)}
    ell={k:F(c[k])*R[k] for k in ks}
    assert sum(c[k]*R[k]**2 for k in ks)==0
    assert sum(ell[k]*R[k] for k in ks)==0
    return ks,c,R,ell

def ell_value(pair,P,tangents):
    ks,c,R,ell=tangents[tuple(sorted(pair))]
    return sum(ell[k]*P[k] for k in ks)

def squareclass(q):
    q=F(q); f=factor_parity(q.numerator)
    for p,e in factor_parity(q.denominator).items(): f[p]=f.get(p,0)^1
    d=prod(p for p,e in f.items() if e) if any(f.values()) else 1
    return -d if q<0 else d

def selected_triple(i,P,tangents):
    js=SELECTED[i]; j0=js[0]
    base=ell_value((i,j0),P0,tangents); vals=[]
    for j in js[1:]:
        num=ell_value((i,j),P,tangents)*base
        den=ell_value((i,j0),P,tangents)*ell_value((i,j),P0,tangents)
        assert num and den
        vals.append(squareclass(F(num,den)))
    vals.append(squareclass(F(vals[0]*vals[1])))
    return tuple(vals)

def sign_orbit(P):
    nz=[i for i,x in enumerate(P) if x]
    out=[]
    for signs in product((1,-1),repeat=len(nz)-1):
        q=list(P)
        for i,s in zip(nz[1:],signs): q[i]*=s
        out.append(tuple(q))
    return out

def roots_mod(n,p):
    return [x for x in range(p) if (x*x-n)%p==0]

def points_mod_p(p):
    pts=set()
    for t in range(p):
        vals=((1+t*t)%p,(3721+121*t*t)%p,(121+3721*t*t)%p)
        rr=[roots_mod(x,p) for x in vals]
        if all(rr):
            for h,m,n in product(*rr): pts.add((1,t,h,m,n))
    rr=[roots_mod(1,p),roots_mod(121,p),roots_mod(3721,p)]
    if all(rr):
        for h,m,n in product(*rr): pts.add((0,1,h,m,n))
    return pts

def normalize_coeff(c):
    den=1
    for x in c.values(): den=lcm(den,F(x).denominator)
    z={k:int(F(x)*den) for k,x in c.items()}
    g=0
    for x in z.values(): g=gcd(g,abs(x))
    return {k:x//g for k,x in z.items()}

def modq(q,p):
    q=F(q)
    if q.denominator%p==0: return None
    return q.numerator%p*pow(q.denominator%p,-1,p)%p

def legendre(a,p):
    a%=p
    assert a
    z=pow(a,(p-1)//2,p)
    assert z in (1,p-1)
    return 0 if z==1 else 1

def local_tangent(i,j,p,direction):
    ks,c0=conic_data(i,j); c=normalize_coeff(c0)
    den=sum(c[k]*direction[r]**2 for r,k in enumerate(ks))
    num=sum(c[k]*P0[k]*direction[r] for r,k in enumerate(ks))
    assert den and num
    lam=F(-2*num,den)
    R={k:F(P0[k])+lam*direction[r] for r,k in enumerate(ks)}
    ell={k:F(c[k])*R[k] for k in ks}
    assert sum(c[k]*R[k]**2 for k in ks)==0
    assert sum(ell[k]*R[k] for k in ks)==0
    return ks,c,R,ell

def local_vector(P,p,tangents):
    bits=[]
    for i,js in SELECTED.items():
        j0=js[0]
        def ev(j,Q):
            ks,c,R,ell=tangents[tuple(sorted((i,j)))]
            return modq(sum(ell[k]*Q[k] for k in ks),p)
        b0=ev(j0,P0); assert b0 not in (None,0)
        for j in js[1:]:
            fp=ev(j,P); f0=ev(j,P0); gp=ev(j0,P)
            assert None not in (fp,f0,gp) and fp and f0 and gp
            val=fp*b0*pow(gp*f0%p,-1,p)%p
            bits.append(legendre(val,p))
    return sum(b<<i for i,b in enumerate(bits))

def encode_sc(d):
    basis=(-1,2,11,17,61,113)
    f=factor_parity(abs(d)); out=0
    assert set(f).issubset(set(basis[1:]))
    for j,p in enumerate(basis):
        bit=int(d<0) if p==-1 else f.get(p,0)
        out |= bit<<j
    return out

def encode_global(P,tangents):
    out=0; pos=0
    for i in range(5):
        tri=selected_triple(i,P,tangents)
        for d in tri[:2]:
            z=encode_sc(d)
            for j in range(6):
                out |= ((z>>j)&1)<<pos; pos+=1
    return out

def rank(vectors):
    piv={}
    for v in vectors:
        x=v
        while x:
            p=x.bit_length()-1
            if p in piv: x^=piv[p]
            else: piv[p]=x; break
    return len(piv)

def main():
    allsets={}
    for name in ("E0","E2","E3"):
        g,cands,S,ps=survivors(name)
        for x in S:
            for y in S:
                assert tuple(squarefree_part(a*b) for a,b in zip(x,y)) in S
        assert (1,1,1) in S
        allsets[name]=S
        print(f"{name}: {len(cands)} candidates -> {len(S)} survivors at {ps}; closure=True")

    global_t={pair:tangent(*pair,d) for pair,d in GLOBAL_DIRECTIONS.items()}
    O0,O1=sign_orbit(P0),sign_orbit(P1)
    for i,name in enumerate(QUOTIENT_CURVES):
        known=[selected_triple(i,P,global_t) for P in O0+O1]
        valid=[q for q in permutations(range(3)) if all(tuple(t[j] for j in q) in allsets[name] for t in known)]
        assert valid==[PERMS[i]],(i,valid)
    print("coordinate permutations:",PERMS)

    local_images={}
    for p in (7,19,23):
        pts=points_mod_p(p); tang={}
        for i,js in SELECTED.items():
            for j in js:
                pair=tuple(sorted((i,j)))
                if pair not in tang:
                    tang[pair]=local_tangent(i,j,p,LOCAL_DIRECTIONS[p][pair])
        evaluations=0
        for (i,j),(ks,c,R,ell) in tang.items():
            assert all(modq(R[k],p) is not None for k in ks)
            assert all(modq(ell[k],p) is not None for k in ks)
            for P in pts:
                assert modq(sum(ell[k]*P[k] for k in ks),p) not in (None,0)
                evaluations+=1
        image={local_vector(P,p,tang) for P in pts}
        local_images[p]=image
        print(f"p={p}: points={len(pts)}, tangents={len(tang)}, evaluations={evaluations}, image={len(image)} masks={sorted(image)}")

    selected_sets=[]
    for i,name in enumerate(QUOTIENT_CURVES):
        perm=PERMS[i]; inv=[perm.index(j) for j in range(3)]
        selected_sets.append({tuple(s[inv[j]] for j in range(3)) for s in allsets[name]})
    cand_data=[[(t,{p:legendre(t[0],p)|(legendre(t[1],p)<<1) for p in (7,19,23)}) for t in S] for S in selected_sets]
    combos=list(product(*cand_data))
    print("product candidates:",len(combos))
    for p in (7,19,23):
        kept=[]
        for combo in combos:
            mask=0
            for i,(_t,parts) in enumerate(combo): mask|=parts[p]<<(2*i)
            if mask in local_images[p]: kept.append(combo)
        combos=kept
        print(f"after p={p}: {len(combos)}")
    surviving={tuple(x[0] for x in combo) for combo in combos}
    known={tuple(selected_triple(i,P,global_t) for i in range(5)) for P in O0+O1}
    assert surviving==known and len(known)==8
    im0={encode_global(P,global_t) for P in O0}
    im1={encode_global(P,global_t) for P in O1}
    v1=encode_global(P1,global_t)
    assert len(im0)==4 and rank(im0)==2 and len(im1)==4
    assert all((x^v1) in im0 for x in im1) and v1 not in im0
    print("final tuple equality=True; known image sizes=4+4; H1 rank=2; union rank=3")

if __name__=="__main__":
    main()
