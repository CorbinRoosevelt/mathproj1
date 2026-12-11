"""Level-2 descent: the Selmer set of the genus-17 covers Y_k -> D_c.

For a K-point of D_c with s not a cusp, put u1 = class(s - 1), ui = class(s - i).
Then s+1 has class c3*u1 and s+i has class c2*ui, and Y_k (k = (u1, ui)) has a K-point.
u1 is supported on (1+i) and the primes dividing c1*c3; ui on (1+i) and those dividing
c1*c2 (an odd prime with odd order in s-1 either is a pole of s, so divides c1, or a zero
of s^2-1, so divides c3).  Units contribute the class of i.  The Selmer set is the set of k
in this finite group with Y_k everywhere locally solvable.  Cusp points of D_c lift to
ramification points of some Y_k, so an empty Selmer set means D_c(K) is empty.
"""
from itertools import product
from .gauss import (primes_above, factor_int, gmul, gprod, places_with_norm_below, RAM)
from .model import Y_factors, bad_places
from .local import locally_solvable


def gens_for(n):
    g = [(0, 1), (1, 1)]
    for p in sorted(factor_int(n)):
        if p == 2:
            continue
        for P in primes_above(p):
            g.append(P.pi)
    return g


def group_elements(gens):
    for bits in product((0, 1), repeat=len(gens)):
        yield bits, gprod(g for g, b in zip(gens, bits) if b)


_W17 = None


def weil17():
    global _W17
    if _W17 is None:
        N = 1
        while N + 1 - 34 * N ** 0.5 <= 0:
            N += 1
        _W17 = places_with_norm_below(N)
    return _W17


def selmer_set(c, verbose=False):
    c1, c2, c3 = c
    G1 = gens_for(c1 * c3)
    Gi = gens_for(c1 * c2)
    bad = bad_places(c1 * c2 * c3)
    good = [P for P in weil17() if P not in bad]
    # local conditions at each bad place factor through local classes; filter u1, ui jointly
    out = []
    for b1, u1 in group_elements(G1):
        for bi, ui in group_elements(Gi):
            F = Y_factors(c, u1, ui)
            if all(locally_solvable(P, F) for P in bad) and all(locally_solvable(P, F) for P in good):
                out.append(((b1, bi), u1, ui))
    return out
