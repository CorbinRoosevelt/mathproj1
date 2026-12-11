#!/usr/bin/env python3
"""Exact master-coordinate audit of the three primitive cuboid triangles.

For a Master-Hit define g=gcd(U1,U2), A=U1*U2/g, B=V1*U2/g,
C=U1*V2/g, E=W1*U2/g, and G=T/g where
T^2=(V1*U2)^2+(U1*V2)^2.
Then the three right triangles are
  (B,C,G), (E,C,D), (A,G,D),
where D^2=E^2+C^2 and f1=(gD)^2 when E1 holds.
Their primitive normalization gcds are e=gcd(B,C), qC=gcd(E,C),
qA=gcd(A,G). The audit checks d=g*e, g0=g*qC,
gcd(T,U1*U2)=g*qA and the exact normalized legs.
"""
from math import gcd, isqrt

CASES = [(13,2,32,13), (72,23,94,39)]


def check(a,b,m,n):
    U1,V1,W1 = a*a-b*b,2*a*b,a*a+b*b
    U2,V2,W2 = m*m-n*n,2*m*n,m*m+n*n
    g = gcd(U1,U2)
    A = U1*U2//g
    B = V1*U2//g
    C = U1*V2//g
    E = W1*U2//g
    master_norm = (V1*U2)**2+(U1*V2)**2
    T = isqrt(master_norm)
    assert T*T == master_norm
    G = T//g
    assert T % g == 0
    D2 = E*E+C*C
    f1 = (W1*U2)**2+(U1*V2)**2
    assert f1 == g*g*D2

    e = gcd(B,C)
    qC = gcd(E,C)
    qA = gcd(A,G)
    d = gcd(V1*U2,U1*V2)
    g0 = gcd(W1*U2,U1*V2)
    h = gcd(T,U1*U2)

    assert d == g*e
    assert g0 == g*qC
    assert h == g*qA
    assert gcd(B//e,C//e) == 1
    assert (B//e)**2+(C//e)**2 == (G//e)**2
    assert gcd(E//qC,C//qC) == 1
    e1_norm = (E//qC)**2+(C//qC)**2
    assert e1_norm == D2//(qC*qC) and D2 % (qC*qC) == 0
    assert gcd(A//qA,G//qA) == 1
    third_norm = (A//qA)**2+(G//qA)**2
    assert third_norm == D2//(qA*qA) and D2 % (qA*qA) == 0
    assert gcd(e,qC) == gcd(e,qA) == gcd(qC,qA) == 1

    print(f"({a},{b};{m},{n}): g={g}, (A,B,C,E,G)={(A,B,C,E,G)}")
    print(f"  D^2={D2}; e,qC,qA={(e,qC,qA)}")
    print(f"  d,g0,h={(d,g0,h)} = g*(e,qC,qA)")
    print(f"  primitive triangle norms: {(B//e)**2+(C//e)**2}, "
          f"{e1_norm}, {third_norm}; first is square by M=□")


def main():
    for case in CASES:
        check(*case)
    print("PASS: all three normalization gcds are exactly the physical triangle gcds.")


if __name__ == "__main__":
    main()
