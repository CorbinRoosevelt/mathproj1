#!/usr/bin/env python3
"""A certified finite superset for the full 2-Selmer group of E_H.

E_H has full rational 2-torsion with roots 0,14641,-13831200.  A full
2-covering class is a triple (d1,d2,d3) of squareclasses with product 1.
The three coordinates are supported on primes dividing the corresponding
root differences.  The first coordinate must lie in the exact 32-element
first-isogeny Selmer group certified by
research/scripts/11_61_eh_exact_selmer_local.py.

This script imposes necessary projective solubility modulo 8 at 2 and
modulo p^2 at every odd bad prime p<=113.  For odd p it enumerates every
F_p-point of the two-quadrics covering and tests whether that point lifts
to mod p^2 by the exact first-order Taylor system.  A global Selmer class
must pass all these tests.  At p>113 the covering has good reduction and
the Hasse bound supplies an F_p point.  Thus the survivors are a rigorous
superset for Sel_2(E_H); no singular survivor is assumed locally soluble.
"""
from itertools import product

E2 = 14641
E3 = -13831200
BAD_ODD = (3, 5, 11, 17, 61, 113)
D2_SUPPORT = (11, 61)
D3_SUPPORT = (2, 3, 5, 17, 61, 113)
FIRST_SELmer = {
    1,-1,5,-5,22,-22,110,-110,
    34,-34,170,-170,187,-187,935,-935,
    113,-113,565,-565,2486,-2486,12430,-12430,
    3842,-3842,19210,-19210,21131,-21131,105655,-105655,
}


def signed_squarefree_divisors(primes):
    out=[]
    for bits in product((0,1),repeat=len(primes)):
        d=1
        for p,b in zip(primes,bits):
            if b:d*=p
        out.extend((d,-d))
    return out


def squarefree(n):
    sign=-1 if n<0 else 1
    n=abs(n)
    out=1
    p=2
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p;e+=1
        if e&1:out*=p
        p=3 if p==2 else p+2
    if n>1:out*=n
    return sign*out


def prime_support(n):
    n=abs(n);out=set();p=2
    while p*p<=n:
        if n%p==0:
            out.add(p)
            while n%p==0:n//=p
        p=3 if p==2 else p+2
    if n>1:out.add(n)
    return out


def roots_mod_p(p):
    roots={}
    for x in range(p):
        roots.setdefault(x*x%p,[]).append(x)
    return roots


def all_projective_points_mod_p(d1,d2,d3,p):
    """Enumerate every point on the two quadrics in P^3(F_p)."""
    roots=roots_mod_p(p)
    a,b,c=d1%p,d2%p,d3%p
    e2,e3=E2%p,E3%p

    # Z=1 chart.
    for u1 in range(p):
        A=a*u1*u1%p
        rhs2=(A-e2)%p
        rhs3=(A-e3)%p
        if b:
            vals2=roots.get(rhs2*pow(b,-1,p)%p,[])
        else:
            vals2=range(p) if rhs2==0 else []
        if c:
            vals3=roots.get(rhs3*pow(c,-1,p)%p,[])
        else:
            vals3=range(p) if rhs3==0 else []
        for u2,u3 in product(vals2,vals3):
            yield (u1,u2,u3,1)

    # Z=0 chart: d1*U1^2=d2*U2^2=d3*U3^2.
    zero=[a==0,b==0,c==0]
    count=sum(zero)
    if count==1:
        i=zero.index(True)
        P=[0,0,0,0]
        P[i]=1
        yield tuple(P)
    elif count==2:
        i,j=[k for k,z in enumerate(zero) if z]
        for t in range(p):
            P=[0,0,0,0]
            P[i]=1;P[j]=t
            yield tuple(P)
        P=[0,0,0,0]
        P[j]=1
        yield tuple(P)
    elif count==0:
        vals2=roots.get(a*pow(b,-1,p)%p,[])
        vals3=roots.get(a*pow(c,-1,p)%p,[])
        for u2,u3 in product(vals2,vals3):
            yield (1,u2,u3,0)
    else:
        raise AssertionError("all three squareclass coefficients cannot vanish mod p")


