"""Search for K-points of D_c on the 9 mirrors, using a rational parametrisation of each mirror:
  lines:   s = t, i t, (1+i) t, (1-i) t            (t = p/q)
  circles: s = w/wbar, r + (1+i) w/wbar for r = 1, -1, i, -i   (w = p + q i)
    PYTHONPATH=. python3 scripts/mirror_points.py BOUND 14,33,65 ...
"""
import sys
from math import gcd
from cuboid.gauss import is_square_in_K, gmul, gadd, gsub, gconj


def on_D(num, den, c):
    """s = num/den (Gaussian integers).  Classes: s ~ num*conj(den)... use s*den*conj(den) etc."""
    c1, c2, c3 = c
    if den == (0, 0) or num == (0, 0):
        return False
    dd = gmul(den, gconj(den))                 # positive integer, a square class? not nec.: use den^2
    A = gmul(gmul(num, den), (c1, 0))          # s * den^2
    n2, d2 = gmul(num, num), gmul(den, den)
    B = gmul(gadd(n2, d2), (c2, 0))            # (s^2 + 1) den^2
    C = gmul(gsub(n2, d2), (c3, 0))
    return all(v != (0, 0) and is_square_in_K(v) for v in (A, B, C))


def mirror_params(H):
    for p in range(-H, H + 1):
        for q in range(1, H + 1):
            if gcd(p, q) != 1:
                continue
            yield 'Im=0', (p, 0), (q, 0)
            yield 'Re=0', (0, p), (q, 0)
            yield 'Re=Im', (p, p), (q, 0)
            yield 'Re=-Im', (p, -p), (q, 0)
    for p in range(-H, H + 1):
        for q in range(0, H + 1):
            if gcd(p, q) != 1:
                continue
            w, wb = (p, q), (p, -q)
            yield '|s|=1', w, wb
            u = gmul((1, 1), w)
            for r, name in (((1, 0), '|s-1|^2=2'), ((-1, 0), '|s+1|^2=2'), ((0, 1), '|s-i|^2=2'), ((0, -1), '|s+i|^2=2')):
                yield name, gadd(gmul(r, wb), u), wb


if __name__ == '__main__':
    H = int(sys.argv[1])
    classes = [tuple(map(int, a.split(','))) for a in sys.argv[2:]]
    found = {c: set() for c in classes}
    for name, num, den in mirror_params(H):
        for c in classes:
            if on_D(num, den, c):
                found[c].add((name, num, den))
    for c in classes:
        print(c, len(found[c]), sorted(found[c])[:12], flush=True)
