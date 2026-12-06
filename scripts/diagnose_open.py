"""For each Selmer element of an open class, list every j=128 piece that admits a mirror lift,
with its twist parameter e and the ranks of E_e, E_{-e} (y^2 = x(x^2 + 2e x + 2e^2) and twist).

    PYTHONPATH=. python3 scripts/diagnose_open.py 31,82,59 31,82,83 ...
"""
import sys
from cuboid.model import Y_factors
from cuboid.descent import selmer_set
from cuboid.mirror import (j128_pieces, branch_set, INF, MIRRORS, anti, lift, weierstrass,
                           twist_class_e)
from cuboid.ec import rank_Q
from cuboid.gauss import squarefree_part


def diag(c):
    S = selmer_set(c)
    print('class', c, 'Selmer size', len(S), flush=True)
    for bits, u1, ui in S:
        F = Y_factors(c, u1, ui)
        rows = []
        for idx, sub in j128_pieces(F):
            B = branch_set(sub)
            finite = [b for b in B if b != INF]
            for name, m in MIRRORS.items():
                if set(anti(m, b) for b in B) != B:
                    continue
                lf = lift(sub, m)
                if lf is None or lf == 'quaternionic':
                    continue
                fixedB = [b for b in finite if anti(m, b) == b]
                if not fixedB:
                    continue
                e, E = twist_class_e(weierstrass(sub, fixedB[0]))
                if e is None:
                    continue
                rp = rank_Q([0, 2 * e, 0, 2 * e * e, 0])[0]
                rm = rank_Q([0, -2 * e, 0, 2 * e * e, 0])[0]
                rows.append((idx, name, int(e), rp, rm))
        print('  u1', u1, 'ui', ui)
        for r in sorted(set(rows)):
            print('    piece', r[0], 'mirror', r[1], 'e', r[2], 'sf', squarefree_part(abs(r[2])) * (1 if r[2] > 0 else -1),
                  'ranks(+e,-e)', (r[3], r[4]), flush=True)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        diag(tuple(map(int, a.split(','))))
