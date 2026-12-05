"""The cuboid dictionary and the curves D_c, Y_k attached to twist classes.

s = (b + c i)/(d - a) for a box with edges a, b, c and space diagonal d.  Up to scaling:
    edges            (|s|^2 - 1)/2,  Re s,  Im s
    space diagonal   (|s|^2 + 1)/2
    face diagonals   |s|,  |s^2 + 1|/2 (edges a,b),  |s^2 - 1|/2 (edges a,c)
A perfect cuboid <=> the square classes of s, s^2+1, s^2-1 in K^*/K^*2 are rational.
"""
from fractions import Fraction as Fr
from .gauss import (qi, qmul, qadd, qsub, qconj, qdiv, q_to_gint_sameclass, gmul,
                    places_with_norm_below, primes_above, factor_int, is_squarefree)
from .local import everywhere_locally_solvable

CUSPS = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]   # finite cusps; plus infinity


def box_from_s(s):
    """s = (x + y i): return (a, b, c, d) as Fractions, up to scaling."""
    x, y = Fr(s[0], s[2]), Fr(s[1], s[2])
    n = x * x + y * y
    return ((n - 1) / 2, x, y, (n + 1) / 2)


def s_from_box(a, b, c, d):
    return qdiv(qi(b, c), qi(d - a))


def D_factors(c1, c2, c3):
    """D_c :  s = c1 A^2,  s^2+1 = c2 B^2,  s^2-1 = c3 C^2."""
    return [((c1, 0), ((0, 0),)), ((c2, 0), ((0, 1), (0, -1))), ((c3, 0), ((1, 0), (-1, 0)))]


def Y_factors(c, u1, ui):
    """Y_k over D_c:  s = c1 a^2, s-1 = u1 b^2, s+1 = c3 u1 e^2, s-i = ui f^2, s+i = c2 ui g^2."""
    c1, c2, c3 = c
    return [((c1, 0), ((0, 0),)),
            (u1, ((1, 0),)),
            (gmul((c3, 0), u1), ((-1, 0),)),
            (ui, ((0, 1),)),
            (gmul((c2, 0), ui), ((0, -1),))]


def bad_places(n):
    out = list(primes_above(2))
    for p in factor_int(n):
        if p != 2:
            out.extend(primes_above(p))
    return out


def weil_places(genus):
    # good-reduction places where Hasse-Weil does not force a point: q + 1 - 2g sqrt(q) <= 0
    N = 1
    while N + 1 - 2 * genus * N ** 0.5 <= 0:
        N += 1
    return places_with_norm_below(N)


_W5 = None


def D_locally_solvable(c):
    global _W5
    if _W5 is None:
        _W5 = weil_places(5)
    c1, c2, c3 = c
    places = bad_places(c1 * c2 * c3)
    places += [P for P in _W5 if P not in places]
    return everywhere_locally_solvable(D_factors(c1, c2, c3), places)


def _sf(n):
    from .gauss import squarefree_part
    return squarefree_part(n)


def relabel_generators():
    """Action of the edge relabellings on twist classes (derived from explicit boxes)."""
    swap_bc = lambda c: (_sf(2 * c[0]), c[2], c[1])
    swap_ab = lambda c: (c[2], _sf(2 * c[1]), c[0])
    swap_ac = lambda c: (_sf(2 * c[1]), _sf(2 * c[0]), _sf(2 * c[2]))
    return [swap_bc, swap_ab, swap_ac]


def relabel_orbit(c):
    orb = {c}
    todo = [c]
    while todo:
        x = todo.pop()
        for g in relabel_generators():
            y = g(x)
            if y not in orb:
                orb.add(y)
                todo.append(y)
    return orb
