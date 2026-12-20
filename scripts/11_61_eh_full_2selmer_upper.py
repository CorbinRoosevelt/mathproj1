#!/usr/bin/env python3
"""A certified finite superset for the full 2-Selmer group of E_H.

E_H has full rational 2-torsion with roots 0,14641,-13831200.  A full
2-covering class is a triple (d1,d2,d3) of squareclasses with product 1.
The three coordinates are supported on primes dividing the corresponding
root differences.  The first coordinate must lie in the exact 32-element
first-isogeny Selmer group already certified by
research/scripts/11_61_eh_exact_selmer_local.py.

This script imposes the necessary F_p-solubility conditions at every bad
prime p<=113 on the two-quadrics model.  A class with no F_p point cannot
have a Q_p point, so the survivors are a rigorous superset of Sel_2(E_H).
For p>113 the covering has good reduction and the Hasse bound supplies an
F_p point.  Singular/bad-prime survivors are retained (not assumed soluble).
"""
from itertools import product

E2 = 14641
E3 = -13831200
BAD = (2, 3, 5, 11, 17, 61, 113)
D1_SUPPORT = (2, 3, 5, 11, 17, 113)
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


def local_mod_p(d1,d2,d3,p):
    """Necessary projective F_p-solubility of the two quadrics.

    d1 U1^2 - d2 U2^2 = 14641 Z^2
    d1 U1^2 - d3 U3^2 = -13831200 Z^2.
    """
    sq={x*x%p for x in range(p)}
    a=d1%p;b=d2%p;c=d3%p
    e2=E2%p;e3=E3%p
    # Chart Z=1. Enumerate U1^2; the other two square variables
    # are then determined if their coefficients are units.
    invb=pow(b,-1,p) if b else None
    invc=pow(c,-1,p) if c else None
    for u1sq in sq:
        v=a*u1sq%p
        rhs2=(v-e2)%p
        if b:
            if rhs2*invb%p not in sq:continue
        elif rhs2:
            continue
        rhs3=(v-e3)%p
        if c:
            if rhs3*invc%p not in sq:continue
        elif rhs3:
            continue
        return True
    # Chart Z=0.  If one coefficient vanishes, its coordinate alone
    # gives a nonzero projective solution.  Otherwise all d_i must be
    # in the same squareclass; since d1*d2*d3 is a square, this means
    # all three are squares.
    if a==0 or b==0 or c==0:
        return True
    return a in sq and b in sq and c in sq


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
    survivors=[t for t in candidates
               if all(local_mod_p(*t,p) for p in BAD)]
    assert all(d1 in FIRST_SELmer for d1,_,_ in survivors)
    assert all(prime_support(d3).issubset(set(D3_SUPPORT))
               for _,_,d3 in survivors)
    print("Full E_H 2-Selmer candidate triples before local tests:",len(candidates))
    print("Surviving triples after necessary F_p tests at",BAD,":",len(survivors))
    print("These triples are a certified superset, not asserted to be all locally soluble.")
    for triple in survivors:
        print(triple)
    print("BOUNDARY: exact H_EH^2 set still requires p-adic tests for singular survivors.")


if __name__=="__main__":
    main()
