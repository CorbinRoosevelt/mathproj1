"""Genus-2 layer: the quotient C_d : d Y^2 = s^5 - s of D_c (d = c1 c2 c3) maps over Q(sqrt2) to
E_d : d w^2 = u (u - 1)(u - (2 sqrt2 - 2)),  u = s + (1 - s)/(1 + s)   (docs/05_genus2_layer.md).
E_d has CM by sqrt(-2); rank E_d(Q(zeta8)) = 2 rank E_d(Q(sqrt2)).  If the 2-Selmer rank over
Q(sqrt2) is 0, then C_d(Q(i)) is finite.

    PYTHONPATH=. python3 scripts/genus2_layer.py 31,82,59 ...
"""
import sys, math
from cuboid.qsqrt2 import selmer2, mul
from cuboid.gauss import squarefree_part

LAM = (-2, 2)


def selmer_rank_Ed(d):
    S = selmer2((0, 0), (d, 0), mul((d, 0), LAM))
    return int(round(math.log2(len(S)))) - 2


if __name__ == '__main__':
    for a in sys.argv[1:]:
        c = tuple(map(int, a.split(',')))
        d = squarefree_part(c[0] * c[1] * c[2])
        print(a, 'd =', d, ' 2-Selmer rank of E_d over Q(sqrt2):', selmer_rank_Ed(d), flush=True)
