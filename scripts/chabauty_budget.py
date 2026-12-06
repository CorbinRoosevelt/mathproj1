"""Restriction-of-scalars Chabauty budget for the level-2 descent covers Y_(c, u1, ui).

The cover is the (Z/2)^5 Kummer cover of P^1_s given by sqrt of
    s ~ c1,  s-1 ~ u1,  s+1 ~ c3 u1,  s-i ~ ui,  s+i ~ c2 ui     (classes mod K*^2).
Characters chi <-> subsets T of these 5 factors.  Branch points of chi: T, plus infinity if |T| odd.
    |T| = 1, 2  -> genus 0
    |T| = 3, 4  -> genus 1   (15 elliptic quotients E_T)
    |T| = 5     -> genus 2   (the d y^2 = s^5 - s piece, docs/05)
For a subgroup H of characters, the quotient Z_H = Y / ker H has J(Z_H) ~ prod_{chi in H} J(chi), so
Siksek's restriction-of-scalars Chabauty over K = Q(i) ([K:Q] = 2) needs
    sum_{chi in H} rank J(chi)(K)  <=  2 (g(Z_H) - 1),   g(Z_H) = sum_{chi in H} g(chi),
i.e.  budget(H) = sum_{chi in H} (2 g(chi) - rank(chi)) >= 2.
We bound ranks above by 2-Selmer ranks (cuboid.ksel), so a budget >= 2 here is a genuine
(necessary-condition) pass.  The genus-2 character is left out of H (its K-rank is even, >= 2 in
every computed case).

usage: chabauty_budget.py c1,c2,c3 [...]
"""
import sys
from functools import lru_cache

from cuboid.gauss import gmul, gprod
from cuboid.descent import selmer_set
from cuboid.ksel import selmer_rank_bound
from scripts.cover_quotients import sqfree

NAMES = ['s', 's-1', 's+1', 's-i', 's+i']
ROOT = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
INV = {(1, 0): (1, 0), (-1, 0): (-1, 0), (0, 1): (0, -1), (0, -1): (0, 1)}
NEG = lambda z: (-z[0], -z[1])


def genus(T):
    return {1: 0, 2: 0, 3: 1, 4: 1, 5: 2}[bin(T).count('1')]


def cubic_form(T, delta):
    """(delta', roots) with E_T ~ delta' y^2 = prod (x - r), r in {0, +-1, +-i}."""
    idx = [k for k in range(5) if T >> k & 1]
    if len(idx) == 3:
        return delta, tuple(ROOT[k] for k in idx)
    if 0 in idx:                                       # s = 1/t
        rs = [ROOT[k] for k in idx if k != 0]
        return gmul(delta, NEG(gprod(rs))), tuple(INV[r] for r in rs)
    return gmul((2, 0), delta), ((0, 0), (0, 1), (0, -1))   # s = (t+1)/(t-1)


def subgroups(n=5):
    seen, todo = {frozenset([0])}, [frozenset([0])]
    while todo:
        H = todo.pop()
        for x in range(1, 1 << n):
            if x not in H:
                G = frozenset(H | {h ^ x for h in H})
                if G not in seen:
                    seen.add(G); todo.append(G)
    return seen


SUBGROUPS = [H for H in subgroups() if 31 not in H]


def budget(c, u1, ui):
    c1, c2, c3 = c
    cl = [(c1, 0), u1, gmul((c3, 0), u1), ui, gmul((c2, 0), ui)]
    rank = {}
    for T in range(1, 31):
        if genus(T) == 1:
            delta = sqfree(gprod([cl[k] for k in range(5) if T >> k & 1]))
            d2, roots = cubic_form(T, delta)
            rank[T] = selmer_rank_bound(sqfree(d2), roots)
    contrib = lambda T: (2 - rank[T]) if T in rank else 0
    best = max(SUBGROUPS, key=lambda H: (sum(contrib(T) for T in H), -len(H)))
    return rank, best, sum(contrib(T) for T in best)


def fmt(T):
    return '{' + ','.join(NAMES[k] for k in range(5) if T >> k & 1) + '}'


def main():
    for arg in sys.argv[1:]:
        c = tuple(int(t) for t in arg.split(','))
        S = selmer_set(c)
        print(c, 'Selmer size', len(S), flush=True)
        for e, (b, u1, ui) in enumerate(S):
            rank, H, bud = budget(c, u1, ui)
            low = sorted((r, fmt(T)) for T, r in rank.items() if r <= 1)
            print('  element', e, 'u1', u1, 'ui', ui, '| sel ranks', sorted(rank.values()),
                  '| rank<=1:', low, '| best budget', bud, 'H =', [fmt(T) for T in sorted(H) if T],
                  'PASS' if bud >= 2 else '', flush=True)


if __name__ == '__main__':
    main()
