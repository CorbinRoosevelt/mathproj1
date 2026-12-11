"""For the point-carrying Selmer elements of the last open orbits, search K-points on each elliptic
quotient E_T of 2-Selmer rank 3 and report how many independent points are visible
(regulator via ellheightmatrix over K).  rank E_T(K) is 1 or 3 (parity, Sha finite); if only one
independent point turns up, E_T is a candidate for rank 1 with Sha[2] of dimension 2.
usage: rank3_points.py H c1,c2,c3 ...
"""
import sys
from math import gcd, isqrt

from cuboid.gauss import gmul, gprod, gsub, is_square_in_K
from cuboid.descent import selmer_set
from scripts.chabauty_budget import budget, cubic_form, fmt
from scripts.cover_quotients import sqfree
from scripts.close_point_orbits import known_points, in_element
from scripts.cover_chabauty import pari, kel, weierstrass, NF


def search(d2, roots, H):
    """points t = (a + b i)/q on d2 y^2 = prod (t - r): the class of q*prod(q t - q r) * d2 must be square."""
    out = []
    for q in range(1, H + 1):
        for a in range(-H, H + 1):
            for b in range(-H, H + 1):
                if gcd(gcd(a, b), q) != 1:
                    continue
                v = gmul(d2, (q, 0))
                for r in roots:
                    v = gmul(v, gsub((a, b), gmul((q, 0), r)))
                if v == (0, 0):
                    continue
                n = v[0] * v[0] + v[1] * v[1]
                if isqrt(n) ** 2 != n:
                    continue
                if is_square_in_K(v):
                    out.append(((a, b), q))
    return out


def indep_rank(E, pts, d2):
    P = []
    for (a, b), q in pts:
        t = kel((a, b)) / q
        f = pari(1)
        for r in E['roots']:
            f = f * (t - kel(r))
        y = pari.nfroots(NF, pari('x^2') - f / kel(d2))
        if not len(y):
            continue
        y0 = pari.Mod(pari.lift(y[0]), pari('y^2+1'))
        P.append([kel(d2) * t, kel(d2) ** 2 * y0])
    P = [Q for Q in P if pari.ellorder(E['E'], Q) == 0]
    best = []
    for Q in P:
        trial = best + [Q]
        M = pari.ellheightmatrix(E['E'], trial)
        if abs(float(pari.matdet(M))) > 1e-6:
            best = trial
        if len(best) == 3:
            break
    return len(best)


def main():
    H = int(sys.argv[1])
    for arg in sys.argv[2:]:
        c = tuple(int(t) for t in arg.split(','))
        pts = known_points(c)
        c1, c2, c3 = c
        for e, (b, u1, ui) in enumerate(selmer_set(c)):
            if not any(in_element(q[0], q[1], u1, ui) for q in pts):
                continue
            cl = [(c1, 0), u1, gmul((c3, 0), u1), ui, gmul((c2, 0), ui)]
            rank, _, _ = budget(c, u1, ui)
            res = []
            for T, r in sorted(rank.items()):
                if r != 3:
                    continue
                delta = sqfree(gprod([cl[k] for k in range(5) if T >> k & 1]))
                d2, roots = cubic_form(T, delta)
                d2 = sqfree(d2)
                E = {'E': pari.ellinit(weierstrass(d2, roots), NF), 'roots': roots}
                found = search(d2, roots, H)
                res.append((fmt(T), len(found), indep_rank(E, found, d2)))
            print(c, 'element', e, 'Selmer-rank-3 quotients (T, #pts, independent):', res, flush=True)


if __name__ == '__main__':
    main()
