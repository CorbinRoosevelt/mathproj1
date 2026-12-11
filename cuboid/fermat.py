"""Fermat layer: the three j = 1728 quotients of D_c.

  A : c1 c2 Y^2 = s^3 + s      Jacobian  y^2 = x^3 + d^2 x,   d = c1 c2
  B : c1 c3 Y^2 = s^3 - s      Jacobian  y^2 = x^3 - d^2 x,   d = c1 c3
  C : c2 c3 Y^2 = s^4 - 1      Jacobian  y^2 = x^3 + 4 d^2 x, d = c2 c3
Each Jacobian is defined over Q and is isomorphic over K to its twist by -1, so its
K-rank is twice its Q-rank.  When the Q-rank is 0, E(K) is finite; each piece has a
K-point over a cusp, so #piece(K) = #E(K)_tors.  If the K-points lying over the cusps
already number #E(K)_tors, every K-point of D_c lies over a cusp (degenerate box).
"""
from .gauss import squarefree_part, is_square_in_K, gmul, gsub, gadd, gprod
from .ec import rank_Q, torsion_K

PIECES = {
    'A': (lambda c: c[0] * c[1], [(1, 0), (0, 0), (1, 0), (0, 0)], lambda d: [0, 0, 0, d * d, 0]),
    'B': (lambda c: c[0] * c[2], [(1, 0), (0, 0), (-1, 0), (0, 0)], lambda d: [0, 0, 0, -d * d, 0]),
    'C': (lambda c: c[1] * c[2], [(1, 0), (0, 0), (0, 0), (0, 0), (-1, 0)], lambda d: [0, 0, 0, 4 * d * d, 0]),
}
CUSPS = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]


def _poly(coeffs, s):
    r = (0, 0)
    for a in coeffs:
        r = gadd(gmul(r, s), a)
    return r


def points_over_cusps(d, coeffs):
    n = 0
    for s in CUSPS:
        v = _poly(coeffs, s)
        if v == (0, 0):
            n += 1
        elif is_square_in_K(gmul(v, (d, 0))):
            n += 2
    deg = len(coeffs) - 1
    if deg % 2 == 1:
        n += 1
    elif is_square_in_K((d, 0)):        # leading coefficient 1, so need d a square
        n += 2
    return n


_tcache = {}


def fermat_kill(c):
    """Return (piece, info) for the first piece proving that D_c(K) lies over cusps, else None."""
    out = []
    for name, (dfun, coeffs, jac) in PIECES.items():
        d = squarefree_part(dfun(c))
        r, how = rank_Q(jac(d))
        out.append((name, d, r, how))
        if r == 0:
            key = (name, d)
            if key not in _tcache:
                _tcache[key] = torsion_K([str(x) for x in jac(d)])[0]
            nt = _tcache[key]
            npts = points_over_cusps(d, coeffs)
            if npts == nt:
                return (name, d, how, nt)
            out.append(("TORSION-MISMATCH", name, d, nt, npts))
    return None if all(o[2] != 0 for o in out if len(o) == 4) else out
