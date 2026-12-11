"""Residue-disc bookkeeping that completes the rank-1 elliptic Chabauty of scripts/cover_chabauty.py.

For one Selmer element of class c, with quotients E1 = E_T1 and E2 = E_T2 of K-rank 1:
  1. Local test.  At each place v above the Chabauty prime p (split), find the residue discs of
     P^1(F_p) in which the full cover Y has K_v-points (cuboid.local._solve on each disc).
  2. Mordell-Weil image.  E_j(K) = Z G_j + E_j(K)_tors, where G_j comes from the known point by
     ellsaturation up to bound B (so the index is prime to every group order used, which is checked).
     Then the pair (s mod v1, s mod v2) of any K-point lies in
         X_j = { (s_v1(nG_j + tau), s_v2(nG_j + tau)) : n mod N_j, tau torsion },
     where N_j = lcm of the orders of G_j mod v1 and mod v2.
  3. The surviving disc pairs are A_v1 x A_v2 intersected with X_1 and X_2.  If these are exactly the
     disc pairs of the known points, then together with det A a unit in cover_chabauty every K-point of
     this element is a known point.
usage: cover_sieve.py   (cases hard-coded below)
"""
from cuboid.gauss import gmul, primes_above, ZERO
from cuboid.descent import selmer_set
from cuboid.local import _solve, infinity_chart
from cuboid.model import Y_factors
from scripts.chabauty_budget import budget, fmt
from scripts.cover_chabauty import pari, point_on_quotient, weierstrass, kel

BNF = pari('bnfinit(y^2+1)')


def local_discs(c, u1, ui, p):
    F = Y_factors(c, u1, ui)
    out = []
    for P in primes_above(p):
        A = set()
        for r in range(p):
            if _solve(P, F, (r, 0), 1):
                A.add(r)
        if _solve(P, infinity_chart(F), ZERO, 1):
            A.add('inf')
        out.append((P, A))
    return out


def iota_of(P, p):
    # the residue of i at P:  pi | (iota - i)
    for x in range(p):
        if (x * x + 1) % p == 0:
            a, b = P.pi
            # pi | (x - i)  <=>  (x - i)/pi integral  <=>  (x - i)*conj(pi) divisible by N(pi) = p
            re = x * a - b          # (x - i)(a - b i) = (xa - b) + (-a - xb) i
            im = -a - x * b
            if re % p == 0 and im % p == 0:
                return x
    raise ValueError


def red(z, io, p):
    return pari.Mod(pari.subst(pari.lift(pari(z)), 'y', io), p)


def s_from_t(T, t, p):
    """invert the Mobius map t = mu(s) over F_p; t is an int mod p or 'inf'."""
    n = bin(T).count('1')
    if n == 3:
        return t
    if T & 1:
        if t == 'inf':
            return 0
        return 'inf' if t == 0 else int(pari.lift(pari.Mod(1, p) / t))
    if t == 'inf':
        return 1
    if t == 1:
        return 'inf'
    return int(pari.lift((pari.Mod(t, p) + 1) / (pari.Mod(t, p) - 1)))


def image_pairs(T, cl, s0, p, ios, B=200):
    d2, roots, t0, y0, dm = point_on_quotient(T, cl, s0)
    co = weierstrass(d2, roots)
    E = pari.ellinit(co, BNF)
    P0 = [kel(d2) * t0, kel(d2)**2 * y0]
    G = P0
    assert pari.ellorder(E, P0) == 0, 'base point is torsion'
    tor = pari.elltors(E)
    tors = [[0]]
    gens = tor[2]
    # enumerate torsion group
    pts = [[0]]
    for g in gens:
        new = []
        o = pari.ellorder(E, g)
        for q in pts:
            for k in range(int(o)):
                new.append(pari.elladd(E, q, pari.ellmul(E, g, k)))
        pts = new
    tors = pts
    curves = [pari.ellinit([red(a, io, p) for a in co]) for io in ios]

    def rp(P, io):
        return [0] if P == [0] or len(P) == 1 else [red(P[0], io, p), red(P[1], io, p)]
    Gs = [rp(G, io) for io in ios]
    ords = [int(pari.ellorder(Ev, g)) for Ev, g in zip(curves, Gs)]
    N = int(pari.lcm(ords[0], ords[1]))
    for ell in pari.factor(N)[0]:
        assert not_divisible(co, P0, tors, int(ell)), ('no non-divisibility certificate', int(ell))
    out = set()
    d2red = [red(kel(d2), io, p) for io in ios]
    for tau in tors:
        taur = [rp(tau, io) for io in ios]
        for n in range(N):
            pair = []
            for k in range(2):
                R = pari.elladd(curves[k], pari.ellmul(curves[k], Gs[k], n), taur[k])
                if len(R) == 1:
                    t = 'inf'
                else:
                    t = int(pari.lift(R[0] / d2red[k]))
                pair.append(s_from_t(T, t, p))
            out.add(tuple(pair))
    return out, N, len(tors), G != P0


