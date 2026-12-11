"""For each level-2 Selmer element (u1, ui) of a twist class c, list the genus-1 quotients

    delta * y^2 = (s - r1)(s - r2)(s - r3),  {r1, r2, r3} subset of {0, 1, -1, i, -i},

of the descent cover, with delta = product of the square classes of the factors:
    s ~ c1,  s - 1 ~ u1,  s + 1 ~ c3 u1,  s - i ~ ui,  s + i ~ c2 ui.
A quotient whose 2-Selmer group over K = Q(i) has rank 0 has E(K) finite, so the cover's
points have s among the x-coordinates of its torsion points (Peschmann-style torsion argument).

usage: cover_quotients.py c1,c2,c3 [...]
"""
import sys
from itertools import combinations

from cuboid.gauss import gmul, gprod, gnorm, gdivexact, primes_above
from cuboid.descent import selmer_set
from cuboid.ksel import selmer_rank_bound, _rat_primes

ROOTS = {'s': (0, 0), 's-1': (1, 0), 's+1': (-1, 0), 's-i': (0, 1), 's+i': (0, -1)}


def sqfree(x):
    for p in _rat_primes(gnorm(x)):
        for P in primes_above(p):
            while True:
                y = gdivexact(x, gmul(P.pi, P.pi))
                if y is None:
                    break
                x = y
    return x


def classes(c, u1, ui):
    c1, c2, c3 = c
    return {'s': (c1, 0), 's-1': u1, 's+1': gmul((c3, 0), u1), 's-i': ui, 's+i': gmul((c2, 0), ui)}


def main():
    for arg in sys.argv[1:]:
        c = tuple(int(t) for t in arg.split(','))
        S = selmer_set(c)
        print(c, 'Selmer size', len(S), flush=True)
        for e, (b, u1, ui) in enumerate(S):
            cl = classes(c, u1, ui)
            res = []
            for trip in combinations(ROOTS, 3):
                delta = sqfree(gprod([cl[f] for f in trip]))
                r = selmer_rank_bound(delta, tuple(ROOTS[f] for f in trip))
                res.append((r, trip, delta))
            res.sort()
            zero = [(t, d) for r, t, d in res if r == 0]
            print('  element', e, 'u1', u1, 'ui', ui, 'Selmer ranks', [r for r, _, _ in res],
                  'RANK-0:' if zero else '', zero, flush=True)


if __name__ == '__main__':
    main()
