"""MW-refined descent (docs/06_mw_sieve.md): for each element (u1, ui) of the level-2 Selmer set of D_c,
test whether the Kummer classes it forces on the j = 1728 quotients lie in the image of the actual
Mordell-Weil groups:
  E_A : y^2 = x(x - i dA)(x + i dA),  dA = c1 c2 :  a point of D_c gives class(x - i dA) = dA * ui
  E_B : y^2 = x(x - dB)(x + dB),      dB = c1 c3 :  a point of D_c gives class(x - dB)   = dB * u1
If, for every Selmer element, one of these classes is outside the image, then D_c(K) is empty.
Uses: generators of E(Q) from ellrank with lo == hi (proved rank), [i]-images, K-torsion, and
2-saturation over K (scripts/mw_sieve.k_generators).  All square tests are done in PARI.

    PYTHONPATH=. python3 scripts/mw_kummer_check.py 31,82,59 ...
"""
import sys, itertools, importlib.util
from fractions import Fraction as Fr
from cuboid.descent import selmer_set
spec = importlib.util.spec_from_file_location('mws', __file__.replace('mw_kummer_check.py', 'mw_sieve.py'))
mws = importlib.util.module_from_spec(spec); spec.loader.exec_module(mws)
pari = mws.pari
K = pari.nfinit("y^2+1")


def kel(z):
    return pari("(%s)+(%s)*y" % (z[0], z[1]))


def is_sq(a):
    return len(pari.nfroots(K, pari("x^2") - a)) > 0


def image_classes(a4, root, others):
    r, free, tors = mws.k_generators(a4)
    gens = free + [g for g, o in tors]
    vals = []
    for (x, y) in gens:
        X = (x[0] - Fr(root[0]), x[1] - Fr(root[1]))
        if X == (Fr(0), Fr(0)):
            v = pari(1)
            for o in others:
                v = v * kel((x[0] - Fr(o[0]), x[1] - Fr(o[1])))
        else:
            v = kel(X)
        vals.append(v)
    return r, vals


def in_image(need, vals):
    for bits in itertools.product((0, 1), repeat=len(vals)):
        v = need
        for b, g in zip(bits, vals):
            if b:
                v = v * g
        if is_sq(v):
            return True
    return False


def check(c):
    c1, c2, c3 = c
    dA, dB = c1 * c2, c1 * c3
    S = selmer_set(c)
    rA, imA = image_classes(dA * dA, (0, dA), [(0, -dA), (0, 0)])
    rB, imB = image_classes(-dB * dB, (dB, 0), [(-dB, 0), (0, 0)])
    killed_all = True
    rows = []
    for bits, u1, ui in S:
        a_ok = in_image(pari(dA) * kel(ui), imA)
        b_ok = in_image(pari(dB) * kel(u1), imB)
        rows.append((u1, ui, a_ok, b_ok))
        if a_ok and b_ok:
            killed_all = False
    return len(S), (rA, rB), rows, killed_all


if __name__ == "__main__":
    for a in sys.argv[1:]:
        c = tuple(map(int, a.split(',')))
        n, ranks, rows, k = check(c)
        print(a, 'Selmer size', n, 'Q-ranks', ranks, '=> D_c(K) EMPTY' if k else '=> not decided', flush=True)
        for r in rows:
            print('   u1=%s ui=%s   in MW image: A %s, B %s' % r, flush=True)
