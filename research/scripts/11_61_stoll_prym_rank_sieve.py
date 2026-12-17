#!/usr/bin/env python3
"""2-isogeny rank upper bounds for the 11/61 rational-field Prym Jacobians.

Imports the exact 22 rational-field genus-one models from
5_13_stoll_rational_quotients.py (historical filename; these models are for
the 11/61 genus-five curve).  The quartic factors are retained by that
enumerator.  A rational 2-torsion root of each Jacobian is recovered from
the quartic resolvent, then an integral 2-isogenous model is formed.

For each curve and its 2-isogenous curve, signed squarefree divisors of B
are tested for necessary local solubility of the standard quartic coverings
modulo p^2 (modulo 2^3 at p=2).  The resulting sets are supersets of the
isogeny-descent images, so the rank bounds are rigorous upper bounds.
No exact rank or Chabauty conclusion is asserted by this script.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import importlib.util
import io

HERE = Path(__file__).resolve().parent
KM_SPEC = importlib.util.spec_from_file_location(
    "kummer_maps", HERE / "11_61_kummer_maps.py"
)
KM = importlib.util.module_from_spec(KM_SPEC)
KM_SPEC.loader.exec_module(KM)

MODEL_SPEC = importlib.util.spec_from_file_location(
    "stoll_rational_models", HERE / "5_13_stoll_rational_quotients.py"
)
MODELS = importlib.util.module_from_spec(MODEL_SPEC)
with redirect_stdout(io.StringIO()):
    MODEL_SPEC.loader.exec_module(MODELS)

assert len(MODELS.results) == 22

MR64_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime64(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR64_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    for _attempt in range(200):
        x = y = 2
        divisor = 1
        for _step in range(200000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            divisor = gcd(abs(x - y), n)
            if divisor != 1:
                break
        if divisor != n and divisor != 1:
            return divisor
        c += 1
    raise ArithmeticError("Pollard rho did not split the composite")


def is_probable_prime(n):
    if n < 2 ** 64:
        return is_prime64(n)
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


_PRIME_CACHE = {}


def is_prime_exact(n):
    n = int(n)
    if n in _PRIME_CACHE:
        return _PRIME_CACHE[n]
    if n < 2 ** 64:
        answer = is_prime64(n)
        _PRIME_CACHE[n] = answer
        return answer
    if not is_probable_prime(n):
        _PRIME_CACHE[n] = False
        return False
    # Pocklington certificate using the complete factorization of n-1.
    # The recursion terminates because every factor of n-1 is smaller than n.
    factors_nm1 = factorint_exact(n - 1)
    for q in factors_nm1:
        found = False
        for a in range(2, min(n, 10000)):
            if pow(a, n - 1, n) == 1 and \
               gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
                found = True
                break
        if not found:
            _PRIME_CACHE[n] = False
            return False
    _PRIME_CACHE[n] = True
    return True


def factorint_exact(n):
    """Exact factorization, with deterministic primality certificates."""
    n = abs(int(n))
    if n < 2:
        return {}
    factors = {}

    def split(m):
        if m == 1:
            return
        if is_prime_exact(m):
            factors[m] = factors.get(m, 0) + 1
            return
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if m % p == 0:
                factors[p] = factors.get(p, 0) + 1
                split(m // p)
                return
        d = pollard_rho(m)
        split(d)
        split(m // d)

    split(n)
    product_check = 1
    for p, e in factors.items():
        assert is_prime_exact(p)
        product_check *= p ** e
    assert product_check == n
    return factors

def positive_divisors(factorization):
    values = [1]
    for p, exponent in factorization.items():
        values = [
            value * (p ** k)
            for value in values
            for k in range(exponent + 1)
        ]
    return sorted(set(values))



def v_p(n, p):
    n = abs(int(n))
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v


def minimal_scaling(A, B):
    """Smallest positive integer u with u^2*A and u^4*B integral."""
    denoms = (F(A).denominator, F(B).denominator)
    primes = set()
    for d in denoms:
        primes.update(factorint_exact(d))
    u = 1
    for p in primes:
        eA = v_p(denoms[0], p)
        eB = v_p(denoms[1], p)
        exponent = max((eA + 1) // 2, (eB + 3) // 4)
        u *= p ** exponent
    Ai = F(A) * u * u
    Bi = F(B) * u ** 4
    assert Ai.denominator == 1 and Bi.denominator == 1
    return int(Ai), int(Bi), u


def signed_squarefree_divisors(n):
    primes = list(factorint_exact(abs(int(n))))
    out = []
    for mask in range(1 << len(primes)):
        d = 1
        for i, p in enumerate(primes):
            if (mask >> i) & 1:
                d *= p
        out.extend((d, -d))
    return sorted(set(out))


def quartic_real_soluble(d, A, B):
    """Whether d*t^4+A*t^2+B/d is >=0 for some real t, including infinity."""
    if d > 0:
        return True
    if F(B, d) > 0:
        return True
    # Otherwise the quadratic in s=t^2 is concave and negative at s=0.
    s = F(-A, 2 * d)
    if s <= 0:
        return False
    value = F(d) * s * s + F(A) * s + F(B, d)
    return value >= 0


def quartic_local(d, A, B, p, exponent):
    """Necessary projective solubility of N^2=dU^4+A U^2V^2+(B/d)V^4."""
    modulus = p ** exponent
    squares = {y * y % modulus for y in range(modulus)}
    bd = B // d
    for u in range(modulus):  # V=1
        rhs = (
            d * pow(u, 4, modulus)
            + A * pow(u, 2, modulus)
            + bd
        ) % modulus
        if rhs in squares:
            return True
    for s in range(p ** (exponent - 1)):  # U=1, V=p*s
        v = p * s
        rhs = (
            d + A * v * v + bd * pow(v, 4, modulus)
        ) % modulus
        if rhs in squares:
            return True
    return False


def alpha_superset(A, B, support):
    candidates = signed_squarefree_divisors(B)
    survivors = []
    for d in candidates:
        if not quartic_real_soluble(d, A, B):
            continue
        good = True
        for p in support:
            exponent = 3 if p == 2 else 2
            if not quartic_local(d, A, B, p, exponent):
                good = False
                break
        if good:
            survivors.append(d)
    return candidates, survivors


def normalize_projective(P):
    values = tuple(F(x) for x in P)
    first = next(x for x in values if x)
    return tuple(x / first for x in values)


ORBIT0 = {normalize_projective(P) for P in KM.O0}
ORBIT1 = {normalize_projective(P) for P in KM.O1}


def base_orbit(P):
    q = normalize_projective(P)
    if q in ORBIT0:
        return "P0"
    if q in ORBIT1:
        return "P1"
    raise AssertionError(("model base point is not in a known orbit", P))


def eval_poly_ascending(poly, x):
    return sum(F(a) * x ** i for i, a in enumerate(poly))


def transform_quadratic(poly, c):
    values = list(poly) + [F(0)] * (3 - len(poly))
    return [
        values[2],
        values[1] + 2 * c * values[2],
        values[0] + c * values[1] + c * c * values[2],
    ]


def jacobian_2torsion_models(result, factors):
    kind, inds, P, gamma, quartic, I, J, j = result
    L1, L2 = factors
    c = 0
    while eval_poly_ascending(L1, F(c)) == 0 or \
          eval_poly_ascending(L2, F(c)) == 0:
        c += 1
    Q1 = transform_quadratic(L1, F(c))
    Q2 = transform_quadratic(L2, F(c))
    assert Q1[-1] != 0 and Q2[-1] != 0

    low = MODELS.pscale(1 / gamma, MODELS.pmul(Q1, Q2))
    low += [F(0)] * (5 - len(low))
    high = list(reversed(low))
    I2, J2 = MODELS.quartic_invariants(high)
    assert I2 == I and J2 == J, ("GL2 invariant mismatch", kind, inds)

    A1, B1, C1 = Q1[2], Q1[1], Q1[0]
    A2, B2, C2 = Q2[2], Q2[1], Q2[0]
    z_roots = [F(C1, A1) + F(C2, A2)]
    # The other two resolvent roots are rational precisely when the
    # product of the two quadratic discriminants is a rational square.
    disc_product = (B1 * B1 - 4 * A1 * C1) * (B2 * B2 - 4 * A2 * C2)
    sqrt_disc_product = MODELS.sqrt_fraction(disc_product)
    if sqrt_disc_product is not None:
        denominator = 2 * A1 * A2
        z_roots.extend((
            F(B1 * B2 + sqrt_disc_product, denominator),
            F(B1 * B2 - sqrt_disc_product, denominator),
        ))

    out = []
    for resolvent_root in sorted(set(z_roots)):
        # The leading coefficient is essential: the quartic scaling twists
        # the Jacobian and scales its 2-torsion x-coordinates.
        root = 3 * high[2] - 9 * high[0] * resolvent_root
        if root ** 3 - 27 * I * root - 27 * J != 0:
            continue
        A = 3 * root
        B = 3 * root * root - 27 * I
        Ai, Bi, scale = minimal_scaling(A, B)
        out.append((base_orbit(P), kind, inds, j, root, Ai, Bi, scale))
    assert out, ("no rational 2-torsion root", kind, inds, z_roots)
    return out

def rank_upper_bound(A, B):
    Aprime = -2 * A
    Bprime = A * A - 4 * B
    support = sorted(
        {2} |
        set(factorint_exact(abs(B))) |
        set(factorint_exact(abs(Bprime)))
    )
    _, alpha = alpha_superset(A, B, support)
    _, alpha_dual = alpha_superset(Aprime, Bprime, support)
    product_size = len(alpha) * len(alpha_dual)
    assert product_size >= 4
    rank_ub = product_size.bit_length() - 1 - 2
    return {
        "support": support,
        "alpha": len(alpha),
        "alpha_dual": len(alpha_dual),
        "product": product_size,
        "rank_ub": rank_ub,
        "A_dual": Aprime,
        "B_dual": Bprime,
    }


def main():
    models = []
    for result, factors in zip(MODELS.results, MODELS.factor_pairs):
        models.extend(jacobian_2torsion_models(result, factors))

    # Keep distinct integral models, but retain all Prym representations.
    cache = {}
    rows = []
    for base, kind, inds, j, root, A, B, scale in models:
        key = (A, B)
        if key not in cache:
            cache[key] = rank_upper_bound(A, B)
        bound = cache[key]
        rows.append((base, kind, inds, j, A, B, bound))

    print("Rational-field Prym Jacobians:", len(rows))
    print("Distinct integral Jacobian models:", len(cache))
    for base, kind, inds, j, A, B, bound in rows:
        print(
            base, kind, inds,
            "rank_ub=", bound["rank_ub"],
            "alpha=", bound["alpha"],
            "dual_alpha=", bound["alpha_dual"],
            "support=", bound["support"],
            "j=", j
        )

    for base in ("P0", "P1"):
        candidates = [r for r in rows if r[0] == base]
        best = min(r[6]["rank_ub"] for r in candidates)
        print(f"best rational-field rank upper bound for {base}: {best}")
    print("These are rank upper bounds from finite local supersets only.")
    print("A rational-field Chabauty candidate requires rank upper bound 0.")
    print("No exact rank, torsion classification, or Prym-point result is claimed.")


if __name__ == "__main__":
    main()
