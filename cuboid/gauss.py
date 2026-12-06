"""Exact arithmetic in K = Q(i) and its completions, aimed at square-class questions.

Gaussian integers are tuples (a, b) meaning a + b*i.  Square-class questions about a
Gaussian rational x = (a + b i)/d are answered on the Gaussian integer (a + b i) * d,
which lies in the same square class.

A Prime object describes one finite place of K:
  kind 'ram'   : the prime (1+i) above 2,
  kind 'split' : a prime pi | p with p = 1 mod 4 (residue field F_p),
  kind 'inert' : p = 3 mod 4 (residue field F_{p^2}).
"""
from functools import lru_cache
from math import gcd

# ---------------------------------------------------------------- Gaussian integers

def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def gsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def gneg(x):
    return (-x[0], -x[1])


def gconj(x):
    return (x[0], -x[1])


def gnorm(x):
    return x[0] * x[0] + x[1] * x[1]


def gpow(x, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, x)
    return r


def gdivexact(x, y):
    """x / y if it is a Gaussian integer, else None."""
    n = gnorm(y)
    z = gmul(x, gconj(y))
    if z[0] % n or z[1] % n:
        return None
    return (z[0] // n, z[1] // n)


def gprod(xs):
    r = (1, 0)
    for x in xs:
        r = gmul(r, x)
    return r


I = (0, 1)
ONE = (1, 0)
ZERO = (0, 0)


# ---------------------------------------------------------------- Gaussian rationals
# A Gaussian rational is a triple (a, b, d) = (a + b i)/d with d > 0.

def qi(a, b=0, d=1):
    if d < 0:
        a, b, d = -a, -b, -d
    g = gcd(gcd(a, b), d)
    if g > 1:
        a, b, d = a // g, b // g, d // g
    return (a, b, d)


def qmul(x, y):
    return qi(x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0], x[2] * y[2])


def qadd(x, y):
    return qi(x[0] * y[2] + y[0] * x[2], x[1] * y[2] + y[1] * x[2], x[2] * y[2])


def qsub(x, y):
    return qadd(x, (-y[0], -y[1], y[2]))


def qinv(x):
    n = x[0] * x[0] + x[1] * x[1]
    return qi(x[0] * x[2], -x[1] * x[2], n)


def qdiv(x, y):
    return qmul(x, qinv(y))


def qconj(x):
    return (x[0], -x[1], x[2])


def qiszero(x):
    return x[0] == 0 and x[1] == 0


def q_to_gint_sameclass(x):
    """A Gaussian integer in the same square class as x."""
    return (x[0] * x[2], x[1] * x[2])


def q_from_gint(x):
    return qi(x[0], x[1], 1)


# ---------------------------------------------------------------- primes / places

