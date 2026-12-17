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
assert len(MODELS.factor_pairs) == 22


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
        primes.update(MODELS.factor_integer(d))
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
    primes = list(MODELS.factor_integer(abs(int(n))))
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


def jacobian_2torsion_model(result, factors):
    kind, inds, P, gamma, quartic, I, J, j = result
    L1, L2 = factors
    assert len(L1) >= 3 and len(L2) >= 3
    assert L1[-1] != 0 and L2[-1] != 0
    # For a quartic split as L1*L2, the resolvent root for this partition
    # is the sum of the products of the two roots of each quadratic.
    resolvent_root = F(L1[0], L1[-1]) + F(L2[0], L2[-1])
    sigma2 = F(quartic[2], quartic[0])
    root = 3 * sigma2 - 9 * resolvent_root
    assert root ** 3 - 27 * I * root - 27 * J == 0, (
        "resolvent 2-torsion root failed", kind, inds, root
    )
    A = 3 * root
    B = 3 * root * root - 27 * I
    Ai, Bi, scale = minimal_scaling(A, B)
    return base_orbit(P), kind, inds, j, root, Ai, Bi, scale


def rank_upper_bound(A, B):
    Aprime = -2 * A
    Bprime = A * A - 4 * B
    support = sorted(
        {2} |
        set(MODELS.factor_integer(abs(B))) |
        set(MODELS.factor_integer(abs(Bprime)))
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
        models.append(jacobian_2torsion_model(result, factors))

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