def linear_system_consistent(rows,rhs,p):
    A=[[x%p for x in row]+[rhs[i]%p] for i,row in enumerate(rows)]
    r=0
    for col in range(4):
        pivot=next((i for i in range(r,2) if A[i][col]%p),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        inv=pow(A[r][col],-1,p)
        A[r]=[(x*inv)%p for x in A[r]]
        for i in range(2):
            if i!=r and A[i][col]:
                q=A[i][col]
                A[i]=[(x-q*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==2:
            break
    return not any(all(x%p==0 for x in row[:4]) and row[4]%p
                   for row in A)


def point_lifts_mod_p2(d1,d2,d3,p,P):
    u1,u2,u3,z=P
    mod=p*p
    f1=(d1*u1*u1-d2*u2*u2-E2*z*z)%mod
    f2=(d1*u1*u1-d3*u3*u3-E3*z*z)%mod
    assert f1%p==0 and f2%p==0
    rhs=(-f1//p,-f2//p)
    jacobian=(
        (2*d1*u1,-2*d2*u2,0,-2*E2*z),
        (2*d1*u1,0,-2*d3*u3,-2*E3*z),
    )
    return linear_system_consistent(jacobian,rhs,p)


def local_mod_p2(d1,d2,d3,p):
    return any(point_lifts_mod_p2(d1,d2,d3,p,P)
               for P in all_projective_points_mod_p(d1,d2,d3,p))


def local_mod_8(d1,d2,d3):
    for u1,u2,u3,z in product(range(8),repeat=4):
        if u1%2==u2%2==u3%2==z%2==0:
            continue
        if (d1*u1*u1-d2*u2*u2-E2*z*z)%8==0 and \
           (d1*u1*u1-d3*u3*u3-E3*z*z)%8==0:
            return True
    return False


def main():
    d1s=sorted(FIRST_SELmer)
    d2s=signed_squarefree_divisors(D2_SUPPORT)
    candidates=[]
    for d1 in d1s:
        for d2 in d2s:
            d3=squarefree(d1*d2)
            if prime_support(d3).issubset(set(D3_SUPPORT)):
                candidates.append((d1,d2,d3))
    assert len(candidates)==128

    survivors=[]
    for triple in candidates:
        if not local_mod_8(*triple):
            continue
        if all(local_mod_p2(*triple,p) for p in BAD_ODD):
            survivors.append(triple)

    expected=[
        (1,1,1),(3842,1,3842),(5,1,5),(19210,1,19210),
        (21131,671,117181),(12430,671,68930),(-113,-1,113),
        (-110,-671,610),(22,671,122),(34,1,34),(935,671,5185),
        (170,1,170),(565,1,565),(2486,671,13786),
        (105655,671,585905),(187,671,1037),
        (-187,-671,1037),(-105655,-671,585905),
        (-2486,-671,13786),(-565,-1,565),(-170,-1,170),
        (-935,-671,5185),(-34,-1,34),(-22,-671,122),
        (110,671,610),(113,1,113),(-12430,-671,68930),
        (-21131,-671,117181),(-19210,-1,19210),(-1,-1,1),
        (-5,-1,5),(-3842,-1,3842),
    ]
    assert sorted(survivors)==sorted(expected), (survivors,expected)
    assert len(survivors)==32
    print("Full E_H 2-Selmer candidate triples before local tests:",len(candidates))
    print("Survivors after mod-8 and all odd bad-prime mod-p^2 tests:",len(survivors))
    print("These 32 triples are a certified superset for Sel_2(E_H).")
    print("The list is explicit and suitable as the E_H factor of a Stoll H0 upper bound.")
    for triple in sorted(survivors):
        print(triple)
    print("BOUNDARY: singular survivors are not asserted to be locally soluble at every place.")


if __name__=="__main__":
    main()
