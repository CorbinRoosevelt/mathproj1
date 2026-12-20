#!/usr/bin/env python3
"""Finite-prime Stoll sieve for the 11/61 genus-five curve.

H0 is bounded by the product of the five quotient Kummer groups:
  E0 x E0 x EH x E3 x E3.
The E0 and E3 groups are exact Mordell-Weil/2 images (orders 16 and 8);
the EH factor is the certified 32-element full-2-Selmer superset from
11_61_eh_full_2selmer_upper.py.  Thus |H0_coarse| <= 2^19.

For each good prime p, enumerate every point of C(F_p), evaluate all five
quotient Kummer maps, and intersect H0 with the resulting local image.
The projective charts a!=0 and a=0 cover C(F_p); the latter are exactly
the P0 sign-orbit boundary.  The b=0 chart is handled symmetrically.
All maps are basepoint-normalized so pi_j(P0)=O.

The five good primes 13,19,23,29,31 reduce H0_coarse to exactly the
basepoint-normalized images of the known P0 and P1 sign-orbits.  This is a
finite local upper-bound proof, not a heuristic search.
"""
from fractions import Fraction as F
from itertools import product
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SIGN_PATH=ROOT/"scripts"/"11_61_stoll_sign_orbit_kummer.py"
spec=spec_from_file_location("sign_orbit_11_61",SIGN_PATH)
sign_orbit=module_from_spec(spec)
spec.loader.exec_module(sign_orbit)

FACTORS=("Ea","Eb","EH","EM","EN")
E0_ROOTS=(0,435600,-13395600)
EH_ROOTS=(0,14641,-13831200)
E3_ROOTS=(0,121,-3600)
ROOTS=(E0_ROOTS,E0_ROOTS,EH_ROOTS,E3_ROOTS,E3_ROOTS)

E0_BASIS=(
    (-1,-1,1),
    (1,3842,3842),
    (-671,-22,122),
    (1,34,34),
)
E3_BASIS=(
    (22,671,122),
    (-22,-671,122),
    (5,1,5),
)
EH_UPPER=(
    (-105655,-671,585905),(-21131,-671,117181),
    (-19210,-1,19210),(-12430,-671,68930),
    (-3842,-1,3842),(-2486,-671,13786),
    (-935,-671,5185),(-565,-1,565),
    (-187,-671,1037),(-170,-1,170),
    (-113,-1,113),(-110,-671,610),
    (-34,-1,34),(-22,-671,122),
    (-5,-1,5),(-1,-1,1),
    (1,1,1),(5,1,5),
    (22,671,122),(34,1,34),
    (110,671,610),(113,1,113),
    (170,1,170),(187,671,1037),
    (565,1,565),(935,671,5185),
    (2486,671,13786),(3842,1,3842),
    (12430,671,68930),(19210,1,19210),
    (21131,671,117181),(105655,671,585905),
)
BASE_RAW=(
    (-671,-21131,117181),
    (-1,-1,1),
    (1,1,1),
    (22,671,122),
    (1,1,1),
)
PRIMES=(13,19,23,29,31)


def squareclass(q):
    q=F(q)
    if q==0:raise ValueError("zero is not a squareclass")
    def fac(n):
        n=abs(int(n));out={};p=2
        while p*p<=n:
            while n%p==0:out[p]=out.get(p,0)+1;n//=p
            p=3 if p==2 else p+2
        if n>1:out[n]=out.get(n,0)+1
        return out
    par={}
    for p,e in fac(q.numerator).items():par[p]=par.get(p,0)+e
    for p,e in fac(q.denominator).items():par[p]=par.get(p,0)+e
    d=1
    for p,e in par.items():
        if e&1:d*=p
    return -d if q<0 else d


def mul_triple(a,b):
    return tuple(squareclass(x*y) for x,y in zip(a,b))


def span(gens):
    out={(1,1,1)}
    for g in gens:
        out|={mul_triple(x,g) for x in tuple(out)}
    return out


def span_product(gens):
    out={tuple((1,1,1) for _ in range(5))}
    for g in gens:
        out|={tuple(mul_triple(x[j],g[j]) for j in range(5))
              for x in tuple(out)}
    return out


def roots_mod_p(p):
    out={}
    for x in range(p):out.setdefault(x*x%p,[]).append(x)
    return out


