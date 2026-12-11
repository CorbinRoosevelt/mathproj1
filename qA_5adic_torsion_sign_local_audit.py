#!/usr/bin/env python3
"""Hensel audit for M-36: both torsion signs in the q_A 5-adic local fiber.

The fixed data are A=25, B=1, C=32. We lift square roots of
E^2=626, F^2=1649, G^2/25=41, D^2/25=66 in Z_5.
This is a local congruence audit, not a global integer cuboid search.
"""
P = 5

def lift_sqrt_unit(n, precision):
    roots = [r for r in range(P) if (r*r-n) % P == 0]
    modulus = P
    for _ in range(1, precision):
        next_modulus = modulus * P
        roots = [r + j*modulus for r in roots for j in range(P)
                 if (r + j*modulus)**2 % next_modulus == n % next_modulus]
        modulus = next_modulus
    assert len(roots) == 2, (n, precision, roots)
    return roots, modulus

def valuation_mod_power(n, p=P, limit=30):
    if n == 0:
        return limit
    v = 0
    while v < limit and n % p == 0:
        n //= p
        v += 1
    return v

def main():
    A, B, C = 25, 1, 32
    rhs = {
        'E': A*A+B*B,
        'F': A*A+C*C,
        'G_unit': (B*B+C*C)//25,
        'D_unit': (A*A+B*B+C*C)//25,
    }
    assert rhs == {'E':626, 'F':1649, 'G_unit':41, 'D_unit':66}
    for prec in range(6, 9):
        roots = {name: lift_sqrt_unit(value, prec)[0]
                 for name, value in rhs.items()}
        # Select F=2 mod 5 and one root each for G/5 and D/5.
        f = next(r for r in roots['F'] if r % 5 == 2)
        g = next(r for r in roots['G_unit'] if r % 5 == 1)
        d = next(r for r in roots['D_unit'] if r % 5 == 1)
        for e_residue, expected_rho, expected_t1 in ((1,1,3),(4,4,-3)):
            e = next(r for r in roots['E'] if r % 5 == e_residue)
            # Check all four equations at precision 5^prec (G,D have
            # an extra factor 25, so their normalized roots suffice).
            mod = P**prec
            assert (e*e-rhs['E']) % mod == 0
            assert (f*f-rhs['F']) % mod == 0
            assert (g*g-rhs['G_unit']) % mod == 0
            assert (d*d-rhs['D_unit']) % mod == 0
            G, D = P*g, P*d
            assert (G*G-(B*B+C*C)) % (P**(prec+2)) == 0
            assert (D*D-(A*A+B*B+C*C)) % (P**(prec+2)) == 0
            rho = ((e*f) * pow((B*C) % P, -1, P)) % P
            assert rho == expected_rho
            # The product identity fixes the exact valuations:
            # v5(AD)=3, v5(A^2 D^2)=6, X,Y are units.
            assert valuation_mod_power(A*D, limit=10) == 3
            if rho == 1:
                assert valuation_mod_power(e*f-B*C, limit=10) >= 6
                assert valuation_mod_power(e*f+B*C, limit=10) == 0
            else:
                assert valuation_mod_power(e*f+B*C, limit=10) >= 6
                assert valuation_mod_power(e*f-B*C, limit=10) == 0
            assert valuation_mod_power(e*f-B*C, limit=10)-3 == expected_t1
            # t2 and t3 are units: v(EG)=v(FG)=1,
            # v(AC)=v(AB)=2, and v(BD)=v(CD)=1.
            assert valuation_mod_power(e*G-A*C, limit=10) == 1
            assert valuation_mod_power(f*G-A*B, limit=10) == 1
            assert valuation_mod_power(B*D, limit=10) == 1
            assert valuation_mod_power(C*D, limit=10) == 1
        
    print('M-36: both rho_1=+1 and rho_1=-1 lift through precision 5^8.')
    print('The four coupled square equations and unique-nonunit T-index valuations are compatible with both signs.')

if __name__ == '__main__':
    main()