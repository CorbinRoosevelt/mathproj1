"""Local solvability of 'Kummer covers' of P^1 over completions of K = Q(i).

A cover is given by a list of factors (kappa, roots): the curve asks that each
    g_j(s) = kappa_j * prod_{rho in roots_j} (s - rho)
be a square (zero allowed), for one common s in P^1(K_v).  Dividing by kappa is the same
as multiplying, up to squares, so kappa_j stands for the class of the twist.
Roots must be 0 or units of Z[i] (the cusps 0, +-1, +-i), and a root may occur in
several factors (it only does so at s = infinity in the chart below).

The curve is the normalization of the fibre product, so the test decides whether it
has a K_v-point.  Method: recursive search over residue discs.  On a disc where every
factor has constant square class the answer is read off; on a small disc around a root
rho, the factors vanishing at rho share the class of (s - rho), which ranges over all
classes, so the disc has points iff those factors' leading coefficients have one class
and every other factor is a square there.
"""
from .gauss import (ZERO, ONE, I, gmul, gsub, gadd, gneg, gprod, gconj)

_UNIT_INV = {(1, 0): (1, 0), (-1, 0): (-1, 0), (0, 1): (0, -1), (0, -1): (0, 1)}


def infinity_chart(factors):
    """Factors in t = 1/s."""
    out = []
    for kappa, roots in factors:
        const = kappa
        newroots = []
        for r in roots:
            if r == ZERO:
                continue
            const = gmul(const, gneg(r))
            newroots.append(_UNIT_INV[r])
        if len(roots) % 2 == 1:
            newroots.append(ZERO)
        out.append((const, tuple(newroots)))
    return out


def _value(kappa, roots, s):
    return gmul(kappa, gprod(gsub(s, r) for r in roots))


_cache = {}


def locally_solvable(P, factors):
    key = (P, tuple((P.square_class(k), tuple(r)) for k, r in factors))
    if key in _cache:
        return _cache[key]
    res = _solve(P, factors, ZERO, 0) or _solve(P, infinity_chart(factors), ZERO, 1)
    _cache[key] = res
    return res


def _solve(P, F, s0, k, depth=0):
    if depth > 40:
        raise RuntimeError("recursion too deep")
    roots = sorted(set(r for _, rs in F for r in rs))
    vals = {r: P.val(gsub(s0, r)) for r in roots}
    inside = [r for r in roots if vals[r] >= k]
    m = P.m
    if not inside:
        if all(k - vals[r] >= m for r in roots):
            return all(P.is_square(_value(kap, rs, s0)) for kap, rs in F)
    elif len(inside) == 1:
        rho = inside[0]
        others = [r for r in roots if r != rho]
        if all(k >= P.val(gsub(rho, r)) + m for r in others):
            cls = None
            for kap, rs in F:
                if rho in rs:
                    A = gmul(kap, gprod(gsub(rho, r) for r in rs if r != rho))
                    c = P.square_class(A)
                    if cls is None:
                        cls = c
                    elif c != cls:
                        return False
                else:
                    if not P.is_square(_value(kap, rs, rho)):
                        return False
            return True
    pk = P.pipow(k)
    for r in P.reps:
        if _solve(P, F, gadd(s0, gmul(pk, r)), k + 1, depth + 1):
            return True
    return False


def everywhere_locally_solvable(factors, places):
    for P in places:
        if not locally_solvable(P, factors):
            return False, P
    return True, None
