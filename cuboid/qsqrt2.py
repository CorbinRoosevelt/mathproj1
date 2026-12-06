"""Arithmetic in F = Q(sqrt 2) and local solvability of Kummer covers of P^1 over its completions.

Elements of O_F = Z[sqrt2] are pairs (a, b) = a + b sqrt2.  F has class number 1, fundamental unit
1 + sqrt2, and its places are:
  'ram'   : (sqrt2) over 2, residue field F_2; a unit is a square iff it is one mod pi^5 = 4 sqrt2;
  'split' : p = +-1 mod 8, two primes pi with pi | (sqrt2 - r), r^2 = 2 mod p;
  'inert' : p = +-3 mod 8, residue field F_{p^2};
  'real'  : the two embeddings sqrt2 -> +-1.414...
A cover is a list of factors (kappa, forms): kappa * prod (alpha + beta s) must be a square (zero allowed)
for one common s in P^1(F_v).  The solver is the disc recursion of cuboid/local.py, written for
arbitrary linear forms.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
import math

ZERO, ONE, R2 = (0, 0), (1, 0), (0, 1)


def mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def conj(x):
    return (x[0], -x[1])


def norm(x):
    return x[0] * x[0] - 2 * x[1] * x[1]


def prod(xs):
    r = ONE
    for x in xs:
        r = mul(r, x)
    return r


def divexact(x, y):
    n = norm(y)
    z = mul(x, conj(y))
    if z[0] % n or z[1] % n:
        return None
    return (z[0] // n, z[1] // n)


def _pow(x, k):
    r = ONE
    for _ in range(k):
        r = mul(r, x)
    return r


class Place:
    def __init__(self, kind, p, pi=None, r=None, sign=None):
        self.kind, self.p, self.pi, self.r, self.sign = kind, p, pi, r, sign
        self._pp = {}
        if kind == 'ram':
            self.m, self.reps = 5, [ZERO, ONE]
        elif kind == 'split':
            self.m, self.reps = 1, [(a, 0) for a in range(p)]
        elif kind == 'inert':
            self.m, self.reps = 1, [(a, b) for a in range(p) for b in range(p)]

    def __repr__(self):
        return 'Place(%s,%s,%s)' % (self.kind, self.p, self.pi if self.kind != 'real' else self.sign)

    def __hash__(self):
        return hash((self.kind, self.p, self.pi, self.sign))

    def __eq__(self, o):
        return (self.kind, self.p, self.pi, self.sign) == (o.kind, o.p, o.pi, o.sign)

    def pipow(self, k):
        if k not in self._pp:
            self._pp[k] = _pow(self.pi, k)
        return self._pp[k]

    def val(self, x):
        if x == ZERO:
            return 10 ** 9
        v = 0
        if self.kind == 'inert':
            a, b = x
            while a % self.p == 0 and b % self.p == 0:
                a //= self.p; b //= self.p; v += 1
            return v
        while True:
            y = divexact(x, self.pi)
            if y is None:
                return v
            x = y; v += 1

    def unit_part(self, x):
        v = 0
        if self.kind == 'inert':
            a, b = x
            while a % self.p == 0 and b % self.p == 0:
                a //= self.p; b //= self.p; v += 1
            return v, (a, b)
        while True:
            y = divexact(x, self.pi)
            if y is None:
                return v, x
            x = y; v += 1

    def square_class(self, x):
        """(v mod 2, unit class); trivial iff (0, 0)."""
        assert x != ZERO
        v, u = self.unit_part(x)
        p = self.p
        if self.kind == 'split':
            res = (u[0] + u[1] * self.r) % p
            return (v % 2, 0 if pow(res, (p - 1) // 2, p) == 1 else 1)
        if self.kind == 'inert':
            e = _fp2_pow((u[0] % p, u[1] % p), (p * p - 1) // 2, p)
            return (v % 2, 0 if e == (1, 0) else 1)
        return (v % 2, _UNIT2[_red5(u)])

    def is_square(self, x):
        return self.square_class(x) == (0, 0)


def _fp2_pow(x, n, p):
    r, b = (1, 0), x
    while n:
        if n & 1:
            r = ((r[0] * b[0] + 2 * r[1] * b[1]) % p, (r[0] * b[1] + r[1] * b[0]) % p)
        b = ((b[0] * b[0] + 2 * b[1] * b[1]) % p, (2 * b[0] * b[1]) % p)
        n >>= 1
    return r


def _red5(u):
    # Z[sqrt2]/(4 sqrt2): a mod 8, b mod 4
    return (u[0] % 8, u[1] % 4)


def _build_unit2():
    units = [(a, b) for a in range(8) for b in range(4) if a % 2 == 1]
    units.sort(key=lambda u: u != (1, 0))
    sq = {_red5(mul(u, u)) for u in units}
    cls, reps = {}, []
    for u in units:
        if u in cls:
            continue
        idx = len(reps); reps.append(u)
        for s in sq:
            cls[_red5(mul(u, s))] = idx
    assert len(reps) == 8, len(reps)
    return cls


_UNIT2 = _build_unit2()
RAM = Place('ram', 2, R2)
REAL = (Place('real', 0, sign=1), Place('real', 0, sign=-1))


def _sqrt2_mod(p):
    for a in range(1, p):
        if a * a % p == 2:
            return a
    raise ValueError


def places_above(p):
    if p == 2:
        return (RAM,)
    if p % 8 in (3, 5):
        return (Place('inert', p, (p, 0)),)
    r = _sqrt2_mod(p)
    # find pi = a + b sqrt2 of norm +-p with pi | (sqrt2 - r)
    for B in range(0, 200):
        for A in range(-200, 201):
            if abs(A * A - 2 * B * B) == p:
                pi = (A, B)
                if divexact((-r, 1), pi) is not None:
                    other = None
                    for s in range(1, p):
                        if s * s % p == 2 and s != r:
                            other = s
                    return (Place('split', p, pi, r), Place('split', p, conj(pi), other))
    raise ValueError(p)


# ---------------------------------------------------------------- real places
def emb(x, sign):
    return x[0] + sign * x[1] * math.sqrt(2)


def _real_solvable(P, factors):
    """Some s in R or s = oo with every factor >= 0."""
    sg = P.sign
    roots = []
    for kap, forms in factors:
        for (al, be) in forms:
            b = emb(be, sg)
            if abs(b) > 1e-12:
                roots.append(-emb(al, sg) / b)
    pts = sorted(set(roots))
    cand = [p for p in pts]
    cand += [(a + b) / 2 for a, b in zip(pts, pts[1:])]
    cand += [(pts[0] if pts else 0) - 1e3, (pts[-1] if pts else 0) + 1e3]

    def ok(s):
        for kap, forms in factors:
            v = emb(kap, sg)
            for (al, be) in forms:
                v *= emb(al, sg) + emb(be, sg) * s
            if v < -1e-9:
                return False
        return True
    return any(ok(s) for s in cand)


# ---------------------------------------------------------------- p-adic disc recursion
def _solve(P, factors, s0, k, depth=0):
    if depth > 60:
        raise RuntimeError('recursion too deep')
    m = P.m
    forms = [(al, be) for _, fs in factors for (al, be) in fs]
    status = {}
    inside = []
    for f in set(forms):
        al, be = f
        L0 = add(al, mul(be, s0))
        v0 = P.val(L0)
        vb = P.val(be) if be != ZERO else 10 ** 9
        if v0 >= vb + k:
            status[f] = 'in'; inside.append(f)
        elif v0 + m <= vb + k:
            status[f] = 'const'
        else:
            status[f] = 'undecided'
    if not any(st == 'undecided' for st in status.values()):
        same_root = all(mul(f[0], g[1]) == mul(g[0], f[1]) for f in inside for g in inside)
        if not inside:
            for kap, fs in factors:
                val = mul(kap, prod(add(al, mul(be, s0)) for al, be in fs))
                if not P.is_square(val):
                    return False
            return True
        if same_root:
            odd_cls, ok = None, True
            for kap, fs in factors:
                n = sum(1 for f in fs if status[f] == 'in')
                C = mul(kap, prod((f[1] if status[f] == 'in' else add(f[0], mul(f[1], s0))) for f in fs))
                c = P.square_class(C)
                if n % 2 == 0:
                    if c != (0, 0):
                        return False
                else:
                    if odd_cls is None:
                        odd_cls = c
                    elif c != odd_cls:
                        return False
            return True
    pk = P.pipow(k)
    for r in P.reps:
        if _solve(P, factors, add(s0, mul(pk, r)), k + 1, depth + 1):
            return True
    return False


def infinity_chart(factors):
    """s = 1/t:  (al + be/t) = (be + al t)/t, and 1/t is t times a square."""
    out = []
    for kap, fs in factors:
        nf = []
        for al, be in fs:
            nf.append((be, al))
            nf.append((ZERO, ONE))
        # each original form contributes (be + al t) and a factor t (1/t ~ t mod squares)
        out.append((kap, tuple(nf)))
    return out


_cache = {}


def _local_key(P, factors):
    if P.kind == 'real':
        return (P, tuple((emb(k, P.sign) > 0, fs) for k, fs in factors))
    return (P, tuple((P.square_class(k), fs) for k, fs in factors))


def locally_solvable(P, factors):
    key = _local_key(P, factors)
    if key in _cache:
        return _cache[key]
    _cache[key] = res = _locally_solvable(P, factors)
    return res


def _locally_solvable(P, factors):
    if P.kind == 'real':
        return _real_solvable(P, factors)
    # s in O_v, or s = 1/t with t in pi O_v
    return _solve(P, factors, ZERO, 0) or _solve(P, infinity_chart(factors), ZERO, 1)


# ---------------------------------------------------------------- complete 2-descent over F
UNITS = [(-1, 0), (1, 1)]          # -1 and the fundamental unit 1 + sqrt2


def _rat_primes(n):
    out, q = [], 2
    n = abs(n)
    while q * q <= n:
        while n % q == 0:
            out.append(q); n //= q
        q += 1
    if n > 1:
        out.append(n)
    return sorted(set(out))


def selmer2(e1, e2, e3):
    """2-Selmer group of y^2 = (x-e1)(x-e2)(x-e3), e_i in O_F distinct.  Returns the list of (a, b)
    (classes of x-e1, x-e2) that are locally solvable everywhere.  #Sel = 2^(2 + rank + dim Sha[2])."""
    disc = prod([sub(e1, e2), sub(e1, e3), sub(e2, e3)])
    ps = set(_rat_primes(norm(disc))) | {2}
    places = [P for p in sorted(ps) for P in places_above(p)]
    gens = list(UNITS) + [P.pi for P in places]
    elems = []
    for bits in product((0, 1), repeat=len(gens)):
        elems.append(prod(g for g, b in zip(gens, bits) if b))
    out = []
    allplaces = places + list(REAL)
    for a in elems:
        for b in elems:
            F = [(a, ((mul((-1, 0), e1), ONE),)), (b, ((mul((-1, 0), e2), ONE),)),
                 (mul(a, b), ((mul((-1, 0), e3), ONE),))]
            if all(locally_solvable(P, F) for P in allplaces):
                out.append((a, b))
    return out