def _sqrt_minus_one_mod(p):
    for a in range(2, p):
        r = pow(a, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError


def _two_squares(p):
    a = 0
    while True:
        b2 = p - a * a
        b = int(round(b2 ** 0.5))
        while b * b > b2:
            b -= 1
        while (b + 1) * (b + 1) <= b2:
            b += 1
        if b * b == b2:
            return a, b
        a += 1


class Prime:
    def __init__(self, kind, p, pi):
        self.kind = kind
        self.p = p
        self.pi = pi
        if kind == 'ram':
            self.q = 2
            self.m = 5          # 1 + pi^5 O is inside the squares
            self.reps = [ZERO, ONE]
        elif kind == 'split':
            self.q = p
            self.m = 1
            self.reps = [(r, 0) for r in range(p)]
            io = _sqrt_minus_one_mod(p)
            # choose iota with pi | (iota - i), i.e. i = iota mod this prime
            if gdivexact((io, -1), pi) is None:
                io = p - io
            assert gdivexact((io, -1), pi) is not None
            self.iota = io
        else:
            self.q = p * p
            self.m = 1
            self.reps = [(a, b) for a in range(p) for b in range(p)]
        self._pipow = {}

    def __repr__(self):
        return f"Prime({self.kind},{self.p},{self.pi})"

    def __hash__(self):
        return hash((self.kind, self.p, self.pi))

    def __eq__(self, o):
        return isinstance(o, Prime) and (self.kind, self.p, self.pi) == (o.kind, o.p, o.pi)

    def pipow(self, k):
        if k not in self._pipow:
            self._pipow[k] = gpow(self.pi, k)
        return self._pipow[k]

    # valuation of a nonzero Gaussian integer
    def val(self, x):
        if x == ZERO:
            return 10 ** 9
        v = 0
        if self.kind == 'inert':
            a, b = x
            p = self.p
            while a % p == 0 and b % p == 0:
                a //= p
                b //= p
                v += 1
            return v
        while True:
            y = gdivexact(x, self.pi)
            if y is None:
                return v
            x = y
            v += 1

    def unit_part(self, x):
        v = 0
        while True:
            y = gdivexact(x, self.pi)
            if y is None:
                return v, x
            x = y
            v += 1

    def square_class(self, x):
        """Square class of the nonzero Gaussian integer x in K_v^*/K_v^*2, as a hashable key.
        The key is (v mod 2, unit class); the class is trivial iff key == (0, 0)."""
        assert x != ZERO
        v, u = self.unit_part(x)
        if self.kind == 'split':
            r = (u[0] + u[1] * self.iota) % self.p
            leg = pow(r, (self.p - 1) // 2, self.p)
            return (v % 2, 0 if leg == 1 else 1)
        if self.kind == 'inert':
            p = self.p
            r = _fp2_pow((u[0] % p, u[1] % p), (p * p - 1) // 2, p)
            return (v % 2, 0 if r == (1, 0) else 1)
        return (v % 2, _unit_class_2(u))

    def is_square(self, x):
        return self.square_class(x) == (0, 0)


def _fp2_pow(x, n, p):
    r = (1, 0)
    while n:
        if n & 1:
            r = ((r[0] * x[0] - r[1] * x[1]) % p, (r[0] * x[1] + r[1] * x[0]) % p)
        x = ((x[0] * x[0] - x[1] * x[1]) % p, (2 * x[0] * x[1]) % p)
        n >>= 1
    return r


# --- 2-adic unit square classes in Z_2[i]^*.  1 + pi^5 O lies in the squares, so the
# class of a unit depends only on it mod pi^5.  Mod pi^5 = (Z/8)^2 / <(4,4)>.

def _red_pi5(u):
    a, b = u[0] % 8, u[1] % 8
    a2, b2 = (a + 4) % 8, (b + 4) % 8
    return min((a, b), (a2, b2))


def _build_unit_classes():
    units = set()
    for a in range(8):
        for b in range(8):
            if (a + b) % 2 == 1:      # unit iff not divisible by 1+i
                units.add(_red_pi5((a, b)))
    units = sorted(units, key=lambda u: u != (1, 0))   # the class of 1 gets index 0
    assert len(units) == 16
    sq = set(_red_pi5(gmul(w, w)) for w in units)
    # cosets of the square subgroup
    cls = {}
    reps = []
    for u in units:
        if u in cls:
            continue
        idx = len(reps)
        reps.append(u)
        for s in sq:
            cls[_red_pi5(gmul(u, s))] = idx
    return cls, len(reps), sq


_UCLS, _NUCLS, _USQ = _build_unit_classes()
assert _NUCLS == 8


def _unit_class_2(u):
    return _UCLS[_red_pi5(u)]


RAM = Prime('ram', 2, (1, 1))


@lru_cache(maxsize=None)
def primes_above(p):
    if p == 2:
        return (RAM,)
    if p % 4 == 3:
        return (Prime('inert', p, (p, 0)),)
    a, b = _two_squares(p)
    pi1 = (a, b)
    pi2 = (a, -b)
    return (Prime('split', p, pi1), Prime('split', p, pi2))


def rational_primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


def places_with_norm_below(N):
    out = []
    for p in rational_primes_upto(N):
        if p % 4 == 3 and p * p >= N:
            continue  # inert place of norm p^2 >= N; do not build its p^2 residue table
        for P in primes_above(p):
            if P.q < N:
                out.append(P)
    return out


def factor_int(n):
    n = abs(n)
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def squarefree_part(n):
    s = 1
    for p, e in factor_int(n).items():
        if e % 2:
            s *= p
    return s


def is_squarefree(n):
    return all(e == 1 for e in factor_int(n).values())


def is_square_in_K(x):
    """Global test: is the Gaussian integer x a square in Z[i]?"""
    if x == ZERO:
        return True
    n = gnorm(x)
    r = int(round(n ** 0.5))
    while r * r > n:
        r -= 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    if r * r != n:
        return False
    # w = a + b i with w^2 = x: a^2 - b^2 = x0, a^2 + b^2 = r
    a2 = (r + x[0])
    if a2 % 2:
        return False
    a2 //= 2
    b2 = r - a2
    a = int(round(abs(a2) ** 0.5))
    b = int(round(abs(b2) ** 0.5))
    for sa in (a, -a):
        for sb in (b, -b):
            if gmul((sa, sb), (sa, sb)) == x:
                return True
    return False