def legendre_bit(x,p):
    x%=p
    assert x!=0
    return 0 if pow(x,(p-1)//2,p)==1 else 1


def kummer_fp(x,roots,p):
    if x is None:
        return (0,0,0)
    x%=p
    rr=tuple(r%p for r in roots)
    if x in rr:
        i=rr.index(x);out=[]
        for j,r in enumerate(rr):
            if i==j:
                k,l=[z for z in range(3) if z!=i]
                out.append(legendre_bit((rr[i]-rr[k])*(rr[i]-rr[l]),p))
            else:
                out.append(legendre_bit(rr[i]-r,p))
        return tuple(out)
    return tuple(legendre_bit(x-r,p) for r in rr)


def curve_points_mod_p(p):
    """All C(F_p) points, using a=1 or b=1 projective charts."""
    roots=roots_mod_p(p)
    points=set()
    for t in range(p):
        values=(t,(1+t)%p,(3721+121*t)%p,(121+3721*t)%p)
        lists=[roots.get(v,[]) for v in values]
        if any(not L for L in lists):continue
        for b,h,m,n in product(*lists):
            points.add((1,b,h,m,n))
    for h in roots[1%p]:
        for m in roots[121%p]:
            for n in roots[3721%p]:
                points.add((0,1,h,m,n))
    return points




def checked_kummer_fp(x,roots,p):
    raw=kummer_fp(x,roots,p)
    assert raw[0]^raw[1]^raw[2]==0
    if x is not None:
        rhs=(x%p)*((x-roots[1])%p)*((x-roots[2])%p)%p
        assert rhs in roots_mod_p(p), (p,x,roots,rhs)
    return raw


def curve_points_mod_p_direct(p):
    """Independent brute-force enumeration in the a=1 chart."""
    points=set()
    for b,h,m,n in product(range(p),repeat=4):
        t=b*b%p
        if h*h%p!=(1+t)%p:continue
        if m*m%p!=(3721+121*t)%p:continue
        if n*n%p!=(121+3721*t)%p:continue
        points.add((1,b,h,m,n))
    roots=roots_mod_p(p)
    for h in roots[1%p]:
        for m in roots[121%p]:
            for n in roots[3721%p]:
                points.add((0,1,h,m,n))
    return points


def raw_factor_kummer(P,factor,p):
    a,b,H,M,N=P
    inv11=pow(11,-1,p)
    inv61=pow(61,-1,p)

    if factor=="Eb":
        if a%p==0:
            h=H%p;m=M*inv11%p;n=N*inv61%p
            if m==h:x=0 if n==h else -13395600
            else:x=435600 if n==h else None
        else:
            D=(M-11*H)%p
            B=61*(2662*N*D+7381*D*D)%p
            F0=(B-13395600*121*a*a)%p
            x=F0*pow((242*a*a)%p,-1,p)%p
        return checked_kummer_fp(x,E0_ROOTS,p)

    if factor=="Ea":
        if b%p==0:
            h=H%p;m=M*inv61%p;n=N*inv11%p
            if n==h:x=0 if m==h else -13395600
            else:x=435600 if m==h else None
        else:
            D=(N-11*H)%p
            B=61*(2662*M*D+7381*D*D)%p
            F0=(B-13395600*121*b*b)%p
            x=F0*pow((242*b*b)%p,-1,p)%p
        return checked_kummer_fp(x,E0_ROOTS,p)

    if factor=="EH":
        D=(M-11*b)%p
        if D==0:
            h=H*pow(b,-1,p)%p
            m=M*inv11*pow(b,-1,p)%p
            n=N*inv61*pow(b,-1,p)%p
            if m==1:x=None if n==1 else 0
            else:x=-13831200 if n==1 else 14641
        else:
            Q=(1331*M+226981*N+13831200*b)%p
            x=11*Q*pow(D,-1,p)%p
        return checked_kummer_fp(x,EH_ROOTS,p)

    if factor=="EN":
        D=(M-11*b)%p
        if D==0:
            h=H*pow(b,-1,p)%p
            m=M*inv11*pow(b,-1,p)%p
            if m==1:x=None if h==1 else 0
            else:x=-3600 if h==1 else 121
        else:
            x=(40931*H+121*M+39600*b)*pow(D,-1,p)%p
        return checked_kummer_fp(x,E3_ROOTS,p)

    if factor=="EM":
        D=(N-11*a)%p
        if D==0:
            h=H*pow(a,-1,p)%p
            n=N*inv11*pow(a,-1,p)%p
            if n==1:x=None if h==1 else 0
            else:x=-3600 if h==1 else 121
        else:
            x=(40931*H+121*N+39600*a)*pow(D,-1,p)%p
        return checked_kummer_fp(x,E3_ROOTS,p)

    raise ValueError(factor)


def basepoint_bits(p):
    return tuple(tuple(legendre_bit(q,p) for q in t) for t in BASE_RAW)


def local_image_codes(p):
    base=basepoint_bits(p)
    image=set()
    points=curve_points_mod_p(p)
    assert points==curve_points_mod_p_direct(p), p
    for P in points:
        code=0
        for j,f in enumerate(FACTORS):
            raw=raw_factor_kummer(P,f,p)
            # Stoll origin: translate each quotient so pi_j(P0)=O.
            first=raw[0]^base[j][0]
            second=raw[1]^base[j][1]
            code|=(first | (second<<1))<<(2*j)
        image.add(code)
    return image,len(points)


def group_local_codes(group,p):
    return [
        legendre_bit(t[0],p) | (legendre_bit(t[1],p)<<1)
        for t in group
    ]


def decode_id(idx):
    i4=idx%8;idx//=8
    i3=idx%8;idx//=8
    i2=idx%32;idx//=32
    i1=idx%16;idx//=16
    i0=idx
    return (i0,i1,i2,i3,i4)


def candidate_local_code(idx,maps):
    inds=decode_id(idx)
    code=0
    for j,i in enumerate(inds):
        code|=maps[j][i]<<(2*j)
    return code


def relative_image(orbit,h,m,n,base):
    _,_,raw=sign_orbit.point_data(orbit,h,m,n)
    return tuple(tuple(squareclass(q*bq) for q,bq in zip(t,bt))
                 for t,bt in zip(raw,base))


def main():
    E0=sorted(span(E0_BASIS))
    E3=sorted(span(E3_BASIS))
    EH=sorted(EH_UPPER)
    assert len(E0)==16 and len(E3)==8 and len(EH)==32
    assert span(EH)==set(EH)
    assert all(squareclass(t[0]*t[1]*t[2])==1 for t in EH)
    groups=(E0,E0,EH,E3,E3)
    radices=tuple(len(g) for g in groups)
    total=1
    for n in radices:total*=n
    assert total==524288

    # Check that the raw P0 translation classes are elements of the
    # corresponding Mordell-Weil/2 groups.
    for g,t in zip(groups,BASE_RAW):
        assert t in g

    # Construct Stoll's H1 from the P0 A-orbit, then adjoin the P1 coset.
    base_raw=sign_orbit.point_data("P0",1,1,1)[2]
    assert tuple(base_raw)==BASE_RAW
    p0_images=[
        relative_image("P0",h,m,n,base_raw)
        for h,m,n in product((1,-1),repeat=3)
    ]
    p1_images=[
        relative_image("P1",h,m,n,base_raw)
        for h,m,n in product((1,-1),repeat=3)
    ]
    H1_P0=span_product((
        relative_image("P0",1,1,-1,base_raw),
        relative_image("P0",1,-1,1,base_raw),
    ))
    assert len(H1_P0)==4 and set(p0_images)==H1_P0
    H1_known=span_product((
        relative_image("P0",1,1,-1,base_raw),
        relative_image("P0",1,-1,1,base_raw),
        relative_image("P1",1,1,1,base_raw),
    ))
    assert len(H1_known)==8
    assert set(p1_images).isdisjoint(H1_P0)
    assert all(tuple(mul_triple(x[j],p1_images[0][j]) for j in range(5))
               in H1_P0 for x in p1_images)

    survivors=list(range(total))
    expected_counts={13:(24,6,3072),19:(16,8,32),23:(32,12,16),
                     29:(24,4,16),31:(48,16,8)}
    for p in PRIMES:
        local,point_count=local_image_codes(p)
        maps=[group_local_codes(g,p) for g in groups]
        survivors=[
            idx for idx in survivors
            if candidate_local_code(idx,maps) in local
        ]
        expected_points,expected_image,expected_survivors=expected_counts[p]
        assert point_count==expected_points,(p,point_count)
        assert len(local)==expected_image,(p,len(local))
        assert len(survivors)==expected_survivors,(p,len(survivors))
        print(f"p={p}: #C(F_p)={point_count}, local image={len(local)}, H0 survivors={len(survivors)}")

    final=set()
    for idx in survivors:
        inds=decode_id(idx)
        final.add(tuple(groups[j][i] for j,i in enumerate(inds)))
    assert final==H1_known
    assert len(final)==8
    assert H1_P0.issubset(final)
    print("Coarse H0 product bound:",total,"=2^19")
    print("Stoll H1 from P0 A-orbit:",len(H1_P0),"=2^2")
    print("P1 contributes one additional H1_P0 coset.")
    print("H0 intersected with local images at 13,19,23,29,31:",len(final))
    print("Exact equality with the two known sign-orbit images: PASS")
    print("PASS: no further Kummer cosets survive the five-prime local sieve.")
    print("BOUNDARY: additional rational points within these two cosets still require Prym-cover analysis.")


if __name__=="__main__":
    main()
