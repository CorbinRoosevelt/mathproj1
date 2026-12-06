"""Rank-1 elliptic Chabauty over K = Q(i) on a genus-2 quotient Z of a level-2 descent cover.

Setting (docs/07).  For a Selmer element (u1, ui) of class c, two elliptic quotients E_T1, E_T2 of the
cover both have K-rank exactly 1 (2-Selmer rank 1 plus a point of infinite order: the image of the
known point s0).  A K-point s of the cover gives P_j(s) in E_Tj(K), j = 1, 2.  For a split prime p,
let v1, v2 be the two places above p (i -> iota, i -> -iota).  Rank 1 forces, for all P in E_j(K),

    log_v1(P) * log_v2(P_j(s0))  -  log_v2(P) * log_v1(P_j(s0))  =  0.

So (s_v1, s_v2) is a common zero of F_1, F_2: two analytic functions on the residue polydisc of
(s0_v1, s0_v2) in K_v1 x K_v2 = Q_p x Q_p.  On s = s0 + p*(t1, t2) we have
F(t) = p * A t + p^2 * (integral higher terms), provided p >= 3, y(s0) and delta are v-units and the
Mobius map is regular there.  When det A is a unit, F is injective on the polydisc, so s0 is the only
K-point of the cover in that polydisc.

This script computes A for the known points of each surviving element.
usage: cover_chabauty.py
"""
import cypari2

from cuboid.gauss import gmul, gprod, gnorm
from cuboid.descent import selmer_set
from cuboid.ksel import selmer_rank_bound
from scripts.chabauty_budget import cubic_form, budget, ROOT, fmt
from scripts.cover_quotients import sqfree

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
pari.set_real_precision(50)
NF = pari('nfinit(y^2+1)')
PREC = 30


def kel(z):                       # Gaussian tuple -> PARI element of K
    return pari(f'Mod(({z[0]}) + ({z[1]})*y, y^2+1)')


def mobius(T):
    """t = mu(s) as a PARI function of s, plus mu'(s)."""
    n = bin(T).count('1')
    if n == 3:
        return (lambda s: s), (lambda s: 1)
    if T & 1:                     # contains the factor s
        return (lambda s: 1 / s), (lambda s: -1 / s**2)
    return (lambda s: (s + 1) / (s - 1)), (lambda s: -2 / (s - 1)**2)


def ksqrt(a):
    r = pari.nfroots(NF, pari('x^2') - a)
    return pari.Mod(pari.lift(r[0]), pari('y^2+1')) if len(r) else None


def point_on_quotient(T, cl, s0):
    delta = sqfree(gprod([cl[k] for k in range(5) if T >> k & 1]))
    d2, roots = cubic_form(T, delta)
    d2 = sqfree(d2)
    mu, dmu = mobius(T)
    t0 = mu(s0)
    f = pari(1)
    for r in roots:
        f = f * (t0 - kel(r))
    y0 = ksqrt(f / kel(d2))
    assert y0 is not None, ('known point does not lift to E_T', fmt(T))
    return d2, roots, t0, y0, dmu(s0)


def weierstrass(d2, roots):
    # Y^2 = prod (X - d2 r),  X = d2 t,  Y = d2^2 y.  Expand with lifted (polynomial) constants,
    # since the variable y has higher priority than X and would swallow X inside a polmod.
    X = pari('X')
    pol = pari(1)
    for r in roots:
        pol = pol * (X - pari.lift(kel(d2) * kel(r)))
    a2, a4, a6 = [pari.Mod(pari.polcoef(pol, k, 'X'), pari('y^2+1')) for k in (2, 1, 0)]
    return [0, a2, 0, a4, a6]


def embed(z, iota):
    return pari.subst(pari.lift(z), 'y', iota)


def padic_log(coeffs, P, iota, p):
    cv = [embed(pari(a), iota) for a in coeffs]
    E = pari.ellinit([c * pari(f'1+O({p}^{PREC})') for c in cv])
    Ered = pari.ellinit([pari.Mod(pari.truncate(c), p) for c in cv])
    N = pari.ellcard(Ered)
    Pv = [embed(P[0], iota), embed(P[1], iota)]
    assert pari.ellisoncurve(E, Pv)
    Q = pari.ellmul(E, Pv, N)
    t = -Q[0] / Q[1]
    L = pari.subst(pari.truncate(pari.ellformallog(E, 3 * PREC)), 'x', t) / N
    return L


def analyse(c, u1, ui, s0, T1, T2, p):
    c1, c2, c3 = c
    cl = [(c1, 0), u1, gmul((c3, 0), u1), ui, gmul((c2, 0), ui)]
    iota = pari(f'sqrt(-1+O({p}^{PREC}))')
    rows = []
    for T in (T1, T2):
        d2, roots, t0, y0, dm = point_on_quotient(T, cl, s0)
        assert selmer_rank_bound(d2, roots) == 1
        co = weierstrass(d2, roots)
        Ek = pari.ellinit(co, NF)
        P = [kel(d2) * t0, kel(d2)**2 * y0]
        assert pari.ellisoncurve(Ek, P)
        assert pari.ellorder(Ek, P) == 0, 'known point is torsion'
        Ls, bs = [], []
        for io in (iota, -iota):
            Ls.append(padic_log(co, P, io, p))
            # d log / ds = mu'(s) * dt/(2 d2 y) = mu'(s) * dX / (2Y)
            bs.append(embed(dm, io) / (2 * embed(kel(d2) * y0, io)))
        v = min(pari.valuation(L, p) for L in Ls)
        Ls = [L / pari(p)**v for L in Ls]
        rows.append(([bs[0] * Ls[1], -bs[1] * Ls[0]], v, [pari.valuation(b, p) for b in bs]))
    A = pari.matrix(2, 2, [rows[0][0][0], rows[0][0][1], rows[1][0][0], rows[1][0][1]])
    return pari.valuation(pari.matdet(A), p), rows


def main():
    import sys
    cases = {(1, 17, 15): {0: [(-1, 4)], 1: [(-4, 1)], 2: [(1, 4)], 3: [(4, 1)]}}
    for c, pts in cases.items():
        S = selmer_set(c)
        for e, (b, u1, ui) in enumerate(S):
            rank, H, bud = budget(c, u1, ui)
            ell = sorted(T for T in H if T in rank and rank[T] <= 1)
            T1, T2 = ell[0], ell[1]
            for (num, den) in pts[e]:
                s0 = pari(num) / den
                for p in (13, 29, 37, 41, 53):
                    try:
                        vdet, rows = analyse(c, u1, ui, s0, T1, T2, p)
                    except Exception as ex:
                        print(c, e, 'p', p, 'error', str(ex)[:120]); continue
                    print(c, 'element', e, 's0', s0, fmt(T1), fmt(T2), 'p', p, 'v(det A)', vdet,
                          'log vals', [r[1] for r in rows], 'v(b)', [r[2] for r in rows], flush=True)


if __name__ == '__main__':
    main()