def _allpoints(Ev):
    grp = pari('(E)->ellgroup(E,,1)')(Ev)
    cyc, gens = grp[1], grp[2]
    pts = [[0]]
    for d, g in zip(cyc, gens):
        pts = [pari.elladd(Ev, q, pari.ellmul(Ev, g, k)) for q in pts for k in range(int(d))]
    return pts


def _key(P):
    return 'O' if len(P) == 1 else (int(pari.lift(P[0])), int(pari.lift(P[1])))


def not_divisible(co, P0, tors, ell, qmax=3000):
    """Certificate that P0 + tau is not in ell*E(K) for every torsion tau: for each tau a split prime
    q (both residue maps) with P0 + tau mod q outside ell*E(F_q).  Then the index of Z P0 + tors in
    E(K) is prime to ell."""
    E = pari.ellinit(co, BNF)
    todo = [pari.elladd(E, P0, t) for t in tors]
    q = 5
    while todo and q < qmax:
        q = int(pari.nextprime(q + 1))
        if q % 4 != 1:
            continue
        io = next(x for x in range(q) if (x * x + 1) % q == 0)
        for sgn in (1, -1):
            try:
                cv = [red(a, sgn * io, q) for a in co]
                Ev = pari.ellinit(cv)
                if pari.ellcard(Ev) % ell:
                    continue
                Pr = [[red(R[0], sgn * io, q), red(R[1], sgn * io, q)] for R in todo]
            except Exception:
                continue          # bad reduction or a coordinate not integral at q
            mult = {_key(pari.ellmul(Ev, Q, ell)) for Q in _allpoints(Ev)}
            todo = [R for R, Rr in zip(todo, Pr) if _key(Rr) in mult]
    return not todo


def reduce_s(s0, io, p):
    num, den = pari.numerator(s0), pari.denominator(s0)
    if int(den) % p == 0:
        return 'inf'
    return int(pari.lift(red(num, io, p) / den))


def run(c, e, known, p):
    S = selmer_set(c)
    b, u1, ui = S[e]
    rank, H, bud = budget(c, u1, ui)
    ell = sorted(T for T in H if T in rank and rank[T] <= 1)
    T1, T2 = ell[0], ell[1]
    c1, c2, c3 = c
    cl = [(c1, 0), u1, gmul((c3, 0), u1), ui, gmul((c2, 0), ui)]
    loc = local_discs(c, u1, ui, p)
    ios = [iota_of(P, p) for P, _ in loc]
    A1, A2 = loc[0][1], loc[1][1]
    s0 = pari(known[0][0]) / known[0][1]
    X1, N1, nt1, ch1 = image_pairs(T1, cl, s0, p, ios)
    X2, N2, nt2, ch2 = image_pairs(T2, cl, s0, p, ios)
    surv = {(a, b) for (a, b) in X1 & X2 if a in A1 and b in A2}
    D0 = {(reduce_s(pari(x) / z, ios[0], p), reduce_s(pari(x) / z, ios[1], p)) for x, z in known}
    print(c, 'element', e, 'p', p, '|A_v1|', len(A1), '|A_v2|', len(A2), '|X1|', len(X1), '|X2|', len(X2),
          'N', (N1, N2), 'tors', (nt1, nt2), 'saturation changed gen', (ch1, ch2),
          '| surviving disc pairs', sorted(surv, key=str), 'known', sorted(D0, key=str),
          'CLOSED' if surv <= D0 else 'extra discs', flush=True)
    return surv <= D0


if __name__ == '__main__':
    import sys
    cases = [((1, 17, 15), 0, [(-1, 4)]), ((1, 17, 15), 1, [(-4, 1)]),
             ((1, 17, 15), 2, [(1, 4)]), ((1, 17, 15), 3, [(4, 1)])]
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    for c, e, known in cases:
        run(c, e, known, p)
