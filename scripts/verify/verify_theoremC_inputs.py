"""PARI-free checks of the arithmetic inputs of Theorem C (docs/03)."""
from mpmath import mp, mpf, pi, zeta, nsum, inf, sqrt
mp.dps = 30
# (2) covolume: vol(O^1\H) = 8 pi d_F^{3/2} zeta_F(2) prod_{p|disc}(Np - 1) / (4 pi^2)^{[F:Q]}, F = Q(sqrt2), disc = p2 (N=2)
chi8 = lambda n: {1: 1, 7: 1, 3: -1, 5: -1}.get(n % 8, 0)
L2 = (zeta(2, mpf(1)/8) + zeta(2, mpf(7)/8) - zeta(2, mpf(3)/8) - zeta(2, mpf(5)/8)) / 64   # Hurwitz; = pi^2/(8 sqrt2)
print('L(2,chi8) =', L2, ' pi^2/(8 sqrt2) =', pi**2/(8*sqrt(2)))
zetaF2 = zeta(2) * L2
vol = 8*pi*mpf(8)**1.5 * zetaF2 * (2 - 1) / (4*pi**2)**2
area238 = 2*pi*(1 - mpf(1)/2 - mpf(1)/3 - mpf(1)/8)
area334 = 2*pi*(1 - mpf(1)/3 - mpf(1)/3 - mpf(1)/4)
print("vol(O^1) =", vol, " pi/6 =", pi/6, " area(3,3,4) =", area334, " 2*area(2,3,8) =", 2*area238)
# (1) ramification of A = (-3, sqrt2)/Q(sqrt2): real places and the prime above 3 (others: both entries units, odd residue char)
print("real place sqrt2->+1.414: (-3,+) split; sqrt2->-1.414: (-3,-) ramified")
# at the inert prime 3 (residue field F_9): symbol = Legendre of sqrt2 = image of i (since 2 = -1 mod 3) in F_9^*/squares
# F_9^* is cyclic of order 8; i has order 4, so it is a square
print("prime above 3: sqrt2 mod 3 has order 4 in F_9^* (cyclic of order 8) -> square -> split")
print("parity => the remaining ramified place is the prime p2 = (sqrt2) above 2: ramified at {p2, one real place}")
# (3) local count: which primes of F split in L = F(i)?  p splits iff -1 is a square in the residue field iff Np = 1 mod 4
from sympy import primerange
rows = []
for p in primerange(3, 60):
    if p % 8 in (1, 7):   # split in F: two primes of norm p
        Np = [p, p]
    else:                  # inert in F: one prime of norm p^2
        Np = [p*p]
    for q in Np:
        rows.append((p, q, "split in L" if q % 4 == 1 else "inert in L"))
print("primes of F with r != 0 possible (split in L):", [(p, q) for p, q, t in rows if t == "split in L"][:8])
print("min norm of a prime split in L:", min(q for p, q, t in rows if t == "split in L"), "-> bound r/psi <= 2/(9+1) = 1/5 < 1/3")
