"""Close twist classes whose only obstruction is known degenerate points, by
   (descent) x (local residue discs at a split p) x (MW image mod p) x (rank-1 elliptic Chabauty).

For each Selmer element of c:
  * collect the known mirror points s0 lying in it;
  * pick two elliptic quotients E_T1, E_T2 of 2-Selmer rank 1 over K on which every known point is
    non-torsion (so rank = 1 exactly);
  * at a split prime p (p odd, p not dividing the twist classes), with v1, v2 the places above p:
      - the residue-disc pairs (s mod v1, s mod v2) allowed by local solvability of the full cover
        and by the images of E_T1(K), E_T2(K) (index prime to the group orders: certificate in
        cover_sieve.not_divisible) must all contain a known point;
      - in each such polydisc the 2x2 matrix A of cover_chabauty must have unit determinant, and
        the expansion hypotheses (v-integral s0 and mu(s0), v-unit y0 and delta) must hold.
    Then every K-point of the element is a known point.
usage: close_point_orbits.py c1,c2,c3 [...]
"""
import sys
from itertools import combinations

from cuboid.gauss import gmul, gsub, gnorm, is_square_in_K
from cuboid.descent import selmer_set
from scripts.chabauty_budget import budget, fmt
from scripts.mirror_points import mirror_params, on_D
from scripts.cover_chabauty import pari, kel, point_on_quotient, weierstrass, padic_log, embed, NF
from scripts.cover_sieve import local_discs, iota_of, image_pairs, red

SPLIT = [p for p in range(5, 400) if pari.isprime(p) and p % 4 == 1]


def known_points(c, H=40):
    pts = set()
    for name, num, den in mirror_params(H):
        if on_D(num, den, c):
            pts.add((num, den))
    return sorted(pts)


def in_element(num, den, u1, ui):
    m1 = gmul(gsub(num, den), den)
    mi = gmul(gsub(num, gmul((0, 1), den)), den)
    return is_square_in_K(gmul(m1, u1)) and is_square_in_K(gmul(mi, ui))


def red_s(num, den, io, p):
    d = red(kel(den), io, p)
    if d == 0:
        return 'inf'
    return int(pari.lift(red(kel(num), io, p) / d))


def det_check(T1, T2, cl, s0, p, ios):
    """valuation of det A at the polydisc of s0, or None if a hypothesis fails."""
    iotap = pari(f'sqrt(-1+O({p}^30))')
    # orient iotap to agree with ios[0] mod p
    if (int(pari.lift(pari.Mod(pari.truncate(iotap), p))) - ios[0]) % p:
        iotap = -iotap
    rows = []
    for T in (T1, T2):
        d2, roots, t0, y0, dm = point_on_quotient(T, cl, s0)
        if gnorm(d2) % p == 0:
            return None
        co = weierstrass(d2, roots)
        Ek = pari.ellinit(co, NF)
        P = [kel(d2) * t0, kel(d2)**2 * y0]
        if pari.ellorder(Ek, P) != 0:
            return None
        Ls, bs = [], []
        for io in (iotap, -iotap):
            for z in (s0, t0):
                if pari.valuation(embed(z, io), p) < 0:
                    return None
            if pari.valuation(embed(y0, io), p) != 0:
                return None
            Ls.append(padic_log(co, P, io, p))
            bs.append(embed(dm, io) / (2 * embed(kel(d2) * y0, io)))
            if pari.valuation(bs[-1], p) != 0:
                return None
        v = min(pari.valuation(L, p) for L in Ls)
        Ls = [L / pari(p)**v for L in Ls]
        rows += [bs[0] * Ls[1], -bs[1] * Ls[0]]
    return int(pari.valuation(pari.matdet(pari.matrix(2, 2, rows)), p))


def close_element(c, u1, ui, pts, maxtries=12):
    c1, c2, c3 = c
    cl = [(c1, 0), u1, gmul((c3, 0), u1), ui, gmul((c2, 0), ui)]
    rank, _, _ = budget(c, u1, ui)
    ones = sorted(T for T, r in rank.items() if r == 1)
    tries = 0
    for p in SPLIT:
        if any(gnorm(z) % p == 0 for z in cl):
            continue
        tries += 1
        if tries > maxtries:
            break
        loc = local_discs(c, u1, ui, p)
        ios = [iota_of(P, p) for P, _ in loc]
        A1, A2 = loc[0][1], loc[1][1]
        D0 = {}
        for num, den in pts:
            D0.setdefault((red_s(num, den, ios[0], p), red_s(num, den, ios[1], p)), []).append((num, den))
        for T1, T2 in combinations(ones, 2):
            s0s = {pari(kel(n)) / kel(d) for n, d in pts}
            try:
                X1 = image_pairs(T1, cl, next(iter(s0s)), p, ios)[0]
                X2 = image_pairs(T2, cl, next(iter(s0s)), p, ios)[0]
            except AssertionError:
                continue
            surv = {(a, b) for (a, b) in X1 & X2 if a in A1 and b in A2}
            assert set(D0) <= surv, ('known point disc lost: image/local computation inconsistent', D0, surv)
            if not surv <= set(D0):
                continue
            ok = True
            for disc in surv:
                if len(D0[disc]) != 1:
                    ok = False; break
                num, den = D0[disc][0]
                v = det_check(T1, T2, cl, pari(kel(num)) / kel(den), p, ios)
                if v != 0:
                    ok = False; break
            if ok:
                return dict(p=p, T=(fmt(T1), fmt(T2)), discs=sorted(surv, key=str),
                            A=(len(A1), len(A2)))
    return None


def main():
    for arg in sys.argv[1:]:
        c = tuple(int(t) for t in arg.split(','))
        allpts = known_points(c)
        S = selmer_set(c)
        closed = 0
        print(c, 'Selmer size', len(S), 'known points', len(allpts), flush=True)
        for e, (b, u1, ui) in enumerate(S):
            pts = [q for q in allpts if in_element(q[0], q[1], u1, ui)]
            if not pts:
                print('  element', e, 'no known point (must be killed by the MW sieve, docs/06)', flush=True)
                continue
            res = close_element(c, u1, ui, pts)
            print('  element', e, 'points', pts, '->', res if res else 'NOT closed', flush=True)
            closed += res is not None
        print(c, 'elements with points closed:', closed, flush=True)


if __name__ == '__main__':
    main()
