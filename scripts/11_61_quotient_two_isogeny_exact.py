#!/usr/bin/env python3
"""Exact 2-isogeny Selmer/rank audits for the E0 and E3 quotient classes.

The local sieve in research/scripts/11_61_two_isogeny_local_sieve.py gives
necessary local survivors at every prime <=199.  All bad primes of these
four isogeny models are <=113; at larger good primes, smooth genus-one
reduction and the Hasse bound guarantee a local point.  This script then
exhibits a rational point on every surviving quartic covering.  Consequently
the local survivor sets are the exact isogeny Selmer groups and exact
global Kummer images for these two quotient classes.

No Magma or external CAS is used.
"""
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SIEVE_PATH = ROOT / "research" / "scripts" / "11_61_two_isogeny_local_sieve.py"
spec = spec_from_file_location("sieve_11_61", SIEVE_PATH)
sieve = module_from_spec(spec)
spec.loader.exec_module(sieve)


def quartic_rhs(A, B, d, u, v):
    assert B % d == 0
    return d*u**4 + A*u*u*v*v + (B//d)*v**4


def verify_covering(A, B, d, point):
    u, v, n = point
    rhs = quartic_rhs(A, B, d, u, v)
    assert n*n == rhs, (A, B, d, point, rhs)
    if v == 0:
        assert d == 1 and u != 0 and n*n == d*u**4
        return None
    x = F(d*u*u, v*v)
    y = F(d*u*n, v**3)
    assert y*y == x**3 + A*x*x + B*x, (A, B, d, point, x, y)
    return x, y


def verify_family(name, curve, expected_alpha, expected_dual, points, dual_points):
    (A, B, support), (Ap, Bp, support_p) = curve["E"], curve["E_prime"]
    alpha = sieve.surviving_classes(A, B, support)
    dual = sieve.surviving_classes(Ap, Bp, support_p, positive_only=True)
    assert alpha == expected_alpha, (name, alpha, expected_alpha)
    assert dual == expected_dual, (name, dual, expected_dual)
    assert set(points) == set(alpha), (name, set(points), set(alpha))
    assert set(dual_points) == set(dual), (name, set(dual_points), set(dual))

    image = {}
    for d, point in points.items():
        image[d] = verify_covering(A, B, d, point)
    dual_image = {}
    for d, point in dual_points.items():
        dual_image[d] = verify_covering(Ap, Bp, d, point)

    product = len(alpha)*len(dual)
    assert product % 4 == 0 and product//4 > 0
    rank_power = product//4
    assert rank_power & (rank_power-1) == 0
    rank = rank_power.bit_length()-1
    return alpha, dual, image, dual_image, rank




def squareclass(q):
    q=F(q)
    if q==0:
        raise ValueError("zero is not a squareclass")
    def factors(n):
        n=abs(int(n));out={};p=2
        while p*p<=n:
            while n%p==0:
                out[p]=out.get(p,0)+1;n//=p
            p=3 if p==2 else p+2
        if n>1:out[n]=out.get(n,0)+1
        return out
    parity={}
    for p,e in factors(q.numerator).items():parity[p]=parity.get(p,0)+e
    for p,e in factors(q.denominator).items():parity[p]=parity.get(p,0)+e
    d=1
    for p,e in parity.items():
        if e%2:d*=p
    return -d if q<0 else d


def kummer_x(x, roots):
    if x in roots:
        i=roots.index(x)
        out=[]
        for j,r in enumerate(roots):
            if i==j:
                k,l=[z for z in range(3) if z!=i]
                out.append(squareclass((x-roots[k])*(x-roots[l])))
            else:
                out.append(squareclass(x-r))
        return tuple(out)
    return tuple(squareclass(x-r) for r in roots)


def multiply_triples(a,b):
    return tuple(squareclass(x*y) for x,y in zip(a,b))


def span_triples(generators):
    out={(1,1,1)}
    for g in generators:
        out |= {multiply_triples(x,g) for x in tuple(out)}
    return out


def triple_rank(generators):
    prime_basis=(2,3,5,11,17,61,113)
    rows=[]
    for g in generators:
        row=[]
        for q in g[:2]:
            q=squareclass(q)
            fac={}
            n=abs(q);p=2
            while p*p<=n:
                while n%p==0:
                    fac[p]=fac.get(p,0)+1;n//=p
                p=3 if p==2 else p+2
            if n>1:fac[n]=fac.get(n,0)+1
            row.append(int(q<0))
            row.extend(fac.get(p,0)%2 for p in prime_basis)
        rows.append(row)
    rank=0
    for col in range(len(rows[0])):
        pivot=next((i for i in range(rank,len(rows)) if rows[i][col]),None)
        if pivot is None:continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        for i in range(len(rows)):
            if i!=rank and rows[i][col]:
                rows[i]=[x^y for x,y in zip(rows[i],rows[rank])]
        rank+=1
        if rank==len(rows):break
    return rank


def verify_full_kummer_bases():
    # E_ab: y^2=x(x-121)(x+3721), Q-isomorphic to E0.
    Eab_roots=(F(0),F(121),F(-3721))
    Eab_points=(
        (F(0),F(0)),(F(121),F(0)),
        (F(-671),F(40260)),
        (F(93025,9),F(-32893640,27)),
    )
    Eab_rhs=lambda x:x*(x-121)*(x+3721)
    Eab_triples=[]
    for x,y in Eab_points:
        assert y*y==Eab_rhs(x)
        Eab_triples.append(kummer_x(x,Eab_roots))
    assert Eab_triples==[
        (-1,-1,1),(1,3842,3842),(-671,-22,122),(1,34,34)
    ]
    assert triple_rank(Eab_triples)==4
    assert len(span_triples(Eab_triples))==16

    # E_MN: y^2=x(x-121)(x+3600).  The first two points are
    # independent rational 4-torsion classes; the third is non-torsion.
    EMN_roots=(F(0),F(121),F(-3600))
    EMN_points=(
        (F(792),F(48312)),
        (F(-550),F(33550)),
        (F(4205,4),F(-539545,8)),
    )
    EMN_rhs=lambda x:x*(x-121)*(x+3600)
    EMN_triples=[]
    for x,y in EMN_points:
        assert y*y==EMN_rhs(x)
        EMN_triples.append(kummer_x(x,EMN_roots))
    assert EMN_triples==[
        (22,671,122),(-22,-671,122),(5,1,5)
    ]
    assert triple_rank(EMN_triples)==3
    assert len(span_triples(EMN_triples))==8
    return Eab_triples,EMN_triples


def main():
    # E_ab is Q-isomorphic to the E0 quotient model by
    # x_E0=3600*x_ab, y_E0=216000*y_ab.
    Eab_points = {
        1: (1, 0, 1),             # point at infinity
        -1: (0, 1, 671),          # (0,0), since B/(-1)=671^2
        671: (1, 1, 60),
        -671: (1, 1, 60),
    }
    Eab_dual_points = {
        1: (1, 0, 1),
        34: (-3, 1, 610),
        113: (-16, 1, 2386),
        3842: (-11, 1, 7442),
    }
    Eab = verify_family(
        "E_ab",
        sieve.CURVES["E_ab"],
        [1, -1, 671, -671],
        [1, 34, 113, 3842],
        Eab_points,
        Eab_dual_points,
    )
    assert Eab[-1] == 2

    # The d=-671 and d=671 points are P=(-671,40260) and
    # P=(671,40260) on E_ab.  A second independent direction comes
    # through the dual d=34 point Q'=(306,-62220) on E_ab'.
    Ap, Bp, _ = sieve.CURVES["E_ab"]["E_prime"]
    Qp = (F(306), F(-62220))
    assert Qp[1]**2 == Qp[0]**3 + Ap*Qp[0]**2 + Bp*Qp[0]
    A, B, _ = sieve.CURVES["E_ab"]["E"]
    xq, yq = Qp
    P2 = (yq*yq/(4*xq*xq), yq*(Bp-xq*xq)/(8*xq*xq))
    assert P2 == (F(93025, 9), F(-32893640, 27))
    assert P2[1]**2 == P2[0]**3 + A*P2[0]**2 + B*P2[0]
    assert (P2[0]**2) != 0

    # E_MN is the E3 quotient model y^2=x(x-121)(x+3600).
    EMN_points = {
        1: (1, 0, 1),
        -1: (0, 1, 660),
        5: (-29, 2, 3721),
        -5: (-12, 1, 696),
        22: (-6, 1, 366),
        -22: (-5, 1, 305),
        110: (-42, 1, 18666),
        -110: (-17, 3, 427),
    }
    EMN_dual_points = {1: (1, 0, 1)}
    EMN = verify_family(
        "E_MN",
        sieve.CURVES["E_MN"],
        [1, -1, 5, -5, 22, -22, 110, -110],
        [1],
        EMN_points,
        EMN_dual_points,
    )
    assert EMN[-1] == 1

    # The d=5 covering point gives a non-torsion point on E_MN:
    # x=4205/4, y=-539545/8, with alpha-class 5.
    A, B, _ = sieve.CURVES["E_MN"]["E"]
    P3 = (F(4205, 4), F(-539545, 8))
    assert P3[1]**2 == P3[0]**3 + A*P3[0]**2 + B*P3[0]
    assert P3[0] == F(5*29**2, 2**2)

    Eab_triples, EMN_triples = verify_full_kummer_bases()
    print("Full E0 Kummer group basis:", Eab_triples, "order", len(span_triples(Eab_triples)))
    print("Full E3 Kummer group basis:", EMN_triples, "order", len(span_triples(EMN_triples)))
    print("E_ab / E0 quotient:")
    print("  exact alpha Selmer/global image:", Eab[0])
    print("  exact dual alpha Selmer/global image:", Eab[1])
    print("  2-isogeny formula gives rank =", Eab[-1])
    print("  explicit independent points: (-671,40260) and", P2)
    print("E_MN / E3 quotient:")
    print("  exact alpha Selmer/global image:", EMN[0])
    print("  exact dual alpha Selmer/global image:", EMN[1])
    print("  2-isogeny formula gives rank =", EMN[-1])
    print("  non-torsion generator candidate:", P3, "with alpha-class 5")
    print("E_H remains 1 <= rank <= 3; its exact first-isogeny Selmer group")
    print("has 32 classes and its dual-isogeny Selmer group has 1 class.")
    print("PASS: all local survivor classes for E0 and E3 are globally represented.")


if __name__ == "__main__":
    main()
